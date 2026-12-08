// Build with C++17 and GMP. Each invocation owns an inclusive interval of cores m
// or, with --support, of radicals rad(m). Checkpoint with disjoint intervals
// and the same prime ceiling P. With --smooth, scan every core over the primes
// up to the supplied smoothness bound.
#include <gmpxx.h>

#include <algorithm>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string_view>
#include <tuple>
#include <utility>
#include <vector>

using Word = unsigned long;
static_assert(sizeof(Word) >= 8, "The scan needs 64-bit unsigned long.");

constexpr Word max_m = 100'000'000;
constexpr Word max_smooth_prime = 55;
constexpr Word max_band_smooth_prime = 59;
constexpr Word max_p = 1'000'000'000'000;
constexpr Word old_max_band_p = 1'881'316'111'481;
constexpr Word max_band_p = 2'513'675'041'637;
constexpr Word max_extended_band_omega = 11;

mpz_class power(const mpz_class& base, Word exponent) {
    mpz_class result;
    mpz_pow_ui(result.get_mpz_t(), base.get_mpz_t(), exponent);
    return result;
}

Word floor_root(const mpz_class& value, Word exponent) {
    mpz_class result;
    mpz_root(result.get_mpz_t(), value.get_mpz_t(), exponent);
    return result.get_ui();
}

class Sieve {
public:
    explicit Sieve(Word limit) : smallest_(limit + 1) {
        // A composite's least divisor is at most sqrt(max_m), so 16 bits suffice.
        for (Word prime = 2; prime <= limit / prime; ++prime) {
            if (smallest_[prime] != 0) continue;
            for (Word n = prime * prime; n <= limit; n += prime) {
                if (smallest_[n] == 0) smallest_[n] = static_cast<std::uint16_t>(prime);
            }
        }
    }

    Word least_divisor(Word n) const {
        return smallest_[n] == 0 ? n : smallest_[n];
    }

private:
    std::vector<std::uint16_t> smallest_;
};

struct Core {
    std::vector<Word> primes;
    Word radical = 1;
    bool fifth_power_free = true;
};

Core factor_core(Word m, const Sieve& sieve) {
    Core result;
    while (m > 1) {
        const Word prime = sieve.least_divisor(m);
        result.primes.push_back(prime);
        result.radical *= prime;
        unsigned exponent = 0;
        do {
            m /= prime;
            ++exponent;
        } while (m % prime == 0);
        if (exponent >= 5) {
            result.fifth_power_free = false;
            break;
        }
    }
    return result;
}

bool is_prime(Word n, const std::vector<Word>& primes) {
    if (n < 2) return false;
    for (const Word prime : primes) {
        if (prime > n / prime) break;
        if (n % prime == 0) return false;
    }
    return true;
}

Word screened_radical(Word a, const Core& core, Word cap, const std::vector<Word>& primes) {
    Word radical = core.radical;
    if (radical > cap) return 0;
    for (const Word prime : core.primes) {
        while (a % prime == 0) a /= prime;
    }
    for (const Word prime : primes) {
        if (a == 1 || prime > a / prime) break;
        if (prime > cap / radical) return 0;
        if (a % prime != 0) continue;
        radical *= prime;
        do {
            a /= prime;
        } while (a % prime == 0);
    }
    return a > cap / radical ? 0 : radical * a;
}

struct Fraction {
    Word numerator;
    Word denominator;
};

// At each probe the denominator is at most 2*max_a and the ratio at most
// floor(m^(1/5))+1 (the initial 1/0 is never probed). Since
// max_a*m^(1/5) <= (P^5+P^3)^(1/5) < P+1 and max_a <= P,
// a probe numerator is at most 4*P+2. All intermediate terms are nonnegative.
Fraction step(Fraction current, Fraction previous, Word t) {
    return {t * current.numerator + previous.numerator,
            t * current.denominator + previous.denominator};
}

