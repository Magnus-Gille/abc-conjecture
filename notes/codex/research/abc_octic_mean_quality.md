# A mean radical and mean abc quality bound on the consecutive-seed line

Research note, 3 December 2026. A simple prime of $h(c)$ means a prime that occurs to exponent exactly one. On $X<t\le2X$ put $c=2t+1$ and let $\mathbf E_X$ denote the uniform average over the integers in this shell. For $h=c^8-32c^6+160c^4-256c^2+128$ define $B=\prod_{v_p(h)=1}p$, and $S=\log B/\log c$. Unconditionally,
$$
 0\le S\le8+o(1),\qquad \liminf_X\mathbf E_X S\ge1 .
$$
With the project's existing octic upper cube-divisor and fourth-power tail inputs, this implies
$$
 \liminf_X\mathbf E_X\frac{\log\operatorname{rad}|h(c)|}{\log c}\ \ge\ \frac{179}{50},
 \qquad
 \limsup_X\mathbf E_X Q_4\ \le\ \frac{3277}{2567}=1.2765874561\ldots .
$$
The second quantity averages the quality of each individual triple. Neither result equates the unknown squarefree probability with its local product.

## The small primes already contribute one logarithm

For each odd split prime $p\equiv\pm1\bmod32$, $h(2t+1)$ has eight roots modulo $p$ and eight modulo $p^2$. There are no roots at the other primes. Thus the mean of the sum of $\log p$ from exactly-once primes $p\le X$ is
$$
 \sum_{\substack{p\le X\\p\equiv\pm1\ (32)}}8\log p\,(1/p-1/p^2)
 +O\!\left(X^{-1}\sum_{p\le X}\log p\right)=(1+o(1))\log X.
$$
The two endpoint errors per root are bounded even for $p^2>X$. The coefficient one follows from the prime number theorem in the two classes modulo 32. Since $\log c=\log X+O(1)$ and $|h(c)|\ll X^8$, this proves the first assertion.

## Adding the cube and fourth-power bounds

Write $J=\prod_p p^{\lfloor v_p(h)/3\rfloor}$ and $K=\prod_p p^{(v_p(h)-3)_+}$. Prime by prime,
$$
 2\log\operatorname{rad}|h|\ge \log|h|+\log B-\log J-\log K,\qquad
 3\log J\le\log|h|-\log B .
$$
The first inequality is equality at exponents zero through four and follows from $v-(v-3)_+-\lfloor v/3\rfloor\le2$ at $v\ge2$. The [cube range](abc_octic_cube_ranges.md) gives $\log J/\log c\le46/25+o(1)$ outside a power-saving exceptional set. The quotient is bounded at all inputs, so its mean has the same upper bound. The [fourth-power remainder](abc_octic_clipped_distribution.md) gives $\mathbf E_X\log K=O(1)$. Now use $\log|h|/\log c=8+o(1)$ and the mean of $S$. This gives $(8+1-46/25)/2=179/50$ for the mean radical exponent. Both octic inputs are handwritten specializations of the external affine theorem.

## Averaging the quality itself

The exact integer radical identity is $R_4=R_3\operatorname{rad}|h|$. The earlier layers give $\log R_3/\log c\to9$ in probability. Large values of $Q_4$ on the exceptional inputs do not affect its mean. In detail the first two nonconstant layers have bounded positive fractional moment of their defect by the [quartic argument](abc_consecutive_quantitative_law.md). For each of the three linear factors $t,t+1,c$, an excess greater than $X^\epsilon$ forces a squarefull divisor $m>X^\epsilon$ of size $O(X)$, obtained by keeping all prime powers with valuation at least two. Squarefull integers up to $T$ number $O(\sqrt T)$ by the representation $m=a^2b^3$ with $b$ squarefree. Summing $O(X/m+1)$ over such $m$ bounds each exceptional probability by $O(X^{-\epsilon/2}+X^{-1/2})$. The same progression estimate holds for $2t+1$ after excluding even $m$. Markov on the nonlinear factors now shows $\log R_3/\log c<8$ costs a power-saving probability. Since always $Q_4\ll\log X$, that particular exception contributes $o(1)$ in mean. On its complement $Q_4\le2$, so convergence in probability permits bounded errors in the remaining argument.

The two inequalities above, the cube bound, and the bounded mean of $\log K$ yield, in probability,
$$
 Q_4\le f(S)+o_{\mathbb P}(1),\qquad
 f(s)=\frac{16}{\max(302/25+s/2,\ 35/3+2s/3)}.
