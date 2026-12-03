# A prime-pair refinement of the octic valuation-rank bound

3 December 2026. Let $I_X$ consist of the $N$ odd $X<c\le2X$ and set $h(c)=c^8-32c^6+160c^4-256c^2+128$. Assuming the project's reviewed geometric estimates on the square and cube cores and the stated affine theorem on all-power cores, at least $(0.44202-o(1))N$ of these seeds have
$$
     \gcd\{v_q(h(c)):q>4X,\ q\mid h(c)\}=1.
$$
This strengthens the existing numerical coefficient $0.4378629$ by changing the small-prime statistic only. A common subset of at least $(0.110505-o(1))N$ seeds has full radical degree $m^s$ for every $m\ge2$, where $s$ is the size of this same subset. This uses the octic two-owner bound for large square divisors in the final selection step. Some primary components admit substantially stronger separate bounds below. These estimates count all odd input seeds. A central square dividing $h(c)$ is compatible with every stated conclusion.

## The small-prime statistic

Write $L(c)=\sum_{q\le4X}v_q(h(c))\log_X q$ and let $Z$ be the indicator of failure of the displayed gcd condition, with empty supports included among failures. The project already proved $\mathbf E L=1+o(1)$ and $L\ge\beta-o(1)$ on failures apart from $o(N)$ when $\beta=1.69$. This uses the square- and cube-core inputs, plus the fifth and seventh cores at 1.69. Uniformly $L\le8+o(1)$. Root multiplicities are eight at the odd primes $q\equiv\pm1\bmod32$ and zero otherwise. [Original all-core argument](abc_octic_all_power_cores.md) · [Earlier centered bound and hypotheses](abc_octic_strong_diversity_sources.md)

For a fixed $0<s\le1/2$ let $w(u)=\min(u,s)$ and put $U=\sum_{q\le\sqrt X,q\mid h(c)}w(\log_X q)$. As in the preceding source, the limiting mean is $s(1+\log(1/(2s)))$ and the limiting variance is $s^2(1/2+\log(1/(2s)))$. We may subtract any nonnegative $W$ and still have $Y=U-W\le L$. Thus
$$
 \beta\mathbf EZ\le\mathbf E(LZ)+o(1)
 \le\mathbf E L-\mathbf E[(1-Z)Y]+o(1).
$$
If $z$ is a subsequential limit of $\mathbf E Z$ and $\mu,v$ are the limiting mean and variance of $Y$, centering and Cauchy–Schwarz give
$$
      \beta z\le 1-(1-z)\mu+\sqrt{z(1-z)v}.                 \tag{1}
$$
This argument permits negative $Y$. Nonnegativity is required only of $L-Y$.

Choose disjoint bins $I_i=(a_i,b_i]\subset(0,1/2]$. Let $J_i$ count distinct prime divisors of $h(c)$ with $\log_X q\in I_i$. For a pattern $t=(i,j)$, $i\le j$, with $b_i+b_j\le1/2$, put $F_t=J_iJ_j$ for $i<j$ and $F_t=\binom{J_i}{2}$ for $i=j$. Take $W=\sum_t\lambda_tF_t$ with specified nonnegative coefficients. Define
$$
 A_i=\log(b_i/a_i),\quad
 B_t=\frac{A_iA_j}{1+\mathbf1_{i=j}},\quad
 \overline w_i=A_i^{-1}\int_{a_i}^{b_i}w(u)\,du/u .
$$
Let $n_{ti}$ count the occurrences of $i$ in $t$, including $n_{ti}=2$ on the repeated bin. The limiting moments obey
$$
 \begin{aligned}
 \mathbf EW &\longrightarrow \sum_t\lambda_t B_t,\\
 \operatorname{Cov}(U,W)&\longrightarrow
     \sum_{t=(i,j)}\lambda_t B_t(\overline w_i+\overline w_j),\\
 \operatorname{Var}W&\longrightarrow
     \sum_t\lambda_t^2 B_t+
       \sum_i A_i^{-1}\left(\sum_t n_{ti}\lambda_t B_t\right)^2 .
 \end{aligned}
$$

To verify the formulas, expand products of distinct-prime indicators. For up to four distinct primes the CRT root count differs from $N\prod_q\nu(q)/q$ by $O(8^4)$. On every term their exponent caps sum to at most one, from the bounds $1/2$ on each pattern and on an additional single prime in the covariance. Summing the bounded floor errors gives $o(N)$, even at equality, from $\pi(X^b)\ll_b X^b/\log X$ for each of the fixed positive caps. This also applies to the single-prime factor in $U$ up to $X^{1/2}$. The prime number theorem in the stated progressions yields the integrals. In main-term products omitting repeated primes incurs $o(1)$ because each bin starts at a positive exponent. For $\operatorname{Var}U$, repeated-prime products at the small end are handled by the vanishing fixed-prime weight and summability of $q^{-2}$. Distinct labels cancel in a covariance, a single shared prime gives the multiplicity term $n_{ti}$, and two shared primes are the identical unordered pair, giving $\lambda_t^2 B_t$. These finite calculations require no independence hypothesis for the actual divisors.

