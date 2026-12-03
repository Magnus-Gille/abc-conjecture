# A lone middle prime, projective quartic roots and effective excluded strips

Research note, 3 December 2026. Baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Put
\[
 h(c)=c^8-32c^6+160c^4-256c^2+128,\quad X<c\le2X,\quad P<p\le2P,\quad P\asymp X^2.
\]
Here \(c\) is odd, \(p\) prime and an incidence means \(p^2\mid h(c)\). All results below allow the prime to hit just one seed.

With \(y=c^2-8\), the Pell argument below bounds incidences in a fixed direction \(\alpha=\sqrt{A/B}>0\) by \((1+U^2)P^{o(1)}\) when \(|y-\alpha p|\le U\), and gives an effective pointwise lower bound for this absolute error. A second result concerns the discriminant-\(512(14c^2+17)\) binary quadratic form attached to each hit. Its minimum positive denominator representing a square is \(\gg p^{3/17}\) pointwise and exceeds \(P^{15/74-\epsilon}\) outside \(o(X)\) incidences, while a denominator \(O(p)\) always exists. The number of isolated hits in the unrestricted central band remains open.

## Projective height of a quartic trace

Write \(Q(a,b)=a^4-4a^2b^2+2b^4\), and identify a finite residue \(s\bmod p^e\) with projective lifts \((a:b)\) with \((a,b)=1\), \(p\nmid b\) and \(a\equiv s b\bmod p^e\). Define their minimum height \(M_e(s)\) using \(H(a:b)=\max(|a|,|b|)\). Then
\[
 Q(4-2c^2,c^2)=2h(c).
\]
Thus an incidence specifies a root \(s=4/c^2-2\bmod p^2\) of \(Q(s,1)\). The residue is defined since \(h(0)=128\). The exhibited lift is primitive for odd \(c\).

For fixed \(0\le\gamma<3/16\), apart from \(o(X)\) incidences, **every** root \(s\) of \(Q(s,1)\) modulo the incident \(p^2\) has
\[
 M_2(s)>P^{5/8}(\log P)^\gamma .
\]
In particular this holds for the root supplied by the single seed. More quantitatively, with \(H=P^{5/8}(\log P)^\gamma\), the number of exceptions is
\[
 \ll_{\epsilon,\gamma} P^{1/2}(\log P)^{4\gamma-3/4+\epsilon}
          +P^{1/4+o(1)}.                                             \tag{1}
\]
For \(P^{1/2}\ll H\le P^{5/8}\) there is the independent bound \((1+H^4/P^2)P^{o(1)}\).

To prove this, each short lift yields a nonzero \(Q(a,b)=D y^2\), with \(D\) a signed squarefree integer. Since \(p^2\mid Q(a,b)\), it satisfies \(|D|\le |Q(a,b)|/p^2\le7H^4/P^2=T\), including when the valuation is odd and exceeds one. A fixed slope gives boundedly many such large primes by size. A prime gives at most eight incident seeds, since \(h\) has simple roots outside 2 and \(p^2>X\).

Every odd prime dividing \(D\) splits completely in \(L=\mathbf Q(\zeta_{16})^+\): the denominator is a unit at that prime by primitivity and monicity, \(Q(s,1)\) is the minimal polynomial of \(\zeta_{16}+\zeta_{16}^{-1}\), and it has discriminant a power of 2. Thus admissible signed \(D\) occupy \(O(T/(\log T)^{3/4})\) positions by the upper-bound sieve and the Mertens theorem for the classes \(\pm1\bmod16\).

