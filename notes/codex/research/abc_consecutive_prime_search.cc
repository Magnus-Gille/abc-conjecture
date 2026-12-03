#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
using U64 = std::uint64_t;
using U128 = unsigned __int128;

U64 modpow(U64 base, U64 exponent, U64 p) {
    U64 ans = 1;
    for (; exponent != 0; exponent >>= 1) {
        if (exponent & 1) ans = ans * base % p;
        base = base * base % p;
    }
    return ans;
}

struct SquareRoots {
    U64 p, odd, nonresidue = 0;
    int two = 0;
    explicit SquareRoots(U64 prime): p(prime), odd(p - 1) {
        while (!(odd & 1)) {
            odd >>= 1;
            ++two;
        }
        if (two > 1) {
            for (U64 t = 2; !nonresidue; ++t) {
                if (modpow(t, (p-1)/2, p) == p-1) nonresidue = modpow(t, odd, p);
            }
        }
    }
    U64 operator()(U64 a) const {
        assert(a > 0);
        if (two == 1) {
            U64 ans = modpow(a, (p+1)/4, p);
            assert(ans*ans % p == a);
            return ans;
        }
        int m = two;
        U64 c = nonresidue, t = modpow(a, odd, p), ans = modpow(a, (odd+1)/2, p);
        while (t != 1) {
            int i = 1;
            for (U64 u = t*t % p; u != 1; u = u*u % p) ++i;
            assert(i < m);
            U64 b = modpow(c, U64(1) << (m-i-1), p);
            ans = ans*b % p;
            c = b*b % p;
            t = t*c % p;
            m = i;
        }
        assert(ans*ans % p == a);
        return ans;
    }
};

U64 value_mod(U64 t, int j, U64 q) {
    U64 a = t, b = t + 1;
    for (int i = 0; i < j; ++i) {
        U64 difference = (a + q - b) % q;
        U64 next_a = U128(4) * a * b % q;
        b = U128(difference) * difference % q;
        a = next_a;
    }
    return (a + q - b) % q;
}

int main(int argc, char **argv) {
    U64 cutoff = argc > 1 ? std::strtoull(argv[1], nullptr, 10) : 100000000;
    assert(cutoff >= 31 && cutoff <= 1000000000);
    const int first_layer = argc > 2 ? std::atoi(argv[2]) : 3;
    assert(first_layer == 2 || first_layer == 3);
    const U64 first_modulus = U64(1) << (first_layer + 2);
    U64 base_limit = 1;
    while (base_limit * base_limit < cutoff) ++base_limit;
    std::vector<char> base(base_limit + 1, true);
    std::vector<U64> base_primes;
    for (U64 p = 3; p <= base_limit; p += 2) {
        if (!base[p]) continue;
        base_primes.push_back(p);
        for (U64 m = p*p; m <= base_limit; m += 2*p) base[m] = false;
    }
    const U64 block = 1 << 20;
    U64 tested[5] = {}, hits[5] = {};
    for (U64 low = 3; low <= cutoff; low += 2*block) {
        U64 count = std::min(block, (cutoff-low)/2+1);
        U64 high = low+2*(count-1);
        std::vector<char> flags(count, true);
        for (U64 p: base_primes) {
            if (p*p > high) break;
            U64 first = std::max(p*p, ((low+p-1)/p)*p);
            if (!(first & 1)) first += p;
            for (U64 i = (first-low)/2; i < count; i += p) flags[i] = false;
        }
        for (U64 i = 0; i < count; ++i) {
            U64 p = low+2*i;
            if (!flags[i] || (p % first_modulus != 1 && p % first_modulus != first_modulus-1)) continue;
            int depth = 2;
            if (p % 32 == 1 || p % 32 == 31) depth = 3;
            if (p % 64 == 1 || p % 64 == 63) depth = 4;
            SquareRoots root(p);
            std::vector<U64> traces{0};
            for (int j = 1; j <= depth; ++j) {
                std::vector<U64> next;
                for (U64 prev: traces) {
                    U64 s = root((prev+2) % p);
                    next.push_back(s);
                    next.push_back(p-s);
                }
                traces = std::move(next);
                if (j < first_layer) continue;
                for (U64 s: traces) {
                    U64 seed = (modpow(s, p-2, p) + (p-1)/2) % p;
                    assert(seed != 0);
                    ++tested[j];
                    if (value_mod(seed, j, p*p) == 0) {
                        ++hits[j];
                        std::cout << "layer=" << j << " t=" << seed << " prime=" << p << '\n';
                    }
                }
            }
        }
    }
    for (int j = first_layer; j <= 4; ++j) {
        std::cout << "layer=" << j << " eligible roots tested=" << tested[j]
                  << " hits=" << hits[j] << " p_cutoff=" << cutoff << '\n';
    }
}
