# An eight-coordinate Fourier test for one central octic square

**3 December 2026.** On odd inputs $X<c\le 2X$ let
$$
h(c)=c^8-32c^6+160c^4-256c^2+128.
$$
Take $P\asymp X^2$ and count all first-power pairs $p\mid h(c)$, $p\asymp P$, with $p$ prime. Write $E$ for the number with $p^2\mid h(c)$. The construction below replaces each first-power pair by one point on an eight-dimensional torus. All eight coordinates vanish at each square hit. Every false pair has an explicit distance from zero. The resulting finite Fourier upper bounds see a single hit even if it has no companion or special slope. We do not obtain an asymptotic upper bound for the true count.

The starting point is the rounded-remainder test and independently factored seed shell in the [preceding review](abc_hensel_second_hour_review.md). The new ingredients here are trace coordinates, their norm gap, exact fixed-mode calibrations, and a larger finite prime-side sample.

## Finite result across seven consecutive input shells

There are **41,061 first-power pairs** among 1,040,384 odd inputs across the windows in the table. The two positive Fourier certificates give global $S_4\le 0.427509$ in trace coordinates and $S_4\le 0.991818$ in polynomial coordinates. Each true hit contributes exactly one, so either bound excludes every square in the finite set. The bounds for $H=8$ are respectively $0.000463$ and $0.006556$. The previous factored $2^{18}$ shell is included in these totals. The $2^{19}$ and $2^{20}$ windows alone expose 786,432 odd seeds and 26,510 first pairs.

| $\log_2 X$ | $p/X^2$ | First pairs | Trace $S_4$ upper | Polynomial $S_4$ upper | Trace origin rank among $4^8$ translates | Polynomial rank |
|---:|:---:|---:|---:|---:|---:|---:|
| 14 | $[1,4)$ | 592 | 0.001715 | 0.008556 | 11,816 | 49,573 |
| 15 | $[1,4)$ | 1,007 | 0.002332 | 0.011088 | 2,594 | 41,980 |
| 16 | $[1,4)$ | 1,973 | 0.031289 | 0.024866 | 48,373 | 41,612 |
| 17 | $[1,4)$ | 3,866 | 0.064678 | 0.147804 | 48,038 | 61,866 |
| 18 | $[1,4)$ | 7,113 | 0.054384 | 0.156036 | 8,725 | 54,851 |
| 19 | $[1,4)$ | 13,386 | 0.085051 | 0.126888 | 740 | 11,301 |
| 20 | $[1,2)$ | 13,124 | 0.188064 | 0.516583 | 37,131 | 64,389 |

The $2^{20}$ rectangle contains 4,889,185,449 split primes. The older narrow probe $[2^{40},2^{40}+2^{34})$ was part of this interval; we recover its 310 first pairs and its previously recorded closest lifted digit. Each new complete prime window was independently checked for both split-prime population totals and every reported arithmetic witness. On $X=2^{17}$ an independent all-input factorization also excluded omissions. The full compressed new witness stream has SHA-256 `9dbbc032ad5b815d7b7fe7ca543eb8b2df56bf3c2d6f7acdcc6008d659ed442a`.

As a separate completeness check on the largest shell, we chose the first 64 odd inputs in each of 32 equally spaced blocks with spacing 32,768. PARI completely factored all 2,048 octic values without using the prime-side answers. FLINT re-proved every prime, the row products reconstructed every octic value, and the 41 resulting first pairs agreed exactly with the corresponding portion of the prime sieve. The supplied compressed factor certificate has SHA-256 `8fa64e6ab435680ca55e98bfa0576bb5b59cd63ac04f3066ad31d31befaee488`. The replay also computes integer multiplication determinants for 16 selected rows in each shell and coordinate convention, checking their divisibility by $p^7$ and the archimedean bound, and for neighboring sample rows at distinct denominators, checking divisibility by $(pq)^7$. [Dispersed high-shell factor certificate](abc_central_trace_seed_stripes.txt.gz)

