# Typical abc quality through depth four on consecutive seeds

Here $t$ varies on $[X,2X]$, $c=2t+1$, and $R_j=\operatorname{rad}(a_jb_jc_j)$. Use $Q_j=\log c_j/\log R_j$ for the abc quality. We use $o_{\mathbb P}(1)$ for a quantity tending to zero in probability as $X$ grows. The dyadic composition in [v5 (2.4)](../../../paper/main-v5.tex) gives $R_j=R_0\prod_{i<j}\operatorname{rad}E_i$ exactly, and $c_j=c^{2^j}$.

**At depths zero through three** the respective qualities tend in probability to $1/3,2/3,4/5,8/9$. Indeed $R_0=\operatorname{rad}(t(t+1)c)$ and the three linear factors are pairwise coprime. For each of them the mean of $\sum_{p,a\ge2}\mathbf1_{p^a\mid L(t)}\log p$ is bounded independently of $X$: the main terms are dominated by a constant times $\sum_p\log p/[p(p-1)]$, and the errors per prime are $O(\log X/X)$ with $p\ll\sqrt X$. The prime 2 satisfies the same elementary bound for the varying even leg and never divides $c$. The first two nonconstant layers have degrees two and four and a bounded joint mean of $\log W_3$ by the [quartic audit](abc_consecutive_seed_w3_audit.md). Dividing these bounded nonnegative losses by $\log c$ gives $o_{\mathbb P}(1)$ by Markov. The degrees accumulated in $R_j$ are therefore $3,3,5,9$.

**At depth four** the new handwritten octic estimates would imply, for every $\epsilon>0$,
$$
 \Pr\bigl(16/17-\epsilon\le Q_4\le 200/151+\epsilon\bigr)\longrightarrow 1 .
$$
The own radical consequence is $\operatorname{rad}|h(c)|\ge c^{77/25-\epsilon}$ outside a set of density zero. Let $q=\prod_p p^{\lfloor v_p(h)/3\rfloor}$ be the largest cube divisor's base and $K=\prod_p p^{(v_p(h)-3)_+}$. Pointwise
$$
 2\log\operatorname{rad}|h|\ge\log |h|-\log q-\log K .
$$
This follows prime by prime from $v-\lfloor v/3\rfloor-(v-3)_+\le2$ for every $v\ge1$. The [composite cube-divisor bound](abc_octic_cube_ranges.md) gives $q\le c^{46/25}$ except on $O(X^{0.996})$ inputs, adjusting fixed dyadic constants. The [fourth-power argument](abc_octic_clipped_distribution.md) gives bounded mean of $\log K$, hence $\log K=o_{\mathbb P}(\log c)$. As $|h(c)|\asymp c^8$, this yields the claimed exponent $(8-46/25)/2=77/25$. Now $R_4=R_3\operatorname{rad}|h|$ and $\log R_3/\log c\to9$ in probability. Hence $\log R_4/\log c\ge302/25-o_{\mathbb P}(1)$, while the pointwise upper bound $R_4\ll c^{17}$ gives the other side. The denominator of the quality is positive throughout.

This result uses the complete cube-divisor upper band, including composite bases, and the proposed fourth-power tail. Their geometric specialization is a research argument subject to further expert checking. The evidence for $W_4=1$ remains its local product and finite counts. These quality bounds do not transfer to increasing depths of the seed $(1,8,9)$.

## An elementary criterion for hits at every fixed depth

Let $n\ge1$ be fixed and put $D=2^n+1$. A hit means $R_n<c_n$. On $X\le t\le2X$ put $B_n=\{t:p^2\mid E_i(t)\text{ for some }i<n,\ p>c/4\}$. Then
$$
 B_n\subseteq\{R_n<c_n\},\qquad
 \#\bigl(\{R_n<c_n\}\setminus B_n\bigr)\ll_n X/\log X .
$$
For each $\delta>0$, all but $O_{n,\delta}(X/\log X)$ **non-hits** have quality within $\delta$ of $2^n/(2^n+1)$. In particular any closed interval strictly between that value and 1 sees only $O_{n,\delta}(X/\log X)$ seeds. These conclusions require no large-square theorem.

The underlying integer implication also holds for composite square bases. Its [Lean proof](ConsecutiveHitCriterion.lean) checks that $q^2\mid P$ implies $q\operatorname{rad}P\mid P$, and uses $4P<cH$ and $4q\ge c$ to deduce $\operatorname{rad}P<H$.

For the proof use the actual positive height product
$$
 P=t(t+1)c\prod_{i<n}E_i,\qquad R_n=\operatorname{rad}P .
