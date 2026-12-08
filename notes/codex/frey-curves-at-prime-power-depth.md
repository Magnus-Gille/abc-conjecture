# Prime-power level lowering and the retained radical of a Frey curve

Let \(a+b=c\) be a primitive positive integer triple. Let \(\ell\ge5\) be prime, and define the odd squarefree retained radical
\[
N=\prod_{\substack{q\text{ odd prime}\\\ell\nmid v_q(abc)}}q.
\]
Primes with zero valuation do not occur in this product. Assume \(v_2(abc)\equiv4\pmod\ell\) and every prime of \(N\) is \(1\bmod3\).

**Mod-\(\ell\) conclusion.** Always \(\ell\le H(N)\), where \(\mu(N)=[\mathrm{SL}_2(\mathbb Z):\Gamma_0(N)]\), \(g(N)=\dim S_2^{\rm new}(\Gamma_0(N))\), and
\[
H(N)=\max\left\{
  \left(\sqrt{\mu(N)/6}+1\right)^{2g(N)},
  \left(\sqrt{\mu(\operatorname{lcm}(4,N))/6}+1\right)^2
\right\}.
\]
In particular, for a fixed finite set \(S\) of primes \(1\bmod3\), there are only finitely many such triples with \(N\) supported on \(S\), even with arbitrary exponents on \(S\) and no bound on the number of other primes in \(abc\).

**Prime-power conclusion.** Assume in addition that \(\ell\nmid N\), \(v_2(abc)\equiv4\pmod{\ell^r}\), and for every odd \(q\not\mid N\) one has \(\ell^r\mid v_q(abc)\). Then an absolute effectively computable constant gives
\[
\log(\ell^r)\ll N\log(2N)\log\log(3N).
\]
In particular the retained radical \(N\) has to grow as \(\ell^r\) grows, at least on the scale
\[
N\gg \frac{\log(\ell^r)}
{\log\log(\ell^r)\log\log\log(\ell^r)}
\]
as \(\ell^r\to\infty\). The bound allows a lower-level weak Hecke system that does not lift to any individual characteristic-zero newform.

## Local hypotheses and the mod-\(\ell\) result

