#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using U=std::uint64_t;
using W=__uint128_t;

// All ordinary field operations have prime modulus p<2^32.
U power(U a,U n,U p) {
    U v=1;
    while(n) { if(n&1) v=v*a%p; a=a*a%p; n>>=1; }
    return v;
}
U inv(U a,U p) {
    std::int64_t x=0,y=1,r=p,s=a;
    while(s) {
        auto q=r/s;
        auto r1=r-q*s; r=s; s=r1;
        auto x1=x-q*y; x=y; y=x1;
    }
    return x<0 ? p+x : x;
}
struct Complex { U x, y; };
Complex times(Complex a, Complex b,U p) {
    return {(a.x*b.x%p + p-a.y*b.y%p)%p,(a.x*b.y%p+a.y*b.x%p)%p};
}
Complex cpow(Complex a,U n,U p) {
    Complex v{1,0};
    while(n) { if(n&1) v=times(v,a,p); a=times(a,a,p); n>>=1; }
    return v;
}
U first_cos(U p) {
    if(p%32==1) {
        U a=2;
        while(power(a,(p-1)/2,p)==1) ++a;
        U u=power(a,(p-1)/32,p);
        U tr=(u+inv(u,p))%p;
        return (tr+((tr&1)?p:0))/2;
    }
    U a=1;
    while(power((a*a+1)%p,(p-1)/2,p)==1) ++a;
    U denom=inv((a*a+1)%p,p);
    Complex v{((a*a-1)%p)*denom%p,(2*a%p)*denom%p};
    return cpow(v,(p+1)/32,p).x;
}
// h = (x^4-16x²+16)²-128(x²-1)², independent of Horner/derivative.
U heval(U x,U m) {
    U w=W(x)*x%m;
    U a=(W(w)*w%m + W(16) + m - W(16)*w%m)%m;
    U b=(W(w)+m-1)%m;
    U v=W(a)*a%m;
    U z=128*(W(b)*b%m)%m;
    return (W(v)+m-z)%m;
}

struct Report { U count=0,x=1,p=0; };
void inspect(U p,Report &stat) {
    U m=p*p, c=first_cos(p);
    U twice_cos2=(4*(c*c%p)+p-2)%p;
    U prev=c;
    for(int e=1;e<=7;e+=2) {
        U r=inv(c,p);
        U val=heval(r,m);
        if(val%p) std::abort();
        // Direct difference quotient gives h'(r) mod p.
        U a=heval(r+p,m);
        U slope=((W(a)+m-val)%m)/p;
        U j=(p-val/p)*inv(slope,p)%p;
        U z=r+j*p;
        if(!(z&1)) z=m-z;
        if(heval(z,m)) std::abort();
        if(z>=3 && W(p)*stat.x>W(stat.p)*z) { stat.x=z; stat.p=p; }
        U next=(twice_cos2*c%p+p-prev)%p;
        prev=c; c=next;
    }
    ++stat.count;
}

int main(int argc,char **argv) {
    U hi=argc>1?std::strtoull(argv[1],nullptr,10):10000000;
    if(hi>4294967295ULL) return 1;
    std::vector<U> small;
    for(U v=3;v*v<=hi;v+=2) {
        bool ok=true;
        for(U d:small) { if(d*d>v) break; if(v%d==0) {ok=false;break;} }
        if(ok) small.push_back(v);
    }
    std::vector<U> inv32;
    for(U d:small) inv32.push_back(inv(32%d,d));
    const U B=1<<16;
    Report result;
    for(int sign: {-1,1}) {
        U maxk=(hi-sign)/32;
        for(U lo=1;lo<=maxk;lo+=B) {
            U end=std::min(lo+B-1,maxk);
            std::vector<char> good(end-lo+1, 1);
            for(std::size_t i=0;i<small.size();++i) {
                U d=small[i],target=sign<0?inv32[i]:d-inv32[i];
                U min_k=std::max(lo,(d*d+31-sign)/32);
                if(min_k>end && lo<(d*d+31-sign)/32) break;
                U first=min_k+(target+d-min_k%d)%d;
                for(U k=first;k<=end;k+=d) good[k-lo]=0;
            }
            for(U k=lo;k<=end;++k) if(good[k-lo]) inspect(32*k+sign,result);
        }
    }
    std::cout<<"checked="<<result.count<<" max_p/c="<<result.p<<"/"<<result.x<<"\n";
}
