# A gap for short second lifts on rational curves of prime generators

3 December 2026. Research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. This is a working result for the fixed octic
\[
 h(x)=x^8-32x^6+160x^4-256x^2+128.
\]
Write \(K=\mathbf Q(\zeta_{32})^+\), \(\alpha=2\cos(\pi/16)\), \(\theta=2/\alpha\) and fix the integral basis \(1,\alpha,\ldots,\alpha^7\). For odd \(p\mid h(c)\), there is a unique prime ideal \(\mathfrak p\mid(c-\theta)\) above \(p\), of norm \(p\). Then \(p^2\mid h(c)\) if and only if \(c-\theta\in\mathfrak p^2\). The field has class number one. A generator \(\pi\) can be multiplied by a unit to make its eight archimedean absolute values comparable to \(B=p^{1/8}\), with constants depending only on the field. Thus its coefficient height is comparable to \(B\). It is primitive as an integral vector since its norm is \(\pm p\). These facts follow from [the field and ideal calculation](abc_octic_cofactor_descent.md) and the bounded fundamental domain for the unit logarithm lattice. We call such generators balanced, fixing the implied constants throughout.

**Result.** On a fixed rationally parametrized projective curve of degree of parametrization \(d\) in the seven-dimensional space of generator directions, every second lift satisfies
\[
                     |c|\gg_C p^{1/2+1/(8d)}.                 \tag{1}
\]
Here the statement is about rational parameter values and sufficiently large prime norms. In particular a fixed projective line admits no large isolated hits in \(X<c\le2X,\ p\asymp X^2\). Section 3 gives a uniform result for lines with small generators. Section 4 gives a count on a specific three-dimensional coefficient space. Neither result bounds the number of hits whose balanced generators range freely in eight dimensions. The [archived moving-curve estimate](abc_unrestricted_moving_curves.md) concerns rational relations between \(c,p\); (1) imposes its geometric restriction on the generator of the oriented ideal.

## 1. Double interpolation

Parametrize the projective curve by eight fixed homogeneous integral forms of common degree \(d\ge1\), with no simultaneous zero on the geometric projective line. Using the fixed basis, package the forms as a single binary form \(F(A,D)\in\mathcal O_K[A,D]\). At a primitive parameter \((a,b)\) giving the prescribed direction, \(F(a,b)=e\pi\), with \(e\) a nonzero rational integer. The integer \(|e|\) is the gcd of the eight evaluated coordinates and is bounded in terms of the map: a fixed nonzero integer times each of \(A^m,D^m\) belongs to their homogeneous ideal for some \(m\). Also \(T=\max(|a|,|b|)\asymp_C B^{1/d}\), by compactness on the real unit parameter circle, primitivity, and bounded \(e\). In particular
\[
        p\mid P(a,b),\qquad P(A,D)=N_{K/\mathbf Q}F(A,D).
\]
We ignore any bounded set of parameter heights. If \(P\) is reducible over \(\mathbf Q\), every nonconstant proper rational factor after clearing contents has value \(O_C(T^{8d-1})=o(p)\). All factor values are nonzero and some factor value must be divisible by \(p\), a contradiction. Thus unbounded prime norms require \(P\) to be irreducible up to a constant. Change rational parameter coordinates once so that \(P(1,0)\ne0\). Put \(P(t)=P(t,1)\). Its \(8d\) roots are distinct in characteristic zero. Each root belongs to exactly one conjugate polynomial \(F_i(t,1)\), the conjugate index \(i\) also specifying \(\theta_i\).

There is a unique \(S(t)\in\mathbf Q[t]\), of degree less than \(16d\), with \(S-\theta_i\) divisible by \(F_i(t,1)^2\) for every \(i\), over the splitting field. Chinese remaindering gives existence and uniqueness; Galois invariance gives rational coefficients. Put
\[
 \mathcal M=\{(G,H)\in\mathbf Q[t]^2:P^2\mid G-SH\}.
\]
This free polynomial module has basis \((P^2,0),(S,1)\). Define row degree as the larger of the two entry degrees. There exists a basis with independent leading coefficient vectors and row degrees \(r_1\le r_2\) satisfying \(r_1+r_2=16d\). Indeed, if the leading vectors are dependent, subtract the appropriate rational monomial multiple of the lower-degree row from the higher-degree row. This decreases the sum of degrees, preserves the basis, and terminates. The independent leading vectors imply that the determinant has degree exactly the sum. The determinant remains a nonzero constant times \(P^2\).

