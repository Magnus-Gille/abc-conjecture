# A bound with exponent 23/40 for the number of exceptional triples

For each \(\epsilon>0\), the number of positive coprime triples \(a+b=c\le X\) with \(\operatorname{rad}(abc)\le c\) is \(O_\epsilon(X^{23/40+\epsilon})\). This includes every fixed subcritical exponent \(\lambda<1\) in \(\operatorname{rad}(abc)<c^\lambda\). The argument bounds a count. The abc conjecture asks for finiteness at each subcritical exponent. The proof below reduces the count to a finite rational certificate.

BBLT prove the exponent \(3/5\) at fixed \(\lambda<1\). Zhang's August preprint claims \(34/59\) throughout the subcritical range. The certificate here uses character moments and upper bounds for diagonal genus-one equations. [BBLT, version 2](https://arxiv.org/pdf/2410.12234v2) · [Zhang, Theorem 1.1](https://zenodo.org/records/22151481/files/abc_universal_34_59.pdf)

## Coordinates for the count

Take a dyadic interval for the largest coordinate with upper endpoint \(Y\). The middle coordinate also lies between \(Y/4\) and \(Y\). Use index 0 for the smallest coordinate. Put the middle and largest at indices 1 and 2, ordered by the logarithmic size of their radicals, allowing either sign when the equation is rearranged. Thus the last two coordinates both have logarithmic height tending to one in base \(Y\).

Write each integer \(n\) uniquely as \(\prod_{i\ge1} n_i^i\), with \(n_i\) the product of its primes of exact valuation \(i\). Specify dyadic bins for the \(n_i\), separating the value 1. Writing \(k_i=\lfloor\log_2 n_i\rfloor\), we have \(\sum i k_i\le\log_2 Y\). The number of possible profiles per coordinate is bounded by the cumulative partition function, \(\exp(O(\sqrt{\log Y}))\), and the number of nonempty layers is \(O(\sqrt{\log Y})\). Thus multiplying all unweighted dyadic endpoints costs only \(Y^{o(1)}\). The elementary partition bound follows, for example, by evaluating \(\prod_{j\ge1}(1-e^{-tj})^{-1}\) at \(t=1/\sqrt{\log Y}\) and summing its logarithmic series. The two possible orderings of the full-height coordinates cost a constant.

Along a sequence of boxes let \(A_j\) denote the limiting logarithmic radical mass of side \(j\), \(h_{ji}\) its limiting mass in layer \(i\), \(L=\sum A_j\), and \(D\) the limiting count exponent. Dyadic endpoints or actual radicals have the same limit for total mass. Pass to convergent subsequences for these bounded quantities, including each fixed layer as needed. Each side has mass at indices above \(K\) at most \(1/(K+1)+o(1)\). In particular \(0\le L\le1\), \(0\le D\le1\) by counting two coordinates or fixing all prime-exponent factors, and all displayed coordinates lie in the unit interval. Only the side totals and layers 1 to 6 occur in the certificate. We have, for each \(j\),

\[
 \sum_{i=1}^6 h_{ji}\le A_j,\qquad
 7A_j-\sum_{i=1}^6(7-i)h_{ji}\le1,\qquad
 D\le L-A_j .
\]

The last inequality follows by fixing the two other coordinates. Summing their possible factor choices costs the product of the unweighted dyadic lengths, up to \(Y^{o(1)}\).

## Analytic estimates used by the certificate

**Fourier estimate.** Independently choose on each side an integer \(e_j\in\{2,3,5\}\). Write \(F_j=\sum_{i\le6,e_j\mid i}h_{ji}\). Then \(6D+\sum_j F_j\le4L\). This is the fourth-moment argument of BBLT Proposition 3.1. To see it directly with exact layers, collect the chosen factors on one side into an \(e_j\)-th power \(v\) and the remaining factors into \(u\). Their respective sets have sizes at most \(Y^{F_j+o(1)}\) and \(Y^{A_j-F_j+o(1)}\). Allow all pairs. Each product has at most \(Y^{o(1)}\) representations by the divisor bound, and each side's original integer is included. With \(S(\theta)=\sum_{u,v}\exp(2\pi i\theta uv)\), put \(M=|U||V|\). Its second moment is \(\ll M Y^{o(1)}\). Cauchy–Schwarz on the \(u\)-sum bounds the fourth moment by \(|U|\) times the count of \(u(v-v')=u_1v_1-u_2v_2\). If the right side is nonzero, the four factors there cost \(M^2\), and \(u\) is a divisor of their difference. For each \(u\), a nonzero difference of two positive \(e_j\)-th powers has \(Y^{o(1)}\) representations, since the difference of their bases divides it and fixes at most one solution. The zero case costs \(M^{2+o(1)}\) with an admissible \(Y^{o(1)}\) loss. Thus the fourth moment is \(\ll |U|M^2Y^{o(1)}\). Interpolating the second and fourth moments and applying Hölder on three sides proves the stated estimate.

