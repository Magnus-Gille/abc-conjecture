#include <gmpxx.h>
#include <array>
#include <iostream>
#include <stdexcept>
#include <string>

// Return x mod p for 0 <= x < p^2, using p = 2^k - 1.
// On request, return the exact floor quotient as well.
static mpz_class fold(const mpz_class& x, const mpz_class& p, unsigned k, mpz_class* quotient = nullptr) {
    mpz_class high = x >> k;
    mpz_class r = (x & p) + high;
    if (r >= p) {
        r -= p;
        ++high;
    }
    if (quotient) *quotient = high;
    return r;
}

static mpz_class mod(const mpz_class& x, const mpz_class& p) {
    mpz_class r;
    mpz_mod(r.get_mpz_t(),x.get_mpz_t(),p.get_mpz_t());
    return r;
}

static void test(unsigned k) {
    for (unsigned d = 2; d <= k/d; ++d)
        if (k % d == 0) throw std::runtime_error("composite exponent");
    const mpz_class p = (mpz_class(1) << k) - 1;
    const mpz_class p2 = p*p;
    mpz_class ll = 4;
    for (unsigned n = 0; n < k-2; ++n) {
        ll = fold(ll*ll,p,k) - 2;
        if (ll < 0) ll += p;
    }
    if (ll != 0) throw std::runtime_error("Lucas-Lehmer failure");

    mpz_class inverse;
    const mpz_class nine = 9;
    if (!mpz_invert(inverse.get_mpz_t(), nine.get_mpz_t(), p2.get_mpz_t()))
        throw std::runtime_error("nonunit denominator");
    mpz_class y = mod(-7*inverse,p2);
    mpz_class a = y%p;
    mpz_class b = y/p;

    // y=a+pb. If a^2 = r + qp, then y^2 = r + p(q+2ab) mod p^2.
    for (unsigned j = 0; j < k-3; ++j) {
        mpz_class q;
        mpz_class r = fold(a*a,p,k,&q);
        mpz_class v = fold(a*b,p,k);
        mpz_class new_a = 1 - 2*r;
        mpz_class new_b = -2*(q+2*v);
        while (new_a < 0) {
            new_a += p;
            --new_b;
        }
        // If r=0 and p>1, new_a is already 1.
        a = new_a;
        b = mod(new_b,p);
        if (k <= 607) {
            y = mod(1-2*y*y,p2);
            if (a+b*p != y) throw std::runtime_error("ordinary modular replay disagrees");
        }
    }
    if (a != 0) throw std::runtime_error("predicted rank failed");
    mpz_class lowbits;
    mpz_fdiv_r_2exp(lowbits.get_mpz_t(),b.get_mpz_t(),64);
    std::cout << k << ' ' << k-3 << ' ' << (b==0?"repeat":"simple") << ' '
              << lowbits.get_str(16) << std::endl;
}

int main(int argc, char** argv) {
    // All GIMPS-listed Mersenne primes from exponent 3 through max_k.
    const std::array<unsigned,30> exponents{3,5,7,13,17,19,31,61,89,107,127,521,
        607,1279,2203,2281,3217,4253,4423,9689,9941,11213,19937,21701,23209,
        44497,86243,110503,132049,216091};
    const unsigned max_k = argc>1?std::stoul(argv[1]):44497;
    for (unsigned k:exponents) if (k<=max_k) test(k);
}
