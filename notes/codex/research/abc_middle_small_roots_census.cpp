// Enumerate the H=floor(sqrt(X)) moving-slope subclass, P=X^2 < p <= 2P.
// Build with g++ -O3 -std=c++17. Inputs are even exponents j, X=2^j.
// Output counts are representation counts up to the final "edges" column.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>

using I64 = std::int64_t;
using I128 = __int128_t;

I64 normalize(I64 x, I64 m) {
    I64 r = x % m;
    return r < 0 ? r + m : r;
}

I64 inverse_mod(I64 val, I64 m) {
    if (m == 1) return 0;
    I64 a = val, b = m, u = 1, v = 0;
    while (b != 0) {
        I64 q = a / b;
        I64 next_a = a - q*b, next_u = u - q*v;
        a = b; b = next_a; u = v; v = next_u;
    }
    if (a != 1) throw std::logic_error("nonunit in inverse_mod");
    return normalize(u, m);
}

I64 floor_root(I128 value) {
    I64 root = static_cast<I64>(std::sqrt(static_cast<long double>(value)));
    while (static_cast<I128>(root+1)*(root+1) <= value) ++root;
    while (static_cast<I128>(root)*root > value) --root;
    return root;
}

bool permitted_cofactor(I64 m) {
    int v2 = 0;
    while (m % 2 == 0) { m /= 2; ++v2; }
    if (v2 != 0 && v2 != 4 && v2 != 7) return false;
    for (I64 q = 3; q*q <= m; q += 2) {
        if (m % q != 0) continue;
        if (q % 16 != 1 && q % 16 != 15) return false;
        while (m % q == 0) m /= q;
    }
    return m == 1 || m % 16 == 1 || m % 16 == 15;
}

bool trial_prime(I64 p) {
    if (p % 2 == 0) return p == 2;
    for (I64 q = 3; q <= p/q; q += 2) {
        if (p % q == 0) return false;
    }
    return p > 1;
}

void census(int j) {
    if (j < 4 || j > 30 || j % 2 != 0)
        throw std::invalid_argument("use an even exponent between 4 and 30");
    const I64 X = I64(1) << j, H = I64(1) << (j/2), P = X * X;
    std::vector<I64> possible_m;
    // 1+32+160+256+128=577; H^4=P.
    for (I64 m = 1; m <= 577; ++m)
        if (permitted_cofactor(m)) possible_m.push_back(m);

    I64 primitive = 0, central = 0, split = 0, second_digit = 0, square_input = 0;
    std::set<std::pair<I64, I64>> edges;
    for (I64 a = 1; a <= H; ++a) {
        I128 a2 = I128(a)*a, a3 = a2*a, a4 = a3*a;
        for (I64 e = -H; e <= H; ++e) {
            if (std::gcd(a, e) != 1) continue;
            ++primitive;
            I128 e2 = I128(e)*e, e3 = e2*e;
            I128 G = e2*e2 - 32*a*e3 + 160*a2*e2 - 256*a3*e + 128*a4;
            I128 derivative = 4*e3 - 96*a*e2 + 320*a2*e - 256*a3;
            I128 abs_G = G < 0 ? -G : G;
            if (abs_G <= P) continue;
            // P < |G|/|m| <= 2P, so lower <= |m| <= upper.
            I64 lower = static_cast<I64>((abs_G + 2*P-1)/(2*P));
            I64 upper = static_cast<I64>((abs_G-1)/P);
            I64 inverse = -1;
            for (auto it = std::lower_bound(possible_m.begin(), possible_m.end(), lower);
                 it != possible_m.end() && *it <= upper; ++it) {
                I64 abs_m = *it;
                if (abs_G % abs_m != 0) continue;
                I64 m = G > 0 ? abs_m : -abs_m, p = static_cast<I64>(abs_G/abs_m);
                ++central;
                if (p % 32 != 1 && p % 32 != 31) continue;
                ++split;
                if (inverse < 0)
                    inverse = inverse_mod(normalize(static_cast<I64>(e3 % a), a), a);
                I64 r = normalize(-m*inverse, a);
                // b=(a*c^2-e)/p is positive and at most 4a+1.
                for (I64 b = r ? r : a; b <= 4*a+1; b += a) {
                    if (std::gcd(a, b) != 1 || (m+b*derivative) % p != 0) continue;
                    ++second_digit;
                    I128 n = e + I128(b)*p;
                    if (n <= 0 || n % a != 0) continue;
                    I128 c2 = n/a;
                    I64 c = floor_root(c2);
                    if (I128(c)*c != c2 || c <= X || c > 2*X || c % 2 == 0) continue;
                    ++square_input;
                    if (trial_prime(p)) edges.emplace(c,p);
                }
            }
        }
    }
    std::cout << X << ',' << H << ',' << P << ',' << 2*P << ',' << primitive << ','
              << central << ',' << split << ',' << second_digit << ',' << square_input
              << ',' << edges.size() << '\n' << std::flush;
    for (auto [c,p] : edges) std::cerr << "edge " << c << " " << p << "\n";
}

int main(int argc, char **argv) {
    std::cout << "X,H,P,2P,primitive_ae,cofactor_quotients,split_class,second_digit_b,square_seed,edges\n";
    for (int i = 1; i < argc; ++i) census(std::stoi(argv[i]));
}
