# Translation averages and digit collisions for the central octic tail

Let $h(c)=c^8-32c^6+160c^4-256c^2+128$, $I=(X,2X]\cap\mathbb Z$, and $P\asymp X^2$. Write $\mathcal P$ for the split primes in $(P,2P]$ and $N=|\mathcal P|\asymp P/\log P$. We discuss all integer inputs for the analytic bounds. Odd inputs can be retained with even translations or by adding the exact parity congruence. Put
\[
 T(c)=\sum_{p\in\mathcal P}\mathbf 1_{p^2\mid h(c)},\qquad
 N_v=\sum_{c\in I}T(c+v).
\]
The target is $N_0=o(X)$ in this fixed central band. The translation, digit, and angle reductions below identify estimates that would give that upper bound. [First-occurrence setup and Fourier criteria](abc_middle_first_occurrence_audit.md)

## Short translations preserve interior hits

For $|c|\ll X$, $T(c)=O(1)$ uniformly, since $h(c)$ is a nonzero integer of size $O(X^8)$ and each contributing $p^2\gg X^4$. Thus for $|v|\le U\ll X$ one has the elementary comparison
\[
 |N_v-N_0|\ll U+1.
\]
The $(X+U,2X-U]$ incidences survive in every translate in this range. For density estimates any positive average with $U=o(X)$ is consequently equivalent to the unshifted task up to $o(X)$. For a target power saving $O(X^{1-\delta})$, one can take $U=O(X^{1-\delta})$ and retain the same saving. The transfer is valid, but the short average still contains essentially every original hit.

There is a matching Fourier statement. For $r$ the canonical root modulo $p^2$, translation by $v$ multiplies the frequency $m$ by $e(-mv/p^2)$, where $e(t)=e^{2\pi i t}$. For normalized real weights supported on $|v|\le U$ the multiplier differs from one by $O(|m|U/p^2)$, as long as their total absolute mass is bounded. On the natural first-occurrence bandwidth $|m|\ll P^2/X$, the change is $O(U/X)=o(1)$ throughout the transferable short range. Thus tiny translation windows cannot be used to smooth out the required second-digit information.

## Long translation averages and their precise transfer factor

For nonnegative weights $w(v)$ of sum one, let $\kappa(c)=\sum_{v:c-v\in I}w(v)$. The exact identity is
\[
 \sum_v w(v)N_v=\sum_{c\in\mathbb Z}T(c)\kappa(c).
\]
Consequently $N_0\le (\inf_{c\in I}\kappa(c))^{-1}\sum_v w(v)N_v$ whenever the infimum is positive. This compares the weighted average to the target using only nonnegativity. The factor cannot be improved for arbitrary nonnegative data, as seen by concentrating the data on a minimizing seed. For uniform shifts $|v|\le U$ with $U\ge2X$, one has $\kappa(c)\asymp X/U$ on the whole target interval. A uniformly spread weight with $\sup w\ll1/U$ cannot improve this order via this comparison.

Over shifts uniform modulo the product $\prod_{p\in\mathcal P}p^2$, each root fraction is randomized exactly and the Chinese remainder theorem makes the prime blocks independent. The average is exactly
\[
 \# I\sum_{p\in\mathcal P}\frac{8}{p^2}\asymp\frac{X}{P\log P}.
\]
Hence almost all such shifts have no hit at all on the fixed window. This uses a period of exponential size in $P$. It says nothing about whether the one specified translation, zero, lies in the exceptional set.

A long ordinary interval gives the same main term up to an explicit discrepancy. For every $v$-interval of length $U$ and fixed $c$, at each prime the number of shifts hitting the eight root classes is $8U/p^2+O(8)$. Summing gives average
\[
 O\left(\frac{X}{P\log P}+\frac{XP}{U\log P}\right).
\]
Multiplying by the transfer factor $U/X$ gives $O(U/(P\log P)+P/\log P)$, already much larger than $X$ at $P\asymp X^2$. When $U\asymp P^2$ the average itself is of the expected order, yet the transfer still loses $P/\log P$. To have a chance of successful transfer with an expected-order average one must use $U=o(XP\log P)$ and prove a new discrepancy estimate for it. In this intermediate range, the displayed exact convolution simply counts the same fixed polynomial's hits over a wider interval with triangular weights. It is not a reduction to an already equidistributed independent family.