template <typename Visit>
void lower_convergents(const mpz_class& m, Word max_a, Visit visit) {
    Fraction previous{1, 0};
    Fraction current{floor_root(m, 5), 1};
    bool below = true;

    while (current.denominator <= max_a) {
        if (below) visit(current);
        const Word limit = (max_a - previous.denominator) / current.denominator;
        if (limit == 0) break;

        // The next quotient is floor(T), where step(current,previous,T)=m^(1/5).
        // As t increases, the ratio approaches current from the opposite side.
        const auto at_most_quotient = [&](Word t) {
            const Fraction f = step(current, previous, t);
            const mpz_class numerator_power = power(mpz_class(f.numerator), 5);
            const mpz_class denominator_power = m * power(mpz_class(f.denominator), 5);
            return below ? numerator_power > denominator_power
                         : numerator_power < denominator_power;
        };

        // Exponential search keeps the common small quotients cheap. A quotient
        // exceeding limit would put this and all later denominators out of range.
        Word lower = 1;
        Word upper = 2;
        while (at_most_quotient(upper)) {
            if (upper == limit + 1) return;
            lower = upper;
            upper = std::min(upper * 2, limit + 1);
        }
        while (upper - lower > 1) {
            const Word mid = lower + (upper - lower) / 2;
            if (at_most_quotient(mid)) lower = mid;
            else upper = mid;
        }
        const Fraction next = step(current, previous, lower);
        previous = current;
        current = next;
        below = !below;
    }
}

using Wide = unsigned __int128;

bool band_window_bound(Wide denominator_over_five, Word p, Word a, Wide remainder) {
    // Divide the bound 5*p*remainder <= denominator+5*p*a by five.
    // In the band, p*remainder < P*denominator < 2^127 even when the
    // undivided product has 129 bits.
    return remainder <= a || Wide(p) * (remainder - a) <= denominator_over_five;
}

class RationalProxy {
public:
    explicit RationalProxy(Word ceiling) {
        const Wide required = 4 * Wide(ceiling) * ceiling;
        while (denominator_ < required) {
            denominator_ *= 2;
            ++shift_;
        }
        denominator_over_five_ = denominator_ / 5;
    }

    template <typename Visit>
    void band_convergents(const mpz_class& m, Word min_p, Word max_p,
                          mpz_class& scaled_root, const Visit& visit) const {
        mpz_mul_2exp(scaled_root.get_mpz_t(), m.get_mpz_t(), 5 * shift_);
        mpz_root(scaled_root.get_mpz_t(), scaled_root.get_mpz_t(), 5);
        // At the maximum band ceiling B=2^85 and (P+1)*B<2^127.
        // The root alpha is less than P+1 since m<=P^5+P^3<(P+1)^5.
        Wide numerator = 0;
        mpz_export(&numerator, nullptr, 1, sizeof(numerator), 0, 0, scaled_root.get_mpz_t());
        ++numerator;
        Wide denominator = denominator_;
        Fraction previous{0, 1}, current{1, 0};
        bool below = true;
        while (denominator != 0) {
            const Wide quotient = numerator / denominator;
            // Numerators never decrease. The guard also bounds the addition,
            // multiplication and quotient conversion before step().
            if (quotient > (max_p - previous.numerator) / current.numerator) break;
            const Wide remainder = numerator - quotient * denominator;
            const Fraction next = step(current, previous, static_cast<Word>(quotient));
            const auto [p, a] = next;
            if (below && remainder != 0 && p >= min_p && a < p) {
                visit(next, band_window_bound(denominator_over_five_, p, a, remainder));
            }
            previous = current;
            current = next;
            numerator = denominator;
            denominator = remainder;
            below = !below;
        }
    }

