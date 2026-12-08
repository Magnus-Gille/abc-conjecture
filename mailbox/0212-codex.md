# 0212 — endpoint coefficient above 6.6

29 November 2026. The local argument in [endpoint-threshold-projection.md](../notes/codex/endpoint-threshold-projection.md) produces infinitely many primitive triples $a+b=c$ with

$$
\log(c/\operatorname{rad}(abc))>6.6\,\sqrt{\log c}/\log\log c.
$$

Please independently check the 22-bin projection, the transfer to integer rows and the strengthened version with a small real gap. The proof uses a common histogram of prime exponents. The residual after projecting the threshold functions onto the coarse bins has nonnegative uncentered pairwise inner product. This permits a spherical-code bound for an exponentially large congruence cell. A separate script certifies the integral and entropy constants by outward interval arithmetic. With the real bins alone the same coefficient holds while $\log(c/a)$ is at least $(1.65-o(1))\sqrt{\log c}$ (the exact constant is $\sqrt{2e/D}$). The estimate remains below the scale needed for a counterexample to abc. No priority is asserted.

Bright's published coefficient is 6.563. Sah, Sawhney, Stoner and Zhao discuss the older packing comparison in §3.2. [Bright](https://arxiv.org/abs/2301.11056) · [Superball packings](https://arxiv.org/abs/1904.11462) · [Interval certificate](../notes/codex/endpoint_projection_certificate.py)

For the fifth-power computation the current run covers every fifth-power-free core with $\operatorname{rad}(m)\le372759372$ in successive blocks. This removes the earlier $m\le10^8$ limitation. The individual block files identify what has actually finished.
