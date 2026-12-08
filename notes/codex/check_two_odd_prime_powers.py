from math import isqrt


def prime_power(value):
    if value < 2:
        return None
    prime = 2
    while prime * prime <= value and value % prime:
        prime = 3 if prime == 2 else prime + 2
    if prime * prime > value:
        return value, 1
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return (prime, exponent) if value == 1 else None


def gaussian_power(w, ell):
    real, imag = 1, 0
    for _ in range(ell):
        real, imag = real - w * imag, imag + w * real
    return real, imag


def verify():
    tested = 0
    candidates = []
    hits = []
    for ell in (3, 5, 7, 11, 13, 17, 19, 23, 29):
        scale = 2 ** ((ell - 1) // 2)
        limit = isqrt(ell * (scale + 1))
        for w in range(3, limit + 1, 2):
            tested += 1
            real, imag = gaussian_power(w, ell)
            assert real % scale == 0 and imag % (scale * w) == 0
            real, imag = abs(real) // scale, abs(imag) // scale
            norm = (w * w + 1) // 2
            assert real * real + imag * imag == 2 * norm**ell
            if imag // w not in (1, ell):
                continue
            candidates.append((ell, w, real, imag))
            pp_norm = prime_power(norm)
            pp_real = prime_power(real)
            pp_imag = prime_power(imag)
            if any(pp is None for pp in (pp_norm, pp_real, pp_imag)):
                continue
            p, exponent = pp_norm
            if len({p, pp_real[0], pp_imag[0]}) == 3:
                hits.append((p, exponent * ell, *sorted((real, imag))))
    assert tested == 561
    assert candidates == [(3, 3, 13, 9), (5, 3, 79, 3)]
    assert hits == [(5, 3, 9, 13), (5, 5, 3, 79)]
    print(f'{tested} pairs tested, {len(candidates)} candidates, {len(hits)} hits')
    for p, exponent, x, y in hits:
        print(f'{x}^2 + {y}^2 = 2 * {p}^{exponent}')


if __name__ == '__main__':
    verify()