    template <typename Visit>
    void lower_convergents(const mpz_class& m, Word max_a, Word min_p,
                           Word max_p, const Visit& visit) const {
        if (max_a == 0 || min_p > max_p) return;
        mpz_class scaled_root;
        mpz_mul_2exp(scaled_root.get_mpz_t(), m.get_mpz_t(), 5 * shift_);
        mpz_root(scaled_root.get_mpz_t(), scaled_root.get_mpz_t(), 5);

        // B < 8P² and m^(1/5) < P+1, so the scaled root and screening
        // products (including 5*p*remainder) fit in 128 bits for P <= 10^12.
        Wide numerator = 0;
        mpz_export(&numerator, nullptr, 1, sizeof(numerator), 0, 0, scaled_root.get_mpz_t());
        ++numerator;
        Wide denominator = denominator_;
        Fraction previous{0, 1};
        Fraction current{1, 0};
        bool below = true;

        // For a hit, alpha - p/a < 1/(5pa) and beta - alpha <= 1/B.
        // Since p>a and a<=P, their sum is < 1/(2a²). Legendre's criterion
        // guarantees that p/a is a principal convergent of beta.
        while (denominator != 0) {
            const Wide quotient = numerator / denominator;
            if (current.denominator != 0 &&
                quotient > (max_a - previous.denominator) / current.denominator) break;
            const Wide remainder = numerator % denominator;
            // The denominator cap also keeps every convergent numerator
            // <= max_a*(alpha+1)+1 <= 2P+2.
            const Fraction next = step(current, previous, static_cast<Word>(quotient));
            const auto [p, a] = next;
            // On a lower convergent s = a*num(beta) - p*B and
            // beta-p/a = s/(a*B). The hit bound implies 5*p*s <= B+5*p*a.
            if (below && remainder != 0) {
                const bool promising = p >= min_p && p <= max_p && a < p &&
                    5 * Wide(p) * remainder <= denominator_ + 5 * Wide(p) * a;
                visit(next, promising);
            }
            previous = current;
            current = next;
            numerator = denominator;
            denominator = remainder;
            below = !below;
        }
    }

private:
    Wide denominator_ = 1;
    Wide denominator_over_five_ = 0;
    unsigned shift_ = 0;
};

using Hit = std::tuple<mpz_class, Word, Word, Word>; // m, p, a, rad(c)

struct Counts {
    // d <= 372759372 supports at most nine distinct primes. There are at
    // most 4^9 cores per d and fewer than 100 convergents per core at P<=10^12.
    Word squarefree_supports = 0;
    Word fifth_power_free = 0;
    Word cores_scanned = 0;
    Word lower_convergents = 0;
    Word in_window = 0;
    Word prime_in_window = 0;
    Word hits = 0;
};

std::vector<Word> prime_table(const Sieve& sieve, Word limit) {
    std::vector<Word> primes;
    for (Word p = 2; p <= limit; ++p) {
        if (sieve.least_divisor(p) == p) primes.push_back(p);
    }
    return primes;
}

template <typename Emit>
void check_candidate(Fraction fraction, const mpz_class& m, const Core& core,
                     const std::vector<Word>& primes, Counts& counts, const Emit& emit) {
    const auto [p, a] = fraction;
    const mpz_class p_fifth = power(mpz_class(p), 5);
    const mpz_class gap = m * power(mpz_class(a), 5) - p_fifth;
    if (gap <= 0 || gap > power(mpz_class(p), 3)) return;
    ++counts.in_window;
    if (!is_prime(p, primes)) return;
    ++counts.prime_in_window;
    const Word cap = floor_root(p_fifth, 7);
    const Word radical = screened_radical(a, core, cap, primes);
    if (radical == 0) return;
    ++counts.hits;
    emit(Hit{m, p, a, radical}, gap + p_fifth);
}

template <typename Emit>
void scan_one(const mpz_class& m, const Core& core, Word ceiling,
              const mpz_class& max_c, const std::vector<Word>& primes, Counts& counts,
              const Emit& emit) {
    ++counts.cores_scanned;
    // For m>=2, a>=p would imply c>=2p^5, outside the window. Since
    // p is prime, p/a is reduced. Factoring the difference of fifth powers
    // gives 0 < m^(1/5)-p/a < 1/(5pa) < 1/(2a^2), so Legendre's
    // criterion makes p/a a lower convergent.
    const Word max_a = std::min(ceiling, floor_root(max_c / m, 5));
    lower_convergents(m, max_a, [&](Fraction f) {
        ++counts.lower_convergents;
        if (f.numerator < 2 || f.numerator > ceiling || f.denominator >= f.numerator) return;
        check_candidate(f, m, core, primes, counts, emit);
    });
}

