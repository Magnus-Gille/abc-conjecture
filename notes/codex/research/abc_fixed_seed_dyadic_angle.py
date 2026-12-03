"""Certify a finite range of dyadic angles for the (1,8,9) seed.

Requires python-flint and gmpy2. Two independent high-precision libraries
must give exactly the same binary prefix before the range is examined.
"""
import argparse
import hashlib
import re
from flint import arb, ctx
import gmpy2 as mp


def angle_prefix(n):
    ctx.prec = n + 96
    # cos(2 asin(1/3))=7/9, with both angles in (0,pi/2).
    x = 2 * (arb(1)/3).asin() / arb.pi()
    ball_floor = (x * (arb(2)**n)).floor().unique_fmpz()
    if ball_floor is None:
        raise ArithmeticError("Arb did not isolate the requested binary prefix")
    # Independent formula from tan(theta/2)=sqrt(2)/4. Directed division
    # needs the opposite rounding direction for pi in the denominator.
    prec = n + 112
    with mp.context(precision=prec, round=mp.RoundUp):
        pi_upper = mp.const_pi()
    with mp.context(precision=prec, round=mp.RoundDown):
        pi_lower = mp.const_pi()
        lower = int(mp.floor(mp.mul_2exp(2 * mp.atan(mp.sqrt(mp.mpfr(2))/4) / pi_upper, n)))
    with mp.context(precision=prec, round=mp.RoundUp):
        upper = int(mp.floor(mp.mul_2exp(2 * mp.atan(mp.sqrt(mp.mpfr(2))/4) / pi_lower, n)))
    value = int(ball_floor)
    if int(lower) != value or int(upper) != value:
        raise ArithmeticError("MPFR bounds do not certify the same prefix")
    return format(value, f"0{n}b")


def test_range(last, precision):
    length = last + precision + 256
    bits = angle_prefix(length)
    digest = hashlib.sha256(bits.encode("ascii")).hexdigest()
    maximum = 0
    candidates = []
    for run in re.finditer(r"0+|1+", bits):
        start, end = run.span()
        if start > last:
            break
        if end == len(bits):
            raise ArithmeticError("incomplete terminal run")
        size = end - start
        if size > maximum:
            maximum = size
            candidates.clear()
        if size == maximum:
            candidates.append(start)
    # A shorter run gives a strictly larger distance from an integer. In
    # each maximal run its first position uniquely minimizes that distance.
    windows = []
    den = 1 << precision
    for start in candidates:
        a = int(bits[start:start+precision], 2)
        windows.append((min(a, den-1-a), start))
    windows.sort()
    if len(windows)>1 and windows[0][0]+1 >= windows[1][0]:
        raise ArithmeticError("increase --window to distinguish the two nearest angles")
    numerator, start = windows[0]
    ctx.prec = precision + 80
    lo = arb(numerator) / den
    hi = arb(numerator+1) / den
    sine_lower = (arb.pi()*lo).sin().lower()
    sine_upper = (arb.pi()*hi).sin().upper()
    extra_upper = (-sine_lower.log()).upper()
    extra_lower = (-sine_upper.log()).lower()
    print("depths 0 through",last,"prefix bits",length)
    print("SHA256 of binary digits (ASCII)",digest)
    print("maximum run",maximum,"starts",candidates)
    print("unique closest depth",start,"distance in",numerator,numerator+1,"over",den)
    print("sin abs in",sine_lower.str(26),sine_upper.str(26))
    print("maximum -log(abs(sin)) in",extra_lower.str(26),extra_upper.str(26))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--last", type=int, default=1_000_000)
    cli.add_argument("--window", type=int, default=112)
    args = cli.parse_args()
    if args.last < 0 or args.window < 32:
        cli.error("--last must be nonnegative and --window at least 32")
    test_range(args.last, args.window)
