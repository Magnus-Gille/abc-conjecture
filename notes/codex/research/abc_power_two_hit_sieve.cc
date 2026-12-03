// Exact layer-square sieve for the all-hit consecutive family t=2^m-1.
// C++17 with unsigned __int128. Usage: abc_power_two_hit_sieve MAX_M [dump|classes]
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string_view>
#include <vector>

using U = std::uint64_t;
using Wide = unsigned __int128;
using Mask = std::uint8_t;

U mul(U a, U b, U modulus) {
    return Wide(a) * b % modulus;
}

U power(U a, U n, U modulus) {
    U result = 1;
    while (n) {
        if (n & 1) result = mul(result,a,modulus);
        n >>= 1;
        if (n) a = mul(a,a,modulus);
    }
    return result;
}

U subtract(U a, U b, U modulus) {
    return (a+modulus-b%modulus)%modulus;
}

struct SquareRoot {
    U p, odd, initial = 0;
    unsigned two = 0;
    explicit SquareRoot(U prime): p(prime), odd(p-1) {
        while (!(odd&1)) {
            odd >>= 1;
            ++two;
        }
        if (two > 1) {
            U z = 2;
            while (power(z,(p-1)/2,p) != p-1) ++z;
            initial = power(z,odd,p);
        }
    }

    U operator()(U a) const {
        assert(a > 0);
        if (two == 1) {
            U root = power(a,(p+1)/4,p);
            assert(mul(root,root,p) == a);
            return root;
        }
        unsigned m = two;
        U c = initial;
        U r = power(a,odd,p);
        U root = power(a,(odd+1)/2,p);
        while (r != 1) {
            unsigned i = 1;
            U square = mul(r,r,p);
            while (square != 1 && i < m) {
                square = mul(square,square,p);
                ++i;
            }
            assert(i < m);
            U step = power(c,U(1)<<(m-i-1),p);
            c = mul(step,step,p);
            r = mul(r,c,p);
            root = mul(root,step,p);
            m = i;
        }
        assert(mul(root,root,p) == a);
        return root;
    }
};

U layer(U c, unsigned j, U modulus) {
    U x = mul(c,c,modulus);
    if (j == 1) return subtract(x,2,modulus);
    if (j == 2) {
        U a = subtract(x,4,modulus);
        return subtract(mul(a,a,modulus),8,modulus);
    }
    U a = subtract(x,32,modulus);
    a = (mul(a,x,modulus)+160)%modulus;
    a = subtract(mul(a,x,modulus),256,modulus);
    return (mul(a,x,modulus)+128)%modulus;
}

struct Root {
    unsigned stage;
    U residue;
};

std::vector<Root> roots(U p) {
    unsigned max_stage = 1;
    if (p%16 == 1 || p%16 == 15) max_stage = 2;
    if (p%32 == 1 || p%32 == 31) max_stage = 3;
    U p2 = p*p;
    SquareRoot square_root(p);
    std::vector<U> traces{0};
    std::vector<Root> result;
    for (unsigned j = 1; j <= max_stage; ++j) {
        std::vector<U> next;
        for (U previous: traces) {
            U s = square_root((previous+2)%p);
            next.push_back(s);
            next.push_back(p-s);
        }
        for (U s: next) {
            U c = 2*power(s,p-2,p)%p;
            U value = layer(c,j,p2);
            U other = layer(c+p,j,p2);
            assert(value%p == 0 && other%p == 0);
            U derivative = subtract(other/p,value/p,p);
            assert(derivative != 0);
            U lift = c+p*mul(subtract(0,value/p,p),power(derivative,p-2,p),p);
            assert(layer(lift,j,p2) == 0);
            result.push_back({j,lift});
        }
        traces = std::move(next);
    }
    return result;
}

void prime_sieve(U limit, std::vector<std::uint32_t>& smallest, std::vector<U>& primes) {
    for (U p = 2; p <= limit; ++p) {
        if (smallest[p]) continue;
        smallest[p] = p;
        primes.push_back(p);
        for (U n = p*p; n <= limit; n += p) {
            if (!smallest[n]) smallest[n] = p;
        }
    }
}

U order(U p, const std::vector<std::uint32_t>& smallest) {
    U result = p-1;
    U residual = result;
    while (residual > 1) {
        U q = smallest[residual];
        while (result%q == 0 && power(2,result/q,p) == 1) result /= q;
        while (residual%q == 0) residual /= q;
    }
    return result;
}

// p has a unique epoch, so no p-sized table reset is needed per prime.
struct LogTable {
    std::vector<std::uint32_t> epoch, baby;
    U p = 0, r = 0, stride = 0, giant = 0;
    explicit LogTable(U limit): epoch(limit+1), baby(limit+1) {}

    void initialize(U prime, U rank) {
        p = prime;
        r = rank;
        stride = 1;
        while (stride*stride < r) ++stride;
        U value = 1;
        for (U j = 0; j < stride; ++j) {
            epoch[value] = p;
            baby[value] = j;
            value = 2*value%p;
        }
        giant = power(value,p-2,p);
    }

