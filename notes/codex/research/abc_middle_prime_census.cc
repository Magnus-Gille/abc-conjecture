// Prime-driven exact census of middle-window candidates c odd, C_LO<c<=C_HI.
// Reuses the established split-prime and trace arithmetic from the wide scan.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type" // The renamed CLI is unused.
#define main octic_wide_scan_cli
#include "abc_octic_wide_prime_scan.cc"
#undef main
#pragma GCC diagnostic pop

#include <charconv>
#include <iomanip>
#include <limits>
#include <stdexcept>
#include <string_view>

namespace middle {
struct Counts {
    U primes = 0;
    U candidates = 0;
    U hits = 0;
    long double model_modp = 0;
    long double model_hensel = 0;
    long double conditional_hensel = 0;
    std::array<U,16> lift_bins{};
};

struct Window {
    U lower;
    U upper;
    U odds() const { return (upper+1)/2-(lower+1)/2; }
};

U read_integer(std::string_view input) {
    U value = 0;
    const auto parsed = std::from_chars(input.data(),input.data()+input.size(),value);
    if (parsed.ec != std::errc{} || parsed.ptr != input.data()+input.size()) {
        throw std::invalid_argument("invalid unsigned endpoint");
    }
    return value;
}

std::array<U,8> roots(Mod m) {
    const U trace = primitive_trace(m);
    const U even = m.sub(m.mul(trace,trace),2);
    std::array<U,4> odd{trace,m.sub(m.mul(even,trace),trace),0,0};
    for (std::size_t j = 2; j < odd.size(); ++j) {
        odd[j] = m.sub(m.mul(even,odd[j-1]),odd[j-2]);
    }
    std::array<U,5> prefix{1,0,0,0,0};
    for (std::size_t j = 0; j < odd.size(); ++j) {
        prefix[j+1] = m.mul(prefix[j],odd[j]);
    }
    std::array<U,8> values{};
    U suffix = m.inverse(prefix.back());
    for (std::size_t j = odd.size(); j-- > 0;) {
        const U inverse = m.mul(suffix,prefix[j]);
        suffix = m.mul(suffix,odd[j]);
        const U c = m.add(inverse,inverse);
        values[2*j] = c;
        values[2*j+1] = m.p-c;
    }
    return values;
}

void examine_prime(U p, Window window, Counts& counts, bool output) {
    ++counts.primes;
    const long double inverse = 1.L/p;
    counts.model_modp += inverse;
    counts.model_hensel += inverse*inverse;
    const Mod m{p};
    for (U first: roots(m)) {
        if (first<=window.lower) first+=((window.lower-first)/p+1)*p;
        if (first%2==0) first+=p;
        for (U c=first;c<=window.upper;c+=2*p) {
            const Digits digits = octic(m,c);
            if (digits.low!=0) throw std::runtime_error("incorrect mod-p root");
            const U derivative = octic_derivative(m,c);
            if (derivative==0) throw std::runtime_error("multiple mod-p root");
            const U k = m.mul(m.sub(0,digits.high),m.inverse(derivative));
            counts.conditional_hensel += inverse;
            ++counts.candidates;
            ++counts.lift_bins[k*counts.lift_bins.size()/p];
            if (k==0) ++counts.hits;
            if (output || k==0) {
                std::cout << "candidate " << p << ' ' << c << ' ' << digits.high << ' ' << k << '\n';
            }
        }
    }
}

struct NearCounts {
    U primes = 0;
    U hits = 0;
    U best_c = 0;
    U best_p = 0;
    std::array<U,3> small_quartic{};
    std::array<U,3> square_quartic{};
    long double reciprocal_primes = 0;
};

bool integer_square(U n) {
    U low=0,high=U(1)<<26;
    while (high-low>1) {
        const U middle=(low+high)/2;
        if (middle*middle<=n) low=middle;
        else high=middle;
    }
    return low*low==n;
}

void examine_near(U p,U multiple,NearCounts& counts) {
    const Mod m{p};
    const auto candidates=roots(m);
    std::array<U,4> derivatives{};
    std::array<U,5> prefix{1,0,0,0,0};
    for (std::size_t j=0;j<derivatives.size();++j) {
        derivatives[j]=octic_derivative(m,candidates[2*j]);
        if (derivatives[j]==0) throw std::runtime_error("multiple mod-p root");
        prefix[j+1]=m.mul(prefix[j],derivatives[j]);
    }
    U suffix=m.inverse(prefix.back());
    ++counts.primes;
    counts.reciprocal_primes+=1.L/p;
    for (std::size_t j=derivatives.size();j-- >0;) {
        const U derivative_inverse=m.mul(suffix,prefix[j]);
        suffix=m.mul(suffix,derivatives[j]);
        const U a=candidates[2*j];
        const Digits digits=octic(m,a);
        if (digits.low!=0) throw std::runtime_error("incorrect mod-p root");
        const U lift=m.mul(m.sub(0,digits.high),derivative_inverse);
        const Digits squared=mul_digits(m,{a,lift},{a,lift});
        if (squared.high<4 || (squared.high==4 && squared.low==0)) {
            const U u=squared.high*p+squared.low;
            const bool square=integer_square(u);
            for (std::size_t i=0;i<counts.small_quartic.size();++i) {
                if (u<=(U(1)<<i)*p) {
                    ++counts.small_quartic[i];
                    if (square) ++counts.square_quartic[i];
                }
            }
            std::cout << "quartic-small " << p << ' ' << u << ' ' << square << '\n';
        }
        const Wide r=Wide(lift)*p+a;
        const Wide c=r%2 ? r : Wide(p)*p-r;
        if (c>Wide(multiple)*p) continue;
        const U small=U(c);
        ++counts.hits;
        if (!counts.best_p || Wide(small)*counts.best_p<Wide(counts.best_c)*p) {
            counts.best_c=small;
            counts.best_p=p;
        }
        std::cout << "near " << p << ' ' << small << '\n';
    }
}

template <typename Visit>
void scan_progression(U lo,U hi,int sign,const std::vector<SievePrime>& base,Visit visit) {
    const U first = (std::int64_t(lo)-sign+31)/32;
    const U last = (std::int64_t(hi)-1-sign)/32;
    constexpr U block = 1<<20;
    for (U low = first; low<=last; low+=block) {
        const U high = std::min(low+block-1,last);
        std::vector<char> flags(high-low+1,true);
        for (const auto& sieve: base) {
            const U p = sieve.p;
            if (p*p>U(std::int64_t(32*high)+sign)) break;
            const U threshold = (std::int64_t(p*p)-sign+31)/32;
            const U start = std::max(low,threshold);
            const U residue = sign<0 ? sieve.inverse_32 : p-sieve.inverse_32;
            const U multiple = start+(residue+p-start%p)%p;
            for (U k = multiple;k<=high;k+=p) flags[k-low]=false;
        }
        for (U k=low;k<=high;++k) {
            if (flags[k-low]) visit(U(std::int64_t(32*k)+sign));
        }
    }
}
}