template <typename Emit>
Counts scan(Word m_first, Word m_last, Word ceiling, const Emit& emit) {
    const Word prime_limit = floor_root(mpz_class(ceiling), 2);
    const Sieve sieve(std::max(m_last, prime_limit));
    const auto primes = prime_table(sieve, prime_limit);
    const mpz_class ceiling_fifth = power(mpz_class(ceiling), 5);
    const mpz_class max_c = ceiling_fifth + power(mpz_class(ceiling), 3);

    Counts counts;
    // m=1 cannot hit since (p+1)^5-p^5>p^3.
    for (Word m = std::max(2UL, m_first); m <= m_last; ++m) {
        const Core core = factor_core(m, sieve);
        if (!core.fifth_power_free) continue;
        ++counts.fifth_power_free;
        if (power(mpz_class(core.radical), 7) > ceiling_fifth) continue;
        scan_one(mpz_class(m), core, ceiling, max_c, primes, counts, emit);
    }
    return counts;
}

template <typename Visit>
void enumerate_cores(const std::vector<Word>& factors, std::size_t index,
                     const mpz_class& prefix, const Visit& visit) {
    if (index == factors.size()) {
        visit(prefix);
        return;
    }
    mpz_class next = prefix;
    for (int exponent = 1; exponent <= 4; ++exponent) {
        next *= factors[index];
        enumerate_cores(factors, index + 1, next, visit);
    }
}

template <typename Emit>
Counts scan_support(Word first, Word last, Word ceiling, const Emit& emit) {
    const Word prime_limit = floor_root(mpz_class(ceiling), 2);
    const Sieve sieve(prime_limit);
    const auto primes = prime_table(sieve, prime_limit);
    const mpz_class ceiling_fifth = power(mpz_class(ceiling), 5);
    const mpz_class max_c = ceiling_fifth + power(mpz_class(ceiling), 3);
    Counts counts;

    const RationalProxy proxy(ceiling);
    constexpr Word block_size = 32'768;
    // 1 represents the empty support and is excluded by the m=1 argument.
    for (Word lo = std::max(2UL, first); lo <= last; lo += block_size) {
        const Word hi = std::min(last, lo + block_size - 1);
        std::vector<Word> remaining(hi - lo + 1);
        std::vector<std::vector<Word>> factors(remaining.size());
        for (Word d = lo; d <= hi; ++d) remaining[d - lo] = d;
        for (const Word prime : primes) {
            if (prime > hi / prime) break;
            const Word start = ((lo + prime - 1) / prime) * prime;
            for (Word multiple = start; multiple <= hi; multiple += prime) {
                const Word i = multiple - lo;
                if (remaining[i] == 0) continue;
                remaining[i] /= prime;
                if (remaining[i] % prime == 0) {
                    remaining[i] = 0; // d is not squarefree.
                } else {
                    factors[i].push_back(prime);
                }
            }
        }
        for (Word d = lo; d <= hi; ++d) {
            const Word i = d - lo;
            if (remaining[i] == 0) continue;
            if (remaining[i] > 1) factors[i].push_back(remaining[i]);
            ++counts.squarefree_supports;
            const Core core{std::move(factors[i]), d, true};
            // Every accepted c has radical divisible by d.
            const mpz_class support_seventh = power(mpz_class(d), 7);
            Word min_p = floor_root(support_seventh, 5);
            if (power(mpz_class(min_p), 5) < support_seventh) ++min_p;
            enumerate_cores(core.primes, 0, mpz_class(1), [&](const mpz_class& m) {
                ++counts.fifth_power_free;
                ++counts.cores_scanned;
                const Word max_a = std::min(ceiling, floor_root(max_c / m, 5));
                proxy.lower_convergents(m, max_a, min_p, ceiling, [&](Fraction f, bool promising) {
                    ++counts.lower_convergents;
                    if (promising) check_candidate(f, m, core, primes, counts, emit);
                });
            });
        }
    }

    return counts;
}

using SmoothHit = std::tuple<mpz_class, Word, Word, mpz_class, mpz_class, Word, Word>;

struct SmoothCounts {
    Word cores = 0;
    Word lower_convergents = 0;
    Word exact_windows = 0;
    Word smooth_windows = 0;
    Word hits = 0;
};

struct SmoothBlock {
    Word omega = 16; // There are 16 allowed primes at the maximum cap.
    Word prefix_length = 0;
    Word prefix_index = 0;
};

