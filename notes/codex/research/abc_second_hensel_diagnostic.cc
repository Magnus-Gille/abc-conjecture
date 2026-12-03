// Exact phase experiment. Uses the established trace and base-p arithmetic.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type" // The renamed original CLI is unused.
#define main octic_wide_scan_cli
#include "abc_octic_wide_prime_scan.cc"
#undef main
#pragma GCC diagnostic pop

#include <charconv>
#include <cmath>
#include <stdexcept>
#include <string>
#include <string_view>

#ifdef ABC_SECOND_HENSEL_VERIFY
#include <cstdlib>
namespace independent {
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main octic_prime_scan_cli
#include "abc_octic_prime_scan.cpp"
#undef main
#pragma GCC diagnostic pop
}
#endif

namespace second_digit {
constexpr U scale = 1000000000000000000ULL;
constexpr std::array<int,5> weights{4,-1,-1,-1,-1};

struct Progression {
    U first = 1;
    U last = 0;

    bool empty() const { return first>last; }
    U count() const { return empty() ? 0 : (last-first)/2+1; }
    bool contains(U k) const { return first<=k && k<=last && (k-first)%2==0; }
};

Progression restrict_interval(U low,U high,U parity) {
    if (low>high) return {};
    if (low%2!=parity) ++low;
    if (low>high) return {};
    high-= (high-low)%2;
    return {low,high};
}

Progression quotient_digits(U p,U a,U low,U high) {
    if (high<a) return {};
    const U first = low>=a ? (low-a)/p+1 : 0;
    const U last = std::min(p-1,(high-a)/p);
    return restrict_interval(first,last,1-a%2);
}

Progression reflect(Progression row,U p) {
    if (row.empty()) return row;
    return {p-1-row.last,p-1-row.first};
}

U intersection(Progression left,Progression right) {
    if (left.first%2!=right.first%2) return 0;
    return restrict_interval(std::max(left.first,right.first),
                            std::min(left.last,right.last),left.first%2).count();
}

std::array<Progression,2> shifted(Progression row,U offset,U p) {
    // These are the k with k+offset mod p in row. The wrapped part changes parity.
    std::array<Progression,2> result{};
    if (row.empty()) return result;
    if (offset>row.first) {
        Progression below=restrict_interval(row.first,std::min(row.last,offset-1),row.first%2);
        if (!below.empty()) result[0]={below.first+p-offset,below.last+p-offset};
    }
    Progression above=restrict_interval(std::max(row.first,offset),row.last,row.first%2);
    if (!above.empty()) result[1]={above.first-offset,above.last-offset};
    return result;
}

std::array<U,4> opposite_pair_bases(Mod m) {
#ifdef ABC_SECOND_HENSEL_VERIFY
    independent::SquareRoot root(m.p);
    std::array<U,8> traces{};
    for (U n=1;n<8;n*=2) {
        for (U i=0;i<n;++i) {
            const U a=root.of((2+traces[i])%m.p);
            traces[i]=a;
            traces[n+i]=m.p-a;
        }
    }
    std::array<U,4> bases{};
    for (std::size_t i=0;i<bases.size();++i) {
        const U a=2*independent::inverse(traces[i],m.p)%m.p;
        bases[i]=std::min(a,m.p-a);
    }
    return bases;
#else
    const U tau=primitive_trace(m);
    const U even=m.sub(m.mul(tau,tau),2);
    std::array<U,4> trace{tau,m.sub(m.mul(even,tau),tau),0,0};
    for (std::size_t j=2;j<trace.size();++j) {
        trace[j]=m.sub(m.mul(even,trace[j-1]),trace[j-2]);
    }
    std::array<U,5> prefix{1,0,0,0,0};
    for (std::size_t j=0;j<trace.size();++j) prefix[j+1]=m.mul(prefix[j],trace[j]);
    U suffix=m.inverse(prefix.back());
    std::array<U,4> bases{};
    for (std::size_t j=trace.size();j-- >0;) {
        const U inverse=m.mul(suffix,prefix[j]);
        suffix=m.mul(suffix,trace[j]);
        const U root=m.add(inverse,inverse);
        bases[j]=std::min(root,m.p-root);
    }
    return bases;
#endif
}

struct Experiment {
    U low,high;
    bool dump;
};

struct Totals {
    U primes=0;
    U pairs=0;
    U first_count=0;
    std::array<U,5> observed{};
    Wide expected_floor=0;
    Wide variance_floor=0;
    Wide contrast_variance_floor=0;
    Wide constant_variance_floor=0;
    Wide pair_cohit_floor=0;
    Wide constant_cohit_floor=0;
};

struct Pair {
    std::array<Progression,2> masks;
    U k;
    U inverse;
};

// Compute sum_{0<=i<n} floor((a*i+b)/m) by transposing the
// lattice count below the line, then swapping the two axes.
U floor_sum(U n,U m,U a,U b) {
    U result=0;
    while (true) {
        if (a>=m) {
            result+=(n*(n-1)/2)*(a/m);
            a%=m;
        }
        if (b>=m) {
            result+=n*(b/m);
            b%=m;
        }
        const U top=a*n+b;
        if (top<m) return result;
        n=top/m;
        b=top%m;
        std::swap(a,m);
    }
}

U affine_intersection(Mod m,Progression first,Progression second,U a,U b) {
    if (first.empty() || second.empty()) return 0;
    // Both progressions have step two. Cancel the two in their indices
    // modulo p, then count the residues of the resulting affine map.
    const U intercept=m.mul(m.sub(m.add(m.mul(a,first.first),b),second.first),(m.p+1)/2);
    return floor_sum(first.count(),m.p,a,intercept+m.p)
          -floor_sum(first.count(),m.p,a,intercept+m.p-second.count());
}

void constant_model(Mod m,const std::array<Pair,4>& pairs,
                    const std::array<U,4>& derivatives,Totals& totals) {
    U total=0;
    U joint=0;
    U independent_joint=0;
    for (std::size_t j=0;j<pairs.size();++j) {
        const Pair& left=pairs[j];
        const U left_count=left.masks[0].count()+left.masks[1].count();
        independent_joint+=total*left_count;
        total+=left_count;
        for (std::size_t l=0;l<j;++l) {
            const Pair& right=pairs[l];
            const U a=m.mul(right.inverse,derivatives[j]);
            const U b=m.sub(right.k,m.mul(a,left.k));
            for (const Progression first:left.masks) {
                for (const Progression second:right.masks) {
                    joint+=affine_intersection(m,first,second,a,b);
                }
            }
        }
    }
    const SignedWide numerator=SignedWide(total+2*joint)*m.p-SignedWide(total)*total;
    if (numerator<0) throw std::runtime_error("negative constant-model variance");
    totals.constant_variance_floor+=Wide(scale)*Wide(numerator)/(Wide(m.p)*m.p);
    totals.pair_cohit_floor+=Wide(scale)*independent_joint/(Wide(m.p)*m.p);
    totals.constant_cohit_floor+=Wide(scale)*joint/m.p;
}

Pair observe_pair(U p,U a,U b,U inverse,Experiment experiment,Totals& totals) {
    const Progression original=quotient_digits(p,a,experiment.low,experiment.high);
    const Progression opposite=reflect(quotient_digits(p,p-a,experiment.low,experiment.high),p);
    if (intersection(original,opposite)!=0) throw std::runtime_error("overlap of opposite-root events");
    const U eligible=original.count()+opposite.count();
    ++totals.pairs;
    totals.first_count+=eligible;
    totals.expected_floor+=Wide(scale)*eligible/p;
    totals.variance_floor+=Wide(scale)*eligible*(p-eligible)/(Wide(p)*p);

    const Mod m{p};
    const U k=m.mul(m.sub(0,b),inverse);
    const std::array<U,5> offsets{0,p-inverse,inverse,p/4,p/2};
    std::array<std::array<Progression,4>,5> regions{};
    for (std::size_t j=0;j<regions.size();++j) {
        const auto first=shifted(original,offsets[j],p);
        const auto next=shifted(opposite,offsets[j],p);
        regions[j]={first[0],first[1],next[0],next[1]};
        bool event=false;
        for (const Progression row:regions[j]) if (row.contains(k)) event=true;
        totals.observed[j]+=event;
        if (j==0 && event && experiment.dump) {
            const U r=a+k*p;
            const U c=original.contains(k) ? r : p*p-r;
            if (!(experiment.low<c && c<=experiment.high && c%2)) {
                throw std::runtime_error("inconsistent hit reconstruction");
            }
            std::cout << "hit " << p << ' ' << c << '\n';
        }
    }
    SignedWide second_moment=20*SignedWide(eligible);
    for (std::size_t j=0;j<regions.size();++j) {
        for (std::size_t l=0;l<j;++l) {
            U overlap=0;
            for (const Progression left:regions[j]) {
                for (const Progression right:regions[l]) overlap+=intersection(left,right);
            }
            second_moment+=2*weights[j]*weights[l]*SignedWide(overlap);
        }
    }
    if (second_moment<0) throw std::runtime_error("negative contrast variance");
    totals.contrast_variance_floor+=Wide(scale)*Wide(second_moment)/p;
    return {{original,opposite},k,inverse};
}

template<class Observer>
void for_each_lift(U p,Observer observer) {
    const Mod m{p};
    const auto bases=opposite_pair_bases(m);
    std::array<U,4> derivatives{};
    std::array<U,4> b{};
    std::array<U,5> prefix{1,0,0,0,0};
    for (std::size_t j=0;j<bases.size();++j) {
#ifdef ABC_SECOND_HENSEL_VERIFY
        const U a=bases[j];
        const U p2=p*p;
        const U first=independent::octic(a,p2);
        const U next=independent::octic(a+p,p2);
        if (first%p || next%p) throw std::runtime_error("incorrect mod-p root in verifier");
        b[j]=first/p;
        derivatives[j]=m.sub(next/p,first/p);
#else
        const Digits digits=octic(m,bases[j]);
        if (digits.low!=0) throw std::runtime_error("incorrect mod-p root");
        b[j]=digits.high;
        derivatives[j]=octic_derivative(m,bases[j]);
#endif
        prefix[j+1]=m.mul(prefix[j],derivatives[j]);
    }
    U suffix=m.inverse(prefix.back());
    for (std::size_t j=bases.size();j-- >0;) {
        const U inverse=m.mul(suffix,prefix[j]);
        suffix=m.mul(suffix,derivatives[j]);
        observer(j,bases[j],b[j],inverse,derivatives[j]);
    }
}

void observe_prime(U p,Experiment experiment,Totals& totals) {
    ++totals.primes;
    std::array<Pair,4> pairs{};
    std::array<U,4> derivatives{};
    for_each_lift(p,[&](std::size_t j,U a,U b,U inverse,U derivative) {
        pairs[j]=observe_pair(p,a,b,inverse,experiment,totals);
        derivatives[j]=derivative;
    });
    constant_model(Mod{p},pairs,derivatives,totals);
}

template<class Observer>
void scan(U low,U high,Observer observe) {
    const auto base=sieve_primes(high);
    constexpr U block=1<<20;
    for (U first=low+(low%2==0);first<high;first+=2*block) {
        const U size=std::min(block,(high-first+1)/2);
        const U last=first+2*(size-1);
        std::vector<char> flags(size,true);
        for (const auto& divisor:base) {
            const U p=divisor.p;
            if (p*p>last) break;
            U start=std::max(p*p,((first+p-1)/p)*p);
            if (start%2==0) start+=p;
            for (U next=start;next<=last;next+=2*p) flags[(next-first)/2]=false;
        }
        for (U i=0;i<size;++i) {
            if (!flags[i]) continue;
            const U p=first+2*i;
            if (p%32==31 || p%32==1) observe(p);
        }
    }
}

struct Canonical {
    U primes=0;
    Wide expected_floor=0;
    std::array<std::array<U,16>,2> digit_by_parity{};
    std::array<std::array<U,5>,2> controls_by_parity{};
};

void canonical_prime(U p,Canonical& total,bool dump) {
    ++total.primes;
    total.expected_floor+=Wide(scale)*4/p;
    const Mod m{p};
    for_each_lift(p,[&](std::size_t,U a,U b,U inverse,U) {
        const U k=m.mul(m.sub(0,b),inverse);
        const std::array<U,2> bases{a,p-a};
        const std::array<U,2> digits{k,p-1-k};
        for (std::size_t i=0;i<digits.size();++i) {
            if (digits[i]>=total.digit_by_parity[0].size()) continue;
            const U c=bases[i]+p*digits[i];
            ++total.digit_by_parity[c%2][digits[i]];
            if (dump) std::cout << "digit-hit " << p << ' ' << c << ' ' << digits[i] << '\n';
        }
        const std::array<U,5> offsets{0,p-inverse,inverse,p/4,p/2};
        for (std::size_t i=0;i<offsets.size();++i) {
            const U v=m.add(k,offsets[i]);
            if (v!=0 && v!=p-1) continue;
            const U c=v==0 ? a : p-a;
            ++total.controls_by_parity[c%2][i];
            if (dump) std::cout << "control-hit " << p << ' ' << c << ' ' << i << '\n';
        }
    });
}

struct Endpoint {
    U primes=0;
    std::array<Wide,2> expected_floor{};
    std::array<Wide,2> variance_floor{};
    std::array<std::array<U,5>,2> counts{};
};

void endpoint_prime(U p,Endpoint& total) {
    ++total.primes;
    const Mod m{p};
    U square_root=std::sqrt(p);
    while ((square_root+1)*(square_root+1)<=p) ++square_root;
    while (square_root*square_root>p) --square_root;
    U cube_root=std::cbrt(p);
    while ((cube_root+1)*(cube_root+1)*(cube_root+1)<=p) ++cube_root;
    while (cube_root*cube_root*cube_root>p) --cube_root;
    const std::array<U,2> radii{cube_root,square_root};
    for (std::size_t j=0;j<radii.size();++j) {
        const U span=2*radii[j];
        total.expected_floor[j]+=Wide(scale)*4*span/p;
        total.variance_floor[j]+=Wide(scale)*4*span*(p-span)/(Wide(p)*p);
    }
    for_each_lift(p,[&](std::size_t,U,U b,U inverse,U) {
        const U k=m.mul(m.sub(0,b),inverse);
        const std::array<U,5> offsets{0,p-inverse,inverse,p/4,p/2};
        for (std::size_t j=0;j<offsets.size();++j) {
            const U v=m.add(k,offsets[j]);
            const U distance=std::min(v,p-1-v);
            for (std::size_t i=0;i<radii.size();++i) total.counts[i][j]+=distance<radii[i];
        }
    });
}

U parse(std::string_view input) {
    U value=0;
    auto parsed=std::from_chars(input.data(),input.data()+input.size(),value);
    if (parsed.ec!=std::errc{} || parsed.ptr!=input.data()+input.size()) {
        throw std::invalid_argument("unsigned integer expected");
    }
    return value;
}

std::string decimal(Wide n) {
    std::string value;
    do {
        value+=char('0'+n%10);
        n/=10;
    } while (n);
    std::reverse(value.begin(),value.end());
    return value;
}

void canonical(U low,U high,bool dump) {
    if (!(31<=low && low<high && high<=(1ULL<<30))) {
        throw std::invalid_argument("require 31 <= P_LOW < P_HIGH <= 2^30");
    }
    std::array<Canonical,2> sums{};
    std::cout << "canonical " << low << ' ' << high << '\n';
    scan(low,high,[&](U p) { canonical_prime(p,sums[(p%32==1)],dump); });
    for (std::size_t sign=0;sign<sums.size();++sign) {
        const auto& row=sums[sign];
        std::cout << "primes " << (sign==0 ? -1 : 1) << ' ' << row.primes
                  << " expected-floor " << decimal(row.expected_floor) << '\n';
        for (int parity=0;parity<2;++parity) {
            std::cout << "parity " << parity << " controls";
            for (const U count:row.controls_by_parity[parity]) std::cout << ' ' << count;
            std::cout << " digits";
            for (const U count:row.digit_by_parity[parity]) std::cout << ' ' << count;
            std::cout << '\n';
        }
    }
}


void endpoint(U low,U high) {
    if (!(31<=low && low<high && high<=(1ULL<<30))) {
        throw std::invalid_argument("require 31 <= P_LOW < P_HIGH <= 2^30");
    }
    std::array<Endpoint,2> sums{};
    std::cout << "endpoint " << low << ' ' << high << '\n';
    scan(low,high,[&](U p) { endpoint_prime(p,sums[(p%32==1)]); });
    for (std::size_t sign=0;sign<sums.size();++sign) {
        const auto& row=sums[sign];
        std::cout << "primes " << (sign==0 ? -1 : 1) << ' ' << row.primes << '\n';
        for (std::size_t j=0;j<row.counts.size();++j) {
            std::cout << "radius-power " << (j==0 ? 3 : 2);
            for (const U count:row.counts[j]) std::cout << ' ' << count;
            std::cout << " expected-floor " << decimal(row.expected_floor[j]);
            std::cout << " variance-floor " << decimal(row.variance_floor[j]) << '\n';
        }
    }
}

}