$$
On $[0,8]$ the straight chord from $f(0)=200/151$ to $f(8)=16/17$ majorizes $f$. Each piece is convex and the chord exceeds the function at the only internal breakpoint $62/25$, by $95542/21370275$. Harmless $o(1)$ endpoint changes follow by continuity. The chord decreases and $\liminf\mathbf E_X S\ge1$, so its mean is at most $(7/8)(200/151)+(1/8)(16/17)+o(1)$. This proves the claimed $3277/2567$. Passing from a dyadic shell to uniformly sampled $1\le t\le T$ gives the same one-sided bounds by summing geometric subintervals; the negligible initial range can be removed using the uniform shell mean bound just proved.

## A small lower tail for the simple-prime mass

For $0<\delta<1/2$ an elementary upper-bound sieve also gives
$$
 \limsup_X\Pr_X(S\le\delta)\ \le\ \frac{8\delta}{(1+2\delta)^2}.
$$
To account for $c\asymp X$, apply the argument with $y=X^{\delta'}$ for $\delta'>\delta$, then let $\delta'\downarrow\delta$. Choose $\delta'<a<\rho<1/2$, set $z=X^a$, and sieve split primes $y<p\le z$. The event that any of these primes divides $h(c)$ twice costs $O(X/y+z)$ inputs. On the remaining set, $S\le\delta$ implies none divides $h(c)$. The elementary Selberg upper bound with weights supported on squarefree $d\le X^\rho$ gives its probability at most $1/G+o(1)$, where
$$
 G=\sum_{\substack{d\le X^\rho\\p\mid d\Rightarrow y<p\le z,\ p\ {\rm split}}}
 \mu(d)^2\prod_{p\mid d}\frac{8/p}{1-8/p}.
$$
Indeed the progression count for a squarefree modulus has error at most $8^{\omega(d)}$, and the squared-weight congruence sums cost $X^{2\rho+o(1)}$ before division by $X$. To bound $G$, divide by the unrestricted product $\prod(1-8/p)^{-1}\sim a/\delta'$. The quotient is the probability that the product $d$ of independently selected primes (selection probability $8/p$) is at most $X^\rho$. Its mean $\log d$ is $(a-\delta'+o(1))\log X$, so Markov gives $G\ge(a/\delta')(1-(a-\delta')/\rho-o(1))$. Choose $a=(\rho+\delta')/2$ and let $\rho\uparrow1/2$. This gives the displayed bound. In particular, as the upper endpoint $200/151$ from the earlier quality estimate is approached from below, its possible limiting upper tail tends to zero. This argument only uses small primes and can coexist with an unresolved set of large prime squares.

## With the revised square and cube ranges

The [revised cube proof](abc_octic_cube_simple_mass.md) lowers the upper cube exponent to $1.63$ and the [surface proof](abc_octic_square_cubic_surface.md) lowers the square exponent to $3.155$. As a consequence, $B/c^{3/50}\to\infty$ in probability. Repeating the mean calculation gives
$$
 \liminf_X\mathbf E_X\frac{\log\operatorname{rad}|h|}{\log c}\ge737/200=3.685,
 \qquad
 \limsup_X\mathbf E_X Q_4\le2982448/2355401=1.26621666\ldots .
$$
For the second bound use $16/\max(2437/200+s/2,35/3+2s/3)$ on $[3/50,8]$ up to an error tending to zero in probability, as allowed by the simple-prime theorem. The endpoint qualities are $3200/2443$ and $16/17$. The chord exceeds the function at the only interior breakpoint $311/100$ by $42556040/11327123409$, and its value at $s=1$ gives the displayed average. In particular $3200/2443=1.3098649\ldots$ is an upper quality bound in probability, with an arbitrarily small additive tolerance. These improvements inherit the new determinant specializations. The [Lean arithmetic check](MarkedLineQuality.lean) covers the chord comparisons separately from those inputs.

The [final cube cutoff](abc_octic_cube_one_tenth.md) gives still stronger rational constants by exactly this argument. Replace $1.63$ by $317/200$, the left endpoint by $21/200$, and the internal breakpoint by $649/200$. The mean radical exponent is then at least $1483/400$, the quality upper bound in probability is $800/613$, and the mean quality upper bound is $20795632/16454759<1.264$. The chord-to-function gap at the internal breakpoint is $78037792/22756931697>0$. These last substitutions were checked by exact rational arithmetic; the Lean file checks the preceding two chords.
