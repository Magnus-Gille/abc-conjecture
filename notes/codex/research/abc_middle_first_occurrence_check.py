"""Finite checks of the octic Hensel and Fermat-quotient identities."""

from math import isqrt


H = (128, 0, -256, 0, 160, 0, -32, 0, 1)


def evaluate(coefficients, value):
    result = 0
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def multiply_quotient(left, right, modulus):
    degree = len(H) - 1
    coefficients = [0] * (2 * degree - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            coefficients[i + j] += x * y
    for i in range(len(coefficients) - 1, degree - 1, -1):
        coefficient = coefficients[i] % modulus
        for j, h_j in enumerate(H[:-1]):
            coefficients[i - degree + j] -= coefficient * h_j
    return tuple(value % modulus for value in coefficients[:degree])


def quotient_power(exponent, modulus):
    degree = len(H) - 1
    result = (1,) + (0,) * (degree - 1)
    base = (0, 1) + (0,) * (degree - 2)
    while exponent:
        if exponent % 2:
            result = multiply_quotient(result, base, modulus)
        base = multiply_quotient(base, base, modulus)
        exponent //= 2
    return result


def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for n in range(2, isqrt(limit) + 1):
        if sieve[n]:
            sieve[n * n : limit + 1 : n] = b"\x00" * ((limit - n * n) // n + 1)
    return (n for n, prime in enumerate(sieve) if prime)


def main():
    derivative = tuple(i * coefficient for i, coefficient in enumerate(H) if i)
    checked_primes = checked_roots = 0
    for p in primes_up_to(4000):
        if p % 32 not in (1, 31):
            continue
        power = quotient_power(p - 1, p * p)
        difference = (power[0] - 1,) + power[1:]
        assert all(coefficient % p == 0 for coefficient in difference)
        quotient = tuple(coefficient // p for coefficient in difference)
        roots = [a for a in range(p) if evaluate(H, a) % p == 0]
        assert len(roots) == 8
        trace = 0
        for a in roots:
            field_quotient = evaluate(quotient, a) % p
            rational_quotient = (pow(a, p - 1, p * p) - 1) // p
            digit = -(evaluate(H, a) // p) * pow(evaluate(derivative, a), -1, p) % p
            lifted = a + p * digit
            assert evaluate(H, lifted) % (p * p) == 0
            assert digit == a * (rational_quotient - field_quotient) % p
            trace += field_quotient
            checked_roots += 1
        assert trace % p == 7 * ((pow(2, p - 1, p * p) - 1) // p) % p
        checked_primes += 1
    assert evaluate(H, 109) % (31 * 31) == 0
    print(f"Checked {checked_roots} lifted roots at {checked_primes} split primes up to 4000.")


if __name__ == "__main__":
    main()
