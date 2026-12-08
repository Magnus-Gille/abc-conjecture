# Frey curve modular degree, discriminant and torsion-field thresholds

For a primitive positive triple \(a+b=c\), order \(a\le b\), put \(R=\operatorname{rad}(abc)\), \(h=\log c\), and \(s=\log(c/a)\). Let \(\delta_{1,N}\) denote the level-\(N\) optimal modular degree of its Frey isogeny class. With absolute effective constants,
\[
\log\delta_{1,N}=\log R+h-\log(1+s)+O(\log\log(3R)).
\]
Consequently \(\delta_{1,N}\le R^{2+o(1)}\) is exactly the full abc exponent on this class. The exact inequality \(\delta_{1,N}\le R^2\), or the same upper bound on the full congruence modulus, gives \(c\ll R(\log(3R))^2\). For every admissible Jacquet–Langlands factorization \(N=DM\), the weaker premise \(\delta_{D,M}\le R^{2+o(1)}\) likewise gives the full abc exponent. The exact threshold \(\delta_{D,M}\le R^2\) gives \(c\le R\exp(O(\log R/\log\log R))\). These are criteria on actual numerical modular invariants. Known general upper bounds do not establish those degree thresholds.

## Normalization and the comparison with Faltings height

Choose a signed permutation \(A+B=C\) with \(B\) even and \(A\equiv-1\pmod4\), and use \(E:y^2=x(x-A)(x+B)\). The displayed discriminant and invariant are
\[
\Delta_0=16(ABC)^2,\qquad c_{4,0}=16(A^2+AB+B^2),\qquad j=256(A^2+AB+B^2)^3/(ABC)^2.
\]
At odd primes the displayed model is minimal, and a prime dividing \(abc\) has multiplicative reduction with geometric component number \(v_p(\Delta_{\min})=2v_p(abc)\). For example if \(p\mid C\), then \(A^2+AB+B^2\equiv A^2\not\equiv0\pmod p\). The other two possibilities are identical. At 2, with \(t=v_2(B)\), the exponent \(v_2(N)\) is respectively \(5,3,3,0,1\) for \(t=1,2,3,4,\ge5\). Hence \(N=2^{v_2(N)-1}R\). For \(t\le3\) the displayed discriminant exponent \(4+2t<12\) is minimal. For \(t\ge4\) substitute \(x=4X,y=8Y+4X\) to obtain
\[
Y^2+XY=X^3+(B-A-1)X^2/4-ABX/16.
\]
The new \(c_4\) is odd, hence this is minimal at 2, with \(v_2(\Delta_{\min})=2t-8\). In an admissible factorization \(D\) is squarefree with even number of primes and \((D,M)=1\). Thus additive 2 necessarily stays in \(M\), and 2 can be in \(D\) only on its multiplicative branch.

The quadratic \(A^2+AB+B^2\) is comparable to \(c^2\), as \(\max(|A|,|B|)\asymp c\). There is no odd cancellation in \(j\) and at 2 the cancellation is bounded. Thus the absolute logarithmic height is \(h(j)=6h+O(1)\). Also
\[
\log\max(1,|j|)=2s+O(1),\qquad h_{\mathrm{non}}(j)=\log|\Delta_{\min}|+O(1)=6h-2s+O(1).
\]
For the first identity use \(b\asymp c\), and for the second use \(h(j)=h_{\mathrm{non}}(j)+\log\max(1,|j|)\) over \(\mathbb Q\). Equivalently, the finite denominator differs from the minimal discriminant only by an absolute bounded power of 2. The finite-height inequality \(h_{\mathrm{non}}(j)\le(6+\epsilon)\log R+O_\epsilon(1)\), as in the shape of the claimed IUT-dependent explicit Theorem A(i), would miss precisely the term \(2s\) when one uses this single Frey model. The absolute height inequality \(h(j)\le(6+\epsilon)\log R+O_\epsilon(1)\) has the full abc coefficient. No IUT-dependent assertion is used here.

