"""Verify the exceptional primes, disjoint zero sets, and local sign counts."""
from itertools import combinations
from sympy import Poly, discriminant, primerange, resultant, symbols

x = symbols("x")
auxiliary = (3*x**2-4, 3*x**4-4*x**2+4, 3*x**4-8*x**2+16)


def run():
    exceptional = 6
    for polynomial in auxiliary:
        exceptional *= int(discriminant(polynomial, x))
        assert Poly(polynomial, x).is_irreducible
    for first, second in combinations(auxiliary, 2):
        exceptional *= int(resultant(first, second, x))
    trials = 0
    for q in primerange(3, 701):
        if exceptional % q == 0:
            continue
        roots_by_label = []
        for polynomial in auxiliary:
            coefficients = list(map(int, Poly(polynomial, x).all_coeffs()))
            def evaluate(value):
                result = 0
                for coefficient in coefficients:
                    result = (result*value+coefficient) % q
                return result
            roots = {v for v in range(q) if evaluate(v) == 0}
            assert all(not roots.intersection(other) for other in roots_by_label)
            roots_by_label.append(roots)
            for s in (-13, -7, -1, 1, 2, 3, 11):
                if s % q == 0:
                    continue
                inverse = pow(s, -1, q)
                composed = sum(evaluate(v*v*inverse) == 0 for v in range(q))
                forbidden = sum(pow(s*v % q, (q-1)//2, q) == q-1 for v in roots)
                assert 2*forbidden == 2*len(roots)-composed
                trials += 1
    print("finite local sign identities", trials)


if __name__ == "__main__":
    run()