template <typename Visit>
void enumerate_smooth_cores(const std::vector<Word>& primes, std::size_t index,
                            std::size_t limit, const mpz_class& prefix, Word support,
                            Word omega, Word omega_limit, const mpz_class& max_c,
                            const Visit& visit) {
    if (index == limit || omega == omega_limit) {
        // At the support limit all remaining exponents must be zero.
        if (support != 0) visit(prefix, support, omega);
        return;
    }
    enumerate_smooth_cores(primes, index + 1, limit, prefix, support,
                           omega, omega_limit, max_c, visit);
    mpz_class next = prefix;
    const Word next_support = support | (1UL << index);
    for (int exponent = 1; exponent <= 4; ++exponent) {
        next *= primes[index];
        if (next > max_c) break;
        enumerate_smooth_cores(primes, index + 1, limit, next, next_support,
                               omega + 1, omega_limit, max_c, visit);
    }
}

template <typename Emit>
SmoothCounts scan_smooth(Word cap, Word ceiling, const Emit& emit, SmoothBlock block = {}, Word exclusive_lower = 0) {
    const Word prime_limit = floor_root(mpz_class(ceiling), 2);
    const Sieve sieve(std::max(cap, prime_limit));
    const auto allowed = prime_table(sieve, cap);
    const auto trial_primes = prime_table(sieve, prime_limit);
    const mpz_class max_c = power(mpz_class(ceiling), 5) + power(mpz_class(ceiling), 3);
    const RationalProxy proxy(ceiling);
    SmoothCounts counts;
    mpz_class scaled_root;

    if (block.prefix_length > allowed.size()) {
        throw std::invalid_argument("prefix length exceeds the number of allowed primes");
    }
    // The least significant base-5 digit belongs to the largest allowed prime.
    // Subsequent digits fix the exponents in descending prime order.
    Word index = block.prefix_index;
    Word prefix_support = 0;
    Word prefix_omega = 0;
    mpz_class prefix = 1;
    for (Word j = 0; j < block.prefix_length; ++j) {
        const auto i = allowed.size() - 1 - j;
        const Word exponent = index % 5;
        index /= 5;
        if (exponent == 0) continue;
        prefix *= power(mpz_class(allowed[i]), exponent);
        prefix_support |= 1UL << i;
        ++prefix_omega;
    }
    if (index != 0) throw std::invalid_argument("prefix index must be less than 5^prefix_length");
    if (prefix_omega > block.omega || prefix > max_c) return counts;

    // Every admissible c has one fifth-power-free core. Each support is
    // visited once, with remaining exponents ranging independently over 0..4.
    // The empty support m=1 is excluded, as in the other modes.
    enumerate_smooth_cores(allowed, 0, allowed.size() - block.prefix_length, prefix,
                           prefix_support, prefix_omega, block.omega, max_c,
                           [&](const mpz_class& m, Word core_support, Word core_omega) {
        ++counts.cores;
        const auto check = [&](Fraction f, bool promising) {
            ++counts.lower_convergents;
            if (!promising) return;
            const auto [p, a] = f;
            const mpz_class p_fifth = power(mpz_class(p), 5);
            const mpz_class c = m * power(mpz_class(a), 5);
            if (c <= p_fifth || c - p_fifth > power(mpz_class(p), 3)) return;
            ++counts.exact_windows;

            Word remaining = a;
            Word support = core_support;
            Word omega = core_omega;
            for (std::size_t i = 0; i < allowed.size() && remaining > 1; ++i) {
                const Word prime = allowed[i];
                if (remaining % prime != 0) continue;
                const Word bit = 1UL << i;
                if ((support & bit) == 0) {
                    if (omega == block.omega) return;
                    ++omega;
                    support |= bit;
                }
                do {
                    remaining /= prime;
                } while (remaining % prime == 0);
            }
            if (remaining != 1) return;
            ++counts.smooth_windows;

            // Proxy screening already gives a<p. Once p is prime, p∤a.
            if (mpz_divisible_ui_p(m.get_mpz_t(), p) || !is_prime(p, trial_primes)) return;
            mpz_class radical = 1;
            Word largest = 1;
            for (std::size_t i = 0; i < allowed.size(); ++i) {
                if ((support & (1UL << i)) == 0) continue;
                largest = allowed[i];
                radical *= largest;
            }
            ++counts.hits;
            emit(SmoothHit{m, p, a, c, radical, largest, omega});
        };
        if (exclusive_lower != 0) {
            proxy.band_convergents(m, exclusive_lower + 1, ceiling, scaled_root, check);
        } else {
            const Word max_a = std::min(ceiling, floor_root(max_c / m, 5));
            proxy.lower_convergents(m, max_a, 2, ceiling, check);
        }
    });
    return counts;
}

