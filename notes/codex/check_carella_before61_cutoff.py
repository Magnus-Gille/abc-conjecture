"""Certify the original-smoothness band and the scanner's integer bounds."""

from math import prod

from mpmath import iv
from sympy import nextprime, prevprime, primerange


LOWER = 1_881_316_111_481
UPPER = 2_513_675_041_637
CAP = 59
OMEGA = 11


def cutoffs(p):
    log_x = 5 * iv.ln(p)
    log_log_x = iv.ln(log_x)
    return log_x / (7 * log_log_x), log_log_x + 3 * iv.sqrt(log_log_x)


def main():
    iv.dps = 80
    log_59 = iv.ln(CAP)
    log_61 = iv.ln(int(nextprime(CAP)))
    assert cutoffs(LOWER)[0] < log_59 < cutoffs(LOWER + 1)[0]
    assert cutoffs(UPPER)[0] < log_61 < cutoffs(UPPER + 1)[0]
    for p in (LOWER, LOWER + 1, UPPER, UPPER + 1):
        log_y, omega_limit = cutoffs(p)
        assert 11 < omega_limit < 12
        print(p, "log(y/59)", log_y - log_59,
              "log(y/61)", log_y - log_61, "omega cutoff", omega_limit)
    first_prime = int(nextprime(LOWER))
    last_prime = int(prevprime(UPPER + 1))
    for p in (first_prime, last_prime):
        log_y, omega_limit = cutoffs(p)
        assert log_59 < log_y < log_61 and 11 < omega_limit < 12
    print("first and last prime in band", first_prime, last_prime)

    primes = tuple(map(int, primerange(2, CAP + 1)))
    radical_bound = prod(primes[-OMEGA:])
    assert radical_bound < 2**64
    print("prime alphabet", primes, "largest allowed radical", radical_bound)

    p = UPPER
    denominator = 1 << (4 * p**2 - 1).bit_length()
    assert 4 * p**2 <= denominator < 8 * p**2
    assert denominator == 2**85
    assert p**5 + p**3 < (p + 1)**5
    assert (p + 1) * denominator < 2**127
    assert p * (denominator - 1) < 2**127
    assert 2**128 <= 5 * p * (denominator - 1) < 2**129
    print("proxy B", denominator, "root numerator bits", ((p + 1) * denominator).bit_length(),
          "wide product bits", (p * (denominator - 1)).bit_length(),
          "old product bits", (5 * p * (denominator - 1)).bit_length())


if __name__ == "__main__":
    main()
