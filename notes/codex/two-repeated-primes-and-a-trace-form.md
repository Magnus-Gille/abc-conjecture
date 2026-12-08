# A trace–Thue improvement for two moving repeated primes

Let \(0\le\delta<1\), \(\tau=1-\delta\), and \(L_\delta=\max(8,\lceil4/\tau\rceil)\). The number of positive primitive triples \(a+b=c\le X\) with \(R=\operatorname{rad}(abc)\le c^{1-\delta}\) and at most two primes occurring to exponent at least two is
\[
O_{\delta,\varepsilon}(X^{E_\delta+\varepsilon}),\qquad
E_\delta=\max\left\{
 \frac{L_\delta}{2L_\delta-1}\tau,\ \min\left(\frac{75-78\delta}{140},\frac{7-8\delta}{13}\right)
\right\}.
\tag{1}
\]
In particular \(E_\delta\le (15/28)(1-\delta)\), including \(R\le c\) with \(\delta=0\). For \(0\le\delta\le1/2\), the three pieces of (1) are \((75-78\delta)/140\) up to \(\delta=5/106\), \((7-8\delta)/13\) from there to \(\delta=1/16\), and \(8(1-\delta)/15\) subsequently. The proof combines [the earlier affine-determinant and spacing bounds](two-moving-repeated-primes.md) with a trace equation and a count of primitive ideals in fixed classes.

## Fixed-coefficient trace lemma

Let \(A,B,C>0\), let \(A,B\) be squarefree, and consider
\[
\epsilon_A A+\epsilon_B B P^2=CZ^k,\qquad
\gcd(A,BP)=\gcd(CZ,ABP)=1,\qquad k\ge3,
\tag{2}
\]
with \(\epsilon_A,\epsilon_B\in\{1,-1\}\) and \(P,Z\) positive integers. Put \(D=-\epsilon_A\epsilon_B AB\). Except for the split case \(D=1\), write \(K=\mathbb Q(\sqrt D)\). With the three coefficients and signs fixed, the number of solutions over all heights is
\[
 \ll_{k,\varepsilon} (ABC)^\varepsilon |\mathrm{Cl}(K)[k]|.
\tag{3}
\]
For \(D=1\), the same statement holds with the last factor replaced by 1.

Let \(\alpha=A+P\sqrt D\), so \(N\alpha=\epsilon_A A C Z^k\). At every odd prime \(l\mid CZ\), the element \(\alpha-\bar\alpha=2P\sqrt D\) is a unit at primes over \(l\), by primitivity. Thus only one of the two split primes over \(l\) occurs in \((\alpha)\). Its exponent is \(v_l(C)+k v_l(Z)\). Allocate the \(C\)-part to a residual ideal \(\mathfrak b\) and the remaining exponent to \(\mathfrak a^k\). This rule also permits \(l\mid C,Z\) simultaneously. Each ramified prime over \(l\mid A\) has exponent one in \((\alpha)\), since \(A\) is squarefree and \(\gcd(A,CZ)=1\). Their product \(\mathfrak d_A\), of norm \(A\), is a fixed factor of \(\mathfrak b\). Primes dividing \(B\) do not divide \(N\alpha\).

If \(2\mid A\) there is only the indicated ramified factor, and if \(2\mid B\) the norm is odd. Otherwise \(A,B,D\) are odd. When \(2\mid CZ\), \(P\) is also odd. At a nonsplit 2 the equal valuations at the unique prime of \(\alpha,\bar\alpha\) are bounded by that of \(2P\sqrt D\). Hence \(v_2(N\alpha)\le2\), so \(v_2(Z)=0\) and the contribution to \(\mathfrak b\) is fixed. At split 2 the two components are even and their difference has valuation one, so their valuations are \(1,w+ke-1\), where \(w=v_2(C)\), \(e=v_2(Z)\). If \(w\ge1\), put residual exponents \(1,w-1\) in \(\mathfrak b\) and \(e\) on the larger side of \(\mathfrak a\). If \(w=0\), put residual exponents \(1,k-1\) in \(\mathfrak b\) and \(e-1\) on the larger side of \(\mathfrak a\). These assignments give
\[
(\alpha)=\mathfrak b\mathfrak a^k,\qquad
\mathfrak b=\mathfrak d_A\mathfrak t\mathfrak b_0.
\tag{4}
\]
For fixed \(C\) there are \(O_k(2^{\omega(C)})\) possibilities for \(\mathfrak b\). Here \(\mathfrak t\) is supported at 2, with bounded exponents if \(C\) is squarefree. The ideal \(\mathfrak b_0\) is primitive, supported at odd split primes on only one side, and has norm the odd part of \(C\). The ideal \(\mathfrak a\) is likewise primitive and supported on only one split branch at each rational prime. These are the local allocations of [the quadratic ideal parametrization](two-square-terms-and-a-power.md).