Every nonzero row has degree \(r\ge 4d+1\). If \(H\) vanishes at an interpolation node, irreducibility forces \(P\mid H,G\) and \(r\ge8d\). This includes \(H=0\). Otherwise the rational function \(G/H\) has the prescribed value \(\theta_i\) with vanishing derivative at all \(8d\) nodes; it is nonconstant since the conjugates of \(\theta\) are distinct. Its nonzero derivative numerator \(G'H-GH'\) has degree at most \(2r-2\), giving the bound. Thus
\[
                  4d+1\le r_1\le r_2\le12d-1.                \tag{2}
\]

Homogenize each of the two rows separately to its row degree, as \((G_j^*,H_j^*)\), clearing fixed denominators. For all sufficiently large prime norms, if \(c-\theta\in\mathfrak p^2\),
\[
             p^2\mid G_j^*(a,b)-cH_j^*(a,b),\quad j=1,2.    \tag{3}
\]
Indeed \(F(t,1)^2\mid G_j(t)-\theta H_j(t)\) over \(K\), and \(F(a,b)=e\pi\). The prime \(p\) is coprime to \(b\) for large parameters since \(0<|b|<p\). Exclude the finitely many primes in the fixed denominators, and use \(\mathfrak p^2\cap\mathbf Z=(p^2)\) at the unramified prime. Both differences vanish as integers if \(1+|c|\) is less than a sufficiently small fixed multiple of \(p^2/T^{12d-1}\). Their determinant equals a nonzero fixed constant times \(P(a,b)^2\) by the exact row degree sum, so simultaneous vanishing is impossible. Substituting \(T\asymp p^{1/(8d)}\) proves (1).

## 2. Generic degree balance and an affine variant

For any fixed parametrization with \(r_1=r_2=8d\), the same proof gives \(|c|\gg_C p\). The equality holds on a nonempty Zariski open set of coefficients among those with separable norm of full degree. A row of degree at most \(8d-1\) would solve a square homogeneous system: divisibility by each \(F_i^2\) gives \(16d\) linear equations in \(16d\) rational coordinates. Its determinant, after clearing leading factors, is generically nonzero. To see this first take \(F(t)=t-\theta\), \(d=1\). If \(\deg G,H\le7\), interpolation of values gives \(G-tH=k h(t)\), and differentiation at the roots gives \(H=-k h'\) there, hence as polynomials. Thus \(G=k(h-th')\) has degree eight unless \(k=0\), and the row is zero. Its reduced basis has row degrees \((8,8)\). Substituting \(t^d\) into this basis gives rows of degree \(8d\) for \(F(t)=t^d-\theta\) with independent leading vectors and determinant a constant times \(h(t^d)^2\). This is a basis because the interpolation module has that same determinant. Each node is simple since \(h(0)\ne0\). The example establishes nonvanishing of the determinant in coefficient space even when a particular parametrization repeats its image. Generic here is an algebraic statement and supplies no distribution theorem for the directions of primes.

