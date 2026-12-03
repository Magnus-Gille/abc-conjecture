"""Check the two-prime elimination identities at actual square-divisible inputs."""

from fractions import Fraction


def g(y):
    return y**4 - 224 * y**2 - 1792 * y - 3968


def dg(y):
    return 4 * y**3 - 448 * y - 1792


def h(c):
    return g(c * c - 8)


def roots(p):
    lifted = []
    for r in range(p):
        if h(r) % p:
            continue
        derivative = 2 * r * dg(r * r - 8)
        digit = (-h(r) // p * pow(derivative, -1, p)) % p
        c = r + p * digit
        assert h(c) % (p * p) == 0
        lifted.append(c)
    assert len(lifted) == 8
    return lifted


def verify(c, p, d, q):
    y, zed = c * c - 8, d * d - 8
    z = y - zed
    a = q - p
    k = y * q - zed * p
    assert a and z
    assert k == a * y + z * p == a * zed + z * q
    u = Fraction(k, a)
    value = a**4 * g(u)
    derivative = a**3 * dg(u)
    n = value / (p * q)
    v = ((p + q) * n - z * derivative) / (p * q)
    assert n != 0 and n.denominator == v.denominator == 1
    assert (value - z * p * derivative) % (p * p) == 0
    assert (value - z * q * derivative) % (q * q) == 0
    product = (u - y) * (u - zed)
    bracket = (2 * u - y - zed) * g(u) - product * dg(u)
    assert n * z**4 * bracket**2 == v**2 * product**3 * g(u)
    assert z**4 * p**2 * g(u) == n * (u - y)**3 * (u - zed)
    assert n * z**4 * ((y - zed) * g(y))**2 == n * z**6 * h(c)**2


if __name__ == "__main__":
    prime_roots = {p: roots(p) for p in (31, 97, 127, 193, 223, 257)}
    pairs = 0
    for p, left_roots in prime_roots.items():
        for q, right_roots in prime_roots.items():
            if p == q:
                continue
            for c in left_roots:
                for d in right_roots:
                    if c != d:
                        verify(c, p, d, q)
                        pairs += 1
    print(f"Verified the integral parameters and elimination identities on {pairs} ordered pairs.")
