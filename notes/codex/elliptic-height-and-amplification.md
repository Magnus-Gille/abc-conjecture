# A height obstruction for an input-dependent elliptic amplifier

Let \(a+b=c\) be a positive primitive seed and put \(H=c\). On the fixed curve
\[
E_1:v^2=u^3+1
\]
choose the algebraic point \(P\) with \(u^3=-b/c\), \(v^2=a/c\). It has field degree at most six. A point \(Q\in E_1(\overline{\mathbb Q})\) with rational \(t=-u(Q)^3\notin\{0,1,\infty\}\) gives a primitive signed triple, up to sign, by reducing \(t\) and \(1-t\) to a common denominator. The largest absolute coordinate of the triple is within a factor of two of the multiplicative height of \(t\). Moreover \([\mathbb Q(Q):\mathbb Q]\le6\), because its abscissa solves a cubic over \(\mathbb Q\) and its ordinate solves a quadratic over \(\mathbb Q\). This restriction follows from the rational output even if the division point was originally taken in an unrestricted extension.

For any fixed \(D>0\), take any affine subspace of dimension \(r\) in \(E_1(\overline{\mathbb Q})/\mathrm{tors}\otimes_{\mathbb Z}\mathbb Q\). Its base point and spanning directions may depend arbitrarily on the seed. Only
\[
O(1)\bigl(1+C_D\sqrt{1+\log H}\bigr)^r
\]
distinct primitive outputs of height at most \(H^D\) come from that subspace. In particular this is \(H^{o(1)}\) even if \(r=o(\log H/\log\log H)\).

To prove the estimate, use the standard normalization \(h(u)=2\widehat h(Q)+O(1)\) on the fixed curve. The absolute height power identity gives
\[
6\widehat h(Q)=h(t)+O(1)\le D\log H+O(1).
\]
The error is independent of the seed and point. The Néron–Tate pairing is Euclidean on the real span of the chosen directions. For any two candidates their difference is defined over a compositum of fields of degree at most six, hence in degree at most 36. Northcott on this fixed curve gives a constant \(\kappa>0\) such that every nontorsion point of degree at most 36 has canonical height at least \(\kappa\). Indeed there are finitely many such points of canonical height at most one. It also gives a uniform finite bound for torsion differences of degree at most 36, and thus for candidate multiplicity above one canonical-height vector.

The candidate vectors lie in the intersection of the affine subspace with a ball of radius \(O_D(\sqrt{1+\log H})\). Distinct vectors have distance at least \(\sqrt\kappa\). This intersection is contained in an intrinsic ball of the same radius, so disjoint balls of radius \(\sqrt\kappa/2\) give the stated bound.

For the seed point itself, \(\widehat h(P)=\tfrac16\log H+O(1)\), since \(b/c\) is in lowest terms. In a single affine translate of the integer orbit \(\{[n]P:n\in\mathbb Z\}\), the spacing is therefore of order \(\sqrt{\log H}\) and there are only \(O_D(1)\) outputs. If arbitrary division is allowed, so that \([m]Q=[n]P+T\) for arbitrary nonzero integer \(m\), integer \(n\), and algebraic torsion \(T\), the images lie in one rational direction and still give only \(O_D(\sqrt{1+\log H})\) outputs. Replacing integer scalars by arbitrary fractions in the complex multiplication ring of \(E_1\) gives at most two rational directions, hence \(O_D(1+\log H)\) outputs. The calculation applies equally to the rational points on the seed-dependent sextic twist \(y^2=x^3+a^3b^2c\) after transport to \(E_1\). It does not require the output to retain exact coefficient labels and makes no radical assumption.

## A bounded-degree moving output map

Instead of the displayed cubic output map, one may choose a single nonconstant rational map \(f_H:E_1\to\mathbb P^1\) depending on the seed. Suppose it can be written as a ratio of polynomials in \(u,v\) of degrees bounded independently of \(H\), with a joint integral presentation whose coefficient magnitudes are at most \(H^K\) for fixed \(K\). Then the same polylogarithmic conclusion holds for rational outputs of height at most \(H^D\) on the same affine group subspace.

For a finite rational output \(t=s/w\) reduced, impose \(wF-sG=0\) for a presentation \(f_H=F/G\). Reducing powers of \(v\) using the curve equation gives \(A(u)+B(u)v=0\) with bounded-degree integral polynomials of coefficient size \(H^{O_{D,K}(1)}\). The eliminant \(A(u)^2-(u^3+1)B(u)^2\) is nonzero because \(u^3+1\) is nonsquare in \(\mathbb Q(u)\), and \(f_H\) is nonconstant. Thus the algebraic degree of \(Q\) is bounded by an absolute constant depending on the chosen degree bound. The absolute height of an algebraic root of an integer polynomial is at most the logarithm of the polynomial's coefficient 1-norm, by the Mahler-measure bound and Gauss's lemma. Hence \(h(u)=O_{D,K}(\log H)\), and the same bounded-degree Northcott and packing argument applies. At the point at infinity there is at most one candidate, and finite outputs at presentation base points satisfy the same polynomial equation after clearing denominators.

This excludes positive-power amplification by a cyclic elliptic orbit, its full division saturation, or bounded-dimensional group variations followed by one polynomially bounded moving map. It does not bound an independently varying collection of many distinct maps applied to the same point, or a family of group directions whose dimension is too large for the bound to be subpower.

[Silverman, canonical-height comparison](https://doi.org/10.1090/S0025-5718-1990-1035944-5)
