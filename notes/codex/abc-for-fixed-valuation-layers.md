# An abc inequality for three fixed prime-exponent layers

Let \(a_0=a,\ a_1=b,\ a_\infty=c\) be a primitive positive triple with \(a+b=c\). Fix integers \(e_0,e_1,e_\infty\ge2\) and a finite set \(S\) of primes. Suppose
\[
 e_i\mid v_p(a_i)\qquad(p\notin S).
\]
For \(n>0\) write \(n_{\rm out}=\prod_{p\notin S}p^{v_p(n)}\). For every \(\epsilon>0\),
\[
 \prod_{i=0,1,\infty}(a_{i,\rm out})^{1/e_i}
 \gg_{S,e_0,e_1,e_\infty,\epsilon} c^{1-\epsilon}. \tag{1}
\]
In particular **abc holds** on all triples where every nonzero valuation outside \(S\) on side \(i\) equals \(e_i\). The primes outside \(S\) can vary freely on all three sides, and the valuations in \(S\) are unrestricted. More generally (1) still implies abc along a sequence whenever the mass lost on replacing the three outside roots by their radicals is \(o(\log c)\). Arbitrary triples need not meet this condition.

## The fixed cover and its local heights

Set \(t=a/c\), \(h=\log c\), \(s=\sum_i 1/e_i\). Use a Galois cover \(\pi:C\longrightarrow\mathbb P^1\) of signature \((e_0,e_1,e_\infty)\): it has degree \(D\) and exact ramification index \(e_i\) at each point over \(i\), with no other branch points. Darmon and Granville give such a cover for each triple of exponents. Choose a fixed number field of definition containing its deck transformations. At a prime outside a fixed finite set containing the bad places and \(S\), the valuation hypotheses ensure that the specialization above \(t\) is unramified. The specialization field has bounded degree. Hermite–Minkowski therefore puts **all** these fibers in a single fixed number field \(L\). Enlarge it once to contain the three geometric branch fibers. If the genus is at least two, Faltings gives finiteness in (1). Riemann–Hurwitz reads \(2g(C)-2=D(1-s)\). [Darmon–Granville, Propositions 3.1–3.2 and proof of Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)

For a point \(P\in C(L)\) above \(t\), write \(\lambda_{i,v}\) for the nonnegative projective logarithmic proximity to \(i\) up to bounded terms. Sum over the places \(T\) of \(L\) over \(S\) and infinity, with weights \(n_v=[L_v:\mathbb Q_v]/[L:\mathbb Q]\). On the rational line the total proximity to each \(i\) is \(h+O(1)\) by the product formula. Outside \(T\), primitivity gives exactly the positive valuations of its corresponding coordinate. Consequently
\[
 \sum_i e_i^{-1}\log a_{i,\rm out}
 =s h-\sum_{v\in T}n_v\sum_i e_i^{-1}\lambda_{i,v}(t)+O(1). \tag{2}
\]
The weighted local sum at any one place is the proximity of \(P\) to its closest point among the three branch fibers, up to \(O(1)\). Indeed the pullback of \(i\) is \(e_i\) times its reduced fiber, and the finitely many distinct points are separated at each fixed place. The finite choices of closest points can be fixed on subsequences.

If \(g=0\) and there is any lift, choose an isomorphism \(C\simeq\mathbb P^1\) over \(L\). The height of the parameter is \(h/D+O(1)\). The simultaneous Roth theorem over \(L\) bounds the last sum in (2) by \((2/D+o(1))h\) as \(h\to\infty\). Since \(2/D=s-1\), this proves (1) in the spherical case. Both hypotheses about the places matter: the parameter can lie in \(L\), and every place of \(L\) over the rational place is included.

## The genus-one case

Here \(s=1\). Choose an origin on \(C/L\) and write \(E=C\). For any fixed integer \(m\ge2\), represent the lifts as \(P=[m]Q+P_0\) with \(Q\in E(L)\) and \(P_0\) in a fixed set of representatives for \(E(L)/mE(L)\). This set is finite by Mordell–Weil. The map is unramified. Thus a large proximity at \(P\) comes from the same proximity up to a bounded term at \(Q\) to one of finitely many inverse images of the target. On the fixed quotient \(x:E\to\mathbb P^1\) by negation, proximity on the curve is at most proximity on the line plus a bounded term, including at ramification and infinity. The targets are algebraic and may be included in a fixed extension for this \(m\). Omit the finitely many coincidences. Roth on \(x(Q)\) now bounds the whole \(T\)-sum by \((2+o(1))h(x(Q))+O_m(1)\).