## Exact numerical certificates

The [rational checker](abc_octic_pair_log_mass.py) evaluates every logarithm by a directed atanh series and rational interval arithmetic. For a proposed $z_0$ it verifies $u(z_0)>0$, $D(z_0)>0$ and $D'(z_0)>0$, where $u(z)=\beta z-1+(1-z)\mu$ and $D(z)=u(z)^2-z(1-z)v$. Since $\beta>\mu$ and $D$ is strictly convex, (1) excludes every $z\ge z_0$. For the one-pair calculation take bins $(0.1,0.2]$, $(0.2,0.3]$ and $\lambda_{01}=3/40$. For twelve patterns the eight bins have edges $0.05,0.10,\ldots,0.45$ and the twelve specified rational coefficients are in the checker. The repeated-bin terms are unordered.

| Statistic | $s$ | $\mu$ | $v$ | Certified good proportion | Lower bound for $D(z_0)$ |
|---|---:|---:|---:|---:|---:|
| Previous capped sum | 0.228 | 0.4070398430 | 0.0668130842 | 0.4378629 | $2.51\,10^{-8}$ |
| One prime pair | 0.22 | 0.3795371967 | 0.0519972749 | 0.44015 | $1.13\,10^{-6}$ |
| Twelve prime pairs | 0.225 | 0.3604831646 | 0.0424436991 | 0.44202 | $2.56\,10^{-6}$ |

The finite archived shells through $X=2^{20}$ cannot calibrate these particular pair weights: eleven of the twelve pairs use a bin with upper endpoint at most $0.20$, but $X^{0.20}\le16$ and the first possible odd split prime is 31. The remaining repeated bin $(0.20,0.25]$ contains at most one possible split prime, since $X^{0.25}\le32$, so its unordered pair count also vanishes. The effect proven here is asymptotic. The earlier finite ledgers independently check large-prime witnesses and their incidences. [Independent ledger and core calculations](abc_octic_core_weight_partition.md)

## Primary-specific Kummer ranks

For a fixed prime $\ell$ take $Z$ to count seeds where every valuation above $4X$ is divisible by $\ell$. If $\ell=3$, the cube-free core $r_3=h/Q_3^3$ is supported entirely on small primes at these failures. The project bound $Q_3=o_{\rm prob}(X^{1.585})$ actually gives $L\ge 8-3(1.585)=3.245$ apart from $o(N)$. [Cube-base input](abc_octic_cube_one_tenth.md)

If $\ell=5$, $L\ge2.1827$ apart from $o(N)$ on these seeds: the 5-free core has all its prime factors below the threshold and exceeds $X^{2.1827}$ outside that exception. The size-partitioned determinant exponent at this cutoff is at most $0.999977076646$ before the external epsilon. For $\ell=7$, a prime $q>4X$ with $q^7\mid h(c)$ leaves a 7-free core at most $|h(c)|/q^7\ll X$ and hence occurs at only $o(N)$ seeds by the original simple all-core cutoff $1.05$. For $\ell>7$ all large valuations are strictly less than $\ell$. Consequently, for every prime $\ell\ge7$, on the exceptional-witness set up to $o(N)$ there are no large prime factors at all, and $L=\log_X|h(c)|=8+o(1)$. If the separately reviewed fourth-power tail is used, every large valuation is at most three outside $o(N)$ and the same smoothness reduction works for $\ell=5$. The weaker fifth-core route remains available without that additional geometric argument. The smoothness assertion uses the multiplicity-weighted definition of $L$. [Fourth-power tail audit](abc_octic_fourth_peer_review.md) · [Fifth-power determinant certificate](abc_octic_core_weight_partition.py) · [Seventh-power input](abc_octic_all_power_cores.md)

The elementary discrepancy implication and the three primary rational cutoffs are also [checked in Lean 4.34.1](CentralTranslationCarry.lean), over an arbitrary linearly ordered field. The moment asymptotics and the determinant input are handwritten.

For these rows evaluate (1) with $s=1/2$ and $W=0$, so $\mu=1/2,v=1/8$. The certified good proportions and corresponding rank coefficients are

