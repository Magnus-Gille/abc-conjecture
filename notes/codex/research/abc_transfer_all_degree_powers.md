# Effective smooth support and all-degree valuation witnesses

## Effective smooth support and omitted primes

Use `S={∞} ∪ supp(c) ∪ T`, `s=#S`, `P_S=max{p finite in S}` or
1 and `Q_S=∏p`. In an all-outside-`S` proper-power relation, separate
an `S`-unit coefficient and an integer base supported outside `S`.
The nonempty outside support ensures the base is a nonzero
`S`-nonunit as required by Theorem 2.2. For the two-step quartic an empty outside support gives a square equation with base 1 under Theorem 2.1(i). For the first-step quadratic use exponent 3 and base 1 under Theorem 2.1(ii).
The first-step quadratic `1-2X²` suffices for every `m≥3`. It has
two simple roots, as required in the proof of Theorem 2.2, and its
LeVeque parameters are `(m,m)` for Theorem 2.1(ii). The two-step
quartic is needed for `m=2`; its four roots are simple and satisfy
Theorem 2.1(i). The reduced rational argument `D/H` has height
`log H` because `|D|<H` and `(D,H)=1`.
[Bérczes et al., Theorems 2.1 and 2.2](https://arxiv.org/html/2310.09704#S2)

For the quadratic use

\[
 C=4^{48s}(40s)^{76s}2^{24}P_S^4(\log^*P_S)^{6s},\quad M=2C\log C.
\]

For bounded `s`, `M=O_s(P_S^4(log(2P_S))^(6s+1))` and the
logarithm of the height bound in (2.9) is
`O_s(m³+m² log Q_S)`. With `m≤M`, the logarithm of the uniform
height bound is `O_s(P_S^12(log(2P_S))^(18s+3))`. The quartic square
bound has log only `O_s(log Q_S)`. Thus bounded-cardinality support
sets may vary with `c` under `P_S≤(log log c)^η` for any `η<1/12`.
With no cardinality bound and all primes in `S` ≤ `Y`, the inequalities
`π(Y)=O(Y/log Y)` and `sum_{p≤Y}log p=O(Y)` show `log C=O(Y)` and
the height bound is at most `exp(exp(O(Y)))`. This allows
`Y≤η log log log H` for small absolute `η` in the gcd assertion.
For the squareclass estimate alone, the log of its prefactor is
`O(Y)`, so `Y≤η log log H` for small fixed `η` still gives a lower
bound `k_out ≥ (log H)^(1/2048)`.

The first layer also permits deleting `T`. An even valuation pattern
outside `T` is precisely `d_1=σ k y²`, with `k` squarefree and odd
supported in `T`, and `σ∈{1,-1}`. In the quadratic field with
radicand `-2σk`, the integer `2|D|+y√(-2σk)` has norm `2H²`.
At every odd prime dividing `H` its ideal is coprime to its conjugate,
since a shared prime would divide `4D`. Thus the prime must split and
one of the two ideals gets the entire exponent. The prime 2 is
ramified because the squarefree radicand is even. Each sign and `k`
therefore yields at most `2^ω(H)` ideals. In the imaginary case
there are at most six units. In the real case the two conjugates
are positive and the generator lies between `√2H` and `(2+√2)H`.
The ratio interval is shorter than the smallest possible totally
positive norm-one unit above one. Such a unit has integer trace
≥3, so it is at least `(3+√5)/2`. Therefore there are only
`O(2^(ω(H)+ω(T)))` such ordered starts, uniformly in the primes in
`T`. For `m≥3`, the quadratic height bound already applies to
nonempty outside support. For `j≥2`, the quadratic and quartic
height bounds together give eventual exclusion for every start.

At `j=0`, define `A_m(c,T)` as the sum of `k^(-1/m)` over all
positive `m`-power-free `k` supported in `T` and coprime to `2c`.
A common divisor `m` of the outside-`T` valuations corresponds to a
unique representation `|d_0|=k y^m` of this kind. The two signs give
`(φ(c)/c)c^(1/m)A_m(c,T)+O_{P,T,m}(1)` such starts. The square–cube
intersection has exponent six and hence `O_{P,T}(c^(1/6))` starts.
The prime exponents ≥5 contribute `O_T(c^(1/5))`: handle exponent
five by `Σ_{u supported on T} u^(-1/5)<∞`, and above five use
`O_T(c^(1/7)(log c)^(|T|+1))`. A missing outside support is already
counted among the squares. Combining all depths, with `P,T` fixed,
the fraction ever failing the nonempty gcd-one assertion is

\[
 c^{-1/2}A_2(c,T)+c^{-2/3}A_3(c,T)+O_{P,T}(c^{-4/5}).
\]

For the proper-power question with no deleted primes both coefficients
are 1. Unit differences at depth zero affect `O(1)` starts. The
uniform-height threshold work is about whole valuation gcds and
squareclasses. It leaves large individual repeated factors and the
fixed-orbit defect bound open.

## Smooth-denominator valuation witnesses in every atom

Fix a degree \(d\), finite prime sets \(P,T\), and a \(d\)-admissible seed whose initial total \(c\) has support in \(P\). Denote the one-shot degree-\(m\) transfer by \((a^{(m)},b^{(m)},c^m)\), with \(D^{(m)}=b^{(m)}-a^{(m)}\). Thus \(D^{(m)}/c^m=T_m((b-a)/c)\) and \(\gcd(D^{(m)},c)=1\) for every \(m\).

For every global index \(k\in\Lambda_{d,j}\), put \(K=\operatorname{rad}(k)\) unless \(k\) is a power of two, when put \(K=4\), and let \(m=k/K\). The identity
\[
  \Phi_k(U,V)=\Phi_K(U^m,V^m)
\]
holds for these choices. The multiset of permissible primes in \(k\) is fixed by \(2d\), so \(K\) runs through a fixed finite set. Put \(\Omega=\sqrt b+i\sqrt a\). Both real and imaginary parts of \(\Omega^m\) may have either sign, but their squares are \(b^{(m)},a^{(m)}\) respectively. Since each coordinate atom is unchanged by either of these sign changes, the cyclotomic identity gives
\[
   A_k(a,b)=A_K(a^{(m)},b^{(m)}).
\]
Sign independence follows directly from expression in \(e_1^2=(U+V)^2\) and \(e_2=UV\) as in phase 9. Also \(k\nmid2d^j\) forces \(k\ge2^{j+1}\), so \(m\to\infty\) uniformly over the layer's indices.

For \(m>2\), choose a divisor \(\ell\mid m\) in the finite set consisting of \(4\) and the odd primes dividing \(d\). Use any odd prime of \(m\) if there is one, otherwise use \(4\). Set \(r=\varphi(K)/2\), \(x=D^{(m/\ell)}/c^{m/\ell}\), and
\[
  F_{K,\ell}(X)=A_K(1-T_\ell(X),1+T_\ell(X)).
\]
By homogeneity and exact transfer composition,
\[
  2^r A_k(a,b)=c^{rm} F_{K,\ell}(x),\qquad h(x)=(m/\ell)\log c.
\]
At projective slope \(a/b=\rho_\zeta\) the normalized difference \((1-\rho_\zeta)/(1+\rho_\zeta)\) is \((\zeta+\zeta^{-1})/2\). Thus \(A_K(1-X,1+X)\) has \(r\) distinct roots in \((-1,1)\). Chebyshev critical values are in \(\{1,-1\}\), so \(F_{K,\ell}\) has \(r\ell\ge3\) distinct simple roots. There are finitely many such polynomials, with degrees bounded in terms of \(d\).

Take \(S\) to include the infinite place and every prime in \(P,T\) or dividing \(2d\). If positive atom valuations outside \(S\) are nonempty with gcd bigger than one, extract their common \(q\)-th power in the rational integers, obtaining \(F_{K,\ell}(x)=b y^q\) with \(b\in O_S^\times\), \(y\in\mathbf Z\setminus O_S^\times\), \(y\ne0\). Theorem 2.2 of Bérczes et al. bounds \(q\) uniformly over this finite family; then Theorem 2.1 bounds \(h(x)\), since the polynomials have at least three simple roots. For empty outside support use \(q=2,y=1\) and Theorem 2.1 directly. The lower bound on \(k\), together with the finite bounds on \(K,\ell\), makes \(h(x)\) exceed all of these effective thresholds for all sufficiently large \(j\), uniformly across the rows and all the atoms.

For every integer \(q\ge2\) and each sufficiently late layer, *each* atom therefore supplies one prime outside \(T\cup\{p:p\mid 2d\}\) with a valuation nonzero modulo \(q\). These primes are distinct across the atoms by phase 9's disjoint order residues, and their valuations in \(E_{d,j}\) are exactly their atom valuations. The number of independent witnesses in the layer is at least
\[
  |\Lambda_{d,j}|=\tau(2d^{j+1})-\tau(2d^j)
  \sim \omega(d)\!\prod_{p\mid d}v_p(d)\,j^{\omega(d)-1}.
\]
Each corresponding prime satisfies \(k\mid p-1\) or \(k\mid p+1\), so \(p\ge k-1\). In particular the squarefree kernel (the product of primes of odd valuation) is at least
\[
  \prod_{k\in\Lambda_{d,j}}(k-1)\ \ge\ \exp(\Omega_d(j^{\omega(d)})).
\]
The bound and witness count apply to any fixed admissible orbit by taking \(P\) to contain the support of \(c\). They allow valuation three or higher at every witness.

### Sign, index and content checks

For every \(m\ge1\), write \(\Omega^m=R+iI\) with real \(R,I\). The exact identities
\[
 R^2+I^2=c^m,\qquad
 R^2-I^2=\Re(\Omega^{2m})=c^mT_m((b-a)/c)
\]
give \(a^{(m)}=I^2,\ b^{(m)}=R^2\), for odd and even \(m\). Changing the sign of \(I\) interchanges the arguments of the homogeneous cyclotomic polynomial. Changing the sign of \(R\) interchanges and negates them. Symmetry and the even total degree \(\varphi(K)\) preserve the value in both cases. Thus no root choice or absolute-sign ambiguity enters the factor identity.

Write \(k=\prod_p p^{e_p}\) and use \(K=\prod_{e_p>0}p\) except when the support is just \(\{2\}\), when \(K=4\). Then \(m=k/K\) is integral and \(\operatorname{rad}(m)\mid\operatorname{rad}(K)\). To check the identity, suppose \(z^m\) has order \(K\). The order \(r\) of \(z\) divides \(mK=k\); for every \(p\mid K\), \(v_p(r)-\min(v_p(r),v_p(m))=v_p(K)>0\), so \(v_p(r)=v_p(k)\). The converse follows from the same equality. The nonzero roots are all simple, and the two polynomials are monic, giving equality before and after homogenization. For example, in the mixed case \(k=2^a q^b\) for an odd prime \(q\) and \(a,b\ge1\), the choice is \(K=2q,\ m=2^{a-1}q^{b-1}\). If \(b\ge2\) choose \(\ell=q\). If \(b=1,a\ge3\) choose \(\ell=4\). The exceptional mixed cases are \(2q\) and \(4q\). If \(k=q^b\), the corresponding exceptional case is \(q\), and if \(k=2^a\) it is \(k=4\) or \(8\). In general, outside the pure-two case, \(m\le2\) exactly when every odd exponent is one and the exponent of two is at most two. The uniform witness theorem discards those finitely many indices. If an exceptional index still has \(\varphi(k)/2\ge3\), one can treat its fixed degree-\(\varphi(k)/2\) polynomial directly and recover the same conclusion for large seed height. The low-degree exceptional list for that variant is \(k\in\{3,4,5,6,8,10,12\}\).

Explicitly let \(K_d=\max(4,\operatorname{rad}(2d))\), \(L_d=\max(\{4\}\cup\{q:q\text{ odd prime},\ q\mid d\})\), and choose \(j\) with \(2^{j+1}>2K_d\). Then \(m>2\) and \(h(x)\ge 2^{j+1}\log c/(K_d L_d)\). Outside the chosen finite set \(S\), each prime is odd and avoids every divisor of \(2d\), so the division by \(d\) in the normalized layer leaves its valuation unchanged. One may form the normalized factors by stripping primes dividing \(2d\) from each positive \(|A_k|\). Their product is \(E_{d,j}\) by the exact systematic content in companion v2, including odd \(d\). They are pairwise coprime since the original-seed ratio has a single exact order modulo any prime outside \(2d\). This avoids relying on the transferred seed being \(d\)-admissible.
