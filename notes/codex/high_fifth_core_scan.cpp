#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

constexpr unsigned MaxExponent = 4;

std::vector<unsigned long> primes_through(unsigned bound) {
    std::vector<bool> composite(bound + 1);
    std::vector<unsigned long> primes;
    for (unsigned p = 2; p <= bound; ++p) {
        if (composite[p]) continue;
        primes.push_back(p);
        if (p <= bound / p) {
            for (unsigned multiple = p * p; multiple <= bound; multiple += p)
                composite[multiple] = true;
        }
    }
    return primes;
}

mpz_class power(const mpz_class& x, unsigned exponent) {
    mpz_class result;
    mpz_pow_ui(result.get_mpz_t(), x.get_mpz_t(), exponent);
    return result;
}

mpz_class root5(const mpz_class& x) {
    mpz_class result;
    mpz_root(result.get_mpz_t(), x.get_mpz_t(), 5);
    return result;
}

struct Counts {
    std::uint64_t cores = 0;
    std::uint64_t lower_convergents = 0;
    std::uint64_t remainder_pass = 0;
    std::uint64_t exact_windows = 0;
    std::uint64_t nonprimitive_core_windows = 0;
    std::uint64_t probable_primes = 0;
    std::uint64_t hits = 0;
};

class UpperRootCF {
public:
    UpperRootCF(mpz_class exclusive_min_p, mpz_class max_p)
        : exclusive_min_(std::move(exclusive_min_p)), max_(std::move(max_p)) {
        const mpz_class required = 4 * max_ * max_;
        shift_ = mpz_sizeinbase(required.get_mpz_t(), 2) - 1;
        B_ = mpz_class(1) << shift_;
        if (B_ < required) B_ *= 2, ++shift_;
    }

    template <typename Hit>
    void scan(const mpz_class& m, const std::vector<unsigned long>& support, Counts& counts, const Hit& hit) const {
        ++counts.cores;
        mpz_class num, denom = B_;
        mpz_mul_2exp(num.get_mpz_t(), m.get_mpz_t(), 5 * shift_);
        mpz_root(num.get_mpz_t(), num.get_mpz_t(), 5);
        ++num; // beta=num/B is strictly above the irrational fifth root.

        mpz_class prev_p = 0, p = 1, prev_t = 1, t = 0;
        mpz_class next_p, next_t, quotient, residual, local, rhs;
        bool below = true;
        while (denom != 0) {
            mpz_fdiv_qr(quotient.get_mpz_t(), residual.get_mpz_t(),
                        num.get_mpz_t(), denom.get_mpz_t());
            next_p = prev_p + quotient * p;
            // The convergent numerators are nondecreasing after the first.
            if (next_p > max_) break;
            next_t = prev_t + quotient * t;
            if (below && residual != 0 && next_p > exclusive_min_ && next_t < next_p) {
                ++counts.lower_convergents;
                // If alpha-p/t < 1/(5pt), then beta-p/t < 1/(5pt)+1/B.
                // The Euclidean remainder is t*num(beta)-p*B on a lower convergent.
                local = 5 * next_p * residual;
                rhs = B_ + 5 * next_p * next_t;
                if (local <= rhs) {
                    ++counts.remainder_pass;
                    const mpz_class p5 = power(next_p, 5);
                    const mpz_class c = m * power(next_t, 5);
                    if (p5 < c && c <= p5 + power(next_p, 3)) {
                        ++counts.exact_windows;
                        hit(m, support, next_p, next_t, c);
                    }
                }
            }
            prev_p.swap(p);
            p.swap(next_p);
            prev_t.swap(t);
            t.swap(next_t);
            num.swap(denom);
            denom.swap(residual);
            below = !below;
        }
    }

private:
    mpz_class exclusive_min_, max_, B_;
    mp_bitcnt_t shift_ = 0;
};

