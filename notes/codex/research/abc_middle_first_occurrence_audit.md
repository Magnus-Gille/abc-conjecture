# First occurrences of a single prime square near $X^2$

Let $h(c)=c^8-32c^6+160c^4-256c^2+128$. We sample odd $X<c\le2X$ and consider prime intervals $P<p\le2P$, initially with $P\asymp X^2$. The issue is the number of distinct primes $p$ with a first incidence $p^2\mid h(c)$, or equivalently the number of incidences within the already proved matching error. The reductions below do not prove a bound for unrestricted first occurrences.

## The matching reduction

I checked `abc_octic_middle_matching.md` against the cited compound-square and duplicate-prime arguments. For $p\ge aX^{631/400}$, a seed with at least two neighbors has a square base at least $a^2X^{631/200}$. The square bound therefore controls these seeds by $O_a(X^{0.9999})$. Each has uniformly bounded degree since the product of their primes squared divides the nonzero integer $h(c)\ll X^8$. On the other side, a prime of degree $k\ge2$ accounts for at most $2\binom{k}{2}$ edges. The ratio-quartic bound for seed pairs supplies $X^{169/200+o(1)}$ pairs above that threshold. At a fixed $P\asymp X^2$ the kernel of the homogeneous ratio quartic has bounded magnitude, so the duplicate-prime error improves to $X^{o(1)}$ using only finitely many elliptic twists and the stated canonical-height packing. Delete every edge at a vertex of degree at least two. Remaining seed, prime and incidence counts agree in every subrange. The argument supplies no bound on the number of surviving degree-one vertices.

## Hensel coordinates and precise scales

Only odd primes $p\equiv\pm1\pmod{32}$ can divide $h(c)$, and each carries exactly eight nonzero simple roots at $p$ and $p^2$. For the least representative $a\in[0,p)$ of a root at $p$, its unique lifted least representative is
\[
 R_p(a)=a+p\,t_p(a),\qquad
 t_p(a)\equiv-\frac{h(a)}p\,h'(a)^{-1}\pmod p,\quad 0\le t_p(a)<p.
\]
For $p>2X$, an incidence on the input interval is exactly $a\in(X,2X]$ odd and $t_p(a)=0$. This simultaneous digit condition is finer than the distribution of $a/p$. To make the distinction explicit, write any fixed $m=k+p\ell$ with $0\le k<p$. Then
\[
 e\!\left(\frac{mR_p(a)}{p^2}\right)
  =e\!\left(\frac{k t_p(a)}p+\frac{\ell a}p+\frac{k a}{p^2}\right),
  \qquad e(x)=e^{2\pi i x}.
\]
Here $k,\ell$ vary with $p$ even at fixed $m$. A bound for the ordinary prime-modulus root sum over $a/p$ leaves the Hensel phase unevaluated. One can instead detect $t=0$ by the exact $p$-term Fourier identity and use a Fejér test of order $\asymp P/X$ for $a/p$. That formulation requires uniform control of a second, variable-length frequency sum over the actual Hensel digits.

A simpler sufficient formulation uses the pure centered digit sum
\[
 B_m(P)=\sum_{P<p\le2P}\sum_{a\bmod p:h(a)\equiv0\ (p)} e\!\left(m\frac{t_p(a)+1/2}{p}\right).
\]
Opposite roots satisfy $t_p(p-a)=p-1-t_p(a)$, so $B_m(P)$ is real. If $H\le P$, the Fejér test on these centered digits majorizes all endpoints $t=0,p-1$. Every qualifying first occurrence has one of those digits. This discards the first-digit restriction and gives the same positive Fourier criterion with $B_m$ instead of $A_m$. At the economical bandwidth $H\asymp P^{1/2}$ one can also compare them directly. The mismatch between $R/p^2=t_p(a)/p+a/p^2$ and the centered digit is at most $1/(2p)$. Thus $|A_m-B_m|\ll m/\log P$ uniformly, and the resulting normalized Fejér discrepancy is $O(X/\log P)$ at $P\asymp X^2$. No first-digit Weyl estimate is required for this sufficient upper-bound route. The route instead asks for cancellation wholly in the second digit, and still counts at least as many lifts as the original input interval.

