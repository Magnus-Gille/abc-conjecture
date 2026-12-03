"""Finite two-prime cycle certificate for the fifth-power obstruction.

For seeds with c0=3^s, d0=-7, s>=2, the state at j=1 depends only on
9^s.  Modulo 11*31 it repeats after 4 steps starting at j=5, uniformly
in s.  Modulo 61 only the two remaining cases at j=2 need evaluation.
"""
def orbit_states(c, d, modulus, last):
    states = []
    for _ in range(last+1):
        states.append((c % modulus, d % modulus))
        c, d = (c*c) % modulus, (c*c-2*d*d) % modulus
    return states


def main():
    primes = (11, 31)
    modulus = 11*31
    fifth = {p: {pow(x, 5, p) for x in range(p)} for p in primes}
    assert pow(9, 15, modulus) == pow(9, 15, 61) == 1
    survivors = []
    for s in range(15):
        states = orbit_states(pow(3, s, modulus), -7, modulus, 9)
        assert states[5] == states[9]
        for j in range(1, 9):
            if all(states[j][1] % p in fifth[p] for p in primes):
                survivors.append((s, j))
    assert survivors == [(2, 2), (8, 2)]
    for s, expected in ((2, 20), (8, 9)):
        _, d = orbit_states(pow(3, s, 61), -7, 61, 2)[2]
        assert pow(d, 12, 61) == expected
        assert d not in {pow(x, 5, 61) for x in range(61)}
    print("All 15 s-classes, 8 index classes. Survivors at (2,2) and (8,2)")
    print("excluded modulo 61. The full orbit has no fifth power.")


if __name__ == "__main__":
    main()