| Primary component | $\beta$ | Proportion having a nonzero large valuation mod $\ell$ | Rank / $N$ |
|---|---:|---:|---:|
| $\ell=2$ (simultaneous gcd result) | 1.69 | 0.44202 | 0.110505 |
| $\ell=3$ | 3.245 | 0.76308 | 0.19077 |
| $\ell=5$ (core bound only) | 2.1827 | 0.5999 | 0.149975 |
| $\ell\ge7$, also $\ell=5$ with the fourth-power tail | 8 | 0.92058 | 0.230145 |

Each entry allows $o(1)$ in the limit. The last row for $\ell>7$ needs no geometric input. It applies centered moments to the smoothness of the entire polynomial value. Mine's Theorem 1.1 already proves an upper bound for complete initial intervals at $y=x^{1/u}$ and his Proposition 2.1 develops related second-moment estimates. We give the specific centered calculation on the odd dyadic shell and make no priority claim for bounds on smooth polynomial values. [Mine, Theorem 1.1](https://arxiv.org/html/2410.09558v2#S1.SS1) · [Moment argument](https://arxiv.org/html/2410.09558v2#S2)

For any $\ell^a\Vert m$ a large prime column meets at most four shell inputs because the eight roots form four sign pairs. A column basis covers every nonzero row, giving rank at least a fourth of the corresponding good count. An invertible minor modulo $\ell$ stays invertible modulo $\ell^a$. Over $\mathbf Q(\zeta_m)$ the fixed field is unramified at these large primes, so valuations give the same minor. Kummer theory and multiplication of the primary orders give a degree lower bound $\prod_{\ell^a\Vert m}\ell^{a(d_\ell-o(1))N}$ using the rank constants $d_\ell$ in the table. The different primary witnesses may be different primes and may occur at different seeds. This refinement concerns fixed radical orders. No estimate here forces a large prime to appear with exact valuation one at a positive proportion of inputs. [Original specialization and Kummer argument](abc_octic_all_power_cores.md)

## A common subset with full degree for every radical order

The earlier constructive selection gave at least $G/7$ rows with full degree simultaneously for every radical order when $G$ rows had gcd one. The two-stage choice below gives at least $G/4$ after increasing the definition of a large prime to $q>C X$ for a sufficiently large fixed $C$. Changing from $4X$ affects $O_C(X/\log X)$ rows: each prime in the intervening constant-factor interval has at most eight owners. Thus $G\ge(0.44202-o(1))N$ still holds. [Earlier common-subset construction](abc_octic_core_plane_audit.md)

Two incidence bounds apply uniformly. A large prime meets at most four shell inputs. Also it meets at most two inputs to valuation at least two. For the latter, three such inputs at the same prime would provide three distinct sign pairs of the reciprocal-cosine roots. A relation $\sum_{i=1}^3a_i c_i=0$ with integral $|a_i|\ll X^{1/2}$ follows by pigeonholing. The corresponding field element $\gamma=\sum_i a_i\theta_i$ is nonzero by independence of any three sign representatives, its eight conjugates are $O(X^{1/2})$, and its norm is divisible by $q^4$. Indeed both a place and its distinct conjugate under $\theta\mapsto-\theta$ divide $\gamma$ to order at least two. Thus $q^4\ll X^4$, impossible by the choice of $C$. This uses the previously established special octic collision lemma. [Short-relation proof and field independence](abc_transfer_recent_literature.md)

First choose any remaining gcd-one row with a large prime of valuation one, retain the row and remove all rows meeting that prime. Each choice removes at most four rows including itself. Once no such row remains, every large valuation on every remaining row is at least two. A gcd-one row then has a pair of coprime valuations: all its large valuations sum to at most seven, so $(2,3),(2,5),(3,4)$ are the only required pairs up to ordering. Retain the row and remove all remaining rows meeting either witness prime. Each prime now meets at most two remaining rows, which share the retained row. This costs at most three rows. Continue until exhaustion. We select at least $\lceil G/4\rceil$ rows.

For each prime $\ell$ choose in each retained row one of its witness primes having valuation coprime to $\ell$. The columns are distinct, and the resulting square minor is triangular with diagonal units mod $\ell$. The same rows therefore produce full degree $m^s$ for **every** $m\ge2$ in a fixed shell, even when $m$ contains witness primes or grows with the shell, with $s\ge (0.110505-o(1))N$. The cited local argument applies to the chosen rows: invert the minor modulo $\ell^a\Vert m$, adjust by rational $\ell^a$th powers to get an identity valuation matrix, put a possible $q=\ell$ pivot first, and use successive Eisenstein extensions at the pivots. Multiplication over the primary orders and the tower upper bound give equality. For comparison, asserting only that the full field degree is large does not itself produce a common independent subset. [Local degree proof in the same shell](abc_octic_core_plane_audit.md)