For completeness, write \(z=a/b\) and \(w=y/b^2\). The quartic twist \(D w^2=z^4-4z^2+2\) maps by \((x,Y)=(z^2,zw)\) to \(D Y^2=x(x^2-4x+2)\), with bounded fibers. On the fixed elliptic curve over \(\mathbf Q(\sqrt D)\) this gives a point of canonical height \(O(1+\log H)\), using the rational x-coordinate \(z^2\). For any nontorsion anti-invariant point its x-coordinate is rational, say \(u/v\) reduced; its nonzero squarefree kernel \(D\) divides \(uv(u^2-4uv+2v^2)\). The naive/canonical height comparison on the fixed elliptic curve yields the lower bound \(\widehat h\ge\frac18\log |D|-O(1)\). Apply Northcott for uniform torsion over quadratic fields and for the finitely many remaining small twists. Lattice packing bounds each kernel's number of slopes by
\[
 O\big( (1+C\sqrt{\log(2H)/\log(2|D|)})^{r_D}\big),
\]
where \(r_D\) is the rational rank of the quadratic twist. The elementary 2-descent bound \(r_D\ll1+\omega(D)\) gives \(P^{o(1)}\) uniformly for \(|D|\ll P^C\). For \(\log(2|D|)\le\sqrt{\log P}\) the logarithm of this bound is \(O(\sqrt{\log P}\log\log P)\). Otherwise set \(v=\log(2|D|)\) and use \(\omega(D)\ll v/\log(2v)\), \(v\log(1+(\log P)/v)\ll\log P\). For \(|D|>P^{1/4}\) the packing estimate gives \(O(C_1^{r_D})\) slopes, and Smith's exponential rank moments over all quadratic fields plus Hölder give \(O_\epsilon(T/(\log T)^{3/4-\epsilon})\) slopes over the admissible kernels. The remaining kernels contribute \(P^{1/4+o(1)}\). These estimates and that use of Smith appear in the existing [collision note](abc_octic_collision_literature.md). The application here is to a single prime's arbitrary quartic root, with no second small octic root. [Smith, Theorem 1.1](https://arxiv.org/pdf/2207.05143#page=2) · [Le Boudec, §2.2](https://arxiv.org/pdf/1404.7738#page=6)

For the particular trace that comes directly from a seed, (1) is automatic with a stronger deterministic bound. With \(y_0=c^2\asymp p\), a primitive lift \((a,b)\) of \(y_0\bmod p^2\) of size at most \(\eta p\) would have \(|a-b y_0|<p^2\) for sufficiently small fixed \(\eta\), hence \(a=b y_0\), forcing \(|a|\ge y_0\). The fixed determinant-four Möbius map \(y_0\mapsto4/y_0-2\) and its inverse compare minimum projective heights up to absolute factors for odd primes. Thus \(M_2(\pm s)\asymp p\) unconditionally for the first sign pair. Estimate (1) supplies an additional restriction only for the other sign pair, which is \(\pm(s^2-2)/s\). The projective minimum modulo \(p\) is a different quantity. For a power-saving bound on the particular root modulo \(p\) via the divisor condition \(A\mid n z^4+3m^2\), including an independently strengthened logarithmic endpoint, see the [small-root literature note](abc_middle_small_roots_literature.md).

There is an elementary scale barrier. For every root of this quartic modulo \(p^2\), \(M_2(s)\ll p\) by the determinant-\(p^2\) lattice \(a\equiv sb\bmod p^2\). A nonzero vector of size at most \(2p\) from Minkowski cannot have both coordinates divisible by \(p\) for sufficiently large \(p\): its rescaling by \(p\) would give a nonzero bounded vector with \(p\mid Q(a/p,b/p)\), impossible by irreducibility. Removing any remaining content gives a primitive lift. The explicit lift \((4-2c^2:c^2)\) has height \(\asymp p\) in the central band. In the quadratic subfield an even sharper barrier holds. Every lift of \(r^2\equiv2\bmod p^2\) has \(0\ne |a^2-2b^2|\ge p^2\), hence height at least \(p/\sqrt3\), and Minkowski supplies the matching upper order. Qualitative small-root estimates on the quadratic projection do not rule out a central hit.

For any fixed nonconstant \(R\in\mathbf Q(c)\) with \(R(\theta)\) in the quartic subfield of \(K=\mathbf Q(\zeta_{32})^+\), where \(\theta=\sec(\pi/16)\), the rational degree is at least two. A degree-one Möbius map preserves the full degree-eight root field. For degree two, the involution \(\theta\mapsto-\theta\) gives \(R(\theta)=R(-\theta)\). Clearing denominators leaves a polynomial of degree at most four, so \(R(z)=R(-z)\) identically. Thus \(R(z)\) is a Möbius function of \(z^2\). Its reduced height at integers \(c\) is \(\asymp_R c^2\), by the resultant bound on cancellation. In general a fixed rational map of degree \(d\) has height \(\asymp_R c^d\) on integral inputs. The explicit projection already has the lowest possible rational degree. Selecting a shorter representative after reduction modulo \(p^2\) would require an additional argument.

The minimum degree of a rational function sending \(\theta\) to a given conjugate is also exact. The final column gives the corresponding minimum degree for a rational function taking the value \(\sigma_k(\theta)/\theta\).

| \(k\) with \(\sigma_k(\theta)=\sec(k\pi/16)\) | Reduced rational function \(R_k(x)\) | Minimum degree | Minimum degree for the ratio |
|---:|---|---:|---:|
| 1 | \(x\) | 1 | 0 |
| 3 | \(-x^3/(3x^2-4)\) | 3 | 2 |
| 5 | \(2(3x^2-4)/(x(x^2-2))\) | 3 | 4 |
| 7 | \(-(x^4-12x^2+16)/(x(3x^2-4))\) | 4 | 4 |

The remaining four embeddings send these outputs to their negatives. For \(R_k=N_k/D_k\), subtract \(D_k(x)x^k\) from \(N_k(x)x^k T_k(1/x)\). The four differences are respectively \(0,0,-h(x),4(x^2-2)h(x)\). Hence the displayed functions give the conjugates. Taking \(R_k(x)/x\) gives reduced functions of the stated ratio degrees. For any one of these reduced functions of degree \(d\le4\), a competing expression of smaller degree would give a cross-multiplied polynomial of degree at most \(2d-1<8\) vanishing at \(\theta\). It must vanish identically, impossible for two rational functions of different degree. In particular only the sign involution preserves the order of the input's height under a fixed rational transformation. The nontrivial ratio of lowest degree already has height of order \(X^2\) on positive integers \(c\asymp X\).

## An effective forbidden neighborhood of a rational slope

Let \(A,B>0\) be coprime integers, \(D=\max(A,B)\), and put
\[
 z=A(c^2-8)-Bp,\qquad G_A(Z)=Z^4-224A^2 Z^2-1792A^3 Z-3968A^4.
\]
Then \(G_A(z+Bp)=A^4h(c)\). At an incidence the two numbers
\[
 u=G_A(z)/p,\qquad m=[G_A(z)+Bp G'_A(z)]/p^2
\]
are integral. Forming \(J=4Bu-zm\) cancels the leading derivative term and gives
\[
 J={B\over p}\{4G_A(z)-zG'_A(z)\}-{zG_A(z)\over p^2}.              \tag{2}
\]
In particular
\[
 |J|\ll {D^3z^2+D^4|z|+D^5\over p}
   + {|z|^5+D^2|z|^3+D^3z^2+D^4|z|\over p^2}.
\]
There is an absolute \(\eta>0\) such that, for all sufficiently large \(p\), no incidence satisfies
\[
 D\le\eta p^{1/5},\quad
 |A(c^2-8)-Bp|\le\eta\min(p^{2/5},p^{1/2}D^{-3/2}).              \tag{3}
\]
Indeed these inequalities force \(|J|<1\) and hence \(J=0\). For the mixed terms one can use weighted arithmetic-geometric means between \(D^3z^2/p,D^5/p\), and between \(|z|^5/p^2,D^5/p^2\). Now \(4B G_A(z)=zmp\), so \(z\mid4B G_A(0)\) when \(z\ne0\). Since \((z,A)=(Bp,A)=1\), this implies \(z\mid 15872 B\). For \(z=0\), use the same ensuing bound \(|z|\ll D\). As \(G_A(z)\ne0\) (the shifted quartic defining \(c^2\) is irreducible), its divisibility by \(p\) forces \(p\ll D^4\), incompatible with (3) for all sufficiently large \(p\). For fixed \(A,B\), (2) also excludes \(|z|\le\eta' p^{2/5}\) with any fixed \(\eta'<1\) once \(p\) is large enough in terms of \(A,B,\eta'\). Constants follow from the displayed integral polynomial.

For slopes \((c^2-8)/p\) in a fixed compact positive interval, the total real length removed by the union of (3) is \(O(p^{-8/15})\). For each \(A\) there are \(O(A)\) possible \(B\asymp A\); the slope radius is \(O(p^{-1}A^{-1}\min(p^{2/5},p^{1/2}A^{-3/2}))\). Sum first over \(A\le p^{1/15}\), then over \(A>p^{1/15}\). This measure calculation only delineates the reach of the strips. It gives no equidistribution for the actual incidences.

The companion auxiliary-curve argument treats a larger radius for fixed coefficients using Siegel. Formula (3) provides an effective elementary strip with variable coefficients. Neither estimate counts the remaining isolated primes in the full band.

## Algebraic directions for a lone hit

In this section write \(y=c^2-8\), \(g(y)=y^4-224y^2-1792y-3968=h(c)\), so \(y\asymp p\). Let \(\alpha>0\) be algebraic of degree \(d\). For every fixed \(\beta<1-d/2\), only finitely many central hits satisfy
\[
 |y-\alpha p|\le p^\beta.                                             \tag{4}
\]
For a quadratic irrational this gives finiteness at each width \(p^{-\epsilon}\), and for a cubic irrational it gives finiteness at each width \(p^{-1/2-\epsilon}\). For a pure quadratic slope there are stronger fixed-width and growing-width conclusions below.

Let \(f_\alpha(Y,V)\in\mathbf Z[Y,V]\) be the homogenization of the primitive minimal polynomial of \(\alpha\). Under (4) it is \(O(p^{d-1+\beta})\) by separability. Fix \(n\) large and \(N\) with \(n<N<2n\), for instance \(N=\lfloor 3n/2\rfloor\). We construct a nonzero \(F\in\mathbf Z[Y,V]\) of total degree at most \(N\). For \(0\le j<n\) make the coefficient of \(V^j\) in \(F\), regarded as a polynomial in \(Y\), divisible by \(g(Y)^{\lceil(n-j)/2\rceil}\). Then \(p^n\mid F(y,p)\) on all hits. In degree at most \(N\), these linear conditions have codimension at most
\[
 \sum_{j=0}^{n-1}\min(N-j+1,4\lceil(n-j)/2\rceil)
   =n^2-\tfrac12(2n-N)^2+O(n).
\]
For each homogeneous part of degree \(r\ge n\), also require divisibility by \(f_\alpha(Y,V)^{k_r}\), where \(k_r=\lfloor(r-n)/(1-\beta)\rfloor+1\). This imposes at most \(d\sum_{r=n}^N k_r=d(N-n)^2/(2(1-\beta))+O_d(N)\) further linear conditions. The dimension remaining is at least
\[
 (N-n)^2\left(1-\frac d{2(1-\beta)}\right)+O_d(n)>0.
\]
Choose a nonzero integral \(F\) after clearing denominators. Every homogeneous summand on (4) is \(O(p^{r-(1-\beta)k_r})=o(p^n)\) for \(r\ge n\), and the lower-degree terms are also \(o(p^n)\). Thus \(F(y,p)=0\) for every sufficiently large hit in this strip. Substituting \(Y=c^2-8\) preserves a nonzero polynomial. The single-curve finiteness lemma below completes the proof. This construction extends the rational-slope integral-readout method of the [quadratic chart note](abc_middle_quadratic_charts.md).

**Boundary of this construction.** The above coefficientwise method has an exact obstruction at the critical real width. Suppose \(d\ge2\), \(C>0\), and \(F(Y,V)\in\mathbf Q[Y,V]\) satisfies the displayed coefficientwise divisibilities for a fixed \(n\). Suppose also \(F(Y,V)=O(V^n)\) uniformly on the full real strip \(|Y-\alpha V|\le C V^{1-d/2}\), \(V\to+\infty\). If \(\alpha\) has nonzero trace, then \(F\) is a scalar multiple of \(V^n\). The same holds for all cubic irrationals, including trace-zero cubics.

Indeed write the homogeneous parts as \(V^r f_r(Y/V)\) and take \(Y=\alpha V+t V^{1-d/2}\) with \(|t|\le C\). At each power of \(V\) exceeding \(n\) its coefficient, a polynomial in \(t\), must vanish. Distinct derivative orders have distinct powers of \(t\). Thus \(f_{n+j}\) vanishes to order at least \(\lceil2j/d\rceil\) at every conjugate of \(\alpha\), for \(j>0\). Let \(n+j\) be the highest total degree, with \(j>0\). In this top part a monomial \(Y^i V^{n+j-i}\) with \(i>j\) is allowed only if \(i\ge4\lceil(i-j)/2\rceil\), because its entire coefficient of that power of \(V\) has degree at most \(i\). It follows that \(i\le2j\), that \(i=2j\) is forbidden for odd \(j\), and that \(i=2j-1\) is forbidden for even \(j\). A nonzero top part must therefore have even \(j\le n\), \(d\mid2j\), and be a scalar multiple of the monic minimal polynomial to the power \(2j/d\). If the trace is nonzero its next coefficient contradicts the forbidden \(i=2j-1\). With total degree at most \(n\), the coefficientwise divisibilities allow only a scalar multiple of \(V^n\).

For trace-zero cubics write the minimal polynomial as \(M(T)=T^3+uT+v\), \(v\ne0\), and scale the top part to \(f_{n+j}=M^m\), \(m=2j/3\). Then \(j\) is a positive multiple of six. Because \(g\) has zero cubic coefficient, the upper term forces no contribution one degree lower in its minimal multiples. Thus \(f_{n+j-1}\) has degree at most \(2j-2\), while it must be divisible by \(M^m\) of degree \(2j\), so it is zero. Put \(a_2=-224\), the quadratic coefficient of \(g\). In \(f_{n+j-2}\) the coefficients at \(T^{2j-2},T^{2j-3},T^{2j-5}\) are forced respectively to be \(j a_2/2,0,(j-2)m v a_2/2\). For the first, the column \(V^{n-j}\) has top coefficient one and is exactly \(g^{j/2}\). The second column \(V^{n-j+1}\) has zero top and next homogeneous coefficients and minimum admissible \(Y\)-degree \(2j\), hence vanishes. For the third, the column \(V^{n-j+3}\) is \(g^{(j-2)/2}\) times a polynomial of degree at most one with leading coefficient \(mv\); the next coefficient of the entire column vanishes. Meanwhile \(f_{n+j-2}\) has degree at most \(2j-2\) and is divisible by \(M^{m-1}\) of degree \(2j-3\); its two highest coefficients force \(f_{n+j-2}=(j a_2/2)T M^{m-1}\). Comparing the third indicated coefficient gives \((j-2)m=j(m-1)\), incompatible with \(m=2j/3\). This obstruction concerns a single polynomial bounded on the entire real strip under the specified divisibility filtration. It gives no lower bound for the actual number of hits in the critical strip.

**Single-curve finiteness lemma.** Let \(B(c,p)\in\mathbf Q[c,p]\) be nonzero. There are finitely many central pairs \((c,p)\) with \(B(c,p)=0\), \(p^2\mid h(c)\). In fact primality is unnecessary. To see this, include \(w=h(c)/p^2\) as an affine coordinate before normalizing the components of the graph over \(p\ne0\) and taking their closures. Singular points and intersections of distinct conjugate components contribute finitely many pairs. Infinitely many smooth integral points on a geometrically integral component defined over \(\mathbf Q\) force genus zero and at most two geometric places at infinity by Siegel. A subsequence with \(c,p\to\infty\) converges in the real projective normalization to a common pole. With just one puncture, or two Galois-conjugate punctures, write \(m,n>0\) for the pole orders of \(c,p\) there, equal within each conjugate pair. The central size bounds force \(n=2m\). At a finite zero of \(p\) of order \(e\), the regularity of \(w\) and separability of \(h\) give \(\operatorname{ord}(dc)\ge2e-1\ge e\). On a genus-zero curve \(dc\) has only \(m-1\) zeros in the one-puncture case, or \(2m\) in the two-conjugate-puncture case. The finite zeros of \(p\) have total orders \(n\) or \(2n\), respectively, impossible. With two rational punctures the normalization is \(\mathbf P^1\). A parameter \(t\) with its simple zero and pole at these punctures and its inverse both belong to the normalized affine coordinate ring and are integral over the original coordinate ring. Clearing denominators in their two fixed monic integral equations bounds the denominators of both rational numbers \(t,t^{-1}\) uniformly on integral points, giving finiteness. This is the pole argument independently checked in the [quadratic chart note](abc_middle_quadratic_charts.md).

### A uniform Pell bound at square-root directions

Fix \(A,B\in\mathbf Z_{>0}\) and \(\alpha=\sqrt{A/B}\). Write \(1\le U\ll P\) for an absolute width in \(y\). Then
\[
 \#\{(c,p)\text{ central hits}:|y-\alpha p|\le U\}
       \ll_{A,B,\epsilon}(1+U^2) P^\epsilon .                       \tag{5}
\]
In particular a width \(U=P^{1/4-\epsilon}\) costs \(o(X)\) incidences. At every fixed width \(U\), there are only finitely many hits over all dyadic scales. Both conclusions apply to genuine quadratic irrational directions such as \(\sqrt2\). Shifting the center from \(c^2-8\) to \(c^2\) changes a fixed or growing width by at most eight.

Put \(L=B y^2-A p^2\), so \(|L|\ll_{A,B}pU\). The integer
\[
 k=\frac{L^2-224B L-1792B^2 y-3968B^2}{p^2}
\]
is \(O_{A,B}(1+U^2)\) since the numerator modulo \(p^2\) is \(B^2 g(y)\). On expanding, \(p^2\) solves the quadratic equation
\[
 A^2(p^2)^2+(-2AB y^2+224AB-k)p^2+B^2g(y)=0.
\]
Write \(b=AB\), \(a=4bk\), \(e=7168b^2\), \(f=(224b-k)^2+15872b^2\). Its discriminant is a square
\[
 W^2=a y^2+e y+f,
 \qquad W=2A^2p^2-2b y^2+224b-k.
\]
For \(k\ne0\), this yields the fixed-norm equation
\[
 u^2-4a W^2=\Delta(k),\quad
 u=2a y+e,\quad
 \Delta(k)=e^2-4af=-16b(k-128b)(k^2-320bk+25088b^2).
\]
The only rational zero of this discriminant is \(k=128b\). At this value \(4a=2048b^2\) is nonsquare, forcing \(u=W=0\), impossible for \(y>0\). At \(k=0\) the square condition reduces to \(W^2=512b^2(14c^2+17)\), impossible by its odd 2-adic valuation.

For all remaining \(k\), the number of possible \((u,W)\) of polynomial size in \(P\) is \(P^{o(1)}\), uniformly for polynomial-sized integral parameters. If \(4a\) is square this follows by factoring a difference of squares. Otherwise \(u+W\sqrt{4a}\) is an algebraic integer in a quadratic field with nonzero norm \(\Delta(k)\). There are at most \(\tau(|\Delta(k)|)\) integral ideals of that norm: the split case contributes at most one more than the rational prime exponent, and inert or ramified factors contribute at most one choice. Generators of one such ideal differ by units. In an imaginary quadratic field there are at most six units. In a real quadratic field a nontorsion positive absolute unit value is either at least \((1+\sqrt5)/2\) or at most its reciprocal, by its quadratic trace and norm. The allowed absolute values of either embedding range from \(P^{-O(1)}\) to \(P^{O(1)}\) since the norm is a nonzero integer. Hence at most \(O(\log P)\) generators can occur per ideal, with an absolute constant for bounded polynomial exponents. The integer \(u\) determines \(y\), hence at most one positive \(c\), and the quadratic equation gives at most two positive \(p\). This proves (5). For fixed \(U\), each of the finitely many \(k\) yields a nonzero fixed plane curve in \((c,p)\); apply the single-curve lemma for the stronger assertion of finiteness without a height bound.

The rational-direction results in the [quadratic chart note](abc_middle_quadratic_charts.md) give more for rational \(\alpha\). Bound (5) covers a different set of directions and does not sum to an estimate over the full interval of possible \(y/p\).

**Effective gap.** The above pure-quadratic absolute error must in fact grow. For all sufficiently large hits,
\[
  1+|y-\sqrt{A/B}\,p|\gg_{A,B}
       \frac{(\log p)^{1/18}}{\sqrt{\log\log p}},
                                                                    \tag{6}
\]
with effective constants once the central comparability constants are specified. Write \(W^2=a c^4+d c^2+e_0\) by substituting \(y=c^2-8\) in the preceding conic. Here \(d=e-16a\), \(e_0=(k-96b)^2-512b^2\ne0\), and \(d^2-4a e_0=\Delta(k)\ne0\). The point \(x=a c^2,V=a c W\) on
\[
 V^2=x^3+d x^2+a e_0 x
\]
is integral. The cubic discriminant is \((a e_0)^2\Delta(k)\ll_b K^9\), where \(K=2+|k|\). Passing to \(x'=9x+3d,V'=27V\) gives integral short Weierstrass coefficients \(27(3ae_0-d^2),27(2d^3-9da e_0)\), of polynomial size in \(K\), and multiplies the cubic discriminant by \(9^6\). The explicit estimate of Hajdu and Herendi gives \(\log(2+|x'|)\ll_b K^9(\log K)^9\): its first parameter is \(O_b(K^{9/2}(\log K)^4)\), and the logarithm of its second parameter is \(O_b(\log K)\). Since \(a\ne0\), recover \(c\) from \(x\). Finally \(K\ll_b(1+|y-\sqrt{A/B}p|)^2\) in the central band. To invert the height bound, first split off absolute errors greater than \(\log p\), for which (6) is immediate. The remaining logarithmic factor is at most \(O(\log\log p)\). [Hajdu and Herendi, Theorem 1](https://math.unideb.hu/sites/default/files/inline-files/ellracuj.pdf#page=2) · [Journal publication](https://doi.org/10.1006/jsco.1997.0181)

## Which small denominators can represent a square?

For any central hit put \(m_0=h(c)/p^2\), \(v=y^2-112\), \(N=v^2-h(c)=1792y+16512=128(14c^2+17)>0\). Consider the integral binary quadratic form
\[
 K(A,B)=p^2 A^2-2v AB+m_0B^2.
\]
Its discriminant is \(4N\asymp p\). Although it represents squares at \(B=0\), the following bounds concern positive denominators and arbitrary integral numerators.

* There is a computable \(\eta>0\), depending only on the central comparability constants, such that no sufficiently large hit has \(K(A,B)\) square for any \(1\le B\le\eta p^{1/6}\).
* For any fixed \(\epsilon>0\), the number of hits admitting some square with \(1\le B\le P^{5/26-\epsilon}\) is \(o(X)\).

The second statement concerns a property of the lone hit. It does not assert that every hit has such a small-denominator representation. It is also separate from the [selected projective root bound modulo \(p\)](abc_middle_small_roots_literature.md).

First divide out any common factor of \(A,B\). This divides the value by a square, so the resulting square root is again integral. Suppose \(K(A,B)=r^2\), \(r\ge0\). We have
\[
 (Bv-Ap^2)^2-r^2p^2=B^2N.
\]
Since \(v_2(N)=7\), \(r=0\) is impossible. Put \(e=|Bv-Ap^2|-rp>0\). Then
\[
 e(e+2rp)=B^2N,\qquad re\ll B^2 .
\]
Let \(\sigma=\operatorname{sgn}(Bv-Ap^2)\) and set
\[
 F_b(Z)=(Z^2-16512 b^2)^2-112\cdot1792^2 b^4-\sigma\cdot1792^2 b^3 Z.
\]
It has no rational root when \(b\ne0\): such a root gives a rational \(y_0=((Z/b)^2-16512)/1792\) satisfying \(y_0^2-112=\sigma Z/b\), hence \(g(y_0)=0\), whereas \(g\) is irreducible. From the two displayed identities and \(v=y^2-112\),
\[
 F_B(e)+rp F'_B(e)\equiv0\pmod {p^2}.
\]
In particular \(p\mid F_B(e)\). For \(m=F_B(e)/p\), \(n=(m+rF'_B(e))/p\) the integer \(J=4rm-en\) satisfies
\[
 J=\frac r p(4F_B(e)-e F'_B(e))-\frac{eF_B(e)}{p^2}.
\]
The estimate \(re\ll B^2\) gives \(|J|\ll B^6/p+B^{10}/p^2\). For \(B\le\eta p^{1/6}\) this forces \(J=0\) at large \(p\). If \(e\) exceeds a sufficiently large constant times \(B\), then \(F_B(e)>0\) and \(4F_B(e)-eF'_B(e)<0\), since the latter's quadratic coefficient is \(-66048B^2\). This would give \(J<0\). Thus \(e\ll B\), and \(p\mid F_B(e)\ne0\) gives \(p\ll B^4\), a contradiction. This proves the first assertion.

### Average over denominators

For clarity take a dyadic denominator shell \(D<B\le2D\), \(D\le P^{1/5-\epsilon'}\) with fixed \(\epsilon'>0\). Write \(V=1+D^6/P\). In this shell the number of hits with square value is
\[
 \ll (D V^2+D^2\sqrt V)P^{o(1)} .                                   \tag{7}
\]
Summing dyadically proves the stated \(5/26\) cutoff. Normalize the small prime 2 by setting \(d=(B,2)\), \(b=B/d\), \(E=e/d\), \(\lambda=2/d\). If \(d=2\), then \(e\) is even by the product identity. We have
\[
 E(E+\lambda rp)=b^2N,\qquad (r,b)=(\lambda,b)=1.
\]
The coprimality with \(r\) uses \(K(A,B)\equiv p^2 A^2\bmod B\) and \(p>B\). Redefine
\[
 m=F_b(E)/p,\quad n=(m+(r/d)F'_b(E))/p,\quad J=2\lambda r m-En.
\]
These quantities are integers by homogeneity, oddness of \(p\) and \(4\mid F'_b(E)\). The preceding congruences imply
\[
 b^2\mid H(E),\qquad H(Z)=(n Z+J)^2+4\lambda^2r^2J Z^3.            \tag{8}
\]
Indeed \(n F_b(E)=m^2+(r/d)mF'_b(E)\), and we use \(F_b(E)\equiv E^4\), \(F'_b(E)/d\equiv (4/d)E^3\bmod b^2\) followed by \(2\lambda r m=En+J\). The derivative congruence with \(d=2\) holds coefficientwise.

Since \(p\mid F_b(E)\ne0\) and \(D^4=o(P)\), we may assume \(E\) exceeds any fixed multiple of \(D\) by increasing the lower bound on \(P\). The sign test above gives \(J<0\). In a dyadic shell \(E\asymp S\), we have \(D\ll S\ll D^2\) and
\[
 r\ll D^2/S,\qquad |n|\ll D^2 S^2/P,\qquad 1\le|J|\ll D^4 S/P.
\]
These follow directly from the formulas and \(D^4\le P\). Thus the number of possible \((r,n,J)\) in one shell is \(O(V^2)\): multiplying the range lengths gives \(O(D^6/P+D^8S^2/P^2)\), with the first term allowing \(n=0\).

For fixed parameters with
\[
 \delta=\operatorname{disc}(H)
 =16\lambda^2r^2J^4(n^3-27\lambda^2r^2J^2)\ne0,
\]
there are at most \(D P^{o(1)}\) allowable pairs \((b,E)\). To see this, factor \(b=b_0 b_1\), assigning the full powers of primes dividing \(E\) to \(b_0\). The product identity gives \(b_0^2\mid E\) since \((\lambda rp,b)=1\). Consequently \(b_0^4\mid m\), \(b_0^3\mid n\), \(b_0^4\mid J\) by the displayed polynomials. Thus \(b_0\) has only \(P^{o(1)}\) choices. Modulo \(b_1^2\) one has
\[
 p\equiv-E/(\lambda r),\quad
 m\equiv-\lambda rE^3,\quad
 n\equiv-\lambda^2 r^2 E^2,\quad
 J\equiv-\lambda^2 r^2 E^3 .
\]
In particular \((nJr\lambda,b_1)=1\). The variable \(E/b_0^2\) ranges in an interval of length \(O(D^2/b_0^2)=O(b_1^2)\). For each \(b_1\), the count is bounded by a constant times the number of roots of \(H\) modulo \(b_1^2\).

For any odd prime \(\ell\mid b_1\), \(H\bmod\ell\) has no triple root. A multiple root \(t\) has \(t(nt+J)\ne0\), and \(H(t)=H'(t)=0\) forces \(nt=-3J\). This is impossible for \(\ell=3\). Otherwise the second derivative is \(-2n^2/3\ne0\) at that root. At \(\ell=2\), use the reciprocal polynomial \(z(n+Jz)^2+4\lambda^2r^2J\), reducing to \(z(1+z)^2\) and preserving the nonzero discriminant. All relevant roots are units there. In the case of a double root, Hensel splits the cubic over \(\mathbf Z_\ell\) into coprime linear and quadratic factors, up to a unit. The quadratic's discriminant has \(\ell\)-valuation at most that of \(\delta\). Completing the square in the quadratic bounds the number of lifts modulo \(\ell^{2j}\) by \(O(\sqrt{\gcd(\ell^{2j},\delta)})\), with an absolute constant also at 2; simple roots lift uniquely. Consequently the sum of the root bounds over \(b_1\ll D/b_0\) costs \((D/b_0)P^{o(1)}\). Indeed \(\sqrt{\gcd(b_1^2,\delta)}\le\gcd(b_1,|\delta|)\), whose unrestricted sum is at most \(O((D/b_0)\tau(|\delta|))\), and all factors \(O(1)^{\omega(b_1)}\) are \(P^{o(1)}\).

If \(\delta=0\), then \(n=3s^2\), \(|\lambda rJ|=s^3\) for a positive integer \(s\). This allows \(O(\sqrt V P^{o(1)})\) parameter triples. For each one, count \(E\ll D^2\) directly. Each \(H(E)\ne0\) gives \(P^{o(1)}\) divisor choices for \(b\) by (8). When \(H(E)=0\), \(m^2=-JE^3\), hence \(E\mid m\) and \(E\mid F_b(0)=-87015424 b^4\). Counting \(b\) first gives \(D P^{o(1)}\) such pairs in total, independently of the parameter choices. Finally, for every surviving pair \((b,E)\), the fixed nonzero \(F_b(E)\) has boundedly many prime divisors \(p\asymp P\) by size. Each such prime has at most eight incident seeds. This proves (7).

The size gap at issue has a deterministic upper end. Every sufficiently large central hit admits a representation of a square with \(1\le B\ll p\). Indeed \(p\nmid v\) for all sufficiently large hits: otherwise \(g(y)\) and \(y^2-112\) would share a root modulo \(p\), while they are coprime over \(\mathbf Q\). By a determinant-\(p\) lattice choose a nonzero vector \((s,t)\) of size \(O(\sqrt p)\) with \(s\equiv v t\bmod p\); neither coordinate can vanish for large \(p\). Set
\[
 B=2st,\qquad A=\frac{2st v-s^2-Nt^2}{p^2},\qquad
 r=\frac{Nt^2-s^2}{p}.
\]
All are integral since the numerator of \(A\) equals \(t^2 h(c)-(s-vt)^2\). Substitution gives \(K(A,B)=r^2\), and one may negate \(A,B\) simultaneously to arrange positive denominator. Thus (7) leaves denominators between the proven lower threshold and order \(p\).

### A stronger bound from a single quartic curve

The same parameters satisfy an exact equation, giving the stronger conclusions
\[
 B\gg p^{3/17}\quad\text{pointwise},\qquad
 \#\{\text{hits with some }B\le P^{15/74-\epsilon}\}=o(X).
                                                                    \tag{9}
\]
Here the first bound has effective central-band constants. To prove the second, take a shell \(B\asymp D\) with \(D\le P^{1/4-\eta}\), \(\eta>0\). Put \(R=\lambda^2r^2\), \(C_2=-33024\), \(C_3=-\sigma\cdot3211264\), \(C_4=-87015424\). The polynomial from the descent is \(F=E^4+C_2 b^2 E^2+C_3 b^3 E+C_4 b^4\), with derivative in \(E\). Eliminating \(m\) from the identities defining \(n,J\) gives
\[
 \mathcal C(b,E)= R\{ n(4F-EF')-J F'\}-(En+J)^2=0.
\]
As before, \(E/b\) tends uniformly to infinity because \(p\mid F\ne0\) while \(b^4=o(P)\). Thus \(F,F'>0\), \(n>0\) and \(J<0\). Since \(E(E+\lambda rp)=b^2N\) with \(N\asymp p\) and \(E\ll D^2=o(p)\), this also gives
\[
 E\asymp D^2/r,\qquad n\asymp V_0/r^2,\qquad
 |J|\asymp V_0/r,\qquad 1\le r\ll\sqrt{V_0},\qquad V_0=D^6/P.
                                                                    \tag{10}
\]
Indeed \(n\asymp rE^3/P\), and the quadratic coefficient of \(4F-EF'\) gives \(|J|\asymp rD^2E^2/P\) by the displayed formula for \(J\), with \(E F/P^2\) no larger since \(D^4=o(P)\). The factors of two from normalization are bounded. Hence \(O(V_0^2)\) triples \((r,n,J)\) are possible by summing \(O((V_0/r^2)(V_0/r))\) over \(r\); values below one give an empty range.

For each triple, \(\mathcal C\) is irreducible over \(\mathbf Q\). Its highest ordinary homogeneous part is \(R n b^2 Q(E,b)\) with \(Q=2C_2 E^2+3C_3 bE+4 C_4b^2\). The quadratic discriminant \(2^{27}\cdot3\cdot11\cdot193\) is nonsquare. Thus a rational line factor must be vertical, incompatible with the nonzero constant coefficient \(-4RJ\) of \(E^3\). A rational factorization into two conics forces one conic to have leading part proportional to \(b^2\). Such a conic either depends on \(b\) alone, also impossible, or is a polynomial graph \(E=q(b)=u b^2+v_1 b+w\), with \(u\ne0\). Setting the three leading coefficients of \(\mathcal C(b,q(b))\) equal to zero gives successively
\[
 u=\frac{C_2n}{2J},\quad v_1=\frac{3C_3}{2C_2},\quad
 w=-\frac{4C_2^3J^2R+C_2^3 n^3-16C_2 C_4 J^2R+18C_3^2J^2R}
          {4 C_2^3 J R n}.
\]
At these values the coefficient of \(b^3\), up to a sign depending on \(C_3\), is
\[
 \frac{802816(45008 J^2R+238521 n^3)}{79507J}\ne0
\]
since \(n,R>0\). This excludes the last possible rational factorization.

If \(\mathcal C\) is geometrically reducible, Bézout bounds its rational points uniformly by intersecting distinct conjugate components. Otherwise homogenize and use the rectangular integral-point bound with sides \(1,O(D),O(D^2)\). The monomial \(E^3\) gives \(T\gg D^6\) in that theorem. The count is \(O_\epsilon(D^{1/3+\epsilon})\) per triple, uniformly in its coefficients. Each \((b,E)\) gives boundedly many primes by \(p\mid F_b(E)\ne0\), and at most eight seeds per prime. Thus the shell count is \(D^{1/3+o(1)} V_0^2\); its exponent for \(D=P^\gamma\) is \((37/3)\gamma-2\), yielding (9). [Browning and Heath-Brown, equation (3)](https://arxiv.org/pdf/math/0506497#page=2)

Even a hypothetical bound of one contributing point for each possible \((r,n,J)\) would only give \(O(V_0^2)\) from this parameter count. Once \(D\ge P^{5/24}\), that upper estimate reaches \(P^{1/2}\). Passing that value by this argument would also require arithmetic savings in the parameter triples, not only sharper bounds for points on individual curves.

For the pointwise part, the same polynomial graph supplies a rational approximation with controlled denominator. Set \(t=n/|J|\), \(z=n^3/(RJ^2)>0\). Thus \(t\asymp 1/r\), \(z\asymp V_0/r^6\), \(u\asymp t\), \(|w|\ll(1+z)/t\). When \(b\ll (1+z)/t\), (10) already implies \(b\ll V_0^3\). Otherwise take \(b\) larger than a sufficiently large constant times \((1+z)/t\). Substitution of the displayed \(u,v_1,w\) shows that the cubic \(\mathcal C(b,q(b))\) has leading coefficient of absolute value \(\asymp R|J|(1+z)\). Its other three coefficients are bounded respectively by constants times
\[
 R|J|(1+z)/t,\qquad R|J|(1+z)^2/t^2,\qquad R|J|(1+z)^2/t^3.
\]
In particular \(0<|\mathcal C(b,q(b))|\ll R|J|(1+z)b^3\). Also \(E\asymp t b^2\), \(q(b)=u b^2+O(b)\). In the divided difference of \(\mathcal C\) at \(E,q(b)\), the cubic and leading quadratic terms combine to
\[
 -4RJ\{E^2+(E+q(b))(q(b)-u b^2)\}.
\]
The remaining terms are \(-n^2(E+q(b))+3Rn C_3 b^3-2R J C_2 b^2-2nJ\). Dividing them by \(R|J|t^2b^4\) gives \(O(z/(t b)^2+1/(t b)+1/(t b)^2+z/(t b)^4)\). The error can thus be made smaller than half the main term by the preceding condition on \(b\). Since \(\mathcal C(b,E)=0\), this proves
\[
 0<|E-q(b)|\ll (1+z)/(t^2 b).
\]
The rational \(q(b)\) has denominator dividing a fixed integer multiple of \(|J|Rn\). The left hand side is therefore at least a constant times \(1/(|J|Rn)\). It follows that
\[
 b\ll |J|^3 R/n+|J|n^2\ll V_0^2r+V_0^3/r^5\ll V_0^3.
\]
Consequently \(D\ll(D^6/P)^3\) and \(D\gg P^{3/17}\). For this pointwise conclusion one can restrict throughout to \(D\le P^{1/5}\), since larger denominators already satisfy it.

The denominator has a direct interpretation. For a reduced pair \((s,t)\) with \(p\nmid st\) and \(s\equiv v t\bmod p\), the construction above gives a reduced denominator between \(|s t|/\gcd(s,N)\) and twice this quantity. Indeed the unnormalized numerator \(A=(2st v-s^2-Nt^2)/p^2\) has \(\gcd(A,s)=\gcd(N,s)\) and \(\gcd(A,t)=1\). Conversely, given a reduced square representation with \(B<p\), take a signed reduced fraction \(s/t=\sigma e/B\). The defining identity recovers \(A/B=(2st v-s^2-Nt^2)/(2st p^2)\) and \(s\equiv tv\bmod p\). Here \(p\nmid e\) because \(p\nmid BN\) at sufficiently large hits. This explains the role of the common divisor in (9). When \(\gcd(s,N)=1\), the fixed nonzero quartic norm \(F_t(s)\equiv0\bmod p\), with \(\sigma=+1\) in that polynomial, already forces \(|st|\gg p^{1/4}\). The new exclusion addresses reduced denominators even when the numerator shares factors with \(128(14c^2+17)\).

Equivalently as a necessary condition, take any divisor \(d_0\) of \(N\) and any nonzero integers \(s_0,t_0\) prime to \(p\) with \(d_0s_0\equiv\pm v t_0\bmod p\). Reducing the fraction \(d_0s_0/t_0\) by a common factor \(g_0\) leaves a numerator whose common divisor with \(N\) is at least \(d_0/g_0\). The parametrization therefore produces a square-representing denominator at most \(2|s_0t_0|\). In particular (9) excludes small products \(|s_0t_0|\) simultaneously for every divisor of \(128(14c^2+17)\), with the same exponents.

The upper count and the pointwise part of (9) extend to odd positive integer square bases \(q\asymp P\) in place of primes, with \(q^2\mid h(c)\). Indeed the parameter identities for the exact quartic and the positivity arguments use only the divisibility \(q^2\mid h(c)\) and oddness. The congruence with \(d=2\) remains valid since \(2\) is invertible modulo \(q^2\). In passing from \((b,E)\) to \((c,q)\), allow \(\tau(|F_b(E)|)=P^{o(1)}\) choices of \(q\); for each there are at most \(8^{\omega(q)}=P^{o(1)}\) candidates for \(c\), by CRT and simple Hensel lifting outside 2. This observation applies to the geometric quartic argument. The separate cubic root average in (7) used the coprimality of the prime with all smaller denominators.

## Reproduction and scope

Run `python3 -B abc_middle_cyclotomic_geometry_check.py` from the directory containing the note. The standard-library checker verifies the trace, quadratic-discriminant and short Weierstrass identities on exact integer grids, checks irreducibility modulo 3, computes representative auxiliary dimensions, and tests the projective normalization on 58 primitive conic specializations and 1,044 local cubic-root counts. It also checks all four residual cubic coefficients used in the pointwise argument on 128 parameter grids, with seven exact evaluations per grid. The known positive witness \((c,p)=(109,31)\) supplies congruence identities in the finite tests and has minimum square-representing denominator exactly 3, with \(K(437297,3)=85858^2\). The checker exhausts the factorizations \(e(e+2rp)=B^2N\) for \(B=1,2,3\); these tests do not place it in an asymptotically central band. The analytic estimates and applications of Siegel, rank moments and elliptic integral-point heights use the proofs and sources above.