At $H=4$ the complete-digit model gives total score $41061/65536=0.62654114$ in either convention. For the few small primes below the sufficient norm threshold, exact meet-in-the-middle enumeration also found no Fourier aliases. Thus this model mean is exact for every row, even though the eight coordinates at that row are dependent. The expected number of literal hits if each row's digit were uniform is only $\sum1/p=0.00000216441$; the union bound gives the same upper bound for the model probability of seeing at least one, regardless of cross-row dependence. The zero count carries little statistical power at that scale. With $N$ rows, the expected smooth score is $N/H^8$ in the no-alias range, exhibiting the corresponding finite resolution.

The low trace rank in shell 19 moves to the middle of the translation distribution in shell 20. The high polynomial score in shell 20 comes mainly from a single false pair $(1929105,1703003535073)$, where the eight polynomial coordinates all have circular distance at most $0.105878$ and contribute $0.36474533$ of the total $0.51480096$. Its raw trace score is $4.60\cdot10^{-9}$. This illustrates why two deterministic coordinate conventions applied to the same digit are informative diagnostics but cannot be treated as replications. Of the 13,124 first pairs there, 6,530 have $p=1\bmod32$, 6,594 have $p=-1\bmod32$, and 325 occur on a seed with at least two first primes. The polynomial $H=4$ upper bounds in the two prime classes are 0.454968 and 0.061616; the large single term lies in the first. The trace bounds are 0.096936 and 0.091128. There are 214 rather than the single-uniform-digit model's approximately 205.06 rows with circular raw phase at most $1/128$. In that cut the seven conditional trace Fourier components have absolute standardized real or imaginary parts at most 2.031. These scales are descriptive; they rely on independence between different rows when used as standard deviations.

Independent-digit Monte Carlo holds the actual list of primes and first roots fixed. In 512 simulated shells, 8 trace-reference sums were below shell 19's $0.08417673$, while 7 were above shell 20's polynomial $0.51480096$. For shell 20 both charts have analytic model standard deviation $0.099958$ under row independence, and the simulated standard deviation was $0.098632$. The simulated 99th percentile was $0.61814$, which illustrates the right-skewed model distribution. A normal-tail reading of the large single-row fluctuation would be misleading. The simulation changes only the arithmetic digits; the numerical comparisons do not assume normality.

The numerical replay reports signed contributions grouped by number of active Fourier coordinates, giving a falsifiable alternative to counting empty boxes. For example, on shell 19 the trace supports of sizes three and four contribute respectively $-0.06788204$ and $-0.09035447$ against the constant $0.20425415$. On shell 20 their corresponding contributions are $+0.01001219$ and $-0.00013669$. We find no stable sign gain in those supports. A next test is a bound uniform over growing input shells for the sum of *all* nonconstant frequencies against the fixed product weights. Present counts establish neither that bound nor the fourth-step density.

## A deterministic trace projection

Put $\Psi(T)=T^8-8T^6+20T^4-16T^2+2$ and $\alpha=2\cos(\pi/16)$. Then $K=\mathbf Q(\zeta_{32})^+=\mathbf Q(\alpha)$ has degree eight, $\Psi$ is the minimal polynomial, and $c^8\Psi(2/c)=2h(c)$. For odd $p\mid h(c)$, $p\nmid c$ and $a=2/c\bmod p$ is a root. The nonzero roots are $z+z^{-1}$ for primitive order-32 elements $z$. These split over $\mathbf F_p$ exactly for $p=\pm1\bmod32$, and all eight are distinct. Let $B_0=2,B_1=T,B_{j+1}=TB_j-B_{j-1}$, and use $b_0=1,b_j=B_j$ for $1\le j\le7$. The field elements $b_j(\alpha)$ are a basis since their degrees are distinct and they are monic. Write $r=h(c)/p\bmod p$. Set
$$
 w_j= r b_j(a)\pmod p,\qquad -p/2<w_j<p/2 .
$$
A common multiplier $t\in\mathbf F_p^\times$ on all $w_j$ preserves the argument. In particular $t=c^7\bmod p$ gives the *polynomial* coordinates
$$
 F_j(c)=c^7 b_j(2/c)\in\mathbf Z[c],\qquad
 w_j/p\equiv h(c)F_j(c)/p^2\pmod1 .
