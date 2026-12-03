# Isolated small octic roots modulo prime squares in the central band

Working note, 3 December 2026, baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Fix positive constants \(d_1,d_2\). Count edges \((c,p)\) with odd \(X<c\le2X\), \(p\) prime, \(d_1X^2\le p\le d_2X^2\), and \(p^2\mid h(c)\), where
\[
 h(c)=g(c^2),\qquad g(U)=U^4-32U^3+160U^2-256U+128 .
\]
The estimates below hold for all edges in this band, including those which are isolated on both the seed and prime sides. The previous matching argument allows a power-saving error when passing to isolated edges. Two witnesses at the same prime are not needed in these proofs. [Matching note](abc_octic_middle_matching.md)

## A union of exceptionally good rational approximations

Consider edges for which there are positive coprime integers \(a,b\) and an integer \(e\) satisfying
\[
             e=ac^2-bp,\qquad a\le H,\quad |e|\le H .
\]
Write \(R(X,H)\) for their number. The coefficients \(a,b\) vary with the edge. For \(H\ge1\), \(H\ll X\) and \(\epsilon>0\), the strongest estimate here is \(R(X,H)\ll_\epsilon H^{1+\epsilon}(1+H^4/X^2)^{3/2}\), proved in (A) below. It gives a power saving for every fixed height exponent below \(4/7\). For comparison, two independent approaches give
\[
 R(X,H)\ll_{d_1,d_2,\epsilon}
 H^{1+\epsilon}\big(1+H^4/X^2\big)^2 .                             \tag{1}
\]
At \(H=X^{1/2+\delta}\) it gives exponent \(1/2+9\delta+\epsilon\) for each fixed \(0\le\delta<1/18\). At the power endpoint of this weaker bound a separate sieve argument gives a logarithmic estimate, which also follows with a power saving from (A). For fixed \(0\le\gamma<1/12\),
\[
 R\big(X,X^{5/9}(\log X)^\gamma\big)
   \ll_{d_1,d_2,\gamma} X(\log X)^{9\gamma-3/4}.                    \tag{2}
\]
The exponent \(3/4\) comes from the density of primes splitting in a fixed cyclic quartic field. A denominator bound \(a\le H\) alone only guarantees through Dirichlet approximation a remainder of order \(p/H\). Here \(p/H\) is much larger than \(H\). Thus (A) and (1)–(2) remove a specific subset of central incidences. An unrestricted first-hit bound remains open.

There is no multiple counting from different primitive slopes when \(2H^2<p\). For two putative approximants, \(a_1e_2-a_2e_1=p(a_2b_1-a_1b_2)\) and the left side has magnitude below \(p\), so equality of the two reduced fractions forces the same \(a,b\). For comparison, at a fixed \(p\) the arcs \(|x-b/a|\le H/(pa)\) around reduced fractions modulo one, \(a\le H\), are disjoint in this range. Their total length on the circle is \((2H/p)\sum_{a\le H}\varphi(a)/a\sim(12/\pi^2)H^2/p\) as \(H\to\infty\). This is a geometric measure of the subset of slope space. Its measure does not give the fraction of root-selected incidences it contains.

The number of reduced centres in a fixed ratio interval is of order \(H^2\), exceeding \(X\) already at \(H=X^{1/2+\delta}\). At these heights, even a constant point bound per centre would leave too large an upper bound upon summation. The cofactor lattice groups several centres into the same calculation. The separate [quadratic chart analysis](abc_middle_quadratic_charts.md) covers much wider remainders for a fixed rational centre and smaller growing families. In formulas (3)–(4) below the signed cofactor is \(G(a,e)/p\). The [fixed-cofactor Farey argument](abc_middle_cofactor_farey.md) concerns the different integer \(h(c)/p^2\).

**From Hensel lifting to an affine quartic.** Put
\[
 G(a,e)=a^4g(e/a)=e^4-32ae^3+160a^2e^2-256a^3e+128a^4
\]
and \(G_e=\partial G/\partial e\). In the stated range \(p\nmid a\), \(b\ll_{d_1}a\), and \((a,e)=1\). The integer \(G\) is nonzero by irreducibility. Taylor expansion in the integer shift \(bp\), using \(h(c)=g((e+bp)/a)\), gives
\[
 G=mp,\qquad m+bG_e=kp,\qquad
 |m|\ll H^4/X^2,\quad |k|\ll 1+aH^3/X^2 .                         \tag{3}
\]
The signed integer \(m\) is nonzero. Eliminate \(p\) to get
\[
              kG(a,e)-mbG_e(a,e)=m^2.                               \tag{4}
\]
**The cofactor lattice and a resultant.** With \(M=1+H^4/X^2\), the strongest bound here is
\[
                 R(X,H)\ll_\epsilon H^{1+\epsilon} M^{3/2}.          \tag{A}
\]
At \(H=X^{1/2+\delta}\) this gives exponent \(1/2+7\delta+\epsilon\) for each fixed \(0\le\delta<1/14\). Thus every fixed height exponent below \(4/7\) gives a power saving. The implied constant may depend on the band constants \(d_1,d_2\).