Permute the signed relation and reverse all signs if needed to write it \(A+B=C\), with \(B\) even and \(A\equiv-1\bmod4\). For \(E:y^2=x(x-A)(x+B)\), the displayed model is minimal at odd primes. At an odd prime dividing \(ABC\), reduction is multiplicative and \(v_q(\Delta_{\min})=2v_q(ABC)\). At 2, since \(v_2(B)\ge4\), the conductor exponent is zero when \(v_2(B)=4\). Otherwise reduction is multiplicative with \(v_2(\Delta_{\min})=2v_2(B)-8\). See [Kraus, §4](https://doi.org/10.4153/CJM-1997-056-2) and [Dahmen–Yazdani, §4](https://doi.org/10.4153/CJM-2011-059-8).

The Frey curve is semistable with full rational 2-torsion, so \(E[\ell]\) is irreducible and strongly irreducible for \(\ell\ge5\). At a multiplicative \(q\ne\ell\), the Tate-curve calculation shows that \(E[\ell^r]\) is unramified exactly when \(\ell^r\mid v_q(\Delta_{\min})\). At \(q=\ell\) with multiplicative reduction and \(\ell^r\mid v_\ell(\Delta_{\min})\), it is finite flat. For split Tate reduction, the Kummer representative of the Tate parameter can be made a unit by dividing by an \(\ell^r\)-th power of a uniformizer. Its finite flat Kummer extension descends over an unramified quadratic twist in the nonsplit case. At good reduction, finite flatness is automatic. At each prime of the retained level \(N\), the Tate extension has a unit inertia coefficient already mod \(\ell\), hence the same minimal multiplicative ramification type mod \(\ell^r\).

For \(\ell\nmid N\), these computations at \(r=1\) make \(N\) the exact odd weight-two residual level. Kraus's Theorem 4 would produce a rational full-2 elliptic curve of conductor \(N\) if \(\ell>H(N)\). If \(\ell\mid N\), we already have \(\ell\le N<H(N)\), using \(\mu(4N)=6\mu(N)\) for odd \(N\). [Kraus, Theorem 4 and formulas (7)–(9)](https://doi.org/10.4153/CJM-1997-056-2).

There is no rational full-2 elliptic curve of odd conductor supported on primes \(1\bmod3\). Indeed, it would correspond to a primitive signed \(S\cup\{2\}\)-unit triple whose valuation at 2 is 4, where \(S\) consists of the odd conductor primes. Every unsigned term would be 1 mod 3. A signed relation has mixed signs, and its sum is then \(1\) or \(-1\bmod3\). The correspondence is [Dieulefait–Soto, Proposition 3.6](https://arxiv.org/html/1811.05957v2). In particular, the conductor conclusion from Kraus is impossible.

For fixed \(S\), the finitely many choices of \(N\) bound \(\ell\) effectively. At each remaining \(\ell\), absorb full \(\ell\)-th powers into each coordinate. The coefficient supports are in \(S\cup\{2\}\) and their exponents lie in \([0,\ell-1]\), so there are finitely many fixed diagonal Fermat curves. Their genus is \((\ell-1)(\ell-2)/2\ge6\). Faltings gives finiteness, and each projective solution determines at most one positive primitive triple for its chosen coefficient assignment.

## Keeping the entire prime-power depth in the Hecke algebra

With the additional prime-power hypotheses, \(E[\ell^r]\) is a minimal weight-two deformation at the exact residual level \(N\), by the local calculation above. Let \(\mathbb T\) be the full integral weight-two Hecke algebra at level \(N\), and let \(\mathfrak m\) be the maximal ideal defined by \(E[\ell]\). Minimal \(R=T\) gives a unital map \(\mathbb T_{\mathfrak m}^{\wedge}\to\mathbb Z/\ell^r\mathbb Z\), with the good-prime Hecke operators mapping to the respective traces. This is the universal-ring step in the proof of [Dahmen–Yazdani, Theorem 2.6 and §2](https://doi.org/10.4153/CJM-2011-059-8). Their uniqueness and unramified-coefficient-prime conditions are used to identify the system with a single characteristic-zero eigenform. The ring map itself precedes those conditions.

For a prime \(p\nmid 2\ell N\) write
\[
\mathcal A_p=\{b\in\mathbb Z: |b|\le2\sqrt p,\ b\equiv p+1\pmod4\},\qquad
\mathcal T_p=\mathcal A_p\cup\{p+1,-p-1\}.
\]
The trace of Frobenius on \(E[\ell^r]\) at \(p\) is represented by an integer \(\tau_p\in\mathcal T_p\). If \(E\) has good reduction this is the usual trace, and full rational 2-torsion forces \(a_p(E)\equiv p+1\bmod4\). At a removed multiplicative prime it is the split-sign trace \(\pm(p+1)\) from the Tate representation. Each \(T_p-\tau_p\) therefore maps to zero modulo \(\ell^r\).

### A bounded test for every characteristic-zero eigencharacter

First consider any squarefree \(U\) divisible by \(2N\). Each complex eigencharacter away from \(U\) at level \(N\) comes from a normalized newform \(f\) of some level \(d\mid N\), including any old part. Write \(f^{[U]}\) for deletion from the Fourier expansion of all terms whose index is divisible by a prime of \(U\). These deletions raise level by at most \(U^2\). For a newform at a prime of good level, the deletion is \(1-a_p(f)V_p+pV_{p^2}\), with \(V_j f(z)=f(jz)\). At a prime dividing the level the Euler factor is linear or trivial and the corresponding deletion raises level by at most \(p\). The same Euler-factor deletions apply to the weight-two Eisenstein series \(G(z)=\sum_{n\ {\rm odd}}\sigma_1(n)e^{2\pi inz}\) on \(\Gamma_0(4)\). For these standard operators and the integrality version of Sturm, see [Kraus, Appendix II, Proposition 1 and §8.1](https://doi.org/10.4153/CJM-1997-056-2).

Suppose \(a_p(f)\in\mathcal T_p\) for every \(p\nmid U\) up to \(\mu(L)/6\), where \(L=\operatorname{lcm}(4,N)U^2\) is a common level for \(f^{[U]},G^{[U]}\). The Hasse–Deligne bound excludes \(\pm(p+1)\) for \(f\), so every such coefficient is an integer congruent to \(p+1\bmod4\). Multiplicativity and the weight-two Euler recurrence then give rational integer coefficients of \(f^{[U]}\) up to that bound, all congruent to those of \(G^{[U]}\) mod 4. The weight-two valence bound applied to \(f^{[U]}-(f^\sigma)^{[U]}\) for every coefficient-field embedding \(\sigma\) makes the difference identically zero. Strong multiplicity one at the primes outside \(U\) makes \(f=f^\sigma\), so \(f\) is rational. Mod-4 Sturm applied to the depleted weight-two forms gives \(a_p(f)\equiv p+1\bmod4\) for all \(p\nmid U\).

A rational weight-two newform is the form of an elliptic curve over \(\mathbb Q\) of conductor \(d\), so the congruences say \(\#E_f(\mathbb F_p)\) is divisible by 4 for all but finitely many primes. Katz's torsion criterion gives an isogenous elliptic curve with rational torsion size divisible by 4. A curve with rational 4-torsion can be 2-isogenously replaced by one with full rational 2-torsion. For a model \(y^2=x(x^2+ux+v)\), if \(2R=(0,0)\) rationally then \(x(R)^2=v\), and on the 2-isogenous curve the remaining quadratic whose roots yield the additional 2-torsion has discriminant \(16v\). Kraus in fact gives the full-2 isogeny directly in the proof of his Theorem 4. This is impossible at conductor \(d\mid N\) by the signed unit relation above. [Katz, *Galois properties of torsion points on Abelian varieties*](https://eudml.org/doc/142785), [Kraus, §3.3](https://doi.org/10.4153/CJM-1997-056-2).

Thus each eigencharacter has a witness \(p\nmid U\) with \(a_p(f)\notin\mathcal T_p\), and \(p\le\mu(L)/6\). Start with \(U=2N\). If \(\ell>\mu(L)/6\), all the witnesses already avoid \(\ell\). Otherwise enlarge \(U\) to \(2\ell N\). The new bound remains at most a fixed power of \(2N\) since the initial bound was polynomial in \(N\) and \(\ell\) is at most that initial bound. This follows already from \(\mu(M)\le M^2\). Denote by \(X\) an explicit bound for these permissible witnesses, with \(\log X\ll\log(2N)\).

### A determinant instead of an individual eigenform lift

Let \(T\) be the integral algebra generated by the \(T_p\) with \(p\nmid2\ell N\) acting on the whole space \(S_2(\Gamma_0(N))\). It is finite and torsion-free over \(\mathbb Z\), and its characteristic-zero action is simultaneously diagonalizable. Write \(D=\operatorname{rank}_{\mathbb Z}T\le\dim S_2(\Gamma_0(N))\). If that space vanishes there is no residual modular form and hence no admissible triple. Otherwise choose at most \(D\) distinct witness primes, one per character of \(T\otimes\mathbb C\) before removing repetitions.

For each witness \(p\), set \(B_p=T_p-\tau_p\). The map obtained from minimal \(R=T\), restricted to \(T\), sends every \(B_p\) to zero. At each characteristic-zero character, some \(B_p\) has nonzero value, by construction of the witnesses. Consequently there are integers \(0\le c_p\le D\) for which \(B=\sum_p c_pB_p\) has nonzero value at all characters. In the grid \(\{0,\ldots,D\}^k\) for \(k\) witnesses, each character excludes at most \((D+1)^{k-1}\) grid points since at least one coefficient of its linear form is nonzero. The union of the \(D\) excluded sets is smaller than the grid.

Multiplication by \(B\) on \(T\) has an integer matrix. Its determinant is nonzero since all character values are nonzero. Cayley–Hamilton followed by the mod-\(\ell^r\) map proves \(\ell^r\) divides the determinant, because this map sends \(B\) to zero. For every character, \(|B_p|\le p+1+2\sqrt p\), so
\[
\ell^r\le|\det(B)|\le
  \big(D^2(\sqrt X+1)^2\big)^D.
\]
Finally \(D\ll\mu(N)\ll N\log\log(3N)\) from the index formula and the classical bound on \(\prod_{p\mid N}(1+1/p)\). Taking logarithms proves the asserted depth bound. No assumption of uniqueness of the lowered characteristic-zero form is needed.

## Small checks and limitations

- If \(N=19\), the unique normalized weight-two form has \(a_3=-2\), from the curve \(y^2+y=x^3+x^2-9x-15\) of discriminant \(-19^3\) and \(c_4=448\). It has six points over \(\mathbb F_3\), including the point at infinity. The frey trace has representative \(0,4\), or \(-4\) at 3, so a congruence would require \(\ell^r\) to divide one of \(2,6\). Since \(\ell\ge5\), this rules out the level already mod \(\ell\). The same proof rules out \(N=1\) from the absence of a weight-two cusp form.
- If an odd prime has \(\ell\mid v_q(abc)\) but \(\ell^r\nmid v_q(abc)\), its mod-\(\ell\) representation is unramified there while its mod-\(\ell^r\) representation is ramified. It cannot be dropped in a minimal deformation at the residual level. An individual characteristic-zero lift can also fail even when the deformation is minimal. Dahmen–Yazdani give an actual level-71 example in Remark 2.9 with three weak maps modulo 27 and two characteristic-zero systems.
- At odd multiplicative primes the relevant integer is \(v_q(\Delta_{\min})\). The rational Tamagawa number equals this integer in the split case. In the nonsplit case the component count for type \(I_{2e}\) is 2. For instance \(A=3^{\ell^r}\), \(B=2^{4+\ell^r}\) and \(C=A+B\) give nonsplit reduction at 3, since the tangent coefficient \(B\equiv2\bmod3\), with \(v_3(\Delta_{\min})=2\ell^r\) and Tamagawa number 2. This checks the distinction locally.
- The retained radical bound is a restriction on a growing-exponent family. It supplies a logarithmic lower threshold in the exponent, while an abc estimate requires radical growth on the scale of a fixed power of the triple height. The argument does not provide that bridge.



## A stronger estimate when one small prime is removed

The odd-level argument prior to the depth bound needs no restriction on residue classes of primes dividing \(N\) if a particular prime \(q\ne\ell\) is known to have multiplicative reduction on \(E\) and to be removed. Assume \(\ell\nmid N\), \(v_2(abc)\equiv4\pmod{\ell^r}\), and every odd \(p\notin N\) has valuation divisible by \(\ell^r\), as before. In the exact-level Hecke algebra, \(T_q\) maps to \(\tau_q=\pm(q+1)\bmod\ell^r\). On \(S_2(\Gamma_0(N))\), every eigenvalue of \(T_q\) has absolute value \(\le2\sqrt q<q+1\). Thus its characteristic polynomial \(\mathcal P_q(X)\in\mathbb Z[X]\) gives
\[
0\ne\mathcal P_q(\tau_q)\equiv0\bmod \ell^r,\qquad
\ell^r\le|\mathcal P_q(\tau_q)|\le
(\sqrt q+1)^{2\dim S_2(\Gamma_0(N))}.
\]
There is no need to select any other witness prime or any characteristic-zero lift.

In particular, if \(v_2(abc)>4\) then \(q=2\) is multiplicative and removed. The bound becomes
\[
\ell^r\le (3+2\sqrt2)^{\dim S_2(\Gamma_0(N))},\qquad
\log(\ell^r)\ll N\log\log(3N).
\]
If all normalized newforms at all levels dividing \(N\) are rational, their \(a_2\) values belong to \(\{-2,-1,0,1,2\}\). The integral polynomial \(\prod_{j=-2}^{2}(T_2-j)\) then annihilates the Hecke space. Evaluating it at \(3\) or \(-3\) gives \(\ell^r\mid120\), hence \(\ell^r=5\) for \(\ell\ge5\). This conclusion only asserts a necessary condition.

The fixed-\(S\) finiteness statement also holds under \(v_2(abc)>4\) with no residue-class restriction on \(S\). For \(r=1\), ordinary level lowering at \(\ell\nmid N\) and the norm bound at the removed \(q=2\) bound \(\ell\) in terms of \(N\). For \(\ell\mid N\) one has \(\ell\le N\) directly. Then the same fixed diagonal Fermat curves give finiteness by Faltings. The earlier argument for \(v_2(abc)=4\) works whenever no conductor dividing odd \(N\) admits a curve isogenous to one with full rational 2-torsion. The condition that the primes of \(N\) are \(1\bmod3\) is one sufficient criterion.

