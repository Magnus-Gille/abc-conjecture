# An averaged cubic–square–sixth-power bound for exact layers

Use dyadic height upper bound \(Y\) for positive primitive ABC triples. Assign the three coordinate labels to signatures \((2,3,6)\). Leave free any selected layers whose exponents are divisible by the indicated signature, fixing all other exact-valuation labels. After signing the terms and moving the sixth-power term to the right, write
\[
A x^2+B y^3=C z^6,\qquad C>0,
\]
where \(A,B\) may be signed. Write \(F\) for the sum of the radical masses of free labels, \(G=L-F\) for the corresponding mass of fixed labels, and
\[
Z=3\log_Y|A|+2\log_Y|B|+\log_Y C.
\]
We use limiting masses; any integer power products that need binning can be binned dyadically in \((1+\log Y)^{O(1)}\) intervals. Let \(s\) be the limiting radical mass of the fixed layers on the square and sixth-power sides with odd index.

The unconditional averaged bound is
\[
D\le G+\max(0,(7/12-Z)/6).
\]
An elementary cap argument alone gives the same assertion with \(2/3\) in place of \(7/12\). The bound concerns the entire exact-layer box, summed over the fixed labels. In particular \(D\le G\) when \(Z\ge7/12\). The pointwise bound per tuple is \(Y^{o(1)}\) for \(Z\ge2\).

## Curve and heights

Put \(k=A^3B^2 C\). On \(E_k: y_E^2=x_E^3+k\) associate the point
\[
 x_E=-AB y/z^2,\qquad y_E=A^2 B x/z^3 .
\]
Over \(K=\mathbf Q(\lambda,\zeta_3)\), with \(\lambda^6=k\), use the isomorphism to \(E_1\) via \(u=x_E/\lambda^2\), \(v=y_E/\lambda^3\). The extension degree is at most 12 and the 2-torsion and the torsion points \((0,\pm1)\) of order three are defined there. We have
\[
u^3=-B y^3/(C z^6),\qquad v^2=A x^2/(C z^6).
\]
In particular \(h(u)\le(\log Y)/3\), so \(\widehat h(P)\le(\log Y)/6+O(1)\) by the height comparison on the fixed \(E_1\). The signed reduced ratio in \(u^3\) determines the ordered primitive triple.

At every place over \(p\mid C\), primitivity gives \(\operatorname{ord}_p(u)\le-\operatorname{ord}_p(C)/3\) and \(\operatorname{ord}_p(v)\le-\operatorname{ord}_p(C)/2\), with equality when the free factor has no prime in common with the fixed labels. Thus the point is in the formal group at \(O\), with parameter depth at least \(\operatorname{ord}_p(C)/6\). The valuation normalization here is \(\operatorname{ord}_p(p)=1\).

At \(p\mid A\) the ordinate has depth at least \(\operatorname{ord}_p(A)/2\), and the reduction lies at a zero of the ordinate. At \(p\mid B\) the abscissa has depth at least \(\operatorname{ord}_p(B)/3\), and the reduction lies at a zero of the abscissa. For \(p\nmid6\), the corresponding torsion points have distinct reductions, the coordinate vanishes simply, and translation by the torsion point puts the point in the formal group with at least the stated depth. At 2 and 3 one loses only a bounded amount: the zeros are simple over characteristic zero, and on a sufficiently small analytic neighborhood of each torsion zero the coordinate differs from the formal parameter of its translate by an analytic unit with bounded valuation. Off those neighborhoods the valuation of the coordinate is bounded by compactness. These bounds can be taken uniformly over the local extensions of degree at most 12, since a fixed p-adic field has finitely many extensions of bounded degree up to isomorphism. Shallow neighborhoods can be omitted at these two primes with a bounded error.

Partition by the torsion choices at each place above primes in \(AB\), using \(O(1)^{\omega(AB)}=Y^{o(1)}\) classes. For two points in one class, their difference retains the stated depths at all places over each rational prime. On \(E_1\) a formal point of depth \(t\) has abscissa valuation \(-2t\). The normalized absolute height counts all places over a given prime with total weight one. Therefore for distinct points in the same class,
\[
\widehat h(P-Q)\ge Z(\log Y)/6-O(1).
\]
One may first discard duplicate images modulo torsion. Their multiplicity is uniformly bounded by Northcott on \(E_1\) in degree at most 12.