$$
The raw and polynomial points at a given first pair are deterministic transforms of the same digit. Multiplication by $\theta^7$, with $\theta=2/\alpha$ an algebraic integer of norm 128, expresses the polynomial vector as a fixed integer matrix applied to the trace vector. Indeed $\theta\in\mathbf Z[\alpha]$ follows by dividing $\Psi(\alpha)=0$ by $\alpha$. All coefficients are independent of the prime.

**Gap.** For any false pair and any common nonzero multiplier,
$$
 p^7\le \left(4w_0^2+2\sum_{j=1}^7w_j^2\right)^4
 \le 18^4\max_j|w_j|^8.
$$
To see this, write $D(x,y)=2+\sum_{j=1}^7b_j(x)b_j(y)$. Direct polynomial identities give
$$
 (x-y)D(x,y)=\Psi(x)b_7(y)-b_7(x)\Psi(y),\qquad
 D(x,x)=16+\Psi(x)(x^6-5x^4+6x^2-1).
$$
Thus on the eight roots in either field $D(x,y)=16\mathbf1_{x=y}$. Form
$\beta=2w_0+\sum_{j=1}^7w_jb_j(\alpha)$. Its evaluation at the eight roots modulo $p$ vanishes at seven, and equals $16tr\ne0$ at the remaining one. Multiplication by $\beta$ on the free integral lattice $\mathbf Z[\alpha]$ has rank one modulo $p$, by the evaluation isomorphism modulo $p$. Smith normal form gives $p^7\mid \mathrm N(\beta)$; this norm is nonzero. Over the reals the matrix with rows $(\sqrt2,b_1(x),\ldots,b_7(x))$ has orthogonal rows of squared length 16 and therefore orthogonal columns of the same length. The mean square of the eight conjugates of $\beta$ is $4w_0^2+2\sum_{j=1}^7w_j^2$. The geometric mean of their squares is at most that value. This proves the gap. The Lean file checks the two displayed identities, their diagonal/off-diagonal consequences, the signed action induced by $B_3$ on all seven trace coordinates, and a seven-factor divisibility identity. The number-field and Fourier arguments here are handwritten. [Lean identities](OcticTraceFingerprint.lean)

Every false point therefore has torus distance at least $p^{-1/8}/\sqrt{18}$ from zero in the maximum norm. For arbitrary nonzero scalars $r$ this exponent is sharp: put the $p$ distinct points $r\mathbf b(a)/p$ into $k^8<p$ equal boxes, with $k\asymp p^{1/8}$, and subtract two points in one box. This construction allows arbitrary $r$; the actual selected digit need not attain that distance.

This same observation gives an adversarial control for the proposed fixed-frequency strategy. Retain any sequence of genuine first roots with $p\asymp P\to\infty$ and replace each second digit by a nonzero digit realizing the pigeonhole bound. At each row the replacement is a legal nonzero residue, so its literal hit count is zero. Nevertheless, for every fixed $H$ its trace kernel score tends to one uniformly over these rows, by continuity at the origin. In fact the surrogate makes every phase $rG(c)/p$ tend to zero simultaneously for each fixed finite family of polynomials $G\in\mathbf Z[T]$. Indeed $G(\theta)\in\mathbf Z[\alpha]$ has fixed integral coordinates in the monic trace basis, so $rG(c)/p$ is that integer combination of the eight trace phases modulo one. Its distance is bounded by the coefficient $\ell^1$ norm times the trace distance. In particular both displayed coordinate conventions approach zero on the same adversarial digits.
This construction changes the actual arithmetic digit. It shows directly why positivity, the norm gap, and even knowledge of all first roots cannot alone bound $S_H$. A proof needs information about the values $h(c)/p$ on the selected first pairs.

**Separation at a moving center.** For two false points with different denominators $p,q$, take the centered integer coordinates of their difference with denominator $pq$. The resulting $\beta$ has multiplication rank one modulo each prime, so $(pq)^7\mid\mathrm N(\beta)\ne0$. Their distance is at least $(pq)^{-1/8}/\sqrt{18}$. At the same prime, distinct first pairs have distinct roots for $2X<p$. The difference has rank at most two and is nonzero modulo $p$, giving distance at least $p^{-1/4}/\sqrt{18}$. These bounds apply separately to either coordinate convention. Thus every box of side $\delta$ contains $O((1+\delta P^{1/4})^8)$ *false* points by ordinary packing. It does not bound the multiplicity at zero of the true points.

