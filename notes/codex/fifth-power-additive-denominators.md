# Additive decompositions at a sparse fifth-power hit

Fix a fifth-power-free integer \(m>1\). Write \([n]_S=\prod_{\ell\in S}\ell^{v_\ell(n)}\) and \(n_{S'}=n/[n]_S\) for a finite set of primes \(S\) and a positive integer \(n\). This note gives a restriction on denominators of the [near-fifth-power hits](carella-v3-fifth-power-count.md), including denominators that contain large squares with varying prime factors.

## A Subspace Theorem estimate

Fix an irrational real algebraic number \(\alpha>0\), integers \(h,j\ge1\), and \(\sigma,\delta,C>0\). Suppose positive integers \(a,p\) satisfy \(|p-\alpha a|\le C a^{-\sigma}\). For all sufficiently large \(a\), **every** positive integral decomposition
\[
a=x_1+\cdots+x_h,\qquad p=y_1+\cdots+y_j
\]
satisfies
\[
\prod_i(x_i)_{S'}\prod_i(y_i)_{S'}>a^{1+\sigma-\delta}.
\]
The threshold can depend on all the fixed data. The proof uses the integer form of the simultaneous archimedean and nonarchimedean Subspace Theorem. Related applications to the digits of convergent denominators appear in Bugeaud and Nguyen, Theorem 1.5. [Bugeaud–Nguyen](https://arxiv.org/pdf/2209.07485)

Suppose infinitely many decompositions violated the estimate. Choose a rational subspace of minimal dimension containing infinitely many of their vectors \((x,y)\) with unbounded \(a\). On this subspace some subset \(w_1,\ldots,w_r\) of the original coordinates gives linear coordinates. Write \(a=\sum d_iw_i\), \(p=\sum e_iw_i\), with fixed rational coefficients. Since each original summand is positive and \(p\asymp a\), all the \(w_i\) are \(O(a)\). On a subsequence there is a fixed \(l\) with \(d_l\ne0\) and \(w_l\gg a\). Irrationality implies \(e_l-\alpha d_l\ne0\).

At infinity replace the \(l\)-th coordinate form by \(\sum(e_i-\alpha d_i)w_i\), leaving the others unchanged. At each prime of \(S\) use the coordinate forms. In each place the forms are independent. The product of their absolute values over the specified places is at most
\[
C a^{-\sigma} w_l^{-1}\prod_i(w_i)_{S'}
\ll a^{-1-\sigma}\prod_i(x_i)_{S'}\prod_i(y_i)_{S'}
\le O(a^{-\delta}).
\]
The integer height of \(w\) is \(O(a)\). Dividing \(w\) by its gcd can only decrease the product: a common scalar \(g\) contributes \((g/[g]_S)^r\ge1\). The Subspace Theorem puts all the sufficiently large solutions in finitely many proper rational subspaces, contradicting minimality. For the primitive-vector formulation, the bounded primitive directions already lie in finitely many lines; if the minimum dimension was one, the error is a fixed nonzero multiple of the growing single coordinate. This handles that case directly.

## Consequences for the window

If \(p^5<ma^5\le p^5+p^3\), then \(0<m^{1/5}a-p\le1/(5p)\) by the mean value theorem, and \(p\asymp_m a\). Taking \(j=1\) and using \((p)_{S'}\le p\) gives \(\prod_i(x_i)_{S'}>a^{1-\delta}\) eventually, after absorbing constants. No primality assumption is needed for this inference.

For example, suppose a divisor \(d\mid a\) is a sum of at most \(k\) positive integers with all prime factors in \(S\). Multiplying the summands by \(a/d\) decomposes \(a\) with product of outside parts at most \((a/d)^k\). Hence \(d<a^{1-1/k+\epsilon}\) eventually, for every fixed \(\epsilon>0\). In particular only finitely many hits have a divisor \((U+V)^2\ge a^{2/3+\epsilon}\) with \(U,V\) supported on a fixed \(S\). Enlarge \(S\) to include 2 and use the three terms \(U^2,2UV,V^2\). Here the primes dividing \(U+V\) may vary freely.

There is also a direct condition on the gap \(g=ma^5-p^5\) for coprime \(p,a\). The squarefree homogeneous form \(XY(mY^5-X^5)\) of degree seven obeys Proposition 3.1 of Bugeaud–Evertse–Győry. It gives \((pa g)_{S'}\gg a^{5-\epsilon}\), whereas \(pa g\ll a^5\) in the window. Thus \([pa g]_S\ll a^\epsilon\) and \(g\gg a^{3-\epsilon}\) for each fixed \(m,S,\epsilon\). Combined with \(\operatorname{rad}(ma)^7\le p^5\), this forces at least \(a^{2/7-o(1)}\) of \(a/\operatorname{rad}(a)\) to come from outside each fixed \(S\). The estimates leave arbitrary moving square divisors and varying fifth-power-free cores open. [Bugeaud–Evertse–Győry, Proposition 3.1](https://arxiv.org/html/1708.08290#S3)

More precisely the gap and both additive decompositions obey one inequality. For fixed \(S\) containing only primes away from \(5m\), coprime \(p,a\) with \(p\asymp_m a\) satisfy, for all sufficiently large \(a\),
\[
|g|_{S'}\prod_i(x_i)_{S'}\prod_i(y_i)_{S'}>a^{5-\delta}.
\]
Here \(|g|_{S'}\) means the outside part of \(|g|\). In the preceding proof take \(\alpha=m^{1/5}\). At the real place the error is \(O_m(|g|/a^4)\) by the difference of fifth powers, giving a factor \(O_m(|g|/a^5)\) after dividing by \(w_l\). At a prime \(\ell\in S\) dividing \(g\), both \(p,a\) are units. The root \(p/a\bmod\ell\) of \(X^5-m\) lifts to \(\alpha_\ell\in\mathbb Q_\ell\); its derivative is a unit, so \(|p-\alpha_\ell a|_\ell=|g|_\ell\). As \(p=\sum e_iw_i\) is a unit here, some \(e_i\ne0\) has \(|w_i|_\ell\gg1\). Replace its coordinate form at this place by \(\sum(e_i-\alpha_\ell d_i)w_i\). The replacement preserves independence since no root of \(X^5-m\) is rational. Only finitely many local roots, indices and subsets of \(S\) arise, so fix them on a subsequence. The total product is now \(O(|g|_{S'}a^{-5}\prod(x_i)_{S'}\prod(y_i)_{S'})\). The same minimal-span argument applies. In dimension one the ratio \(p/a\) would be fixed and coprimality bounds the two integers.