A dilation has a different transfer loss. For a positive integer $u$ put $h_u(n)=u^8h(n/u)$. If $p\nmid u$, each hit at $c\le2X$ for $h$ yields a hit at $n=uc\le2UX$ for $h_u$ whenever $u\le U$. Conversely the roots modulo $p^2$ are exactly $u$ times those of $h$. Uniform units $u$ modulo the product of the prime squares randomize these positions. To transfer an expected-order estimate with the enlarged input bound $UX$ one would need $U=o(P\log P)$, since the corresponding average near the endpoint is of order $UX/(P\log P)$. Full-period randomization has a much longer parameter range. For short $u$, a genuinely small root of $h$ remains small in every dilated sample and its contribution does not dilute on the expanded scale. A uniform interval-rotation estimate for those particular root residues would require the same arithmetic information sought in the original problem.

## Second-digit shifts with a prime-dependent perturbation

For a fixed $p$, replacing $h(c)$ by $h(c)+ps$ retains exactly the same simple roots $a$ modulo $p$ and replaces their Taylor digit by $t_p(a)-s/h'(a)$ modulo $p$. Averaging $s$ over all residues modulo $p$ makes this digit exactly uniform. Even for a fixed base-root shell this gives only a statement about artificial perturbed congruences. There is no inequality transferring the number of exact zero digits at $s=0$ from an affine family sharing the first digits. A single prime-row function is an indicator of a specific class of $s$ and can concentrate its only hit at zero. Averaging the perturbation analytically would require distribution of these actual distinguished classes across primes, which is the original obstruction. Likewise replacing $h(c)$ by $h(c)+b$ with $|b|<p$ preserves the first-root classes only for $b=0$.

A compressed analytic target is available if one keeps the first-digit restriction in the definition of the Weyl sum. Put $\mathcal R_1=\{(c,p):c\in I,\ p\in\mathcal P,\ p\mid h(c)\}$, of size $O(X)$ because each fixed $c$ has boundedly many prime factors in the band, and set
\[
 C_m=\sum_{(c,p)\in\mathcal R_1} e\!\left(\frac{m t_p(c)}p\right).
\]
Here $c<p$ in the central band, so its Hensel digit is the next digit of the lifted least representative. For any fixed integer $H\ge2$, Fejér positivity gives
\[
 N_0\le \frac1H\left(|\mathcal R_1|+2\operatorname{Re}\sum_{m=1}^{H-1}(1-m/H)C_m\right).
\]
It therefore suffices to get $C_m=o(X)$ for each fixed $m\ne0$, even with no quantitative frequency uniformity. Take the limit superior as $X$ grows for each fixed $H$, then let $H$ grow. This test needs only ordinary weak equidistribution of the second digit **conditioned on the actual first-root incidences**. It is stronger in the required arithmetic conditioning, but weaker in frequency and length than the unconditional-digit Weyl test in the earlier note. Separate estimates of the two marginal distributions would not prove it. Translating $c$ to $c+jp$ for a fixed $j$ turns the condition into an exact count of digit $j$, not a harmonic average over the observed digits. Even if all finitely many nonzero digits were excluded, every first-root incidence could still in principle use digit zero.

An even simpler conditional phase uses the value directly. For fixed nonzero integer $m$ put
\[
 S_m=\sum_{(c,p)\in\mathcal R_1} e\!\left(\frac{m h(c)}{p^2}\right).
\]
Fejér positivity on $h(c)/p^2$ gives $N_0=o(X)$ if $S_m=o(X)$ for each fixed $m\ne0$, again with no need for growing-frequency uniformity. This degree-eight phase avoids inverse derivatives. The arithmetic restriction $p\mid h(c)$ is essential for the reduced support size. For comparison, inserting the same phase on the full input-prime product requires control of a much larger diagonal. Both formulations leave open cancellation across the first-root incidences.

