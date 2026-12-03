# Independent review of the octic fourth-power argument

I replayed `abc_octic_fourth_check.py`. Both fixed determinant ratios, all seven global-cell bounds, and the outward enclosure of the fourth-power-free octic product agreed. I then read the exact preprint source ``3–7 at OpenAI commit `3344da59991ed94f9ba711217b29c1d760badfa6`. The PowerFree proof files, comparator challenge, scope note and source manuscript are byte-identical to their counterparts at `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`, the commit named by independent Lean comparator reports. Both manifest revisions pin Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`.

The external affine-counting theorem is Theorem 3.1. The source endpoint subsequently uses \(k=d-2\). The present proof uses \(k=4\) and \(d=8\) in the underlying source arguments, plus independently checked numerical parameters. The exact specialization has no local Lean replay. It yields large prime fourth-power estimates and leaves the large square and cube divisibility problems open.

## Dependency and dimension checks

- The balanced factorization in `4 needs a degree-one unramified prime with valuation at least \(k\), unit-lattice balancing, and \(p^k>X\) for the fixed-left-coordinate bound. For fixed ideal representative \(J\), \(\alpha\) determines \(p\); a given \(p\) has at most eight Hensel roots. The paired analytic charts use the \(k\)-th root branches on a fixed annulus, with at most \(k^8\) choices. The formulas and derivative control work with \(k=4\).
- The bicone in `5 is a prime complete intersection of six equations of bidegree \((k,1)\). On the all-nonzero-left open, the free coordinates are the eight \(a_i\), \(N_0,L_0\). In the boundary with a nonzero product vector, at most one \(a_i=0\) and the dimension drops. The zero-product boundary is a union of coordinate eight-planes. The Hilbert series and both Taylor determinant inequalities carry \(k\) symbolically. For \(d=8\), \(H_a=H-tH'/8\) and \(H_b=H'/8\) follow directly by differentiating \(A^8H(B/A)/8!\).
- For a mixed component the dehomogenized irreducible equation \(F(a,c,1)\) has positive \(c\)-degree. Its coefficients in \(c\) have no common nonconstant factor. The infinite-fibre base therefore has dimension at most six. For all other components, dimension at most seven gives the same bound on the one-dimensional-fibre base. It is legitimate to discard the resulting \(O(X^{6U})\) points in each transformed block, using the fixed-left count. If a surviving irreducible component had \(c\) transcendental over its eight left coordinates, every substituted coefficient would vanish there, so it would have met only the discarded points. This verifies the left-projective dimension requirement for the lower interval. The constants for elementary slicing and degree bounds are uniform over coefficient heights.
- The selected-pair result in `7 uses \(a_i^k b_i=c-\theta_i\) and distinct \(\theta_i\). Its boundary and graded-series proof accommodates \(k=4\). It gives additional equation weight \(D\ge \min(U,V)\) in general. With full-dimensional \(a\)-image, choosing independent \(a_i\)'s forces a \(b_i\) in the extra equation, giving \(D\ge V\). On a dimension-eight mixed component the bidegrees give \(D\ge U+V\). In dimension nine before any cut, the independent Laurent monomials with the restrictions \(t_i=0\) or \(r_i<4\) at all but one retained index directly give the displayed ninth threshold.
- Linear changes in the two blocks preserve the polynomial weight filtration. The source's Theorem 3.1 has uniform constants when the degree and weight data and the Hilbert errors are fixed. In each lower-cell group a uniform lower bound follows from the selected-pair weighted series and bounded equation degrees. In dimension one a nonconstant left coordinate supplies the \(U\) threshold; otherwise a fixed left vector costs \(O(1)\). On the lower block \(V>U\), all thresholds equal \(U\) times an increasing function of \(V/U\) bounded by one, so adding \(s\) to both weights costs at most \(s\) per dimension and cancels the eight-dimensional lattice grouping gain.

## Exact cutoff and the entire higher-valuation law

The same lower-interval proof reaches \(X^{197/200}=X^{0.985}\). Use \(b_+=8-4(197/200)=203/50=4.06\) and keep \(\eta_+=1.08,m=0.66,w=m/7,t_*=0.29,\tau=10^{-6}\). The source inequalities have left-to-right ratios above 1.00806017 and 1.46783599, and the first-cell running sum including \(8\tau\) is at most 0.98374719. These values are certified by `abc_octic_fourth_peer_check.py`. Below \(X\), the fixed-left bound still uses \(p^4>X\), and the fixed bad primes are smaller than the new cutoff for large \(X\). The dyadic intervals can extend each power endpoint by fixed factors, absorbed in coordinate bounds. The global cells are unchanged and have worst upper bound 0.99802215. With the arbitrary affine-counting error and \(O(\log X)\) dyadic intervals, their union gives \(O(X^{0.9981})\) inputs \(X<c\le2X\) with \(p>X^{0.985}\) and \(p^4\mid h(c)\).

