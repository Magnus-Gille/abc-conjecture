#include <gmpxx.h>
#include <iostream>
#include <stdexcept>

// Verify the finite cyclotomic obstruction for 2^B +/- 1 = (2^k +/- 1)^b y^i.
unsigned long least_prime_factor(unsigned long n) {
    for (unsigned long p = 3; p <= n / p; p += 2) {
        if (n % p == 0) return p;
    }
    return n;
}

void check(int sign, unsigned k) {
    const unsigned long r = (1UL << k) + sign;
    const unsigned long prime = least_prime_factor(r);
    mpz_class numerator = (mpz_class(1) << (k * prime)) + sign;
    mpz_class denominator = mpz_class(r) * prime;
    if (numerator % denominator != 0) throw std::runtime_error("inexact division");
    mpz_class quotient = numerator / denominator;
    if (sign == 1 && k == 1) {
        if (quotient != 1 || (512 + 1) / (9 * 3) != 19 || (512 + 1) % 27 != 0)
            throw std::runtime_error("first exceptional index");
        quotient = 19;
    }
    if (quotient <= 1 || mpz_perfect_power_p(quotient.get_mpz_t()))
        throw std::runtime_error("missing obstruction");
    std::cout << sign << '\t' << k << '\t' << prime << '\t'
              << mpz_sizeinbase(quotient.get_mpz_t(), 2) << '\n';
}

int main() {
    for (unsigned k = 1; k < 26; ++k) check(1, k);
    for (unsigned k = 2; k < 30; ++k) check(-1, k);
}