**Lattice estimate.** Select any layers from 1 to 6 on each side. Let \(F\) be their total mass and \(W\) their valuation-weighted mass. Then

\[
 D\le\max\{L-F,\ L-F+W-1\}.
\]

Fix all unselected factors. The remaining three products obey a primitive linear equation. The standard three-variable primitive lattice bound, with box lengths \(U,V,W'\) and primitive coefficients \(a',b',c'\), is \(\ll1+UVW'/\max(|a'|U,|b'|V,|c'|W')\). The denominator is \(\gg Y\) whenever the original box has a solution. The selected layers are in fixed finite number, so their weighted dyadic endpoints differ only by a constant factor. Exact prime valuations recover the selected factors from each product. This gives the claimed two alternatives. [BBLT, proof of Proposition 4.1](https://arxiv.org/pdf/2410.12234v2)

**Cubic and quartic equations.** Choose a permutation of \((3,3,3)\) or \((2,4,4)\). For branch indices \(e_j\) this gives \(D\le L-\sum_j\sum_{i\le6,e_j\mid i}h_{ji}\). Indeed fix all other factors. The remaining coordinates are powers with the indicated exponents. In the cubic case the uniform bound \(O_\epsilon(Y^\epsilon)\) follows from Heath-Brown's Theorem 1.3. The quartic case is proved in the next section. Erasing fewer layers weakens this bound, so these two signatures also justify the divisible-index subsets used in the numerical certificate. The verifier checks this condition on every positive dual weight. [Heath-Brown, Theorem 1.3](https://arxiv.org/html/2601.07817v1#S1)

**Characters modulo a divisor.** Select whole layers on one side. Let \(s\) be their unweighted mass and \(z\) a lower bound on the logarithm of the product of their powers. Let \(A,B\) be the radical masses of the other sides, \(M=A+B\). The bounds used are

\[
 D\le s+M-\tfrac12\min(z,M),\qquad
 D\le s+M-\tfrac25\{\min(A,z)+\min(B,z)\}.
\]

For the first bound assign the factor of mass \(h\) moment \(2\lfloor M/h\rfloor\) in the [character moment inequality](character-moments-for-abc.md). The sum of the reciprocal moments is at most one. Each saving is at least \((h/2)\min(1,z/M)\). For the second, allocate half the Hölder weight to each side, in proportion to its factor masses. If \(h\le z\), interpolation gives saving at least \((2\sqrt2-2)\min(h/2,zt)\) at reciprocal weight \(t\le1/2\). If \(h>z\), interpolation between the trivial bound and the second moment gives saving \(zt\) for \(0\le t\le1/2\). Summing the two sides and using \(\sqrt2-1>2/5\) gives the second inequality.

To handle arbitrarily high or extremely small layers, first fix every factor above a fixed index \(K\) on the free sides, at total cost at most \(2/(K+1)+o(1)\). Among the remaining finitely many factors, fix those of limiting mass zero at cost \(Y^{o(1)}\). All remaining moments can be chosen with bounded order on the subsequence, and interpolation or limits take care of integer endpoints. Send \(K\) to infinity to recover the stated savings. Factors on the modulus side may include all indices above 6. Their choice is charged at their total mass. If this side has full height, the modulus then has log size \(1-\sum_{\text{omitted}}i h_{ji}\). On the smaller side the tail alone has log size at least seven times its mass. No large exponent on the modulus side enters the kernel estimate for powers of characters.

## Uniformity of the quartic step

Permute the three coordinates and allow signs so that \(a+b=c\), with the square on the \(a\) side and quartics on the other two. After fixing the other layers the signed fourth-power-free part \(d\) of \(a^2bc\) is fixed. Write \(a^2bc=d v^4\), \(v>0\). With \(t=a/c\), \(w=v/c\) one has \(t^2(1-t)=d w^4\). Put

\[
 x=-d w^2/t,\qquad y=dw.
\]

Then \(y^2=x^3-dx\) and \(t=1-x^2/d\). A reduced ratio \(a/c\) recovers the primitive signed triple up to at most a global sign. The heights of \(x,y,d\) are \(O(\log(2Y))\) in the absolute logarithmic convention.

Over \(K=\mathbb Q(i)\), adjoining a fourth root of \(d\) identifies the elliptic curve with \(E_0:Y^2=X^3-X\) via \((x,y)\mapsto (x/d^{1/2},y/d^{3/4})\). Over \(K\) the 2-torsion of \(E_0\) is constant. The twist changes its Galois action by a 2-group, so its two-dimensional 2-torsion has a filtration by trivial one-dimensional quotients. The rational Kummer classes are unramified outside places dividing \(2d\) and infinity, by good reduction and étaleness of multiplication by two there. The dimensions of the corresponding degree-one cohomology groups with constant \(\mathbb F_2\) coefficients are \(O(1+\omega(|d|))\) by the fixed-field unit and class group bounds. The long exact sequences give the same bound for the Mordell–Weil rank. [Detailed Kummer argument](large-squarefree-kernels.md)

Let \(R=\operatorname{rad}(|d|)\). Every nontorsion rational point has nonzero \(y\). At \(p\mid d\) the valuation of its transported ordinate \(y/d^{3/4}\), normalized by \(v(p)=1\), has absolute value at least \(1/4\) since \(v_p(d)\in\{1,2,3\}\). Summing contributions to the heights of the ordinate and its inverse gives \(2h(y/d^{3/4})\ge(\log R)/4\). On the fixed curve \(h(Y)=3\widehat h(P)+O(1)\), by the usual height comparison for the symmetric pole divisor \(3[O]\). Thus every nontorsion point has canonical height \(\gg1+\log R\), using Northcott for the bounded-radical cases. Torsion is uniformly bounded by Northcott after transport to the fixed curve in degree at most four. The points being counted have canonical height \(O(\log(2Y))\).

Balls in the Mordell–Weil lattice of radius half its minimum distance are disjoint. The number of these points is bounded by a constant times

\[
 \bigl(1+C\sqrt{\log(2Y)/(1+\log R)}\bigr)^{C(1+\omega(|d|))}.
\]

This is \(Y^{o(1)}\) uniformly for \(|d|\le Y^4\). Indeed \(\omega(|d|)\ll1+\log R/\log(2+\log R)\). When \(\log R\le\sqrt{\log Y}\) the logarithm of the count is \(O(\sqrt{\log Y}\log\log Y)\). Otherwise \(\log(2+\log R)\gg\log\log Y\) and \(u\log(1+C/\sqrt u)\) is bounded on \(0<u\le4\), applied with \(u=\log R/\log Y\).

## Exact arithmetic certificate

Run the following command from the repository root with ordinary Python 3.

```sh
python3 notes/codex/check_exceptional_23_40.py notes/codex/exceptional-23-40-certificate.json.gz
```

The [verifier](check_exceptional_23_40.py) reconstructs the basic inequalities, the two- and four-way modulus alternatives, and both arms of every lattice inequality used by the tree. It checks that every branch is present. Each [certificate](exceptional-23-40-certificate.json.gz) leaf has nonnegative rational multipliers. The resulting weighted sum bounds \(D\) after every other variable is allowed its full interval \([0,1]\). The checker demands a strict upper bound less than \(23/40\) at every leaf. Its arithmetic is exact, independently of the search used to choose the tree and dual multipliers.

If a count exceeded the stated exponent by any fixed power, partition into boxes as above and take a subsequence with that excess. Its limiting coordinates obey every bound used by the tree. This contradicts the rational upper bound. Summing over dyadic largest coordinates, including bounded heights, proves the result.
