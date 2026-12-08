# Quantitatively many endpoint-exceptional ABC triples

For \(C>0\), let \(N_C(X)\) count distinct primitive positive triples of height \(c\le X\) with
\[
\log\frac{c}{\operatorname{rad}(abc)}
>C\frac{\sqrt{\log c}}{\log\log c}
\]
and \(c>e\). The denominator lies outside the square root in Bright's Theorem 3.1. [Bright, 2024](https://arxiv.org/pdf/2301.11056)

Put
\[
C_0=4\sqrt{e/0.998388}.
\]
For any \(\tau>0\), if \(C<C_0e^{-\tau/2}\) and \(0<\xi<(\tau/2)C_0e^{-\tau/2}\), then for all sufficiently large \(X\),
\[
N_C(X)\ge
\exp\left(\xi\frac{\sqrt{\log X}}{\log\log X}\right).
\]
For instance, \((C,\xi)=(6.5969,0.0032)\) and \((6.567,0.032)\) both qualify. At \(C=6.6\), one may take \(\xi=0.00013\) by setting \(\tau=0.00004\). More generally if \(C_0/e<C<C_0\), the liminf of the normalized logarithmic count is at least \(C\log(C_0/C)\).

## Counting differences within the congruence cell

Use the 22-bin bounded logistic histogram and its fine refinement from the [spherical-code construction](endpoint-threshold-projection.md). Denote its entropy parameter by \(H\), half-distance threshold by \(D/2\), and fixed reserve rate by \(\rho=.00386\). Its spherical-code argument proves that any subset of one histogram cell whose distinct points all have mean scaled absolute difference **above** \(D+o(1)\) has at most \(e^{\rho n}\) points, where \(n\) is the number of selected odd primes. In particular the graph joining distinct pairs of mean scaled absolute difference at most that threshold has independence number at most \(e^{\rho n}\). The independent interval certificate gives
\[
Q:=(D/2)\exp(2+\rho-H)<0.998388 .
\]
It can be replayed with `python3 -B notes/codex/endpoint_projection_certificate.py`. [Spherical-code input, Cohn–Zhao Eq. (2.6)](https://arxiv.org/pdf/1212.5966)

Take the odd primes \(p_i\le y\), put \(L=\log y\), and choose a scale \(A=\lfloor ay\rfloor\) for a fixed coefficient \(a>0\). There are \(N\ge\exp(n(\log A+H+o(1)))\) histogram exponent rows. Bin them by unit-width intervals in \(\sum v_i\log p_i\) and by their odd residue modulo \(2^k\). The real bins cost only \(O(\log y)=o(n)\) in the logarithmic budget. Choose \(k\) to reserve \(e^{(\rho+\tau)n}\) rows in a cell. In particular
\[
k\log2\ge n(\log A+H-\rho-\tau+o(1)).
\]

Let \(m\) be the number of rows in this cell and \(b\le e^{\rho n}\) its independence bound. Turán's theorem on the complement, or the elementary average-degree independence bound, gives at least \((m^2/b-m)/2\) close edges. Each unoriented exponent difference labels at most \(m\) edges, since fixing a starting row determines its partner. Thus there are at least \((e^{\tau n}-1)/2\) distinct differences up to sign. A difference gives a reduced positive rational \(U/V>1\), and unique factorization makes it injective into the ordered triples \((U-V,V,U)\). If one counts unordered summands, multiplicity is at most two.

Every one of these triples satisfies
\[
\begin{aligned}
\log(c/R)&\ge n(\log a+1+H-\rho-\tau+o(1)),\\
\log c&\le a(D/2+o(1))y^2 .
\end{aligned}
\]
For the first inequality the gap is divisible by \(2^k\), and the odd support radical is at most \(\prod_i p_i\). Use \(\sum_i\log p_i/n=\log y-1+o(1)\). The second inequality uses the close-edge distance, weighted by \(\log p_i\le\log y\), and the common real bin. These bounds hold uniformly for every close edge, even when many edges give one difference.

## Optimizing the row scale

Set \(S=H-\rho-\tau\). The optimal scale for the ratio of the gain to the square root of log height satisfies \(\log a=1-S\). It makes the gain \((2+o(1))n\) and the height bound \((\Lambda+o(1))y^2\), with
\[
\Lambda=aD/2=(Q/e)e^\tau .
\]
By monotonicity of \(\sqrt t/\log t\) for large \(t\), the coefficient of each produced triple is at least \(4/\sqrt\Lambda-o(1)>C_0e^{-\tau/2}-o(1)\). The gain lower bound also forces all output heights to grow. For any fixed small \(\sigma>0\), take \(y=(1-\sigma)\sqrt{\log X/\Lambda}\). All the triples then have \(c\le X\), and \(\tau n\sim2\tau(1-\sigma)\Lambda^{-1/2}\sqrt{\log X}/\log\log X\). This proves the asserted abundance with any strict coefficient and count margins. Letting \(\tau\) approach \(2\log(C_0/C)\) from below gives the displayed liminf version.

The multiplicity argument yields distinct triples; it does not assert simultaneous disjoint supports. An infinite sequence with pairwise disjoint smooth-coordinate supports, if desired, follows by omitting all previously used primes from the rows before choosing each new sufficiently large \(y\). At each stage this omits only a fixed finite set and does not change the asymptotics. No disjointness of the full radicals is claimed.

## Exact section norm

The exact unweighted height body is \(K_n=\{x:\sum x_i^+\le1,\ \sum x_i^-\le1\}\), the difference body of the standard simplex. Its orthants have volumes \(1/(j!(n-j)!)\), so \(\operatorname{vol}K_n=\binom{2n}{n}/n!\). The \(\ell_1\) ball of radius two has volume \(4^n/n!\). Their ratio is asymptotic to \((\pi n)^{-1/2}\). Thus switching bodies in a pure volume argument changes only a subexponential factor and cannot improve the leading coefficient by volume alone. The real-log bins isolate the almost-balanced section needed for the sharper packing argument above.