A fixed inverse-derivative identity makes the conditional phase explicit. Put $D=2^{14}$ and $A(c)=33c^7-1014c^5+3992c^3-3440c$. Direct multiplication gives
\[
 A(c)h'(c)-D=8h(c)(33c^6-750c^4+1688c^2-16).
\]
Consequently, on $\mathcal R_1$,
\[
 e(mt_p(c)/p)=e\!\left(-\frac{mA(c)h(c)\overline D}{p^2}\right)
 =e\!\left(\frac{mA(c)h(c)\overline{p^2}}D\right)
  e\!\left(-\frac{mA(c)h(c)}{Dp^2}\right),
\]
where inverses in the two expressions are modulo $p^2$ and $D$ respectively. The second equality is additive reciprocity for the two coprime moduli. Thus the conditional test is a smooth rational phase of fixed degree fifteen over prime divisors of $h(c)$, with a periodic factor that is constant after fixing $c,p$ modulo $D$. This reformulation removes the canonical lift from the phase but does not estimate the sum.

For example, insertion of a von Mangoldt weight extends this expression to a kernel on odd composite $n$ near $P$ with $n\mid h(c)$. Prime powers of exponent at least two have negligible effect after normalization by $\log P$: there are $O(P^{1/2}/\log P)$ such powers, each with at most eight candidate $c<p^j=n$ by the simple-root count. A prime identity would then call for bilinear sums with $n=ab$, $ab\mid h(c)$ and this same phase modulo $(ab)^2$. When $a,b\asymp X$, there are at most $X^{1+o(1)}$ possible triples even before cancellation, by first fixing $b$, taking the $O(8^{\omega(b)})$ eligible $c$ in a shell of length comparable to $b$, and bounding the choices of $a$ by the divisor bound. This sparse kernel has no large trivial density to exploit. Composite-modulus CRT equidistribution at a fixed archimedean scale does not give the requisite cancellation in these divisibility-restricted bilinear sums.

## Prime modulation and polynomial-value Fourier sums

The same positivity argument applies if one averages translated prime intervals or residue-class masks and then tries to restore the full prime band. The prime-local hit measure is nonnegative, so a transfer requires coverage of each prime with a possibly nonzero hit. An average over a subset of modulations only helps if it already bounds this measure in the original prime band or in a covering family whose total weight and uniform errors suffice.

There is an exact distinction between additive modulation in the prime parameter and the fixed phase needed for the count. If $b_p$ is any coefficient, then
\[
 \int_0^1\left|\sum_{p\in\mathcal P} b_p e(\nu p)\right|^2d\nu
       =\sum_{p\in\mathcal P}|b_p|^2 .
\]
This mean-square identity provides no small bound at the specified phase $\nu=0$. Even a matching of $\asymp X$ isolated primes has $\ell^2$ norm $\asymp\sqrt X$, yet has an additive transform of order $X$ at zero. For the Hensel Weyl sums, a generic additive modulation in $p$ may suppress typical phases while leaving the needed one uncontrolled.

One can avoid root extraction algebraically. Put
\[
 D_m=\sum_{p\in\mathcal P}\sum_{c\in I} e\!\left(\frac{m h(c)}{p^2}\right).
\]
Fejér positivity gives $N_0\le U^{-1}\sum_{|m|<U}(1-|m|/U)D_m$ for every $U\ge1$. The diagonal is $O(XP/(U\log P))$, so $U\asymp P$ suffices for the diagonal for density and a larger bandwidth gives a fixed power. This is a genuine new analytic phase, with no Hensel digits in its definition, but its square-root scale for an individual frequency is now the square root of $XP/\log P$, larger than $X$ at $P\asymp X^2$.