$$
All its listed nonconstant integer factors are pairwise coprime, by v5. Since $t(t+1)c=(c^3-c)/4$ and $E_i<c^{2^i}$ for $i\ge1$, one has $P<c^D/4$, while $P\asymp_n c^D$ for large $c$ by the leading terms of the fixed layer polynomials. If $p^2\mid P$, then $R_n\le P/p$. Hence any $p>c/4$ with $p^2\mid P$ gives a hit. For large $c$ the linear factors cannot have such a prime square.

The contribution $S$ to $\log(P/R_n)$ from primes $p\le c/4$ has uniformly bounded mean. Enlarge the cutoff to $2X$ for this upper bound. Each fixed nonconstant layer polynomial has at most its degree many roots modulo *every* odd prime power, by the simple-root computation. Each of the three linear factors has at most one class, including the prime 2 when relevant. Therefore
$$
 \frac1X\sum_{X\le t\le2X} S(t)
 \ll_n \sum_p\frac{\log p}{p(p-1)}
       +\frac{\pi(2X)\log X}{X}\ll_n1 .
$$
The second term allows one endpoint error per class per exponent up to $\log (C_nX^D)/\log p$. On the complement of $B_n$, $S$ is the whole loss. Every hit requires $\log(P/R_n)\ge\log c-O_n(1)$. Markov gives both assertions, using $\log P=D\log c+O_n(1)$. The same proof permits any fixed constant multiple of $X$ in the prime cutoff, with symmetric difference $O_n(X/\log X)$ on the dyadic shell by a direct prime count.

Consequently, a density-zero set of hits is **equivalent** to $Q_n\to2^n/(2^n+1)$ in probability. Either condition implies the full natural density of $W_n=1$ equals its local product: bound squares at $Y<p\le2X$ by $O_n(X/Y+\pi(2X))$, and larger squares by the preceding event. The finite local sieve then gives the limit. Equality only for the single squarefree residue event does not by itself control squares hidden at inputs that already fail locally.

For $n=4$ the handwritten lower prime band for the octic and the existing large-prime tails for the two earlier layers further imply that almost every hit in an absolute-density sense has $Q_4\ge16000/15999-o(1)$. More precisely, for each fixed $\delta>0$, the number of hits with $Q_4<16000/15999-\delta$ is $O_\delta(X/\log X)$ in the shell. Once the negligible lower band and the earlier layers are removed, a hit outside the preceding error has a square prime $p\gg c^{1.001}$ in the octic, so $R_4<c^{17}/(4p)\ll c^{15.999}$. Conversely if the full $W_4=1$ density differs from the Euler prediction, or if its lower and upper densities differ, a subsequence of height cutoffs carries a positive fraction of such exceptional-quality hits. Complete squarefreeness at depth four and the size of that exceptional set stay open. [Square-divisor ranges](abc_octic_square_ranges.md)

### A quantitative identity for the missing squarefree density

Let $Y=(\log X)/10$ and let $G_Y$ be the set passing all square tests at primes $p\le Y$ in the first $n$ layers. On $X\le t<2X$, write $H_n$ for the hit set and $D_n^{\rm loc}$ for the full local squarefree product. At every fixed $n\ge1$,
$$
 \#\{W_n=1\}+\#(H_n\cap G_Y)
       =D_n^{\rm loc} X+O_n(X/\log X).
$$
All counts are restricted to this shell. The indicator sum differs from $\mathbf1_{G_Y}$ only when (i) a squarefree survivor is nevertheless a hit or (ii) an input in $G_Y$ has a failed layer and is a non-hit. The first is contained in $H_n\setminus B_n$. For the second, a witnessing prime satisfies $Y<p\le c/4$. The elementary root bound above counts this by $O_n(X/Y+\pi(2X))$. The period $\prod_{p\le Y}p^2=\exp((2+o(1))Y)$ is $o(X/\log X)$, so counting complete periods gives $\#G_Y=D_n(Y)X+o(X/\log X)$. Finally $0\le D_n(Y)-D_n^{\rm loc}\ll_n1/Y$ by a union bound. This explicitly identifies the missing term as **hits surviving the small-square sieve**. In particular a scarcity of hits among these survivors suffices even if small-prime-marked hits are common. The result uses only the elementary progression bounds, the prime number theorem for this convenient period cutoff, and v5.

### Exact finite check

At depth four the first 7,500 seeds contain 258 abc hits. Seven have a squared layer prime $p>c/4$, at $(t,p)=(15,17),(22,17),(35,31),(54,31),(358,271),(2486,1409),(3518,1823)$. This illustrates the size of the finite-height discrepancy. The other 251 hits satisfy the integer radical test exactly. The largest quality was 1.1565448094… at $t=2$, the only input above $289/250$ by exact integer comparison. All factors in this comparison were reconciled with the exact layer values and recursively checked, including 53,097 Lucas-certified candidates and 7,396 trial-certified candidates. [Verifier](abc_consecutive_quality_check.py)

```sh
python3 abc_consecutive_quality_check.py --last 7500
```