## A positive Fourier upper bound

Set $K_H(x)=|H^{-1}\sum_{j=0}^{H-1}\exp(2\pi ijx)|^2$, and let
$$
 S_H=\sum_{p\mid h(c)}\prod_{j=0}^7 K_H(w_j/p)
$$
within the specified band. A true hit contributes 1; each other point contributes a nonnegative amount. Since $K_H(x)\le\min(1,(2H\|x\|)^{-2})$, the gap and the elementary $O(X)$ first-pair count give
$$
 0\le S_H-E\ll X\min(1,P^{1/4}/H^2).
$$
For $H=P^{1/8}L$, $L\to\infty$, the error is $O(X/L^2)$. There are $(2H-1)^8$ Fourier modes. This determines an adequate resolution, not cancellation in the selected sample. A fixed-frequency route would be to prove, for each fixed $H$, $\limsup_{X\to\infty} S_H/X\le C H^{-\delta}$ with constants independent of $H$. Taking $H\to\infty$ would then give $E=o(X)$. In polynomial coordinates these frequencies involve only phases with fixed integral polynomials $h(c)\sum_jk_j F_j(c)$ of degree at most 15 over $p^2$.

## Complete-digit model and conditioning

Keep the first pair and its root fixed, and average over *all* $r\bmod p$. For $0\ne\mathbf k\in\mathbf Z^8$ with $|k_j|<H$, the same real orthogonality and AM–GM give
$$
 0<|\mathrm N(\sum_jk_jb_j(\alpha))|
 \le (k_0^2+2\sum_{j>0}k_j^2)^4\le [15(H-1)^2]^4.
$$
For larger primes this nonzero frequency cannot vanish modulo $p$ at the chosen root. Its mean exponential over $r$ vanishes exactly. Hence the arbitrary-translate product-kernel mean is exactly $H^{-8}$, including in polynomial coordinates. Replacing $H-1$ by $2(H-1)$ gives exact second moment $[(2H^2+1)/(3H^3)]^8$, by squaring the Fourier coefficients $(H-|k|)/H^2$. Distinct pairs may have dependent actual digits. These means require no independence across coordinates or across rows; a variance for their sum would require a dependence model.

**The complete-digit mean is extremal.** Let $U$ be any trigonometric polynomial, nonnegative on the whole torus, with coordinate degrees at most $H-1$ and $U(0)=1$. Under the preceding no-alias condition its mean on the digit line is its torus integral. Its mean on the grid $\{0,1/H,\ldots,(H-1)/H\}^8$ also equals this integral, by elementary character orthogonality. Since one of those $H^8$ points has value one, the integral is at least $H^{-8}$. The product kernel attains equality. Thus no other globally nonnegative filter of this rectangular bandwidth can improve its complete-digit mean, even if its coefficients are tailored to the prime. Positivity on only the cyclic line gives the weaker universal lower bound $1/M$ for a filter using $M$ distinct residues as frequencies, since each Fourier coefficient has absolute value at most the constant coefficient and their sum is one.

In raw coordinates take a bounded frequency $\mathbf k$ with some $k_j\ne0$ for $j>0$. Let $m$ be the centered residue of $\sum k_jb_j(a)$. The algebraic integer $\sum k_jb_j(\alpha)-m\ne0$ has norm divisible by $p$ and of absolute value at most $((k_0-m)^2+2\sum_{j>0}k_j^2)^4$. Thus $|m|\gg p^{1/8}$ for fixed $\mathbf k$ as $p\to\infty$. On an interval of $M$ consecutive raw digits the geometric-sum mean is $O(\min(1,p^{7/8}/M))$. For the single trace frequency $2k/c$ and $0<2|k|<c$, with odd $c$, the residue $m$ satisfies $cm=2k+np$, $n\ne0$; hence $|m|\ge(p-2|k|)/c$. Its mean on that interval is $O(c/M)$. These estimates explain why an artificially uniform digit with a broad raw cut should mix the other trace phases. They do not average the deterministic $r=h(c)/p$.

