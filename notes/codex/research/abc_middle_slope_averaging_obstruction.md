# What uniform bounds over all real slope strips leave open

Take $h(c)=c^8-32c^6+160c^4-256c^2+128$, odd $X<c\le2X$ and $X^2\le p\le2X^2$. The quadratic chart theorem gives a power saving for every prescribed strip $|p-F(c)|\le X^{1-\epsilon}$ when $F$ has the indicated quadratic shape. Its constants are uniform even over a moving real centre. The following construction tests whether covering, averaging or a sharper uniform estimate of that kind could force a saving for the whole prime band. It uses actual split primes. The selected integers are not asserted to be roots of the fixed $h$ at those primes. [Actual fixed-octic estimates](abc_middle_quadratic_charts.md)

**A matching consistent with much stronger simultaneous strips.** For each sufficiently large dyadic $X$ one can match $\gg X$ distinct odd integers in $(X,2X]$ to distinct primes $p\in[X^2,2X^2]$, $p\equiv\pm1\pmod {32}$, such that every set
$$
     |p-F(c)|\le X
$$
contains at most $O_d(\log X)$ matched pairs, simultaneously for *all* real polynomials $F$ of any prescribed fixed degree $d$. No restriction on the magnitudes of their coefficients or on their variation between shells is needed. The construction may be chosen so that for any specified countable list of fixed real polynomials, each corresponding strip of width $X\exp(-C\sqrt{\log X\log\log X})$, for every fixed $C>0$, eventually contains no matched pair.

For the proof draw one prime independently and uniformly from this split band for each of the odd inputs. The prime number theorem for the two fixed progressions gives $\asymp X^2/\log X$ choices. For a fixed $F$ the probability for a given input is $O((2X+1)\log X/X^2)$ even using only the number of integers in its permitted interval. Thus the mean number of hits in the strip is $O(\log X)$. For a sum of independent Bernoulli variables of mean $\mu$, the tail at $K\ge\mu$ is at most $(e\mu/K)^K$, by its exponential moment. To obtain uniformity, consider the parameter vector of the $d+1$ real coefficients of $F$. For every candidate pair the two boundary cases give affine hyperplanes in this parameter space. There are $O(X^3)$ such hyperplanes; by the hyperplane arrangement bound, even counting lower-dimensional faces, there are $O_d(X^{3(d+1)})$ distinct incidences with the finite candidate set. The arrangement bound follows by induction on dimension and the number of inserted hyperplanes, applying the lower-dimensional bound on the new hyperplane. A union bound with $K=C_d\log X$ makes the probability of any failed strip $O_d(X^{-2})$.

The expected number of same-prime pairs is $O(\log X)$, so deleting every edge incident to a repeated prime still leaves $\gg X$ pairs with probability tending to one. Along dyadic shells both the failure probabilities for the strip bounds and those for losing one tenth of the pairs are summable. For each fixed polynomial the mean in the narrower strip is $O(\log X\exp(-C\sqrt{\log X\log\log X})+\log X/X)$; this too is summable along dyadic shells. Borel–Cantelli and a countable intersection (including every integer $d$ and positive rational $C$) give the simultaneous assertion.

**A genuine moving polynomial with the same splitting field.** Each finite matching in this construction is realized by a single monic even octic $h_U(T)=U^8h(T/U)$. At every assigned prime choose any one of the true unit roots $r_p$ of $h$ modulo $p^2$. The Chinese remainder theorem supplies positive $U$ with $U\equiv c/r_p\pmod{p^2}$ for every pair. It may also be taken congruent to $1$ modulo any fixed integer coprime to this band; this preserves every stipulated fixed finite collection of local tests for the original polynomial. Then $p^2\mid h_U(c)$ on the entire matching. The root field, Galois action on roots and sign pairing agree with those of $h$; at every prime not dividing $U$ all root counts at every depth are identical. There is also a monic irreducible translate $h(T+A)$ of exactly the same discriminant and with the same root counts at *all* moduli: take $A\equiv r_p-c\pmod{p^2}$ for each pair. The translate has its reflection symmetry about $-A$.

The scale of these polynomial coefficients is essential. The plain CRT choice can have $\log U=O(X\log X)$ for fixed extra modulus. Neither version supplies a counterexample for the one fixed polynomial $h$, whose values satisfy $|h(c)|\ll X^8$ in every shell. What the model excludes is an argument deducing a global saving merely from matching, prime splitting and even very strong uniform per-strip population bounds. A proof for $h$ must retain an arithmetic restriction relating different first occurrences, or a more restrictive global fact about which parts of the ratio axis are admissible.

