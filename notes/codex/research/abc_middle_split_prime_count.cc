// Independent count of primes congruent to +1 and -1 modulo 32.
// Operates on floor(N/i) blocks, without enumerating the primes near N.
#include <array>
#include <charconv>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string_view>
#include <vector>

using Integer = std::int64_t;
using Residues = std::array<Integer, 16>;

Residues prime_counts(Integer n) {
    Integer root = std::sqrt(static_cast<long double>(n));
    while ((root + 1) * (root + 1) <= n) ++root;
    while (root * root > n) --root;

    std::vector<Integer> values;
    for (Integer i = 1; i <= n;) {
        const Integer v = n / i;
        values.push_back(v);
        i = n / v + 1;
    }
    const Integer count = values.size();
    auto index = [&](Integer v) { return v <= root ? count - v : n / v - 1; };

    // Initially every odd integer starting with 3 survives.
    std::vector<Residues> cells(count);
    for (Integer k = 0; k < count; ++k) {
        for (int i = 0; i < 16; ++i)
            cells[k][i] = (values[k] + 31 - 2*i) / 32;
        --cells[k][0];
    }
    std::vector<bool> prime(root + 1, true);
    for (Integer p = 3; p <= root; p += 2) {
        if (!prime[p]) continue;
        for (Integer j = p*p; j <= root; j += 2*p) prime[j] = false;

        std::array<int, 16> destination;
        for (int i = 0; i < 16; ++i) destination[i] = (p * (2*i+1) % 32) / 2;
        const Residues previous_primes = cells[index(p - 1)];
        for (Integer k = 0; k < count && values[k] >= p*p; ++k) {
            // Remove p times each prior survivor >= p. In descending v order
            // the quotient block v/p still holds its value from before p.
            const Residues& source = cells[index(values[k] / p)];
            for (int i = 0; i < 16; ++i)
                cells[k][destination[i]] -= source[i] - previous_primes[i];
        }
    }
    return cells.front();
}

int main(int argc, char** argv) {
    if (argc < 2) {
        std::cerr << "usage: split-prime-count N [N ...]\n";
        return 2;
    }
    for (int i = 1; i < argc; ++i) {
        const std::string_view input(argv[i]);
        Integer n = 0;
        const auto result = std::from_chars(input.data(), input.data() + input.size(), n);
        if (result.ec != std::errc{} || result.ptr != input.data() + input.size()
            || n < 1 || n > (Integer(1) << 38)) {
            std::cerr << "use an inclusive endpoint in 1..2^38 for this verification\n";
            return 2;
        }
        const Residues counts = prime_counts(n);
        std::cout << n << ' ' << counts[0] << ' ' << counts[15] << '\n';
    }
}
