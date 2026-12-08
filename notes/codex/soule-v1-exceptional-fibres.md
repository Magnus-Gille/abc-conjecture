# The exceptional fibres in Soulé v1

Research note, 29 November 2026. All geometric calculations below are over an algebraic closure in characteristic zero. The target is Proposition 9 and equations (14) and (24) of Christophe Soulé's *On the abc conjecture*. The proposition supplies the degree estimate used in (33)–(36). The fibre count below gives a different degree for that same sheaf. The status of the claimed arithmetic inequalities themselves is a separate question. [Soulé v1, §§5–6](https://arxiv.org/html/2611.05217v1#S6)

## Which roots have a section?

Let \(\chi:C_1\to C_0\) be the étale double cover of a genus-two curve, classified by \(\eta\ne0\) in \(J_0[2]\). Write \(\nu\) for its involution. In the notation of the paper \(C_i=Y_i\), the curve \(C_1\) is hyperelliptic of genus three, and \(Y\to C_1\) is connected étale of degree \(k\). Set \(q:Y\to C_0\), of degree \(2k\). At a point \(y\) of \(Y\), write \(P,\nu P\) for the pair over \(q(y)\) and \(\lambda_y\in\operatorname{Pic}^1(C_1)\) for the chosen square root of \(A_y=\mathcal O(P+\nu P)\). The two exceptional points \(a,b\) of \(C_0\) are the distinct Weierstrass points with \(\eta=\mathcal O(a-b)\). These facts and the description of the exceptional fibres are in Propositions 4 and 5. [Soulé v1, §3](https://arxiv.org/html/2611.05217v1#S3)

Over either exceptional point, \(A_y\) is the hyperelliptic pencil. Its 64 square roots form a torsor under \(J_1[2]\). Only eight have a section. Indeed, a degree-one bundle with a section is \(\mathcal O(W)\) for a point \(W\), and \(2W\) belongs to the hyperelliptic pencil exactly at the eight ramification points. Twisting the global square root on \(C_1\times Y\) by the pullback of a two-torsion bundle on \(C_1\) realizes every one of the 64 possibilities at a chosen fibre.

The formula in §6.2.3 gives \(h^0(B_y)=2+h^0(\lambda_y)\) there and \(h^0(L_y)=h^0(B_y)+1\). An ineffective root therefore gives dimensions 2 and 3, where Proposition 9(iv,v) requires 3 and 4. A [prior public discussion](https://www.reddit.com/r/math/comments/1xnhcxe/soul%C3%A9_is_claiming_abc/) already pointed out the difference between the 8 effective and 64 total roots.

## The exact number of effective lifts on a connected base

Put \(E=\#\{y:h^0(\lambda_y)>0\}\). The equality \(E=k/2\) holds for **every** global root on the connected base.

1. The class \(\tau=\operatorname{Nm}_\chi(\lambda_y)-\mathcal O(q(y))\) is constant on \(Y\). Doubling it gives zero, so it takes values in the finite group \(J_0[2]\). An effective root \(\mathcal O(W)\) gives \(\tau=[\chi(W)-q(y)]\). The hyperelliptic involution on \(C_1\) descends to that on \(C_0\). It commutes with \(\nu\), and the quotient of its genus-zero quotient by \(\nu\) still has genus zero. Thus \(\chi(W)\) is Weierstrass. It is distinct from \(a,b\), since the two points above each of those are distinct hyperelliptic conjugates. If effective roots occurred over both \(a\) and \(b\), two other Weierstrass points would have difference \(\eta\). The 15 unordered pairs of distinct Weierstrass points of genus two give distinct nonzero two-torsion classes. Indeed, equivalence of two distinct effective degree-two divisors puts them in the hyperelliptic pencil, whose divisors supported on Weierstrass points are doubled points. This rules out the second pair. Over the one possible exceptional point the class \(\tau\) determines \(\chi(W)\), hence allows at most two distinct effective roots.

2. Consider over \(C_0\) the finite étale cover of pairs \((x,\lambda)\) with \(2\lambda=\chi^*\mathcal O(x)\). Each connected component has degree eight. To see this, fix \(x_0\) and one root \(\lambda_0\) there. The cover \(2z=[x-x_0]\) in \(J_0\) is connected of degree 16. Over the complex numbers this follows because the Abel map induces the abelianization on fundamental groups and so surjects onto \(J_0[2]\) in this covering. Mapping \(z\) to \(\lambda_0+\chi^*z\) identifies exactly pairs differing by \(\eta\). The kernel of \(\chi^*\) is \(\{0,\eta\}\), by the projection formula and \(\chi_*\mathcal O=\mathcal O\oplus\eta\). The image is a component of degree eight. Its translates by \(J_1[2]\) cover the full root space. The map \(y\mapsto(q(y),\lambda_y)\) from \(Y\) to its component is finite étale of degree \(2k/8\). Each of the at most two effective roots in the one allowable fibre consequently has \(k/4\) lifts. This gives \(E\le k/2\).

3. Average \(E\) over the 64 twists on the same base. There are \(4k\) exceptional lifts, and exactly eight of 64 twists are effective at each one. At other lifts there are no effective roots, by Proposition 5(ii). The average is \(4k\cdot8/64=k/2\). Every twist satisfies the upper bound, so every twist attains it.

## Torsion lengths, including multiplicity

Write \(p:C_1\times Y\to Y\), let \(A\) be the bundle of the two branch sections and \(\mathcal L\) their square root. For the double cover \(\rho:X\to C_1\times Y\) and \(\phi=p\rho\), one has \(B=\rho^*A\). The projection formula splits \(R^1\phi_*B\) into \(R^1p_*A\) and \(R^1p_*\mathcal L\).

**The first summand has torsion degree \(4k\).** Push down along \(\chi\) and pull back by \(q\). The two summands on \(C_0\times C_0\) come from \(\mathcal O(\Delta)\) and \(\operatorname{pr}_1^*\eta(\Delta)\), where \(\Delta\) is the diagonal. The former has constant fibre dimensions. For the latter, the diagonal exact sequence identifies \(R^1\) with the cokernel of the line-bundle map
\[
\eta\otimes T_{C_0}\longrightarrow H^1(C_0,\eta)\otimes\mathcal O_{C_0}.
\]
Its dual evaluates the unique section of \(K_{C_0}\otimes\eta\) by Serre duality for the connecting map of a simple pole. The zero divisor is \(a+b\) since \(K_{C_0}\sim2b\). Both zeros are simple and \(q\) is étale of degree \(2k\).

**The second summand has torsion degree \(E\).** At an effective root \(\mathcal O(W)\), the tangent of \(y\mapsto\lambda_y\) is nonzero and invariant under \(\nu\). This follows by differentiating \(2\lambda_y=\chi^*\mathcal O(q(y))\). The Abel map is immersive, \(q\) is étale, and \(\chi^*\) has finite kernel. The tangent of the effective locus at \(\mathcal O(W)\) is the Abel tangent at \(W\). Its projectivization is the canonical image of \(W\). The involution \(\nu\) sends it to the line for a distinct Weierstrass point \(\nu W\), with distinct canonical image on the hyperelliptic conic. The two tangent directions therefore differ.

Over the local discrete valuation ring, the generic section space of \(\mathcal L\) is zero and the special section space has dimension one. A two-term free complex computing cohomology has one nonunit elementary divisor \(\pi^e\) at this jump. One has \(e\ge2\) exactly when the special section lifts modulo \(\pi^2\). Such a lift would give an effective degree-one relative divisor over the dual numbers, forcing the varying line bundle's tangent into the Abel tangent. Hence \(e=1\). At all other points there is no torsion. This first-order check distinguishes the length of torsion from the dimension of its socle.

It follows that
\[
\deg(R^1\phi_*B)_{\rm tor}=4k+k/2=9k/2,\qquad
\deg\phi_*(\omega_{X/Y}-B)=-11k+9k/2=-13k/2.
\]
The second equality uses the determinant and rank-one calculations (16), (18) and (22) of v1. Equation (24) requires the first quantity to be at least \(8k\), while Proposition 9(vi) requires the second to be at least \(-3k\). In (34), the corrected coefficient of \(\omega_{P'}^2\) is \(6(13/2)/12=13/4\), larger than the \(5/3\) in (35). The subtraction yielding the discriminant upper bound in (36) fails. [Soulé v1, §§6.2–6.3](https://arxiv.org/html/2611.05217v1#S6.SS2)

## An independent sign check for any rank-two pencil

Let \(f:S\to Y\) be a smooth projective surface over a smooth projective curve with smooth integral fibres. Suppose \(V=f_*M\) has rank two and the generic sections of \(M\) define a base-point-free pencil of fibre degree \(d>0\). Then
\[
d\deg V-M^2\le 0 .
\]
Here the square is the intersection on the surface. Indeed \(V\) is locally free and \(V\otimes k(y)\hookrightarrow H^0(S_y,M_y)\), by the exact sequence for multiplication by a local parameter on the base. The evaluation ideal has no vertical divisorial base locus, since the fibres are integral, and generic base-point-freeness excludes horizontal fixed divisors. Resolve the remaining zero-dimensional base ideal by \(\pi:S'\to S\). The evaluation now defines \(h:S'\to\mathbf P_Y(V)\) and \(h^*\mathcal O(1)=\pi^*M-D\), with \(D\) exceptional. We use the convention of one-dimensional quotients. The morphism \(h\) is generically finite of degree \(d\), and the tautological class on the ruled surface has square \(\deg V\). The projection formula and the negative definite intersection form on exceptional curves give
\[
d\deg V=(\pi^*M-D)^2=M^2+D^2\le M^2 .
\]

Soulé's (28)–(32) bound the point height attached to the line bundle \((\det V)^{\otimes d}\otimes\langle M,M\rangle^{-1}\). To compare this upper bound with a positive-degree height as in (33)–(36), the claimed degrees require \(d\deg V-M^2\ge2k>0\). The pencil inequality rules this out independently of the torsion calculation. If a fixed choice gives a generic base point, its two sections fail the disjoint-zero hypothesis of Proposition 3. Removing a horizontal fixed divisor gives a moving pencil to which the same sign check applies with its own degree. The argument concerns this rank-two height calculation.
