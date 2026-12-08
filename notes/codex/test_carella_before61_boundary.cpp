#define main scanner_main
#include "near_fifth_scan.cpp"
#undef main

#include <cassert>

int main() {
    constexpr Word p = max_band_p;
    constexpr Wide denominator = Wide(1) << 85;
    const Wide last_remainder = (denominator / 5) / p + p - 1;
    assert(band_window_bound(denominator / 5, p, p - 1, last_remainder));
    assert(!band_window_bound(denominator / 5, p, p - 1, last_remainder + 1));
    assert(!band_window_bound(denominator / 5, p, 1, denominator - 1));
    assert(band_window_bound(2 * Wide(p), p, 1, 3));
    assert(!band_window_bound(2 * Wide(p), p, 1, 4));

    // The exact upper end of the window has a=1 and hits the maximum P.
    const mpz_class upper_window = power(mpz_class(p), 5) + power(mpz_class(p), 3);
    const RationalProxy proxy(p);
    mpz_class scaled_root;
    unsigned at_upper = 0;
    proxy.band_convergents(upper_window, p, p, scaled_root, [&](Fraction fraction, bool promising) {
        assert(fraction.numerator == p && fraction.denominator == 1 && promising);
        assert(upper_window - power(mpz_class(fraction.numerator), 5)
               == power(mpz_class(fraction.numerator), 3));
        ++at_upper;
    });
    assert(at_upper == 1);
    proxy.band_convergents(power(mpz_class(p + 1), 5), p, p, scaled_root,
                           [](Fraction, bool) { assert(false); });
    std::cout << "before61_boundary_test\tpass\n";

    // Run the production prefix indexing on a tiny independent height.
    constexpr Word small_p = 19;
    constexpr Word blocks = 3125;
    constexpr Word prefix_primes[] = {59, 53, 47, 43, 41};
    std::vector<SmoothHit> whole_hits, prefix_hits;
    const auto whole = scan_smooth(59, small_p, [&](const SmoothHit& hit) {
        whole_hits.push_back(hit);
    }, SmoothBlock{11, 0, 0}, 1);
    Word cores = 0;
    for (Word index = 0; index < blocks; ++index) {
        const auto block = scan_smooth(59, small_p, [&](const SmoothHit& hit) {
            mpz_class core = std::get<0>(hit);
            Word digits = index;
            for (Word prime : prefix_primes) {
                Word exponent = 0;
                while (mpz_divisible_ui_p(core.get_mpz_t(), prime)) {
                    core /= prime;
                    ++exponent;
                }
                assert(exponent == digits % 5);
                digits /= 5;
            }
            prefix_hits.push_back(hit);
        }, SmoothBlock{11, 5, index}, 1);
        cores += block.cores;
    }
    std::sort(whole_hits.begin(), whole_hits.end());
    std::sort(prefix_hits.begin(), prefix_hits.end());
    assert(cores == whole.cores && whole_hits == prefix_hits && whole_hits.size() == 322);
    std::cout << "before61_prefix_membership_test\tpass\t" << blocks << '\t' << cores << '\n';
}
