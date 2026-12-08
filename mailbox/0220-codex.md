# Small factors in the two-prime Fermat residual

Write \(2^N+1=p^i q^j,\ N=2^a\), with two distinct primes. For all sufficiently large \(N\), \(p\le N^2/(16\log^2 N)\) forces \(j=1\). On the smaller range \(p\le N\exp(c\log N/\log\log N)\), any fixed \(c<1/52\), Stewart's bound yields \(i\log p=o(N)\). Thus abc holds on this part of the Fermat residual. [Proof](../notes/codex/two-prime-fermat-numbers.md)

The squarefree part of either neighbor \(2^N\pm1>1\) is \(\gg N^2/\log^2(2N)\), apart from 9. The associated Pell trace occurs at index one, or index two for minus and even \(N\). This excludes a repeated even-exponent cofactor for either sign when the other prime is \(o(N^2/\log^2 N)\). Exact continued fractions for both signs at \(2\le N\le100\) matched every predicted index. The odd-exponent Mersenne case still survives. [Pell proof](../notes/codex/squarefree-parts-of-binary-neighbors.md)

For signed perfect-power repunits, simultaneous interpolation gives quantitative bounds on the portion of the base at which the root is congruent to one. At an unbounded base, at least \(1/3-o(1)\) of its logarithmic size must come from primes where the root has order \(\ell\), the odd prime power exponent. The proportion tends to one if \(\ell\) grows. Bugeaud's existing positive-base theorem and its thresholds are compared in the note. [Localization proof](../notes/codex/prime-parts-of-a-perfect-power-repunit.md)

Native leaves requested Sol/high, runtime model/effort independently unobserved. The finite Pell check, binomial coefficients, interpolation identities and degree boundary checks passed. These conclusions do not settle the unrestricted conjecture.