An extra depth \(\eta\log Y\) in the last inequality costs \(Y^{\eta+o(1)}\) classes. Choose a good prime \(q\nmid6ABC\), \(q\ll\log Y\), by the Chebyshev bound on the product of small primes. Partition the original rational points of \(E_k\) by their projective group reduction modulo \(q^j\), where \(j\log q=\eta\log Y+o(\log Y)\). Smooth reduction and Hasse give \(O(q^j)\) classes. A difference in the same class has formal depth at least \(j\log q\), preserved by transport since \(\lambda\) is a unit there. This replaces \(Z\) by \(Z+6\eta\).

## Rank and averaging

Let \(d\) be the signed squarefree part of \(k\), and \(T(d)=|\mathrm{Cl}(\mathbf Q(\sqrt d))[3]|\), with degenerate fields interpreted as contributing 1. The rational 3-isogeny with kernel \(\{O,(0,\pm\sqrt k)\}\) and its dual have kernel characters cut out by \(\sqrt d\) and \(\sqrt{-3d}\). Their Kummer images are unramified away from \(6k\). Restriction to each associated quadratic field is injective on first cohomology since its degree is prime to three. Over that field, the kernel module is constant, so the restricted classes are characters into \(\mathbf F_3\). Class field theory bounds their dimension by the 3-class rank plus \(O(1+\omega(k))\). Indeed each prime over \(6k\) away from 3 contributes at most one tame inertia generator, and the local characters at 3 have bounded dimension in degree at most two. The two isogeny indices bound the rank because their composition is multiplication by three. Scholz reflection bounds the two 3-class ranks within one of each other. Hence
\[
r\le 2\log_3 T(d)+O(1+\omega(k)).
\]
In all boxes \(\omega(k)=o(\log Y)\), since \(|k|\le Y^{O(1)}\).

The squareclass \(d\) contains exactly the primes from the odd fixed layers on the square and sixth-power sides. The cube-side factor \(B^2\) never contributes. Primitivity ensures each prime has a unique coordinate. A given signed \(d\) determines the corresponding fixed labels up to \(Y^{o(1)}\) assignments for a fixed layer cutoff. Even allowing all exponents at once gives the same conclusion: assign each prime to a side and an exponent, and use a stars-and-bars bound with total exponents \(O(\log Y)\) and \(o(\log Y)\) primes. The remaining fixed labels cost \(Y^{G-s+o(1)}\) by the ordinary exact-layer count, after binning the radical product of the fixed odd layers on the square and sixth-power sides. The squareclass ranges over \(|d|\le Y^{s+o(1)}\).