At one input with distinct first primes $p,q$, write $m=h(c)/(pq)$. One also has
$$
 r_p/p+r_q/q\equiv m(p-q)^2/(pq)\pmod1
$$
by expanding the right side. The replay verifies this relationship rather than treating the two digits as independent. It tabulates $c\bmod8$, the two admissible prime classes, and whether a seed has another first prime. For wrapped raw cuts with widths $1/8,1/32,1/128$, its numerical comparison uses the *exact single-uniform-digit* geometric sum at that very prime and root. The reported normalizations use independent uniform digits across rows as a descriptive scale.

## A real translated-seed theorem and its unique resonance

The Hensel lift from the earlier work is already a fixed linear observable of the trace point. Write $k=-r/h'(c)\bmod p$ for the correction such that $h(c+kp)=0\bmod p^2$. Define
$$
 U=B_1+5B_3+9B_5+5B_7=5T^7-26T^5+30T^3-4T .
$$
Then $h'(\theta)U(\alpha)=-1024$ in $K$. With $g(T)=1-6T^2+5T^4-T^6$ the verification is
$$
 T^7h'(2/T)=1024g(T),\qquad
 g(T)U(T)+T^7=\Psi(T)(-5T^5+11T^3-2T).
$$
Consequently $rU(a)=1024k\bmod p$ at every first pair, independently checked in the replay. The field identity and its polynomial proof were also checked in Lean. [Lean proof](OcticTraceFingerprint.lean)

Replace the one seed by the genuinely arithmetic progression $c_m=c+2mp$, $0\le m<M$. It consists of odd seeds in the same first-root branch. Taylor expansion gives $r_m=r+2mh'(c)\bmod p$, and in a full cycle of $p$ such seeds the digit is exactly uniform. There is also a shorter-average result. Write $\mathbf u=(0,1,0,5,0,9,0,5)$ and $\mathbf x_m=r_m\mathbf b(a)/p$. For any fixed trigonometric polynomial $T$ on the eight-dimensional torus, its average over these $M$ genuine seeds differs from its Haar mean on the seven-dimensional coset
$$
  \mathbf u\cdot\mathbf x=1024k/p\pmod1
$$
by $O_T(p^{7/8}/M+M/p)$, uniformly in the first pair for large $p$. In particular this is $o(1)$ for $p^{7/8}=o(M)$ and $M=o(p)$. Since $\|\mathbf u\|_\infty=9$, every fixed trace kernel with $2\le H\le9$ has coset mean $H^{-8}$.

Indeed put $\beta=\sum_j v_j b_j(\alpha)$ for an integral Fourier vector $\mathbf v$. The element $2h'(\theta)\beta$ is rational precisely when $\mathbf v$ is an integer multiple of $\mathbf u$: use $h'(\theta)U(\alpha)=-1024$, the basis independence, and the primitiveness of $\mathbf u$. Off that one-dimensional lattice, let $d$ be the centered residue of $2h'(\theta)\beta$ at $a$ modulo $p$. The nonzero integer norm of $2h'(\theta)\beta-d$ is divisible by $p$ and its absolute value is at most $C_{\mathbf v}(1+|d|)^8$. Hence $|d|\gg_{\mathbf v}p^{1/8}$ and the length-$M$ geometric average is $O_{\mathbf v}(p^{7/8}/M)$. For $\mathbf v=n\mathbf u$ the digit phase advances by $-2048n/p$ on each step. Its mean differs from its initial value by $O_{\mathbf v}(M/p)$. These are exactly the characters retained by integrating over the displayed coset. This proves the claimed average. At the explicit pair $(1929105,1703003535073)$ for $M=65536$, the eight individual trace characters have arithmetic-average magnitudes at most $0.000176$, while the resonant character has magnitude $0.9999999898$ by the geometric-sum formula. The theorem here concerns translated inputs extending by $2Mp$. It leaves the original central input in a single position of that progression.