There is an equivalent Fermat-quotient formulation. For a selected prime $\mathfrak p$ of $K=\mathbb Q(\zeta_{32})^+$ above a split $p$, identify its residue field with $\mathbb F_p$ and choose $a$ with $a\equiv\theta\pmod{\mathfrak p}$, where $h(\theta)=0$. Write
\[
 q_p(a)=\frac{a^{p-1}-1}{p}\pmod p,\qquad
 Q_{\mathfrak p}(\theta)=\frac{\theta^{p-1}-1}{p}\pmod{\mathfrak p}.
\]
The second quotient is integral at $\mathfrak p$ because $p$ is unramified and of residue degree one there. On the fixed congruence class $a\pmod p$, Taylor expansion of the $(p-1)$st power gives
\[
 t_p(a)\equiv a\bigl(q_p(a)-Q_{\mathfrak p}(\theta)\bigr)\pmod p.
\]
Taking the norm of $\theta^{p-1}=1+pQ(\theta)$ to first order yields the exact trace check $\sum_{\mathfrak p\mid p}Q_{\mathfrak p}(\theta)\equiv q_p(128)=7q_p(2)\pmod p$. This controls a sum over all eight conjugate quotients, not an individual equality. Existing average short-interval bounds for $q_p(a)$ sum over all consecutive $a$. They leave the intersection of at most eight algebraically selected representatives with the moving target $Q_{\mathfrak p}(\theta)$ unestimated. [Shparlinski on short sums of Fermat quotients](https://doi.org/10.1112/blms/bdr058).

## Positive weights and the exponent needed

Let $A_m(P)=\sum_{P<p\le2P}\sum_{R\bmod p^2:h(R)\equiv0\ (p^2)}e(mR/p^2)$, with least representatives used for $R$. Write $A_0(P)=O(P/\log P)$ for the total mass. The order-$H$ Fejér kernel
\[
 F_H(t)=\sum_{|m|<H}(1-|m|/H)e(mt)
       =\frac1H\left(\frac{\sin(\pi Ht)}{\sin(\pi t)}\right)^2
\]
is nonnegative and $F_H(t)\ge 4H/\pi^2$ for $\|t\|\le1/(2H)$. For every $2\le H\le P^2/(4X)$ the points attached to hits on $(X,2X]$ satisfy this last inequality, so
\[
 N(X,P)\le\frac{\pi^2}{4H}\left[A_0(P)+2\operatorname{Re}\sum_{1\le m<H}(1-m/H)A_m(P)\right].
\]
Dropping the odd restriction only enlarges the upper bound. Only an **upper** bound on the displayed signed frequency sum is needed. The fixed center zero is valid regardless of which $p$ is used. It also detects negative roots or roots from smaller inputs and adds those nonnegative contributions. For an exact interval smoothed model one can use a fixed bump of $R/X$ or Taylor-localize in $p$, since the exact arcs $[X/p^2,2X/p^2]$ vary with $p$.

If $P\asymp X^2$, the usable range reaches $H\asymp X^3$. For power saving $O(X^{1-\delta})$, one needs the diagonal term $P/(H\log P)$ at most that order and a sufficient signed bound is $O(HX^{1-\delta})$. For example take $H\asymp X^{1+\delta}$ to make the diagonal smaller by a logarithm, or $H\asymp X^3$ to shrink it to $O(X^{-1}/\log X)$. If one uses the earlier choice $H\asymp P/X$, the diagonal is $O(X/\log X)$ and a signed $o(P)$ bound gives $o(X)$ in the one dyadic band. That diagonal is too large for a fixed power saving. Uniformity and summable bounds are required when adding logarithmically many dyadic bands in a full power-law window.

More generally, at $P\asymp X^\eta$ the usable kernel ranges from order $X^{\eta-1+\delta}$ for a desired power saving to order $X^{2\eta-1}$ at the geometric cutoff. A uniform pointwise bound $A_m\ll P^\lambda$ used alone saves a power if $\lambda<1/\eta$. Thus the nominal square-root threshold suffices below $\eta=2$ if available uniformly to the needed frequency, reaches the critical scale at $\eta=2$, and no longer suffices above it.

There is an exact smooth count, which avoids replacing the different prime-dependent arcs by a common larger one. For a fixed nonnegative $w\in C_c^\infty(\mathbb R)$ write $N_w=\sum_{P<p\le2P}\sum_{h(n)\equiv0\ (p^2)}w(n/X)$. Poisson summation in the progression $n\equiv R\pmod{p^2}$ gives
\[
 N_w=X\sum_{P<p\le2P}\frac1{p^2}\sum_{m\in\mathbb Z}
  \widehat w(mX/p^2)\sum_{R\bmod p^2:h(R)\equiv0\ (p^2)} e(mR/p^2).
\]
The zero mode is $O_w(X/(P\log P))$. Frequencies beyond any fixed power above $P^2/X$ can be cut off with arbitrary power saving by rapid decay. Choosing $w\ge1$ on $[1,2]$ yields an upper bound, and choosing a nonnegative test supported inside $(1,2)$ gives an exact signed formula for that weighted subinterval. For exact odd input counts replace $p^2$ by $2p^2$ in the progression and Fourier denominator and use the unique odd CRT lift of every $R$. Odd Fourier modes in this version carry additional parity information. If pointwise estimates are used with the $p$-dependent smooth weight, partial summation requires the corresponding uniform bounds for prime subintervals, or an explicitly weighted theorem.

At $H\asymp P^2/X$ the positive test itself has a useful localization. A lifted residue $r$ with $p\le r\le p^2-p$ has $F_H(r/p^2)/H\ll p^2/H^2$. The total normalized contribution of these interior residues is $O(X^2/(P\log P))$, which is $O(1/\log P)$ at the central scale. The remaining residues lie below $p$ or within $p$ of $p^2$. By the sign symmetry of $h$, they correspond to the same positive integer roots $u=\min(r,p^2-r)<p$, with normalized weight $\ll\min(1,(X/u)^2)$. In each positive shell $Y<u\le2Y$ with $u<2P$ there are only $O(Y)$ such incidences, since $h(u)\ne0$ and its size bounds each integer's number of prime square divisors near $P$ by a constant. For every $L\ge2$ the combined normalized mass of $u<X/L$ and $u>LX$ is therefore $O(X/L)$. In particular the Fejér test with this scale counts precisely the nearby least-digit region up to controlled tails. To infer a fixed power from this localization in the reverse direction, one would need a uniform power-saving least-root bound throughout the power-width region $X^{1-\delta}\le u\le X^{1+\delta}$, rather than only the original dyadic seed interval.

The modes divisible by the corresponding prime contribute only $O(1/\log P)$ to the normalized nonzero frequency sum when $H\ge P$, by counting the $O(H/p)$ such modes at each prime. More generally the modes with least absolute residue $\le B$ modulo the corresponding $p$ have absolute contribution $O(B/\log P)$ when $H\ge2P$, since each full period has at most $2B+1$ such modes. Such modes do not account for the critical cancellation when $B<X^{1-\delta}$. The hard frequencies at this kernel width are primitive for almost all prime-frequency pairs.

Erdős–Turán instead gives, for any integer $J\ge1$,
\[
 N(X,P)\ll \frac{XA_0(P)}{P^2}+\frac{A_0(P)}{J+1}
                +\sum_{m=1}^J\frac{|A_m(P)|}{m}.
\]
This majorizes the count by the interval $[0,2X/P^2]$ common to every $p$. At $P\asymp X^2$ the expected mass term is only $O(X^{-1}/\log X)$. Weak equidistribution allows discrepancy $o(P/\log P)$, which does not imply $o(X)$. Even a uniform power-saving discrepancy $O(P^{1-\eta})$ is sufficient only for $\eta>1/2$ if used by itself.

A nearly diagonal second moment $\sum_{m<H}|A_m(P)|^2\ll H P/\log P$ would give $o(X)$ by Cauchy–Schwarz and Fejér, using for instance $H\asymp X^{1+\delta}$. This yields a logarithmic saving rather than a fixed power through Cauchy–Schwarz. The stated second moment is not known here. The ordinary additive large sieve based only on the fractions' denominators sees a minimum spacing of order $P^{-4}$ between distinct prime squares and does not give the needed near-diagonal estimate. For a power saving, one can instead exploit the exact identity
\[
 \sum_{|m|<H}(1-|m|/H)|A_m(P)|^2-H A_0(P)
       =\sum_{z\ne z'} F_H(z-z'),
\]
where $z,z'$ index the fractions and the $H A_0(P)$ term is their diagonal. The right side is at least a constant times $H N(X,P)(N(X,P)-1)$, since all true hit fractions lie in $[0,2X/P^2]$. Thus an excess bound $O(H P^{1-\delta})$ gives a power saving at $P\asymp X^2$. A localized alternative is to bound by $O(P^{1-\delta})$ the off-diagonal pairs of fractions within $O(X/P^2)$ of each other. The project already bounds pairs sharing the same prime. The new pair estimates mostly involve different primes and do not follow from the ratio quartic proof.

## The quartic square sieve and its missing input

Since $h(c)=g(c^2)$ with $g(U)=U^4-32U^3+160U^2-256U+128$, put $B_P(u)=\#\{P<p\le2P:p^2\mid g(u)\}$ for $u\in(X^2,4X^2]$. The required even-and-odd input count is exactly $\sum_{u\text{ square}} B_P(u)$. At $P\asymp X^2$, the source-level large-prime theorem for a fixed irreducible quartic gives $\sum_u B_P(u)\ll P^{1-\gamma}$ for some $\gamma>0$. To ensure its hypothesis $p$ exceeds the input scale, first split $u$ modulo a sufficiently large fixed $b$ and apply it to each fixed irreducible quartic $g(bt+r)$ with $t=(u-r)/b$. The choice of $b$ makes $p$ exceed the entire $t$ range, and each $u$ has boundedly many $p$. This upper bound alone counts all $u$ before the restriction to squares and is not sufficient with a general small $\gamma$.

Let $\mathcal Q$ consist of the primes in $[Q,2Q]$ with $Q=P^a$ for a fixed $a>0$. Any square $u$ in the range gives $\sum_{\ell\in\mathcal Q}(u/\ell)=|\mathcal Q|-O_a(1)$, using that it has only boundedly many distinct prime divisors at least $Q$. Expanding the square of this sum gives
\[
 \sum_{u\text{ square}}B_P(u)
 \ll \frac{\sum_u B_P(u)}{|\mathcal Q|}
  +\frac1{|\mathcal Q|^2}\sum_{\substack{\ell_1,\ell_2\in\mathcal Q\\\ell_1\ne\ell_2}}
      \sum_u B_P(u)\left(\frac u{\ell_1\ell_2}\right).
\]
The off-diagonal is a signed sum for this upper bound. Taking $a>1/2-\gamma$ with a fixed margin makes the first term power-saving relative to $X\asymp P^{1/2}$. The needed second term is $O(P^{1/2-\delta})$ for some $\delta>0$. Existing unweighted quartic large-prime bounds do not furnish these quadratic-character correlations, whose character moduli can be comparable to $P^{1-2\gamma}$. The quadratic large sieve for squarefree character arguments cannot handle the square row one is trying to detect. This is a separate sufficient analytic formulation in terms of quartic lifts. [OpenAI, large-prime estimate, §11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/11-tail-proof.tex).

## Sharp limitation of generic pointwise square-root bounds

For each fixed $A>0$ the implication from a uniform $|A_m|\ll_A P^{1/2}$ for $1\le m\le P^A$ to $o(X)$ hits is false for abstract root data, even when there are exactly eight points at each split prime, in sign pairs, and the large-hit graph is a matching. This statement concerns what the bound alone implies and does not identify such data with the roots of $h$.

Take $X\asymp\sqrt P$. There are at least $\gg P/\log P$ split primes in the dyadic interval. Assign distinct primes to, for example, $\lfloor X/10\rfloor$ distinct odd $c$ in $(X,2X]$ and plant the pair $\pm c\bmod p^2$ at the assigned prime. Fill the remaining pairs independently between primes by choosing uniformly without replacement from the pairs of unit residues $\pm r\bmod p^2$, excluding residues whose least positive or sign-opposite representatives lie in $(0,2X]$ and excluding planted residues. For each frequency the contribution of the random data at one prime is real and uniformly bounded. Its unconditional mean before these exclusions is a multiple of the normalized Ramanujan sum over the unit residues of $\mathbb Z/p^2$. The mean is zero if $p\nmid m$, size $O(1/p)$ if $p\mid m$ and $p^2\nmid m$, and $O(1)$ if $p^2\mid m$. There are only $O_A(1)$ prime divisors $p>P$ of an integer $m\le P^A$. The exclusions change each mean by $O(X/P^2)$ and hence all means together by $O(X/(P\log P))$. Hoeffding's inequality for the independent prime-level contributions, followed by a union bound over $m\le P^A$, gives a simultaneous fluctuation $O_A(\sqrt{(P/\log P)\log P})=O_A(\sqrt P)$ with positive probability. The planted mass also contributes $O(\sqrt P)$ pointwise. This yields $\gg X$ matching incidences while every specified Weyl sum obeys a square-root estimate. It shows why the positive test needs either a pointwise gain over square-root scale or extra information about correlations or signs.

If one is supplied with an abstract first-digit data set already having that many distinct matching seeds and primes, one can retain all its mod-$p$ roots. In this variant randomize only the next digit independently across primes and plant digit zero at the designated roots. The same concentration works because the complete average over a next digit vanishes when $p\nmid m$, while at most $O_A(1)$ primes divide a given frequency. Forbidding unwanted small lifts changes the mean by at most $O(1/p)$ at each prime. This variant illustrates the role of control on actual Hensel digits even given first-digit information. It makes no claim that the actual first-digit data of $h$ contains a matching of positive density.

The small-frequency diagonal scale is also necessary at this level of abstraction. Let $N$ be eight times the number of split primes in the band and take odd $M\asymp N/X$ with the implied constant large enough. Let $A=8\lfloor N/(8M)\rfloor\asymp X$. Place $A$ representatives at each ideal grid point $j/M$, then perturb them to fractions of the allowed prime-square denominators, allocating sign pairs to the available primes. Use $A/2$ distinct primes for the sign pairs at zero and put their positive representatives at distinct odd integers in $(X,2X]$ divided by their prime squares. At every other grid point round to within $O(P^{-2})$ of the target, using distinct unit residues on each prime if several pairs share a target. There are fewer than $8M$ unassigned representatives, which can be filled arbitrarily in sign pairs outside the small-root region. The unperturbed $AM$ representatives have zero Fourier sum for $1\le m<M$. The perturbation contributes $O((AX+N)m/P^2)$ and the unassigned pairs at most $O(M)$. Thus all those frequencies have $A_m=o(X)$ at $P\asymp X^2$ while there are still $\gg X$ matching incidences. In particular very strong estimates for frequencies restricted to $H\ll P/(X\log P)$ need not overcome the diagonal obstruction.

## Structured polynomial charts

Let $F\in\mathbb Z[T]$ be fixed of degree less than eight, and consider hits where $p=F(c)+e$ with $|e|\le E$. For each integer $e$, the resultant $R_F(e)=\operatorname{Res}_T(h(T),F(T)+e)$ satisfies $p\mid R_F(e)$. If $F$ is nonconstant, $R_F(e)$ is a nonzero integer for every integer $e$ by irreducibility of $h$ and the degree restriction. For $E\le X^{O(1)}$ its magnitude is bounded by $X^{O_F(1)}$, so it has a bounded number of prime divisors near $P\asymp X^2$. For each $(e,p)$ there are at most $\deg F$ integer $c$. Thus $O_F(E+1)$ such incidences occur, already using only $p\mid h(c)$. If $F$ is constant, count the $O(E+1)$ possible primes and use the at-most-eight root classes in an interval shorter than $p$. Clearing a fixed denominator treats rational polynomials and integer residual $bp-F(c)$ the same way. More generally, a moving collection of at most $X^\lambda$ integer charts of uniformly bounded degrees less than eight and coefficient height $X^{O(1)}$ contributes $O(X^\lambda(E+1))$, since the resultant coefficient and prime-divisor bounds are uniform. This saves a power when $\lambda+\log(E+1)/\log X<1$ by a fixed margin. For a fixed quadratic chart of the form $F(c)=A c^2+B$, the elimination can be done with the irreducible quartic $g(U)=h(\sqrt U)$. Thus $|e|\ll X^{1/2}$ with sufficiently small constant (for fixed nonzero $A,B$) is even impossible for sufficiently large $P\asymp X^2$, as its nonzero degree-four elimination value then has magnitude below $p$. The charts exclude specific structured corridors. Ordinary rational approximation of $p/c^2$ does not place arbitrary hits in them at the indicated size and cardinality.

The earlier squarefree-kernel bounds exclude cofactors $h(c)/p^2$ in any family of $X^{1-\delta}$ integers, with loss $X^{o(1)}$, and the known cube bound excludes $p^3\mid h(c)$ in the central band with power saving. After those exclusions one can restrict to exponent exactly two and unrestricted cofactors of order $X^4$. Neither reduction supplies the missing average cancellation.

There are stronger specialized bounds on both sides of this chart. The real-and-prime-adic cut controls each individual real strip $|p-Ac^2-Bc-E|\ll X^{2\beta}$ uniformly in bounded moving coefficients when $\beta<1/2$. Covering the full central interval by such strips loses the saving. The cofactor gap argument instead constrains $h(c)/p^2$ near a rational square and uses different integral readouts. It allows a small exceptional count without assuming the prime hits a second seed. Neither condition follows merely from $p\asymp X^2$. [Quadratic charts and moving strips](abc_middle_quadratic_charts.md) · [Cofactor square gaps](abc_middle_cofactor_square_gap.md).

## The critical smooth-kernel threshold

The uniform all-height bound per oriented ideal from the kernel-height sieve yields a small improvement to the smooth-kernel exclusion. For every odd $D=\operatorname{sf}(h(c))$ there are at most $8^{\omega(D)}$ oriented ideals, since every prime divisor splits completely. For each fixed oriented ideal the choices of element squareclasses of a generator differ by a unit squareclass, a fixed finite set. The Beukers–Schlickewei argument bounds the number of integral $c$ per element squareclass by an absolute constant for $h$. Thus the total for any kernel is $O_h(8^{\omega(D)})$, independently of the input height. At $P\asymp X^2$ the kernel is $D\ll X^4$.

Take $y=C(\log X)^{4/3}$ for a fixed positive $C$ and restrict to kernels with all prime factors at most $y$. For $\sigma>0$ the weighted Rankin bound is
\[
 \ll_h (C_0X^4)^\sigma\prod_{\substack{p\le y\\p\equiv\pm1\ (32)}}(1+8p^{-\sigma})
\]
with fixed $C_0$. Set $q=3/C^{3/4}$ and $\sigma=1/4-\log(q)/\log y$, so $y^{1-\sigma}=3\log X$. The prime number theorem in the two fixed progressions and partial summation, uniformly for $\sigma$ near $1/4$, give
\[
 \log\prod_{p\le y,\ p\equiv\pm1\ (32)}(1+8p^{-\sigma})
 \le 8\sum_{p\le y,\ p\equiv\pm1\ (32)}p^{-\sigma}
  =(4+o(1))\frac{\log X}{\log y}.
\]
Here the prime density $1/8$ cancels the eight orientations. The logarithm of the full bound is at most
\[
 \log X+\bigl(4(1-\log q)+o(1)\bigr)\frac{\log X}{\log y}.
\]
In particular $C=1$ gives $X\exp(-(3(\log3-1)+o(1))\log X/\log\log X)=o(X)$. The same conclusion holds for $C<(3/e)^{4/3}$. Thus the exact logarithmic smoothness threshold is covered by a stretched-logarithmic saving even though the simpler bound $X^{4(1-1/A)+o(1)}$ supplies no density saving at $A=4/3$. This estimates a restricted kernel class and leaves kernels with larger prime factors uncontrolled.

## Literature boundary

The established distribution results for roots of quadratic congruences to varying prime moduli do not estimate the weighted sums above. Even the prime-modulus analogue for higher-degree polynomials is distinguished as conjectural in Kowalski–Soundararajan's Appendix A. Their CRT mixing theorem uses many moduli with several distinct prime factors and does not specialize to one varying prime square. Ngo's 2024 estimates treat quadratic roots and integer moduli in progressions. Baier's 2026 conditional improvements address an additive large sieve over all fractions with square denominators, with different critical frequency and no condition selecting this octic's roots. The required simultaneous least digit and Hensel digit event for the fixed octic remains outside those hypotheses. [Kowalski–Soundararajan](https://doi.org/10.1016/j.aim.2021.107776), [Ngo](https://doi.org/10.1112/blms.13108), [Baier](https://arxiv.org/abs/2609.21195).

## Finite reproduction

Run `python3 -B notes/codex/research/abc_middle_first_occurrence_check.py` from the repository root. The script computes $\theta^{p-1}$ in $(\mathbb Z/p^2\mathbb Z)[T]/(h(T))$, evaluates the algebraic Fermat quotient at all eight roots modulo $p$, and then checks the result independently against the Taylor lift and the norm-trace identity. It checks 520 lifted roots at 65 split primes through 4000. The calculations verify the two identities on a finite sample. The bounds and limitations above are separate arguments.

A separate scan over $2^{40}\le p<2^{40}+2^{34}$ has 77,433,074 eligible split primes. In that scan none of the quartic lifted residues $R^2\bmod p^2$ lies below $4p$, and the 310 mod-$p$ octic candidates with odd $2^{20}<c\le2^{21}$ have no lift to a hit at $p^2$. A uniform residue model predicts only about $0.00112$ quartic candidates below $4p$ and $2.8\cdot10^{-10}$ octic lifts conditionally on the first digits. Thus these zeros test the implementation and the scale of the problem while contributing little evidence about asymptotic dependence. [Central prime census](abc_middle_prime_census.md)