For each \(\mathfrak b\), the root classes \(j=[\mathfrak a]\) of \(j^k=[\mathfrak b]^{-1}\) number at most \(|\mathrm{Cl}(K)[k]|\). For each \(j\), choose an integral inverse-class representative \(\mathfrak r\) of norm \(r_0\ll\sqrt{|D|}\) by Minkowski. Then \(\mathfrak a\mathfrak r=(\gamma)\) with \(\gamma\in\mathfrak r\), and \(\mathfrak b\mathfrak r^{-k}\) is principal. Choose a generator \(\beta\) of this fractional ideal modulo the \(k\)-th powers of units, a number of choices bounded in terms of \(k\). Every solution can be written \(\alpha=\beta\gamma^k\) after multiplying \(\gamma\) by a unit. Since \(r_0\mathcal O_K\subseteq\mathfrak r\) and \(\beta\mathfrak r^k=\mathfrak b\subseteq\mathcal O_K\), the element \(r_0^k\beta\) is integral. A \(\mathbb Z\)-basis \(\omega_1,\omega_2\) for \(\mathfrak r\) gives a binary integral form
\[
F(x,y)=\operatorname{Tr}_{K/\mathbb Q}\bigl(r_0^k\beta(\omega_1x+\omega_2 y)^k\bigr),\qquad
F(x,y)=2A r_0^k .
\tag{5}
\]
In the two independent conjugate linear coordinates of \(\omega_1x+\omega_2y\), the form is a sum of two nonzero multiples of \(k\)-th powers. Its \(k\) geometric linear factors are distinct. If a rational integer \(d>1\) divided both coordinates of \(\gamma\) in the ideal basis, then \((\gamma)\subseteq (d)\mathfrak r\), forcing \(\mathfrak a\subseteq(d)\), contrary to the described primitive support. Primitivity is thus available, although the uniform Thue bound used here also counts nonprimitive solutions.

The splitting field degree of a binary form with \(k\) distinct factors is at most \(k!\). Evertse–Győry's coefficient-uniform Thue bound is \(O_k(C_k^{1+\omega(2A r_0^k)})=O_{k,\varepsilon}((AB)^\varepsilon)\), since \(r_0\ll\sqrt{|AB|}\). This bound depends on the right-hand side and degree, with no need to control the size of the generator \(\beta\) or any unit representative. Each \(\gamma\) determines \(\alpha\), hence \(P\) and \(Z\). Combining this with the residual-ideal choices proves (3). [Evertse–Győry, §4 Theorem 6](https://ir.cwi.nl/pub/1828/1828D.pdf).

If \(D=1\), then \(A=B=1\) and the only possible signed equation for positive \(P,Z\) is \(P^2-1=CZ^k\). The two factors \(P-1,P+1\) have gcd at most 2. Partition the odd primes of \(C\) between them, and similarly allocate each \(k\)-th power part. If both factors are even, their smaller 2-adic valuation is one. The same allocation just described for split 2 gives two fixed residual coefficients up to \(O_k(2^{\omega(C)})\) choices. The difference of the two resulting \(k\)-th power terms is 2. That is a binary degree-\(k\) Thue equation with distinct factors, so the same uniform theorem finishes this case.

### Exact example with nonintegral \(\beta\)

For \(5+7^2=2\cdot3^3\), put \(s=\sqrt{-5}\) and \(\mathfrak r=(2,1+s)\), of norm 2. It has \(\mathfrak r^2=(2)\), and the residual ideal in (4) is \(\mathfrak b=(s)\mathfrak r\). Then
\[
5+7s=(s/2)(-1+s)^3,\qquad
2^3(s/2)=4s,\qquad
\operatorname{Tr}\!\bigl(4s(-1+s)^3\bigr)=80=2\cdot5\cdot2^3.
\]
In the ideal basis \((2,1+s)\), the scaled generator has coordinates \((-1,1)\). Thus the denominator in \(\beta=s/2\) is genuinely present even in this small example, and is cleared by the stated construction.

## Summing over the residual ideals instead of the root multiplicity