The polynomial convention moves the resonance much farther out. Let $V=208+247B_2+292B_4+215B_6$. The additional Lean identity is
$$
 T^7U(T)-2V(T)=\Psi(T)(5T^6+14T^4+42T^2+132).
$$
Hence $\theta^7 V(\alpha)=64U(\alpha)$ and $rc^7V(a)=65536k\bmod p$. The frequency vector $(208,0,247,0,292,0,215,0)$ is primitive. Repeating the rationality argument with $2h'(\theta)\theta^7\beta$ shows that its multiples are exactly the polynomial chart resonances. The genuine odd-translation average therefore has a seven-dimensional coset limit here as well, and for **each fixed $2\le H\le292$** its polynomial Fejér mean tends to $H^{-8}$ in the same range $p^{7/8}=o(M)$ and $M=o(p)$, equivalently $p^{7/8}/M\to0$ and $M/p\to0$. This is a distinction between the two chart resolutions even though the charts use the same second digit.

One can remove every fixed resonance along these translated rows by allowing the observable itself to grow slowly. Take a nonnegative integer $t=t(p)\to\infty$ with $t=o(\log p)$, for example $\lfloor\log\log p\rfloor$, and multiply the trace point by $c^{t(p)}\bmod p$ for each prime. For any one fixed nonzero frequency with associated $\beta$, the field element $2h'(\theta)\theta^t\beta$ can be rational for at most one $t$. Two such exponents would give a positive power of $\theta$ rational, which is impossible since its real conjugates have different absolute values. All its archimedean conjugates have magnitude $O_\beta(C^t)=p^{o(1)}$. If $d$ is its centered residue, the nonzero norm argument now gives $p\le(|d|+p^{o(1)})^8$, so $|d|\ge (1-o(1))p^{1/8}$. Every fixed nonconstant Fourier mode averages to $O(p^{7/8}/M)$ along the genuine odd translates. Weyl's criterion therefore gives full eight-dimensional Haar equidistribution whenever $p^{7/8}=o(M)$ (with $M\le p$ sufficient). This is an averaged statement for an explicitly changing coordinate multiplier. The fixed multiplier at the original seed is outside its conclusion.

## An exact test at optimal coordinate bandwidth

Changing the split root $a$ permutes the entries $b_1(a),\ldots,b_7(a)$ up to signs. Indeed the roots are $B_u(a)$ for odd $u$ modulo 32, and $B_j(B_u(a))=B_{ju}(a)$. Reducing $ju$ modulo 32, sign changes of the index leave the value unchanged, while adding 16 negates it. The seven classes represented by $1,\ldots,7$ are permuted since $u$ is odd. The even-kernel product is therefore a function of $r$ and $p$ alone in trace coordinates, and of $rc^7$ and $p$ in polynomial coordinates. Conjugate orientations give the same unshifted score.

There also exists a prime-dependent **exact** nonnegative trigonometric filter with each coordinate frequency $O(p^{1/8})$. This removes the factor $L$ in the earlier smooth error estimate if one allows the coefficients to change with the prime. Define $\varphi(\mathbf k)=\sum k_jb_j(a)\bmod p$ and $m=\lfloor p^{1/8}/\sqrt{15}\rfloor$. For large $p$ the map is injective on $[0,m)^8\cap\mathbf Z^8$. Otherwise the difference gives a nonzero field element with norm divisible by $p$ and absolute value at most $[15(m-1)^2]^4<p$. Its image $A$ has $m^8\gg p$ elements. The sum of a bounded number $n$ of copies of $A$ is all of $\mathbf F_p$ since $|nA|\ge\min(p,n(|A|-1)+1)$.

For completeness the two-set inequality follows from interpolation. When $a=|A|$, $b=|B|$ and $a+b>p$, every translate of $-B$ meets $A$. Otherwise if $|A+B|\le a+b-2$, enlarge $A+B$ to a set $T$ of cardinality $a+b-2$. The polynomial $f(x,y)=\prod_{t\in T}(x+y-t)$ vanishes on $A\times B$. The coefficient of $x^{a-1}y^{b-1}$ in a polynomial of total degree at most $a+b-2$ equals the sum of its values on this grid divided by the products of the two Lagrange denominators. This identity follows by linearity on monomials. The coefficient of that monomial in $f$ is instead $\binom{a+b-2}{a-1}\ne0\bmod p$. Iteration gives the displayed sumset inequality.