Choose the complex period ratio \(\tau\) in the modular fundamental domain and put \(Y=\Im\tau\). The Fourier expansions of \(j\) and of the modular discriminant \(\Delta(\tau)\) yield \(Y\asymp1+\log\max(1,|j|)\asymp1+s\) and \(-\log|\Delta(\tau)|=\log\max(1,|j|)+O(1)\). Silverman's formula gives, up to an absolute convention constant,
\[
12h_F(E)=\log|\Delta_{\min}|-\log|\Delta(\tau)|-6\log Y+O(1),\qquad
2h_F(E)=h-\log(1+s)+O(1).
\]
The optimal curve \(E_0\) of the rational isogeny class differs in Faltings height by \(O(1)\): a rational isogeny of bounded degree and its dual give the two bounds. Frey's period identity, in Pastén's equation (5), then reads
\[
\delta_{1,N}=(2\pi c_f)^2\|f\|^2_{\rm Pet} e^{2h_F(E_0)}\asymp\frac{\|f\|^2_{\rm Pet}\,c}{1+s}.
\]
Here \(f\) is Fourier normalized, the Petersson integral is unnormalized by the volume of \(X_0(N)\), and the Manin constant \(c_f\) is a positive integer bounded absolutely by Pastén's Corollary 10.2 with fixed additive set \(\{2\}\). The Rankin–Selberg identity gives \(\|f\|^2_{\rm Pet}\asymp N L(\operatorname{Sym}^2 f,1)\) in unitary normalization, up to the bounded local correction at 2. Watkins gives the effective lower bound \(L(\operatorname{Sym}^2 f,1)\gg1/\log(3N)\) for this family, since its symmetric-square conductor is comparable to \(R^2\). The upper bound by a fixed power of \(\log(3N)\) is recorded in Delaunay's Section 5. These yield the displayed exact logarithmic relation. In particular, \(\delta_{1,N}\le R^2\) implies \(c\ll R\log(3R)(1+\log c)\); first taking logs and bounding \(\log c\ll\log(3R)\) gives the sharper stated consequence.

## Shimura quotients and explicit spectral certificates

Pasten's Theorem 6.1 yields for every admissible pair
\[
\delta_{1,N}\le 163^{\omega(D)}\delta_{D,M}\prod_{p\mid D}v_p(\Delta_{\min}).
\]
In the product the valuations are geometric component sizes at multiplicative primes. A nonsplit multiplicative prime usually has much smaller rational Tamagawa number. The product is at most \(d(|\Delta_{\min}|)\), whose logarithm is \(O(h/\log(2+h))\) from the usual divisor bound and \(\log|\Delta_{\min}|\le6h+O(1)\). Consequently
\[
\log\delta_{D,M}\ge \log R+h-O\!\left(h/\log(2+h)+\omega(D)+\log(2+h)+\log\log(3R)\right).
\]
This gives the Shimura-degree criterion at exponent 2 uniformly in \(D\), since \(\omega(D)\ll\log R/\log\log(3R)\). If the two-sided cases in Theorem 6.1(b) apply, for example when \(M\) contains at least two odd primes, the reverse estimate to logarithmic relative error holds as well. The always-valid one-sided comparison also shows \(\delta_{D,M}\ge R^{4/3-o(1)}\), since \(h\ge(\log R)/3\). To justify substitution when \(h\) is large relative to \(R\), the function \(h-Ch/\log(2+h)-C\log(2+h)\) is increasing for sufficiently large \(h\).

For the classical quotient let \(r_f\) denote the full integral congruence modulus as in Agashe–Ribet–Stein. Their Theorem 2.1 gives \(\delta_{1,N}\mid r_f\), with equality of local valuations at every prime whose square does not divide \(N\). Thus \(r_f\le R^2\) suffices, including additive 2. For squarefree \(N\) the two integers agree. At nonsquarefree \(N\), an argument for the odd congruence modulus alone would still need control of the dyadic factor.

