# Real slopes and the residual fifth-power question

Fix an integer $m\ge1$ and an interval $J=[A,B]$ with $0<A<B$. Replace the single target $m^{1/5}$ by a real slope $\alpha\in J$. The set of $\alpha$ admitting infinitely many reduced $p/a$, with prime $p$, such that

$$
 0<(\alpha a)^5-p^5\le p^3,\qquad
 \operatorname{rad}(ma)\le p^{5/7}
$$

has Hausdorff dimension exactly $6/7$ in $J$. The factor $m$ in the radical stays fixed as the real slope varies. This measures the exceptional set containing the possible algebraic targets. Membership of $m^{1/5}$ is a separate arithmetic question.

## Upper bound

For denominators $Q\le a<2Q$ the prime $p$ is comparable to $Q$. The mean value theorem gives a one-sided interval of length comparable to $Q^{-2}$ at $p/a$, uniformly on $J$. There are $O(Q)$ choices of $p$ per denominator. The radical of $a$ is at most $O_J(Q^{5/7})$. Each radical determines the prime support, and each support admits $Q^{o(1)}$ exponent vectors up to height $2Q$. Indeed the number of support primes is $k=O(\log Q/\log\log Q)$ by the factorial bound, and their exponent sum is at most $O(\log Q)$. The resulting binomial coefficient is $Q^{o(1)}$. The total $s$-dimensional covering cost over dyadic $Q$ converges for $s>6/7$.

## Matching lower bound with prime numerators

Choose distinct primes $b,d$ in $[c_0Q^{3/7},2c_0Q^{3/7}]$ and $[Q^{2/7},2Q^{2/7}]$, with small fixed $c_0>0$, and take $a=bd^2$. The two ranges are disjoint for large $Q$. For all $p/a\in J$, the radical condition holds on taking $c_0$ small enough, since $\operatorname{rad}(ma)\le\operatorname{rad}(m)bd$ and $bd/(bd^2)^{5/7}=b^{2/7}/d^{3/7}$. The prime number theorem gives $L=Q^{5/7-o(1)}$ denominators with $a\asymp Q$. Each gives primes $p$ with $p/a\in J$, automatically coprime to $a$ since $p\gg Q$ and $b,d=o(Q)$. In total we obtain $N\asymp LQ/\log Q$ distinct reduced fractions. The notation $p\gg Q$ denotes a fixed positive lower multiple of $Q$.

Spread equal probability at each center on an open one-sided interval of length $\eta Q^{-2}$, with a fixed $\eta>0$ small enough to fit in the fifth-power window and smaller than one quarter of the lower spacing constant for these reduced fractions. Centers within $O(Q^{-2})$ of the endpoints of $J$ may be omitted. On every fixed subinterval, the prime number theorem counts numerators uniformly for $a\asymp Q$. Dividing its count by the one on $J$ gives convergence to normalized Lebesgue measure. Spreading the mass changes no weak limit.

For fixed $a,a'$, a nonzero determinant $pa'-p'a$ of a center pair at distance at most $r$ is bounded by $O(rQ^2)$ and is a multiple of $g=\gcd(a,a')$. There are $O(rQ^2/g)$ such nonzero integers, each with $O(g)$ numerator pairs: the general solution steps by $(a/g,a'/g)$. Thus the off-diagonal pair mass at distance at most $r$ is $O(r\log^2 Q)$ after summing over the denominators. One may apply the bound to the centers and then to the spread intervals using the spacing lower bound. For $r\ge Q^{-1/2}$, each neighborhood permits $O(rQ/\log Q)$ primes for each denominator by the Brun–Titchmarsh inequality on intervals of length $\asymp rQ$. This improves the mass bound to $O(r)$. [Montgomery and Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

Integrating these bounds against $r^{-s-1}\,dr$ controls the off-diagonal $s$-energy uniformly for fixed $s<1$: the contribution below $Q^{-1/2}$ is $O_s(\log^2 Q\, Q^{-(1-s)/2})$. The diagonal contribution from two points in the same interval is $O_s(Q^{2s}/N)=o(1)$ if $s<6/7$. Apply Persson and Reeve's Theorem 1 after mapping $J$ linearly to $[0,1]$. Its density condition holds for the uniform weak limit. The limsup of the open interval unions has dimension at least $s$ for each $s<6/7$. [Persson and Reeve, Theorem 1](https://arxiv.org/pdf/1302.0954)

## The algebraic slope

For an actual hit write $g=ma^5-p^5$. If $m>1$ is fifth-power-free, the real slope $\alpha=m^{1/5}$ is irrational. Replacing $p^3$ by $p^{3-\delta}$, with fixed $\delta>0$, makes the approximation exponent $2+\delta$ and gives finiteness for each fixed $m$ by Roth's theorem. At the original width, every reduced $p/a$ is a principal convergent because $0<\alpha-p/a\le1/(5pa)<1/(2a^2)$. Bugeaud and Nguyen discuss the open problem of perfect powers among convergent denominators for algebraic numbers of degree at least three. The near-fifth condition also imposes a prime numerator and a specific side and constant. [Bugeaud and Nguyen, Question C](https://arxiv.org/pdf/2209.07485)

Moreover, for each fixed finite prime set $S$, every unbounded sequence of actual hits has $[ag]_S=a^{o(1)}$, where $[x]_S$ denotes its full part supported on $S$. Here is the local argument. For large $p$ the numerator is a unit at every prime in $S$. A prime dividing $a$ does not divide $g$. At a prime $q$ of unbounded $g$-valuation, $z=p/a$ lies in the compact $q$-adic unit group, and modulo powers of $q$ it approaches the roots of $X^5-m$. Only $q$-adic unit roots can occur. The polynomial has simple roots in characteristic zero, so in a sufficiently small neighborhood of one root $\xi$, $|z-\xi|_q\asymp_{m,q}|z^5-m|_q$. Compactness bounds the valuation off these neighborhoods. After taking a subsequence there are fixed choices of roots and of local cases. Use $(p-\alpha a,a)$ as the pair of real forms. Their product is bounded. At a denominator prime use $(p,a)$, at a gap prime $(p-\xi a,a)$, and at other primes coordinate forms. The product of all local factors is $\ll_{m,S}[ag]_S^{-1}$. If $[ag]_S\ge a^\epsilon$ infinitely often, the $S$-adic Subspace Theorem confines these pairs to finitely many lines. A line supplies at most one positive primitive fraction. This proves the claim. The result allows large powers of primes that vary from one denominator to the next.
