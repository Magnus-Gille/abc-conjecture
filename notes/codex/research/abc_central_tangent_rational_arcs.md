# Simultaneous rational approximations to the auxiliary root of a central square

Working note, 3 December 2026. For a true central square $p^2\mid h(c)$, take $X<c\le 2X$ odd and $a_0X^2\le p\le a_1X^2$ for fixed positive $a_0,a_1$. Let $y\bmod p^2$ solve $8(c^2-2)y\equiv c^4\pmod {p^2}$, so $2y^2\equiv c^2-1\pmod{p^2}$. The earlier two-defect argument handles small $|y|$. Here the center can be any rational with bounded denominator. Write $\|t\|$ for the distance to the nearest integer.

For $1\le B\le X$, $1\le H\le X^D$ and fixed $D$, the number of true pairs for which
\[
        \min_{1\le b\le B}\|b y/p^2\|\le H/p
\]
is $\ll_{a_0,a_1,D,\epsilon}B(B+H)H^2X^\epsilon$. Thus at fixed $H$ the union over **all denominators** $b\le X^{1/2-\delta}$ has a power saving, as does the simultaneous choice $B=H=X^{1/4-\delta}$. This gives a restriction on the modular auxiliary coordinates of actual hits; no estimate for hits outside these rational arcs is implied. [Integer-lift norm argument](abc_isolated_octic_tangent_companion.md)

For a witness choose an integer $a$ such that $w=b y-a p^2$ has $|w|\le Hp$. Define
\[
 k=(2w^2-b^2(c^2-1))/p^2,\quad l=(bc^4-8(c^2-2)w)/p^2,\quad t=bl.
\]
They are integers with $|k|\ll H^2+B^2/X^2\ll H^2$ and $|l|\ll B+H$. Squaring the second equation and substituting the first shows that $P=p^2$ satisfies
\[
 l^2P^2-[2blc^4+32k(c^2-2)^2]P+b^2h(c)=0.
\]
Its discriminant is $128(c^2-2)^2Q(c)$ where
\[
 Q(c)=A c^4+L c^2-L,\quad A=k(t+8k),\quad L=t^2-32k^2.
\]
Therefore $2Q(c)=z^2$ for an integer $z$ (when $l\ne0$) and
\[
 (2Ac^2+L)^2-2Az^2=L(L+4A),\qquad L+4A=t(t+4k).
\]
For $A L(L+4A)\ne0$ and each prescribed $k,t$, the ideal-divisor and quadratic-unit argument in the integer-lift note bounds the number of possible inputs $c$ by $X^{o(1)}$, uniformly at the polynomial heights here. Its trace recovers $c^2$. Each input has a bounded number of central square primes. There are only $O(B(B+H)H^2)$ pairs $k,t$, and recovering individual witnesses $a,b$ is unnecessary.

The degenerate cases cover even denominators as well. If $k=0$, $(w/b)^2=(c^2-1)/2$ is an integer, so $w/b$ is integral and $c$ belongs to the Pell row. It costs $O(1)$ seeds in a dyadic shell and eventually has no central squares. If $t=0$ then $l=0$ and $c^2-2$ divides $bc^4$; coprimality with $c$ forces $c^2-2\mid b$, impossible for $b\le X$ at large $X$. If $k\ne0$, $L=0$ is excluded by irrationality of $\sqrt{32}$. At $t=-4k$, the number $2Q(c)=8k^2(c^2-2)^2$ is a nonsquare. At $t=-8k$, it equals $64k^2(c^2-1)$ and lies outside the squares for $c>1$. This proves the simultaneous bound.

There is also an effective pointwise corollary. For $M=\max(1,b,|w|/p)$ with $b\le X$, the coefficients of the separable quartic $2Q$ are $O(M^4)$, since $k,t=O(M^2)$. Applying the cited effective quartic integral-point estimate to $2Q(c)=z^2$ gives $\log c\ll M^{51200}$. The exceptional Pell family has an effective cutoff at each fixed central scale. Consequently every sufficiently large true hit and all denominators $1\le b\le X$ satisfy
\[
 \max\{b,\;p\|b y/p^2\|\}\gg_{a_0,a_1}(\log c)^{1/51200}.
\]
The constants are effective but have not been numerically evaluated. [Bérczes–Evertse–Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4) · [Pell specialization](abc_isolated_octic_pell_rows.md)

**Algebraic certificate.** One can take the square witness explicitly as $z=-2lw-4k(c^2-2)$. Seven ring identities, including this witness, both exceptional values and the two companion completions of squares, have been typechecked in Lean 4.34.1. The norm-counting, sieve and effective-height steps are mathematical arguments in the notes. [Lean file](CentralTangentIdentities.lean)

