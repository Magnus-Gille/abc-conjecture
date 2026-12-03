// Exact raw-distance and integer-digit pair census for a split prime band.
// Build from the repository root with the documented include directory.
#include "abc_middle_prime_census_as_include.inc"

#include <cmath>
#include <set>

namespace {
struct PairStats {
    U same_prime_digit = 0;
    U same_prime_short = 0;
    U same_prime_wide = 0;
    U hits = 0;
    U zero_digits = 0;
    std::vector<U> digits;
    std::vector<U> positions;
};

U close_pairs(std::vector<U>& values, U width) {
    std::sort(values.begin(), values.end());
    U total = 0;
    std::size_t first = 0;
    for (std::size_t last = 0; last < values.size(); ++last) {
        while (values[last] - values[first] > width) ++first;
        total += last - first;
    }
    return total;
}

void collect(U p, U short_width, U wide_width, PairStats& stats) {
    const Mod m{p};
    const auto roots = middle::roots(m);
    std::array<U, 8> digits;
    std::array<U, 8> representatives;
    for (std::size_t i = 0; i < roots.size(); ++i) {
        const Digits value = octic(m, roots[i]);
        if (value.low != 0) throw std::runtime_error("incorrect mod-p root");
        const U derivative = octic_derivative(m, roots[i]);
        if (derivative == 0) throw std::runtime_error("multiple mod-p root");
        digits[i] = m.mul(m.sub(0, value.high), m.inverse(derivative));
        representatives[i] = roots[i] + p * digits[i];
        const Digits checked = octic(m, representatives[i]);
        if (checked.low || checked.high) throw std::runtime_error("incorrect mod-p^2 root");
        if (digits[i] == 0) {
            ++stats.zero_digits;
            if (roots[i] % 2 && short_width < roots[i] && roots[i] <= 2 * short_width) ++stats.hits;
        }
        stats.digits.push_back(digits[i]);
        stats.positions.push_back(representatives[i]);
    }
    std::set<U> distinct(representatives.begin(), representatives.end());
    if (distinct.size() != representatives.size()) throw std::runtime_error("duplicated lift");
    for (std::size_t i = 0; i < roots.size(); ++i) {
        for (std::size_t j = i + 1; j < roots.size(); ++j) {
            const U distance = std::max(representatives[i], representatives[j]) -
                               std::min(representatives[i], representatives[j]);
            stats.same_prime_digit += digits[i] == digits[j];
            stats.same_prime_short += distance <= short_width;
            stats.same_prime_wide += distance <= wide_width;
        }
    }
}
}

int main(int argc, char** argv) {
    if (argc != 2) throw std::invalid_argument("provide the dyadic exponent");
    const U exponent = middle::read_integer(argv[1]);
    if (exponent < 5 || exponent > 28) throw std::invalid_argument("require an exponent in [5,28]");
    const U low = U(1) << exponent;
    const U high = 2 * low;
    U short_width = std::sqrt(static_cast<long double>(low));
    while ((short_width + 1) * (short_width + 1) <= low) ++short_width;
    while (short_width * short_width > low) --short_width;
    const auto sieve_base = sieve_primes(high);
    std::vector<U> primes;
    PairStats stats;
    for (const int sign : {-1, 1}) {
        middle::scan_progression(low, high, sign, sieve_base, [&](U p) { primes.push_back(p); });
    }
    std::sort(primes.begin(), primes.end());
    long double equal_digit_model = 0, close_raw_model = 0;
    for (std::size_t i = 0; i < primes.size(); ++i) {
        const U p = primes[i];
        collect(p, short_width, low, stats);
        equal_digit_model += 64.L * i / p;
        close_raw_model += 64.L * i / (static_cast<long double>(p) * p);
    }
    const U digit_pairs = close_pairs(stats.digits, 0) - stats.same_prime_digit;
    const U short_pairs = close_pairs(stats.positions, short_width) - stats.same_prime_short;
    const U wide_pairs = close_pairs(stats.positions, low) - stats.same_prime_wide;
    std::cout << std::setprecision(9) << "P=" << low << " X=" << short_width
              << " primes=" << primes.size() << " zero_digits=" << stats.zero_digits
              << " hits=" << stats.hits << '\n';
    std::cout << "cross-prime digit pairs=" << digit_pairs << " model=" << equal_digit_model
              << " same-prime=" << stats.same_prime_digit << '\n';
    std::cout << "cross-prime raw pairs, distance <= X: " << short_pairs
              << " model=" << close_raw_model * (2 * short_width + 1)
              << " same-prime=" << stats.same_prime_short << '\n';
    std::cout << "cross-prime raw pairs, distance <= P: " << wide_pairs
              << " model=" << close_raw_model * (2 * low + 1)
              << " same-prime=" << stats.same_prime_wide << '\n';
}