Fix \(A,B\) and the signs, and allow the squarefree coefficient \(C\) to vary in a dyad with upper bound \(C_{\max}\). In (4) the possibilities for \(\mathfrak t\) are bounded in terms of \(k\). Fix one and fix a root class \(j\). Then \(\mathfrak b_0\) has a prescribed class \([\mathfrak d_A\mathfrak t]^{-1}j^{-k}\). The number of primitive ideals of that class of norm at most \(C_{\max}\) is
\[
 \ll \left(1+\frac{C_{\max}}{\sqrt{|D|}}\right)
 \begin{cases}1&K\text{ imaginary},\\1+\operatorname{Reg}_K&K\text{ real}.\end{cases}
\tag{6}
\]
Indeed, choose any integral representative \(\mathfrak u\) of the inverse class, with norm \(u_0\). A primitive ideal \(\mathfrak i\) of the prescribed class gives a primitive generator \(\lambda\in\mathfrak u\) of \(\mathfrak i\mathfrak u\), with norm of absolute value at most \(u_0 C_{\max}\). In the imaginary case its complex embedding lies in a disk of area \(O(u_0 C_{\max})\). In the real case multiply by a power of a fundamental unit so the absolute value of its first embedding is between \(\sqrt{u_0 C_{\max}}\) and \(e^{\operatorname{Reg}_K}\sqrt{u_0 C_{\max}}\). Subdivide this range into \(O(1+\operatorname{Reg}_K)\) dyads. The product formula bounds the other embedding inversely in each dyad, giving a rectangle of area \(O(u_0 C_{\max})\). The Minkowski lattice of \(\mathfrak u\) has determinant comparable to \(u_0\sqrt{|D|}\).

The number of primitive lattice vectors in a centered plane rectangle of area \(V\) is \(O(1+V/\det\Lambda)\). Rescale to the unit square. If all lattice vectors in the square are collinear there are at most two primitive ones. Otherwise take a shortest nonzero vector \(v\) and a reduced second basis vector, with row spacing \(h\). Its projection along \(v\) is at most \(|v|/2\), hence \(h\ge\sqrt3|v|/2\). The independent vectors in the square imply both \(h\) and \(|v|\) are bounded above. Counting rows and points per row gives \(O(1/(h|v|))=O(1/\det\Lambda)\). This proves (6). The representative chosen from each ideal has that ideal uniquely determined by the generator.

Sum (6) over the at most \(h_K\) possible root classes. The class-number formula and \(L(1,\chi_{\Delta_K})\ll\log(2|D|)\) give \(h_K\ll\sqrt{|D|}\log(2|D|)\) in the imaginary case and \(h_K(1+\operatorname{Reg}_K)\ll\sqrt{|D|}\log(2|D|)\) in the real case. The regulator is bounded below by an absolute positive constant. Each resulting pair \((j,\mathfrak b_0)\) determines the residual ideal as in (4), and for fixed \(\mathfrak t\) fixes \(C\) up to a bounded ambiguity at 2. Equation (5) counts at most \(O_{k,\varepsilon}((AB)^\varepsilon)\) solutions over all heights per pair. Consequently, uniformly when \(A,B,C_{\max}\ll X\),
\[
 \#\{(P,Z,C):C\asymp C_{\max}\}
 \ll_{k,\varepsilon} X^\varepsilon\bigl(\sqrt{AB}+C_{\max}\bigr)
\tag{7}
\]
for fixed \(A,B\). If \(D=1\), sum the split estimate (3) over \(C\). Thus (7) holds for either sign. It is especially useful when \(C\) is at least \(\sqrt{AB}\).