    U operator()(U target) const {
        if (power(target,r,p) != 1) return r;
        for (U i = 0; i*stride < r; ++i) {
            if (epoch[target] == p && i*stride+baby[target] < r) {
                return i*stride+baby[target];
            }
            target = target*giant%p;
        }
        std::abort();
    }
};

struct Census {
    std::vector<Mask> fixed, moving, nonwieferich_moving;
    std::vector<U> largest_mark;
    U classes = 0;
    U nonwieferich_classes = 0;
    U wieferich_classes = 0;
    explicit Census(U limit): fixed(limit+1), moving(limit+1), nonwieferich_moving(limit+1),
        largest_mark(limit+1) {}
};

void visit_prime(U p, U limit, const std::vector<std::uint32_t>& smallest,
                 LogTable& log_table, Census& census, bool dump) {
    U p2 = p*p;
    bool w = power(2,p-1,p2) == 1;
    if (w) std::cout << "Wieferich " << p << '\n';
    if (p%8 != 1 && p%8 != 7) return;
    U r = order(p,smallest);
    U u = power(2,r,p2);
    assert(u%p == 1 && (u == 1) == w);
    log_table.initialize(p,r);
    for (Root root: roots(p)) {
        U target = (root.residue+1)%p2;
        U exponent = log_table(target%p);
        if (exponent == r) continue;
        U residue = (exponent+r-1)%r;
        U current = power(2,residue+1,p2);
        U period = r;
        if (w) {
            if (current != target) continue;
            ++census.wieferich_classes;
        } else {
            assert(current%p == target%p);
            U correction = subtract(target/p,current/p,p);
            U derivative = mul(current%p,u/p,p);
            assert(derivative != 0);
            residue += r*mul(correction,power(derivative,p-2,p),p);
            period *= p;
            ++census.nonwieferich_classes;
        }
        assert(power(2,residue+1,p2) == target);
        assert(residue < period);
        ++census.classes;
        Mask bit = Mask(1) << (root.stage-1);
        if (dump) std::cout << "class " << p << ' ' << root.stage << ' ' << residue << ' ' << period << '\n';
        for (U m = residue ? residue : period; m <= limit; m += period) {
            census.fixed[m] |= bit;
            if (p <= m) {
                census.moving[m] |= bit;
                census.largest_mark[m] = std::max(census.largest_mark[m],p);
                if (!w) census.nonwieferich_moving[m] |= bit;
            }
        }
    }
}

U certified_base_excess(U m, const std::vector<std::uint32_t>& smallest) {
    U factor = 1;
    for (U residual = m; residual > 1;) {
        U p = smallest[residual];
        U pp = 1;
        do {
            pp *= p;
            residual /= p;
        } while (residual%p == 0);
        if (p > 2 && power(2,m,p) == 1) factor *= pp;
    }
    return factor;
}

int main(int argc, char **argv) {
    if (argc < 2 || argc > 3) return 2;
    U limit = std::strtoull(argv[1],nullptr,10);
    const std::string_view mode = argc == 3 ? argv[2] : "";
    const bool dump = mode == "dump";
    if (!mode.empty() && !dump && mode != "classes") return 2;
    if (limit < 3 || limit > 10000000) return 2;
    std::vector<std::uint32_t> smallest(limit+1);
    std::vector<U> primes;
    prime_sieve(limit,smallest,primes);
    LogTable log_table(limit);
    Census census(limit);
    for (U p: primes) {
        if (p != 2) visit_prime(p,limit,smallest,log_table,census,!mode.empty());
    }
    std::array<U,8> fixed{}, moving{}, nonwieferich{};
    U witness = 0;
    U max_mark = 0;
    U best_base = 0, best_m = 0;
    for (U m = 1; m <= limit; ++m) {
        ++fixed[census.fixed[m]];
        ++moving[census.moving[m]];
        ++nonwieferich[census.nonwieferich_moving[m]];
        if (!census.fixed[m]) {
            witness = m;
            if (m > limit/2) {
                U factor = certified_base_excess(m,smallest);
                if (factor >= best_base) {
                    best_base = factor;
                    best_m = m;
                }
            }
        }
        max_mark = std::max(max_mark,census.largest_mark[m]);
        if (dump) std::cout << "seed " << m << ' ' << unsigned(census.fixed[m]) << ' '
                            << unsigned(census.moving[m]) << '\n';
    }
    std::cout << "M=" << limit << " primes=" << primes.size() << " classes=" << census.classes
              << " class_nw=" << census.nonwieferich_classes << " class_w=" << census.wieferich_classes
              << " largest fixed-cut survivor=" << witness << " largest moving marked prime=" << max_mark << '\n';
    std::cout << "best top-half base certificate m=" << best_m << " K=" << best_base << '\n';
    for (std::size_t i = 0; i < fixed.size(); ++i) {
        std::cout << "mask=" << i << " fixed=" << fixed[i] << " moving=" << moving[i]
                  << " moving_nonwieferich=" << nonwieferich[i] << '\n';
    }
}