For either modular or Shimura quotient, any integral prime-to-level Hecke operator that acts as zero on all spectral constituents except the target rational newform and as a nonzero integer \(b\) there certifies \(\delta_{D,M}\mid b\). Indeed it acts as \(b\) times the target projector, whose denominator in the endomorphism ring is exactly the modular degree by Pastén's Lemma 5.6. Include the full space of differentials on the chosen curve, including old constituents, in any such test. If \(a_\ell(f)\) is an isolated eigenvalue of \(T_\ell\) on the full space, the squarefree monic polynomial \(P\) of all distinct complementary eigenvalues is integral. The certificate is \(|P(a_\ell(f))|\le (2\sqrt\ell+|a_\ell(f)|)^{\deg P}\). Multiple operators are also allowed: use a product of integral polynomials, each annihilating a scheduled set of complementary constituents, while taking nonzero target values. In particular, if \(3\nmid N\), full rational 2-torsion forces \(a_3(f)=0\) by Hasse and \(a_3\equiv4\pmod4\). The exact certificate \(0<|P(0)|\le R^2\), or the sufficient trace count \(\deg P\le 2\log R/\log(2\sqrt3)\), gives the appropriate conclusion. This is a checkable sufficient condition independent of the height. Isolation alone supplies no size control on \(P(0)\). If its degree is bounded for a fixed \(\ell\), the lower bound \(R^{4/3-o(1)}\) forces bounded \(R\). I did not find an unconditional construction of an unbounded family satisfying the nontrivial spectral size threshold from isolation alone.

On the classical modular curve one can first cut to the target Atkin–Lehner sign block. For each exact prime power \(p^{v_p(N)}\) use \(1+w_p(f)W_{p^{v_p(N)}}\), where \(w_p(f)\) is the target sign. Their product is an integral endomorphism that acts by \(2^{\omega(N)}\) on the target sign block and by zero elsewhere. It commutes with \(T_\ell\) at good primes, so the isolation test can be made within that full block, including its old constituents. The extra factor is subpower in \(R\). For an exact classical threshold at \(\ell=3\), the sufficient count becomes \((2\log R-\omega(N)\log 2)/\log(2\sqrt3)\). If 2 is additive, its exact power \(2^{v_2(N)}\), not 2, is used in this projector.

Pastén's 2026 Theorem 1.1 gives \(h_F(E)\ll M\varphi(D)\log\ell\) for a good \(\ell\). Even when \(\ell\) is fixed and \(D\) minimizes \(\varphi(D)/D\), the RHS is on the scale \(N/\log\log(3N)\) or larger as a bound, far above \(\log R\). The older polynomial comparison of modular degrees uses a ratio and cannot replace an absolute upper bound. The existing prime-power level-lowering argument in `notes/codex/frey-curves-at-prime-power-depth.md` likewise bounds a congruence depth at a lower level, not the projector denominator at full or Jacquet–Langlands level.

## Fontaine bounds and symmetric powers