template<typename Visit>
void each_core(const std::vector<unsigned long>& alphabet, unsigned max_support,
               const Visit& visit) {
    std::vector<std::array<mpz_class, MaxExponent>> powers(alphabet.size());
    for (std::size_t i = 0; i < alphabet.size(); ++i) {
        mpz_class value = 1;
        for (auto& prime_power : powers[i]) {
            value *= alphabet[i];
            prime_power = value;
        }
    }
    std::vector<unsigned long> support;
    support.reserve(max_support);
    auto recurse = [&](const auto& self, std::size_t start, const mpz_class& value) -> void {
        for (std::size_t i = start; i < alphabet.size(); ++i) {
            support.push_back(alphabet[i]);
            for (const auto& prime_power : powers[i]) {
                const mpz_class next = value * prime_power;
                visit(next, support);
                if (support.size() < max_support) self(self, i + 1, next);
            }
            support.pop_back();
        }
    };
    recurse(recurse, 0, mpz_class(1));
}

std::uint64_t expected_core_count(std::size_t alphabet, unsigned max_support) {
    std::uint64_t total = 0, combinations = 1, exponent_choices = 1;
    for (unsigned i = 1; i <= max_support && i <= alphabet; ++i) {
        combinations = combinations * (alphabet - i + 1) / i;
        exponent_choices *= MaxExponent;
        total += combinations * exponent_choices;
    }
    return total;
}

template<typename Visit>
void each_dense(const std::vector<unsigned long>& alphabet, const Visit& visit) {
    std::vector<unsigned long> support;
    auto recurse = [&](const auto& self, std::size_t index, const mpz_class& value) -> void {
        if (index == alphabet.size()) {
            if (!support.empty()) visit(value, support);
            return;
        }
        self(self, index + 1, value);
        support.push_back(alphabet[index]);
        mpz_class next = value;
        for (unsigned e = 1; e <= MaxExponent; ++e) {
            next *= alphabet[index];
            self(self, index + 1, next);
        }
        support.pop_back();
    };
    recurse(recurse, 0, mpz_class(1));
}

void check_alphabet() {
    const auto alphabet = primes_through(13);
    for (unsigned cap : {2U, 4U}) {
        std::set<mpz_class> sparse, dense;
        each_core(alphabet, cap, [&](const mpz_class& m, const auto& support) {
            mpz_class remaining = m;
            for (auto p : support) {
                unsigned exponent = 0;
                while (mpz_divisible_ui_p(remaining.get_mpz_t(), p)) {
                    ++exponent;
                    mpz_divexact_ui(remaining.get_mpz_t(), remaining.get_mpz_t(), p);
                }
                if (exponent == 0 || exponent > MaxExponent)
                    throw std::runtime_error("incorrect sparse support");
            }
            if (remaining != 1 || !sparse.insert(m).second)
                throw std::runtime_error("incorrect or duplicate core");
        });
        each_dense(alphabet, [&](const mpz_class& m, const auto& support) {
            if (support.size() <= cap) dense.insert(m);
        });
        if (sparse != dense || sparse.size() != expected_core_count(alphabet.size(), cap))
            throw std::runtime_error("sparse and dense core lists disagree");
        std::cerr << "alphabet_self_test_pass\t" << cap << '\t' << sparse.size() << '\n';
    }
}

struct Factorization {
    mpz_class radical = 1;
    unsigned long max_prime = 0;
    unsigned omega = 0;
    bool smooth = false;
};

Factorization factor_bounded(mpz_class t, const std::vector<unsigned long>& support,
                             const std::vector<unsigned long>& primes) {
    Factorization result;
    for (std::size_t i = 0; i < primes.size(); ++i) {
        const auto p = primes[i];
        const bool in_core = std::binary_search(support.begin(), support.end(), p);
        const bool in_t = t > 1 && mpz_divisible_ui_p(t.get_mpz_t(), p);
        if (in_core || in_t) {
            result.radical *= p;
            result.max_prime = p;
            ++result.omega;
        }
        if (in_t) {
            do { mpz_divexact_ui(t.get_mpz_t(), t.get_mpz_t(), p); }
            while (mpz_divisible_ui_p(t.get_mpz_t(), p));
        }
        if (t == 1 && p >= support.back()) break;
    }
    result.smooth = t == 1;
    return result;
}