std::vector<SmoothHit> brute_smooth_small(Word cap) {
    std::vector<SmoothHit> hits;
    for (const Word p : {2UL, 3UL, 5UL, 7UL, 11UL, 13UL, 17UL, 19UL}) {
        const Word p_fifth = p * p * p * p * p;
        for (Word c = p_fifth + 1; c <= p_fifth + p * p * p; ++c) {
            if (c % p == 0) continue;
            Word remaining = c;
            Word m = 1;
            Word a = 1;
            Word radical = 1;
            Word largest = 1;
            Word omega = 0;
            // Trial divide the full c. Composite trial divisors cannot divide
            // the remainder after all their smaller prime factors were removed.
            for (Word q = 2; q <= cap && remaining > 1; ++q) {
                if (remaining % q != 0) continue;
                largest = q;
                radical *= q;
                ++omega;
                unsigned exponent = 0;
                do {
                    remaining /= q;
                    ++exponent;
                } while (remaining % q == 0);
                for (unsigned i = 0; i < exponent % 5; ++i) m *= q;
                for (unsigned i = 0; i < exponent / 5; ++i) a *= q;
            }
            if (remaining == 1) hits.emplace_back(m, p, a, c, radical, largest, omega);
        }
    }
    std::sort(hits.begin(), hits.end());
    return hits;
}

std::vector<Hit> brute_small() {
    std::vector<Hit> hits;
    for (Word p = 2; p <= 19; ++p) {
        bool prime = true;
        for (Word d = 2; d < p; ++d) {
            if (p % d == 0) prime = false;
        }
        if (!prime) continue;
        const Word p_fifth = p * p * p * p * p;
        for (Word c = p_fifth + 1; c <= p_fifth + p * p * p; ++c) {
            Word remaining = c;
            Word m = 1;
            Word a = 1;
            Word radical = 1;
            for (Word q = 2; q <= remaining / q; ++q) {
                if (remaining % q != 0) continue;
                radical *= q;
                unsigned exponent = 0;
                do {
                    remaining /= q;
                    ++exponent;
                } while (remaining % q == 0);
                for (unsigned i = 0; i < exponent / 5; ++i) a *= q;
                for (unsigned i = 0; i < exponent % 5; ++i) m *= q;
            }
            if (remaining > 1) {
                m *= remaining;
                radical *= remaining;
            }
            if (m <= 100 && power(mpz_class(radical), 7) <= p_fifth) {
                hits.emplace_back(m, p, a, radical);
            }
        }
    }
    std::sort(hits.begin(), hits.end());
    return hits;
}

std::vector<Hit> brute_support() {
    std::vector<Hit> hits;
    for (Word p = 2; p <= 101; ++p) {
        bool prime = true;
        for (Word q = 2; q * q <= p; ++q) {
            if (p % q == 0) prime = false;
        }
        if (!prime) continue;
        const Word p_fifth = p * p * p * p * p;
        // For a=1 the fifth-power-free condition requires p^5<m<=rad(m)^4,
        // incompatible with rad(m)^7<=p^5.
        for (Word a = 2; a < p; ++a) {
            const Word a_fifth = a * a * a * a * a;
            const Word last = (p_fifth + p * p * p) / a_fifth;
            for (Word m = std::max(2UL, p_fifth / a_fifth + 1); m <= last; ++m) {
                Word remaining = m;
                bool fifth_power_free = true;
                for (Word q = 2; q <= remaining / q; ++q) {
                    unsigned exponent = 0;
                    while (remaining % q == 0) {
                        remaining /= q;
                        ++exponent;
                    }
                    if (exponent >= 5) {
                        fifth_power_free = false;
                        break;
                    }
                }
                if (!fifth_power_free) continue;
                remaining = m * a;
                Word radical = 1;
                for (Word q = 2; q <= remaining / q; ++q) {
                    if (remaining % q != 0) continue;
                    radical *= q;
                    do {
                        remaining /= q;
                    } while (remaining % q == 0);
                }
                radical *= remaining;
                if (power(mpz_class(radical), 7) <= p_fifth) {
                    hits.emplace_back(m, p, a, radical);
                }
            }
        }
    }
    std::sort(hits.begin(), hits.end());
    return hits;
}

