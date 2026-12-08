#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>

int main() {
    constexpr uint32_t max_support=372759372;
    constexpr uint32_t prime_cap=19308;
    static_assert(uint64_t(prime_cap)*prime_cap>max_support);
    std::vector<bool> composite(prime_cap+1, false);
    std::vector<uint32_t> primes;
    for (uint32_t i=2; i<=prime_cap; ++i) {
        if (composite[i]) continue;
        primes.push_back(i);
        if (i<=prime_cap/i)
            for (auto j=i*i; j<=prime_cap; j+=i) composite[j]=true;
    }
    std::vector<uint32_t> cofactor(500000);
    std::vector<uint8_t> omega(500000);
    std::vector<uint8_t> squareful(500000);
    uint64_t all_squarefree=0, all_cores=0;
    puts("first\tlast\tsquarefree_supports\tcores_scanned");
    for (uint32_t first=1; first<=max_support;) {
        const uint32_t last=std::min(max_support, first+(first<=1000000 ? 100000 : 500000)-1);
        const uint32_t size=last-first+1;
        for (uint32_t k=0;k<size;++k) cofactor[k]=first+k;
        std::fill_n(omega.begin(),size,0);
        std::fill_n(squareful.begin(),size,0);
        for (uint32_t p:primes) {
            const uint32_t square=p*p;
            if(square>last) break;
            for (uint32_t j=(first+p-1)/p*p; j<=last; j+=p) {
                cofactor[j-first]/=p;
                ++omega[j-first];
            }
            for (uint32_t j=(first+square-1)/square*square; j<=last; j+=square)
                squareful[j-first]=1;
        }
        uint64_t supports=0, cores=0;
        for (uint32_t k=(first==1);k<size;++k) if (!squareful[k]) {
            ++supports;
            cores+=uint64_t(1)<<(2*(omega[k]+(cofactor[k]>1)));
        }
        printf("%u\t%u\t%llu\t%llu\n", first,last,
               (unsigned long long)supports,(unsigned long long)cores);
        all_squarefree+=supports;
        all_cores+=cores;
        first=last+1;
    }
    fprintf(stderr,"total supports %llu cores %llu\n", (unsigned long long)all_squarefree,
            (unsigned long long)all_cores);
}