Choose one representative $\mathbf v_s$ of each residue $s$ in $[0,n(m-1)]^8$. At $\mathbf x=r\mathbf b(a)/p$, the filter
$$
 J_{p,a}(\mathbf x)=\left|\frac1p\sum_{s\bmod p}e^{2\pi i\mathbf v_s\cdot\mathbf x}\right|^2
$$
is identically $\mathbf1_{r=0}$ by character orthogonality. Its coordinate frequencies are bounded by $n(m-1)=O(p^{1/8})$. Conversely the restriction of any trigonometric polynomial to this cyclic group sends each multi-frequency to one residue. The discrete Fourier transform of $\mathbf1_{r=0}$ has all $p$ coefficients nonzero, so coordinate bandwidth $H$ must satisfy $(2H+1)^8\ge p$. This establishes the optimal exponent for exact pointwise tests, including signed tests. Summing this tailored filter over first pairs reproduces $E$ exactly. Proving cancellation for its prime-dependent coefficients, or for the earlier prime-independent smooth weights, is additional work.

The exact-bandwidth argument itself has a wider scope. For any fixed monic irreducible $f$ of degree $d$, take the power basis $1,\gamma,\ldots,\gamma^{d-1}$ of a root field and any root $a$ modulo $p$. A nonzero integer combination of coefficient sup-norm $H$ has nonzero norm bounded by $C_f H^d$, by bounding its conjugates, and evaluation zero at $a$ forces that norm to be divisible by $p$. The same cube and sumset argument therefore gives bandwidth $O_f(p^{1/d})$ on the digit line $(1,a,\ldots,a^{d-1})/p$, with matching exponent lower bound by discrete inversion. The octic supplies the explicit constants and the trace-polynomial coordinates adapted to the arithmetic digit.