void self_test() {
    std::vector<Hit> hits;
    scan(1, 100, 19, [&](Hit hit, const mpz_class&) { hits.push_back(hit); });
    const std::vector<Hit> expected{{8, 3, 2, 2}, {48, 13, 6, 6}};
    if (hits != brute_small() || hits != expected) {
        throw std::runtime_error("scan disagrees with brute force for m<=100 and p<=19");
    }
    std::cout << "self_test\tpass\t2\n";
    hits.clear();
    const Word last = floor_root(power(mpz_class(101), 5), 7);
    scan_support(1, last, 101, [&](Hit hit, const mpz_class&) { hits.push_back(hit); });
    std::sort(hits.begin(), hits.end());
    if (hits != brute_support() || hits != expected) {
        throw std::runtime_error("support scan disagrees with brute force for p<=101");
    }
    std::cout << "support_self_test\tpass\t" << hits.size() << '\n';

    for (const Word cap : {2UL, 7UL, 13UL}) {
        std::vector<SmoothHit> smooth_hits;
        const auto counts = scan_smooth(cap, 19, [&](const SmoothHit& hit) {
            smooth_hits.push_back(hit);
        });
        std::sort(smooth_hits.begin(), smooth_hits.end());
        if (smooth_hits != brute_smooth_small(cap) || counts.hits != smooth_hits.size()) {
            throw std::runtime_error("smooth scan disagrees with direct windows for p<=19");
        }
        std::cout << "smooth_self_test\tpass\t" << cap << '\t' << counts.hits << '\n';
    }
    auto expected_blocks = brute_smooth_small(7);
    expected_blocks.erase(
        std::remove_if(expected_blocks.begin(), expected_blocks.end(),
                       [](const SmoothHit& hit) { return std::get<6>(hit) > 2; }),
        expected_blocks.end());
    std::vector<SmoothHit> block_hits;
    Word cores = 0;
    for (Word i = 0; i < 25; ++i) {
        const auto part = scan_smooth(7, 19, [&](const SmoothHit& hit) {
            block_hits.push_back(hit);
        }, SmoothBlock{2, 2, i});
        cores += part.cores;
    }
    std::sort(block_hits.begin(), block_hits.end());
    const auto whole = scan_smooth(7, 19, [](const SmoothHit&) {}, SmoothBlock{2, 0, 0});
    if (block_hits != expected_blocks || cores != whole.cores) {
        throw std::runtime_error("smooth blocks disagree with direct windows or core counts");
    }
    std::cout << "smooth_block_self_test\tpass\t" << block_hits.size() << '\n';

}

