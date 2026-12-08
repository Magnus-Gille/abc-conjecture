# A quadratic class group bound for two square terms and a power

Let $s,t,W$ be positive integers, $m\ge3$ a fixed integer, and $\epsilon_1,\epsilon_2\in\{1,-1\}$. Count positive solutions to
\[
 \epsilon_1s x^2+\epsilon_2t y^2=Wz^m,\qquad \gcd(sx,ty)=1,
 \tag{1}
\]
with $x\in[X,2X]$, $y\in[Y,2Y]$, and $z\in[Z,2Z]$, where all dyadic parameters are at least 1. Write $s=S a^2,t=T b^2$ with $S,T$ squarefree, and put $D=-\epsilon_1\epsilon_2ST$. Unless $D=1$, the number is
\[
 \ll_m 2^{\omega(W)}|\mathrm{Cl}(\mathbb Q(\sqrt D))[m]|\bigl(1+Z/\sqrt{|D|}\bigr).
 \tag{2}
\]
For $D=1$, it is $O(2^{\omega(W)}Z\log(2Z))$. The implicit constants are uniform in $s,t,W,X,Y,Z$. In particular $W$ and $z$ may have common prime divisors.

## Ideal factorization

Primitivity gives $\gcd(S,T)=1$ and $\gcd(Wz,stxy)=1$. Indeed a prime common to $Wz$ and either square term in (1) would divide both square terms. Set $x'=ax$, $y'=by$. Then $\gcd(Sx',Ty')=1$ and $\gcd(Wz,STx'y')=1$. In the quadratic field $K=\mathbb Q(\sqrt D)$, in its maximal order, define
\[
 \alpha=Sx'+y'\sqrt D,\qquad N_{K/\mathbb Q}\alpha=\epsilon_1SWz^m.
\]
For every odd rational $p\mid Wz$, the difference $\alpha-\bar\alpha=2y'\sqrt D$ is a unit at primes above $p$. A prime ideal dividing $(\alpha)$ cannot also divide $(\bar\alpha)$. Thus $p$ splits and only one of the two ideals over $p$ occurs in $(\alpha)$. At that ideal the exponent is $v_p(W)+m v_p(z)$. Put the entire $v_p(W)$ part in an ideal $\mathfrak b$ and the $v_p(z)$ part in an ideal $\mathfrak a$ to be raised to the $m$-th power. This rule includes $p\mid W$ and $p\mid z$ simultaneously. Each odd $p\mid S$ is ramified, has exponent 1 in the norm, and contributes its unique prime above $p$ to $\mathfrak b$. Primes dividing $T$ do not contribute to the norm.

If $2\mid S$, its ramified prime contributes exactly once to $\mathfrak b$. If $2\mid T$, the norm is odd. Otherwise $S,T$ are odd, and 2 contributes only when $2\mid Wz$. Then $s,t,x',y'$ are all odd by primitivity and (1). Let $w=v_2(W)$, $e=v_2(z)$. At a nonsplit 2, the unique prime ideal above 2 has the same valuation on $\alpha$ and $\bar\alpha$. That common valuation is at most the valuation of $2y'\sqrt D$, which is the ramification index. Hence $v_2(N\alpha)\le2$, so $e=0$ since $m\ge3$. Put its fixed contribution in $\mathfrak b$. At a split 2, both embeddings into $\mathbb Q_2$ send $Sx'$ and $y'\sqrt D$ to odd integers. Both values of $\alpha$ are even and their difference has valuation 1. The valuations are therefore $1$ and $w+me-1$. If $w\ge1$, assign residual exponents $1,w-1$ to $\mathfrak b$ and exponent $e$ to the larger side of $\mathfrak a$. If $w=0$, then $e\ge1$ and the residual exponents are $1,m-1$ with exponent $e-1$ in $\mathfrak a$.