Fix \(m,k\) satisfying (3) and write \(s=|m|\). Primitivity gives \((a,m)=1\), since \(G\equiv e^4\bmod a\) and \((a,e)=1\). Hence \(e\equiv u a\bmod s\) for a root \(u\) of \(g\bmod s\). There are \(O_\epsilon(s^\epsilon)\) such roots for every cofactor which occurs. At odd prime powers this follows from \(\operatorname{disc}(g)=2^{29}\), degree four, and unique Hensel lifting. The 2-part of \(s\) is bounded by 128. The three cases of odd \(e\), twice-odd \(e\), and \(4\mid e\) give valuations 0, 4, and 7 respectively. These assertions for even \(e\) use that \(a\) is odd and the lowest valuation term in the quartic is unique.

The rank-two lattice \(\Lambda=\{(a,e):e\equiv ua\bmod s\}\) has determinant \(s\). Choose a shortest nonzero vector \(v\) in it, so \(\|v\|\ll\sqrt s\) by the elementary two-dimensional lattice bound. For \(x=(a,e)\in\Lambda\) one has \(\det(v,x)\in s\mathbb Z\). Hence \(O(1+H/\sqrt s)\) lines parallel to \(v\) meet the box in lattice points. The vector is primitive in \(\Lambda\). Parameterize the lattice points on each nonempty line as \(x=x_0+n v\), \(n\in\mathbb Z\), taking \(x_0\) to be one point in the box. Write \(D(n)=G_e(x)\), \(N(n)=kG(x)-m^2\). Their degrees are 3 and at most 4. In particular \(G_e(v)\ne0\). The homogeneous cubic \(G_e/4\) is irreducible over \(\mathbb Q\), since its univariate specialization modulo 3 is \(U^3+2U+2\), with no root in \(\mathbb F_3\), and its leading coefficient is 1.

We claim \(D,N\) are relatively prime on **every** rational affine line in this construction. On a line through the origin the only zero of \(D\) is the origin, where \(N=-m^2\). On another line write its equation \(L(a,e)=t\ne 0\) for a rational linear form. A common zero of \(D,N\) would give a projective zero of both \(G_e\) and
\[
                 k t^4 G(a,e)-m^2 L(a,e)^4.
\]
Irreducibility of the binary cubic forces it to divide the latter quartic over \(\mathbb Q\). This is impossible. The four zeros of \(g\) are real and distinct, namely \(\sec^2((2j+1)\pi/16)\), \(0\le j\le3\). At the three critical points of this monic quartic the values of \(g\) have signs \(-,+,-\). Thus \(k t^4 g\) at the critical points has both signs if \(k\ne0\), while \(m^2L(1,U)^4\) is nonnegative. For \(k=0\), the nonzero constant \(N\) suffices directly.

Equation (4) gives \(D(n)\mid N(n)\). The values \(D(n)\) are nonzero at all admissible points, since the binary cubic has no rational projective zero and \(a>0\). The nonzero integer resultant \(\operatorname{Res}_n(D,N)\) is an integral polynomial combination of \(D,N\). Hence \(D(n)\) divides it. Its magnitude is at most \((2+H)^C\) for an absolute exponent \(C\), since the degrees are bounded, \(x_0\ll H\), \(v\ll\sqrt s\ll1+H\), and \(m,k\ll1+H^2\) in the stated range. Each signed divisor gives at most three \(n\) since \(D\) is a cubic. The ordinary divisor bound gives \(O_\epsilon(H^\epsilon)\) points per line, uniformly in its slope, offset, and the coefficients. For fixed \(a,e,m,k\), equations (3)–(4) determine \(p,b\) and at most one positive \(c\). Summing over the \(O(M)\) possible \(k\)'s and the cofactor lattices costs
\[
 \ll_\epsilon H^\epsilon M\sum_{1\le s\ll M}s^\epsilon(1+H/\sqrt{s})
 \ll_\epsilon H^{1+O(\epsilon)} M^{3/2},
\]
since \(M\ll1+H^2\). Rescaling \(\epsilon\) proves (A).

