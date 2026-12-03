# Squarefree layers on the consecutive-seed line and the dyadic sine bound

Research note, 2 December 2026. The baseline is `origin/codex/abc-research`
at `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`, 30 commits ahead of
public main `2e3c38af48d25046bf8345ba68e968b8df77b313`. The density
orders seeds by $1\le t\le X$ at depth three. The sine estimate fixes a
seed and lets the depth increase. Equivalently the density in the first question
is relative to odd $c=2t+1$.

* The natural density of $W_3=1$ on the consecutive-seed line is 0.9208429375906268
  to sixteen decimal places using the external
  squarefree-quartic theorem. Its manuscript already gives a general
  simultaneous-values corollary. This note checks the specialization,
  exact local factors and numerical enclosure.
* The stronger power saving in the quartic large-prime estimate also
  permits an untruncated mean of $\log W_3$ on this line.
* Chudnovsky’s Corollary 12.3 applies to every seed in v5 §2. Accepting
  that external result gives $\limsup F_n/(n\log 2)\le3$. The elementary
  deduction has a locally compiled Lean proof. The exponent theorem
  itself is a recent preprint with published kernel evidence.

## From the orbit to two polynomials

For $c=2t+1$ the seed $(t,t+1,c)$ is primitive and its summands have
opposite parity. Equations (2.2), (2.3) and (2.7) of v5 give
$d_0=-1,\ d_1=c^2-2=f(c),\ d_2=c^4-2(c^2-2)^2=-g(c)$, with
$g(x)=x^4-8x^2+8=(x^2-4)^2-8$. Both $f(c),g(c)>0$ for $c\ge3$.
Consequently $W_3=1$ iff each is squarefree, allowing 1 as squarefree.
They are odd. Modulo $f(c)$, $g(c)\equiv-4$, so their gcd is one.
Squarefreeness of the degree-six product is equivalent here. Applying
the irreducible degree-six theorem to that product would fail both its
irreducibility and its required exponent. [Orbit definitions, frozen v5](../../../paper/main-v5.tex)

### Root fields, reduction and lifting

Write $m=2^j,\ k=4m,\ j\ge1$. Up to sign the polynomial for $d_j$
is $x^mT_m(1/x)$ by (2.5). Its degree is $m$, since
$T_m(0)=(-1)^{m/2}$. Its $m$ roots are

$$
       \frac{2}{\zeta^a+\zeta^{-a}},\qquad
       \zeta=\exp(2\pi i/k),\qquad a\text{ odd modulo }k,\quad a\sim-a .
$$

Indeed $T_m(\cos(2\pi a/k))=0$. The denominator cannot vanish for
$k\ge8$. Equal traces give the same pair of solutions of
$U^2-(\zeta^a+\zeta^{-a})U+1=0$. Each root generates
$\mathbb Q(\zeta+\zeta^{-1})$ since one recovers the primitive trace
by taking the reciprocal and multiplying by 2. This field is Galois,
of degree $\varphi(k)/2=m$, with group $(\mathbb Z/k)^\times/\{\pm1\}$.
It contains every root. This proves irreducibility and determines the
entire splitting field, preserved by the invertible rational change
$x=2t+1$. In particular $f$ has field $\mathbb Q(\sqrt2)$, and $g$
has the cyclic quartic field $\mathbb Q(\zeta_{16})^+$ with roots
$\pm\sqrt{4+2\sqrt2},\ \pm\sqrt{4-2\sqrt2}$. The fields are nested.
The disjointness used in the sieve is disjointness of root sets.

For odd $p$, replace $\zeta$ by an element of exact order $k$ in
$\overline{\mathbb F}_p$. The identity
$T_m((U+U^{-1})/2)=(U^m+U^{-m})/2$ still holds. The trace argument
again gives $m$ distinct roots with nonzero denominators. Frobenius
fixes the trace of a primitive $U$ iff $U^p=U^{\pm1}$, equivalently
$p\equiv\pm1\bmod k$. Thus there are either $m$ simple roots or none.
Equal roots of different layers would give equal traces and hence equal
orders. For $f,g$ one can also check
$\operatorname{disc}(f)=8$, $\operatorname{disc}(g)=2^{17}$,
$\operatorname{Res}(f,g)=16$.
The derivative $g'(x)=4x(x^2-4)$ has no common root with $g$ at an
odd prime since $g(0)=8$ and $g(\pm2)=-8$.

