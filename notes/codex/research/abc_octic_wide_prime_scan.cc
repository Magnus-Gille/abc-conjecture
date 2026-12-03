// Search p^2 | h(2t+1) with 1 <= t < p, for selected prime intervals.
// C++17 with unsigned __int128. Usage: abc_octic_wide_prime_scan LO HI [dump]
// HI is excluded. No floating point arithmetic is used.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using U = std::uint64_t;
using Wide = unsigned __int128;
using SignedWide = __int128;

struct Mod {
    U p;

    U add(U a, U b) const {
        U result = a + b;
        return result >= p ? result-p : result;
    }

    U sub(U a, U b) const {
        return a >= b ? a-b : p-(b-a);
    }

    U mul(U a, U b) const {
        return Wide(a)*b % p;
    }

    U power(U base, U exponent) const {
        U result = 1;
        while (exponent != 0) {
            if (exponent & 1) result = mul(result,base);
            exponent >>= 1;
            if (exponent) base = mul(base,base);
        }
        return result;
    }

    U inverse(U a) const {
        U r = p, s = a;
        SignedWide x = 0, y = 1;
        while (s != 0) {
            U q = r/s, next_r = r%s;
            SignedWide next_x = x-SignedWide(q)*y;
            r = s;
            s = next_r;
            x = y;
            y = next_x;
        }
        assert(r == 1);
        return x < 0 ? x+p : x;
    }
};

int jacobi(U a, U q) {
    int result = 1;
    while (a != 0) {
        while (a % 2 == 0) {
            a /= 2;
            if (q % 8 == 3 || q % 8 == 5) result = -result;
        }
        if (a % 4 == 3 && q % 4 == 3) result = -result;
        U r = q % a;
        q = a;
        a = r;
    }
    return q == 1 ? result : 0;
}

struct Torus {
    U real, imaginary;
};

Torus torus_product(Mod m, Torus a, Torus b) {
    U real_product = m.mul(a.real,b.real);
    U imaginary_product = m.mul(a.imaginary,b.imaginary);
    U crossed = m.mul(m.add(a.real,a.imaginary),m.add(b.real,b.imaginary));
    return {m.sub(real_product,imaginary_product),
            m.sub(m.sub(crossed,real_product),imaginary_product)};
}

Torus torus_power(Mod m, Torus base, U exponent) {
    Torus result{1,0};
    while (exponent != 0) {
        if (exponent & 1) result = torus_product(m,result,base);
        exponent >>= 1;
        if (exponent) base = torus_product(m,base,base);
    }
    return result;
}

U primitive_trace(Mod m) {
    U p = m.p;
    if (p % 32 == 1) {
        U nonresidue = 2;
        while (jacobi(nonresidue,p) != -1) ++nonresidue;
        U root = m.power(nonresidue,(p-1)/32);
        return m.add(root,m.inverse(root));
    }
    assert(p % 32 == 31);
    // i^2=-1 and x=(a+i)/(a-i). Its half-power in the norm-one group
    // is the quadratic character of the norm a^2+1.
    U a = 1;
    U norm = m.add(m.mul(a,a),1);
    while (jacobi(norm,p) != -1) {
        ++a;
        norm = m.add(m.mul(a,a),1);
    }
    U inv_norm = m.inverse(norm);
    Torus base{m.mul(m.sub(m.mul(a,a),1),inv_norm),m.mul(m.add(a,a),inv_norm)};
    Torus root = torus_power(m,base,(p+1)/32);
    return m.add(root.real,root.real);
}

struct Digits {
    U low, high;
};

Digits from_integer(Mod m, U a) {
    return {a%m.p, a/m.p%m.p};
}

Digits add_digits(Mod m, Digits a, Digits b) {
    U sum = a.low+b.low;
    U high = m.add(a.high,b.high);
    if (sum >= m.p) return {sum-m.p,m.add(high,1)};
    return {sum,high};
}

Digits neg_digits(Mod m, Digits a) {
    if (a.low == 0) return {0,m.sub(0,a.high)};
    return {m.p-a.low,m.sub(m.p-1,a.high)};
}

Digits mul_digits(Mod m, Digits a, Digits b) {
    Wide bottom = Wide(a.low)*b.low;
    U carry = bottom/m.p;
    U high = m.add(carry,m.add(m.mul(a.low,b.high),m.mul(a.high,b.low)));
    return {U(bottom%m.p),high};
}

Digits octic(Mod m, U c) {
    Digits c0 = from_integer(m,c);
    Digits x = mul_digits(m,c0,c0);
    Digits a = add_digits(m,x,neg_digits(m,from_integer(m,32)));
    a = add_digits(m,mul_digits(m,a,x),from_integer(m,160));
    a = add_digits(m,mul_digits(m,a,x),neg_digits(m,from_integer(m,256)));
    return add_digits(m,mul_digits(m,a,x),from_integer(m,128));
}

struct Stats {
    U split = 0;
    U nonsplit = 0;
    U roots = 0;
    U hits = 0;
    U above_record = 0;
};