**A distinct conditional criterion.** A bound on ordinary divisors, without their squares, would already imply the desired saving in a single fixed central band. Ford and Qian prove the order of the number of $n\le X$ for which $F(n)$ has any divisor in $(y,2y]$ for an irreducible polynomial and $y\le X^{1-\delta}$. Immediately after Corollary 2 they suggest that the same asymptotic order may extend up to $X^{\deg F-\delta}$. Applied at $y\asymp X^2$, its upper estimate would give $O(X(\log X)^{-E}(\log\log X)^{-3/2})$, $E=1-(1+\log\log2)/\log2>0$, for all central first occurrences of $h$, even using only $p\mid h(c)$. This exponent range is conjectural in that source. It is a different sufficient route from controlling the Hensel digits of roots at prime-square moduli. [Ford–Qian, Theorem 1 and discussion after Corollary 2](https://arxiv.org/pdf/1910.02832) · [Hensel-digit criterion](abc_middle_first_occurrence_audit.md)

## A cross-prime repulsion bound for the fixed octic

Now impose the two actual Hensel divisibilities. For distinct positive seeds and distinct primes satisfying
$$
 X<c,d\le 2X,\qquad X^2\le p,q\le 2X^2,\qquad
 p^2\mid h(c),\quad q^2\mid h(d),
$$
write $Y=c^2-8$, $Z=d^2-8$. For fixed $C>0$, $s\ge0$, call the ordered pair close when
$$
 |q-p|\le C X^{1+s},\qquad |Yq-Zp|\le C X^{1+s}.
$$
The second quantity equals $pq$ times the distance between the two centred ratios $Y/p$ and $Z/q$. The number of close ordered pairs in this shell is
$$
   O_{C,s,\epsilon}\bigl(X^{1/4+9s+\epsilon}\bigr).
$$
This saves a power over $X$ for $s<1/12$. At $s=0$ only finitely many close ordered pairs exist over all shells, with no effective upper bound for the last shell claimed. Fixed positive implicit constants in either central size range do not change these conclusions.

**Two integer parameters.** Put $a=q-p$, $k=Yq-Zp$, $z=Y-Z$, $g(u)=u^4-224u^2-1792u-3968$ and $G_a(T)=a^4g(T/a)$. Then $g(Y)=h(c)$ and $k=aY+zp=aZ+zq$. Taylor expansion at $k$ gives
$$
 G_a(k)-zp G'_a(k)\equiv0\pmod {p^2},\qquad
 G_a(k)-zq G'_a(k)\equiv0\pmod {q^2}.
$$
Consequently
$$
 n=\frac{G_a(k)}{pq},\qquad
 v=\frac{(p+q)n-zG'_a(k)}{pq}
$$
are integers. Indeed $qn\equiv zG'_a(k)\bmod p$ and $pn\equiv zG'_a(k)\bmod q$. The first integer is nonzero: a rational root of $g$ would give a proper rational quadratic factor of $h$. From $zp=k-aY$ we have $z=O_C(X^{1+s})$, hence $w=d-c=O_C(X^s)$. The homogeneous degree bounds for $G_a(k),G'_a(k)$ give $|n|,|v|\ll_C X^{4s}$.

**Elimination for each $(w,n,v)$.** Regard $c$ as a variable, $d=c+w$, and write $u=k/a$, $D=(u-Y)(u-Z)$. On a close pair $azg(u)D\ne0$. Indeed $p=a(u-Y)/z$ and $q=a(u-Z)/z$. Their product and sum give
$$
 a^2=\frac{nD}{z^2g(u)},\qquad
 n z\big[(2u-Y-Z)g(u)-Dg'(u)\big]=v a Dg(u).
$$
Squaring the second equality gives a polynomial $A(c,u)$ vanishing at every pair:
$$
 A=nz^4\big[(2u-Y-Z)g(u)-Dg'(u)\big]^2-v^2D^3g(u).
$$
At $u=Y$ its specialization is $nz^6g(Y)^2$, a nonzero polynomial in $c$ for $w\ne0$, $n\ne0$. A second polynomial vanishing at every pair is
$$
 B(c,u,P)=z^4P^2g(u)-n(u-Y)^3(u-Z),\qquad P=p.
$$
The resultant $F(c,P)=\operatorname{Res}_u(A,B)$ is nonzero. Over $\overline{\mathbb Q(c)}$, any root of the nonzero $A$ is independent of the indeterminate $P$. To be a root of $B$ as a polynomial in $P$, it would need both $g(u)=0$ and $u=Y$ or $Z$. Neither $g(Y)$ nor $g(Z)$ vanishes identically. If $A$ is constant in $u$ the conclusion also follows directly. Both degrees and the number of irreducible components of $F=0$ are bounded absolutely, independent of $(w,n,v)$. At the observed specialized point the two polynomials have a common finite root, so $F(c,p)=0$ there. This explicit resultant avoids a generic-fibre or exceptional-component assumption.

**Uniform curve count.** Split $F$ into geometrically irreducible plane curves. A component not defined over $\mathbb Q$ has only $O(1)$ rational points by Bézout with a different conjugate. For a rationally defined component of degree $e\ge8$, the coefficient-uniform Bombieri–Pila integral point theorem in the square box of side $O(X^2)$ gives $O_\epsilon(X^{2/e+\epsilon})=O_\epsilon(X^{1/4+\epsilon})$. The range of degrees is bounded. [Bombieri–Pila, *The number of integral points on arcs and ovals*](https://doi.org/10.1215/S0012-7094-89-05915-2)

For $e\le7$, use the primitive defining polynomial $f(c,P)$. The line $P=0$ has no observation. Otherwise $f(c,0)$ is a nonzero polynomial of degree less than eight, coprime to the irreducible octic $h$. Each observed prime $p$ divides the nonzero integer $\operatorname{Res}_c(f(c,0),h(c))$. This integer has polynomial size in $X$, uniformly: unless there are at most $e^2$ projected observations already, the evaluations of all monomials of degree at most $e$ have a one-dimensional rational kernel by Bézout; minors then give primitive coefficients of size $X^{O_e(1)}$. There are $O(1)$ prime factors in the central band. Each such prime admits at most eight choices for $c$ since $p>2X$ and $h$ has degree eight. These arguments also cover a vertical or horizontal component. Thus each parameter triple costs $O_\epsilon(X^{1/4+\epsilon})$ possible pairs $(c,p)$. For fixed $(c,p,w)$, $d$ is already determined, and $h(d)$ has $O(1)$ prime factors of size $\asymp X^2$ by its polynomial size. The $O(X^{9s})$ parameter triples give the stated bound. When $s=0$ all three integer parameters range over a *fixed finite set*. The fixed-curve finiteness lemma applied to each $F(c,p)=0$ gives the stronger eventual exclusion. This last step uses Siegel's theorem on integral points. [Fixed-curve lemma and proof](abc_middle_cyclotomic_geometry.md)

**What it detects.** Both square divisibilities enter the second integer parameter. This bound controls neighbouring hits in the prime and ratio coordinates simultaneously. It does not exclude an isolated first occurrence. In fact the random matching from the first section can obey an even larger separation: for every fixed $0\le s<1$, the expected number of pairs satisfying both closeness inequalities is $O_C(X^{-1+s}\log X)$. There are $O_C(X^{1+s})$ possible input pairs by the bound on $d-c$. Once $p$ is chosen, the determinant inequality puts $q$ into an interval of length $O_C(X^{-1+s})$, containing at most one integer for large $X$. Uniform prime selection gives probability $O(\log X/X^2)$. Along dyadic shells this expectation is summable. Thus a positive-density matching can avoid all such pairs eventually, even while the fixed-octic congruences yield a genuine two-prime restriction.

The companion script replays both Taylor congruences, integrality, and the two elimination identities on 1,920 ordered pairs of genuine prime-square roots at six distinct split primes. The examples test the identities independently of the size restrictions. [Exact cross-prime verifier](abc_middle_cross_prime_check.py)

The exclusions $c\ne d$, $p\ne q$ discard only finitely many distinct central pairs even if closeness is dropped. For the same seed and different primes, $h(c)/(pq)^2$ is a bounded nonzero integer. Each fixed value gives a genus-three hyperelliptic curve $h(c)=m y^2$ since $h$ is separable of degree eight, so Siegel gives finitely many integral seeds. For two distinct positive seeds and the same prime, $p\asymp X^2$ and both are square-divisible; the companion cubic congruences give a nonzero multiple of $p^2$ of size $O(X^3)$, impossible for large $X$. [Companion separation](abc_hensel_companion_separation.md)

One may state the same two-prime bound for the uncentred ratios $c^2/p,d^2/q$: the two numerator determinants differ by $8(q-p)$, already covered by the first size bound. More generally, replacing both shifts by any fixed common real shift only changes the constant in the inequality.
