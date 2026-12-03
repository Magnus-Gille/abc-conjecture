#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using U = std::uint64_t;
using Wide = __uint128_t;

// In the finite-field operations the modulus is less than 2^32.
U pow_mod(U a, U n, U p) {
    U x = 1;
    while (n) {
        if (n & 1) x = x*a%p;
        a = a*a%p;
        n >>= 1;
    }
    return x;
}

// On p^2 use 128-bit multiplication, including in the Horner additions.
U octic(U x, U mod) {
    U u = Wide(x)*x%mod;
    U a = (Wide(u) + mod - 32)%mod;
    a = (Wide(a)*u+160)%mod;
    a = (Wide(a)*u + mod - 256)%mod;
    return (Wide(a)*u+128)%mod;
}

struct SquareRoot {
    U p, d, z = 0;
    int e = 0;
    SquareRoot(U prime) : p(prime), d(prime-1) {
        while (!(d&1)) { d >>= 1; ++e; }
        if (e>1) {
            U n=2; while (pow_mod(n,(p-1)/2,p)==1) ++n;
            z = pow_mod(n,d,p);
        }
    }
    U of(U a) const {
        if (e==1) return pow_mod(a,(p+1)/4,p);
        U v = pow_mod(a,(d+1)/2,p);
        U r = pow_mod(a,d,p);
        U k = z;
        int s=e;
        while (r!=1) {
            U t=r*r%p;
            int j=1;
            while(t!=1 && j<s) {t=t*t%p; ++j;}
            if(j==s) std::abort();
            U g=pow_mod(k,U(1)<<(s-j-1),p);
            v=v*g%p; k=g*g%p; r=r*k%p; s=j;
        }
        return v;
    }
};

U inverse(U a, U p) {
    // All quotients and intermediate signed Bezout coefficients fit in 64 bits.
    std::int64_t r=p,s=a,x=0,y=1;
    while (s) {
        std::int64_t q=r/s;
        auto next_r=r-q*s; r=s; s=next_r;
        auto next_x=x-q*y; x=y; y=next_x;
    }
    return x<0 ? p+x : x;
}

struct Record { U c = 1, p = 0; };

void examine(U p, U &odd_below_p, U &odd_below_2p, Record &best) {
    SquareRoot root(p);
    U trace[8]={0};
    std::size_t n=1;
    for (int level=0;level<3;++level) {
        for (std::size_t i=0;i<n;++i) {
            U a=root.of((2+trace[i])%p);
            trace[n+i]=p-a;
            trace[i]=a;
        }
        n*=2;
    }
    U p2=p*p;
    // The last four traces are the negatives of the first four, so H is even.
    for (std::size_t i=0;i<4;++i) {
        U a=2*inverse(trace[i],p)%p;
        U u=a*a%p;
        U der0=((u+p-24)%p*u%p+80)%p;
        U der1=(der0*u%p+p-(64%p))%p;
        U dh=(8*a%p)*der1%p;
        U z=octic(a,p2);
        if(z%p) std::abort();
        U j=(p-z/p)*inverse(dh,p)%p;
        U c=a+p*j;
        for(U x: {c,p2-c}) {
            if(x>=3 && (x&1) && Wide(p)*best.c>Wide(best.p)*x) {
                best={x,p};
            }
            if(x<2*p && (x&1) && x>=3) {
                if(octic(x,p2)!=0) std::abort();
                std::cout << "p=" << p << " c=" << x << " t=" << (x-1)/2 << std::endl;
                ++odd_below_2p;
                odd_below_p += (x<p);
            }
        }
    }
}
int main(int argc,char** argv) {
    U lim=argc>1?std::strtoull(argv[1],nullptr,10):10000000;
    if(lim>4294967295ULL) return 1;
    U r=std::sqrt(lim);
    std::vector<bool> small(r+1,true);
    std::vector<U> primes;
    for(U p=2;p<=r;++p) if(small[p]) {
        primes.push_back(p);
        for(U j=p*p;j<=r;j+=p) small[j]=false;
    }
    const U B=1<<20;
    U checked=0,odd_below_p=0,odd_below_2p=0;
    Record best;
    for(U lo=2;lo<=lim;lo+=B) {
        U hi=std::min(lo+B-1,lim);
        std::vector<unsigned char> flags(hi-lo+1,1);
        for(U p:primes) {
            if(p*p>hi) break;
            for(U j=std::max(p*p,((lo+p-1)/p)*p);j<=hi;j+=p) flags[j-lo]=0;
        }
        U first=lo/32*32;
        for(U k=first;k<=hi+1;k+=32) for(int off:{-1,1}) {
            if(k==0) continue;
            U p=k+off;
            if(p<lo||p>hi||!flags[p-lo]) continue;
            ++checked;
            examine(p,odd_below_p,odd_below_2p,best);
        }
    }
    std::cout<<"prime_limit="<<lim<<" split_primes="<<checked<<" roots="<<8*checked
             <<" odd_c<p="<<odd_below_p<<" odd_c<2p="<<odd_below_2p
             <<" max_p/c="<<best.p<<"/"<<best.c<<"\n";
}
