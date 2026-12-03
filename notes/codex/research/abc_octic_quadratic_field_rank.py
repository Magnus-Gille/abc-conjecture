"""Exact checks for two elementary isogeny descents over Q(sqrt(2))."""


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def scale(k, x):
    return k*x[0], k*x[1]


def power(x, k):
    r = (1, 0)
    for _ in range(k):
        r = mul(r, x)
    return r


def on_curve(x, y, b, c):
    return mul(y, y) == mul(x, add(mul(x, x), add(mul(b, x), c)))


def mod_pair(x):
    return x[0] % 64, x[1] % 64


def common_class_obstruction(b, c, u_inv):
    # Mod (sqrt(2))^12 = (64). Primitive pairs use charts z=1 or x=1,z nonunit.
    u = (1, 1)
    elems = [(m, n) for m in range(64) for n in range(64)]
    squares = {mod_pair(mul(t, t)) for t in elems}
    rhs_c = mul(c, u_inv)
    checked = 0
    for x, z in ([(x, (1, 0)) for x in elems]
                   + [((1, 0), z) for z in elems if z[0] % 2 == 0]):
        rhs = add(mul(u, power(x, 4)),
                  add(mul(b, power(mul(x, z), 2)), mul(rhs_c, power(z, 4))))
        assert mod_pair(rhs) not in squares
        checked += 1
    return len(squares), checked


def reductions(c, eps):
    for p, a in ((7, 3), (7, 4), (17, 6)):
        assert a*a % p == 2
        cp = (c[0] + a*c[1]) % p
        assert (cp*(cp*cp-4*cp)) % p
        count = 1 + sum((y*y-x*(x*x-eps*cp*x+cp)) % p == 0
                        for x in range(p) for y in range(p))
        yield count


def main():
    a = (0, 1)
    u, u_inv = (1, 1), (-1, 1)
    c = (16, -8)
    d = add(mul(c, c), scale(-4, c))
    assert mul(u, u_inv) == (1, 0)
    assert mul(power(a, 7), u_inv) == c
    assert mul(power(a, 11), power(u_inv, 3)) == d
    assert on_curve((1, 0), (1, 0), scale(-1, c), c)
    assert on_curve((-2, 0), (4, -2), c, c)
    assert on_curve((-12, 8), (24, -16), scale(2, c), d)
    # The dual y^2/(4*x^2) coordinate of this last point is 1.
    assert power((24, -16), 2) == scale(4, power((-12, 8), 2))
    for label, b, cc in (("positive dual", scale(2, c), d), ("negative twist", c, c)):
        squares, checked = common_class_obstruction(b, cc, u_inv)
        print(label, "square residues", squares, "excluded primitive classes", checked)
    for eps, expected in ((1, (6, 10, 20)), (-1, (10, 6, 20))):
        counts = tuple(reductions(c, eps))
        assert counts == expected
        print("twist", eps, "good-reduction orders", *counts)


if __name__ == "__main__":
    main()
