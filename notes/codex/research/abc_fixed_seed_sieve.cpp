#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

// g++ -O3 -std=c++17 fixed_seed_sieve.cpp -lgmpxx -lgmp -o sieve
// Scan every odd prime in the two allowed classes for layers j>=first.
// Uses only ord(u)=2^(j+2), u=w^2. Ignores the extra (3/p) filter by design.
using U = unsigned long;
using W = unsigned __int128;
U square(U x, U p) { return W(x)*x%p; }
U next_d(U c2,U d,U p) { U v=square(d,p); return (c2+2*p-2*v)%p; }
struct Pair { U p, kinv; };
int main(int argc, char **argv){
 if(argc!=3){std::cerr<<"usage: sieve bound first_layer\n";return 2;}
 U bound=std::stoul(argv[1]); int first=std::stoi(argv[2]);
 if(first<0 || first>14 || bound>=(1UL<<60) || bound<4) return 2;
 const U step=1UL<<(3+first), segment=1UL<<22;
 U root=std::sqrt((long double)bound);
 while((root+1)*(root+1)<=bound)++root;
 std::vector<char> composite(root+1);
 std::vector<Pair> sievers;
 for(U l=3;l<=root;l+=2)if(!composite[l]){
  for(U k=l*l;k<=root;k+=2*l)composite[k]=true;
  U inv=1;for(int i=0;i<3+first;++i)inv=(inv+(inv%2)*l)/2;
  sievers.push_back({l,inv});
 }
 mpz_class C=9,D=-7;
 for(int i=0;i<first;++i){C=C*C; D=C-2*D*D;}
 U tested=0, layer_tests=0, hits=0, repeats=0;
 for(int sign: {-1,1}){
  U total_k=(bound-sign)/step;
  std::vector<char> excluded(segment);
  for(U lo=1;lo<=total_k;lo+=segment){
   U hi=std::min(total_k+1,lo+segment);
   std::fill(excluded.begin(),excluded.begin()+hi-lo,0);
   U high_p=(hi-1)*step+sign;
   for(auto [l,inv]:sievers){
    if(l*l>high_p)break;
    U residue=sign==-1?inv:l-inv;
    U k=lo+(residue+l-lo%l)%l;
    if(k*step+sign==l)k+=l;
    for(;k<hi;k+=l)excluded[k-lo]=1;
   }
   for(U k=lo;k<hi;++k)if(!excluded[k-lo]){
    U p=k*step+sign; if(p<5)continue; ++tested;
    int last=first+__builtin_ctzl(k);
    U c=mpz_fdiv_ui(C.get_mpz_t(),p),d=mpz_fdiv_ui(D.get_mpz_t(),p);
    for(int j=first;j<=last;++j){
     ++layer_tests;
     if(!d){
      ++hits;
      mpz_class square_mod=mpz_class(p)*p, cm=9,dm=-7;
      for(int h=0;h<j;++h){cm=cm*cm%square_mod;dm=(cm-2*dm*dm)%square_mod;}
      if(dm%p!=0){std::cerr<<"mismatch\n";return 3;}
      bool twice=dm==0;repeats+=twice;
      std::cout<<"hit "<<p<<" "<<j<<" "<<twice<<std::endl;break;
     }
     if(j<last){c=square(c,p);d=next_d(c,d,p);}
    }
   }
  }
 }
 std::cout<<"bound "<<bound<<" first "<<first<<" primes "<<tested<<" layer_tests "<<layer_tests<<" hits "<<hits<<" repeats "<<repeats<<"\n";
}
