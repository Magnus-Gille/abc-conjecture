// Independent exact replay of the four-variable weighted jet certificate.
// This source uses no numerical linear algebra or stored kernel data.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string_view>
#include <vector>

using Word = std::uint32_t;
using Matrix = std::vector<std::vector<Word>>;
using Monomial = std::array<unsigned,4>;

std::vector<Monomial> layer(unsigned degree) {
    std::vector<Monomial> out;
    for (unsigned a=0;a<=degree;++a) {
        for (unsigned b=0;b<=degree-a;++b) {
            for (unsigned c=0;c<=degree-a-b;++c) out.push_back({a,b,c,degree-a-b-c});
        }
    }
    return out;
}

std::vector<Monomial> even_monomials() {
    std::vector<Monomial> out;
    for (unsigned d=0;d<=12;d+=2) {
        const auto row=layer(d);
        out.insert(out.end(),row.begin(),row.end());
    }
    return out;
}

std::vector<Monomial> jet_orders() {
    std::vector<Monomial> out;
    for (unsigned d=0;d<=10;++d) {
        for (Monomial m:layer(d)) {
            if (3*m[0]+2*m[1]+m[2]+m[3]<=10) out.push_back(m);
        }
    }
    return out;
}

template<Word P>
Word power(Word x,unsigned n) {
    Word r=1;
    while (n) {
        if (n&1) r=(r*x)%P;
        x=(x*x)%P;
        n>>=1;
    }
    return r;
}

template<Word P>
Word octic(Word a) {
    const Word u=a*a%P;
    Word v=(u+P-32)%P;
    v=(v*u+160)%P;
    v=(v*u+3*P-256)%P;
    return (v*u+128)%P;
}

template<Word P>
std::array<std::array<Word,4>,4> paired_embeddings(const Monomial& arrangement) {
    for (Word q=2;q*q<=P;++q) {
        if (P%q==0) throw std::runtime_error("modulus is not prime");
    }
    Word z=0;
    for (Word r=2;r<P;++r) {
        if (power<P>(r,16)==P-1) {
            z=r;
            break;
        }
    }
    if (!z) throw std::runtime_error("no primitive 32nd root in the test field");
    constexpr std::array<unsigned,4> representatives{1,3,5,7};
    std::array<std::array<Word,4>,4> out{};
    for (unsigned row=0;row<4;++row) {
        for (unsigned pos=0;pos<4;++pos) {
            const unsigned exponent=(representatives[row]*arrangement[pos])%32;
            const Word trace=(power<P>(z,exponent)+power<P>(z,32-exponent))%P;
            if (!trace) throw std::runtime_error("nonunit trace");
            const Word root=2*power<P>(trace,P-2)%P;
            if (octic<P>(root)) throw std::runtime_error("incorrect octic embedding");
            out[row][pos]=root;
        }
    }
    std::array<bool,P> seen{};
    for (const auto& row:out) {
        Word root=row[0];
        if (seen[root] || seen[P-root]) throw std::runtime_error("duplicate opposite embeddings");
        seen[root]=seen[P-root]=true;
    }
    return out;
}

template<Word P>
Matrix jet_matrix(const Monomial& arrangement,const std::vector<Monomial>& monomials) {
    const auto jets=jet_orders();
    Matrix out;
    for (const auto& point:paired_embeddings<P>(arrangement)) {
        // Polynomial multiplication by (point[i]+Y) gives the coefficient table.
        std::array<std::array<std::array<Word,13>,13>,4> coefficient{};
        for (unsigned i=0;i<4;++i) {
            coefficient[i][0][0]=1;
            for (unsigned n=1;n<=12;++n) {
                for (unsigned k=0;k<=n;++k) {
                    const Word leading=k==0 ? 0 : coefficient[i][n-1][k-1];
                    coefficient[i][n][k]=(point[i]*coefficient[i][n-1][k]+leading)%P;
                }
            }
        }
        for (const Monomial& derivative:jets) {
            auto& row=out.emplace_back(monomials.size(),1);
            for (std::size_t j=0;j<monomials.size();++j) {
                for (unsigned i=0;i<4;++i) {
                    row[j]=row[j]*coefficient[i][monomials[j][i]][derivative[i]]%P;
                }
            }
        }
    }
    return out;
}