The same proof retains the separate ranges \(0<|m|\le S\le M,\ |k|\le K\). Its bound is \(\ll_\epsilon H^{1+\epsilon}(1+K)\sqrt S\). For bounded \(k\) this permits any fixed height exponent below \(2/3\), even with unrestricted \(m\) in (3). An anisotropic form for \(a\le A,\ |e|\le E,\ H=\max(A,E)\ll X\) is
\[
  \ll_\epsilon H^\epsilon(1+K)(S+\sqrt{A E S}).
\]
Indeed, rescale the two coordinates by \(A^{-1},E^{-1}\), respectively, before choosing a shortest vector. The determinant becomes \(s/(AE)\), bounding the number of parallel lines by \(O(1+\sqrt{AE/s})\). Clearing the scaling keeps the original univariate polynomials integral. The case \(k=0\) drops out since (5) below forces \(a\mid3\), hence bounded \(b\). By (3), \(p=-G/(bG_e)\ll1+|e|\) for bounded \(a\), ruling out that case at sufficiently large \(X\).

**Direct comparison with published dimension growth.** For each \((m,k)\), this is a geometrically irreducible degree-four surface in \((a,e,b)\). Viewed as a polynomial linear in \(b\), it is primitive because no homogeneous linear factor of \(G_e\) can divide \(kG-m^2\). On such a line the degree-four term and the nonzero constant cannot cancel identically. The surface is not cylindrical over a curve: if its defining polynomial depended on only two linear forms, some constant nonzero vector \((u,v,w)\) would annihilate it by directional differentiation. The coefficient of \(b\) then forces \(u\partial_a G_e+v\partial_e G_e=0\). The binary cubic \(G_e/4=e^3-24ae^2+80a^2e-64a^3\) has distinct roots, so it is not a cube of a single linear form. Thus \(u=v=0\), after which the same derivative forces \(w=0\). This covers \(k=0\) too. Vermeulen's affine dimension-growth theorem gives \(O_\epsilon(H^{1+\epsilon})\) points per surface uniformly in its coefficients. Each such point determines \(p=G/m\) and then at most one positive \(c\). Summing the parameter ranges proves (1). [F. Vermeulen, *IMRN* 2024, Theorem 1.2 and Definition 1.1](https://arxiv.org/html/2311.05433v2#S1)

**Independent elementary bound.** Reducing (3) and \(e=ac^2-bp\) modulo \(a\) gives
\[
 be^3\equiv-m,\qquad ke\equiv3mb\pmod a,\qquad a\mid ke^4+3m^2.  \tag{5}
\]
In particular \((a,m)=1\). If \(ke^4+3m^2\ne0\), its divisors give \(X^{o(1)}\) choices for \(a\) at fixed \((e,m,k)\). Then \(b\) is fixed modulo \(a\) and \(b\ll a\), so there are \(O(1)\) choices for \(b\). More precisely, for \(a\le A,\ |e|\le E,\ H=\max(A,E)\ll X\), this bounds the nonzero branch by
\[
 (1+E)(1+H^4/X^2)(1+AH^3/X^2)X^{o(1)}.
\]
If \(ke^4+3m^2=0\), then \(k\ne0\) and \(|e|\ll\sqrt{|m|}\ll H^2/X\). Each of the \(O(A(1+H^2/X))\) resulting \((a,e)\) allows \(O(1)\) primes of size \(\asymp X^2\) since they divide its nonzero value \(G\) of size \(O(H^4)\). Per prime there are at most two seeds since \(ac^2\equiv e\pmod p\) and the input interval is shorter than \(p\). This recovers the power saving through \(H<X^{5/9-\epsilon}\) without dimension growth. The same divisibility by \(p\) alone gives \(O(A(1+E))\) for arbitrary rectangular bounds \(A,E\ll X\).

**Logarithm at the endpoint.** Put \(H=X^{5/9}(\log X)^\gamma\) and \(M=H^4/X^2\), so \(M=H^{2/5+o(1)}\). Any odd prime \(q\mid G(a,e)\) is prime to \(a\) by primitivity and gives a root \(e/a\) of \(g\bmod q\). This polynomial has discriminant \(2^{29}\) and cyclic quartic splitting field \(\mathbb Q(\zeta_{16})^+\). A degree-one prime in the quartic field splits completely, so \(q\equiv\pm1\bmod16\). Every prime divisor of \(m\), apart from 2, therefore lies in these two progressions. An upper-bound sieve in one integer variable, omitting 2 and sieving out the disallowed prime progressions, gives \(O(M/(\log M)^{3/4})\) possibilities for signed \(0<|m|\ll M\). Equivalently one can use the standard upper bound for nonnegative multiplicative functions and Mertens' estimates for the fixed modulus. [Frobenian multiplicative means, Loughran–Matthiesen, §2](https://arxiv.org/abs/1904.12845)