This proves $(\alpha)=\mathfrak b\mathfrak a^m$. For fixed labels $s,t,W$ and signs, the possible $\mathfrak b$ form a list of size $O(2^{\omega(W)})$, and $N\mathfrak b$ is either $SW$ or $2^mSW$. Every rational prime supporting $\mathfrak a$ is split and occurs on just one of its two sides.

## Counting a fixed choice of the class and residual ideal

The ideal class of $\mathfrak a$ satisfies $[\mathfrak a]^m=[\mathfrak b]^{-1}$, so it has at most $|\mathrm{Cl}(K)[m]|$ possibilities for each of the $\mathfrak b$ above. In each possible class choose any integral inverse-class representative $\mathfrak r$ and put $R=N\mathfrak r$. Then $\mathfrak a\mathfrak r=(\gamma)$ for some integral $\gamma\in\mathfrak r$. The quotient $\alpha/\gamma^m$ generates $\mathfrak b\mathfrak r^{-m}$. Fix generators $\beta$ modulo $m$-th powers of units. Dirichlet's unit theorem bounds their number by $2m$ in the real case and by 6 in the imaginary case. Absorb the remaining unit $m$-th power into $\gamma$, so $\alpha=\beta\gamma^m$ with one of these fixed $\beta$. Now $|N\beta|\asymp_m SW/R^m$.

Every resulting $\gamma$ is primitive as a vector of the two-dimensional integer lattice $\mathfrak r$. If $\gamma\in k\mathfrak r$ with integer $k>1$, then $(\gamma)=\mathfrak a\mathfrak r\subseteq k\mathfrak r$ gives $\mathfrak a\subseteq(k)$. This would force both ideals over a split prime dividing $k$ to occur in $\mathfrak a$, or force a nonsplit prime to occur there. Both possibilities contradict the local factorization.

In the real case the first embedding has $\sigma_1(\alpha)=\sqrt S(\sqrt s\,x+\sqrt t\,y)\asymp A_0$, where $A_0=\sqrt S(\sqrt s\,X+\sqrt t\,Y)$, with absolute constants. The product formula for the two embeddings gives $|\sigma_2(\alpha)|\ll_m SWZ^m/A_0$ regardless of cancellation in (1). Dividing the two bounds by $|\sigma_i(\beta)|$ and taking $m$-th roots yields a rectangle for $\gamma$ of area $O_m(RZ)$. In the imaginary case $|\alpha|^2=SWz^m$ for every solution and the corresponding disk for $\gamma$ has area $O_m(RZ)$ as well. The lattice $\mathfrak r$ has Minkowski covolume $R\sqrt{|\Delta_K|}$ in the real embeddings and $R\sqrt{|\Delta_K|}/2$ in the complex plane, where $\Delta_K$ is the field discriminant.

For any planar lattice, the number of primitive vectors in a centered rectangle of area $A$ is $O(1+A/\det\Lambda)$. To see this, rescale the rectangle to a square of side 2 and contain it in a disk of fixed radius. When the disk contains only collinear lattice vectors, at most two are primitive. Otherwise choose a shortest vector $v$ and extend it to a lattice basis; reduce the second basis vector along $v$. The distance $h$ between the rows parallel to $v$ satisfies $h\ge(\sqrt 3/2)|v|$ by minimality of $v$, and $h$ and $|v|$ are bounded by the fixed disk diameter. The row count and point count per row give $O(1/(h|v|))=O(1/\det\Lambda)$ in the rescaled lattice. A disk is bounded by a square of comparable area. Applying this result gives $O_m(1+Z/\sqrt{|D|})$ primitive choices since $|\Delta_K|\asymp|D|$. Each $\gamma$ determines $\alpha$, then $x',y'$ by its coefficients, and then $z$ by its norm. This proves (2).

For $D=1$, necessarily $S=T=1$ and the square signs are opposite. Factor $Wz^m$ as $(y'-x')(y'+x')$ or with $x',y'$ interchanged. The two positive factors have gcd at most 2. Every odd prime power of $Wz^m$ is assigned to one factor, and the smaller 2-adic exponent is at most 1, so the number of pairs for given $z$ is $O(2^{\omega(W)}2^{\omega(z)})$. Sum using $2^{\omega(z)}\le\tau(z)$.

