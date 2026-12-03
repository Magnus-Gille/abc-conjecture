"""Exact first-root tests from the factor ledger and three small control pairs."""

from fractions import Fraction
from gzip import open as open_gzip
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path


LEDGER = Path(__file__).with_name('abc_middle_prime_shell_18.rows.gz')
CHECKSUM = 'e15d2060d6938d75f8fc139df26c6ad53391d749a8398b276787964ff25d1733'


def octic(c):
    y = c*c
    return (((y-32)*y+160)*y-256)*y+128


def primes_upto(limit):
    return [q for q in range(2, limit+1) if all(q % d for d in range(2, isqrt(q)+1))]


def first_pairs():
    assert sha256(LEDGER.read_bytes()).hexdigest() == CHECKSUM
    result = []
    with open_gzip(LEDGER, 'rt') as rows:
        for row in rows:
            seed, *factors = row.split()
            c = int(seed)
            value = octic(c)
            for entry in factors:
                # Multiplicities are deliberately unused when collecting first roots.
                p = int(entry.partition(':')[0])
                if 2**36 <= p < 2**38:
                    assert value % p == 0
                    result.append((c, p, value, value // (p*p)))
    return result


def passes(pair, modulus):
    _, p, value, floor_cofactor = pair
    return (floor_cofactor - value*pow(p, -2, modulus)) % modulus == 0


def character_product(pair):
    _, p, value, n = pair
    correction = int(n % p == 0)
    return (value + correction*p*p)*(n + correction)


def legendre(value, q):
    residue = pow(value % q, (q-1)//2, q)
    return -1 if residue == q-1 else residue


def verify_local_controls():
    p = 31
    for c, correct, expected_adjustment in [(45, False, 1), (109, True, 0), (23173, True, 1)]:
        value = octic(c)
        n = value // (p*p)
        pair = (c, p, value, n)
        assert value % p == 0 and (value % (p*p) == 0) == correct
        assert int(n % p == 0) == expected_adjustment
        product = character_product(pair)
        assert (isqrt(product)**2 == product) == correct
        if not correct:
            assert product % p == 0 and product % (p*p) != 0
        for q in primes_upto(29):
            assert passes(pair, q) == (((value // p) % p) % q == 0)
        if correct:
            assert all(passes(pair, q) for q in primes_upto(29))
        m = value // p
        for j in range(1, p):
            # Both sides of the exponential identity have denominator j*p.
            assert (j*m*pow(j, -1, p) - m + p*value*pow(p, -2, j)) % (j*p) == 0
        derivative = 8*c**7-192*c**5+640*c**3-512*c
        digit = (-m*pow(derivative, -1, p)) % p
        alpha = c+p*digit
        assert octic(alpha) % (p*p) == 0
        for shift in range(12):
            if gcd(c+shift, p) == 1:
                def fermat(a):
                    return (pow(a, p-1, p*p)-1)//p
                assert (fermat(c+shift)-fermat(alpha+shift)-digit*pow(c+shift, -1, p)) % p == 0


def verify_short_interval_exponents():
    theta = Fraction(75, 376)
    assert max(Fraction(71, 356), Fraction(46, 231), Fraction(3, 16), Fraction(15, 76)) < theta < Fraction(1, 5)
    assert 8*theta == Fraction(75, 47)


def independent_rows_mod3(rows, width):
    basis = {}
    for row in rows:
        vector = [entry % 3 for entry in row]
        for col in range(width):
            value = vector[col]
            if not value:
                continue
            if col not in basis:
                basis[col] = [(n*value) % 3 for n in vector]
                break
            vector = [(n-value*m) % 3 for n, m in zip(vector, basis[col])]
        if len(basis) == width:
            break
    return len(basis)


def main():
    verify_local_controls()
    verify_short_interval_exponents()
    pairs = first_pairs()
    assert len(pairs) == 7113
    surviving = pairs
    counts = []
    for q in (2, 3, 5, 7, 11, 13):
        surviving = [pair for pair in surviving if passes(pair, q)]
        counts.append(len(surviving))
    assert counts == [3572, 1154, 207, 29, 2, 0]
    small_primes = primes_upto(2000)
    first_prime = next(q for q in small_primes if not any(passes(pair, q) for pair in pairs))
    first_modulus = next(d for d in range(2, first_prime+1) if not any(passes(pair, d) for pair in pairs))
    assert (first_prime, first_modulus) == (1783, 822)
    print('first pairs and successive positive-test survivors:', len(pairs), counts)
    print('least prime and least positive modulus at least two with zero survivors:', first_prime, first_modulus)

    char_primes = [q for q in small_primes if 1000 < q <= 2000 and q % 8 == 1]
    values = [sum(legendre(character_product(pair), q) for q in char_primes) for pair in pairs]
    size = len(char_primes)
    rank_primes = [q for q in small_primes if 256 < q <= 512]
    cofactor_rows = ([legendre(pair[-1], q) for q in rank_primes] for pair in pairs)
    rank = independent_rows_mod3(cofactor_rows, len(rank_primes))
    assert rank == len(rank_primes)
    print('uncensored floor-cofactor matrix, columns and exact rank mod 3:', len(rank_primes), rank)
    print('character tests, number of primes and first pairs:', size, len(values))
    print('mean character per pair:', Fraction(sum(values), size*len(values)))
    print('range of normalized character sums:', Fraction(min(values), size), Fraction(max(values), size))
    print('pairs with a positive symbol or zero at every test:', sum(all(legendre(character_product(pair), q) >= 0 for q in char_primes) for pair in pairs))


if __name__ == '__main__':
    main()
