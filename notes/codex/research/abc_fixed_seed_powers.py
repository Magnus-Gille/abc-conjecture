"""Finite certificates for the (1,8,9) fixed-seed proper-power exclusion.

Install cypari (tested with 2.5.7, PARI 2.15.4) or cypari2. Compare two
exact PARI computations, with q-expansions and modular symbols respectively.
"""
try:
    from cypari import pari
except ImportError:
    from cypari2 import Pari
    pari = Pari()


def seed_step(c, d):
    return c * c, c * c - 2 * d * d


def frey_trace_at_seven(a2, a4):
    return 7 - sum(
        1 for x in range(7) for y in range(7)
        if (y * y - x**3 - a2*x*x - a4*x) % 7 == 0
    )


def main():
    c, d = 9, -7
    # One divisor of valuation one witnesses the initial cases.
    for p in (7, 17, 31, 2753, 127):
        assert pari.isprime(p) and d % p == 0 and d % (p*p) != 0
        c, d = seed_step(c, d)
    for q, p, residue in ((3, 7, 2), (5, 31, 16), (7, 127, 4)):
        assert (p-1) % q == 0 and pow(3, (p-1)//q, p) == residue != 1
    assert frey_trace_at_seven(-4, 2) == 0
    assert all(frey_trace_at_seven(-4*c, 2*c*c) == 0 for c in range(1, 7))
    print("Initial simple divisors 7, 17, 31, 2753, 127. Small-exponent witnesses verified.")

    pari.allocatemem(350_000_000, silent=True)
    forms = pari.mfinit([768, 2], 0)
    matrix_forms = pari.mfheckemat(forms, 7)
    symbols = pari.msinit(768, 2, 1)
    matrix_symbols = pari.mshecke(symbols, 7, pari.msnew(symbols))
    expected = pari("(x^2-16)^2*(x^2-4)^2*(x^2-12)^2*(x^2-8)^2")
    for mat in (matrix_forms, matrix_symbols):
        assert tuple(map(int, mat.matsize())) == (16, 16)
        assert mat.charpoly() == expected
        assert int(mat.matdet()) == 2**22 * 3**2
    print(f"PARI {pari.version()}. T7 characteristic polynomial agrees by both methods.")
    print("S2_new(768), dim=16, det(T7)=37748736=2^22 * 3^2.")


if __name__ == "__main__":
    main()