Fix one such \(m\). If \(3\nmid a\), equation (5) determines \(e^4\equiv-3m^2/k\pmod a\), with \(k\) a unit. If \(3\mid a\) then \(3\mid k\). Replace the modulus by \(q=a/3\) and the coefficient by \(k'=k/3\), so \(k'e^4\equiv-m^2\pmod q\), with \(k'\) a unit when \(q>1\). Otherwise set \(q=a\), \(k'=k\). Moduli 1 allow the elementary bound below. In either case count \(k'\) in a symmetric interval of length \(O(K_a)\) where \(K_a=1+C a M/H\) for a sufficiently large fixed \(C\). Nonunit coefficients cannot occur when \(q>1\). Each admitted residue \(e\bmod q\) admits \(O(1+H/a)\) integers \(|e|\le H\).

The number of fourth roots of \(D/k'\) among the units mod \(q\), for \((D,q)=1\), equals the character sum over all Dirichlet characters mod \(q\) of order dividing four, evaluated on \(D/k'\). This follows from orthogonality on the finite abelian unit group. It includes at most \(2\cdot4^{\omega(q)}\) characters (also for powers of 2). The principal character contributes \(O(K_a)\) on summing \(k'\). For each nonprincipal character on an interval of length \(L\), Burgess's estimate with \(r=2\) gives
\[
                   \ll L^{1/2}q^{3/16+o(1)} .
\]
For an imprimitive character use its primitive conductor and inclusion–exclusion over the remaining primes of the modulus, costing at most \(q^{o(1)}\). The exponent \(r=2\) is admissible for arbitrary conductors. Bounds for \(L\) below one are unnecessary when the full interval contains no terms. For multiples of 3 the rescaled length is comparable to \(K_a\) in the large-\(a\) range. [D. A. Burgess, *Proc. London Math. Soc.* 13 (1963), 524–536](https://doi.org/10.1112/plms/s3-13.1.524)

For \(a\ge H/(\log H)^{10}\), take \(L\asymp K_a\). We have \(L\ge H^{2/5-o(1)}\). The bound beats \(L\) by a power of \(H\), even after summing the \(q^{o(1)}\) characters, since \(2/5>3/8\). Thus the number of root residues summed over \(k'\) is \(O(K_a)\). Summing \((1+H/a)K_a\) in this range costs \(O(H M+H\log H)=O(HM)\). For the smaller \(a\) bound the roots by \(2\cdot4^{\omega(a)}\) for each admissible \(k'\). Summing \((1+H/a)(1+C a M/H)4^{\omega(a)}\) over \(a\le H/(\log H)^{10}\) costs \(O(H(\log H)^4+HM/(\log H)^7)=O(HM)\), using \(4^{\omega(a)}\le\tau_4(a)\). The case \(k=0\) has \(a\mid3\) by (5), and is included. Hence there are \(O(HM)\) candidates for fixed \(m\). Equation (5) fixes \(b\bmod a\) and leaves \(O(1)\) choices. Multiplying by the bound on admissible \(m\) gives \(\ll HM^2/(\log M)^{3/4}\), which proves (2). This proof permits \(ke^4+3m^2=0\) throughout.

## What root distribution would suffice?

For each split prime let \(0\le r<p^2\) run over the eight lifted roots. Their total number for \(P<p\le2P\) is \(\asymp P/\log P\), by the two splitting residues modulo 32. A central edge requires a normalized root \(r/p^2\) in the arc \([0,2X/P^2]\), of length \(O(P^{-3/2})\) at \(P\asymp X^2\). If the normalized multiset had star discrepancy \(D(P)\), this would give
\[
  \#\text{edges}\ll (P/\log P)\big(P^{-3/2}+D(P)\big).
\]
Thus a uniform discrepancy \(o((\log P)/\sqrt P)\) suffices. Qualitative equidistribution allows an error of order \(o(P/\log P)\), which need not be \(o(\sqrt P)\). The heuristic expected count in one central dyadic shell is only \(O(1/(X\log X))\). That heuristic assumes control inside shrinking arcs.

* Duke–Friedlander–Iwaniec prove equidistribution of roots of an irreducible quadratic with negative discriminant modulo **primes**. Tóth treats positive discriminant. Ngo improved the positive-discriminant Weyl linear-form estimate in 2024, obtaining quantitative uniform distribution over integer moduli in arithmetic progressions. Neither is an octic theorem at prime-square moduli. Shkredov–Shparlinski–Zaharescu's later modular-square-root work averages \(x^2\equiv p\pmod q\) over a variable prime right-hand side and moduli. A fixed octic root is a different sequence. [Duke–Friedlander–Iwaniec, *Annals* 141 (1995)](https://annals.math.princeton.edu/1995/141-2/p08) · [Tóth, *IMRN* (2000)](https://doi.org/10.1155/S1073792800000404) · [Ngo, *BLMS* 56 (2024)](https://doi.org/10.1112/blms.13108) · [Shkredov–Shparlinski–Zaharescu, *Math. Z.*](https://doi.org/10.1007/s00209-024-03436-5)
* Kowalski–Soundararajan's Chinese-remainder equidistribution uses families of composite moduli with increasing numbers of distinct factors. Chunlin Wang's Theorem 1.2 averages over degree-one ideals ordered by norm. Wang explicitly separates the restrictions to prime ideals and perfect-power norms as further questions. Welsh's Proposition 9 is a genuine unconditional spacing theorem for arbitrary irreducible degree, including this octic. It controls simultaneous vectors \((r/m,\ldots,r^{7}/m)\bmod1\) in seven-dimensional balls of radius \(1/M\) for \(M<m\le2M\). A small first coordinate alone gives a long slab, containing far too many such balls at \(M\asymp P^2\). [Kowalski–Soundararajan](https://arxiv.org/abs/2003.12965) · [Wang, introduction and Theorem 1.2](https://arxiv.org/html/2108.05496#S1) · [Welsh, *Algebra & Number Theory* 16 (2022), Proposition 9](https://arxiv.org/pdf/2008.00538#page=14)
* Prem Prakash Pandey's 2023 cyclotomic roadmap poses a conjecture on small least roots modulo prime squares and derives its higher-degree conclusion conditionally. The polynomial here is the minimal polynomial of a **secant** of a primitive 32nd root's angle. Pandey's hypothesis concerns the ordinary cyclotomic polynomial. The 2026 degree-\(2q\) squarefree preprint was withdrawn and stipulated prime \(q\), which excludes degree eight. The OpenAI–collaborators result for an arbitrary irreducible quartic does apply to \(g(u)\) with unrestricted integer \(u\), but a small exceptional proportion among \(u\asymp X^2\) need not have small relative size among the \(O(X)\) perfect squares there. Its degree-eight general result concerns sixth powers. [Pandey, Conjecture 1.3 and Theorem 1.4](https://arxiv.org/html/2303.06610v1#S1) · [Withdrawn preprint, v2](https://arxiv.org/abs/2608.10335v2) · [OpenAI formal scope](https://github.com/openai/math/blob/main/lean/docs/020.md)

**Testing a Chebyshev smooth-value construction.** Cung and Hong's 10 March 2025 preprint, Theorem 3.8 and the following paragraph, obtains arbitrarily smooth values of ordinary \(T_8(n)\) along sparse Chebyshev compositions. Their §2 recurrence omits the factor 2 before the product of the variable and the preceding term. The ensuing composition and factorization identities and the formula for our octic use the conventional first-kind normalization. A direct reciprocal use here would ask for odd \(C=1/T_L(A/B)\) with coprime integers \(A,B\), \(B>0\), and odd \(L\ge3\). In fact every such integer has \(|C|=1\). Hence this source's particular odd-index construction cannot even supply a sparse family of growing odd seeds free of the central prime band. [Cung–Hong, Theorem 3.8](https://arxiv.org/html/2503.07793v1#S3.SS5)

To see this, set \(F_L(A,B)=B^L T_L(A/B)\). Since \(A\mid F_L\mid B^L\), necessarily \(|A|=1\). Changing its sign only changes the output sign. Write \(F=F_L(1,B)\). No odd divisor of \(B\) can divide \(F\), since \(F\equiv2^{L-1}\pmod B\). For odd \(B\) we therefore have \(|F|=1\). For \(B\equiv2\bmod4\), oddness of \(C\) gives \(|F|=2^L\). For \(4\mid B\), express \(F=2^{L-1}V_L\), where \(V_0=2, V_1=1, V_n=V_{n-1}-(B/2)^2 V_{n-2}\). Every \(V_n\) for \(n\ge1\) is odd. This contradicts the required \(v_2(F)=L v_2(B)\).

For uniformity in \(L\) take the ordinary Lucas parameters \((P,Q)=(2,B^2)\) for odd \(B\), and \((1,(B/2)^2)\) for \(B\equiv2\bmod4\). Then \((P,Q)=1\), and the companion term \(V_L\) is respectively \(2F\) or \(2^{1-L}F\), so \(|V_L|=2\). For \(B\ge3\) the pair is nondegenerate: if its root ratio were a root of unity then its sum with its reciprocal, \(4/B^2-2\), would be a rational algebraic integer. A primitive prime divisor of \(U_{2L}=U_L V_L\) would have to be 2. In the first case 2 divides the discriminant and in the second it already divides \(U_3=P^2-Q\). Bilu–Hanrot–Voutier's theorem for indices exceeding 30 therefore gives \(L\le15\). [Bilu–Hanrot–Voutier, *J. reine angew. Math.* 539 (2001)](https://doi.org/10.1515/crll.2001.080)

For the seven remaining odd indices \(3\le L\le15\), odd \(B\) must divide \(2^{L-1}\pm1\), and \(B\equiv2\bmod4\) must have \(B/2\mid3\), by evaluating the possible constants of \(F_L(1,B)\mp2^L\) at zero. The [exact recurrence check](abc_middle_small_roots_literature_check.py) exhausts these candidates. None gives \(B\ge3\). The cases \(B=1,2\) have \(|C|=1\) whenever the integer reciprocal is odd, by \(T_L(1)=1\) and \(T_L(1/2)=\cos(L\pi/3)\).

## Fermat quotients and the Hensel digit

If \(0\le u<p\) is a root of \(h\bmod p\), its unique lift has the form \(u+pj\), where \(j\equiv-(h(u)/p)/h'(u)\pmod p\). Here \(c<p\), so the small root must have \(j=0\) at the same time as \(u=c\) lies in a short specified interval. Chebotarev counts the primes admitting roots but imposes neither of these tests.

There is an exact version of the Wieferich analogy. In the quadratic étale algebra modulo \(p^2\) with \(s^2=1-c^2\), put \(z=(1+s)/c\). At a root of \(h\bmod p\), both \(c\) and \(1-c^2\) are units. Then \(z^{-1}=(1-s)/c\), and the elementary Chebyshev identity gives
\[
     h(c)/c^8=T_8(1/c)=(z^8+z^{-8})/2.
\]
Thus \(p^2\mid h(c)\) means \(z^{16}=-1\pmod{p^2}\). Its reduction already has order 32. With \(\chi=(\frac{1-c^2}{p})\), it lies in the residue-field norm-one subgroup of order \(p-\chi\) (the split group is isomorphic to \(\mathbb F_p^\times\)). Since \(32\mid p-\chi\) and \(p\nmid(p-\chi)/32\), \(p^2\mid h(c)\) is equivalent to \(z^{p-\chi}=1\pmod{p^2}\). This is a Fermat-quotient zero for a root-selected point in a quadratic algebra varying with \(c\).

There is also a formula with a fixed cyclotomic number and an ordinary integer Fermat quotient. Choose a primitive \(32\)nd root of unity \(w\), put \(\alpha=2w/(1+w^2)\), and work locally at a prime above \(p\equiv\pm1\bmod32\) in \(\mathbb Q(w)\). All the quantities below are units where required. The Frobenius automorphism \(\sigma\) sends \(w\) to \(w^p\) and fixes \(\alpha\) for both congruence classes. For a local unit put
\[
 \delta(x)=(x^p-\sigma(x))/(p\sigma(x))\pmod p.
\]
This is additive on products, and \(\delta(w)=0\). For a rational integer \(c\) prime to \(p\) it is the ordinary quotient \(q_p(c)\). If \(c\equiv\alpha\bmod p\), then \(c/\alpha=1+pt\) with \(\sigma(t)=t\), and \(\delta(c/\alpha)=-t\bmod p\). Consequently the second-digit condition is exactly
\[
 q_p(c)=q_p(2)-\frac{H_p(\bar w^2)}{1+\bar w^{2p}},\qquad
 H_p(v)=\sum_{j=1}^{p-1}(-1)^{j-1}v^j/j .
\]
Here bars denote residue-field images. The formula follows by expanding \((1+w^2)^p\) and using \(p^{-1}\binom pj\equiv(-1)^{j-1}/j\). The target on the right is fixed by the choice of prime and conjugate. Summing over the eight conjugates gives \(7q_p(2)\), since their product is the constant coefficient 128. Opposite roots share their target. This checks the normalization at both splitting classes. As \(v^{16}=1\), it is a linear combination of sixteen reciprocal progression sums over \(1\le j<p\). Thus the open task can be phrased as a correlation between a small first residue, its ordinary Fermat quotient, and an explicitly determined finite logarithm. Finite-polylogarithm congruences supply arithmetic descriptions of such targets. An estimate for this correlation at moving primes would be a further result. [Mattarei–Tauraso, *Journal of Number Theory* 133 (2013)](https://doi.org/10.1016/j.jnt.2012.05.036)

For a split torus, even replacing \(z\) by a small rational residue is obstructed. If \(z\equiv v/w\pmod{p^2}\) in one split factor, \(p\nmid w\), then
\[
 p^2\mid c(v^2+w^2)-2vw .
\]
The right side is strictly positive and \(\ll X\max(|v|,|w|)^2\). Consequently every such representation has height \(\gg p/\sqrt X\asymp P^{3/4}\). A short interval of ordinary integer representatives of length \(P^{1/2}\) cannot directly contain this point.

There is nonetheless an unconditional thinning of actual central edges using a published Fermat quotient result. For \(N\asymp P^{1/2}\), let \(S_p(a,N)=\sum_{n\le N,\,p\nmid n}\exp(2\pi i a q_p(n)/p)\) for ordinary integer Fermat quotients. Shparlinski's printed Corollary 9 allows \(O(P^{1/2+\delta})\) exceptional primes at short lengths. His stronger Theorem 8, taken with \(\nu=8\), gives
\[
 \sum_{p\sim P}\max_{(a,p)=1}|S_p(a,N_p)|^{16}
       \ll N^{16} P^{o(1)},\qquad N_p\asymp N.
\]
Indeed its large-sieve bracket is \(P^3+N^8+\min\{N^8P^{1/2},N^4P^2\}\ll N^8\). Hence \(\ll P^{1/4+o(1)}\) primes can have some \(|S_p|>N P^{-1/64}\), and these account for only \(O(X^{1/2+o(1)})\) of the actual octic edges (at most eight per prime). Thus ordinary integer Fermat quotients already have useful additive cancellation at nearly all candidate edges. A single preselected algebraic trace with second digit zero need not force a large exponential sum on ordinary integer bases. [I. E. Shparlinski, *Bull. London Math. Soc.* 43 (2011), Theorem 8 and Corollary 9](https://arxiv.org/html/1104.3909#S3.SS1)

Stephan Baier's 20 July 2026 preprint supersedes his two March submissions and gives a genuine unconditional prime-square estimate. Theorem 6(ii) bounds a bilinear sum with additive phase \(\ell\sqrt{j m}\bmod p^2\). At a root of \(g\), take \(j\) as the corresponding unit class modulo \(p^2\). Our unknown seed satisfies \(c^2=j\bmod p^2\). Selecting only \(m=1\) leaves a trivial bound of order \(L\) for bounded weights. The second term alone in Baier's bound for unit weights on the frequencies is of order \(L\sqrt{M}\,p^{1/2}\), with \(M\) the ambient length of the \(m\) interval. Multiplying \(c\) by \(v\) to create the classes \(m=v^2\le M\) only increases the available trivial signal to \(O(L\sqrt M)\). The published estimate demands cancellation from many varying right-hand sides. [Baier, Theorem 6(ii), inequality (22)](https://arxiv.org/html/2605.01635v3#S1.SS4) · [Version and superseded manuscripts](https://arxiv.org/abs/2605.01635v3)

A recent square-modulus large-sieve paper by S. Baier (18 September, revised 24 October 2026) improves the critical \(N=Q^3\) excess exponent from \(1/2\) to \(1/3\) under Hooley's Hypothesis \(R^*\). It sums over all reduced classes modulo \(q^2\), not eight specified Hensel roots. Even the conjectured \((Q^3+N)(QN)^\epsilon\) large-sieve bound by itself has a \(Q^3\) term, far too large to control the short-frequency root sum of the matching note at \(N\asymp\sqrt Q\). This is distinct from the *multiplicative amplification* in the ordinary Fermat-quotient application, where the effective length is \(N^8\). Baier's separate journal article published on 27 April 2026 studies conditional improvements via higher additive energies of modular square roots. [October v4 preprint](https://arxiv.org/abs/2609.21195v4) · [April publication, *Hardy–Ramanujan Journal*](https://doi.org/10.46298/hrj.2026.17906)

## Radical of the least common multiple

Set \(F(t)=h(2t+1)\) and \(L(T)=\mathrm{lcm}_{1\le t\le T}|F(t)|\). For a central interval \(P<p\le2P\) with \(P\asymp T^2\), restrict the sum
\[
     \log(L(T)/\operatorname{rad}L(T))
      =\sum_p (v_p(L(T))-1)_+\log p
\]
to that interval. Divided by \(\log T\), this sum is bounded above and below by constant multiples of the number of seed-prime edges there: there are at most eight roots per prime, and the maximum valuation is bounded by the degree and the size of \(p\). This detects even a single exceptional seed at its prime. The lcm itself retains the full exponent of an isolated square.

Globally, the condition \(\log(L(T)/\operatorname{rad}L(T))=o(T\log T)\) is equivalent to the unmasked large-square tail of \(F\) having upper density tending to zero with the cutoff. The primes \(p\le T\) cost \(O(\pi(T)\log T)=O(T)\) in the displayed log sum. For \(p>T\), each prime-square witness contributes at least \(\log T\) per distinct prime, and at most eight inputs per prime are possible. Conversely the total large-prime log excess is bounded by the sum of \(\log|F(t)|\) over the offending inputs, with each seed charged only its own factorization. The intervening sieve from a large fixed cutoff \(Y\) to \(T\) has \(O(T/Y+\pi(T))\) inputs. This equivalence describes the unmasked octic large-square event. Earlier-layer failures can mask it in a joint density.

Sah's radical conjecture, stated precisely as Conjecture 1.2 in Entin's *Israel Journal of Mathematics* paper (volume 273, 2026), would imply this condition because \(\log L(T)\le(7+o(1))T\log T\) and the conjecture gives \(\log\operatorname{rad}L(T)\sim7T\log T\). The upper bound follows by subtracting the small-prime contribution from \(\sum\log|F(t)|=(8+o(1))T\log T\). The eight roots at primes in the two split classes yield \((1+o(1))T\log T\) even using only first powers up to \(T\), and recording their maximum exponents in the lcm costs only \(O(T)\). Entin's unconditional Theorem 3 does apply to the decomposition \(F=g\circ(2t+1)^2\), giving the lower coefficient \(7/W_{8,4}=7/15\) in place of the conjectural 7 for the radical. Cilleruelo's conjecture about \(L\) alone concerns the overlap of prime powers between inputs and does not give the needed comparison with its radical. I. Viglino's 29 October 2026 preprint proves a ray-class ideal result and local estimates averaged over polynomial coefficients. Its higher-degree result is a conditional reduction involving dispersion and large-prime collisions. Neither provides the fixed-octic isolated-edge estimate. [Entin, Theorem 3 and Conjectures 1.1–1.2](https://arxiv.org/html/2401.05184v4#S1) · [2026 publication](https://doi.org/10.1007/s11856-025-2832-0) · [Viglino, October 2026](https://arxiv.org/abs/2610.39911)

The \(7/15\) coefficient is already recorded in the previous [literature note, §3](abc_transfer_recent_literature.md), along with the project-specific improvement \(7/10\). Both lower coefficients leave a gap of order \(T\log T\) from the asymptotic required by this comparison.

## Reproducible finite checks

The [Python check](abc_middle_small_roots_literature_check.py) tests the norm-one torus and fixed cyclotomic finite-logarithm formulas at the selected and neighboring Hensel digits in 96 cases at \(p=31,97,127,193\), the pencil identities in 2,330 cases, and the cubic remainders for 2,400 rational line and coefficient choices. The off-scale pair \((c,p)=(109,31)\) has exact valuation 2 and provides a positive control. The script independently enumerates the split-class candidates in the \(X=256\) shell by trying every possible cofactor magnitude through 577 and every numerator \(b\) through \(4a+1\), evaluating the homogeneous quartic directly modulo the candidate modulus squared.

The [C++ census](abc_middle_small_roots_census.cpp) exhausts exactly the subclass \(a,|e|\le H=\sqrt X\) for \(X=2^j\), \(j=8,10,\ldots,30\), \(X^2<p\le2X^2\). For each primitive \((a,e)\), it tries each permitted \(|m|\le577\) with quotient \(p=G/m\) in the band, then every possible \(b\equiv-m/e^3\bmod a\), \(1\le b\le4a+1\). The bound 577 is the sum of absolute coefficients of \(G\) and \(H^4=X^2\). The cofactor filter retains unsigned integers supported on 2 and primes \(\pm1\bmod16\), with 2-adic valuation 0, 4 or 7. These valuations follow directly by substitution according as \(e\) is odd, twice odd, or divisible by four, using oddness of \(a\) whenever \(e\) is even. Quotients in the table are candidate integers and may be composite. The second-digit count additionally requires \((a,b)=1\) and \(p\mid m+bG_e\), before the square-seed and primality tests.

| Shell(s) | Primitive \((a,e)\) | Cofactor quotients | Quotients \(\pm1\bmod32\) | Second-digit passes |
|---|---:|---:|---:|---:|
| \(X=2^8\) | 319 | 53 | 18 | 0 |
| \(X=2^{28}\) | 326,397,351 | 48,527,700 | 15,984,280 | 0 |
| \(X=2^{30}\) | 1,305,549,535 | 194,099,996 | 63,932,934 | 0 |
| All twelve shells | 1,740,757,540 | 258,806,337 | 85,246,256 | 0 |

All twelve shells have zero edges **in the stated rational-approximation subclass**. The unrestricted range also contains the cases with every small-denominator approximation having a large remainder. To reproduce from this directory:

```sh
python3 abc_middle_small_roots_literature_check.py
g++ -O3 -Wall -Wextra -std=c++17 abc_middle_small_roots_census.cpp -o /tmp/abc-middle-roots-census
/tmp/abc-middle-roots-census 8 10 12 14 16 18 20 22 24 26 28 30
```

The direct search covered small roots modulo prime squares, degree-one prime powers, Teichmüller and Fermat quotients, the cyclic conductor-32 octic and its reciprocal Chebyshev chart, square-modulus sieves, and square factors of decomposable polynomials. I found no source establishing an unrestricted \(o(X)\) count for the central octic band. The rational-approximation pencil uses the second Hensel digit and the cofactor congruence lattice in (A). The separate application of Shparlinski’s theorem removes primes with unusually large ordinary Fermat-quotient Fourier coefficients. Neither forces the remaining central incidences to be sparse.