By Davenport–Heilbronn,
\[
\sum_{|d|\le X\atop d\text{ squarefree}}T(d)\ll X.
\]
This unrestricted first moment is sufficient because the multiplicity loss in passing from the selected labels to \(d\) is subpower. No uniform asymptotic for a sparse family with growing local specifications is needed. [Bhargava–Shankar–Tsimerman](https://arxiv.org/abs/1005.0672)

## Packing

The canonical-height lattice points lie in a ball of squared radius \((\log Y)/6+O(1)\). Map the ball to the northern hemisphere by adjoining the coordinate \(\sqrt{R^2-\|x\|^2}\), which does not reduce distances. After rescaling, the limiting upper bound on pairwise inner products is \(1-Z/2\). For fixed positive \(Z\), spherical cap averaging at latitude \(\sqrt{1-Z/2}\), with the elementary bound \(2r+O(1)\) for a code of mutually nonpositive inner products, gives rate at most \(\tfrac12\log(2/Z)\) for \(Z\le2\). At \(Z\ge2\), the rate is zero, by allowing an arbitrarily small epsilon in the threshold at equality.

The Kabatiansky–Levenshtein spherical-code bound at angle \(\pi/3\) gives rate at most
\[
R_{60}=a\log a-(a-1)\log(a-1),\qquad a=(1+\sqrt3/2)/\sqrt3.
\]
For \(0<Z<1\), choose a thin spherical strip at latitude just above \(\sqrt{1-Z}\) and project to the equator. Two projected vectors have inner product at most 1/2 if the strip is sufficiently thin. To see this, first set both latitudes equal to \(t\). The projected inner product is at most \((1-Z/2-t^2)/(1-t^2)<1/2\) when \(t>\sqrt{1-Z}\). Then use continuity for both latitudes in the thin strip. Averaging centers of this strip costs at most \((1-t^2)^{-r/2+o(r)}\). Sending \(t\) down to \(\sqrt{1-Z}\) gives exponential rate at most \(R_{60}-\tfrac12\log Z\). For \(Z\ge1\), use \(R_{60}\) directly. [Kabatiansky–Levenshtein, Theorem 4](https://www.mathnet.ru/php/archive.phtml?jrnid=ppi&option_lang=eng&paperid=1518&wshow=paper) · [Cohn–Zhao, equation (2.6)](https://arxiv.org/pdf/1212.5966)

Multiplying the packing rate by \(2/\log3\) gives an exponent \(\nu\) for \(T(d)\) in the per-label point bound \(T(d)^\nu Y^{o(1)}\). It is at most one for \(Z\ge7/12\), since \(e^{2R_{60}}/3=0.5815054392\ldots<7/12\). Thus Davenport–Heilbronn pays the entire summed point count when \(Z\ge7/12\). Otherwise take \(\eta=(7/12-Z)/6\) in the auxiliary modulus partition, or \(\eta\) arbitrarily slightly larger and pass to limits. This proves the stated row.

For \(0<Z<7/12\) an additional bound without the auxiliary modulus is
\[
D\le G+\min\left((\nu-1)_+\,0.3194s,\quad F(1-1/\max(1,\nu))\right),
\]
where \(\nu\) may be computed from either packing bound. The first loss follows by bounding \(T(d)^{\nu}\le T(d)\,Y^{(\nu-1)0.3194 s+o(1)}\) for \(\nu\ge1\). The second interpolates \(\min(Y^{F+o(1)},T(d)^\nu Y^{o(1)})\le T(d)Y^{F(1-1/\nu)+o(1)}\). Here the trivial free-label count is \(Y^{F+o(1)}\). [Chan–Koymans, Theorem 1.1](https://arxiv.org/pdf/2505.00611)

The bound is also pointwise subpower when \(Z\to0\): in this case \(r=O(1+\log|k|)\) and the ratio of ball radius to separation is \(O(\sqrt{\log Y/(1+\log |k|)})\), by the all-fiber repulsion. If \(k\) is bounded, use the positive minimum height on finitely many curves. Standard ball packing gives exponent \(o(\log Y)\). These arguments leave the general pointwise subpower bound open for intermediate twist size and unrestricted quadratic 3-class rank.

If the squareclass parameter satisfies \(s=0\), the 3-isogeny rank bound already gives \(r=o(\log Y)\), yielding the pointwise subpower bound at every fixed positive \(Z\). There is a parallel sufficient condition from 2-descent. If the cubefree part \(k_3\) of \(k\) has \(\log|k_3|=o(\log Y)\), the splitting field \(M=\mathbf Q(\sqrt[3]{-k_3},\zeta_3)\) of \(E_k[2]\) has fixed bounded degree and discriminant bounded by a fixed power of \(2|k_3|\). Restriction in cohomology has kernel of bounded dimension, by inflation–restriction for the group of order at most six. On \(M\), the constant 2-torsion Kummer classes unramified away from \(6k\) are bounded in dimension by \(O(1+\omega(k)+\log|k_3|)\), using the bounded-degree unit rank, at most six places per prime and the class number bound for \(M\). This again gives \(r=o(\log Y)\). In the exact layer bookkeeping, the cubefree part receives no contribution from the square coefficient \(A^3\). It receives the fixed exponents of \(B\) and \(C\) modulo three with weights two and one respectively.
