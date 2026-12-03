// Exhaustive odd-place square-class mask table for the consecutive-seed octic.
// g++ -O3 -std=c++17 full_masks.cpp -o /tmp/full_masks && /tmp/full_masks
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::int64_t;
int mod(I a,int p){a%=p;return int(a<0?a+p:a);}
int power(I a,int n,int p){I b=1;while(n){if(n&1)b=b*a%p;a=a*a%p;n>>=1;}return int(b);}
using Pair=std::array<int,2>;
Pair mul(Pair a,Pair b,int p){return {mod(I(a[0])*b[0]-I(a[1])*b[1],p),mod(I(a[0])*b[1]+I(a[1])*b[0],p)};}
Pair power(Pair a,int n,int p){Pair b{1,0};while(n){if(n&1)b=mul(b,a,p);a=mul(a,a,p);n>>=1;}return b;}
int split_trace(int p){
 if(p%32==1){for(int a=2;a<p;++a){int z=power(a,(p-1)/32,p);if(power(z,16,p)==p-1)return (z+power(z,p-2,p))%p;}}
 else{for(int a=1;a<p;++a){int inv=power((I(a)*a+1)%p,p-2,p);Pair u{mod((I(a)*a-1)*inv,p),mod(2LL*a*inv,p)};Pair z=power(u,(p+1)/32,p);if(power(z,16,p)==Pair{p-1,0})return (2*z[0])%p;}}
 assert(false);return 0;
}
int h(int x,int p){I u=I(x)*x%p;return mod((((((u-32)*u%p+160)*u)%p-256)*u)%p+128,p);}
int main(){
 constexpr int bound=769*769;
 std::vector<bool> isprime(bound+1,true);isprime[0]=isprime[1]=false;
 for(int l=2;l*l<=bound;++l)if(isprime[l])for(int j=l*l;j<=bound;j+=l)isprime[j]=false;
 std::array<int,9> checked{};
 for(int p=3;p<=bound;++p){if(!isprime[p])continue;
  int f=1,pp=p%32;while(pp!=1 && pp!=31){pp=pp*(p%32)%32;++f;}int g=8/f;
  int absbound=8*(1<<(g-1))-((1<<g)-1);if(p>absbound*absbound)continue;
  ++checked[g];std::vector<unsigned char> square(p);int t=0;
  for(int j=0;j<=p/2;++j){square[t]=1;t+=2*j+1;if(t>=p)t-=p;}
  std::array<int,8> roots{},vals{};int sqrt2=0;
  if(f==1){int s=split_trace(p);for(int i=0;i<8;i++){roots[i]=2*power(s,p-2,p)%p;assert(h(roots[i],p)==0);for(int j=0;j<i;j++)assert(roots[j]!=roots[i]);s=mod((I(s)*s%p-3)*s,p);}}
  if(f==2){int ct=0;for(int u=0;u<p;u++)if(mod(((((I(u)-32)*u%p+160)*u%p-256)*u)%p+128,p)==0){assert(ct<4);roots[ct++]=u;}assert(ct==4);}
  if(f==4){while(I(sqrt2)*sqrt2%p!=2)++sqrt2;}
  std::array<bool,256> seen{};int nseen=0;
  for(int c=0;c<p&&nseen<(1<<g);++c){
   if(f==1)for(int j=0;j<g;j++){int t=c-roots[j];vals[j]=t<0?t+p:t;}
   if(f==2)for(int j=0;j<g;j++)vals[j]=mod(I(c)*c-roots[j],p);
   if(f==4){I u=I(c)*c%p;I a=(u*u-16*u+16)%p,b=8*(u-1);vals[0]=mod(a+b*sqrt2,p);vals[1]=mod(a-b*sqrt2,p);}
   if(f==8)vals[0]=h(c,p);
   int mask=0,zero=0;for(int j=0;j<g;j++){if(!square[vals[j]])mask|=1<<j;if(vals[j]==0){assert(!zero);zero=1<<j;}}
   for(int m:{mask,mask|zero})if(!seen[m]){seen[m]=true;++nseen;}
  }
  if(nseen<(1<<g))std::cout<<p<<' '<<g<<' '<<nseen<<'\n';
 }
 std::cerr<<"tested with g=1,2,4,8: "<<checked[1]<<' '<<checked[2]<<' '<<checked[4]<<' '<<checked[8]<<'\n';
}