Choose a rational prime \(\ell\nmid 2R\), and let \(K_r=\mathbb Q(E[\ell^r])\). At a multiplicative odd \(p\ne\ell\), the Tate parameter has valuation \(m_p=v_p(\Delta_{\min})\). The inertia image on \(E[\ell^r]\) is tame cyclic of order \(e_p=\ell^{\max(0,r-v_\ell(m_p))}\), by the upper-right monodromy entry, including nonsplit reduction after an unramified quadratic extension. Its root-discriminant exponent at \(p\) is \(1-1/e_p\). At 2 the root-discriminant exponent is at most \(v_2(N)\le5\): the normalized different integrates \(1-1/|I^u|\) in upper numbering, bounded by the Artin conductor integral of codimensions for the full Tate module. At \(\ell\), good reduction gives a finite flat torsion group over \(\mathbb Z_\ell\), and Fontaine's 1985 Theorem A and its corollary bound the normalized different exponent by \(r+1/(\ell-1)\). Consequently
\[
\operatorname{rd}(K_r)\le 32\,\ell^{r+1/(\ell-1)}\!
\prod_{\substack{p\mid R\\p\ne2}}p^{1-1/e_p}\le32 R\,\ell^{r+1/(\ell-1)}.
\]
The least \(\ell\nmid 2R\) is \(O(\log(3R))\) by Chebyshev. Thus an independent inequality \(h(j)/6\le(1+\epsilon)\log\operatorname{rd}(K_1)+O_\epsilon(\log\ell)\) for that choice would reach the full abc coefficient. The stated Fontaine theorem supplies the upper bound on \(\operatorname{rd}(K_1)\), with no such height comparison.

For a fixed positive symmetric-power order \(u\), at each odd multiplicative prime the characteristic-zero local monodromy on \(\operatorname{Sym}^u V_\ell E\) has one Jordan block of size \(u+1\). Its conductor exponent is \(u\), independent of the nonzero valuation \(m_p\). The 2-adic conductor contribution is bounded in terms of \(u\) by the bounded original conductor and the tensor-product inequality for Artin conductors. Therefore \(N_{\operatorname{Sym}^u}\asymp_u R^u\). The top Hodge line \(F^u\) is \(\omega_E^{\otimes u}\) and has Arakelov degree \(u h_F(E)+O_u(1)\) with the induced tensor metric. A sharp bound twice that degree by \((1+\epsilon)\log N_{\operatorname{Sym}^u}+O_{u,\epsilon}(1)\) is already the missing elliptic bound after division by \(u\). A concrete local obstruction to obtaining it merely from conductors or bounded-depth torsion ramification is the sequence of Tate curves with parameters \(p^{m}\) as \(m\) grows through \(\ell\)-units. Their \(\ell\)-adic local representations are isomorphic by scaling the extension class by an \(\ell\)-adic unit, so all these local conductor and symmetric-power data agree while the minimal discriminant valuation is unbounded. This is a local obstruction only.

## Checks and primary sources

- For \((a,b,c)=(1,15,16)\), take \((A,B,C)=(-1,16,15)\). Then \(R=30\), \(N=15\), \(\Delta_{\min}=225\), and \(j=241^3/225\). The genus formula gives \(g(X_0(15))=1\), so the optimal quotient has degree 1 and the complementary spectral certificate is the constant 1.
- For \((1,2,3)\), take \((-1,-2,-3)\). Then \(R=6\), \(N=96\), \(\Delta_{\min}=576\), and \(j=21952/9\). The denominator omits the full additive \(2^6\) term in the minimal discriminant, as required.
- Dieulefait–Soto, Prop. 3.1 and Lemma 3.3, https://arxiv.org/html/1811.05957v2
- Pastén, equation (5), Cor. 10.2, Lemma 5.6 and Thm. 6.1, https://arxiv.org/pdf/1705.09251
- Agashe–Ribet–Stein, Thm. 2.1 and §2.1, https://www.math.fsu.edu/~agashe/math/moddeg2.pdf
- Watkins, published Lemma 3.4, degree identity and Appendix A, https://magma.maths.usyd.edu.au/~watkins/papers/degphi.pdf
- Delaunay, §5, https://jtnb.centre-mersenne.org/item/10.5802/jtnb.420.pdf
- Fontaine, Thm. A and corollary, https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf
- Pastén, 2026 Theorem 1.1, https://arxiv.org/pdf/2609.17390
- Mochizuki–Fesenko–Hoshi–Minamide–Porowski, statement of the IUT-dependent Thm. A(i) for the normalization comparison only, https://www.jstage.jst.go.jp/article/kodaimath/45/2/45_175/_article