For earlier layers on the consecutive-seed family, \(E_0=1,E_1=c^2-2,E_2=c^4-8c^2+8,E_3=|h(c)|\). The quadratic has no fourth-power divisors with \(p>X^{0.985}\). For the quartic, write \(E_2=kp^4\) in this range, so \(1\le k\ll X^{0.06}\). The identity
\[
  (c^2-4)^2-kp^4=8
\]
gives \(O(1)\) solutions per \(k\), uniformly. For \(k=d t^2\) with squarefree \(d>1\), the positive algebraic integer \(\alpha=c^2-4+tp^2\sqrt d\) has norm 8 and both real embeddings positive. The large embedding lies in an interval \([c_1X^2,c_2X^2]\) with an absolute ratio. There are at most \(\tau(8)\) ideals of norm 8, and the least totally positive norm-one unit above one is at least \((3+\sqrt5)/2\) by integer trace. Thus \(O(1)\) generators per ideal suffice, uniformly in the field. For \(d=1\) use the integer factorization of 8. This yields \(O(X^{0.06})\) additional inputs.

Define
\[
 V_4=\prod_p p^{\max(v_p(E_0 E_1 E_2 E_3)-3,0)} .
\]
Then \(V_4=1\) is equivalent to \(W_4\) being **cube-free**. At a prime dividing the layer product, \(W_4\) has valuation one less than the layer-product valuation. The layers are pairwise coprime. In particular, prime squares are allowed in cube-free \(W_4\). All odd prime roots are simple, with
\[
 b_p=2\mathbf1_{p\equiv\pm1\bmod8}
 +4\mathbf1_{p\equiv\pm1\bmod16}
 +8\mathbf1_{p\equiv\pm1\bmod32}.
\]
The three sets of roots are disjoint at each prime, and the prime 2 is absent. For odd \(p\), \(c=2t+1\) ranges uniformly over all classes modulo \(p^r\). Thus the local limiting valuation law is \(\Pr(v_p(V_4)\ge u)=b_p/p^{u+3}\) for \(u\ge1\), independent over finite prime sets by CRT. The \(p>X^{0.985}\) estimate and a direct congruence count below it give tightness. In particular, the natural density of cube-free \(W_4\) is the independent product \(\prod_p(1-b_p/p^4)\). At the three nontrivial residue classes modulo 32 its factors are \(1-14/p^4\) for \(p\equiv\pm1\), \(1-6/p^4\) for \(p\equiv\pm15\), and \(1-2/p^4\) for \(p\equiv\pm7,\pm9\). The outward product enclosure, with a tail bounded by \(14/(3\cdot10^{18})\), is
\[
 0.9990703584910277892565
 < \Pr(V_4=1)
 < 0.9990703584910277939233 .
\]
Replacing the fourth-power threshold by any fixed higher power weakens the divisibility test at each prime. The same tail argument gives the corresponding whole-layer density with \(p^4\) replaced in the product by that power. The individual octic product uses just its eight-root contribution.

For a positive-moment consequence, take \(2\le z\le X^{1/3}\). If \(V_4\ge z\), either a prime above \(z\) divides it or there is a divisor \(v\in[z,z^2]\) of \(V_4\). In the latter case \(v\,\operatorname{rad}(v)^3\mid E_0E_1E_2E_3\) and CRT gives \(O(14^{\omega(v)}(X/(v\,\operatorname{rad}(v)^3)+1))\) candidates for that \(v\). The same convergent-Euler-sum bound as in the full-box audit gives a divided count \(O_\epsilon(z^{-1+\epsilon}+z^{2+\epsilon}/X)\). The last term is absorbed by the first. The large-prime case through \(p\le X^{0.985}\) contributes \(O(z^{-1}+X^{-0.015})\) by counting the root classes. Above the cutoff its contribution is \(O(X^{-0.0019})\). Integrate the resulting \(O_\epsilon(z^{-1+\epsilon}+X^{-0.0019})\) tail over \(2\le z\le X^{1/3}\), and use \(V_4\ll X^{14}\) from there to the trivial maximum. It follows that \(V_4^s\) is uniformly integrable for \(0<s<0.0019/14\). Thus it has the Mellin product corresponding to the local law, and every fixed log moment converges. For example
\[
 \lim \operatorname{mean}\log V_4=\sum_p\frac{b_p\log p}{p^3(p-1)} .
\]
Dyadic summation extends each limit to \(c\le X\) on the odd sequence. The clip removes all powers of \(p\) through valuation 3 from the layer product. Its law does not give the integer law or squarefree probability of \(W_4\), since \(W_4\) records excess starting with layer valuations 2.

## Scope of replay

The checks above are source-level peer review and finite exact arithmetic. The independent Comparator verification cited above applies to OpenAI's original `allDegrees` result at the source's advertised exponent. Our new numerical regime, reinterpretation of the general source lemmas, and resulting octic \(k=4\) specialization have no independently replayed Lean proof in this task.
