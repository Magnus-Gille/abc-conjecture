"""Construct an integer-valued family with prescribed repeated factors.

Run with Python and SymPy. The output checks exact polynomial multiplicity by
remainders rather than expanding the degree d²Ke composition in full.
"""
from argparse import ArgumentParser
from sympy import Poly, QQ, Symbol


X = Symbol("x")


def poly(expr):
    return Poly(expr, X, domain=QQ)


def composed_mod(target, point, modulus):
    result = poly(0)
    for coefficient in target.all_coeffs():
        result = (result * point + coefficient).rem(modulus)
    return result


def target_at_depth(j):
    # d_j is, up to sign, a monic polynomial for j>=1.
    current = poly(X**2 - 2)
    for i in range(1, j):
        current = 2*current**2 - poly(X**(2**(i+1)))
    return current


def construct(target, blocks, exponent):
    representatives = []
    factors = []
    for i in range(blocks):
        v = poly(X + 2*i)
        factor = target.compose(v)
        derivative = target.diff().compose(v).invert(factor)
        for h in range(1, exponent):
            residual = composed_mod(target, v, factor**(h+1)).exquo(factor**h)
            v -= factor**h * (residual * derivative).rem(factor)
        assert not composed_mod(target, v, factor**exponent)
        factors.append(factor)
        representatives.append(v)
    # Polynomial CRT with distinct irreducible translates.
    base, modulus = poly(0), poly(1)
    for f, v in zip(factors, representatives):
        power = f**exponent
        correction = ((v-base)*modulus.invert(power)).rem(power)
        base += modulus*correction
        modulus *= power
    # Fit an odd integer at 1. Vary it until all contacts are exactly e.
    sign = 1 if modulus.eval(1) > 0 else -1
    value = 2*int(base.eval(1)//2)+1
    while True:
        scalar = (value-base.eval(1))/modulus.eval(1)
        if scalar > 0:
            point = base+scalar*modulus
            if all(composed_mod(target, point, f**(exponent+1)) for f in factors):
                break
        value += 2*sign
    denominator, _integral = point.clear_denoms()
    assert point.degree() == target.degree()*blocks*exponent
    assert point.eval(1) == value and value % 2
    for f in factors:
        assert not composed_mod(target, point, f**exponent)
        assert composed_mod(target, point, f**(exponent+1)).gcd(f**(exponent+1)) == f**exponent
    print("degree", point.degree(), "denominator", denominator, "P(1)", value)
    print("odd integral outputs for x = 1 mod",2*denominator)
    print("exact contact",exponent,"at",blocks,"coprime translates of degree",target.degree())
    return point


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--depth", type=int, default=3)
    cli.add_argument("--blocks", type=int, default=2)
    cli.add_argument("--exponent", type=int, default=2)
    cli.add_argument("--print-polynomial", action="store_true")
    args = cli.parse_args()
    if args.depth < 1 or args.blocks < 1 or args.exponent < 2:
        cli.error("depth and blocks must be positive, exponent must be at least two")
    point = construct(target_at_depth(args.depth), args.blocks, args.exponent)
    if args.print_polynomial:
        print(point.as_expr())
