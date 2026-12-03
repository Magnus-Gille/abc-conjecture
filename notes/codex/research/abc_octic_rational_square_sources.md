# The Chebyshev octic square problem is a corollary of Visser's 2024 tables

## Exact source and quotient

Write T_m(cos θ) = cos(mθ). For each d in {1, −1, 2, −2}, consider the affine rational points on T₈(x) = d y². The map

    s = 4x² − 2,    z = 4dxy,    F(s) = 2(s+2)(s⁴−4s²+2)

sends these points to the genus-two curve D_d given by z² = d F(s). Indeed, s⁴−4s²+2 = 2T₈(x). The change w=s+1 gives F(s)=2G(w) for G(w)=(w+1)(w⁴−4w³+2w²+4w−1).

Robin Visser's 2024 Warwick doctoral thesis *The Effective Shafarevich Conjecture*, Table 6.21, isogeny classes 222 and 227, already gives the complete rational point counts for all four twists. For d=±2 scale z by 1/2. For class 227's first equation additionally replace the tabulated coordinate by −w. Class 222's first and second equations are −G and −2G, respectively. Class 227's first and second equations become G and 2G. The legend defines a starred count as only known up to height 10⁷. Each of the four counts used below is unstarred, as is the rank 1 in each row. Section 6.1.5 explains the two-Selmer rank computations; its two exceptions involve other equations. Section 6.1.10 describes the Chabauty and Mordell–Weil sieve computations. The row for 2G has minimal discriminant 2³¹, conductor 2²⁰ and rational torsion of order 2. The public companion text table identifies the equation and the rank but omits the point count. [Table legend, printed p. 209](https://warwick.ac.uk/fac/sci/maths/people/staff/visser/thesis.pdf#page=228) · [Class 222, printed p. 248](https://warwick.ac.uk/fac/sci/maths/people/staff/visser/thesis.pdf#page=267) · [Class 227, printed p. 249](https://warwick.ac.uk/fac/sci/maths/people/staff/visser/thesis.pdf#page=268) · [Visser's machine-readable equations](https://warwick.ac.uk/fac/sci/maths/people/staff/visser/genus2/genus2_good2_stats.txt)

| d | Class, equation in the pair | #D_d(Q) | Finite (s,z) on z²=dF(s) | Finite x with T₈(x)=d y² |
|---|---|---:|---|---|
| 1 | 227, second | 4 | (−2,0), (2,±4) | −1, 0, 1 |
| −1 | 222, second | 2 | (−2,0) | none |
| 2 | 227, first | 4 | (−2,0), (0,±4) | none |
| −2 | 222, first | 4 | (−2,0), (−1,±2) | −1/2, 1/2 |

Each D_d has a single rational point at infinity. Direct substitution supplies every finite point listed, reaching the published count. The lifting condition is x²=(s+2)/4; when s=−2 one must test x=0 in the original equation, where T₈(0)=1. The finite y-coordinates are ±1 for d=1, and ±1/2 for d=−2. The reciprocal monic octic h(t)=t⁸−32t⁶+160t⁴−256t²+128 satisfies h(t)=t⁸T₈(1/t). Thus h(t)=u² has exactly (t,u)=(±1,±1) in the affine plane and two rational points at infinity. The polynomial T₈ has leading coefficient 128, so its own smooth square model has no rational points at infinity. These coordinate changes distinguish the two statements, even though the smooth projective curves are isomorphic.

The point classification follows from Visser by a polynomial identity. This audit did not find a separate publication stating it verbatim in Chebyshev coordinates. An independent explicit argument is a verification and a possible shorter presentation. Priority for a previously open rational-point problem would be unsupported.

## An independent four-disk verification for d=1

Here the external input can be reduced to Visser's unconditional rank upper bound 1 for J=Jac(D₁). The following computation checks the point count without using the point-count column. The accompanying script uses only exact rational polynomial arithmetic in SymPy and checks the listed congruences. It does not recompute the global two-descent.

Work on D₁:z²=F(s). The affine F₃ points are (1,0),(2,1),(2,2); together with ∞ these are the four good-reduction disks. Let P=(2,4), B=(−2,0) and put D=[P+B−2∞]. Cantor addition with Mumford convention z=v mod u gives D=(s²−4,s+2). Computing D+10[P−∞] over Q and reducing its coefficients mod 81 gives

    u=s²+27s+5,    v=7s+53   (mod 81).

The two simple Hensel roots represent points P′ and B′, with P′=(20,4) and B′=(7,21) modulo 27. Thus the Jacobian logarithm of 10[P−∞] pairs against regular differentials as the sum of the integrals from P to P′ and from B to B′. Write L₀,L₁ for the two pairings with ds/(2z) and s ds/(2z). The local coordinates are s−2 near P and z near B since F′(−2)=4. At B one has

    s+2=z²/4+O(z⁴),    ds/(2z)=dz/F′(s)=(1/4+O(z²))dz.

All coefficients in these expansions are 3-integral. Near P, the s-coordinate difference is 18 mod 27. Consequently L₀≡3 mod 9: the P contribution vanishes, and the B contribution is z(B′)/4 mod 9. For L₁+2L₀ the P contribution is 18·(2+2)/(2·4)=9 mod 27. The B contribution is z(B′)³/(3·4²)≡9 mod 27. Terms starting at z⁵ in the integral vanish modulo 27 because their coefficients before integration are integral and j−v₃(j)≥3 for j≥5. Hence

    λ=L₁/L₀,    (λ+2)/3 ≡ 2 (mod 3).

The logarithm is nonzero, and rank at most one implies ω=(s−λ)ds/(2z) annihilates J(Q). In each of the disks of ∞ and (2,±4), its reduction is nonzero, giving at most one rational point there: the first power in the integral in a uniformizer dominates all higher powers for an argument in 3Z₃. At ∞ one may use the parameter s²/z; the leading term of s ds/(2z) is a unit differential. In the disk of B write z=3t and H(z)=∫_B^(s,z) ω. For z≠0, modulo 3,

    H(z)/(3z) ≡ −(λ+2)/(3·4) + t²/4² ≡ t²−2.

Here terms involving (λ+2)z²/3 in H(z)/z gain an extra factor of 3, and all higher integrals vanish at this precision. Squares in F₃ are 0 and 1. Thus B is the only rational point in that disk. This recovers all four points of D₁ over Q independently of Visser's reported point count.

Run the certificate next to this note with `python abc_octic_visser_chabauty.py`.

## Multiples of eight and the finite squareclass obstruction

For m=8k, k≥1, T_m=T₈∘T_k. By the table, a finite rational x with T_m(x) in any of the four squareclasses must have T_k(x)∈{0,±1,±1/2}. To see that x lies in the same set, solve u+u⁻¹=2x. Then u^k+u^−k=2T_k(x)∈{0,±1,±2}, so u^k, hence u, is a root of unity. Therefore 2x is a rational algebraic integer of absolute value at most 2. Direct evaluation supplies the complete list: x=0,±1 always give T_m=1, and x=±1/2 give 1 if 3 divides k and −1/2 otherwise.

In particular, if x is any rational outside these five values, the squarefree part of T_m(x) includes an odd prime. That prime occurs in the numerator in lowest terms, since a denominator prime p>2 has v_p(T_m(x))=m v_p(x), an even integer, by the leading coefficient 2^(m−1). For integer odd c≥3 the reciprocal h(c) has an odd prime of odd valuation. The point classification removes four fixed squareclasses, leaving open all moving cofactors in a central-square sieve. It does not bound the frequency of primes p of size comparable to c² with p² dividing h(c).

## A fixed starting triple at every generation

For each fixed rational x outside the five displayed values, choose one odd prime q_j with odd positive valuation in T_(2^j)(x), for every j≥3. No q_j can occur in any other dyadic stage. Its denominator is a unit at q_j, and 0 is sent to −1, then to 1 forever, by the recursion t↦2t²−1 modulo q_j. In the quadratic algebra over F_q, a root u of u²−2xu+1 has u^(2^(j+1))=−1 since u^(2^j)+u^(−2^j)=0. The two roots are distinct here, since x=±1 would give T_(2^j)(x)=1. Its exact multiplicative order is 2^(j+2). Frobenius fixes u or sends it to u⁻¹, so q_j≡±1 modulo 2^(j+2).

In the paper's notation x=(b₀−a₀)/c₀ lies strictly between 0 and 1 and has reduced odd denominator c₀>1, excluding all five values. As −d_j/c_j=T_(2^j)(x) and c_j=c₀^(2^j) is a square, q_j divides |d_j| to odd exponent. The parity matrix at these successive primes is the identity. Every r of these terms |d_j| therefore generate a multiquadratic compositum of exact degree 2^r, and the product of their squarefree parts on j=3,…,n−1 is at least ∏(2^(j+2)−1). The manuscript already proves their prime supports disjoint. For a prescribed finite set S one can omit all its primes as soon as 2^(j+2)−1>max(S). The extra assertion here is the absolute, sharp threshold j≥3 for one odd exponent, uniformly over unrestricted seed denominators. Earlier project work gives eventual witnesses away from any finite set for all seeds with denominator supported on a fixed set of primes, including stronger assertions for exponents other than two. For the particular seed (1,8,9) the earlier argument already gives **two** distinct odd-valuation primes at every j≥2 and disjointness across j. The general argument does not improve that case. [Earlier denominator-supported theorem](abc_transfer_smooth_support_powers.md) · [Earlier two-factor theorem for (1,8,9)](abc_transfer_two_coprime_factors.md) An exponent of one contributes nothing to W_n. The product bound has logarithm of order n², whereas log c_n grows as 2^n. [Manuscript, equations (2.3)–(2.7)](../../../paper/main-v5.tex)

Index 3 is sharp for a universal assertion about |d_j|. Take the primitive seed (233930115,10478411804,10712341919). It gives d₂=−70259696347563139199². To find it, the substitution X=2(y+1)/x²−8, Y=2X/x on y²=T₄(x) gives Y²=X(X²+16X+32). The point (−4,−8) corresponds to x=1. Its seventh multiple gives |x|=10244481689/10712341919. The script independently checks the primitive seed and the square directly, which suffices for sharpness.

## Published neighbors and scope

Tafazolian and Top study the finite-field geometry of Chebyshev curves, using φ_m(u+u⁻¹)=u^m+u^−m. In this normalization φ₈(2x)=2T₈(x); the scalar is relevant for rational square values. Their projected curves explain the form of the quotient. The field in their maximality results is finite. [Tafazolian and Top, *On certain maximal hyperelliptic curves related to Chebyshev polynomials*](https://arxiv.org/abs/1902.06262v2)

Hernández's 2026 genus-three octics have branch polynomials ((x²+1)²−2a²x(x²−1))((x²+1)²+2a²x(x²−1)), a product of rational quartics for rational parameter a. The eight roots of T₈ form a transitive Galois orbit since 2cos(π/16) generates the real degree-eight 32nd cyclotomic field. Hence the smooth hyperelliptic curves cannot be Q-isomorphic. Van Bommel, Maistret, Shi and Sutherland (October 2026 version) add ten curves to the database of Jacobians good away from 2; Visser's exact two rows already predate that extension. [Hernandez, JNT, with the family's equation](https://escholarship.org/uc/item/9kr5b2m2) · [van Bommel et al., §5.1](https://arxiv.org/html/2606.09512v2#S5.SS1)
