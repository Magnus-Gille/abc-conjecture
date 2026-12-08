// Enumerate all distinct perfect powers of maximal exponent >= 7 near a fifth
// power. GMP computes every endpoint and gap as an integer.
#include <gmpxx.h>
#include <algorithm>
#include <charconv>
#include <cmath>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string_view>

using Word = unsigned long;
static_assert(sizeof(Word) >= 8);

Word parse_limit(std::string_view text) {
    Word bound = 0;
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), bound);
    if (error != std::errc{} || end != text.data() + text.size() ||
        bound < 2 || bound > 10'000'000'000'000'000UL) {
        throw std::invalid_argument("expected an integer ceiling between 2 and 10^16");
    }
    return bound;
}

mpz_class ceil_ratio(const mpz_class& numerator, const mpz_class& denominator) {
    mpz_class quotient;
    mpz_cdiv_q(quotient.get_mpz_t(), numerator.get_mpz_t(), denominator.get_mpz_t());
    return quotient;
}

// Fixed-point quadratic enclosure of q^(k/5) on a block, for 1 < k/5 < 2.
// Only the low machine word is needed to test proximity to an integer.
template <typename Check>
void scan_candidates(Word k, Word last, bool use_filter, Check&& check) {
    if (!use_filter || k >= 10) {
        for (Word q = 2; q <= last; ++q) check(q);
        return;
    }
    static_assert(sizeof(Word) == 8);
    const mpz_class scale = mpz_class(1) << 64;
    for (Word a = 2; a <= last;) {
        // The floating estimate only sizes blocks. Every rejection below uses
        // integer bounds for the actual endpoints.
        const Word desired = static_cast<Word>(0.025 * std::pow(a, 1.0 - k / 15.0));
        const Word length = std::min({last - a + 1, a, std::max(Word(8), desired), Word(131072)});
        mpz_class power, r;
        mpz_ui_pow_ui(power.get_mpz_t(), a, k);
        power <<= 320;
        mpz_root(r.get_mpz_t(), power.get_mpz_t(), 5);
        const mpz_class base(a);
        const mpz_class b1 = (k * r) / (5 * base);
        const mpz_class b2 = (k * (k - 5) * r) / (50 * base * base);
        const mpz_class remainder_bound = ceil_ratio(
            (r + 1) * length * length * length, base * base * base);
        const mpz_class rounding_bound(length * length + length + 4);
        const mpz_class tolerance = std::max(rounding_bound, remainder_bound) + ceil_ratio(scale, base);
        const bool keep_all = 2 * tolerance >= scale;
        const Word threshold = tolerance.get_ui();
        Word residue = r.get_ui();
        Word step = b1.get_ui() + b2.get_ui();
        const Word increment = 2 * b2.get_ui();
        for (Word j = 0; j < length; ++j) {
            if (keep_all || std::min(residue, Word(0) - residue) <= threshold) check(a + j);
            residue += step;
            step += increment;
        }
        a += length;
    }
}

int main(int argc, char** argv) {
    try {
        const bool use_filter = argc == 3 && std::string_view(argv[1]) == "--filtered";
        if (argc != 2 && !use_filter) throw std::invalid_argument("usage: pure_power_windows [--filtered] P");
        const Word limit = parse_limit(argv[argc - 1]);
        mpz_class top, cube, bound, value, root, remainder, distance;
        mpz_ui_pow_ui(top.get_mpz_t(), limit, 5);
        mpz_ui_pow_ui(cube.get_mpz_t(), limit, 3);
        top += cube;
        std::cout << "ceiling\t" << limit << "\ncolumns\tk\tq\tp\tgap_qk_minus_p5\tgcd\n";
        for (Word exponent = 7; exponent < mpz_sizeinbase(top.get_mpz_t(), 2); ++exponent) {
            if (exponent % 5 == 0) continue;
            mpz_root(bound.get_mpz_t(), top.get_mpz_t(), exponent);
            const Word last = bound.get_ui();
            Word hits = 0;
            auto check = [&](Word q) {
                mpz_ui_pow_ui(value.get_mpz_t(), q, exponent);
                mpz_rootrem(root.get_mpz_t(), remainder.get_mpz_t(), value.get_mpz_t(), 5);
                if (remainder == 0) return;
                const Word lower = root.get_ui();
                mpz_ui_pow_ui(cube.get_mpz_t(), lower, 3);
                if (lower <= limit && remainder <= cube && !mpz_perfect_power_p(mpz_class(q).get_mpz_t())) {
                    std::cout << "hit\t" << exponent << '\t' << q << '\t' << lower << '\t'
                              << remainder << '\t' << std::gcd(q, lower) << '\n';
                    ++hits;
                }
                const Word upper = lower + 1;
                if (upper > limit) return;
                mpz_ui_pow_ui(distance.get_mpz_t(), upper, 5);
                distance -= value;
                mpz_ui_pow_ui(cube.get_mpz_t(), upper, 3);
                if (distance <= cube && !mpz_perfect_power_p(mpz_class(q).get_mpz_t())) {
                    std::cout << "hit\t" << exponent << '\t' << q << '\t' << upper << "\t-"
                              << distance << '\t' << std::gcd(q, upper) << '\n';
                    ++hits;
                }
            };
            scan_candidates(exponent, last, use_filter, check);
            std::cout << "complete\t" << exponent << '\t' << last << '\t' << hits << std::endl;
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