## Averaging over the labels

For $m=2^j$ or $3\cdot2^j$, genus theory gives $|\mathrm{Cl}(K)[2^j]|\le |\mathrm{Cl}(K)[2]|^j\le 2^{j(\omega(\Delta_K)+O(1))}$. The 2-primary and 3-primary parts split. The Davenport–Heilbronn mean for $|\mathrm{Cl}(K)[3]|$ in real and imaginary quadratic fields therefore gives, for either sign,
\[
 \sum_{1\le D_1\le V,\,D_1\text{ squarefree},\,\pm D_1\ne1}|\mathrm{Cl}(\mathbb Q(\sqrt{\pm D_1}))[m]|\ll_{m,\varepsilon} V^{1+\varepsilon}.
\]
Here the map from squarefree radicands to fundamental discriminants is injective and multiplies their size by at most 4. [Davenport–Heilbronn, Theorem 3](https://www.math.utoronto.ca/~ila/DH2.pdf)

In particular fix $W=1$, $m=3$, and dyads $s\asymp S_0,t\asymp T_0$, and put $U=S_0T_0$. For each fixed squarefree $D_1=ST$, there are at most $\tau(D_1)$ assignments to $S,T$. Each allows $O(\sqrt{U/D_1})$ choices of $a,b$. By (2) the sum is bounded by a constant times
\[
 \sqrt U\sum_{D_1\ll U}\tau(D_1)|\mathrm{Cl}[3]|D_1^{-1/2}
 +Z\sqrt U\sum_{D_1\ll U}\tau(D_1)|\mathrm{Cl}[3]|D_1^{-1},
\]
with $D_1=1$ treated by the split estimate. The mean just proved and dyadic summation give $O_\varepsilon((UZ)^\varepsilon(U+Z\sqrt U))$. The bound is independent of the sizes of the two dyadic root variables $X,Y$. In the original five-variable box it gives $O_\varepsilon(B^{2+\varepsilon})$. If all five variables range between $B^{1-\eta}$ and $B^{1+\eta}$, a dyadic subdivision gives $O_{\varepsilon,\eta}(B^{2+2\eta+\varepsilon})$.

For an exponent-box application, suppose the signed squarefree radicand has size $H^{s_D+O(\eta)}$, has at most $H^{o(1)}$ allocations to the odd valuation layers of the two square sides per absolute value, and the other labels have at most $H^{G-s_D+O(\eta)}$ assignments. Assume $W\le H^{O(1)}$ and $Z=H^{h_z+O(\eta)}$. Averaging (2) then gives the row $G+\max(0,h_z-s_D/2)+O(\eta)+o(1)$. This use of the row requires the stated allocation property. For finitely many labeled pairwise coprime valuation layers, it follows from assigning each prime of the radicand to one layer.

## Fixing one of the two square roots

Suppose \(x'=a x=x_0\) is fixed, with \(x_0\ge1\). For fixed \(S,T,W,x_0\) and signs, the count of pairs \((y',z)\) in (1) is at most
\[
 O_{m,\epsilon}\!\left((2STWx_0)^\epsilon
          |\mathrm{Cl}(\mathbb Q(\sqrt D))[m]|\right).
\]
Use 1 for the class-group factor when \(D=1\). This estimate is uniform in the height of the two unknowns. To prove it take the residual ideal, ideal class and unit choices made above. By Minkowski choose the inverse-class representative \(\mathfrak r\) with \(r_0=N\mathfrak r\ll\sqrt{|D|}\). Since \((\beta)=\mathfrak b\mathfrak r^{-m}\) and \(r_0\in\mathfrak r\), multiplication by \(r_0^m\) makes \(\beta\) integral. On any integral basis \((\omega_1,\omega_2)\) of \(\mathfrak r\), solutions give a binary integral Thue equation
\[
 \operatorname{Tr}\!\left(r_0^m\beta(\omega_1 u+\omega_2 v)^m\right)
       =2 S x_0 r_0^m.
\]
The two conjugate linear forms are independent, so the trace has \(m\) distinct projective roots. The uniform Thue bound used in the [fixed-coefficient trace argument](two-repeated-primes-and-a-trace-form.md) gives at most \(O_{m,\epsilon}((2S x_0 r_0)^\epsilon)\) solutions, after changing \(\epsilon\) by a fixed factor. Every solution specifies \(\alpha\) and hence \(y'\) and \(z\). For \(D=1\), one has \(S=T=1\), and the two positive factors of \(|x_0^2-(y')^2|\) have gcd at most 2. Using the same split-2 allocation as above expresses the two factors as constants times \(m\)-th powers, up to \(O_m(2^{\omega(W)})\) coefficient assignments. Their sum or difference equals the fixed positive integer \(2x_0\). This is another binary Thue equation of degree \(m\) with distinct roots. [Evertse–Győry, §4 Theorem 6](https://ir.cwi.nl/pub/1828/1828D.pdf)

For an exact-layer box in height \(H\), write \(h_{x,i}\) for the normalized logarithm of its radical root of exponent \(i\) on side \(x\), and \(L=\sum_{x,i}h_{x,i}\). Fix the full third side \(a\), every layer with odd index on \(b\), and every layer of index indivisible by \(m\) on \(c\). Then \(a=Sx_0^2\), \(b=T(y')^2\), \(c=Wz^m\), where \(S,T,x_0,W\) are determined and \(\gcd(Sx_0,Ty')=1\). This works with any assignment of the signs and permutation of the sides. Put
\[
 G=L-\sum_{2\mid i}h_{b,i}-\sum_{m\mid i}h_{c,i}.
\]
For \(m=3\), or more generally \(m=2^j,3\cdot2^j\) with \(m\ge3\), the resulting counting exponent is at most \(G\). Indeed the squarefree number \(ST\) comprises exactly the odd layers on \(a,b\). If their total radical mass is \(d_0\), there are at most \(H^{d_0+O(\eta)}\) possible radicands in mesh \(\eta\) for a fixed finite list of layers. For each radicand there are \(H^{o(1)}\) allocations of its distinct prime factors to these layers. The remaining fixed labels contribute at most \(H^{G-d_0+O(\eta)}\) choices. Applying the quadratic torsion mean above and absorbing the Thue factor into \(H^\epsilon\) proves the row. One may first fix the long-exponent tails at arbitrary small cost or include their squarefree kernels as bounded extra labels in this averaging.

## Checks and scope of related literature

An exact enumeration with every variable in $[1,32]$ and $W=1$ checked 409 primitive solutions of the difference signature, including 10 split-field solutions, 239 odd-prime order incidences and 49 split-2 incidences. A second enumeration up to 12 including $W$ and both real and imaginary signs checked 352 primitive solutions. It included 27 split-2 incidences with $2\mid W,z$, 47 nonsplit-2 incidences, 26 odd shared-$W,z$ incidences and 39 real split-field cases. For example, $3^2+7=2\cdot2^3$ in $\mathbb Q(\sqrt{-7})$ has split-2 valuations $1,3$, and $1+5\cdot4^2=3\cdot3^3$ exercises the shared odd prime 3.

Arango-Piñeros proves the spherical fixed-equation height asymptotic, including the signature $(2,2,3)$. Its coefficient constant depends on the equation and its fixed-set descent does not provide the moving-discriminant box average used here. Browning–Verzobio give uniform coefficient estimates and Campana counts with all sides powerful. In the present box $s x^2$ may have primes of valuation 1 from $s$, and likewise for $t y^2$. Neither cited theorem directly yields the moving-label claim above. [Arango-Piñeros, Theorem 1.3](https://arxiv.org/pdf/2508.13093) · [Browning–Verzobio, Theorem 1.2](https://arxiv.org/pdf/2608.24512)