struct Echelon {
    std::vector<std::size_t> pivots;
    Word nonzero_minor=1;
};

template<Word P>
Echelon eliminate(Matrix& a) {
    if (a.empty()) return {};
    const std::size_t n=a.front().size();
    Echelon result;
    for (std::size_t col=0;col<n;++col) {
        const std::size_t row=result.pivots.size();
        if (row==a.size()) break;
        std::size_t at=row;
        while (at<a.size() && a[at][col]==0) ++at;
        if (at==a.size()) continue;
        // The determinant is relative to the row order selected at pivot time.
        std::swap(a[at],a[row]);
        const Word pivot=a[row][col];
        result.nonzero_minor=result.nonzero_minor*pivot%P;
        Word* r=a[row].data();
        const Word inverse=power<P>(pivot,P-2);
        for (std::size_t k=col;k<n;++k) r[k]=r[k]*inverse%P;
        for (std::size_t j=row+1;j<a.size();++j) {
            Word* v=a[j].data();
            if (!v[col]) continue;
            const Word subtract=P-v[col];
            #pragma GCC ivdep
            for (std::size_t k=col;k<n;++k) v[k]=(v[k]+subtract*r[k])%P;
        }
        result.pivots.push_back(col);
    }
    return result;
}

template<Word P>
Matrix free_basis(const Matrix& original,const Matrix& echelon,const Echelon& rank) {
    const std::size_t n=original.front().size();
    std::vector<bool> pivot(n,false);
    for (std::size_t j:rank.pivots) pivot[j]=true;
    Matrix kernel;
    for (std::size_t f=0;f<n;++f) {
        if (pivot[f]) continue;
        auto& v=kernel.emplace_back(n,0);
        v[f]=1;
        for (std::size_t j=rank.pivots.size();j-- >0;) {
            const std::size_t at=rank.pivots[j];
            std::uint64_t dot=0;
            for (std::size_t k=at+1;k<n;++k) dot+=echelon[j][k]*v[k];
            v[at]=(P-dot%P)%P;
        }
        for (const auto& row:original) {
            std::uint64_t dot=0;
            for (std::size_t k=0;k<n;++k) dot+=row[k]*v[k];
            if (dot%P) throw std::runtime_error("computed free vector misses the jet kernel");
        }
    }
    return kernel;
}

Matrix macaulay(const std::vector<Monomial>& monomials,const Matrix& kernel) {
    constexpr unsigned target=21;
    const auto all=layer(target);
    const auto shifts=layer(target-12);
    const auto key=[](const Monomial& m) { return m[0]+22*m[1]+22*22*m[2]; };
    std::array<std::size_t,22*22*22> pos{};
    for (std::size_t j=0;j<all.size();++j) pos[key(all[j])]=j;
    const std::size_t top=monomials.size()-layer(12).size();
    Matrix rows;
    rows.reserve(shifts.size()*kernel.size());
    for (const auto& v:kernel) {
        for (const Monomial& shift:shifts) {
            auto& row=rows.emplace_back(all.size(),0);
            const unsigned off=key(shift);
            for (std::size_t j=top;j<v.size();++j) row[pos[key(monomials[j])+off]]=v[j];
        }
    }
    return rows;
}


using Wide = __uint128_t;

Wide integer_power(Wide a,unsigned n) {
    Wide r=1;
    for (unsigned i=0;i<n;++i) r*=a;
    return r;
}

