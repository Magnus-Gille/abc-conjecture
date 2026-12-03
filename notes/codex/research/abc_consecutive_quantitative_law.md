# Quantitative distribution of the depth-three squarefull part

Second research pass, 2 December 2026. In empirical laws the seed parameter is uniform on the stated interval. ABC baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. This note uses the known root counts on the consecutive-seed line from the [depth-three audit](abc_consecutive_seed_w3_audit.md). Write

$$
 F(t)=(2t+1)^2-2,\qquad G(t)=((2t+1)^2-4)^2-8,\qquad P(t)=F(t)G(t).
$$

Put $R(t)=\prod_{p^h\parallel P(t),\ h\ge2}p^h$, so $W_3(t)=R(t)/\operatorname{rad}R(t)$. A squarefull positive integer has all its prime exponents at least two, with 1 included. Let $\rho(m)$ be the number of roots of $P(t)\bmod m$. For every odd $p$ and $h\ge1$, the old quadratic and quartic root sets remain disjoint and simple, and $\rho(p^h)=r_p\le6$. For $h\ge1$ one has $\rho(2^h)=0$.

Let $R_*$ be the corresponding squarefull part for Haar-uniform $t\in\widehat{\mathbb Z}$, and $W_*=R_*/\operatorname{rad}R_*$. The local variables are independent, and only finitely many primes contribute almost surely since $\sum_p r_p/p^2<\infty$. Put $\eta=3/1997$. With the external quartic box theorem and arithmetic factorization below, we obtain

$$
 d_{\mathrm{TV}}(\mathcal L(R(t):1\le t\le X),\mathcal L(R_*))
       =O(X^{-\eta}).
$$

In particular the same estimate holds for $W_3$, including its squarefree density and each atom. The later section proves this as part of a joint distribution. For every fixed $0\le s<3/9988$,

$$
 \lim_{X\to\infty}\frac1X\sum_{t\le X}W_3(t)^s
   =\prod_p\left(1+\frac{r_p(p^s-1)}{p^2(1-p^{s-1})}\right).
$$

All fixed nonnegative integral moments of $\log W_3$ converge to the corresponding moments of $\log W_*$. The proof deals with the moving prime threshold for a single fixed quartic.

## Extending the quantitative quartic prime threshold

The existing Lean theorem `quartic_dyadic_tail` gives $O(N^{997/1000})$ seeds $N<t\le2N$ with $p>N$ and $p^2\mid G(t)$. The extra band is $N^{1-\eta}<p\le N$. The polynomial $G(t)$ is primitive because its constant coefficient is 1. Its leading coefficient is 16 and it is irreducible over $\mathbb Q$ by the affine change of the quartic audited earlier. Let $K$ be its quartic root field, $\theta$ its chosen root and $\sigma_i$ the four distinct embeddings.

For each selected seed choose one prime square divisor in the extra band. The external `arithmetic_factorization_large_primes` applies once $p$ exceeds a fixed constant for $G$. It gives a fixed positive integer $\mu$, a finite set $Q$ of nonzero ideals, and for this seed an ideal $J\in Q$ and integral $\alpha\ne0,\beta$ with

$$
 \alpha^2\beta=\mu(t-\theta),\qquad
 |N_{K/\mathbb Q}(\alpha)|=p\,N(J),\qquad
 |\sigma_i(\alpha)|\asymp p^{1/4}.
$$

The constants absorb the finitely many $N(J)$. The second coordinate bound is $|\sigma_i(\beta)|\ll N/p^{1/2}$ by the displayed equation. Passing to the Cartesian coordinates of any fixed integral basis only changes the constants. Use the scale $Z=N^{1+\eta}$ in `quartic_box_count` with its first bin, whose weights are $U=101/400$ for $\alpha$ and $V=1/2$ for $\beta$. Then the two coordinate bounds are $O(Z^U)$ and $O(Z^V)$. The associated chart equations are those in `quarticIntegralPoint_equation`, with the chart polynomial $q=t$. The chart points are distinct because $q$ recovers the distinct seeds. This bounds each fibre of $q$ by one.

For a fixed $\alpha$ and $J$, the norm determines $p$. There are at most four simple roots of $G\bmod p^2$ and $p^2>N$, so at most four selected seeds lie in this fibre. The fixed-$\alpha$ bound is $F_0=\max(1,4|Q|)$. For a radial fibre fix one seed in the fibre for each possible $J$. Another point with that $J$ has $\alpha=r\alpha_0$ with $r\in\mathbb Q^\times$. Indeed all the embeddings of $\alpha/\alpha_0$ agree, and their sum is its rational trace. Taking norms gives $|r|^4=p/p_0$. Unique factorization of rational numbers gives $p=p_0$ and $r=\pm1$. The radial fibre bound is $2|Q|F_0$. All the embedding coordinates of nonzero $\alpha$ are nonzero. These are precisely the fibre and nonvanishing hypotheses of the lower-level `quartic_box_count`. The rescaling uses this lower-level theorem because the endpoint `quartic_indexed_count` has a fixed $p>N$ hypothesis.