For fixed \(m\), the canonical height identity gives \(h(x(Q))=2m^{-2}\widehat h(P)+O_m(\sqrt{\widehat h(P)}+1)\). The fixed ample heights \(\widehat h(P)\) and \(h(\pi(P))\) are comparable up to an additive constant. First let \(h\to\infty\), then \(m\to\infty\). The sum in (2) is \(o(h)\), proving (1). Here each of the three outside parts is itself \(c^{1-o(1)}\).

### Allowing arbitrary multiples at a growing set of primes

For a fixed Euclidean signature \((3,3,3),(2,4,4)\) or \((2,3,6)\), in any order, there exists \(\kappa>0\) depending on the signature and \(S\) with the following property. Retain divisibility by \(e_i\) at *every* prime outside the fixed set \(S\). In the abc conclusion we now need exact nonzero valuations equal to \(e_i\) only for \(p>(\log c)^\kappa\). The smaller primes can divide the roots to arbitrarily high powers. More precisely, with \(h=\log c\) and the positive part \((a_i)_{>Y}=\prod_{p>Y}p^{v_p(a_i)}\), each coordinate satisfies
\[
 \log (a_i)_{>Y}=h-o(h),\qquad Y=h^\kappa.
\]
Since \(\sum_i1/e_i=1\), the large primes already contribute \((1-o(1))h\) to the log radical under the exact-valuation hypothesis.

To prove it, keep the same fixed elliptic curve and number field as above. Enlarge the field once so the branch points \(T_j\) and an origin are rational. At good finite places the local height of a cusp lifts to \(e_i\) times the local height at the one point \(T_j\) to which the lift reduces. Near this point that local height equals \(\frac12\log^+|x(P-T_j)|_v\) up to a bounded term. All constants may be taken zero at all but finitely many places, by extending the maps, the pairwise disjoint sections and an integral Weierstrass model away from finitely many rational primes. Choosing any place above a rational prime is sufficient as the base coordinate is rational. At the fixed bad places and at infinity the same comparison holds up to fixed constants, by the local-height functoriality used in (2).

