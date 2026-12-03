"""Outward rational intervals for the first four log W3 cumulants and moments.

Python 3.10+ standard library. The derivation is in next.md. Run for example
    python3 abc_w3_log_moments.py --prime-limit 100000 --correction-order 8
"""

import argparse
from fractions import Fraction
from math import comb, factorial, isqrt


SCALE = 10**48
ZERO = (0, 0)
ONE = (SCALE, SCALE)
CLASS = {1: 0, 15: 0, 3: 1, 13: 1, 7: 2, 9: 2, 5: 3, 11: 3}
ROOT_FOURIER = (2, 1, 2, 1)
EULERIAN = ((1,), (1,), (1, 1), (1, 4, 1), (1, 11, 11, 1))


def ceiling(num, den):
    return -((-num)//den)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[1], -a[0]


def scale(a, num, den=1):
    assert den > 0
    if num < 0:
        return scale(neg(a), -num, den)
    return a[0]*num//den, ceiling(a[1]*num, den)


def rational(a, q):
    return scale(a, q.numerator, q.denominator)


def mul(a, b):
    endpoints = [u*v for u in a for v in b]
    return min(endpoints)//SCALE, ceiling(max(endpoints), SCALE)


def div(a, b):
    assert b[0] > 0
    return (min(u*SCALE//v for u in a for v in b),
            max(ceiling(u*SCALE, v) for u in a for v in b))


def power(a, k):
    value = ONE
    while k:
        if k % 2:
            value = mul(value, a)
        k //= 2
        if k:
            a = mul(a, a)
    return value


def polynomial(coeffs, a):
    result = ZERO
    for c in reversed(coeffs):
        result = add(mul(result, a), scale(ONE, c))
    return result


def log_unit_interval(num, den):
    """Enclose 2*atanh(num/den), for 0 <= num/den <= 1/3."""
    if num == 0:
        return ZERO
    assert 0 < 3*num <= den
    u = scale(ONE, num, den)
    square = mul(u, u)
    last = u
    result = ZERO
    terms = 56
    for j in range(terms):
        result = add(result, scale(last, 2, 2*j+1))
        last = mul(last, square)
    # The first omitted term times 1/(1-u^2) bounds the positive tail.
    tail = Fraction(9, 4*(2*terms+1)*3**(2*terms+1))
    return result[0], result[1]+ceiling(SCALE*tail.numerator, tail.denominator)


LOG_TWO = log_unit_interval(1, 3)


def log_integer(n):
    assert n > 0
    k = n.bit_length()-1
    two_power = 1 << k
    return add(scale(LOG_TWO, k), log_unit_interval(n-two_power, n+two_power))


def bernoulli_values(maximum):
    values = [Fraction(1)]
    for k in range(1, maximum+1):
        value = -sum(comb(k+1, j)*values[j] for j in range(k))/(k+1)
        values.append(value)
    return values


def derivative_polynomials(s, m, maximum):
    """P_k with (d/dx)^k x^-s log(x)^m = x^(-s-k) P_k(log x)."""
    polys = [[0]*m+[1]]
    for k in range(maximum):
        a = polys[-1]
        polys.append([(j+1)*a[j+1]-(s+k)*a[j] for j in range(m)]+[-(s+k)*a[-1]])
    return polys


def integral_log_power(beta, m, x, lx, prefactor=Fraction(1)):
    assert beta > 1 and x >= 1
    answer = ZERO
    for i in range(m+1):
        num = prefactor.numerator*(factorial(m)//factorial(m-i))
        den = prefactor.denominator*x**(beta-1)*(beta-1)**(i+1)
        answer = add(answer, scale(power(lx, m-i), num, den))
    return answer


def progression_sum(a, q, s, m, steps, logs, corrections):
    """Enclose sum_{k>=0} log(a+kq)^m/(a+kq)^s by Euler-Maclaurin."""
    result = ZERO
    for k in range(steps):
        x = a+q*k
        result = add(result, scale(power(logs[x], m), 1, x**s))
    x = a+q*steps
    lx = logs[x]
    result = add(result, scale(integral_log_power(s, m, x, lx), 1, q))
    result = add(result, scale(power(lx, m), 1, 2*x**s))
    deriv = derivative_polynomials(s, m, 2*len(corrections))
    for j, bernoulli in enumerate(corrections, 1):
        order = 2*j-1
        coeff = -bernoulli*q**order/x**(s+order)
        result = add(result, rational(polynomial(deriv[order], lx), coeff))
    order = 2*len(corrections)
    # 2 zeta(order)/(2 pi)^order < 4/6^order for every order here.
    # Combine the prefactor before rounding the tiny integrals.
    error = ZERO
    for k, coefficient in enumerate(deriv[order]):
        factor = Fraction(4*q**(order-1)*abs(coefficient), 6**order)
        error = add(error, integral_log_power(s+order,k,x,lx,factor))
    return result[0]-error[1], result[1]+error[1]



def cadd(a, b):
    return add(a[0], b[0]), add(a[1], b[1])


def cscale(a, n):
    return scale(a[0], n), scale(a[1], n)


def cmul(a, b):
    return (add(mul(a[0], b[0]), neg(mul(a[1], b[1]))),
            add(mul(a[0], b[1]), mul(a[1], b[0])))


def cdiv(a, b):
    numerator = cmul(a, (b[0], neg(b[1])))
    denominator = add(mul(b[0], b[0]), mul(b[1], b[1]))
    return div(numerator[0], denominator), div(numerator[1], denominator)


def cumulants_of_L(s, max_order, steps=64, euler_order=12):
    """Return signed log L derivatives for chi^0, chi^1, chi^2."""
    q = 16
    bernoulli = bernoulli_values(2*euler_order)
    corrections = [bernoulli[j]/factorial(j) for j in range(2, 2*euler_order+1, 2)]
    logs = {x: log_integer(x) for x in range(1, q*(steps+1), 2)}
    derivatives = {(a, m): progression_sum(a, q, s, m, steps, logs, corrections)
                   for a in CLASS for m in range(max_order+1)}
    result = []
    for character in range(3):
        signed = []
        for m in range(max_order+1):
            real = imaginary = ZERO
            for a, exponent in CLASS.items():
                k = character*exponent % 4
                term = derivatives[a,m]
                if k == 0:
                    real = add(real, term)
                elif k == 1:
                    imaginary = add(imaginary, term)
                elif k == 2:
                    real = add(real, neg(term))
                else:
                    imaginary = add(imaginary, neg(term))
            signed.append((real, imaginary))
        normalized = [cdiv(d, signed[0]) for d in signed]
        kappa = [(ZERO, ZERO)]
        for m in range(1, max_order+1):
            value = normalized[m]
            for j in range(1, m):
                value = cadd(value, cscale(cmul(kappa[j], normalized[m-j]), -comb(m-1,j-1)))
            kappa.append(value)
        result.append(kappa)
    return result


def phi(m, z):
    """Sum_{k>=1} k^(m-1) z^k, valid for |z|<1."""
    poly = 0
    for c in reversed(EULERIAN[m-1]):
        poly = c+z*poly
    return z*poly/(1-z)**m


def convolution(a, b):
    return [sum(a[i]*b[(j-i)%4] for i in range(4)) for j in range(4)]


def correction_coefficients(m, order):
    """Cancel degrees 2 through order in the Euler correction, over Z[C4]."""
    b = ROOT_FOURIER
    cumulants = [None]
    for k in range(1,m+1):
        moments = [[0]*4,[0]*4]+[[( (d-1)**k-(d-2)**k)*v for v in b]
                                for d in range(2,order+1)]
        for d in range(4,order+1):
            for j in range(1,k):
                count = comb(k-1,j-1)
                for e in range(2,d-1):
                    local_moment = [((d-e-1)**(k-j)-(d-e-2)**(k-j))*v for v in b]
                    product = convolution(cumulants[j][e],local_moment)
                    for h in range(4):
                        moments[d][h] -= count*product[h]
        cumulants.append(moments)
    factors = {}
    for d in range(2,order+1):
        new = cumulants[m][d].copy()
        for s, old in factors.items():
            if d%s == 0:
                power = d//s
                for j, coefficient in enumerate(old):
                    new[(power*j)%4] -= power**(m-1)*coefficient
        assert new[1] == new[3]
        factors[d] = new
    return factors


def character_series(m, z, group, coeffs):
    """Sum coeffs[a] Phi_m(chi(p)^a z), in exact real arithmetic."""
    c0,c1,c2,c3 = coeffs
    assert c1 == c3
    if group == 0:
        return (c0+c1+c2+c3)*phi(m,z)
    if group == 2:
        return (c0+c2)*phi(m,z)+(c1+c3)*phi(m,-z)
    return c0*phi(m,z)+c2*phi(m,-z)+(c1+c3)*2**(m-1)*phi(m,-z*z)


def local_cumulants(q, r, maximum):
    """Exact cumulants of v_p(W3), before multiplying by log(p)^m."""
    moments = [Fraction(1)] + [r*q*(1-q)*phi(j+1,q) for j in range(1,maximum+1)]
    cumulants = [Fraction(0)]
    for m in range(1, maximum+1):
        value = moments[m]-sum(comb(m-1,j-1)*cumulants[j]*moments[m-j] for j in range(1,m))
        cumulants.append(value)
    return cumulants


def correction_tail(m, cutoff, coeffs):
    """Bound the remaining prime sum by a complex-disc majorant and integration."""
    radius = Fraction(1,4)
    raw = [Fraction(1)]+[6*radius*(1+radius)*phi(i+1,radius) for i in range(1,m+1)]
    cum = [Fraction(0)]
    for j in range(1,m+1):
        cum.append(raw[j]+sum(comb(j-1,k-1)*cum[k]*raw[j-k] for k in range(1,j)))
    b = cum[m]+sum(sum(map(abs, c))*phi(m,radius**s) for s,c in coeffs.items())
    # Divide by the first possibly nonzero monomial and use maximum modulus.
    order = max(coeffs)+1
    integral = integral_log_power(order,m,cutoff,log_integer(cutoff))
    return rational(integral,b/radius**order)[1]


def primes_through(limit):
    flags = bytearray(b'\x01')*(limit+1)
    flags[0:2] = b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p+1)
    return (p for p in range(2,limit+1) if flags[p])


def certified_cumulants(limit, maximum, correction_order):
    assert 16 <= limit and 1 <= maximum <= 4 and 4 <= correction_order <= 12
    coeffs = {m: correction_coefficients(m,correction_order) for m in range(1,maximum+1)}
    signed_derivatives = {s: cumulants_of_L(s,maximum) for s in range(2,correction_order+1)}
    result = [ZERO]*(maximum+1)
    for m in range(1,maximum+1):
        for s, c in coeffs[m].items():
            # Characters 1 and 3 are conjugate, so use twice the real part.
            for j, multiplicity in enumerate((c[0],c[1]+c[3],c[2])):
                real_part = signed_derivatives[s][j][m][0]
                result[m] = add(result[m], scale(real_part,multiplicity))
    for p in primes_through(limit):
        if p == 2:
            continue
        group = CLASS[p%16]
        r = (6,0,2,0)[group]
        q = Fraction(1,p)
        kappas = local_cumulants(q,r,maximum)
        lp = log_integer(p)
        lp_power = ONE
        for m in range(1,maximum+1):
            lp_power = mul(lp_power,lp)
            residual = kappas[m]-sum(character_series(m,q**s,group,c) for s,c in coeffs[m].items())
            result[m] = add(result[m],rational(lp_power,residual))
    for m in range(1,maximum+1):
        tail = correction_tail(m,limit,coeffs[m])
        result[m] = result[m][0]-tail,result[m][1]+tail
    return result


def raw_moments(kappas):
    moments = [ONE]
    for m in range(1,len(kappas)):
        value = kappas[m]
        for j in range(1,m):
            value = add(value,scale(mul(kappas[j],moments[m-j]),comb(m-1,j-1)))
        moments.append(value)
    return moments


def decimal_string(units, digits, upper=False):
    scale_out = 10**digits
    value = ceiling(units*scale_out,SCALE) if upper else units*scale_out//SCALE
    sign = '-' if value < 0 else ''
    whole, frac = divmod(abs(value),scale_out)
    return f'{sign}{whole}.{frac:0{digits}d}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prime-limit',type=int,default=10000)
    parser.add_argument('--correction-order',type=int,default=8)
    parser.add_argument('--order',type=int,default=4)
    parser.add_argument('--digits',type=int,default=20)
    args = parser.parse_args()
    if not (16 <= args.prime_limit and 1 <= args.order <= 4 and 1 <= args.digits <= 45
            and 4 <= args.correction_order <= 12):
        parser.error('require prime limit >=16, 1<=order<=4, 4<=correction order<=12, 1<=digits<=45')
    kappas = certified_cumulants(args.prime_limit,args.order,args.correction_order)
    for label, sequence in [('cumulant',kappas),('raw moment',raw_moments(kappas))]:
        for m, (lo,hi) in enumerate(sequence[1:], 1):
            print(f'{label} {m}: [{decimal_string(lo,args.digits)}, {decimal_string(hi,args.digits,True)}]')


if __name__ == '__main__':
    main()
