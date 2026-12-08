"""List reduced near-fifth-power hits for specified cores through p <= 10**digits."""

import argparse
import sys

from sympy import integer_nthroot


def hits(core, limit):
    if core < 2 or limit < 1:
        raise ValueError("the core must be at least 2 and the limit positive")
    scale = 4 * limit**2
    floor_root, _ = integer_nthroot(core * scale**5, 5)
    a, b = int(floor_root) + 1, scale
    older_p, old_p = 0, 1
    older_t, old_t = 1, 0
    lower = True
    while b:
        quotient, remainder = divmod(a, b)
        p = quotient * old_p + older_p
        if p > limit:
            return
        t = quotient * old_t + older_t
        if lower and remainder:
            # For lower convergents, remainder equals t*(floor_root+1)-p*scale.
            # A true hit has 5*p*(core**(1/5)*t-p) <= 1. Rounding the root
            # shifts the scaled error by at most t.
            error = max(0, remainder - t)
            if 5 * p * error <= scale:
                gap = core * t**5 - p**5
                if 0 < gap <= p**3:
                    yield p, t, gap
        older_p, old_p = old_p, p
        older_t, old_t = old_t, t
        a, b = b, remainder
        lower = not lower


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("digits", type=int)
    parser.add_argument("cores", nargs="+", type=int)
    args = parser.parse_args()
    if args.digits < 0 or min(args.cores) < 2:
        parser.error("expected nonnegative digits and cores at least 2")
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    limit = 10**args.digits
    print("m", "p", "t", "gap", sep="\t")
    for core in args.cores:
        for row in hits(core, limit):
            print(core, *row, sep="\t")


if __name__ == "__main__":
    main()