void self_test() {
    check_alphabet();
    const std::vector<unsigned long> alphabet{2,3,5};
    constexpr unsigned max_support = 3;
    const auto primes = primes_through(100);
    for (const unsigned long lower : {0UL, 200UL}) {
        constexpr unsigned long upper = 500;
        const UpperRootCF proxy(lower, upper);
        Counts counts;
        std::set<std::string> fast, brute;
        std::uint64_t brute_nonprimitive_core = 0;
        unsigned composites = 0;
        const auto key = [](const mpz_class& m, const mpz_class& p, const mpz_class& t) {
            return m.get_str() + "/" + p.get_str() + "/" + t.get_str();
        };
        each_core(alphabet, max_support, [&](const mpz_class& m, const std::vector<unsigned long>& support) {
            proxy.scan(m, support, counts, [&](const mpz_class& core, const std::vector<unsigned long>& factors,
                                           const mpz_class& p, const mpz_class& t,
                                           const mpz_class& c) {
                if (gcd(core, p) != 1) ++counts.nonprimitive_core_windows;
                if (mpz_probab_prime_p(p.get_mpz_t(), 40) == 0) ++composites;
                if (!fast.insert(key(core,p,t)).second) throw std::runtime_error("duplicate CF hit");
                const auto f = factor_bounded(t, factors, primes);
                auto remaining = c.get_ui();
                mpz_class radical = 1;
                unsigned long max_prime = 0;
                unsigned omega = 0;
                for (unsigned long q = 2; q <= remaining / q; ++q) {
                    if (remaining % q != 0) continue;
                    radical *= q; max_prime = q; ++omega;
                    do { remaining /= q; } while (remaining % q == 0);
                }
                if (remaining > 1) {radical *= remaining; max_prime = remaining; ++omega;}
                if (f.smooth != (max_prime <= 100) ||
                    (f.smooth && (f.radical != radical || f.max_prime != max_prime || f.omega != omega)))
                    throw std::runtime_error("factorization mismatch");
            });
            for (unsigned long base = std::max(2UL, lower + 1); base <= upper; ++base) {
                const mpz_class p = base;
                const mpz_class p5 = power(p,5);
                mpz_class t = root5(p5 / m) + 1;
                const mpz_class cap = root5((p5 + power(p,3)) / m);
                for (; t <= cap; ++t) {
                    if (mpz_gcd_ui(nullptr,t.get_mpz_t(),base) != 1) continue;
                    brute.insert(key(m,p,t));
                    if (mpz_gcd_ui(nullptr,m.get_mpz_t(),base) != 1) ++brute_nonprimitive_core;
                }
            }
        });
        if (fast != brute || counts.nonprimitive_core_windows != brute_nonprimitive_core ||
            (lower == 0 && (composites == 0 || brute_nonprimitive_core == 0)))
            throw std::runtime_error("CF self-test disagrees with direct windows");
        std::cerr << "self_test_pass\t" << lower << '\t' << upper << '\t' << fast.size()
                  << '\t' << composites << " composite numerators\t" << brute_nonprimitive_core
                  << " nonprimitive core windows\n";
    }
}