The band count is $O(Z^{997/1000})=O(N^{1-\eta})$, since $997(1+\eta)/1000=1-\eta$. Together with the source’s $p>N$ estimate and a dyadic sum this proves

$$
 \#\{1\le t\le X:\exists p>X^{1-\eta},\ p^2\mid G(t)\}=O(X^{1-\eta}).
$$

This adapts two external lemmas with a different scale and uses $p^2$ in the fixed-left-coordinate fibre. The argument here is handwritten. Its asymptotic constants inherit the fixed-polynomial thresholds in the external box and arithmetic estimates. The external sources are at OpenAI/math commit `3344da59991ed94f9ba711217b29c1d760badfa6`, the same comparator source used in the earlier audit. [Arithmetic factorization](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/NumberTheory/PowerFree/UnitBalancing.lean#L214) · [Quartic box hypotheses and chart](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/NumberTheory/PowerFree/QuarticBoxes.lean#L121) · [Published large-prime endpoint](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/NumberTheory/PowerFree/Main.lean#L20)

For the quadratic at $p>X^{1-\eta}$, write $c^2-a p^2=2$ with $c=2t+1$ and $1\le a\ll X^{2\eta}$. For fixed $a$, order the positive solutions by $\alpha=c+p\sqrt a$. The ratio $u=\alpha_2/\alpha_1>1$ of successive solutions satisfies

$$
 u-u^{-1}=\sqrt a\,(c_1p_2-c_2p_1)\ge1.
$$

This follows from $c-p\sqrt a=2/\alpha$. Distinct positive solutions of the same norm cannot be proportional. The ratio is at least $(1+\sqrt5)/2$, uniformly in $a$, and $\alpha\le2(2X+1)$. Thus the number of pairs per $a$ is $O(\log(2X))$. The full quadratic tail is $O(X^{2\eta}\log X)$, smaller than $O(X^{1-\eta})$.

## A power-saving cutoff for the squarefull part

Set $H=X^{1/4}$. If a contributing prime power $p^h>H$, $h\ge2$, has $p\le\sqrt H$, a selected seed satisfies the congruence for the least power of that prime exceeding $H$. This gives at most $6(X/H+1)$ seeds per prime and $O(X^{7/8}+X^{1/8})$ total. For $p>\sqrt H=X^{1/8}$ and $p\le X^{1-\eta}$, the bound is

$$
 O\left(X\sum_{p>X^{1/8}}p^{-2}+X^{1-\eta}\right)=O(X^{1-\eta}).
$$

The end range $p>X^{1-\eta}$ uses the quartic and quadratic tails just proved. If $R>H$ and every contributing prime power is at most $H$, successive multiplication selects a squarefull divisor $m\mid P(t)$ with $H<m\le H^2$. There are $O(T^{1/2})$ squarefull integers up to $T$, from the parametrization $m=a^2b^3$ with $b$ squarefree and $\sum_b b^{-3/2}<\infty$. Ordinary CRT gives $O(\rho(m)(X/m+1))$ seeds in each divisor test, and $\rho(m)\le6^{\omega(m)}\ll_\epsilon m^\epsilon$. For the last bound, all primes above $6^{1/\epsilon}$ can pay for their factor with $p^\epsilon$, leaving only finitely many small primes. Summing over the interval $H<m\le H^2$ gives $O_\epsilon(XH^{-1/2+\epsilon}+H^{1+2\epsilon})$. With $\epsilon=1/10$ this is $O(X^{9/10})$. We have proved $\#\{t\le X:R(t)>H\}=O(X^{1-\eta})$.

## Positive fractional moments

For $s\ge0$, expand the nonnegative product

$$
 W_3(t)^s=\sum_{m\mid P(t),\ m\,\mathrm{squarefull}} c_s(m),\qquad
 c_s(p^h)=p^{s(h-1)}-p^{s(h-2)}\quad(h\ge2),\quad c_s(1)=1,
$$

with multiplicative $c_s$. Truncate again at $H=X^{1/4}$. On an exceptional seed the truncation error is at most $W_3(t)^s$. For the exceptional cases bounded by $O(X^{9/10})$ above, use $W_3(t)\ll X^6$. In the band $X^{1/8}<p\le X^{1-\eta}$, use $W_3(t)\ll X^6/p$ and sum over primes. After division by $X$ the bound is

$$
 \ll_s X^{6s-(1+s)/8} + X^{(5+\eta)s-\eta}.
$$

For $p>X^{1-\eta}$, the established tail count and the bound $W_3\ll X^{5+\eta}$ give the second term again. Both terms vanish for $0\le s<\eta/(5+\eta)=3/9988$. The truncated CRT error is $O(X^{-1}\sum_{m\le H,\,m\,\mathrm{squarefull}}m^s\rho(m))=o(1)$ in this range. Its main sum increases to $\sum_m c_s(m)\rho(m)/m$, whose local factors are those stated above, by the geometric series. The product converges for $s<1$ since $r_p\le6$.

For any fixed $s>0$ in the proven range the actual means of $e^{s\log W_3}$ are bounded. Hence the tails of each fixed $(\log W_3)^k$ are uniformly small by $y^k1_{y>T}\ll_{s,k}e^{sy}e^{-sT/2}$ for $y\ge0$. The total variation estimate handles the bounded part. The same argument applies to the local measure, whose positive exponential moments exist for $s<1$. The log moments also have error $O_k(X^{-\eta}(\log X)^k)$. On the integer side $\log W_3\le6\log X+O(1)$. Apply total variation to the $k$th power capped at this bound and use one fixed local exponential moment to bound the omitted local tail.

## First later failure detected through a growing prime range

For odd $p$ let $v(p)=\max(v_2(p-1),v_2(p+1))$ and

$$
 r_n(p)=\sum_{j=1}^{n-1}2^j1_{p\equiv\pm1\bmod 2^{j+2}},\qquad
 r_\infty(p)=2^{v(p)-1}-2.
$$

Set both counts to zero at 2. At depth $n$ there are $r_n(p)-r_3(p)$ classes modulo $p^2$ that have acquired a square divisor $p^2$ at some depth between 4 and $n$, with $n\ge3$. The count follows from disjoint layer root sets. All depths at a fixed prime can be tested using this modulus, since $2^{j+2}$ must divide $p-1$ or $p+1$ for layer $j$.

Let $J_{\le L}(t)$ be the earliest depth at least 4 whose new layer has a square divisor at a prime $p\le L$, with $J_{\le L}=\infty$ when there is no such prime. The cutoff here varies with the size of the sample. Let $J_*$ be the corresponding earliest later depth under Haar measure, using every prime. Put $L=X^{199/200}$. The following joint convergence holds under the same external input as above:

$$
 d_{\mathrm{TV}}\big(\mathcal L(R(t),J_{\le L}(t):1\le t\le X),
              \mathcal L(R_*,J_*)\big)=O(X^{-\eta}).
$$

This also holds for $W_3$ replacing $R$. In particular, conditional on any fixed $W_3=w$ of positive local mass, the earliest detected later failure has the limiting law with survival probabilities

$$
 \Pr(J_*>n\mid W_*=w)=
 \prod_{p\nmid w}\left(1-\frac{r_n(p)-r_3(p)}{p^2-r_3(p)}\right),\qquad n\ge3 .
$$

The mass at infinity uses $r_\infty$. At a prime dividing $w$ there is already a square divisor at depth at most three and all later root sets are disjoint from it. At a prime not dividing $w$ the truncated Haar probability conditions on avoiding the $r_3(p)$ old classes. These per-prime statements multiply by the local independence, including conditioning on the positive atom $W_*=w$ by finite truncation and passage to the limit. The actual first later failure over every prime is at most the detected depth, giving the displayed survival probabilities as uniform upper bounds up to $O_w(X^{-\eta})$. The asymptotic equality concerns detection through $p\le X^{199/200}$.

### Prefix bounds for the joint distribution

Work with finite signed measures on pairs $(m,j)$, where $m$ is a positive integer and $j$ is a later depth or $\infty$. Convolution sends a pair of Dirac measures to the Dirac measure at $(m_1m_2,\min(j_1,j_2))$. Its identity is $\delta_{(1,\infty)}$ and the total absolute mass norm $\|\cdot\|_1$ is submultiplicative by the triangle inequality. Averaging the exact Dirac measure for each seed gives its empirical law. This approach controls the entire depth law without summing errors separately over depth labels.

First remove any individual old prime-power mark $p^h>H=X^{1/4}$. This changes the measures by at most twice the probability of some such mark, which is $O(X^{-\eta})$ for integers by the cutoff proof above. Under Haar the cost is $O(H^{-1/2})$. For $p\le\sqrt H$ there are at most $6/H$ units of probability per prime, using the least power exceeding $H$. For $p>\sqrt H$ use the sum of $6/p^2$. The new marks still use primes $p\le L$. All products of prime measures are now finite.

At each prime the old factor is $\delta_{(1,\infty)}$ plus a signed correction. On a marked input its correction is $\delta_{(p^h,\infty)}-\delta_{(1,\infty)}$ where $h=v_p(P)\ge2$ and $p^h\le H$. Its norm is 2. At an unmarked old prime the correction is zero. At each tested later prime let $j_p$ be its possible later depth. The analogous new correction is $\delta_{(1,j_p)}-\delta_{(1,\infty)}$ if there is a later mark, and zero otherwise. The positive old and new marks at a prime are mutually exclusive. In the exact products each prime factor is a Dirac measure of norm 1.

For $0<a<1$ define $u(d)=\prod_{p\mid d}r_\infty(p)$ for squarefree $d$. Then

$$
 \sum_p\frac{r_\infty(p)}{p^{2-a}}<\infty,
 \qquad \sum_{d\,\mathrm{squarefree}}\frac{2^{\omega(d)}u(d)}{d^{2-a}}<\infty.
$$

For the first sum, the layer of modulus $q=2^{j+2}$ contributes at most $(q/4)\sum_{k\ge1}[(kq-1)^{-(2-a)}+(kq+1)^{-(2-a)}]\ll_a q^{-(1-a)}$. The second sum follows from the Euler product of nonnegative terms.

Expand the new product through squarefree prime products $d\le B=X^{1/500}$. In the full expansion, list the chosen primes in order and take the first prefix whose product exceeds $B$, if there is one. All terms with that prefix combine into the convolution of the signed corrections for the prefix with the remaining exact factors at larger primes. The latter have norm 1. Thus the remainder norm is at most

$$
 \sum_{B<d\le BL}2^{\omega(d)}\prod_{p\mid d}1_{j_p<\infty}.
$$

The same argument applies to old factors with the products of chosen prime powers in place of chosen primes. There the tail norm is at most $\sum_{H<k\le H^2,\,k\,\mathrm{squarefull}}2^{\omega(k)}1_{k\mid P(t)}$, because each capped factor is at most $H$. These are direct regroupings of finite expansions.

First replace the new product by its expansion through $B$ while the old product is still an exact Dirac measure. CRT on $d^2$ bounds the integer mean error by $O_a(B^{-a}+(BL)^{2-a}/X)$ and the local error by $O_a(B^{-a})$. Take $a=999/1000$. The two integer exponents are $-0.001998$ and $-0.002003$, below $-\eta$.

Next replace the old product by its expansion through $H$. The remaining new expanded product has norm at most $\sum_{d\le B}2^{\omega(d)}\prod_{p\mid d}1_{j_p<\infty}$. Multiplying the two remainder bounds gives a sum over $H<k\le H^2$ and $d\le B$. Terms vanish at shared primes. Otherwise the conjunction of $k\mid P(t)$ and the chosen new square marks has at most $\rho(k)u(d)$ classes modulo $kd^2$. Therefore the integer mean error is

$$
 O_{a,\epsilon}\big(H^{-1/2+\epsilon}+X^{-1}(H^2)^{1/2+\epsilon}B^{2-a}\big).
$$

The first term also bounds the local mean error. This uses $\sum_{H<k\le H^2}12^{\omega(k)}/k=O_\epsilon(H^{-1/2+\epsilon})$ on squarefull $k$, and the finite new Euler sum above divided by $d^2$. Taking $\epsilon=1/10$ in these auxiliary estimates suffices.

Each term of the resulting double truncation can be indexed by $k\le H$, $d\le B$ and the specified depth $j_p$ at each $p\mid d$. Its signed measure coefficient is independent of the seed and has norm at most $2^{\omega(k)+\omega(d)}$. At a prime $p^h\parallel k$ the required precise valuation has $r_p(p-1)$ classes modulo $p^{h+1}$, by one more Hensel step. Thus the combined old roots number at most $6^{\omega(k)}\operatorname{rad}k$. Summing the later root counts across the possible depths costs at most $u(d)$. Again shared primes contribute zero. A fixed allowed residue class for the combined congruence has mean count error at most $1/X$. Therefore the summed discrepancy of the actual and local truncated laws is bounded by

$$
 X^{-1}\sum_{k\le H,\,k\,\mathrm{squarefull}}12^{\omega(k)}\operatorname{rad}k
        \sum_{d\le B,\,d\,\mathrm{squarefree}}2^{\omega(d)}u(d)
  \ll_{\epsilon,a} X^{-1}H^{1+\epsilon}B^{2-a}.
$$

Use $\operatorname{rad}k\le\sqrt k$ and the squarefull count. With $\epsilon=1/10$ this error is smaller than $O(X^{-\eta})$. Finally, the clipped local measure differs from the full local measure only if some omitted prime $p>L$ has a later mark. Its probability is bounded by $\sum_{p>L}r_\infty(p)/p^2=O_a(L^{-a})$. Combining all errors gives the joint TV bound without a divisor-count loss on the exceptional integer inputs. Taking just the first coordinate also proves the stated TV bound for $R$. The same proof retains the entire finite set of marked pairs $(p,j_p)$ instead of its minimum. Replace the depth coordinate by finite sets with union as the operation and use a singleton as each new prime label. Norm and CRT estimates are unchanged, and the full local set is finite almost surely by $\sum_p r_\infty(p)/p^2<\infty$.

### A cutoff of size $X^{1-o(1)}$

A larger prime range is possible with a weaker error. Put $T=\sqrt{\log X\log\log X}$. The joint TV estimate also holds with $L=\lfloor X\exp(-164T)\rfloor$ and error $O(\exp(-T))$, for sufficiently large $X$. This version uses Brun–Titchmarsh to bound the new-divisor Euler sum as its exponent approaches one. [Brun–Titchmarsh theorem](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem)

For $0<\delta\le1$ and $q\ge8$ a power of two, at most three candidates in the two signed progressions lie below $2q$. For $x>2q$, Brun–Titchmarsh bounds the two progressions together by $8x/(q\log(x/q))$. Partial summation gives

$$
 \sum_{p\equiv\pm1\bmod q}p^{-1-\delta}
 \le q^{-1-\delta}\left(12+16\int_{\log2}^\infty\frac{e^{-\delta v}}{v}\,dv\right)
 \le q^{-1-\delta}\big(44+16\log(1/\delta)\big).
$$

The integral is at most $\log(1/\delta)+2$ by splitting at $1/\delta$. Multiply by $q/4$ and sum dyadic $q$ using $\sum_{q\ge8}q^{-\delta}\le2/\delta$. It follows that the new-divisor Euler sum at $a=1-\delta$ is bounded by

$$
 \prod_p\left(1+\frac{2r_\infty(p)}{p^{2-a}}\right)
 \le \exp\left(\frac{44+16\log(1/\delta)}{\delta}\right).
$$

Choose $\delta=\sqrt{\log\log X/\log X}$ and $B=\exp(108T)$. The right side is at most $\exp(52T)$ eventually. Its product with $B^{-a}$ is at most $\exp(-2T)$ when $a\ge1/2$. Its product with $(BL)^{2-a}/X$ is at most $\exp(-3T)$ because $\delta\log X=T$. All the older cap, mixed CRT and local omission errors are bounded by a fixed negative power of $X$ times $\exp(O(T))$, which is smaller. This proves the claimed near-linear variant using the same signed-measure expansion.

## Certified log cumulants and moments

The adjacent script `abc_w3_log_moments.py` uses integer endpoints and rational arithmetic. The following intervals use eight correction degrees and a prime cutoff of $10^5$ for an accelerated Euler sum. Order one is the mean of $\log W_*$ and order two is its variance. The same constants are the limits for actual seeds by the moment argument above.

| Order | Cumulant lower endpoint | Cumulant upper endpoint |
|---:|---:|---:|
| 1 | 0.23452040380362855786285220423360 | 0.23452040380362855786285220423361 |
| 2 | 0.76554035489273259801565001412062 | 0.76554035489273259801565001412063 |
| 3 | 2.92517869219643027932748099923764 | 2.92517869219643027932748099923774 |
| 4 | 13.20130609819355812234553575795365 | 13.20130609819355812234553575795887 |

| Order | Raw moment lower endpoint | Raw moment upper endpoint |
|---:|---:|---:|
| 2 | 0.82054017469294959416607870846595 | 0.82054017469294959416607870846596 |
| 3 | 3.47668177161735426075928414930159 | 3.47668177161735426075928414930170 |
| 4 | 17.95917102505956182481195013119876 | 17.95917102505956182481195013120408 |

At one prime write $z=1/p$ and $e=v_p(W_*)$. For $h\ge1$ the probability of $e=h$ is $r_p(1-z)z^{h+1}$. Let $\Phi_m(v)=\sum_{k\ge1}k^{m-1}v^k$, a rational function with denominator $(1-v)^m$ obtained from the geometric series by differentiation. The raw local moments of $e$ are $M_m=r_p z(1-z)\Phi_{m+1}(z)$, and its cumulants $K_m$ are computed by

$$
 K_m=M_m-\sum_{j=1}^{m-1}\binom{m-1}{j-1}K_jM_{m-j}.
$$

The cumulants of $\log W_*$ are $\sum_p(\log p)^m K_m$, since the prime terms are independent and the local moment generating product converges near the origin. To accelerate them, the coefficients of $z^2,z^3,z^4$ in $K_m$ are respectively

$$
 r_p,\qquad (2^m-1)r_p,\qquad
 (3^m-2^m)r_p-(2^{m-1}-1)r_p^2.
$$

The last subtraction counts the partitions into two nonempty unlabeled blocks in the cumulant expansion. Let $\chi$ be the even character with $\chi(3)=i$ modulo 16. The Fourier coefficients $b=(2,1,2,1)$ give $r_p=\sum_{\ell=0}^3b_\ell\chi(p)^\ell$. Write $b*b$ for cyclic convolution and $b^{[2]}$ for the array obtained by moving each $b_\ell$ to index $2\ell\bmod4$ and adding collisions. Subtract the prime factors of the signed log derivatives $(-1)^m(d/ds)^m\log L(s,\chi^\ell)$, which contribute $(\log p)^m\Phi_m(\chi(p)^\ell z^s)$. Use arrays $b$ at $s=2$, $(2^m-1)b$ at $s=3$, and

$$
 (3^m-2^m)b-(2^{m-1}-1)(b*b)-2^{m-1}b^{[2]}
$$

at $s=4$. The last term removes the $z^4$ already supplied by the second power at $s=2$. To cancel through degree $S$ in general, compute the coefficients of $K_m$ in the character ring $\mathbb Z[C_4]$ by the same moment-to-cumulant recurrence. At degree $d$ subtract the contributions from all already chosen $s<d$ dividing $d$. For a divisor $s$ the contribution maps $\chi^\ell$ to $\chi^{(d/s)\ell}$ and multiplies the coefficient by $(d/s)^{m-1}$. The remaining coefficient array is assigned to $L$ at $s=d$. This gives a residual vanishing to order at least $S+1$ at $z=0$. The finite Fourier cancellation was independently checked for all four character classes and all four cumulant orders through degree eight, using the logarithm of the local probability generating series. All residue classes have rational real residuals. In the complex conjugate pair, $\operatorname{Re}\Phi_m(iv)=2^{m-1}\Phi_m(-v^2)$ for real $v$.

For the remainder, bound the residual without $(\log p)^m$ on the complex circle $|z|=1/4$ by $B_m$. The script uses $6(1+1/4)\Phi_{j+1}(1/4)/4$ for the raw moment magnitude, applies the cumulant recurrence with positive signs, and adds $\sum_{s,\ell}|c_{s,\ell}|\Phi_m((1/4)^s)$ for the correction. Dividing by $z^{S+1}$ and applying the maximum modulus principle gives $|\mathrm{residual}|\le4^{S+1} B_m |z|^{S+1}$ inside that circle. The omitted prime sum for cutoff $Y$ is bounded by $4^{S+1} B_m\int_Y^\infty (\log x)^m x^{-S-1}\,dx$. The summand decreases there.

For the Dirichlet quantities, compute $(-1)^j L^{(j)}(s,\chi^\ell)$ on the odd progressions modulo 16, normalizing by $L$ and applying the same cumulant recurrence. The progression terms are evaluations of $f(x)=x^{-s}(\log x)^j$. After 64 direct terms use the Euler–Maclaurin formula with 12 Bernoulli corrections at the next point $A$ in the progression. For step $q=16$ the absolute remainder is at most

$$
 \frac{4q^{23}}{6^{24}}\int_A^\infty |f^{(24)}(x)|\,dx .
$$

This uses $2\zeta(24)/(2\pi)^{24}<4/6^{24}$ for the periodic Bernoulli coefficient. The derivative polynomial is obtained by $P_{k+1}=P_k'-(s+k)P_k$ in the expression $f^{(k)}(x)=x^{-s-k}P_k(\log x)$. Its absolute coefficients bound the integral termwise. Integration by parts gives $\int_A^\infty x^{-b}(\log x)^d dx=A^{1-b}\sum_{i=0}^d\frac{d!}{(d-i)!}(\log A)^{d-i}/(b-1)^{i+1}$. [Euler–Maclaurin formula](https://dlmf.nist.gov/2.10.E1) · [Bernoulli Fourier remainder bound](https://dlmf.nist.gov/24.8.E3)

The script encloses each integer logarithm by scaling its argument by a power of two and using $\log y=2\sum_{k\ge0}[(y-1)/(y+1)]^{2k+1}/(2k+1)$ for $1\le y\le2$. The positive series has an explicit geometric tail. All interval endpoint operations round outward in units of $10^{-48}$. In the Euler–Maclaurin remainder the rational coefficient is included before rounding its small integral. The script also computes raw moments from the inverse cumulant recurrence. A run with four correction degrees and cutoff $10^6$ gives wider intervals enclosing the eight-degree results. Independent differentiation of $16^{-s}\sum_{a\,\mathrm{odd}}\chi(a)\zeta(s,a/16)$ checked all 168 real and imaginary derivative intervals at 72-digit working precision.

```sh
python3 abc_w3_log_moments.py --prime-limit 100000 --correction-order 8 --digits 32
python3 abc_w3_log_moments.py --prime-limit 1000000 --correction-order 4 --digits 23
```

## Earlier excess conditioned on later survival

For each $n\ge4$ let $S_n=\{J_*>n\}$, using $S_\infty=\{J_*=\infty\}$. Put $\beta_p=(r_n(p)-r_3(p))/p^2$, with $r_\infty$ at infinity. At a fixed prime the old positive excess and the new bad class are disjoint. Thus conditioning on $S_n$ multiplies the probability of every positive old valuation by $1/(1-\beta_p)$. The conditional law given a positive valuation at that prime stays the same geometric law. Conditioning retains independence across primes, by finite truncation and the positive probability of $S_n$. Couple the old excess on each prime before and after the conditioning using a shared uniform variable for the trigger and a shared independent geometric variable for its positive value. The conditioned trigger probability is larger, so the resulting $W_*$ is stochastically larger given $S_n$. In particular $\Pr(W_*=1\mid S_n)<\Pr(W_*=1)$ for $n\ge4$, as the prime 31 strictly changes the trigger.

The increase in the log mean is exactly

$$
 \Delta_n=\sum_p\frac{r_3(p)\log p}{p(p-1)}
                      \frac{\beta_p}{1-\beta_p}.
$$

The strict positive term at 31 persists at all $n\ge4$. For the actual sample define $S_{n,X}$ by using $J_{\le X^{199/200}}$. The joint total variation estimate and the logarithmic cap give

$$
 \frac{\sum_{t\le X,\ t\in S_{n,X}}\log W_3(t)}{\#\{t\le X:t\in S_{n,X}\}}
       -\frac1X\sum_{t\le X}\log W_3(t)
  =\Delta_n+O(X^{-\eta}\log X)
$$

uniformly in $n$, including infinity. The denominator proportion is bounded below because $\Pr(S_n)\ge\Pr(W_*=1,J_*=\infty)=D_\infty^{\rm loc}>0$. The same capped test with any fixed power of the logarithm gives conditional moment convergence.

The following shift intervals are obtained by `abc_w3_conditioned_mean.py --prime-limit 1000000`.

| Survival depth | Lower endpoint | Upper endpoint |
|---|---:|---:|
| 4 | 0.00018998597031440309 | 0.00018998597031508225 |
| 5 | 0.00019271620499547772 | 0.00019271620499751516 |
| All depths | 0.00019715044639025266 | 0.00019715044639401546 |

For cutoff $Y\ge16$, the remaining prime sum is bounded by $18\sum_{p>Y}r_\infty(p)(\log p)/p^4$ since $r_3\le6$ and $r_\infty(p)<p/2$. For dyadic $q=2^{j+2}\le Y+1$ and either sign let $A=k_0q\pm1$ be the first representative above $Y$. The progression contribution is at most $(q/4)[f(A)+q^{-1}\int_A^\infty f(x)\,dx]$ with $f(x)=(\log x)/x^4$. For $q>Y+1$, sum all $k\ge1$ using $(kq-1)^{-4}\le[k(q-1)]^{-4}$ and $\log(kq+1)\le\log k+\log(q+1)$. The estimates $\sum_{k\ge1}k^{-4}<4/3$ and $\sum_{k\ge1}\log(k)/k^4<1$ bound this layer by $8[\tfrac43\log(q+1)+1]/q^3$. For $q=2^\ell$ use $\log(q+1)\le(\ell+1)\log 2<(\ell+1)\cdot0.7$ and an exact geometric sum. At finite depth one can also replace $r_\infty$ by its bound $2^n-8$ for the added root count, and integrate over all integers beyond the cutoff.

### Covariance of the two older layers

The old signed measure can record the squarefull parts of $F$ and $G$ in two separate multiplicative coordinates. On a given prime an old mark belongs to exactly one layer, so the exact CRT root counts in the proof still sum to $r_p(p-1)$ for valuation $h$. This gives the same TV estimate for the actual joint law of both old layers, with or without the later depth mark. Define $U_F=F/\operatorname{rad}F$ and $U_G=G/\operatorname{rad}G$. Their local log excesses have disjoint positive supports at each prime, while distinct primes are independent. If the two old root counts at $p$ are $r_{F,p}$ and $r_{G,p}$, their same-prime covariance is the negative of the product of their means, namely $-r_{F,p}r_{G,p}(\log p)^2/[p^2(p-1)^2]$. Thus the limit of the empirical covariance over actual $t\le X$ is

$$
 -8\sum_{p\equiv\pm1\bmod16}\frac{(\log p)^2}{p^2(p-1)^2}
 \in [-0.00101104246422045213,-0.00101104246421831558].
$$

Convergence follows by the same cap on $\log W_3$ and the local exponential moment. The displayed interval is from the conditioned mean script through $10^6$, with the omitted magnitude bounded by $32\int_{10^6}^\infty(\log x)^2/x^4\,dx$.

## Beyond the previous octic prime range

The separate `abc_octic_wide_prime_scan.cc` scans only new prime intervals for the root condition in the octic $h(c)=c^8-32c^6+160c^4-256c^2+128$ with $c=2t+1$. The previous octic audit established a finite-range record $p/t=31/54$ for $p<2^{32}$. This scan checks $p>t$ and also strict improvements over that old record. It uses exact roots and checks close representatives with a modulus that can exceed 64 bits. [Previous octic audit](abc_octic_w4_tail.md)

The sieve enumerates the two progressions $p=32k\pm1$ directly. At $p\equiv1\pmod{32}$ a quadratic nonresidue raised to $(p-1)/32$ gives a primitive order-32 root. At $p\equiv-1\pmod{32}$ put $i^2=-1$ in the quadratic finite-field extension and choose $a$ with $a^2+1$ a nonsquare. Such an $a$ exists because the number of solutions of $y^2=a^2+1$ is $p-1$, by the bijection with $(y-a)(y+a)=1$. The element $u=(a+i)/(a-i)$ has norm one and

$$
 u^{(p+1)/2}=(a+i)^{-(p^2-1)/2}=\left(\frac{a^2+1}{p}\right)=-1.
$$

Thus $u^{(p+1)/32}$ is a primitive order-32 root in the norm-one group. In either case let $\tau$ be its trace. The traces at odd powers $1,3,5,7$ are generated by the recurrence with step two and multiplier $\tau^2-2$. The remaining four are their negatives. Batch inversion gives all eight $c$ roots modulo $p$ as $2$ divided by these traces.

For each residue, only the least positive odd representative $c<2p$ can have $t<p$. To beat the ratio record $31/54$ there can be one additional candidate $c+2p$, since $t<54p/31<2p$. For the first candidate write each residue modulo $p^2$ in two base-$p$ digits. Multiplication has low digit from $x_0y_0\bmod p$ and high digit

$$
 \left\lfloor x_0y_0/p\right\rfloor+x_0y_1+x_1y_0\pmod p.
$$

This works without any product of two full $p^2$ residues in the machine word. The high digit gives the test once the low digit is zero. For the second candidate, Taylor expansion changes the high digit by $2h'(c)\bmod p$. The split and norm-one trace calculations and this digit arithmetic were independently checked against the earlier Hensel root implementation and arbitrary-precision integer Horner evaluation for 267 primes in three windows from $2^{32}$ to $2^{36}$. The finite check at $p\le10^6$ also matched all 78,576 prior root candidates.

The quadratic-field factorization $h(c)=(\sqrt2\,G(c)-c^4)(\sqrt2\,G(c)+c^4)$ reduces the congruence in a chosen split prime to a quadratic in $c^2$. This could supply small-root searches for a known modulus in narrower ranges, while the trace computation gives the complete root set for every known split prime immediately. With the modulus unspecified, this reduction leaves the prime interval as the search variable.

| Prime interval | Primes $1\bmod32$ | Primes $-1\bmod32$ | Lowest odd root representatives | $p>t$ | Ratio above $31/54$ |
|---|---:|---:|---:|---:|---:|
| $[2^{32},2^{33})$ | 11,895,414 | 11,897,023 | 190,339,496 | 0 | 0 |
| $[2^{33},2^{34})$ | 23,082,240 | 23,081,322 | 369,308,496 | 0 | 0 |
| $[2^{34},2^{35})$ | 44,828,518 | 44,828,101 | 717,252,952 | 0 | 0 |
| $[2^{35},2^{36})$ | 87,136,741 | 87,139,760 | 1,394,212,008 | 0 | 0 |

In the new intervals there were 333,889,119 eligible primes and 2,671,112,952 lowest odd root representatives. The combined finite maximum over $p<2^{36}$ remains $31/54$, attained at $p=31,t=54$. The computed range ends at $2^{36}$.

```sh
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_octic_wide_prime_scan.cc -o /tmp/abc-octic-wide-prime-scan
nice -n 12 /tmp/abc-octic-wide-prime-scan 4294967296 8589934592
nice -n 12 /tmp/abc-octic-wide-prime-scan 8589934592 17179869184
nice -n 12 /tmp/abc-octic-wide-prime-scan 17179869184 34359738368
nice -n 12 /tmp/abc-octic-wide-prime-scan 34359738368 68719476736
```
