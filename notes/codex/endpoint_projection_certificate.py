"""Interval checks for the 22-bin abc construction in endpoint-threshold-projection.md."""

from mpmath import iv


def main():
    iv.dps = 40
    real = iv.mpf
    one = real(1)
    edges = [0, 25, 50, 76, 103, 134, 168, 208, 259, 329, 452, 1200]

    def cdf(x):
        return one / (one + iv.exp(-x))

    def primitive(x):
        return iv.ln(one + iv.exp(x))

    tail = cdf(real(-12))
    mass = one - 2 * tail
    entropy = (
        2 * ((one - tail) * (one - iv.ln(one - tail)) - tail * (one - iv.ln(tail)))
        / mass + iv.ln(mass)
    )
    half_gini = (mass - 24 * tail * (one - tail)) / mass**2
    residual_bias = real(0)
    residual_energy_upper = real(0)
    for left, right in zip(edges, edges[1:]):
        a, end = real(left) / 100, real(right) / 100
        width = end - a
        integral_f = primitive(end) - primitive(a)  # Integral of the CDF
        residual_bias += integral_f - (cdf(end) - cdf(a)) - integral_f**2 / width

        # The Brownian-bridge diagonal is 1-Lipschitz on the bin. Its
        # midpoint value plus half a step bounds it everywhere in the step.
        prev = cdf(a)
        for j in range(10 * left, 10 * right):
            midpoint = real(2 * j + 1) / 2000
            current = cdf(real(j + 1) / 1000)
            upper = (midpoint - a) * (end - midpoint) / width + one / 2000
            residual_energy_upper += upper * (current - prev)
            prev = current

    residual_bias *= 2 / mass**2
    residual_energy_upper *= 2 / mass
    t = real(76) / 10000
    sine = iv.sqrt(one - t * t)
    u = t*t / (2*sine*(one+sine))
    code_rate = 22 * ((one + u) * iv.ln(one + u) - u * iv.ln(u))
    reserve = real(386) / 100000
    fine_width = one / 10000000
    distance_half_upper = (
        (one-t) * (half_gini + residual_bias) + t * residual_energy_upper + 2*fine_width
    )
    ratio_lower = (entropy - reserve) / (2 * iv.sqrt(distance_half_upper))
    packing_ratio_upper = distance_half_upper * iv.exp(2 + reserve - entropy)
    checks = [
        (entropy > real("1.9998525"), "entropy", entropy),
        (half_gini < real(".999865"), "G/2", half_gini),
        (residual_bias < real(".001538"), "mean residual squared", residual_bias),
        (residual_energy_upper < real(".0793"), "residual second moment upper", residual_energy_upper),
        (code_rate < reserve, "code rate", code_rate),
        (ratio_lower > real("1.0008"), "abc coefficient factor lower", ratio_lower),
        (packing_ratio_upper < real(".9984"), "packing factor upper", packing_ratio_upper),
    ]
    for passed, name, enclosure in checks:
        if not passed:
            raise ValueError(f"{name} failed: {enclosure}")
        print(f"{name}: {enclosure}")


if __name__ == "__main__":
    main()