int main(int argc,char** argv) {
    using namespace second_digit;
    try {
        if (argc>=2 && std::string_view(argv[1])=="endpoint") {
            if (argc!=4) throw std::invalid_argument("usage: abc_second_hensel_diagnostic endpoint P_LOW P_HIGH");
            endpoint(parse(argv[2]),parse(argv[3]));
            return 0;
        }
        if (argc>=2 && std::string_view(argv[1])=="canonical") {
            if ((argc!=4 && argc!=5) || (argc==5 && std::string_view(argv[4])!="dump")) {
                throw std::invalid_argument("usage: abc_second_hensel_diagnostic canonical P_LOW P_HIGH [dump]");
            }
            canonical(parse(argv[2]),parse(argv[3]),argc==5);
            return 0;
        }
        if (argc!=5 && argc!=6) throw std::invalid_argument("usage: abc_second_hensel_diagnostic X_LOW X_HIGH P_LOW P_HIGH [dump]");
        const Experiment experiment{parse(argv[1]),parse(argv[2]),argc==6};
        const U low=parse(argv[3]),high=parse(argv[4]);
        if ((experiment.dump && std::string_view(argv[5])!="dump") ||
            !(experiment.low<experiment.high && 31<=low && low<high && high<=(1ULL<<30)) ||
            Wide(2)*experiment.high>=Wide(low)*low) {
            throw std::invalid_argument("require X_LOW < X_HIGH, 31 <= P_LOW < P_HIGH <= 2^30 and 2 X_HIGH < P_LOW^2");
        }
        std::array<Totals,2> totals{};
        std::cout << "range " << experiment.low << ' ' << experiment.high << ' ' << low << ' ' << high << '\n';
        scan(low,high,[&](U p) { observe_prime(p,experiment,totals[(p%32==1)]); });
        for (std::size_t i=0;i<totals.size();++i) {
            const Totals& row=totals[i];
            std::cout << "summary " << (i==0 ? -1 : 1)
                      << " primes=" << row.primes << " pairs=" << row.pairs
                      << " candidates=" << row.first_count << " zero=" << row.observed[0]
                      << " raw-plus=" << row.observed[1] << " raw-minus=" << row.observed[2]
                      << " phase-quarter=" << row.observed[3] << " phase-half=" << row.observed[4]
                      << " expected-floor=" << decimal(row.expected_floor)
                      << " variance-floor=" << decimal(row.variance_floor)
                      << " contrast-floor=" << decimal(row.contrast_variance_floor)
                      << " constant-variance-floor=" << decimal(row.constant_variance_floor)
                      << " pair-cohit-floor=" << decimal(row.pair_cohit_floor)
                      << " constant-cohit-floor=" << decimal(row.constant_cohit_floor) << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 2;
    }
}