int main(int argc,char** argv) {
    try {
        if (argc==4 && std::string_view(argv[1])=="record-gap") {
            const U lo=middle::read_integer(argv[2]);
            const U hi=middle::read_integer(argv[3]);
            if (lo<31 || hi<=lo || hi>(U(1)<<48)) {
                throw std::invalid_argument("require 31 <= P_LO < P_HI <= 2^48");
            }
            const auto base=sieve_primes(hi);
            for (const int sign: {-1,1}) {
                U eligible=0,comparisons=0,hits=0;
                middle::scan_progression(lo,hi,sign,base,[&](U p) {
                    ++eligible;
                    const Mod m{p};
                    for (const U a: middle::roots(m)) {
                        const U c=a+(a%2==0 ? 3*p : 2*p);
                        const U t=(c-1)/2;
                        if (109*p<=31*c || 54*p>31*t) continue;
                        ++comparisons;
                        const Digits digits=octic(m,c);
                        if (digits.low!=0) throw std::runtime_error("incorrect mod-p record-gap root");
                        if (digits.high==0) {
                            ++hits;
                            std::cout << "record-gap " << p << ' ' << c << '\n';
                        }
                    }
                });
                std::cout << "record-gap-class " << sign << " primes=" << eligible
                          << " candidates=" << comparisons << " hits=" << hits << std::endl;
            }
            return 0;
        }
        if (argc==4 && std::string_view(argv[1])=="sums") {
            const U lo=middle::read_integer(argv[2]);
            const U hi=middle::read_integer(argv[3]);
            if (lo<31 || hi<=lo || hi>(U(1)<<48)) {
                throw std::invalid_argument("require 31 <= P_LO < P_HI <= 2^48");
            }
            const auto base=sieve_primes(hi);
            for (const int sign: {-1,1}) {
                U count=0;
                long double reciprocal=0,squared_reciprocal=0;
                middle::scan_progression(lo,hi,sign,base,[&](U p) {
                    ++count;
                    const long double inverse=1.L/p;
                    reciprocal+=inverse;
                    squared_reciprocal+=inverse*inverse;
                });
                std::cout << std::setprecision(15) << "sums-class " << sign
                          << " primes=" << count << " reciprocal=" << reciprocal
                          << " squared_reciprocal=" << squared_reciprocal << std::endl;
            }
            return 0;
        }
        if (argc==5 && std::string_view(argv[1])=="near") {
            const U lo=middle::read_integer(argv[2]);
            const U hi=middle::read_integer(argv[3]);
            const U multiple=middle::read_integer(argv[4]);
            if (lo<31 || hi<=lo || hi>(U(1)<<48) || multiple==0 || multiple>4096 || multiple>=lo) {
                throw std::invalid_argument("require 31 <= P_LO < P_HI <= 2^48 and 1 <= MULTIPLE < P_LO, MULTIPLE <= 4096");
            }
            const auto base=sieve_primes(hi);
            std::cout << "range-near " << lo << ' ' << hi << ' ' << multiple << '\n';
            for (const int sign: {-1,1}) {
                middle::NearCounts counts;
                middle::scan_progression(lo,hi,sign,base,[&](U p) { middle::examine_near(p,multiple,counts); });
                std::cout << "near-class " << sign << " primes=" << counts.primes
                          << " hits=" << counts.hits << " best_p=" << counts.best_p
                          << " best_c=" << counts.best_c << '\n';
                for (std::size_t i=0;i<counts.small_quartic.size();++i) {
                    const U bound=U(1)<<i;
                    std::cout << std::setprecision(12)
                              << "quartic-class " << sign << " multiple=" << bound
                              << " candidates=" << counts.small_quartic[i]
                              << " squares=" << counts.square_quartic[i]
                              << " model=" << 4*bound*counts.reciprocal_primes << '\n';
                }
                std::cout << std::flush;
            }
            return 0;
        }
        if (argc!=5 && argc!=6) {
            throw std::invalid_argument("usage: abc_middle_prime_census P_LO P_HI C_LO C_HI [dump], near P_LO P_HI MULTIPLE, sums P_LO P_HI, or record-gap P_LO P_HI");
        }
        const U lo=middle::read_integer(argv[1]);
        const U hi=middle::read_integer(argv[2]);
        const middle::Window window{middle::read_integer(argv[3]),middle::read_integer(argv[4])};
        const bool dump=argc==6;
        if ((dump && std::string_view(argv[5])!="dump") || lo<31 || hi<=lo || hi>(U(1)<<48) ||
            window.lower<1 || window.upper<=window.lower || window.upper>(U(1)<<60)) {
            throw std::invalid_argument("require 31 <= P_LO < P_HI <= 2^48 and 1 <= C_LO < C_HI <= 2^60");
        }
        const auto base=sieve_primes(hi);
        std::cout << "range " << lo << ' ' << hi << ' ' << window.lower << ' ' << window.upper << '\n';
        for (const int sign: {-1,1}) {
            middle::Counts counts;
            middle::scan_progression(lo,hi,sign,base,[&](U p) { middle::examine_prime(p,window,counts,dump); });
            std::cout << std::setprecision(12)
                      << "class " << sign << " primes=" << counts.primes
                      << " candidates=" << counts.candidates << " hits=" << counts.hits
                      << " model_modp=" << 8*window.odds()*counts.model_modp
                      << " model_modp2=" << 8*window.odds()*counts.model_hensel
                      << " conditional_model_modp2=" << counts.conditional_hensel << '\n';
            std::cout << "lift-bins " << sign;
            for (const U count: counts.lift_bins) std::cout << ' ' << count;
            std::cout << std::endl;
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