The complete digit lines are rank-one integration lattices. The dual-lattice character test used above is standard in numerical integration. Lyness relates such exact Fourier modes to lattice packing, and Cai, Goda and Kazashi give the exact character identity in Lemma 2.3 of their September 2026 paper. Their main algorithm samples randomized lattice rules. Our first-pair problem asks for cancellation of a fixed arithmetic selection within those lines, a property outside that result. No publication priority is claimed for the spectral principles or their combination here. [Lyness, *Notes on lattice rules*](https://doi.org/10.1016/S0885-064X(03)00005-0) · [Cai, Goda and Kazashi, §2.1](https://www.sciencedirect.com/science/article/pii/S0021904526000183)

For a fixed $p$, the product of these exact filters over its eight roots works at every first root with one common set of coefficients. Its bandwidth increases by at most a factor of eight, since each factor is nonnegative, equals one at the origin, and vanishes on one of the eight punctured lines. There is also a rational-coefficient obstruction to sharing an exact filter between primes. If all of its coefficients have common denominator $D$, the sum of coefficients in *each* inverse image under $\varphi$ must be $1/p$, by discrete Fourier inversion on the cyclic group. Hence $p\mid D$ for every prime at which the filter is exact on all digits. A single rational filter across a dyad must carry the product of all such primes in its common denominator.

We checked covering directly in cyclic bitsets at $p=31,97,193,12289,65537,786433,7340033$. The least widths $m$ such that $[0,m)^8$ represents every residue were respectively $2,3,3,5,5,7,10$. At the genuine central first pair $(c,p)=(26797,269332703)$, width 14 reached 269,213,009 residues out of 269,332,703, while width 15 reached all. The optimizer here concerns covering by this particular coefficient box. It claims the bandwidth exponent asymptotically by proof, without inferring an optimal leading constant from the data. The signed permutations were independently verified across all eight roots at every control prime.

## Reproduction and scope

The standard-library replay verifies primality of each candidate by a fully factored $p-1$ and Lucas witnesses, verifies $p\mid h(c)$ and recomputes its second digit and Hensel lift. In the archived shell $X=2^{18}$ it checks every row product against the octic and uses the previously certified complete factorization. The new prime-side sets are from the existing sieve over both split classes. The $2^{17}$ shell was also wholly factored independently and compared with a FLINT verification of every prime factor, returning precisely the same 3,866 first pairs and lifts. The SHA-256 of that uncompressed 65,536-row factor stream is `383082be7b9cc310ca439004a8c72b2aceb1b73b19b6c013b31ba8fc1cddfd37`. The two independent split-class populations in each prime window were compared to a quotient-block combinatorial prime counter. [Prime-side source](abc_middle_prime_census.cc) · [Factorization and FLINT checker](abc_middle_prime_census.py) · [Independent split-prime counter](abc_middle_split_prime_count.cc)

For dyadic $H$, $K_H(x)=\prod_{j=0}^{\log_2 H-1}\cos^2(2^j\pi x)$. The finite upper bounds below use integer arithmetic throughout. For centered $d/p\in[0,1/2]$, replace $\pi d/p$ by the smaller $2^{-29}\lfloor 2^{29}(157/50)d/p\rfloor$, then bound the cosine above using its degree-eight alternating Taylor polynomial. Square and round all products upwards at scale $2^{29}$. Every tabulated bound is again rounded upwards. Three known positive records, including $(109,31)$, pass with score exactly one at all orders. [Standard-library replay](abc_central_trace_fingerprint.py) · [Optional NumPy calibration](abc_central_trace_calibration.py) · [Compressed first pairs](abc_central_trace_first_pairs.txt.gz)

From this directory run:

```sh
python3 -B abc_central_trace_fingerprint.py
python3 -B abc_central_trace_fingerprint.py --exact-filter-central
python3 -B abc_central_trace_fingerprint.py --check-stripe-factors abc_central_trace_seed_stripes.txt.gz
OPENBLAS_NUM_THREADS=1 python3 -B abc_central_trace_calibration.py
python3 -B abc_central_trace_calibration.py --verify-translated-lifts
OPENBLAS_NUM_THREADS=1 python3 -B abc_central_trace_calibration.py --shell 19 --shell 20 --uniform-simulations 512
c++ -O3 -std=c++17 abc_middle_prime_census.cc -o /tmp/central-first
/tmp/central-first 17179869184 68719476736 131072 262144 dump > /tmp/central-17.rows
python3 -B abc_middle_prime_census.py generate 131072 262144 > /tmp/central-17-factors.rows
python3 -B abc_middle_prime_census.py check-probe /tmp/central-17.rows /tmp/central-17-factors.rows --verifier flint
```

The optional factor regeneration needs the dependencies described in the existing census. The independent split counter uses inclusive endpoints; for windows past $2^{38}$ increase only its argument guard from 38 to 41 before compiling. The numeric calibration computes the score at every one of the $4^8$ shifted grid origins using Fejér partitions of unity and reports the rank of the unshifted score. This is a translation comparison, not a significance test. All results concern varying odd seeds at a single fixed recursion depth.

The persisted probe can be regenerated with the following prime windows in the listed order. Every window uses the full set of odd $X<c\le2X$ in its seed shell. The existing $X=2^{18}$ factor ledger is read separately.

```sh
{
  for k in 14 15 16 17; do
    x=$((1<<k))
    /tmp/central-first "$((x*x))" "$((4*x*x))" "$x" "$((2*x))" dump
  done
  /tmp/central-first 274877906944 549755813888 524288 1048576 dump
  /tmp/central-first 549755813888 1099511627776 524288 1048576 dump
  /tmp/central-first 1099511627776 1649267441664 1048576 2097152 dump
  /tmp/central-first 1649267441664 2199023255552 1048576 2097152 dump
} | gzip -n -9 > /tmp/central-first-pairs.txt.gz
```

To regenerate the dispersed high-shell factor certificate, run the existing generator for each `lo=1048576+32768*j`, `hi=lo+128`, for `j=0,...,31` in order, and concatenate its outputs. The uncompressed SHA-256 is `1c3b4beb3fd7ddc056b0907c174924de8c16b4bc80f4b30d93681cf0d975076d`.