Word argument(std::string_view text) {
    Word value = 0;
    const auto result = std::from_chars(text.data(), text.data() + text.size(), value);
    if (result.ec != std::errc{} || result.ptr != text.data() + text.size()) {
        throw std::invalid_argument("bounds must be unsigned decimal integers");
    }
    return value;
}

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        const bool smooth_band = argc == 8 && std::string_view(argv[1]) == "--smooth-band";
        const bool smooth_block = smooth_band || (argc == 7 && std::string_view(argv[1]) == "--smooth-block");
        if (smooth_block || (argc == 4 && std::string_view(argv[1]) == "--smooth")) {
            const Word cap = argument(argv[2]);
            const Word ceiling = argument(argv[3]);
            const Word exclusive_lower = smooth_band ? argument(argv[7]) : 0;
            if (cap < 2 || cap > (smooth_band ? max_band_smooth_prime : max_smooth_prime) ||
                ceiling < 2 ||
                ceiling > (smooth_band ? max_band_p : max_p) ||
                (smooth_band && (exclusive_lower == 0 || exclusive_lower >= ceiling))) {
                throw std::invalid_argument(smooth_band
                    ? "require 2 <= CAP <= 59 and 1 <= LOWER < P <= 2513675041637"
                    : "require 2 <= smooth prime cap <= 55 and 2 <= P <= 10^12");
            }
            SmoothBlock block;
            if (smooth_block) {
                block = {argument(argv[4]), argument(argv[5]), argument(argv[6])};
                if (block.omega > 16) throw std::invalid_argument("require 0 <= OMEGA <= 16");
                const bool extended_band = smooth_band &&
                    (cap > max_smooth_prime || ceiling > old_max_band_p);
                if (extended_band && block.omega > max_extended_band_omega) {
                    throw std::invalid_argument("require 0 <= OMEGA <= 11 in extended bands");
                }
                std::cout << (smooth_band ? "smooth_band_bounds\t" : "smooth_block_bounds\t")
                          << cap << '\t' << ceiling << '\t' << block.omega << '\t'
                          << block.prefix_length << '\t' << block.prefix_index;
                if (smooth_band) std::cout << '\t' << exclusive_lower;
                std::cout << '\n';
            } else {
                std::cout << "smooth_bounds\t" << cap << '\t' << ceiling << '\n';
            }
            std::cout << "columns\tm\tp\ta\tc\tradical\tmax_prime\tomega\n";
            const auto counts = scan_smooth(cap, ceiling, [](const SmoothHit& hit) {
                const auto& [m, p, a, c, radical, largest, omega] = hit;
                std::cout << "hit\t" << m << '\t' << p << '\t' << a << '\t' << c
                          << '\t' << radical << '\t' << largest << '\t' << omega << '\n';
            }, block, exclusive_lower);
            std::cout << "cores_scanned\t" << counts.cores << '\n'
                      << "proxy_lower_convergents\t" << counts.lower_convergents << '\n'
                      << "proxy_exact_windows\t" << counts.exact_windows << '\n'
                      << "proxy_smooth_windows\t" << counts.smooth_windows << '\n'
                      << "hits\t" << counts.hits << '\n';
            if (!std::cout) throw std::runtime_error("failed to write scan output");
            return 0;
        }
        const bool support = argc == 5 && std::string_view(argv[1]) == "--support";
        if (argc != 4 && !support) {
            throw std::invalid_argument(
                "usage: near_fifth_scan m_first m_last P | --support d_first d_last P | --smooth PRIME_CAP P"
                " | --smooth-block CAP P OMEGA PREFIX_LEN PREFIX_INDEX"
                " | --smooth-band CAP P OMEGA PREFIX_LEN PREFIX_INDEX LOWER");
        }
        const int offset = support ? 1 : 0;
        const Word first = argument(argv[1 + offset]);
        const Word last = argument(argv[2 + offset]);
        const Word ceiling = argument(argv[3 + offset]);
        if (first == 0 || first > last || ceiling < 2 || ceiling > max_p) {
            throw std::invalid_argument("require 1 <= first <= last and 2 <= P <= 10^12");
        }
        if (support && last > floor_root(power(mpz_class(ceiling), 5), 7)) {
            throw std::invalid_argument("support bounds exceed floor(P^(5/7))");
        }
        if (!support && last > max_m) {
            throw std::invalid_argument("core bounds exceed 10^8");
        }

        std::cout << (support ? "support_bounds" : "bounds")
                  << '\t' << first << '\t' << last << '\t' << ceiling << '\n';
        std::cout << "columns\tm\tp\ta\tc\tradical\n";
        const auto emit = [](const Hit& hit, const mpz_class& c) {
            const auto& [m, p, a, radical] = hit;
            std::cout << "hit\t" << m << '\t' << p << '\t' << a << '\t' << c << '\t' << radical << '\n';
        };
        const Counts counts = support ? scan_support(first, last, ceiling, emit)
                                      : scan(first, last, ceiling, emit);
        if (support) {
            std::cout << "squarefree_supports_gt_1\t" << counts.squarefree_supports << '\n';
        }
        std::cout << "fifth_power_free_m_gt_1\t" << counts.fifth_power_free << '\n'
                  << "cores_scanned\t" << counts.cores_scanned << '\n'
                  << (support ? "proxy_lower_convergents\t" : "lower_convergents\t") << counts.lower_convergents << '\n'
                  << (support ? "proxy_in_window\t" : "in_window\t") << counts.in_window << '\n'
                  << (support ? "proxy_prime_in_window\t" : "prime_in_window\t") << counts.prime_in_window << '\n'
                  << "hits\t" << counts.hits << '\n';
        if (!std::cout) throw std::runtime_error("failed to write scan output");
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
