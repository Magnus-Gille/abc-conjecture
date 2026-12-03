# Large values of the transfer defect

Let \(\Delta(x)\) be the limiting proportion of starts with \(W\ge x\). On the consecutive-seed line use the established density for \(W=W_3\). In the primitive box use the full integer law at a fixed pair \((d,n)\) in its proved range \(\varphi(2d^n)\le12\). All logarithms are natural. As \(x\to\infty\),
\[
 \log\bigl(x\Delta(x)\bigr)
   \sim \sqrt{8\kappa}\sqrt{\frac{\log x}{\log\log x}} .
\]
On the line \(\kappa=2\), giving the constant **4**. In the box \(\kappa\) is the number of divisors \(k>2\) of \(2d^n\), giving **\(\sqrt{24}\)** for \(d=2,n=3\). The formula also holds for the finite-depth local model whenever a global law is unproved; in that case it describes only that model. A separate CRT bound below applies at actual finite height in **all** fixed depths. [Line law](abc_consecutive_seed_w3_audit.md) · [Box law](abc_transfer_box_moments.md)

## A weighted reciprocal radical

Denote the root count at an eligible prime by \(r_p\). It is bounded at fixed depth. On the consecutive line
\(r_p=\sum_{1\le j<n}2^j{\bf1}_{p\equiv\pm1\bmod 2^{j+2}}\); in a box use the companion's sum over \(k>2,\ k\mid2d^n\). Set the count to zero at excluded primes. In either case
\[
 \sum_{p\le t}r_p\sim \kappa t/\log t .
\]
Indeed each index contributes \(\varphi(k)/2\) on two reduced classes modulo \(k\). The fixed-modulus prime number theorem gives mean one per index. The line has \(n-1\) nonconstant indices. The discussion assumes \(\kappa>0\). [Prime number theorem in arithmetic progressions, Theorem 4.12](https://kskedlaya.org/ant/chap-primes-in-ap.html)

Write \(D=\Pr(W=1)>0\). The law of an integer value has the form
\[
 \Pr(W=m)=\frac{D}{m}\prod_{p\mid m} b_p,\qquad
 b_p=\frac{r_p(p-1)}{B_p-r_p},\qquad
 B_p=\begin{cases}p^2&\text{line},\\p(p+1)&\text{box}.\end{cases}
\]
This follows from the one-level geometric lifting probabilities. In particular \(b_p=r_p/p+O(p^{-2})\). The following argument adapts the classical reciprocal-radical calculation to the Frobenius weights and the defect tail. [De Bruijn and van Lint, Acta Arithmetica 8 (1963)](https://research.tue.nl/en/publications/on-the-number-of-integers-leq-x-whose-prime-factors-divide-n/)

For any nonnegative \(b_p=r_p/p+O(p^{-2})\) and \(\nu=0\) or \(1\), put \(a(m)=\prod_{p\mid m} b_p\) and
\[
 F_\nu(s)=\sum_{m\ge1}\frac{a(m)}{(m\operatorname{rad}(m)^\nu)^s}
       =\prod_p\left(1+\frac{b_p p^{-\nu s}}{p^s-1}\right),\qquad s>0.
\]
Write \(L=\log(1/s)\). As \(s\downarrow0\),
\[
                 \log F_\nu(s)\sim \frac{\kappa}{s L}.
\]
Here are details since errors of a fixed factor would affect the final constant. Set \(U=1/(sL^2)\), \(V=1/s\), \(Z=\exp(L^2)\). The primes up to \(U\) cost \(O(\pi(U)L)=O(1/(sL^2))\). In \(U<p\le V\) use \(\log(1+t)\le t\), \(p^s-1\ge s\log p\), and dyadic intervals with \(\pi(t)\ll t/\log t\). Their total is \(O(\log L/(sL^2))\). Above \(Z\), partial summation gives \(O(1/(sL^2))\). In \(V<p\le Z\) each Euler increment is \(O(1/L)\), and \(s\log p\le sL^2=o(1)\). Taking logarithms and replacing \(p^s-1\) by \(s\log p\), the main term is \(s^{-1}\sum_{V<p\le Z}r_p/(p\log p)\sim\kappa/(sL)\) by partial summation. The \(O(p^{-2})\) coefficient error contributes \(o(1/(sL))\). All statements persist on deleting finitely many primes.

Let \(A_\nu(y)=\sum_{\log(m\operatorname{rad}(m)^\nu)\le y} a(m)\). Then
\[
                 \log A_\nu(y)\sim\sqrt{8\kappa y/\log y}.
\]
For a direct proof set \(s=s_y=\sqrt{2\kappa/(y\log y)}\); then \(s y\sim\log F_\nu(s)\). The inequality \(A_\nu(y)\le e^{sy}F_\nu(s)\) gives the upper bound. Give each \(u=\log(m\operatorname{rad}(m)^\nu)\) mass \(a(m)e^{-su}/F_\nu(s)\). Its mass outside \([(1-\delta)y,(1+\delta)y]\) tends to zero for every fixed \(0<\delta<1\). For the upper tail bound the mass by \(F_\nu((1-\eta)s)e^{-\eta s(1+\delta)y}/F_\nu(s)\); the log divided by \(sy\) tends to \((1-\eta)^{-1}-1-\eta(1+\delta)<0\) for sufficiently small \(\eta>0\). For the lower tail the corresponding exponent is \((1+\eta)^{-1}-1+\eta(1-\delta)<0\). Consequently \(A_\nu((1+\delta)y)\ge(1-o(1))F_\nu(s)e^{(1-\delta)sy}\). Sending \(\delta\) to zero proves the lower bound.

To pass to \(\Delta(x)\), its upper bound is \(D x^{-1+s}F_0(s)\) for \(0<s<1\), since each \(m\ge x\) satisfies \(m^{-1}\le x^{-1+s}m^{-s}\). Use \(y=\log x\). For a matching lower bound fix a prime \(q\) with \(b_q>0\). For every \(m\le x/q\) with \(q\nmid m\), append the unique power of \(q\) with \(x\le m q^i<qx\). These integers are distinct. Their total mass is at least \(Db_q/(qx)\) times \(A_0(\log(x/q))\) computed with the \(q\)-factor deleted. This gives the stated constant. In particular the limiting first moment of \(W\) is infinite, even though its logarithmic mean is finite in the established range.

## An unconditional growing lower bound at finite height

Let \(M_X=X^{-1}\sum_{t\le X}W_n(t)\) on the consecutive line, for fixed \(n\ge2\) and integral \(X\). Then
\[
 \liminf_{X\to\infty}
 \frac{\log M_X}{\sqrt{\log X/\log\log X}}\ \ge\ \sqrt{8(n-1)} .
\]
On admissible boxes of side \(X\) the same lower bound holds with \(n-1\) replaced by the number of indices \(k>2\) dividing \(2d^n\). This estimate uses no large-square-divisor theorem and covers the octic and higher degrees. For any diverging depth \(n(X)\), the liminf in these displays is \(+\infty\), by divisibility between successive depths. There is no asserted matching upper bound at finite height.

Use \(W=\sum_{v\mid W}\varphi(v)\). With \(M=v\operatorname{rad}(v)\), the event \(v\mid W\) consists on the line of \(R(v)=\prod_{p\mid v}r_p\) residue classes modulo \(M\), by disjointness and Hensel. For \(M\le X/2\) each has at least \(X/(2M)\) representatives. The mean is at least half the sum over such \(v\) of \(\varphi(v)R(v)/M=\prod_{p\mid v}r_p(1-1/p)/p\). Apply the estimate for \(A_1\) with these weights and \(y=\log(X/2)\).

In the box choose a fixed residue pair \((a_*,b_*)\bmod L_0\) imposing admissibility at primes dividing \(2d\), with \(b_*\) a unit. One may take \(a_*\) even, \(b_*\) odd; at 3 use \((3,2)\bmod9\) if necessary, and at other odd \(q\mid d\) use \((0,1)\bmod q\). Use only primes \(b\in(X/2,X]\) in the chosen progression; there are \(\gg_d X/\log X\). Take \(1\le a\le X/2<b\) so primitivity is automatic. For \(M\le X/(8L_0)\), \(b\) is a unit modulo \(M\). Every one of the \(R(v)\) affine projective roots gives a distinct residue for \(a\bmod M\). By CRT with \(L_0\) there are \(\gg X/(ML_0)\) admissible choices per root for each \(b\). Divide by at most \(X^2\) total starts. The resulting factor \(c_d/\log X\) in front of \(A_1\) costs \(O(\log\log X)\) in its logarithm, below the displayed scale. This proves the box bound.

## Finite thresholds on the consecutive line

Direct summation of the exact integer masses gives the following natural densities; the displayed decimals are rounded. The checker uses the certified interval for \(D\) and downward integer recurrence for each mass, bounding the accumulated floor errors.

| Threshold for \(W_3\) | Density at or above the threshold |
|---:|---:|
| 10 | 0.04557008596230 |
| 100 | 0.007543225795995 |
| 1,000 | 0.001110845519102 |
| 10,000 | 0.000186837433935 |
| 100,000 | 0.0000273431514633 |
| 1,000,000 | 0.00000379045058144 |

[Reproducible directed enclosures](abc_transfer_defect_tail_check.py)