## An empty band for every small denominator

At the concrete width $H=1$ the simultaneous count has a stronger, pointwise replacement. At every sufficiently large true central hit and **every** integer
\[
           1\le b < \sqrt2\,p/\sqrt{c^2-1}
\]
one has
\[
 p\|b y/p^2\| \ \ge\ \sqrt{1+\frac{b^2(c^2-1)}{2p^2}}\ >1.          \tag{*}
\]
In particular all neighborhoods $|y/p^2-a/b|\le1/(bp)$, for all numerators and denominators up to a constant multiple of $c$ in the fixed central band, are empty of the true auxiliary residue. This bound is pointwise at width one, while the counting estimate also treats widening neighborhoods.

Indeed take the least absolute $w\equiv by\pmod{p^2}$. Since $c$ and $p$ are odd, $k=(2w^2-b^2(c^2-1))/p^2$ is an even integer. The displayed upper bound on $b$ forces $k>-2$, so $k\ge0$. The case $k=0$ is on the Pell row, whose eventual absence at every fixed central scale was proved independently. Otherwise $k\ge2$, whence $2w^2\ge2p^2+b^2(c^2-1)$, proving (*). For non-Pell seeds the inequality needs no lower cutoff on $c$. The signed least absolute value on the left is scaled by $p$, as $|w|=p^2\|b y/p^2\|$.

**A wider pointwise gap at polynomially many denominators.** At sufficiently large central hits there is a constant $c_0>0$ depending only on the band such that, for all $1\le b\le c_0p^{1/6}$,
\[
 p\|b y/p^2\|\ \ge\ \sqrt{5+b^2(c^2-1)/(2p^2)}.
\]
Indeed $k\equiv 2w^2\bmod 8$ as $c,p$ are odd. In this range $k>0$ by (*) and the removal of the Pell row. It suffices to rule out $k=2,8$. Write $k=2r^2$ with $r=1,2$, and put $d=|w|-rp$. Then $d$ is a positive integer and $2d(2rp+d)=b^2(c^2-1)$ entails $rd\ll b^2$. The two homogeneous Pell quartics $P_\pm(U)=b^4F_\pm(U/b)$ from the [Pell factorization](abc_isolated_octic_pell_rows.md) have product $b^8g(1+2(U/b)^2)$ with $g(c^2)=h(c)$. Since $b$ is a unit modulo $p^2$ and $2w^2\equiv b^2(c^2-1)\bmod p^2$, their product vanishes at $U=|w|$ modulo $p^2$. They cannot both vanish modulo $p$: their sum and difference would force both $(2U^2+b^2)^2$ and $U b(2U^2-b^2)$ to vanish, impossible at odd $p\nmid b$. Neither polynomial has a rational zero, as that would give one for irreducible $g$. For the factor $P$ that vanishes modulo $p^2$, Taylor expansion at $d$ gives
\[
  p\mid P(d),\qquad P(d)/p+rP'(d)\equiv0\pmod p.
\]
If $d\le Cb$ for a fixed large $C$, the first divisibility gives $p\ll b^4$. For $d>Cb$, both $P(d)$ and $P'(d)$ are positive by the dominant quartic term, with sizes $O(d^4)$ and $O(d^3)$. The second divisibility yields $p\ll d^4/p+r d^3\ll b^8/p+b^6$, hence $p\ll b^6$. Choosing $c_0$ sufficiently small excludes both candidate values of $k$. The next possible positive integer congruent to zero or two modulo eight is 10.

The [finite replay](abc_central_tangent_rational_check.py) verifies the norm identities, the two denominator parities and the unique vanishing Pell factor in 28,080 cases at actual lifted roots. The 720 deliberately constructed zero-$l$ examples exercise the exceptional normalization outside the small-denominator range.

The same argument excludes all positive square values of $k/2$ in that denominator range: in the Taylor proof $r$ can be any positive integer, since $rd\ll b^2$ and all constants in the bound $p\ll b^6$ are uniform in $r$. If $\operatorname{lcm}(1,\ldots,M)\mid b$, no positive nonsquare $m=k/2\le M$ can occur either. At a prime dividing $m$ to odd order, $w^2\equiv m p^2\bmod b^2$ would give a square of that same odd valuation, since $m\mid b$ and $p\nmid b$. Here $(c^2-1)/2$ is integral. Thus $p\|b y/p^2\|>\sqrt M$ on these denominators. For instance $M=\lfloor0.1\log p\rfloor$ and $b=\operatorname{lcm}(1,\ldots,M)$ eventually satisfy the denominator cutoff by the prime number theorem.