U octic_derivative(Mod m, U c) {
    U x = m.mul(c,c);
    U h = m.sub(x,24%m.p);
    h = m.add(m.mul(h,x),80%m.p);
    h = m.sub(m.mul(h,x),64%m.p);
    return m.mul(m.mul(8,c),h);
}

void examine(U p, Stats& stats, bool dump) {
    Mod m{p};
    if (p % 32 == 1) ++stats.split;
    else ++stats.nonsplit;
    U trace = primitive_trace(m);
    U even = m.sub(m.mul(trace,trace),2);
    std::array<U,4> odd{trace,m.sub(m.mul(even,trace),trace),0,0};
    for (std::size_t i = 2; i < odd.size(); ++i) {
        odd[i] = m.sub(m.mul(even,odd[i-1]),odd[i-2]);
    }
    // Batch-invert four traces with one inversion. The other four traces
    // are their negatives, by the primitive root's sixteenth power.
    std::array<U,5> prefix{1,0,0,0,0};
    for (std::size_t i = 0; i < odd.size(); ++i) {
        prefix[i+1] = m.mul(prefix[i],odd[i]);
    }
    U suffix = m.inverse(prefix.back());
    for (std::size_t i = odd.size(); i-- > 0;) {
        U inverse = m.mul(suffix,prefix[i]);
        suffix = m.mul(suffix,odd[i]);
        U c0 = m.add(inverse,inverse);
        for (U a: {c0,p-c0}) {
            U c = a % 2 ? a : a+p;
            assert(3 <= c && c < 2*p);
            Digits value = octic(m,c);
            assert(value.low == 0);
            ++stats.roots;
            if (dump) std::cout << "root " << p << ' ' << c << ' ' << value.high << '\n';
            U t = (c-1)/2;
            if (value.high == 0) {
                ++stats.hits;
                ++stats.above_record;
                std::cout << "hit p=" << p << " t=" << t << " c=" << c << '\n';
            }
            // Of the other odd representatives, only c+2p can beat the
            // previous record 31/54 for p/t. Taylor expansion gives its
            // high digit without recomputing the full octic modulo p^2.
            if (54*p > 31*(t+p)) {
                U derivative = octic_derivative(m,a);
                U next_high = m.add(value.high,m.add(derivative,derivative));
                if (dump) std::cout << "next " << p << ' ' << c+2*p << ' ' << next_high << '\n';
                if (next_high == 0) {
                    ++stats.above_record;
                    std::cout << "record p=" << p << " t=" << t+p << '\n';
                }
            }
        }
    }
}

struct SievePrime {
    U p, inverse_32;
};

std::vector<SievePrime> sieve_primes(U hi) {
    U limit = 1;
    while (limit*limit < hi) ++limit;
    std::vector<char> flags(limit+1,true);
    std::vector<SievePrime> result;
    for (U p = 3; p <= limit; p += 2) {
        if (!flags[p]) continue;
        result.push_back({p,Mod{p}.inverse(32%p)});
        for (U j = p*p; j <= limit; j += 2*p) flags[j] = false;
    }
    return result;
}

void scan(U lo, U hi, int sign, const std::vector<SievePrime>& base, Stats& stats, bool dump) {
    U k_min = (std::int64_t(lo)-sign+31)/32;
    U k_max = (std::int64_t(hi)-1-sign)/32;
    const U block = 1 << 20;
    for (U low = k_min; low <= k_max; low += block) {
        U high = std::min(low+block-1,k_max);
        std::vector<char> flags(high-low+1,true);
        for (const auto& sieve: base) {
            U p = sieve.p;
            if (p*p > U(std::int64_t(32*high)+sign)) break;
            U threshold = (std::int64_t(p*p)-sign+31)/32;
            U start = std::max(low,threshold);
            U residue = sign < 0 ? sieve.inverse_32 : p-sieve.inverse_32;
            U first = start+(residue+p-start%p)%p;
            for (U k = first; k <= high; k += p) flags[k-low] = false;
        }
        for (U k = low; k <= high; ++k) {
            if (flags[k-low]) examine(U(std::int64_t(32*k)+sign),stats,dump);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 3 || argc > 4) {
        std::cerr << "usage: abc_octic_wide_prime_scan LO HI [dump]\n";
        return 2;
    }
    U lo = std::strtoull(argv[1],nullptr,10);
    U hi = std::strtoull(argv[2],nullptr,10);
    bool dump = argc == 4;
    if (lo < 31 || hi <= lo || hi > (U(1)<<36)) {
        std::cerr << "require 31 <= LO < HI <= 2^36\n";
        return 2;
    }
    Stats stats;
    std::vector<SievePrime> base = sieve_primes(hi);
    scan(lo,hi,-1,base,stats,dump);
    scan(lo,hi,1,base,stats,dump);
    std::cout << "range [" << lo << ',' << hi << ") split=" << stats.split
              << " nonsplit=" << stats.nonsplit << " roots=" << stats.roots
              << " hits=" << stats.hits << " beats_31_over_54=" << stats.above_record << '\n';
}