In a fixed Mordell–Weil basis the largest absolute coefficient of any \(P-T_j\) is \(O(\sqrt h+1)\), by positive definiteness of the canonical height and comparability with \(h(\pi(P))\). Torsion coincidences give finitely many points. The finite-place elliptic logarithm estimate of Bosser–Surroca bounds each local contribution over \(p\) by \(O(p^A\log(2h))\) for some fixed \(A>0\). Their archimedean bound is \(O(\log(2h)\log\log(3h))\). Thus the missing height of any coordinate after retaining primes larger than \(Y\ge2\) is
\[
 O\big(Y^{A+1}\log(2h)+\log(2h)\log\log(3h)\big).
\]
Take any \(0<\kappa<1/(A+1)\). For fixed \(Y\) the loss is only \(O_Y(\log(2h)\log\log(3h))\). This argument uses divisibility at the intermediate primes to keep the covering field fixed. [Bosser and Surroca, Propositions 4.1 and 4.3, Lemma 4.8](https://arxiv.org/html/1208.2693)

## Square and cube classes next to a fifth power

Write \(c=p^5+g\), \(\gcd(c,p)=1\), \(0<g\le p^5\). In this paragraph \(p\) can be any integer at least two. Fix the classes \(c=A v^k,\ g=B w^\ell\) with \(\{k,\ell\}=\{2,3\}\) and \(A,B\) fixed positive integers. Take \(t=g/c\), so the branch at zero has index \(\ell\). In the degree-60 spherical cover, (2)'s proof bounds the sum of **all** local proximities by \((1/30+o(1))\log c\). Its archimedean contribution at zero alone is \(\ell^{-1}\log(c/g)+O(1)\). We get
\[
 g\ge p^{\,5-\ell/6-o(1)}. \tag{3}
\]
In particular \(0<g\le p^3\) has only finitely many such hits. This allows arbitrarily many prime divisors in both \(v\) and \(w\). The argument is ineffective.

The same calculation gives \(g\ge p^{3-o(1)}\) for fixed square classes on both sides, since \((2,2,5)\) has degree ten. Thus \(g\le p^{3-\delta}\) has only finitely many hits for each \(\delta>0\) in these classes. At \(g\le p^3\) the exponent reaches the Roth threshold. For any other fixed pair \(k,\ell\ge2\) the signature \((k,\ell,5)\) is hyperbolic and the entire primitive equation has finitely many solutions already by Darmon–Granville. These alternatives exhaust the fixed exponent pairs.

At the critical gap size in any spherical signature there are \(O_{S,e,C}(1)\) primitive hits per dyadic height interval when the gap coordinate obeys \(0<g\le Cc^{1-2e_g/D}\). Indeed, for \(c\asymp H\), all the archimedean components of a lifted parameter lie within \(O(H^{-2/D})\) of a point over the gap cusp. There are only finitely many assignments of these points to the places. Two distinct parameters \(u,u'\in\mathbb P^1(L)\) of multiplicative height \(O(H^{1/D})\) have product of archimedean chordal distances, with normalized local weights, at least a fixed multiple of \(H^{-2/D}\). This is the product formula applied to their nonzero determinant, using the normalized chordal distances at finite places, each at most one. Hence at least one archimedean distance is \(\gg H^{-2/D}\). Packing each fixed product of real or complex balls after rescaling gives the asserted constant. The fifth base can be composite. For prime bases and the two square classes there is also an explicit bound in terms of class-group torsion.

### Both exponents in (3) are attained for primitive integer bases

Use the integral forms \(R,T,Z\) in the [degree-60 triangle map](../handoff-2026-11-29/transfer-to-235.md). They satisfy \(R^3+T^2=Z^5\), with respective degrees 20, 30 and 12. The following choices give sequences with all coefficients equal to one.

* Near \(\alpha=45^{1/4}\), the form \(W(t,1)=2t(t^4-45)\) has a simple zero. At the root \(Z=-1440As^4<0\), \(H=Z\), and the multiplier of \(W\) in \(T\) is \(15Z^2\). Hence \(T\) has a simple zero and \(R<0\) nearby. At the approximants below, \(|Z|^5+T^2=|R|^3\) and \(T^2\asymp |Z|^{14/3}\).
* For a cube gap, factor \(H(t,1)=(t^4-10t^2+45)F(t^2)\), where \(F(w)=w^4-180w^3-3330w^2-8100w+2025\). This monic polynomial decreases strictly from a positive to a negative value on \([0,1/4]\). Its root there is irrational by the rational root theorem. Let \(\alpha\) be its positive square root. At this simple zero of \(H\) we have \(W\ne0\), \(Z=64W^2>0\); also \(G>0\) and the other factor of \(H(t,1)\) is positive. Just to the right of \(\alpha\) we have \(R<0\). The approximants give \(Z^5+|R|^3=T^2\) with \(|R|^3\asymp Z^{9/2}\).

For either irrational \(\alpha\) we need reduced \(U/V\) on a specified side with \(U\equiv1, V\equiv0\pmod {30}\) and \(|U/V-\alpha|\asymp V^{-2}\). Write \((U,V)=a(p_n,q_n)+b(p_{n-1},q_{n-1})\) using adjacent convergents, choosing the parity for the desired side. Unimodularity fixes the coefficient classes modulo 30, and no prime divisor of 30 divides both. Take \(-30\le b<0\) and choose a bounded positive \(a>|b|\) in its required class coprime to \(b\), by imposing \(a\equiv1\) at each prime dividing \(b\) outside 30. Then \(V\asymp q_n\) and \(U,V\) are coprime. The two signed error terms reinforce. The individual errors are at most \(1/q_n\) and the determinant of the adjacent convergents gives \(|p_n-\alpha q_n|q_{n-1}+|p_{n-1}-\alpha q_{n-1}|q_n=1\). Thus the numerator error is comparable to \(1/q_n\), as required.

The residue classes make \(Z\) a unit at 2, 3 and 5. The triangle-map identities exclude a common prime divisor at every larger prime. Since \(Z(\alpha,1)\ne0\), the fifth base is comparable to \(V^{12}\). A simple zero reduces the sizes of a degree-30 and a degree-20 form to \(\asymp V^{28}\) and \(\asymp V^{18}\), respectively, which gives the two stated exponents. Exact test inputs are \((1321,510)\) for the square gap and \((31,60)\) for the cube gap. These sequences establish sharpness for integer fifth bases. The primality of their fifth bases is a separate condition.

## A squarefree side and a common exponent on two moving supports

The proof of (1) also works for signature \((1,e,e)\), \(e\ge1\), after permuting the sides. The cover is \(z\mapsto z^e\), branched at the two marks of index \(e\), with degree \(D=e\). Thus (1) holds throughout this additional family with fixed \(e\). Unequal indices \((1,2,3)\) would require, already for \(S\) empty, the weak Hall lower bound on differences of squares and cubes.

In the equal-index case **\(e\) may vary** in the full abc assertion when the outside roots of the two powered sides and the outside part of the remaining side are squarefree. Here is the uniform argument for unbounded \(e\). Call the two powered sides \(V,W\) and the remaining one \(Z\), and let \(H\) be the largest. In fact it suffices that each outside valuation of \(V,W\) is divisible by \(e\). Split the signed valuations of \(V/W\) on \(S\) into multiples of \(e\) and remainders to obtain
\[
 V/W= x^e\prod_{s\in S}s^{r_s},\qquad 0\le r_s<e,\qquad
 h(x)\le \log H/e+O_S(1).
\]
If \(Z<H/2\), the other two sides differ by \(Z\), and a linear form in logarithms at infinity bounds \(\log(H/Z)\). If \(s\in S\) divides \(Z\), the ratio \(V/W\) is an \(s\)-adic unit, so \(r_s=0\) and \(x\) is a unit at \(s\). Use the \(s\)-adic linear form for \((V/W)^2-1\), whose valuation dominates \(v_s(Z)\) for either additive sign. The equal-coordinate case is bounded by primitivity. The number of generators is bounded by \(1+|S|\); apart from \(x\) they have fixed heights. The exponent vector in the two local bounds has entries at most \(2e\). Hence
\[
 \log Z_{\rm out}\ge \log H -
 O_S\!\big((1+\log H/e)\log(2e)\big).
\]
When both \(V,W\) are supported on \(S\), take \(e=\lceil\log H\rceil\) in this argument. Otherwise \(e\le\log H/\log 2\). Thus \(Z_{\rm out}\ge H^{1-o(1)}\) along every sequence with \(e\to\infty\), regardless of multiplicities in the outside roots of \(V,W\). Combining with the fixed-\(e\) result proves the asserted abc inequality with a constant independent of \(e\). [Matveev and Yu estimates in Bugeaud, §2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf)

## Two square classes and a variable third index

Fix a finite set of primes \(S\). Suppose two coordinates of a primitive triple have even valuations outside \(S\), and the third coordinate \(W\) has every outside valuation divisible by \(n\ge1\). Then abc holds uniformly in \(n\) when the three outside roots are squarefree. Along a sequence with \(n\to\infty\) only the two square roots need to be squarefree outside \(S\). In fact write the two coordinates as \(Au^2,Bv^2\), with \(A,B\) coprime squarefree and supported on \(S\), by reducing the valuations at \(S\) modulo two. For all sufficiently large \(n\),
\[
 \min(\log u_{\rm out},\log v_{\rm out})\ge
 \tfrac12\log H-O_S((1+\log H/n)\log(2n)),
 \qquad H=\max(Au^2,Bv^2,W). \tag{4}
\]
If \(W_{\rm out}>1\) then \(n\le\log H/\log2\). If it equals one, take \(n=\lceil\log H\rceil\) whenever using the unbounded-index estimate. Since the two roots are coprime, (4) also suffices when their combined loss on replacing the outside parts by their radicals is \(o(\log H)\).

There are finitely many choices of \(A,B\). To handle all three placements of the biggest coordinate take \(D=-AB\) when \(W=Au^2+Bv^2\) and \(D=AB\) when \(W=|Au^2-Bv^2|\). First assume \(K=\mathbb Q(\sqrt D)\) is a quadratic field. Set \(\gamma=Au+v\sqrt D\), with \(|N\gamma|=AW\), and include the primes over \(2AB\) in the fixed set used for the ideal calculation. Outside that set and \(S\), a prime ideal dividing both \(\gamma\) and its conjugate would divide both \(u,v\), contrary to primitivity. Such divisors of \(\gamma\) can only lie over split primes, and each valuation is a multiple of \(n\). Thus \((\gamma)=\mathfrak a\mathfrak b^n\) with \(\mathfrak a\) supported at the fixed places and exponents \(0\le r_j<n\), and \(\mathfrak b\) integral.

Let \(h_K\) annihilate the class group. Choose generators \(\pi_j\) of the \(h_K\)-th powers of the fixed prime ideals, and a generator \(z_0\) of \(\mathfrak b^{h_K}\). Its norm has absolute value at most \((AW)^{h_K/n}\); in the real quadratic case multiply by a unit to balance its two absolute values within a fixed factor. We have
\[
 \gamma^{h_K}=\zeta\varepsilon^k z_0^n\prod_j\pi_j^{r_j},
\]
where \(\zeta\) is torsion and the factor \(\varepsilon^k\) occurs only in the real case. The two embeddings of \(\gamma\) have size \(O_S(\sqrt H)\) and their product is a nonzero integer, so their logarithmic absolute values are \(O_S(\log(2H))\). The balanced generator bound and the displayed identity give \(|k|=O_S(\log H+n)\). Absorb \(\varepsilon^{\lfloor k/n\rfloor}\) into \(z_0\). The resulting \(z\) has absolute logarithmic height \(O_S(1+\log H/n)\) and the remaining unit exponent is less than \(n\).

Put \(r=\gamma/\bar\gamma\). The power \(r^{m}\) for a fixed even multiple \(m\) of \(h_K\) has a representation by fixed generators and one moving generator \(z/\bar z\), all exponents \(O_S(n)\), with torsion killed. If \(r\) is a root of unity it fixes \(u/v\) among finitely many ratios, hence bounds the primitive pair. At an archimedean place, if either \(u\) or \(v\) is small compared with \(\sqrt H\), the other is comparable to \(\sqrt H\). Then one of \(r+1=2Au/\bar\gamma\) or \(r-1=2v\sqrt D/\bar\gamma\) is comparably small, and so is \(r^m-1\). The archimedean linear-form bound gives a loss of at most \(O_S((1+\log H/n)\log(2n))\) from \(\frac12\log H\) in either root's logarithm.

For a fixed rational prime \(s\) in the enlarged set, if \(s\) divides a root then \(s\nmid W\) and the valuations of \(\gamma,\bar\gamma\) over \(s\) are bounded in terms of \(A\). For large \(n\), \(z/\bar z\) is therefore a unit there. When the root valuation is large, domination by the other term of \(\gamma\) shows that \(r\) is a unit and one of \(r\pm1\) has local valuation equal to that of the root up to a fixed constant. The finitely many factors \(\pi_j/\bar\pi_j\) over \(s\) have bounded exponents here. Group their product into a single local-unit constant from a finite list; all other factors are units at this place. Apply Yu's estimate to \(r^m-1\) to bound the local loss by the same error. Sum over the fixed set. This proves (4), including primes over \(2AB\). [Baker and Wüstholz, complex logarithms](https://doi.org/10.1515/crll.1993.442.19) · [Yu, nonarchimedean logarithms](https://doi.org/10.1515/FORUM.2007.009)

In the split case \(A=B=1\) and \(W=|u-v|(u+v)\). The factors have gcd at most two, so each valuation of their signed ratio \(r=(u+v)/(u-v)\) outside \(S\cup\{2\}\) is divisible by \(n\). Divide the signed valuations at the fixed primes by \(n\) with remainder to get one moving rational generator of height \(O_S(1+\log H/n)\) and fixed generators with exponents \(<n\). If a fixed prime divides \(u\) or \(v\) both factors of the ratio are units. The same estimates on \(r^2-1\) prove (4). Finally every bounded index is covered by (1) or by the \((1,2,2)\) case. For instance \(31^2+17^2=2\cdot5^4\) and \(11^2-7^2=2^3\cdot3^2\) illustrate the nonsplit and split placements.