For a fixed affine polynomial path \(F(t)\), with integer parameter \(t\) and no projective denominator, there is a stronger pointwise gap. Under the same height and irreducibility conditions its interpolant \(S\) is nonconstant, and \(S'\) vanishes at every root of \(P\). Hence \(8d+1\le\deg S\le16d-1\). At a fixed denominator \(D\) one has \(p^2\mid D(c-S(t))\) and \(|D S(t)|=o(p^2)\). Either \(|c|\gg_C p^2\) or \(c=S(t)\) exactly. Consequently \(|c|\gg_C p^{1+1/(8d)}\) in both cases.

## 3. Uniform exclusion of projective lines with small integral vectors

Suppose \(p\asymp X^2\), \(|c|\le2X\), and \(\pi\) lies in the rational span of two independent integral coefficient vectors \(u,v\) of height at most \(U\). Uniformly over their choice, for all sufficiently large \(p\) this is impossible if
\[
                             U\le B^{1/180}.                  \tag{4}
\]
Pick two independent coefficient rows, with minor \(0\ne\Delta\ll U^2\); Cramer's rule gives \(\Delta\pi=a u+b v\), \(|a|,|b|\ll BU\). At the stated scale \(p\) is coprime to \(\Delta,N(u),N(v)\). A zero \(a\) or \(b\) is impossible by taking norms. Now \(w=-v/u\) generates \(K\): otherwise the \(p\)-valuation of \(N_K(a/b-w)\) is a multiple of \([K:\mathbf Q(w)]>1\), whereas \(N(\Delta\pi/(bu))\) has valuation one. The local parameter \(a/b-w\) has valuation one at \(\mathfrak p\).

Construct all pairs \((G,H)\) of degree at most eleven satisfying \(G(w)=\theta H(w)\), \(G'(w)=\theta H'(w)\). After multiplication by \(u^{11}\) for values and \(u^{10}\) for derivatives, one has eight integral coordinate equations of height \(O(U^{11})\) and eight of height \(O(U^{10})\), with field-dependent constants. For any rank choose a nonsingular maximal minor, and solve for pivot variables with one free coordinate set equal to the determinant at a time. This gives a rational-spanning integral kernel basis with every coefficient \(O(U^{168})\). This bound uses at most eight rows of each size. Each kernel row, homogenized to the common degree eleven, obeys (3) at \((a,b)\): Taylor's formula with integral coefficients at the local unit denominator \(u\) gives double divisibility. Each integer difference is at most
\[
               O\big(U^{168}(BU)^{11}(1+|c|)\big)
                           =O(B^{15}U^{179})=o(p^2)
\]
by (4). Thus every kernel row evaluates to a vector with first coordinate equal to \(c\) times its second. By (2) the kernel contains a reduced pair spanning the polynomial module for the nodes conjugate to \(w\), of row degrees at most eleven. Homogenizing them at the common degree eleven multiplies their nonzero determinant by a power of \(b\), which is nonzero. This contradicts the preceding simultaneous exact relations. In particular (4) is uniform for moving lines, at the explicit small exponent displayed; it does not require the discriminant of a varying minimal polynomial to be a unit at \(p\).

## 4. A ternary slice via the trace of the adjugate

Consider the specific slice \(\pi=a+b\theta+d\theta^2\) with integers \(|a|,|b|,|d|\ll B\), \(N(\pi)=p\asymp B^8\) and \(|c|\ll B^4\). There are at most \(O(B^{2+o(1)})\) such generators for which \(c-\theta\in\mathfrak p^2\), counting distinct generators. A balanced totally positive choice has positive norm as required. The result also counts incidences up to a constant because the interval for \(c\) is shorter than \(p^2\). Restriction to integral \(\theta\)-coordinates here avoids any issue of fixed denominators.

Write \(F(A)=N(A+b\theta+d\theta^2)\) and \(T(A)=F'(A)\). Since \(p\mid a+bc+dc^2\), the integer \(m=(a+bc+dc^2)/p\) satisfies \(|m|\ll B\). Now \(\pi-mp=(\theta-c)(b+d(\theta+c))\in\mathfrak p^2\) and
\[
       0\equiv F(a-mp)\equiv p-mpT(a)\pmod {p^2},
       \qquad mT(a)=1+n F(a)
\]
for an integer \(n=O(1)\), using \(|T(a)|\ll B^7\). For \(n=0\) only \(T(a)=\pm1\) is possible, with at most fourteen choices of \(a\) per \((b,d)\). For each remaining \(n\), \(T(a)\mid nF(a)+1\), so \(T(a)\) divides the integer resultant \(R_n(b,d)=\operatorname{Res}_A(T,nF+1)\). If this resultant is nonzero, its size is \(B^{O(1)}\), giving \(B^{o(1)}\) possible nonzero values of \(T(a)\) by the divisor bound. Each value has at most seven preimages. For \(T(a)=0\), the equation would force \(1+np=0\), impossible. Finally \(R_n\) is a fixed nonzero polynomial since at \(b=d=0\) we have \(T=8A^7\) and \(nF+1=nA^8+1\) with no common root. Its integer zero set in the box has \(O(B)\) points by the elementary grid zero bound for a bivariate polynomial; allowing all \(a\) there costs \(O(B^2)\). Summing proves the claim. This removal of one full factor of \(B\) uses the second lift and would not follow from counting prime norm values alone.

## 5. Moving sets that contain few genuine lifts

These estimates use the project's [moving affine-line estimate](abc_central_prime_generator_slices.md), which gives \(O_\epsilon(B^{7/16+\epsilon})\) actual incidences along every affine line of balanced octic generators. We have retained its stated exponent in order to separate that dependency.

For \(1\le W\le B\), consider an arbitrary real affine four-plane, allowed to move with \(B\), and the points within Euclidean distance \(W\) of it in the balanced box. An oriented, translated box with four sides \(O(B)\) and four sides \(O(W)\) covers those points. For its symmetric difference box \(K\) centered at zero, Minkowski supplies a primitive lattice vector \(v\) with \(L=1/\|v\|_K\gg(BW)^{1/2}\), where \(\|\cdot\|_K\) is the gauge. The integer lines parallel to \(v\) meeting the initial box in an integer point number \(O(B^4W^4/L)\). Indeed each line supplies \(\gg L\) different integers in the enlarged box by adding multiples of \(v\); the enlarged box contains \(O(B^4W^4)\) integers by adjoining translates of the fundamental unit cube, since all widths are at least one. The line estimate now gives
\[
       O_\epsilon(B^{63/16+\epsilon}W^{7/2})                 \tag{5}
\]
actual hits. In particular all such moving four-plane tubes have a power saving compared with \(X\asymp B^4\) for \(W\le B^{1/56-\delta}\), for any fixed \(\delta>0\). The plane can have arbitrary real orientation.

There is also a cumulative estimate for rational projective lines. Measure a two-dimensional rational vector space by the covolume \(D\) of its saturated rank-two integral lattice. An integral point of norm \(O(B)\) lies on one of \(O(1+B/\sqrt{D})\) integer lines parallel to the lattice's shortest vector, since consecutive such lines are spaced by \(D/\lambda_1\gg\sqrt{D}\). The number of saturated lattices of determinant at most \(H\) in \(\mathbf Z^8\) is \(O(H^8)\) by [Schmidt's subspace count](https://doi.org/10.1215/S0012-7094-68-03532-1). For the exponent with an arbitrarily small loss, elementary counting suffices: enumerate pairs of vectors attaining the successive minima in dyadic size intervals \(U,V\), for which \(UV\ll H\); the number of choices is \(O(U^8V^8)\) per interval, with \(O(\log^2(2H))\) intervals. Such a pair determines the rational space uniquely. Summing the line estimate over dyadic \(D\le H\) gives
\[
 O_\epsilon\big(B^{7/16+\epsilon}H^8+
                B^{23/16+\epsilon}H^{15/2}\big).              \tag{6}
\]
Consequently the union of **all** projective lines generated by two independent vectors of heights at most \(B^{41/240-\delta}\) captures \(o(X)\) actual central hits, because \(D\ll B^{41/120-2\delta}\). This collective statement allows some individual hits above the pointwise cutoff (4).

In a curved sector, there is a logarithmic bound independent of the moving-line theorem. Let \(M\) be a compact real four-dimensional submanifold of a bounded subset of \(\mathbf R^8\), with finitely many regular bounded-\(C^2\) graph charts of fixed sizes. In the width-\(W\) tube around \(BM\), for \(1\le W\le(\log B)^A\) with fixed \(A\), there are
\[
         O_A\left(B^4 W^4\frac{(\log\log B)^{O(1)}}{\log B}\right)       \tag{7}
\]
balanced prime-norm generators, hence at most this many central incidences up to a bounded multiplicity. This covers curved tubes of fixed physical width as well as widths \((\log B)^{1/4-\delta}\); the latter exponent refers to a logarithm of \(B\), whereas (5) allows a power of \(B\) on flat tubes.

Cover \(BM\) by \(O((B/R)^4)\) tangent boxes of length \(O(R)\) in four directions and width \(O(W+R^2/B)=O(W)\) in the other four, using \(R=B^{1/2}\). Within each box the preceding lattice-line argument gives \(O(R^4W^4/L)\) lines with \(L\gg(RW)^{1/2}\). Each meets the box in an interval of at most \(O(L)\) integer parameters; extend it to length comparable to \(L\) when necessary. On one line write \(f(t)=N(a+tv)\), choosing the offset \(a\) at a point of the original box. All coefficients, the leading coefficient and any nonzero discriminant are of polynomial size in \(B\). If \(a/v\) is not primitive in the field, a rational prime equal to \(|N(a+tv)|\) must divide \(N(v)\), by the proper-subfield norm calculation in Section 3. This costs only \(O(1)\) central primes and \(O(1)\) points on the line.

Otherwise at split auxiliary primes \(\ell\equiv\pm1\pmod {32}\) outside divisors of the polynomial discriminant, leading coefficient and 2, there are precisely eight distinct roots of \(f\) modulo \(\ell\). The Selberg upper-bound sieve on the line interval gives \(O(L(\log\log B)^{O(1)}/\log L)\) central prime values. For uniformity, take Selberg level \(D=L^{1/5}\), use only good split primes less than \(D^{1/100}\), and note that the total sieve remainder is \(\ll\sum_{m\le D^2}24^{\omega(m)}=O(D^{2+o(1)})\). The usual Selberg denominator is bounded below by a constant times \(\prod_{\ell}(1-8/\ell)^{-1}\) over these primes. Under the associated independent Bernoulli measure with selection rates \(8/\ell\), the mean log product of selected primes is at most \((8+o(1))\log(D^{1/100})\) even using all primes, so at least a constant of the product expansion lies below \(D\). Mertens in the two split progressions gives the unrestricted product order \(\log D\). Removing divisors of a nonzero integer of size \(B^{O(1)}\) costs at most \((\log\log B)^{O(1)}\), by splitting their reciprocal sum at \((\log B)^2\). Since \(\log L\gg\log B\), summing over lines and patches gives (7). This sieve upper bound uses prime norm only. The power saving on flat tubes in (5) additionally uses the second-lift incidence.

## 6. Sources, reproduction and remaining scope

The [exact SymPy checker](abc_prime_generator_hermite_check.py) computes the reduced interpolation bases for \(F(t)=t^d-\theta\) at \(d=1,2,3,5\), with row degrees \((8d,8d)\). It checks the two homogenized congruences for all 19 prime norms on the indicated finite parameter ranges. The proof of (1) uses ordinary polynomial division, the Wronskian, and Hensel divisibility. General polynomial minimal interpolation bases are established computational algebra; [Jeannerod–Neiger–Schost–Villard](https://arxiv.org/abs/1512.03503) discuss general algorithms. No priority claim is made for their use here.

* Maynard's theorem concerns prime values of incomplete norm forms, including the expected asymptotic for the first \(n-k\) power-basis coordinates if \(n\ge4k\). For \(n=8\) this includes six variables; it does not select the oriented lift of the fixed \(\theta\) modulo the square of a prime ideal. [Maynard, published 2020](https://doi.org/10.1017/fmp.2019.8)
* Lester, Waxman and Yesha's September 2026 preprint proves asymptotics for the variance of counts of planar lattice points averaged over the position of a narrow sector. Chen, Seeger, Srivastava and Technau's September revision counts bounded-denominator rational points near curved space curves and gives examples invalidating a higher-codimension volume heuristic. The angular averages and near-rational counts in these sources do not carry the prime-square congruence in (3). [Lester–Waxman–Yesha](https://arxiv.org/abs/2609.23214) · [Chen et al.](https://arxiv.org/abs/2608.09009)
* Holdridge's November 2026 preprint studies coprimality of the integer parts of fixed real polynomials under an equidistribution hypothesis. Here a floor such as \(\lfloor h(c)/p^2\rfloor\) has a varying denominator already tied to \(p\mid h(c)\). König's 28 November revision treats reducible fibers \(f(x)-t\) over the integers. Our irreducibility argument is only a necessary condition on the fixed binary norm along an unbounded prime-norm sequence. Neither source estimates the unrestricted Hensel carry. [Holdridge](https://arxiv.org/abs/2611.02223) · [König](https://arxiv.org/abs/2611.02434v2)

No argument here forces the balanced generator of an arbitrary central hit into any of these tubes, lines or curves. Exclusion on the fixed rational loci holds even for isolated hits. A global saving would require control on how many directions the remaining hits actually occupy or a genuine second-digit estimate on the unrestricted family.
