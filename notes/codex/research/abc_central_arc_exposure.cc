// Conditional population of a union of thin rational arcs on a fixed mod-p root.
// Input rows are produced by abc_central_arc_power.py --emit.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using I = std::int64_t;
using UU = __uint128_t;

// sum_{j=0}^{n-1} floor((a*j+b)/m). After reduction the numerator is widened
// for overflow at n~10^6 and m~10^12. The returned sum is O(n^2+n).
U floors(U n, U m, U a, U b) {
    U answer=0;
    while (true) {
        if (a>=m) {
            answer += n*(n-1)/2*(a/m);
            a %= m;
        }
        if (b>=m) {
            answer += n*(b/m);
            b %= m;
        }
        const UU edge=UU(a)*n+b;
        if (edge<m) return answer;
        n=U(edge/m);
        b=U(edge%m);
        std::swap(a,m);
    }
}

// v z mod p lands in {1,...,cap}, for 1<=v<=n<p.
U count_below(U n,U p,U z,U cap) {
    if (cap>=p-1) return n;
    return n+floors(n,p,z,z)-floors(n,p,z,z+p-cap-1);
}

struct Mertens {
    std::vector<int> mu, prefix;
    explicit Mertens(int top) : mu(top+1), prefix(top+1) {
        std::vector<int> primes, smallest(top+1);
        mu[1]=1;
        for (int n=2;n<=top;++n) {
            if (!smallest[n]) {
                smallest[n]=n;
                primes.push_back(n);
                mu[n]=-1;
            }
            for (int q:primes) {
                if (q>smallest[n] || q>top/n) break;
                smallest[q*n]=q;
                mu[q*n]=(q==smallest[n])?0:-mu[n];
            }
        }
        for (int n=1;n<=top;++n) prefix[n]=prefix[n-1]+mu[n];
    }
};

U exposure_limit(U B,U p,U z,U L,const Mertens& m) {
    if (!B) return 0;
    if (!(UU(2)*B*L<UU(p)*p && B<p && 0<z && z<p))
        throw std::invalid_argument("the reduced arcs must be disjoint");
    if (B>=m.mu.size()) throw std::invalid_argument("Mertens table too short");
    const U width=L/p+1;
    const U cut=std::min(B,std::max(width,U(std::sqrt(static_cast<double>(B)/8.0))));
    I total=0;
    // Small squarefree divisors: count modular intervals by Euclidean floor sums.
    for (U d=1;d<=cut;++d) {
        if (!m.mu[d]) continue;
        const U n=B/d,t=L/d,q=t/p,s=t%p;
        const U hits=2*q*n+count_below(n,p,z,s)+count_below(n,p,p-z,s);
        total += m.mu[d]*I(hits);
    }
    // Large divisors force |w/d|<p. Reverse the order of summation so that
    // all d in an interval are replaced by one Mertens difference.
    U r=0;
    for (U v=1;v<=B/(cut+1);++v) {
        r+=z;
        if (r>=p) r-=p;
        assert(r);
        const U lim=B/v;
        for (U u:{r,p-r}) {
            const U hi=std::min(lim,L/u);
            if (hi>cut) total+=m.prefix[hi]-m.prefix[cut];
        }
    }
    if (total<0 || U(total)>p) throw std::logic_error("invalid population");
    return U(total);
}

U exposure(U B,U p,U z,U width,const Mertens& m) {
    return exposure_limit(B,p,z,width*p-1,m);
}

U curved_limit(U p,U c,U b) {
    const UU target=(UU(2)*p*p+UU(b)*b*(UU(c)*c-1)-1)/2;
    U root=static_cast<U>(std::sqrt(static_cast<long double>(target)));
    while (UU(root+1)*(root+1)<=target) ++root;
    while (UU(root)*root>target) --root;
    return root;
}

std::pair<U,U> bracket(U B,U p,U c,U z,U bins,const Mertens& m) {
    U prev=0,old_limit=curved_limit(p,c,0),diagonal=0,lower=0,upper=0;
    for (U i=1;i<=bins;++i) {
        const U b=B*i/bins,limit=curved_limit(p,c,b);
        const U left=exposure_limit(b,p,z,old_limit,m);
        const U right=exposure_limit(prev,p,z,limit,m);
        const U next=exposure_limit(b,p,z,limit,m);
        assert(left>=diagonal && next>=right);
        lower+=left-diagonal;
        upper+=next-right;
        prev=b; old_limit=limit; diagonal=next;
    }
    assert(lower<=upper && upper<=p);
    return {lower,upper};
}

U brute(U B,U p,U z,U width) {
    U count=0;
    for (U k=0;k<p;++k) {
        const U y=z+k*p;
        bool inside=false;
        for (U b=1;b<=B;++b) {
            const U t=b*y%(p*p);
            if (std::min(t,p*p-t)<width*p) inside=true;
        }
        count+=inside;
    }
    return count;
}

int main(int argc,char** argv) {
    std::ios::sync_with_stdio(false);
    if (argc==2 && std::string(argv[1])=="check") {
        const Mertens m(300);
        U cases=0;
        for (U p:{31,97,193,257,1009}) {
            for (U z:{1,3,7,11,23}) {
                for (U width:{1,2,4,8}) {
                    for (U B:{1,2,7,17,37,93,187,269}) {
                        if (B>=p || 2*width*B>=p) continue;
                        assert(exposure(B,p,z,width,m)==brute(B,p,z,width));
                        ++cases;
                    }
                }
            }
        }
        U curved_cases=0;
        for (U p:{31,97,193,257}) for (U c:{7,11,15,21}) for (U z:{1,8,13,22}) {
            const U B=std::sqrt(2.0*p*p/(c*c-1));
            U actual=0;
            for (U k=0;k<p;++k) {
                bool inside=false;
                for (U b=1;b<=B;++b) {
                    const U r=b*(z+k*p)%(p*p);
                    if (std::min(r,p*p-r)<=curved_limit(p,c,b)) inside=true;
                }
                actual+=inside;
            }
            for (U n:{1,3,11,32}) {
                const auto [low,high]=bracket(B,p,c,z,n,m);
                assert(low<=actual && actual<=high);
                ++curved_cases;
            }
        }
        std::cout<<"brute curved bracket cases "<<curved_cases<<'\n';
        std::cout << "brute model cases " << cases << '\n';
        return 0;
    }
    const U bins=(argc==3 && std::string(argv[1])=="curved")?std::stoull(argv[2]):0;
    const Mertens m(4'300'000);
    U x,c,p,z,B,band,den,curved;
    while(std::cin>>x>>c>>p>>z>>B>>band>>den>>curved) {
        std::cout<<x<<' '<<c<<' '<<p;
        if (bins) {
            const auto [low,high]=bracket(B,p,c,z,bins,m);
            std::cout<<' '<<low<<' '<<high<<'\n';
            continue;
        }
        for (U width:{1,4,16,64,256}) {
            const U population=exposure(B,p,z,width,m);
            std::cout<<' '<<population;
        }
        std::cout<<'\n';
    }
    if (!std::cin.eof()) throw std::runtime_error("malformed input");
}