For comparison, one may also sum (3) over \(|D|=AB\), allocating the primes of \(D\) to \(A,B\) in at most \(\tau(D)=D^{o(1)}\) ways. For \(k=3\), Davenport–Heilbronn gives the first moment \(O(V)\) for the 3-torsion over \(|D|\le V\), both signs. For \(k=5\) the exponent \(5/4+\varepsilon\) holds for both signs, by Heath-Brown–Pierce for imaginary fields and Chan–Koymans for real fields. For any fixed odd prime \(k\ge5\) both sources give exponent \(3/2-3/(2k+2)+\varepsilon\). These are mean bounds over squarefree radicands. [Davenport–Heilbronn, Theorem 3](https://www.math.utoronto.ca/~ila/DH2.pdf), [Heath-Brown–Pierce, Theorem 1.1](https://arxiv.org/abs/1409.3177), [Chan–Koymans, Theorem 1.2](https://arxiv.org/html/2505.00611v1#Thmtheorem1.2).

## Optimization for two repeated primes

Order \(a\le b\). If \(R\le c\) and \(c>2\), then \(b,c\) both have a repeated prime. Indeed if \(b\) is squarefree then \(R=b\operatorname{rad}(ac)>c\), using \(b\ge c/2\) and \(\operatorname{rad}(ac)\ge4\) when \(a>1\), or \(b=c-1\) and \(\operatorname{rad}(ac)\ge2\) when \(a=1\). If \(c\) is squarefree, then \(R=c\operatorname{rad}(ab)>c\). Thus with at most two repeated primes the normal form is \(A+Bp^m=Cq^n\), with \(A,B,C,p,q\) pairwise coprime and \(A,B,C\) squarefree. The two high terms may be relabeled and the signs adjusted when applying (2).

In a height dyad, let \((\alpha,\beta,\gamma,u,v)\) be the logarithmic dyadic sizes of \(A,B,C,p,q\), to base \(X\). Set \(G=\alpha+\beta+\gamma\), \(s=u+v\), and write \(\mathcal D\) for a count exponent. The allowed \(O(1/\log X)\) terms below are for fixed \(m,n\), and contribute only a constant factor. The exact radical budget is \(G+s\le\tau+O(1/\log X)\). The earlier estimates give
\[
\mathcal D\le s,\qquad
\mathcal D\le\beta+\gamma+\min(u,v),\qquad
\mathcal D\le G+\min(u/n,v/m)
\tag{8}
\]
up to \(\varepsilon\) and bounded dyadic errors. The first two estimates hold even for unbounded exponents. At the endpoint \(\delta=0\), the continued-fraction determinant gives \(C'\ge(pq/2) C\), so allowing \(c\le X\) still gives \(O(\log X)\) coefficient pairs per fixed \(p^m,q^n\). The second estimate uses \(Ap,Aq\le c\), giving intervals of bounded length. The normalized determinant proof of the third estimate works at \(\delta=0\) as well: restrict the reversed graph to the convex parameter interval where its positive value is at least the lower endpoint of its root dyad. The normalized derivatives are bounded on that interval.

When \(m\) is even and \(k\mid n\), apply (2) with \(P=p^{m/2}, Z=q^{n/k}\), assigning signs if the square side is the sum term. Summing (7) over \(A,B\) gives the additional row
\[
\mathcal D\le G+\max\left(0,\frac{\alpha+\beta}{2}-\gamma\right).
\tag{9}
\]
The mean \(k\)-torsion argument (3) also gives \(\mathcal D\le G\) for \(k=3\), and \(\mathcal D\le G+(\alpha+\beta)/4\) for \(k=5\), in either sign. Thus the pairs \((2,3)\) and \((3,4)\) count at most exponent \(\tau/2\) by combining with \(\mathcal D\le s\). The pairs \((2,2),(2,4),(3,3)\) have the same bound from the elementary quadratic norm or uniform ordinary Thue equation, as in the earlier proof.

For \((2,5)\), label the square side first, so \(\beta=1-2u\), \(\gamma=1-5v\), ignoring bounded dyadic errors. Then the budget gives
\[
\alpha+\beta\le 5v-s-\delta,\qquad s+3v\ge1+\delta,\qquad v\le1/5.
\]
The extra term in (9) is at most \(((15v-s-\delta-2)/2)_+\), where \(x_+=\max(x,0)\). Minimize this with the determinant surcharge \(u/5=(s-v)/5\). As a function of \(v\) at fixed \(s\), the two affine parts intersect at \(v=(7s+5\delta+10)/77\), so
\[
\min\left(\frac{s-v}{5},\left(\frac{15v-s-\delta-2}{2}\right)_+\right)
\le\left(\frac{14s-\delta-2}{77}\right)_+.
\]
Combining with \(G\le\tau-s\) and \(\mathcal D\le s\) gives \(\mathcal D\le\max(\tau/2,(75-78\delta)/140)\). Independently, \(v\ge(1+\delta-s)/3\) and the determinant surcharge \(u/5\) give \(\mathcal D\le (7-8\delta)/13\). The intersection of these two nontrivial affine bounds is at \(\delta=5/106\). One can improve the \((2,5)\) estimate alone further near its deficit ceiling: \(s\ge2/5+\delta\) gives the determinant bound \((16-45\delta)/25\), and the mean 5-torsion row gives \((3-10\delta)/4\). These last two improvements do not alter (1).

All remaining bounded pairs have \(m+n\ge8\). Also the exact lower bound \(R\ge2^{-1/m}c^{1/m+1/n}\) implies \(m+n\ge4/\tau\) asymptotically, since \(1/m+1/n\ge4/(m+n)\). Combining the first and third bounds in (8) with \(\min(u/n,v/m)\le s/(m+n)\) gives the first term of \(E_\delta\). For \(\max(m,n)\ge(2L_\delta-1)/\tau\), the first two bounds in (8) already give \(\mathcal D\le(\tau+1/\max(m,n))/2\le L_\delta\tau/(2L_\delta-1)\). Thus only finitely many exponent pairs require the fixed-degree estimates, with cutoff depending on \(\delta\). The number of dyads and exponent choices is a power of \(\log X\), proving (1).

At \(\delta=0\) the \((2,5)\) profiles
\[
(\alpha,\beta,\gamma,u,v)=(2,8,3,10,5)/28
\]
are feasible in this relaxation. The determinant and residual-ideal surcharges both equal \(2/28\), the torsion surcharge is larger, and \(\mathcal D=15/28\). This profile explains the current limiting case of these inequalities. It asserts no arithmetic realization or fixed-deficit counterexample.