The substitution $2t+1$ permutes residues modulo $p^h$ for odd $p$.
At each simple root $a\bmod p^h$, Taylor expansion at $a+up^h$
gives exactly one choice of $u\bmod p$ lifting that root to $p^{h+1}$.
The root counts below hold at every $h\ge1$. At 2 the odd-input values
are both odd. The local factor there is 1.

| $p\bmod16$ | $f$ roots | $g$ roots | Joint surviving fraction mod $p^2$ |
|---|---:|---:|---:|
| $1,15$ | 2 | 4 | $1-6/p^2$ |
| $7,9$ | 2 | 0 | $1-2/p^2$ |
| $3,5,11,13$ | 0 | 0 | $1$ |

As a further admissibility check, $c=1$ gives $f=-1,\ g=1$, attainable
at $t\equiv0\bmod p^2$. Write $r_p$ for the total number of forbidden
classes and set $r_2=0$.

## Removing the finite sieve

Set $F(t)=f(2t+1),\ G(t)=g(2t+1)$. For $H=F,G$ let $A_H$ be the
squarefree-value set and $A_H(Y)$ the set passing the square tests
for $p\le Y$. The latter is periodic. Write $D_H(Y)$ for its density,
the product of its local surviving fractions. The quadratic and quartic
squarefree theorems give $d(A_H)=D_H=\lim_{Y\to\infty}D_H(Y)$,
including the predicted constants. For the quadratic one can check
the necessary tail from scratch. For $t\le X$, $p^2\mid F(t)$ forces
$p\le2X+1$. The number with such a $p>Y$ is at most
$2X\sum_{p>Y}p^{-2}+2\pi(2X+1)$. Divide by $X$ and take the limits
first in $X$, then in $Y$. [Estermann 1931](https://eudml.org/doc/159528) ·
[Ricci 1933](https://doi.org/10.1007/BF03017586) ·
[Friedlander–Iwaniec on quadratic polynomials](https://doi.org/10.1017/S0013091508000989)

Since $A_H\subseteq A_H(Y)$, their difference has density
$D_H(Y)-D_H$. Let $B=A_F\cap A_G$ and $B(Y)=A_F(Y)\cap A_G(Y)$.
Then

$$
  B(Y)\setminus B\ \subseteq\
  (A_F(Y)\setminus A_F)\ \cup\ (A_G(Y)\setminus A_G).
$$

The Chinese remainder theorem gives $d(B(Y))=D(Y)=
\prod_{p\le Y}(1-r_p/p^2)$. The upper and lower natural densities of
$B$ lie between $D(Y)-\sum_{H=F,G}(D_H(Y)-D_H)$ and $D(Y)$.
Letting $Y\to\infty$ gives

$$
 \#\{1\le t\le X:W_3(t)=1\}=DX+o(X),\qquad D=\prod_p(1-r_p/p^2)>0.
$$

Here $r_p<p^2$ and $\sum_p r_p/p^2<\infty$. Multiplying the individual
densities would introduce a spurious $8/p^4$ at every
$p\equiv\pm1\bmod16$. Subtracting the full density from the truncated density separately for
each polynomial bounds the missed inputs **passing the small-prime
sieve**. It is sufficient for this proof. An estimate covering all
inputs with a large square, including ones already excluded, requires
a further argument. For example at $p=17$ the joint fraction is $283/289$,
whereas multiplying the two fractions gives $287\cdot285/289^2$. Up to
$10^6$, the product of the separate finite densities is about 0.92094305.

### Source status and priority

At OpenAI/math commit `3344da59991ed94f9ba711217b29c1d760badfa6`,
the comparator target `OAI.QuarticPowerFree.allDegrees` gives the
Euler-product asymptotic for one integer polynomial irreducible over
$\mathbb Q$, of degree $d\ge4$, at $k=d-2$, assuming local admissibility.
It counts positive integer arguments and allows negative values.
I inspected the definitions, solution and challenge configuration.
The comparator's statement template ends in `sorry`. Its proof is in
`OAI/NumberTheory/PowerFree/Main.lean`. A public independent run records
kernel acceptance. Its listed Git blob hashes for the statement and
configuration match this checkout of OpenAI/math, respectively
`515e91fe8f60e8b63c74de87a313b34b12054061` and
`84b9f8c3fc3318671f528228d592038f77484e90`. I did not rebuild that
external dependency tree.
The September 24 manuscript **already states the general joint result**
in Corollary 1.3, for fixed families of separable polynomials whose
irreducible factors have degree at most $k+2$, using the local union of
bad classes. Our density is a direct instance at $k=2$. The proof above
also obtains it from the narrower formal endpoint. The project-specific
evaluation carries no established priority claim. [Scope note](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/020.md) ·
[Comparator statement](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/PowerFreeValues.lean) ·
[Solution and quantitative quartic tail](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/NumberTheory/PowerFree/Main.lean) ·
[Corollary 1.3 and Proposition 1.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/01-introduction.tex) ·
[Independent comparator log](https://github.com/mathcommunity/oai-math-revised/blob/main/checks/comparator-2026-10-26/logs/PowerFreeValues.log) ·
[Checked blob hashes](https://github.com/mathcommunity/oai-math-revised/blob/main/checks/comparator-2026-10-26/results.tsv)

### Numerical enclosure

For $P\ge16$ the relative loss $1-D/D(P)$ is at most
$\sum_{p>P}r_p/p^2\le6/P$, by the product union bound and an integral
over all integers. For $16\mid P$ each following block of 16 integers has
total residue-class weight 16. Bounding by all integers with those weights
and integrating after the first block gives

$$
  1-D/D(P)\le16\sum_{i\ge0}(P+1+16i)^{-2}
       \le 16/(P+1)^2+1/(P+1).
$$

This is a truncation bound for the constant. An error bound for the seed
count at finite $X$ concerns a different limit.

| $P$ | Finite product, outward interval | Infinite product, outward interval |
|---:|---|---|
| $10^7$ | [0.92084294838209026, 0.92084294838209028] | [0.92084285629765730, 0.92084294838209028] |
| $10^8$ | [0.92084293854130358, 0.92084293854130359] | [0.92084292933287281, 0.92084293854130359] |

Each multiplication was rounded down and up in integer units of
$10^{-24}$, followed by rational bounds for the infinite tail. The
second run sieved 5,761,455 primes, 2,880,376 with a nontrivial factor.
For $1\le t\le100000$, both values were squarefree for 92,104 seeds
(0.92104), only $F$ for 2,100, only $G$ for 5,672, and neither for 124.
The checker reconstructs the two inputs and certifies each prime
factor by trial division or a recursive Lucas certificate. It checks
the signed recursion and gcd up to $t=500$,
enumerates roots and Hensel lifts up to $p=251$, and exhausts all
$t\bmod p^2$ for $p\le97$. For $p=7,17,31$ together it checks an
entire period of 13,608,721 seeds directly. Of the 12,702,455 passing
the three local square tests, 106,408 have $31^2\mid d_3$.

### Independent high-precision evaluation

There is a fast check on the fifth decimal and on the residue classes.
The four even characters modulo 16 are $\chi^j$ for $j=0,1,2,3$,
where $\chi(3)=i$. The quotient by $\{\pm1\}$ is cyclic of order four.
In cyclic order the root counts are $(6,0,2,0)$. Their finite Fourier
expansion is $r_p=\sum_{j=0}^3 b_j\chi(p)^j$ for odd $p$, where
$(b_0,b_1,b_2,b_3)=(2,1,2,1)$. Set $z=p^{-2}$ and
$B_p=\prod_j(1-\chi(p)^j z)^{b_j}$. The Euler products at 2 give

$$
 D=A^{-1}\prod_{p>2}\frac{1-r_p z}{B_p},\qquad
 A=L(2,\chi^0)^2 L(2,\chi^2)^2 |L(2,\chi)|^2
   =\frac{5\pi^{12}}{4194304}.
$$

To verify the constant, the odd principal sum is $\pi^2/8$. The real
character $\chi^2$ has conductor 8 and $\chi$ has conductor 16. For
either nonprincipal character $\psi$ at conductor $q$ put
$S=\sum_{a=1}^q\overline{\psi(a)}B_2(a/q)$ with $B_2(x)=x^2-x+1/6$.
The Fourier series of $B_2$ and the finite Gauss sum give
$|L(2,\psi)|^2=\pi^4 |S|^2/q$. Indeed the finite Fourier transform
of $\overline\psi$ at odd $n$ is $\psi(n)$ times its value at 1 by
permutation; at even $n$ it vanishes by pairing $a$ with $a+q/2$.
Parseval gives magnitude $\sqrt q$ at 1. Evenness makes the cosine
sum agree with the exponential sum. Direct rational summation gives
$S=1/4$ for conductor 8 and $S=(3-i)/8$ for conductor 16. Thus the
squared magnitudes are $\pi^4/128$ and $5\pi^4/512$, respectively.
[NIST DLMF, Bernoulli Fourier series](https://dlmf.nist.gov/24.8.E1)

The three possible $B_p$ are $(1-z)^6$ on $\pm1$,
$(1-z)^4(1+z)^2$ on $\pm7$, and $(1-z^2)^2(1+z^2)$ otherwise.
All are positive. The linear log terms cancel by the Fourier expansion.
For $p>P\ge16$ the absolute log of the remaining factor is bounded by
$$
   \frac{r_p^2z^2}{2(1-r_p z)}+\frac{6z^2}{2(1-z)}
      \le30p^{-4}.
$$
The logarithmic tail is therefore at most $b=10/P^3$. The tail factor
lies in $[1-b,1/(1-b)]$. The script computes rational outward bounds
using these factors, integer fixed-point arithmetic, and consecutive
alternating partial sums in Machin's formula for $\pi$.
An independent evaluation at $P=10^6$ gives

$$
  \boxed{0.9208429375906268149\ \le D\ \le 0.9208429375906268334}.
$$

The coarser direct product is retained so that the original numerical
claim can be checked without Dirichlet characters.

## Overlap with Phase 9 and the research branch

Companion v2 §6 already gives the indices $k=2^{j+2}$, simple
projective roots, inversion fibers, disjointness, Hensel lifts and the
condition $k\mid p\pm1$. The line $a/b=t/(t+1)$ misses projective
slope 1 modulo $p$, explaining the disappearance of the $k=4$ layer
$a-b=-1$. Its $k=8,16$ counts specialize as above. Companion (6.20)
gives each projective root weight $1/[p^{h-1}(p+1)]$ for a primitive
pair in the box. On this line one affine class has weight $1/p^h$.
Companion (6.13) averages a truncated logarithmic defect. Its limits
are in the order $H$, then $K$, then $P$ tending to infinity. Equation
(6.22) identifies the missing weighted tail for the untruncated box.
Our $D$ measures the single event $W_3=1$ over every prime on a
particular line. The project's Lean kernel covers the Cayley inverse
fibers, cross-index disjointness, split order divisibility and a
lifting identity. Its README identifies the remaining local-field,
root-count and Hensel interfaces. [Companion v2](../../../paper/chebyshev-companion.tex) ·
[Phase 9 ledger](../../../STATUS.md) · [Local Lean inventory](../../../formal/README.md)

The latest Padé and CM notes force large repeated factors of $A^4+B^4$
on images giving eighth-power triples. The exact-multiplicity note counts
distinct outputs arising from binary quartic values. Another branch note
gives a positive proportion in two-variable boxes for several power
triples. The dyadic $10^{12}$ prime census concerns an elliptic packet
$w_n$ at multiples of $(-8,16)$. Each uses a different family or
counting measure. None supplies the univariate octic tail below.
[Research index](README.md) · [Dyadic Padé](abc_dyadic_pade_power_transfer.md) ·
[CM construction](abc_eighth_cm_division_transfer.md) ·
[Exact multiplicities](abc_eighth_exact_multiplicity.md) ·
[Binary squarefree result](abc_squarefree_sextic_density.md) ·
[Elliptic packet](abc_dyadic_initial_depth_scan.md)

## Further conclusions on the line

**The untruncated logarithmic mean.** With the same $r_p$ as above,
the stronger quantitative quartic input gives

$$
 \lim_{X\to\infty}\frac1X\sum_{t\le X}\log W_3(t)
     = \sum_p \frac{r_p\log p}{p(p-1)} .
$$

Here is a proof with the order of limits explicit. For $H=F$ or $G$,
write $\ell_p(H(t))=(v_p(H(t))-1)_+\log p$. Since $1\le H(t)\ll X^4$
on the interval, the entire defect on one input is $O(\log(2X))$.
Hold an integer $M\ge2$ fixed.

1. For $Y<p\le X/M$, count all $p^h\mid H(t)$ with $h\ge2$.
   There are at most four classes modulo $p^h$, and
   $h\le O(\log(2X)/\log p)$. The contribution divided by $X$ is
   $$
      \ll \sum_{p>Y}\frac{\log p}{p(p-1)}
          +\frac{\log(2X)}{X}\pi(X/M).
   $$
   In the limit superior this is $O(\sum_{p>Y}\log p/[p(p-1)]+1/M)$
   with absolute implied constant. For the finitely many $p\le Y$ the
   same count bounds the omitted $h>K$ tail by
   $O(\sum_{p\le Y}\log p\sum_{h>K}p^{-h})+o_Y(1)$.
2. For the quartic and $p>X/M$, split $t=Mu+b$ into $M$ progressions
   ($0\le b<M$). For each fixed $M,b$, divide $G(Mu+b)$ by its
   positive integer content. The result is primitive, irreducible,
   quartic and positive-leading. Eventually $p>X/M$ is prime to every
   such content. On a dyadic block $N<u\le2N$ up to $u\le X/M$ one
   has $p>N$ when $N\le X/M$. The external theorem
   `quartic_dyadic_tail` bounds the count for this polynomial by
   $O_{M,b}(N^{997/1000})$; its type requires no local admissibility
   here. Sum over $N=1,2,4,\ldots$ up to $X/M$, including the final
   partial block in a full block. The bounded initial $u$ cost $O_M(1)$.
   Over all classes the count is $O_M(X^{997/1000})$. Multiplication
   by $O(\log(2X))$ still gives $o_M(X)$. Holding $M$ fixed when using
   the external theorem is essential.
3. For the quadratic and $p>X/M$, write $(2t+1)^2-a p^2=2$.
   The positive integer $a$ is at most $9M^2$ for $X\ge1$.
   For each fixed $a$ there are $O_a(\log(2X))$ positive integral
   pairs $(x,y)$ with $x^2-a y^2=2,\ x\le2X+1$.
   For a proof, order $\alpha=x+y\sqrt a$ increasingly. For any two
   distinct solutions, $u=\alpha_2/\alpha_1>1$ satisfies
   $u-u^{-1}=\sqrt a\,(x_1y_2-x_2y_1)\ge\sqrt a$. This follows using
   $(x-y\sqrt a)=2/\alpha$; proportional distinct positive solutions
   of the same nonzero norm are impossible. Hence the $\alpha$'s grow
   at least geometrically and are bounded by $2(2X+1)$. This includes
   square $a$. Summing over $a$ and weighting by $O(\log(2X))$ costs
   $o_M(X)$.

At fixed $Y,K$, Hensel and ordinary congruence counting give mean
$\sum_{p\le Y} r_p\log p\sum_{h=2}^K p^{-h}$. Take $X\to\infty$
first. Then let $K$, $Y$, and $M$ increase in the preceding bounds.
The geometric sum is $1/[p(p-1)]$. This proves the claim. It uses the
published quantitative quartic tail, beyond the comparator headline
about squarefree density. The computed partial sum to $10^8$ is
0.2345203838 and the actual sample mean at $X=100000$ is 0.23410898.
No estimate uniform in the slope of a general primitive pair was used.
[Quantitative theorem in the external proof](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/NumberTheory/PowerFree/Main.lean#L20-L24) · [Exact dyadic count](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/NumberTheory/PowerFree/Sieve.lean#L799-L802)

**Prescribing the entire value at depth three.** In fact each fixed
positive integer $w$ has a natural density of occurrence,

$$
 d(W_3=w)=D\prod_{p^e\parallel w}
               \frac{r_p(p-1)}{p^e(p^2-r_p)} .
$$

For $p^e\parallel w$, one requires exact valuation $e+1$ in one of the
two layers. Their disjoint simple root sets give local probability
$r_p(p-1)/p^{e+2}$ by counting lifts one level further. Replace the
ordinary squarefree factor by this probability at each $p\mid w$.
For $Y$ exceeding all such $p$, the truncated count differs from the
desired event only when some $p>Y$ divides $W_3$. On those seeds
$\log W_3\ge\log Y$. The bounded mean just proved gives upper
density $O(1/\log Y)$ for the discrepancy. Finite CRT and then
$Y\to\infty$ give the formula, including zero for an inadmissible
prime. For example $d(W_3=7)=12D/329$ and $d(W_3=49)=12D/2303$.
A separate factorization of the first 2,000 products with SymPy gave
1,844, 66 and 11 occurrences for $w=1,7,49$ respectively. This extends
the theoretical conclusion at the same depth while keeping the
univariate quartic as the highest-degree input.

**Other fixed gaps.** Let $b=t+h,\ a=t$ for a fixed positive odd
$h$ and condition on $(t,h)=1$ for primitivity. Now $c=2t+h,\ d_0=-h$,
$d_1=c^2-2h^2$ and $-d_2=c^4-8h^2c^2+8h^4$. If $h$ has a square
divisor, $W_3=1$ is impossible. For squarefree $h$ the conditional
density among primitive seeds is
$\prod_{p\nmid 2h}(1-r_p/p^2)$. Among all positive $t$, the density
of primitive seeds having $W_3=1$ is this product times $\varphi(h)/h$.
Indeed multiplication by $h$ and the change from $t$ to $c/h$ are
invertible at $p\nmid2h$. At $p\mid h$ a primitive seed has
$p\nmid c$ and both variable factors are units. All signs are allowed.
The quadratic and quartic polynomials are fixed irreducibles by the
same rational affine change and nonzero scalar. Their marginal local
admissibility at $p\mid h$ follows by taking $t=1$, and elsewhere by
the root counts. Imposing the finite primitivity conditions preserves
the missed-set bound. For $h=7$ the relative density is $49D/47$.
The point $t=1$ gives $(1,8,9)$ and has no asymptotic weight in this
ordering.

**The next step really can fail with positive density.** The monic
polynomial for $-d_3$ is
$h(x)=x^8-32x^6+160x^4-256x^2+128$. At $p=31$ the octic has eight
simple root classes mod $31^2$, all disjoint from the six classes of
$F,G$. Impose one of these eight classes along with $W_3=1$. The same
finite-sieve comparison for $F,G$ works with any fixed additional
congruence: restricting to it can only shrink the missed set.
The density of $\{W_3=1,\ 31^2\mid d_3\}$ is therefore exactly

$$
      D\,\frac{8}{31^2-6}>0.00771386 .
$$

Thus at least this lower density of seeds first acquire a repeated
factor at the fourth transfer. The existence of the full $W_4=1$
density is unnecessary for that assertion. An example is $t=54$:
$d_1=11879,\ d_2=-141063121$ are squarefree and
$d_3=-19871981795619361$ has $v_{31}=2$.

For every fixed depth $n\ge2$, the **candidate** squarefree density is

$$
 D_n^{\rm loc}=\prod_{p\ {\rm odd}}\left(1-\frac1{p^2}
 \sum_{j=1}^{n-1}2^j\mathbf1_{p\equiv\pm1\bmod 2^{j+2}}\right).
$$

This is an unconditional upper bound for the upper density by finite
sieving. At $n=4$ the new factor has degree eight and splitting field
$\mathbb Q(\zeta_{32})^+$. The degree-eight input controls sixth powers;
it yields, for example, a positive natural density for $W_3=1$ **and**
$d_3$ sixth-power-free. The proof uses the same two truncations at
exponents 2 and 6, with disjoint roots. At one prime the corresponding
factor is $1-r_p/p^2-8\mathbf1_{p\equiv\pm1\bmod32}/p^6$.
In higher fixed degrees the analogous weakening uses
$k_j=\max(2,2^j-2)$ on layer $j$. Each individual asymptotic and the
finite union of missed sets suffice. All these polynomials take value
$\pm1$ at $c=1$.

The finite sieve actually certifies a stronger one-sided statement.
At $P=10^8$, the finite local product for four layers is at most
0.91084153349151475. Since the three-layer density is at least
0.92084292933287281, the lower natural density of
$\{W_3=1,\ W_4>1\}$ exceeds **1 percent** (the checker retains
0.01000139584135807 as an outward-rounded lower bound).
This assertion uses a finite set of primes for the fourth layer.

For the squarefree question itself the elementary estimate handles
$Y<p\le X$ by $O(X/Y+\pi(X))$ at any fixed depth. It suffices next
to prove
$$
  \#\{1\le t\le X:\ p^2\mid h(2t+1)\text{ for some prime }p>X\}=o(X).
$$
Primes up to $O(X^4)$ are possible from size alone. Irreducibility gives
a useful test for attempts to reduce the octic to rational quartics:
for a nonconstant rational substitution $R$ over $\mathbb Q$, each finite
root $\beta$ of the reduced numerator of $h(R)$ maps to a root of $h$.
Thus $[\mathbb Q(\beta):\mathbb Q]$ is divisible by eight. Clearing
denominators or taking a rational parametrization cannot split the
genuine root fibers into rational quartics. Granville's theorem gives
the expected squarefree densities at each fixed depth assuming $abc$.
It cannot supply an unconditional input to an argument for $abc$.
None of the finite-depth limits exchanges $X\to\infty$ with
$n\to\infty$ on a single fixed seed. [Granville’s conditional theorem](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf)

Even the infinite array of **local** conditions has a positive surviving
product. For $k=2^{j+2}$,
$\sum_{p\equiv\pm1\bmod k}p^{-2}\le8\zeta(2)/k^2$ by summing over
the positive integers $\ell k\pm1,\ \ell\ge1$. The resulting sum
over $j\ge1$, weighted by $2^j$, is finite. At each odd prime there
are at most $p$ distinct residue roots over all layers, so its local
factor is positive. This proves $\lim_n D_n^{\rm loc}>0$ for the
profinite model. An arithmetic conclusion about seeds avoiding square
divisors forever would require additional uniform control as the
depth grows.

## The archimedean audit

Let $0<a<b$, $\gcd(a,b)=1$, with opposite parity, and $c=a+b$.
Put $\theta=\arccos((b-a)/c)$, $E=\mathbb Q(\sqrt{-ab})$,
$z=(b-a+2\sqrt{-ab})/c$. At the embedding with positive imaginary
square root, $z=e^{i\theta}$ with $0<\theta<\pi/2$.
The field is imaginary quadratic even when $ab$ is a square.
Multiplication by the conjugate gives $z\bar z=1$; also
$N_{E/\mathbb Q}(-1)=1$. If $z$ were torsion then
$z+z^{-1}=2(b-a)/c$ would be a rational algebraic integer. Since
$\gcd(c,b-a)=1$, $c$ is odd and $c\ge3$, that trace is nonintegral.
Thus $\alpha=\theta/\pi$ is irrational: a rational value $u/v$ would
give $z^{2v}=1$. This proves every hypothesis of Chudnovsky’s
Corollary 12.3 for $(z,-1)$. Use $i\theta,i\pi$ at the chosen
embedding and $-i\theta,-i\pi$ at its conjugate. Both branches for
$-1$ exponentiate correctly; forcing the principal branch at both
embeddings would lose the matching quotient. The torsion of the
second argument is permitted by this corollary, and §12 itself uses
$-1$ in the arctangent/circular-period example. [v5 (2.5)–(2.8) and §3](../../../paper/main-v5.tex) ·
[Corollary 12.3 and the period example](https://arxiv.org/html/2610.28079v1#S12)

Take $\varepsilon>0$ and $s=3+\varepsilon$. If $\mu(\alpha)\le3$, only
finitely many reduced rationals $r$ have
$|\alpha-r|\le\operatorname{den}(r)^{-s}$ (with a strict-inequality
convention, use any intermediate exponent). Irrationality makes all
errors positive. Take $c_{\alpha,s}$ to be the minimum of 1 and the
finitely many positive $|\alpha-r|\operatorname{den}(r)^s$.
Therefore $|\alpha-k/q|\ge c_{\alpha,s}q^{-s}$ for **all** integers
$k$ and positive integers $q$: the reduced denominator divides $q$.
For $q=2^n$ let $k$ be nearest to $q\alpha$. Since
$|q\theta-k\pi|\le\pi/2$, Jordan’s inequality gives

$$
 |\sin(q\theta)|\ge(2/\pi)|q\theta-k\pi|
       =2q|\alpha-k/q|\ge 2c_{\alpha,s}\,q^{1-s}.
$$

Equation (3.7) gives $F_n=C_0+n\log2-\log|\sin(2^n\theta)|$, with
$C_0=\log(c/R_0)+\log\sin\theta$. The explicit dependency of the new
upper bound is
$$
 C_0+n\log2\ \le F_n\ \le (3+\varepsilon)n\log2+
                    C_0-\log(2c_{\alpha,3+\varepsilon}).
$$
This holds for each fixed seed and $\varepsilon>0$. The coefficient
3 is a limsup upper bound. The argument supplies no value of the
constant or effective cutoff for the exceptional denominators, no
seed-uniform constant and no endpoint estimate with $\varepsilon=0$.
The explicit Baker–Wüstholz bound (3.2) remains the available
numerically effective fallback. At the small slope the existence
of a constant must be distinguished from being able to compute it.

The lower slope can be identified independently. Irrational $\alpha$
has a binary expansion with infinitely many changes between consecutive
digits. Whenever the first two digits of $\{2^n\alpha\}$ are 01 or 10,
this fractional part belongs to $[1/4,3/4]$, so
$|\sin(2^n\theta)|\ge1/\sqrt2$. Along these infinitely many $n$,
$F_n-C_0-n\log2$ lies in $[0,(\log2)/2]$. Together with the lower
bound for all $n$, this proves $\liminf F_n/(n\log2)=1$ without the
external preprint. More precisely, let $L_n$ be the length of the first
run of identical digits in $\{2^n\alpha\}$. Its distance from the nearest
integer lies between $2^{-L_n-1}$ and $2^{-L_n}$. The bounds
$2\|x\|\le |\sin\pi x|\le\pi\|x\|$ now give
$F_n=C_0+(n+L_n)\log 2+O(1)$. Thus a sharp limsup for this seed
amounts to controlling $\limsup L_n/n$.

For $(1,8,9)$ the field is $\mathbb Q(\sqrt{-2})$ and
$z=(7+4\sqrt{-2})/9$. Since $\log c_n=2^n\log9$, the original
$F_n=O(n)$ already gives $F_n=o(\log c_n)$. Both estimates leave
the growth of $W_n$ governed by the dyadic Lucas–Wieferich valuations
in v5 (4.6). They give neither $W_n=1$ for all $n$ nor a bound excluding
positive-power accumulation. The finite v5 search was rerun for all
664,577 tested primes ($p\le10^7$, $p\ne2,3$) and $0\le j\le50$ with
zero square lifts. I also replayed the separate certificate for layer
7. These finite computations do not enter the exponent argument.
[Seed-specific identity](../../../paper/main-v5.tex) ·
[Layer 7 certificate](../quadratic-level7-pocklington.json)

### What was machine checked

Gregory V. Chudnovsky’s arXiv:2610.28079v1 was submitted 20 October
2026. Appendix A.4, review 26, identifies
`QuadraticPi.quadraticNormOneLogRatio_irrationalityExponent_bounds`
as a direct checked endpoint. I inspected the actual recorded type with
degree two, both field norms one, specified embedding, two exponential
equalities, nonzero denominator logarithm, the exact branch relation
and an irrational real input. Its conclusion is $2\le\mu\le3$. The
separate all-embedding source also exposes the finiteness of good
reduced rational approximants for every exponent greater than three.
Section 11's positive-rational-base theorem alone would not permit
this application. The paper reports 53 direct endpoints/compositions
and nine applications with named classical inputs among 62 numbered
results. Review 26 belongs to the former group. Appendix A.5 records
Lean 4.34.1, checkpoint 136, 337 targets and 2,145 audited declarations
with `propext`, `Classical.choice`, `Quot.sound`. These are the author's
build records. I inspected source and recorded types; I did not replay
the full external build, independently referee its interpolation proof,
or establish peer-reviewed status. The sharp coefficient accordingly
remains dependent here on this external preprint. [Version record](https://arxiv.org/abs/2610.28079v1) ·
[Endpoint map](https://arxiv.org/html/2610.28079v1#A1.SS4) ·
[Recorded Lean types, lines 325–339](https://arxiv.org/src/2610.28079v1/anc/lean/validation/checkpoint136/SELECTED_ENDPOINT_TYPES_STEP136.txt) ·
[All-embedding finite-approximant theorem](https://arxiv.org/src/2610.28079v1/anc/lean/QuadraticPi/AllEmbeddingMatchedLogRatioTheorem.lean)

The adjacent standalone Lean file proves three elementary steps. The
first applies Niven's theorem to a positive rational cosine $d/c<1$
of odd height to certify irrationality of $\theta/\pi$. The second
starts with precisely the strict inequality, positive error and
reduced denominator at least two used by the external source. It
takes the nearest integer into account for denominator one, and
proves both sine and log bounds for every $n$. The third proves the
finite-set missed-count inequality and the two-limit argument giving
the joint density from marginal densities and finite CRT densities.
All three compiled here with the ABC project's pinned Lean/mathlib
4.32.2. The axiom print for each lists exactly the three standard
axioms. The orbit identity, root counts, CRT values and norm-one field
instantiation were checked on paper. These local proofs do not import
the external projects. [Local Lean proofs](ConsecutiveSeedAudit.lean) ·
[External definition of good approximants](https://arxiv.org/src/2610.28079v1/anc/lean/QuadraticPi/ExponentConclusion.lean) ·
[Numerical checks](abc_consecutive_seed_w3_check.py)

## Reproduction and review priorities

Run these checks from the ABC root.

```sh
python3 -B notes/codex/research/abc_consecutive_seed_w3_check.py --prime-limit 100000000 --seeds 100000
(cd formal && lake env lean ../notes/codex/research/ConsecutiveSeedAudit.lean)
python3 -B paper/check_square_lifts.py --prime-limit 10000000 --max-j 50
python3 -B notes/codex/pocklington_certificate.py notes/codex/quadratic-level7-pocklington.json
sha256sum -c output/SHA256SUMS
```

The numerical checker uses Python 3.10+ and GNU `factor` for the seed
census. The product and modular checks run without it with `--seeds 0`.
Before any manuscript use, independently replay the external number-field
endpoint, check the seed instantiation against its exact type and review
the progression argument in the logarithmic mean. For the fourth squarefree
layer, the outstanding mathematical target is the octic large-prime
estimate above. The project's human sign-off and submission checklist
remain with the author. [Human validation checklist](../../../paper/HUMAN_VALIDATION_CHECKLIST.md)