void verify_exponents(const std::array<unsigned,4>& v_shares,unsigned share_denominator,
                      unsigned quotient_weight_num,unsigned quotient_weight_den,
                      const std::array<unsigned,4>& deltas,unsigned target_envelope) {
    for (unsigned j=2;j<=5;++j) {
        const std::uint64_t n=v_shares[j-2];
        const std::uint64_t d=deltas[j-2];
        std::uint64_t b=144*n*quotient_weight_den*d;
        std::uint64_t a=b+11*(share_denominator-n)*quotient_weight_num*d;
        std::uint64_t q=12000*share_denominator*quotient_weight_num;
        const auto common=std::gcd(std::gcd(a,b),q);
        a/=common;
        b/=common;
        q/=common;
        // The three documented parameter sets fit unsigned 128 bits
        // after this common reduction, including all fifth powers.
        const Wide left=(6-j)*(integer_power(a,j)-integer_power(b,j));
        const Wide right=integer_power(q,j);
        if (!(left>right)) throw std::runtime_error("weighted determinant exponent inequality failed");
    }
    constexpr unsigned delta1_ceiling=219;
    if (!(12000<55*delta1_ceiling)) throw std::runtime_error("first exponent bound failed");
    unsigned total=0;
    unsigned envelope=0;
    for (std::size_t j=deltas.size();j-- >0;) {
        envelope=std::max(envelope,deltas[j]);
        total+=envelope;
    }
    total+=std::max(delta1_ceiling,envelope);
    if (total!=target_envelope) throw std::runtime_error("running exponent sum failed");
    std::cout << "all four weighted exponent inequalities verified; envelope " << total << "/1000\n";
}

template<Word P>
void verify() {
    const auto monomials=even_monomials();
    for (Monomial arrangement:{Monomial{1,3,5,7},Monomial{1,5,3,7},Monomial{1,7,3,5}}) {
        Matrix tuples;
        for (const auto& tuple:paired_embeddings<P>(arrangement)) {
            tuples.emplace_back(tuple.begin(),tuple.end());
        }
        const Echelon tuple_rank=eliminate<P>(tuples);
        if (tuple_rank.pivots.size()!=4) throw std::runtime_error("signed tuple rank is less than four");
        const Matrix jets=jet_matrix<P>(arrangement,monomials);
        Matrix reduced=jets;
        const Echelon rank=eliminate<P>(reduced);
        if (jets.size()!=1024 || jets.front().size()!=1036 || rank.pivots.size()!=1024) {
            throw std::runtime_error("unexpected weighted jet matrix dimensions or rank");
        }
        const Matrix kernel=free_basis<P>(jets,reduced,rank);
        Matrix product=macaulay(monomials,kernel);
        const Echelon degree21=eliminate<P>(product);
        if (product.size()!=2640 || product.front().size()!=2024 || degree21.pivots.size()!=2024) {
            throw std::runtime_error("unexpected Macaulay matrix dimensions or rank");
        }
        std::cout << "p=" << P << " second=" << arrangement[1]
                  << " tuple=" << tuple_rank.pivots.size() << "/4 modulus-minor=" << tuple_rank.nonzero_minor
                  << " jet=" << rank.pivots.size() << "/1024 modulus-minor=" << rank.nonzero_minor
                  << " kernel=" << kernel.size() << " degree21=" << degree21.pivots.size()
                  << "/2024 modulus-minor=" << degree21.nonzero_minor << std::endl;
    }
}

int main(int argc,char** argv) {
    try {
        if (argc!=2) throw std::runtime_error("usage: abc_weighted_jet_rank_verify 97|193|257");
        const std::string_view p(argv[1]);
        if (p=="97") verify<97>();
        else if (p=="193") verify<193>();
        else if (p=="257") verify<257>();
        else throw std::runtime_error("unsupported replay prime");
        verify_exponents({10,13,15,16},20,1,1,{210,177,165,166},938);
        verify_exponents({48,65,74,79},100,111,100,{220,189,177,180},989);
        verify_exponents({48,65,74,79},100,136,125,{218,187,175,177},978);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 2;
    }
}