int main(int argc, char** argv) {
    try {
        if (argc == 2 && std::string(argv[1]) == "--self-test") {
            self_test();
            return 0;
        }
        const std::string mode = argc > 1 ? argv[1] : "";
        unsigned max_support = 0;
        unsigned core_cap = 23, coarse_cap = 5000;
        const mpz_class lower("1000000000000");
        mpz_class upper("1000000000000000000000000000000");
        if (argc == 3 && mode == "--core-cap") {
            std::size_t end;
            const std::string value(argv[2]);
            const auto parsed = std::stoul(value, &end);
            if (end != value.size() || parsed < 2 || parsed > 37)
                throw std::invalid_argument("require 2 <= core cap <= 37");
            core_cap = static_cast<unsigned>(parsed);
        } else if (argc == 2 && mode == "--two") {
            max_support = 2;
            core_cap = 5000;
        } else if (argc == 2 && mode == "--three24") {
            max_support = 3;
            core_cap = coarse_cap = 1117; // Verify against y at P=10^24 in the cutoff verifier.
            upper = mpz_class("1000000000000000000000000");
        } else if (argc == 2 && mode == "--four") {
            max_support = 4;
            core_cap = coarse_cap = 257;
            upper = mpz_class("1000000000000000000");
        } else if (argc != 1) {
            throw std::invalid_argument(
                "usage: high_fifth_core_scan [--self-test | --core-cap K | --two | --three24 | --four]");
        }
        const auto primes = primes_through(coarse_cap);
        std::vector<unsigned long> alphabet;
        for (auto p : primes) if (p <= core_cap) alphabet.push_back(p);
        if (max_support) std::cout << "core_support_cap\t" << max_support << '\n';
        std::cout << "bounds_exclusive_inclusive\t" << lower << '\t' << upper << '\n'
                  << "core_prime_cap\t" << core_cap << '\n'
                  << "coarse_prime_cap\t" << coarse_cap << '\n'
                  << "primality\tGMP probable prime reps=40; independently certify hits\n"
                  << "columns\tm\tp\tt\tc\trad\tmaxp\tomega\n" << std::flush;

        Counts totals;
        const UpperRootCF proxy(lower, upper);
        const auto started = std::chrono::steady_clock::now();
        const auto scan_core = [&](const mpz_class& m, const std::vector<unsigned long>& support) {
            proxy.scan(m, support, totals, [&](const mpz_class& core, const std::vector<unsigned long>& factors,
                                           const mpz_class& p, const mpz_class& t,
                                           const mpz_class& c) {
                // The continued fraction gives gcd(p,t)=1, but a composite
                // numerator might share a prime with m. Neither can divide c
                // for a primitive window, and gcd(p,c) is equivalent here.
                if (gcd(core, p) != 1) {
                    ++totals.nonprimitive_core_windows;
                    return;
                }
                if (mpz_probab_prime_p(p.get_mpz_t(), 40) == 0) return;
                ++totals.probable_primes;
                auto f = factor_bounded(t, factors, primes);
                if (!f.smooth) return;
                ++totals.hits;
                std::cout << "hit\t" << core << '\t' << p << '\t' << t << '\t' << c << '\t'
                          << f.radical << '\t' << f.max_prime << '\t' << f.omega << '\n' << std::flush;
            });
            if (totals.cores % (max_support ? 5000000 : alphabet.size() <= 9 ? 250000 : 5000000) == 0) {
                const auto elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
                std::cerr << "progress\t" << totals.cores << '\t' << elapsed << '\n';
            }
        };
        if (max_support) each_core(alphabet, max_support, scan_core);
        else each_dense(alphabet, scan_core);
        const unsigned degree = max_support ? max_support : static_cast<unsigned>(alphabet.size());
        if (totals.cores != expected_core_count(alphabet.size(), degree))
            throw std::runtime_error("core count mismatch");
        std::cout << "cores_scanned\t" << totals.cores << '\n'
                  << "lower_convergents_in_band\t" << totals.lower_convergents << '\n'
                  << "remainder_pass\t" << totals.remainder_pass << '\n'
                  << "cf_reduced_exact_windows\t" << totals.exact_windows << '\n'
                  << "nonprimitive_core_windows\t" << totals.nonprimitive_core_windows << '\n'
                  << "primitive_exact_windows\t"
                  << totals.exact_windows - totals.nonprimitive_core_windows << '\n'
                  << "probable_prime_exact_windows\t" << totals.probable_primes << '\n'
                  << "coarse_hits\t" << totals.hits << '\n';
        if (!std::cout) throw std::runtime_error("output failed");
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
