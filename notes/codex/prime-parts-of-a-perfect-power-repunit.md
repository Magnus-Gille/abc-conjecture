# How much of a repunit base can carry the principal root?

Let \(x,y\) be signed integers, \(X=|x|>1,\ |y|>1\), \(n\ge3\), and \(\ell\) an odd prime. Suppose
\[
 {x^n-1\over x-1}=y^\ell .
\]
Let \(G\) be the product of the full prime powers in \(X\) at primes \(s\) where \(y\equiv1\bmod s\), and write \(B=X/G\). Every prime of \(B\) has \(\operatorname{ord}_s(y)=\ell\), and in particular is 1 modulo \(\ell\). For any fixed \(k\ge2\) with \(k\le\ell,\ k(k-1)\le2\ell\), one has
\[
 {\log G\over\log X}
 \ \le\ {1\over k}+{k-1\over2\ell}
      +O_k\!\left({1\over n}+{\log(2\ell)\over\log X}\right)
 \tag{1}
\]
for \(n\ge k\) and \(X\ge3\). The constants are effective. Thus, along any hypothetical unbounded sequence of bases, at least \(1/3-o(1)\) of their logarithmic size lies in \(B\). For fixed \(\ell=5\) the lower proportion becomes \(7/15-o(1)\), and for \(\ell=7\) it is \(15/28-o(1)\). When \(\ell\to\infty\) the proportion in \(B\) tends to one. These are restrictions on possible solutions to the Nagell–Ljunggren equation. They do not exclude a single prime base at which the root is nonprincipal, including in the surviving signed abc equation.

For positive bases Bugeaud's Theorem 7 uses the same decomposition. Among its conclusions are an effective upper threshold \(5/6+\varepsilon\) for the principal proportion at sufficiently large bases, and an explicit exponent bound in terms of that proportion. The argument below yields (1) by simultaneous approximation and also treats negative bases. [Bugeaud, Theorem 7](https://doi.org/10.1023/A:1015825809661)

## Local roots

At a prime \(s\mid G\), put \(u=v_s(x)\). For \(s\ne\ell\), the series \(\beta=(1-x)^{-1/\ell}\) is integral and convergent at \(s\). The identity \((1-x)y^\ell=1-x^n\) implies \(v_s(y-\beta)=nu\), because the divided difference of the two powers at their common residue 1 is the unit \(\ell\bmod s\).

If \(\ell\mid x\), then \(y\equiv1\bmod\ell\). Valuation \(u=1\) is impossible since the defining equation gives \(y^\ell\equiv1+x\bmod\ell^2\) while its left side is 1 modulo \(\ell^2\). For \(u\ge2\), the binomial series defines \(\beta\in1+\ell\mathbb Z_\ell\). Its \(\ell\)-th power is \((1-x)^{-1}\); the lifting formula gives \(v_\ell(y-\beta)=nu-1\). Each binomial coefficient \({-l/\ell\choose v}\) has valuation at least \(-v-v_\ell(v!)\ge-2v\).

## Integer linear forms with the required order

Use the interpolation construction of the [two-prime Fermat note](two-prime-fermat-numbers.md) with the \(k\) functions \(f_l(z)=(1+z)^{-l/\ell}\), \(0\le l<k\), evaluated at \(z=-x\). Set \(A=1/k+(k-1)/(2\ell)\). Choose \(d_l\ge0\) with \(\sum(d_l+1)=n\) and \(d_l\le n(A-l/\ell)\). Each upper bound is nonnegative by \(k(k-1)\le2\ell\). The sum of the floors is at least \(n-k\). In each of the \(k\) rows increase its own degree by one. The integer row polynomials \(P_l\) have \(\sum_l P_l(z)f_l(z)=O(z^n)\); their determinant is a nonzero constant times \(z^n\).

The sum of the absolute coefficients in a scaled row is at most \(\exp(O_k(n\log(2\ell)))\), uniformly in \(\ell\). To see this, use the same interpolation weights and factorials as in the linked proof. Replace the least common multiple of the whole interval by the least common multiple \(L\) of the actual nonzero node differences after multiplication by \(\ell\), together with \(1,\ldots,2n+2\). The valuation proof there uses \(L^k\): the one extra hit at each prime-power level of any group stops at the maximum valuation of its actual differences. For the own group at the prime \(\ell\), division by its common step leaves ordinary integer differences covered by \(L\).

All differences lie in \(O_k(1)\) progressions \(\ell u-m\), with \(|m|<k,\ |u|\le n+1\). For \(m=0\) their least common multiple has log \(O(n+\log\ell)\). When \(m\ne0\), the terms are prime to \(\ell\). Take all \(s_0=2n+3\) terms of that progression and their absolute values. For a prime \(w\ne\ell\), the valuation of the product divided by its least common multiple is at least \(v_w(s_0!)-\lfloor\log_w s_0\rfloor\), by counting multiples of each \(w^j\le s_0\) and subtracting one. Hence that progression's least common multiple has logarithm at most
\[
 s_0\log(O(\ell s_0))-\log(s_0!)
  +\log\operatorname{lcm}(1,\ldots,s_0)+v_\ell(s_0!)\log\ell
 =O(n\log(2\ell)).
\]
The factorial factors in the interpolation weights cancel in the real size bound exactly as in the linked construction.

At every \(s\mid G,\ s\ne\ell\), the integer row value \(V=\sum_l P_l(-x)y^l\) is divisible by \(s^{nu}\). At \(s=\ell\mid G\) the first \(n\) zero coefficients of the power series and their lower valuation bound \(-2v\) give \(v_\ell(V)\ge n(u-2)\), using convergence and \(v_\ell(y-\beta)=nu-1\). Thus every nonzero row has \(\log|V|\ge n\log G-2n\log\ell\). The nonzero determinant ensures at least one such row.

On the other hand \(|y|^\ell\le 2X^{n-1}\le X^n\), so the absolute log of a nonzero row value is at most \((nA+1)\log X+O_k(n\log(2\ell))\). Comparing the two bounds proves (1).

## Uniformity as the exponent varies

For \(X\to\infty\), \(\log\ell=O(\log\log X)\). Indeed the rational product \(X^{-n}|x-1|\,|y|^\ell\) differs from 1 by exactly \(X^{-n}\). The normalized three-logarithm bound with \(\log|y|\) last gives
\[
 n\log X\ll(\log X)^2\log|y|\,\log(2\ell).
\]
The normalized coefficient is \(O(\ell)\), since \(\ell\log|y|=(n-1)\log X+O(1)\) uniformly for \(X\ge3\). Consequently \(\ell\ll(\log X)^2\log(2\ell)\). For any fixed \(n\ge3\), the repunit polynomial has at least two distinct simple roots. The effective exponent theorem for polynomial values bounds \(\ell\); the separable superelliptic height bound then bounds \(|x|\) for each possible \(\ell\ge3\). Therefore \(n\to\infty\) along every unbounded sequence of bases. Taking \(k=2\) in (1) proves the universal \(1/3\) lower proportion for \(B\). For \(\ell=5,7\) take \(k=3,4\). If \(\ell\to\infty\), use each fixed \(k\) in turn to obtain \(\limsup\log G/\log X\le1/k\), hence zero. [Normalized logarithm bound, Theorem 2.2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf) · [Bérczes–Evertse–Győry, Theorems 2.1 and 2.3](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf)

The coefficient integrality, vanishing, first nonzero coefficient and determinant were checked in 144 exact rational test cases using two or three functions and \(\ell=3,5,7,13\). The proofs of those identities are independent of the tests.