There is an exact near-diagonal **individual-prime** moment. If $D_{m,p}=\sum_{c\in I}e(mh(c)/p^2)$, then
\[
 \sum_{p\in\mathcal P}\frac1{p^2}\sum_{m=0}^{p^2-1}|D_{m,p}|^2
 = |I|N+O(X^2).
\]
Each fixed-prime sum counts pairs with $h(c)\equiv h(c')\pmod{p^2}$. Off the diagonal, $h$ is increasing on the sampled interval for large $X$, and the nonzero difference has magnitude $O(X^8)$, so only a bounded number of primes in the band divide it to exponent at least two. This explains the error and also the limitation. Isolated first occurrences contribute no prescribed off-diagonal pair at a fixed prime. The original signed sum couples many primes at common $m$; the diagonal moment is not an estimate of that coupling.

## Exact matching at the central scale

Let $\theta=\sec(\pi/16)$ and $\theta_k=\sec(k\pi/16)$. The identities
\[
\begin{aligned}
F_3(x,y)&=x^3+(3x^2-4)y,\\
F_5(x,y)&=x^3-4x^2y+xy^2-4x+4y,\\
F_7(x,y)&=x^3+4x^2y+xy^2-8x-8y
\end{aligned}
\]
vanish at $(\theta,\theta_k)$ for $k=3,5,7$ respectively. One can verify this in $\mathbb Q[x]/(h)$ by taking $y=x^k/(x^kT_k(1/x))$ and reducing each expression, where $T_k$ is the Chebyshev polynomial. These identities apply at every embedding of the split order modulo an odd $p^2$. The eight embeddings pair as $\pm\theta_k$ for $k=1,3,5,7$. If $p^2\mid h(c),h(d)$ and $d\not\equiv\pm c\pmod{p^2}$, then $p^2\mid F_k(c,\pm d)$ for one of the three $k$.

For odd $c\ge11$, each displayed polynomial is nonzero at $(c,y)$ for every integer $y$. Reduction modulo $c$ forces $c\mid y$ at a zero. Set $y=cn$ and divide by $c$ to get
\[
 c^2(1+3n)-4n,\qquad
 c^2(n^2-4n+1)+4(n-1),\qquad
 c^2(n^2+4n+1)-8(n+1).
\]
The first term cannot vanish since $|1+3n|\ge\max(1,2|n|)$ for all integer $n$. In the second and third terms the quadratics have no integer zeros. For $|n|\ge8$, either quadratic has magnitude at least $|n|^2/2$, which dominates the corresponding linear term. For $|n|\le7$, their magnitude is at least one, and the linear terms have magnitude at most 64. Thus there are no zeros. If $|c|,|d|\le p^{2/3}/2$ and $p$ is sufficiently large, direct size gives $|F_k(c,\pm d)|<p^2$. There can be only one such positive representative with odd $c\ge11$. In particular the central band with odd $c\in(X,2X]$ has no duplicate prime vertex for sufficiently large $X$; the argument even works once $p\ge8X^{3/2}$. When $c\asymp\sqrt p$, the size of the three polynomials gives $\gg p$ for the least representative in the $k=3$ pair and $\gg p^{3/4}$ for those in the $k=5,7$ pairs. At the physical Fejér bandwidth $H\asymp P^2/X$, the normalized contribution of all such other pairs at an existing central hit is $O(P^{-1/2})$.

There are also eventually no duplicate seed vertices in a fixed band $P\asymp X^2$. If distinct $p,q\asymp X^2$ both contribute at $c$, then $h(c)=M(pq)^2$ for some positive integer $M=O(1)$. Likewise if $p^4\mid h(c)$ then $h(c)=M(p^2)^2$. For each of these finitely many $M$, $h(c)=My^2$ has finitely many integral solutions by Siegel, or by the fixed-field S-unit argument in the project’s kernel note. Thus each prime-square hit belongs eventually to a matching on the full central cell. The finite-twist argument gives no upper bound for the size of this matching. More generally, if $p,q\ge X^{2-\epsilon}$ and $p^2q^2\mid h(c)$, the squarefree kernel is at most $O(X^{8\epsilon})$. The uniform per-kernel bound from the same note gives at most $X^{8\epsilon+o(1)}$ possible $c$. [Fixed-field S-unit argument](abc_octic_kernel_height_sieve.md)

## Relative norm and prime-ideal angles

Writing the octic as a rational norm of a quadratic over its quartic subfield preserves the local problem on the integer line. Away from the discriminant, the prime ideal over $p$ dividing $c-\theta$ is unique for each fixed $c$, with residue degree one, so the rational square test is exactly the square test at that ideal. However, the same rational prime’s different split ideals can appear at different $c$. For integers $c$, reductions at the conjugate ideals over $p$ share the same residue of $c\pmod{p^2}$ rather than varying independently. The CRT thus groups by rational prime, and the archimedean norm of a relative-quadratic value on this one-dimensional line still has degree eight. Zapata Ceballos and Jalalvand’s closely related preprint for degree $2q$ with prime $q$ is withdrawn for failure to bound the required large-norm prime-ideal square tail. The archived proof also incorrectly asserts independence of restrictions for the integer image at conjugate prime ideals. The elementary local facts can be proved separately. [Archived proof, Proposition 2.3](https://arxiv.org/html/2608.10335v1#S2) · [Withdrawal notice](https://arxiv.org/abs/2608.10335)

There is a different Hecke formulation. Work in the fixed real degree-eight field $K=\mathbb Q(\theta)$, with the project’s already checked class-number-one calculation, and balance a generator $\alpha$ of the degree-one prime ideal $\mathfrak p$ using units. On a hit, write $c-\theta=\alpha^2\beta$ with $\beta\in\mathcal O_K$. For $p\asymp X^2$, all $|\sigma_i(\alpha)|\asymp X^{1/4}$ and all $\sigma_i(\beta)\asymp X^{1/2}$. The latter are positive for large $c$. In the seven-dimensional torus formed from the norm-zero log hyperplane modulo the unit-log lattice, let $s(\gamma)$ denote the class of the log ratios of $\gamma$. The hit then implies
\[
 2s(\alpha)+s(\beta)=s(c-\theta)=O(X^{-1}).
\]
The last bound holds in a fixed lift near zero, since $\log(c-\sigma_i\theta)=\log c+O(X^{-1})$. The balanced coefficient box for $\beta$ has $O(X^4)$ lattice points. Thus twice the prime angle lies in a union of $O(X^4)$ balls of radius $O(X^{-1})$ and total Haar measure $O(X^{-3})$. At a relaxed ball radius $\delta=X^{-a}$, the main term for the smooth sum of ball indicators is $O((P/\log P)X^4\delta^7)$. It is $o(X)$ if $a>5/7$, with equality sufficient for density at a logarithmic saving. The usual available individual shrinking-sector range is far coarser. For example, the theorem of Khale, O’Kuhn, Panidapu, Sun and Zhang has exponent less than $2/(5[K:\mathbb Q])=1/20$ in the prime norm, or $1/10$ in $X$. Even an individual square-root estimate for each angle character does not yield the needed weighted sum over these many centers. An averaged estimate tailored to this cofactor set enters naturally: for a smooth bump $\psi_\delta$ on the torus, the Fourier coefficient of its sum over centers $-s(\beta)$ is $\widehat\psi_\delta(k)\sum_\beta e(k\cdot s(\beta))$. The desired sum couples these coefficients with the character sums over prime angles $2s(\alpha)$. No decorrelation of the two sequences follows from one marginal equidistribution statement. [Prime ideals in shrinking Hecke sectors](https://doi.org/10.1016/j.jnt.2021.04.004)

## A variance criterion at one prime-square period

Let $U\asymp P^2$. The elementary translation comparison is stronger when applied to a second moment. Because $T(c)\ll1$ throughout $|c|\ll X$, $N_v\ge N_0-O(v+1)$ for $0\le v\ll X$. If $N_0$ grows, it stays above $N_0/2$ for $\gg N_0$ shifts, with an absolute constant after bounding $N_0=O(X)$. Hence
\[
 N_0^3\ll 1+\sum_{0\le v\le U}N_v^2.
\]
A random-order bound $\sum_{0\le v\le U}N_v^2\ll XP/\log P$ would therefore give $N_0\ll X/(\log P)^{1/3}$, even though the mean alone at this translation length fails to transfer. Over the exact CRT product period the covariance of different prime rows is zero. At $U\asymp P^2$ this covariance is not controlled by the local root count.

There is a direct pair version. Form the multiset $\mathcal A_U$ of $(p,r)$ with $p\in\mathcal P$, $r\in[X,U+2X]$, and $p^2\mid h(r)$. Then $|\mathcal A_U|\ll N$, because each prime contributes a bounded number of representatives in this range. For any width $W\ge X$, write $\mathcal C_U(W)$ for the number of unordered distinct pairs of members of $\mathcal A_U$ with $|r-s|\le W$. Intersection of the two allowed shift intervals gives
\[
 \sum_{0\le v\le U}N_v^2\ll X\bigl(N+\mathcal C_U(X)\bigr).
\]
Every pair of original incidences already contributes to $\mathcal C_U(X)$, so $\binom{N_0}{2}\le\mathcal C_U(X)$. In particular $\mathcal C_U(W)=o(P)$ for either $W=X$ or the wider $W=P$ would give $N_0=o(X)$ directly. Under independent uniform roots the off-diagonal cross-prime expectations at these widths are of order $W/(\log P)^2$. The same-prime terms at width $X$ are independently $O(X)$ for distinct positions: if $0<|r-s|\le X$, $p^2$ divides the nonzero integer $\operatorname{Res}_u(h(u),h(u+r-s))$. Irreducibility implies nonvanishing for every nonzero displacement, and its polynomial growth bounds the number of primes in the band for each displacement. At width $P$ the direct bound $O(N)$ for same-prime pairs is sufficient because every prime contributes only a bounded number of representatives to $\mathcal A_U$. Thus only a cross-prime estimate is required in either case. The finite computations below use all canonical positions $0<r<p^2$ once, including those below $X$. Already an $o(P)$ pair bound for those canonical positions suffices, since all target hits satisfy $c<p$.

A parallel target discards the first digits entirely. For $0\le j<2P$ let $g(j)=\#\{(p,a):t_p(a)=j\}$, using the ordinary integer digit, and let $Q=\lfloor2P\rfloor+1$. Then
\[
 N_0\le g(0),\qquad
 \sum_jg(j)^2=\frac1Q\sum_{m=0}^{Q-1}
 \left|\sum_{p,a}e(mt_p(a)/Q)\right|^2.
\]
The diagonal term of the left-hand pair expansion is $O(P/\log P)$. The zero frequency contributes $O(P/(\log P)^2)$ to the right. Thus an $o(P)$ bound for the nonzero-frequency second moment would settle the upper bound. This is Parseval for a common artificial modulus $Q$ applied to the integer digits, so it differs from summing single-prime Parseval formulas over the individual moduli $p$. Welsh’s ideal parameterization gives bounded local occupancies at scale $1/M$ in the full $(d-1)$-dimensional moment-curve vector of roots of moduli $\asymp M$. It does not bound raw one-coordinate near pairs or second-digit collisions in this prime-square subsequence. [Welsh, Propositions 8 and 9](https://arxiv.org/html/2008.00538#S4)

### Finite pair calibrations

The exact C++ census reuses the established segmented split-prime sieve and trace representation of roots, computes every Hensel digit, checks each lifted value by substitution modulo $p^2$, and sorts the positions and integer digits. The pair totals below count only pairs from distinct primes. The digit model assumes each digit is uniform in $[0,p)$ independently across primes and gives $64\sum_{p<q}1/q$. For raw residues it assumes uniform roots in $[0,p^2)$ and uses the leading term $64(2W+1)\sum_{p<q}q^{-2}$. These models do not assume independence among roots at the same prime. The raw expression neglects the endpoint correction, negligible at the upper windows. [Census source](abc_middle_translation_pair_check.cc) · [Exact output](abc_middle_translation_pair_results.txt) · [Original split-prime scanner](abc_middle_prime_census.cc)

| $P$ | Split primes | Equal digits, model | Raw distance $\le\lfloor\sqrt P\rfloor$, model | Raw distance $\le P$, model |
|---:|---:|---:|---:|---:|
| $2^8$ | 5 | 0, 1.48 | 0, 0.11 | 3, 1.77 |
| $2^{12}$ | 55 | 14, 14.51 | 0, 0.29 | 19, 18.67 |
| $2^{16}$ | 708 | 144, 150.79 | 2, 0.75 | 182, 191.13 |
| $2^{20}$ | 9,169 | 1,640, 1,579.26 | 2, 1.95 | 1,999, 1,995.20 |
| $2^{24}$ | 123,170 | 17,836, 17,799.17 | 8, 5.49 | 22,551, 22,464.52 |
| $2^{26}$ | 455,785 | 60,569, 60,919.31 | 12, 9.38 | 76,595, 76,865.64 |

None of these six dyadic prime bands had an integer lift digit zero. The agreement in aggregate pair counts is a finite calibration of the proposed analytic target. It gives no limit theorem.

From the repository root, generate a temporary include with the previous scanner's executable entry point renamed, then compile and run the census.

```sh
audit_dir=$(mktemp -d)
sed 's/^int main(int argc,char\*\* argv)/int octic_middle_scan_cli(int argc,char** argv)/' \
  notes/codex/research/abc_middle_prime_census.cc > "$audit_dir/abc_middle_prime_census_as_include.inc"
c++ -std=c++20 -O3 -Wno-return-type -I notes/codex/research -I "$audit_dir" \
  notes/codex/research/abc_middle_translation_pair_check.cc -o "$audit_dir/abc_middle_translation_pair_check"
for exponent in 8 12 16 20 24 26; do
  "$audit_dir/abc_middle_translation_pair_check" "$exponent"
done
```

## Exact marginal agreement can conceal the small-lift count

There is a sharper abstract obstruction when two candidate approaches use the first-digit and second-digit marginals separately. On a choice of $\asymp X$ distinct split primes, assign distinct planted odd $c\in I$ as one first-digit root and choose another first-digit root $b\notin I$ in a different sign pair, with $p-b\notin I$ as well. Choose all first digits as nonzero and in four distinct opposite pairs. Put the lifted digits $0,p-1$ on the pair $c,p-c$ in one dataset, and on $b,p-b$ in another. Exchange the two assigned digit pairs without altering any first digits. Use other second digits away from $0,p-1$ throughout. This gives exact agreement of both first-digit multisets and second-digit multisets at every prime and a positive-density difference in the original window's hits. The sign-pair rule remains exact.

For the ordinary lift-fraction Weyl sum of frequency $m$, each changed point in the first dataset can be paired with a point having the exact same digit in the second dataset. Their fractions differ by at most $1/p$, since only their first digits differ. The resulting difference of Weyl sums is $O(|m|X/P)$. At the economical bandwidth $|m|\ll P/X$ it is even $O(1)$, although the respective first-occurrence counts differ by order $X$. This is a counterexample about abstract data with the prescribed marginals. It need not satisfy the octic's algebraic lift equation. It explains why digit information at this bandwidth can serve as a one-sided upper bound through suppression of **all** zero digits but cannot by itself distinguish which zero digits belong to the desired first-root shell.
