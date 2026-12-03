# Prime indices in an octic family and an angular test for central square divisors

Research note, 3 December 2026. Baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Write
\[
 h(c)=c^8-32c^6+160c^4-256c^2+128=g(c^2),\quad
 X<c\le2X,\quad c\text{ odd},\quad P<p\le2P,\quad P\asymp X^2.
\]
All the statements below allow an isolated incidence \(p^2\mid h(c)\), with arbitrary ratio \(p/c^2\) in the designated band. The field discriminant and the seventh-power gap are unconditional. The signed character estimate needed to count all the incidences remains open.

The finite global descent in the [companion least-kernel certificate](abc_octic_exact_least_kernel.md) proves that no two prime squares from \(p\ge c^2/(2371777)^{1/4}\) can occur, counting a fourth power as two. For a single surviving prime square, (10) removes the imprimitive Fourier layer with a logarithmic saving and (15) excludes additional short vectors for all but \(o(X)\) edges. Neither result bounds the whole population of isolated primes.

## An exact order index

Put \(L=\mathbf Q(\zeta_{16})^+\), \(\tau=\zeta_{16}+\zeta_{16}^{-1}\), \(b=2+\tau\), \(\alpha=4/b\). The four conjugates of \(\alpha\) are positive and smaller than 27, with minimal polynomial \(g\). We have \(\mathcal O_L=\mathbf Z[\tau]=\mathbf Z[b]\), discriminant \(2^{11}\) and class number one. The latter follows also from the Minkowski bound below 5, total ramification at 2 with principal prime \((b)\), and residue degree four at 3. [Quartic field data](https://www.lmfdb.org/NumberField/4.4.2048.1)

For odd \(c\ge33\), let
\[
 \Delta=c^2-\alpha,\quad M_c=L(\sqrt\Delta),\quad
 \gamma=\tfrac b2(c+\sqrt\Delta),\quad d_c=\operatorname{sf}(h(c)).
\]
Here \(\operatorname{sf}\) retains precisely the primes of odd valuation. Then \(M_c\) is totally real of degree eight, and
\[
 |D_{M_c}|=2^{24}d_c,\qquad
 [\mathcal O_{M_c}:\mathbf Z[\gamma]]=\sqrt{h(c)/d_c}.                 \tag{1}
\]
In particular the central prime is a divisor of this **absolute order index**. Writing \(k(Y)=(Y-2)^4-4(Y-2)^2+2\), the monic minimal polynomial of \(\gamma\) is
\[
 F_c(Z)=(cZ-1)^4 k\!\left(\frac{Z^2}{cZ-1}\right),\qquad
 \operatorname{disc} F_c=2^{24}h(c).                                  \tag{2}
\]

Indeed \(b\) has norm 2, \(\alpha\) is integral and \(N_{L/\mathbf Q}\Delta=h(c)\). Put \(v=c^4-16c^2-48\), \(A=1792c^2+2176\). Then \(h(c)=v^2-A\) with \(0<A<2v-1\) throughout our range. Its odd positive value is neither a square nor twice a rational square. Since the only quadratic subfield of \(L\) is \(\mathbf Q(\sqrt2)\), the rational integer \(h(c)\) remains nonsquare in \(L\). In particular \(\Delta\) is nonsquare, already by its nonsquare rational norm. The relation \(\gamma^2-bc\gamma+b=0\) gives integrality and relative norm \(b\). The element \(c\gamma-1\) has relative norm 1, so its inverse belongs to \(\mathbf Z[\gamma]\) by its monic norm-one equation over \(\mathbf Z\). Now \(b=\gamma^2/(c\gamma-1)\) proves \(\mathbf Z[\gamma]=\mathcal O_L[\gamma]\) and gives (2) as the product of those four relative quadratics. The discriminant of the relative basis is \(b^2\Delta\), of absolute norm \(4h(c)\). The discriminant of the order follows by the tower formula.

At the unique prime over 2, \(\Delta/(1-\alpha)=1+(c^2-1)/(1-\alpha)\) belongs to \(1+8\mathcal O_{L,2}\), which consists of local squares by Hensel. Also \((1-\alpha)(\tau+2)^2=\tau^2-4=(\zeta_{16}-\zeta_{16}^{-1})^2\). Hence the local extension is always \(\mathbf Q_2(\zeta_{16})/L_2\). Its relative discriminant norm is \(2^2\), from \(|D_{\mathbf Q(\zeta_{16})}|=2^{24}\) and \(|D_L|=2^{11}\). At odd \(q\mid h(c)\), the simple octic root implies \(q\equiv\pm1\bmod32\) and all quartic conjugates are distinct modulo \(q\). Only one prime of \(L\) over \(q\) divides \(\Delta\), with valuation \(v_q(h(c))\). The relative quadratic extension ramifies there exactly for odd valuation, and its tame discriminant exponent then equals one. This proves (1). [Splitting and root normalization](abc_consecutive_seed_w3_audit.md)

At a split odd prime dividing the index, precisely one quadratic factor of \(F_c\) has one double root modulo \(p\). Distinct quadratics cannot share a root: subtracting their equations forces \(cZ=1\), which would also force \(Z^2=0\). The simple root of \(h\) has \(h'(c)\) a \(p\)-unit, so changing \(c\) to \(c+p\) changes the polynomial discriminant modulo \(p^2\) by \(2^{24}p h'(c)\), a nonzero multiple of \(p\). Thus this is a weak square divisor in the sense of Bhargava–Shankar–Wang, even under the restricted family perturbation. Their 2025 Theorem 5 counts the full coefficient boxes of binary forms; its strong-divisibility Ekedahl estimate does not handle these points, and the full-family weak tail does not bound this sparse one-parameter family on its own scale. [Bhargava–Shankar–Wang, Theorems 5–6](https://doi.org/10.1017/fmp.2025.9)

## The normal closure and what Frobenius can see

Let \(N_c=L(\sqrt{c^2-\alpha_i}:1\le i\le4)\), with the \(\alpha_i\) the conjugates in cyclic order. Its Galois group over \(\mathbf Q\) is \((C_2)^4\rtimes C_4\), with cyclic permutation action. The squareclass relations among the four conjugate radicals form a submodule of \(\mathbf F_2[C_4]\simeq\mathbf F_2[t]/(t^4)\), \(t=\sigma-1\). Any nonzero submodule contains \(t^3=1+\sigma+\sigma^2+\sigma^3\), which would make \(h(c)\) a square in \(L\). Independence permits a lift of \(\sigma\) rotating any chosen four roots cyclically, of order four. By the conductor-discriminant formula for the elementary abelian extension,
\[
              |D_{N_c}|=2^{192}d_c^{32}.                               \tag{3}
\]
At each odd \(q\mid d_c\) exactly one radicand has odd valuation at each of the four primes over \(q\). Eight of the fifteen nontrivial quadratic characters of \(N_c/L\) are ramified at that prime. At 2 all four local quadratic extensions agree with \(L_2(\zeta_{16})\); the eight odd-cardinality products therefore each have relative discriminant exponent two. The base-field factor is \((2^{11})^{16}\). These contributions give (3).

Given \(N_c\) as a subfield of an algebraic closure containing the fixed \(L\), its four conjugate subfields \(M_c\) are identifiable among the fifteen quadratic extensions of \(L\). The parity vector of a product of the squareclasses at the four primes over any \(q\mid d_c\) is precisely the selected subset of radicands, up to permutation. Exactly the four singleton subsets ramify at just one such prime. The integer \(d_c>1\) by the square gap. This observation counts a common *embedded* normal closure up to the four choices of relative field.

There is no further exclusion of a split prime solely from its two possible local signs in the selected branch. Fix \(p\equiv\pm1\bmod32\) and any octic root modulo \(p^2\). In \(L_{\mathfrak p}=\mathbf Q_p\) use the selected \(\mathfrak p\) with \(c^2\equiv\alpha\bmod p^2\). As \(c\) runs through the \(p\) lifts modulo \(p^3\), \((c^2-\alpha)/p^2\bmod p\) runs bijectively through \(\mathbf F_p\), since \(2c\not\equiv0\bmod p\). Both unit squareclasses occur with index valuation exactly one. On the other three branches the unramified signs are the fixed symbols of \(\alpha_j-\alpha_i\) modulo the selected prime, where \(\alpha_j\) is the selected residue. Arbitrary finitely many coprime congruences may be imposed on \(c\) by CRT. This tests the local restrictions. A CRT representative may have size comparable with \(p^3\) and gives no central-scale incidence.

## A seventh-power gap for two seeds producing the same field

Fix one embedded quadratic extension \(M/L\) occurring above. Fix an extension of each of the four real embeddings of \(L\) to \(M\). A square root of \(c^2-\alpha\) has a vector of four signs in this list, considered modulo simultaneous negation, giving at most eight orientations. For \(33\le c<c'\) producing the same field and orientation,
\[
                         c'\ge c^7/10240.                                 \tag{4}
\]
Consequently there are at most eight seeds from a given \(M\) in \([X,X^7/10241]\) for \(X\ge33\), and at most 32 from a given embedded \(N_c\). No uniform distribution of primes is used.

To prove this, choose roots with identical sign vectors. The two algebraic integers \(\gamma,\gamma'\) each generate the unique prime above 2 of norm 2 in \(M\). Thus \(U=\gamma'/\gamma\) is a unit with relative norm one. The four images of its integral relative trace \(T=U+U^{-1}\in\mathcal O_L\) are \(F(\alpha_i)\), where
\[
 F(z)=\frac{2\big(cc'-\sqrt{(c^2-z)(c'^2-z)}\big)}{z}.
\]
The choice of positive square roots in this formula is legitimate even at an embedding where both individual roots are negative: their product has positive sign. Extend \(F\) analytically at zero. Put \(a=c^{-2},a'=c'^{-2}\), \(\mu=(a+a')/2\), \(\lambda=(a-a')^2/4>0\). Expanding
\[
 \sqrt{(1-az)(1-a'z)}=(1-\mu z)\sqrt{1-\lambda z^2/(1-\mu z)^2}
\]
shows every Taylor coefficient of \(F\) of positive degree is strictly positive. Indeed the first nonconstant summand is a positive multiple of \(z/(1-\mu z)\); all the other summands have nonnegative coefficients. In particular \(F'''(x)>0\) on \([0,27]\).

For \(|z|\le c^2/2\), the chosen square root of \((1-az)(1-a'z)\) has positive real part. Rationalizing \(F\) gives \(|F(z)|\le 5c'/c\). Every \(x\in[0,27]\) has a disc of radius \(c^2/4\) in that domain. Cauchy's bound gives \(|F'''(x)|/6\le320(c'/c)c^{-6}\). The cubic interpolation coefficient at the four \(\alpha_i\) is their third divided difference, equal to \(F'''(\xi)/6\) at some intermediate real \(\xi\). It is also the coefficient of \(\alpha^3\) in the expansion of \(T\) in the rational power basis of \(\alpha\). The coefficients of \(\alpha^3\) in \(1,\tau,\tau^2,\tau^3\) are \(0,-1/32,-1/8,-1/4\), respectively. Thus the positive interpolation coefficient is at least \(1/32\), which proves (4).

Estimate (4) makes discriminant counting concrete. For dyadic \(X<c\le2X\), it suffices to show that \(o(X)\) distinct embedded relative fields of this shape have discriminant \(\ll X^4\), since \(p^2\mid h(c)\) at central scale implies \(d_c\ll X^4\). Counting arbitrary quadratic extensions of \(L\) up to this discriminant is much too coarse. The existing stronger all-height kernel sieve also stops below this discriminant scale. [Earlier kernel estimate](abc_octic_kernel_height_sieve.md)

## A separated prime and cofactor test over all directions

For \(w\in L^\times\) put \(\ell_i(w)=\log|\sigma_iw|-\tfrac14\log|Nw|\). This vector lies in the trace-zero real hyperplane \(V\). Quotient by the rank-three lattice of unit log vectors, forming a compact torus \(\mathcal T\). Class number one makes \(\ell(\mathfrak a)\) independent of the chosen generator of any nonzero ideal, as a point of \(\mathcal T\). Use fixed coordinates \(\mathcal T\cong(\mathbf R/\mathbf Z)^3\) and characters \(\chi_n(\mathfrak a)=e^{2\pi i n\cdot\ell(\mathfrak a)}\), \(n\in\mathbf Z^3\).

An incidence produces an ideal pair of norms \(p\) and \(h(c)/p^2\), respectively, with
\[
        (c^2-\alpha)=\mathfrak p^2\mathfrak m,
        \qquad \|2\ell(\mathfrak p)+\ell(\mathfrak m)\|_{\mathcal T}
                      \ll P^{-1}.                                      \tag{5}
\]
All four logarithms equal \(2\log c+O(c^{-2})\) before centering. The pair determines \(c\) by the strictly increasing norm \(h(c)\), so there is no multiplicity loss. Enlarge the cofactor side to all integral ideals weighed by a fixed nonnegative smooth compactly supported \(W(N\mathfrak m/P^2)\) that is at least one on the full cofactor band. Take all degree-one prime ideals of \(L\) in the norm band with rational prime \(p\equiv\pm1\bmod32\). Define
\[
 A(n)=\sum_{\mathfrak p}\chi_n(\mathfrak p),\qquad
 B(n)=\sum_{\mathfrak m}W(N\mathfrak m/P^2)\chi_n(\mathfrak m).
\]
Put \(H=\lfloor P^{5/6}\rfloor\), \(w_H(n)=\prod_{j=1}^3(1-|n_j|/H)_+\). The incidence count is bounded by an absolute multiple (for sufficiently large \(P\)) of
\[
      H^{-3}\sum_{n\in\mathbf Z^3} w_H(n) A(2n) B(n).                  \tag{6}
\]
Indeed this is the sum of the normalized, peak-one product Fejér kernel over every prime/cofactor pair. On (5) its value tends uniformly to 1 since \(H/P\to0\). The frequency zero contributes \(O(P^{1/2}/\log P)\) using the prime number theorem in the two fixed rational residue classes and \(O_L(P^2)\) integral ideals in the cofactor interval. One can see the latter estimate directly by reducing generators into a fixed fundamental unit domain and counting in a coefficient box of side \(O(P^{1/2})\). Consequently a signed nonzero-frequency contribution \(o(P^{1/2})\) to (6) suffices for the unrestricted central band. This test pools all slopes and even relaxes the square argument \(c^2\) to arbitrary rational integers in its norm-scale interval. Its cofactor sum has independent coefficients and a standard Hecke functional equation. The earlier criterion instead acts additively on selected Hensel digits at individual rational primes. [Additive criterion](abc_middle_first_occurrence_audit.md)

### Sharp frequency cost of this nonnegative angular test

Write the same character archimedean parameter as \(t=(t_1,\ldots,t_4)\), \(\sum t_i=0\), in the dual log-unit lattice, absorbing the fixed \(2\pi\) factor. Put \(D(t)=\prod_i(1+|t_i|)\). For \(D\ge2\),
\[
   \#\{t:D(t)\le D\}\ll_L D^{3/4}(\log(2D))^4.                         \tag{7}
\]
In each dyadic box discard its largest coordinate. Projection of the trace-zero dual lattice is a lattice in the three remaining coordinates, and their side lengths are at least one. Its point count is bounded by a constant times their product, at most \(O(D^{3/4})\). The number of boxes gives (7), also for a translated dual lattice. Conversely a three-dimensional cube of radius a small multiple of \(D^{1/4}\) in the parameter hyperplane contains \(\gg D^{3/4}\) lattice points of allowable conductor.

For *every* nonnegative trigonometric polynomial \(K\), \(|\widehat K(n)|\le\widehat K(0)\). If \(K\) has value at least one at even one target point and uses \(J\) frequencies, its mean is at least \(1/J\). The zero-mode prime/cofactor mass before multiplication by this mean is \(\asymp P^3/\log P\); for the lower bound on ideals in any fixed subinterval, count generators in a fixed positive subbox of the archimedean norm region and use bounded unit multiplicity there. Hence a zero mode of size \(O(P^{1/2})\) in a nonnegative angle detector requires
\[
                J\gg P^{5/2}/\log P,\qquad D\ge P^{10/3-o(1)}.             \tag{8}
\]
The cubical Fejér choice meets this conductor exponent. The claim concerns a detector bounding its zero mode separately. It allows signed cancellation between nonzero frequencies and the zero mode in other arguments.

In contrast the smooth cofactor length is only \(Y=P^2\). For nonzero unramified characters the Hecke functional equation, Mellin inversion and a contour shift to \(\Re s=-A\) give
\[
 |B(n)|\ll_{A,W,L}D(t)^{1/2}\big(D(t)/Y\big)^A\quad(A>0).
\]
The four real gamma quotients are each \(\ll_A(1+|t_i+u|)^{A+1/2}\) on the shifted line \(s=-A+iu\), and the smooth Mellin transform absorbs powers of \(1+|u|\). This makes coefficients with \(D(t)\le Y^{1-\eta}\) rapidly negligible for any fixed \(\eta>0\). Formula (8) shows why the decay available from this simple shift does not reach enough frequencies. No failure of a signed estimate such as (6) is inferred. [Poonen, local factors and Theorem 5.22](https://math.mit.edu/~poonen/786/notes.pdf)

### Adding complete residue classes

Here are two precise finite-conductor qualifications. For a single fixed finite modulus \(\mathfrak f\) with \(N\mathfrak f\le Y\), finite residue characters of conductor \(\mathfrak g\mid\mathfrak f\) number at most \(N\mathfrak g\). The compatible infinity types of each form a translate of the dual unit lattice (or none, if the sign at a torsion unit disagrees). Thus the number of available normalized Hecke frequencies of combined conductor \(N\mathfrak g\,D(t)\le Y\) is
\[
 \ll_{L,\epsilon} Y^{3/4+\epsilon}\sum_{\mathfrak g\mid\mathfrak f}(N\mathfrak g)^{1/4}
 \ll_{L,\epsilon}Y^{1+\epsilon}.
\]
There are at most a fixed number of archimedean parity choices. The divisor bound on ideals follows from the integer divisor bound in fixed degree. By the same positivity principle a single such modulus plus the permitted archimedean characters cannot by itself yield mean \(P^{-5/2+o(1)}\), even for a single prescribed class. The argument does not bound arbitrary correlations over moduli whose common multiple exceeds \(Y\).

A different elementary count concerns inverse local densities of *complete* one-variable residue tests. For an odd ideal \(\mathfrak f\) supported above rational primes \(l\ge 23\), let \(r\mathbf Z=\mathfrak f\cap\mathbf Z\). Modulo \(\mathfrak f\), the allowable unit values \(a^2-\alpha\) as \(a\) runs through a complete residue system modulo \(r\) comprise at least \(r/C^{\omega(r)}\) classes for some absolute \(C\). Indeed at each \(l\mid r\) exclude zero and the at most eight residues making one of the at most four reductions vanish. Each unit square modulo \(l^e\) has exactly two roots and distinct rational integers modulo \(r\) give distinct images modulo \(\mathfrak f\). Its inverse unit density is therefore at most \(C^{\omega(r)}N\mathfrak f/r\). Pooled over all odd good ideals \(N\mathfrak f\le Y\), the sum of this upper bound is \(\ll_L Y(\log(2Y))^{C'}\). For unramified \(l\), the exponent of \(l\) in \(r\) is the maximum \(j\) of the prime-ideal valuations above \(l\). There are at most \((j+1)^4\) such patterns; consequently \(\sum_{N\mathfrak f\le Y} C^{\omega(r)}/r\ll\prod_{l\le Y}(1+O(1/l))\). This is an upper bound on this specific inverse-density budget, not a general inequality for signed or large-sieve methods. When \(r\gg X\) the finite-height seed interval can occupy only \(O(X)\) classes; the complete-class density need not describe that short interval.

## Why absolute Poisson bounds lose the central scale

There is a direct geometric cross-check independent of the choice of unit characters. In the Minkowski embedding write \(e=(1,1,1,1)\), \(y(w)=\frac14\sum_i w_i\) and \(w_0=w-y(w)e\). Thicken the line to the smooth weight \(V(y(w)/P)\Psi(w_0/U)\), where \(V\) is a nonnegative compactly supported smooth bump on the positive rational input band, and \(\Psi\) is nonnegative, smooth and at least one near zero. Scale the bumps to majorize the actual points \(c^2-\alpha\) for sufficiently large \(P\) and \(U\). Apply Poisson summation on the lattice \(\iota(\mathfrak p^2)\) of covolume \(\asymp p^2\). The transformed sum has prefactor \(\asymp PU^3/p^2\) and weights proportional to \(\widehat V(P\sum_i\xi_i)\widehat\Psi(U\xi_0)\) on its dual lattice. Both Fourier transforms have absolute value bounded below near zero, since both integrals are positive.

The symmetric body \(|\sum_i\xi_i|\le\delta/P,\ \|\xi_0\|\le\delta/U\) has volume \(\asymp(PU^3)^{-1}\), while the dual covolume is \(\asymp p^{-2}\). It contains \(\gg p^2/(PU^3)\) dual lattice points. Indeed some translate of half the body contains at least its volume divided by the covolume many points; subtract one of those points. For \(U=P^{1/6}\) this gives \(\gg P^{1/2}\) points for **every** split prime ideal. After multiplication by the prefactor, a termwise absolute-value sum contributes at least a constant per ideal, or \(\gg P/\log P\) in total. The desired bound is \(o(P^{1/2})\), although the actual zero vector alone costs just \(O(P^{1/2}/\log P)\). Therefore the unsigned dual sum for this relaxed line majorant provably cannot suffice. Signed cancellation or use of the sparse square coordinate is necessary within this method.

The square coordinate admits a complementary exact finite formula. Write \(s=\tau^2-2\), so \(s^2=2\) and \(\tau,s,\tau s\) all have trace zero. For any positive integer \(U\), let \(t_U(j)=(1-|j|/U)_+\) and \(D_U(z)=\sum_j t_U(j)e(jz)=U^{-1}|\sum_{j=0}^{U-1}e(jz)|^2\), with \(e(z)=e^{2\pi iz}\). At each \(\mathfrak p\) over a split \(p\), let \(r,s_p,\alpha_p\) be the residues of \(\tau,s,\alpha\) modulo \(\mathfrak p^2\), viewed in \(\mathbf Z/p^2\mathbf Z\). For \(G(k;p^2)=\sum_{X<c\le2X,\;c\;\mathrm{odd}} e(kc^2/p^2)\), character orthogonality gives a nonnegative upper bound for the edge count,
\[
 \sum_{\mathfrak p}\frac1{p^2}\sum_{k\bmod p^2}
 e(-k\alpha_p/p^2)G(k;p^2)
 D_U(kr/p^2)D_U(ks_p/p^2)D_U(krs_p/p^2).                              \tag{9}
\]
It counts integral trace-zero perturbations \(c^2-\alpha+j_1\tau+j_2s+j_3\tau s\) with \(\mathfrak p^2\) dividing them, weighted by \(\prod_i t_U(j_i)\). The zero perturbation has weight one. Take \(U=\lfloor P^{1/3}\rfloor\); frequency zero then costs \(O(X/\log P)\). The remaining expression samples a **quadratic** exponential sum with three simultaneous cyclotomic residue coordinates. Formula (9) is a finite alternative with all unit lattices eliminated. No estimate for its signed remainder is claimed.

## Removing the imprimitive frequencies, including a logarithmic gain at the endpoint

In (9), keep \(U=\lfloor P^{1/3}\rfloor\). For each prime ideal choose **any** set of at most \(J\) residue classes of \(k\bmod p\); they may depend on the ideal. Their entire contribution is
\[
        O\big(JX/\log P\big)                                           \tag{10}
\]
even after absolute values are taken at every individual Fourier term. This removes the complete imprimitive layer \(p\mid k\), and even \(o(\log P)\) arbitrarily selected layers, at a negligible total cost. The primitive frequencies outside those layers still require a new estimate.

The input to (10) is a ternary norm estimate. Write \(w(j)=j_1\tau+j_2s+j_3\tau s\) for \(j\in\mathbf Z^3\), and fix \(0<a<b\). Then
\[
 \#\{(j,\mathfrak p):0<\|j\|_\infty\le U,\quad
      aU^3\le N\mathfrak p=p\le bU^3,\quad w(j)\in\mathfrak p\}
             \ll_{a,b} U^3/\log U.                                     \tag{11}
\]
To deduce (10), expand the three nonnegative \(D_U\) and sum over one class \(k=t\bmod p\). The result is \(p\) times a sum over \(j\) with \(w(j)\in\mathfrak p\), of weights of modulus at most one. Thus its absolute value is at most \(p(1+\#\{j\ne0:w(j)\in\mathfrak p\})\), uniformly in \(t\). Using \(|G|\le O(X)\) pointwise *before* this step is legitimate because the three kernels are nonnegative. Now sum over ideals, apply (11) and count the zero vector once for each prime ideal. With \(U^3\asymp P\) this gives (10).

**Proof of (11).** The displayed basis \(1,\tau,s,\tau s\) is obtained from the integral power basis of \(\tau\) by a unimodular change. The last three basis vectors span the integral kernel \(T\) of \(\operatorname{Tr}/4:\mathcal O_L\to\mathbf Z\). For a nonzero ideal \(\mathfrak a\) let \(\Lambda_{\mathfrak a}=T\cap\mathfrak a\) in the \(j\)-coordinates and put \(g_{\mathfrak a}=[\mathbf Z:(\operatorname{Tr}/4)(\mathfrak a)]\). Its lattice index is
\[
       I_{\mathfrak a}=[T:\Lambda_{\mathfrak a}]=N\mathfrak a/g_{\mathfrak a}.
\]
Every nonzero \(w(j)\in\mathfrak a\) has \(0<N\mathfrak a\le|Nw(j)|\ll\|j\|^4\), so the first lattice minimum is \(\gg(N\mathfrak a)^{1/4}\). For a cube of radius \(U\) intersected with any slab, lattice-point count equals volume divided by lattice index, with error
\[
              O\big((1+U/(N\mathfrak a)^{1/4})^2\big).                  \tag{12}
\]
The surface is covered by a bounded number of triangles of diameter \(O(U)\), uniformly even for a thin slab. The Lipschitz lattice estimate in dimension three gives (12). [Widmer, *Lipschitz class, narrow class, and counting lattice points*](https://pure.royalholloway.ac.uk/en/publications/lipschitz-class-narrow-class-and-counting-lattice-points/)

For each pair counted write \((w)=\mathfrak p\mathfrak m\), with \(n=N\mathfrak m\le C U\). Since \(|Nw|\le b U^3n\), at least one of the four embeddings satisfies \(|\sigma_iw|\le b^{1/4}U^{3/4}n^{1/4}\). Cover by those four slabs inside the cube, with individual volume
\[
             \ll U^3\min(1,(n/U)^{1/4}).                               \tag{13}
\]
Each embedding is a fixed nonzero linear functional in \(j\). For a fixed \(w,\mathfrak m\) the quotient ideal is determined, including its prime when it qualifies.

Sieve each slab in \(\Lambda_{\mathfrak m}\) for \((w)/\mathfrak m\) being prime. Use completely split rational primes \(q\equiv\pm1\bmod16\) with \(q\nmid n\), \(q\le z\), and exclude the event that at least one of the four primes over \(q\) divides \(w\). In the three-dimensional trace-zero space over \(\mathbf F_q\) the forbidden fraction is
\[
 g(q)=4/q-6/q^2+3/q^3.
\]
Indeed the space is \(x_1+x_2+x_3+x_4=0\) and the forbidden set is the union of the four coordinate hyperplanes there. This space is sampled fully modulo \(q\) since \(q\nmid I_{\mathfrak m}\). For squarefree products \(d\) of the sieving primes the densities multiply by CRT. Inclusion-exclusion over the nonempty subsets of the four primes above each \(q\mid d\) uses at most \(15^{\omega(d)}\) sublattices of \(\Lambda_{\mathfrak m}\). By (12) the total error for this divisibility count is at most \(O(15^{\omega(d)}(1+U/n^{1/4})^2)\).

Use the elementary Selberg upper-bound sieve with squarefree weights supported on \(d\le R=U^{1/10}\), \(z=R^{1/5}\). Its quadratic majorant has mean \(1/G\), where \(G=\sum_{d\le R}\prod_{q\mid d}g(q)/(1-g(q))\) over squarefree products of the available primes. The usual optimal coefficients have absolute value at most one: the formula for \(|\lambda_d|\) is \(\prod_{q\mid d}(1-g(q))^{-1}G_{(d)}(R/d)/G\), where the restricted sum is over moduli coprime to \(d\). All products of such a modulus with divisors of \(d\) are counted in \(G\). Expanding the quadratic majorant over pairs of weights gives a total error \(O_\epsilon(R^{2+\epsilon}(1+U/n^{1/4})^2)\) per slab and cofactor. All sieving primes are smaller than \(aU^3\) for large \(U\).

The full Euler product through \(z\) satisfies
\[
 \prod_{q\text{ available}}(1-g(q))^{-1}\gg \log z/W(n),\qquad
 W(n)=\prod_{q\mid n}(1+C_0/q)
\]
with \(C_0\) a fixed sufficiently large constant. This is Mertens' estimate in the two split classes modulo 16, of combined prime density \(1/4\). Omitting the primes dividing \(n\) costs at most \(W(n)\). In the probability measure from the full Euler product the expected \(\log d\) is \(\sum g(q)\log q\le(1+o(1))\log z\). At least half the mass has \(d\le R\), by Markov's inequality. Thus \(G\gg (\log U)/W(n)\).

For completeness the cofactor average has no hidden logarithmic loss. For \(Z\ge1\),
\[
            \sum_{N\mathfrak m\le Z}g_{\mathfrak m}W(N\mathfrak m)\ll_L Z.           \tag{14}
\]
Let \(r(\mathfrak m)\) be the largest positive integer with \(\mathfrak m\subseteq r\mathcal O_L\). The trace pairing gives \(\mathfrak m\subseteq4g_{\mathfrak m}\mathfrak D_L^{-1}\), by testing \(wz\in\mathfrak m\) for arbitrary \(z\in\mathcal O_L\). Clearing the fixed codifferent denominator shows \(g_{\mathfrak m}\ll_L r(\mathfrak m)\). Also \(\sum_{N\mathfrak a\le Z} W(N\mathfrak a)\ll Z\): expand \(W\) over squarefree rational divisors \(d\), choose one prime ideal above each factor of \(d\) dividing \(\mathfrak a\) in at most \(4^{\omega(d)}\) ways, and use that its product has norm at least \(d\). The number of ideals up to \(Z\) divisible by that product is \(O(Z/d)\). The remaining series is bounded by \(\sum_d(4C_0)^{\omega(d)}/d^2\). Writing \(\mathfrak m=(r)\mathfrak a\) and summing \(r W(r) Z/r^4\) proves (14).

Combining (13), the index formula and (14), the summed sieve main terms are
\[
 \ll \frac{U^3}{\log U}\sum_{n=N\mathfrak m\le CU}
       \min(1,(n/U)^{1/4})\,g_{\mathfrak m}W(n)/n
 \ll U^3/\log U
\]
by dyadic subdivision. The errors sum to \(O_\epsilon(R^{2+\epsilon} U^{5/2})=o(U^3/\log U)\), since there are \(O(Z)\) ideals up to norm \(Z\). The zero vector, which can never yield a prime quotient, may be left in the initial lattice counts; the sieve removes it. This proves (11).

## A global exclusion for other short vectors in the selected prime-square ideal

Let \(w(j)\) be the trace-zero element above. Suppose \(1\le U=o(\sqrt P)\) and \(\sqrt P\ll Y\ll P\), allowing a fixed constant multiple of \(P\) at the upper end. Count triples \((\mathfrak p,n,j)\) with \(P<N\mathfrak p=p\le2P\), \(|n|\le Y\), \(\|j\|_\infty\le U\), and \(0\ne n+w(j)\in\mathfrak p^2\). Then
\[
 \#\{(\mathfrak p,n,j)\}\ll_L
        \frac{Y^4}{P^2}+\frac{UY^3}{P^{3/2}}+\frac{U^3Y}{P}.            \tag{15}
\]
All three transverse coefficients may vary. As consequences, outside \(o(\sqrt P)\) exceptional prime ideals the following two boxes are both devoid of nonzero vectors for every fixed sufficiently small \(\epsilon>0\):

| Maximum transverse coefficient \(U\) | Maximum trace coordinate \(Y\) |
|---|---|
| \(P^{5/16}\) | \(P^{9/16-\epsilon}\) |
| \(P^{1/8}\) | \(P^{5/8-\epsilon}\) |

A rational prime admits at most eight octic roots modulo \(p^2\); the seed interval has length smaller than \(p^2\). Thus the exceptional ideals together cost at most \(o(X)\) genuine central incidences. In particular removing all primes whose lattice has an extra vector in one of these boxes is legitimate for the isolated problem. The actual vector \(c^2-\alpha\) has trace coordinate \(c^2-8\asymp P\), beyond the asserted exclusion. At the second pair of exponents with \(\epsilon=0\), even the number of prospective cofactor ideals alone is already of order \(\sqrt P\). The estimate at that endpoint gives \(O(\sqrt P)\).

**Proof.** Write \(z=n+w(j)\). Since \(p^2\le |Nz|\le (|n|+C_L U)^4\), one has \(|n|\gg\sqrt P\) throughout. Replacing \(z\) by \(-z\) incurs a factor two and permits \(n>0\); all conjugates of \(z\) are positive. Factor \((z)=\mathfrak p^2\mathfrak m\), put \(m=N\mathfrak m\ll Y^4/P^2=M\) (enlarging the constant in \(M\) as needed). For fixed \(\mathfrak m\) choose one balanced generator for each unit class modulo square units. This gives a bounded collection of \(\mu\) with \(|\sigma_i\mu|\asymp m^{1/4}\). Indeed the logs of square units still form a full lattice. There is a representative with \(z=\mu\pi^2\) for a generator \(\pi\) of \(\mathfrak p\), and it is totally positive in its \(\mu\) factor. Since \(|N\pi|=p\), the integer vector of \(\pi\) is primitive.

The norm equality gives \(n\asymp P^{1/2}m^{1/4}\). In each of the at most sixteen sign choices the four real embeddings of \(\pi\) consequently lie in a tube about a line through the origin, of radius \(T=C_L UP^{-1/4}m^{-1/4}\) and length \(R=C_L P^{1/4}\):
\[
 \sigma_i\pi=\epsilon_i\frac{\sqrt n}{\sqrt{\sigma_i\mu}}+
      O_L\!\left(\frac{U}{\sqrt n\,m^{1/8}}\right).
\]
Here \(T\ll R\) since \(U=o(\sqrt P)\). A centered tube in a fixed rank-four lattice contains \(O_L(1+RT+RT^3)\) primitive points. If the lattice points in the tube span a line, it contains at most two primitive points. Otherwise let their span have dimension \(j\ge2\) and intersect the tube with that subspace. This centrally symmetric convex body has \(j\)-dimensional volume \(O_j(RT^{j-1})\), by projecting the long axis to the subspace and bounding the remaining widths. All the successive minima of the section in its induced lattice are at most one. For an elementary point bound, choose \(j\) independent lattice vectors in the section. Their sublattice fundamental parallelepiped lies in \(j\) times the symmetric section. Packing disjoint translates of this parallelepiped in each lattice coset and summing over cosets bounds the point count by \((j+1)^j\) times section volume divided by the induced covolume. All sublattices of this fixed lattice have covolume bounded below in their own span, by the discreteness of its exterior-power lattices. Taking \(j=2,3,4\) proves the stated primitive bound.

Each \((\mu,\pi)\) determines \(z\), hence its unique trace and integral trace-zero coefficients. Summing the primitive bound over ideals of norm \(m\le M\), using \(O_L(M)\) such ideals and partial summation, gives
\[
       O_L\big(M+U M^{3/4}+U^3 P^{-1/2} M^{1/4}\big),
\]
which is (15). For the stated two boxes all three terms are \(o(P^{1/2})\).

There is also a direct statement about the original pair \((c,p)\). For every nonconstant \(A(T)=a_1T+a_2T^2+a_3T^3\) with coefficient height at most a sufficiently small fixed multiple of the tabulated \(U\), the distance of \(A(c^2)\) from \(p^2\mathbf Z\) exceeds \(Y/2\) at every surviving edge. Otherwise \(z=A(c^2)-A(\alpha)-bp^2\) for the nearest integer \(b\) is a nonzero vector in \(\mathfrak p^2\). Its trace-zero coordinates are \(O_L(\max |a_i|)\) and its trace coordinate has absolute value at most \(Y/2+O_L(U)\). Nonvanishing follows from the quartic degree of \(\alpha\). Thus (15) excludes simultaneously **all** low-height cubic polynomial near-congruences of this size, independent of the slope \(c^2/p\). The generic pigeonhole scale for the remainder from three coefficients is about \(p^2/U^3\), which is larger than either asserted \(Y\).

The geometric exclusion has a frequency interpretation. For a fixed selected \(\mathfrak p\), put the probability weight \(p^{-2}\prod D_U\) from (9) on \(k\bmod p^2\). Its total mass is one when \(U=o(\sqrt p)\): a nonzero trace-zero \(w(j)\) in the box has absolute norm below \(p^2\). Its Fourier coefficient at a nonzero rational integer \(n\) can be nonzero only if \(n+w(j)\in\mathfrak p^2\) for some \(j\), by orthogonality (use symmetry of the box for either sign of \(n\)). For all but \(o(X)\) of the prime ideals, this measure therefore integrates trigonometric polynomials of degree up to the displayed \(Y\) exactly as Haar measure. This extends the direct norm-based gap of order \(\sqrt P\) while leaving the square frequencies of order \(P\) untreated.

## Reducible perturbations in the finite majorant

At \(U=\lfloor P^{1/3}\rfloor\), the contributions in the expanded right side of (9) from all \(j\) for which \(N_{L/\mathbf Q}(T^2-\theta)\) is reducible over \(\mathbf Q\), with \(\theta=\alpha-w(j)\), total \(O_\epsilon(P^{1/3+\epsilon})=o(X)\). Indeed \(\operatorname{Tr}\theta=32\) throughout. In the proper subfield \(\mathbf Q(\sqrt2)\) write \(\theta=8+b\sqrt2\), \(|b|\ll U\). For \(x=c^2-8\), the selected divisibility implies \(x^2-2b^2=k p^2\) with positive \(k\) in a fixed bounded range. This follows by restriction to the unramified prime in that subfield. At \(b=0\), selected divisibility instead requires \(p^2\mid x\), impossible. For \(b\ne0\) and square \(k\), the two factors \(x\pm\sqrt{k}\,p\) have product \(2b^2=o(P)\) and the larger has order \(P\), impossible for integers. For each nonsquare \(k\), \(x+p\sqrt k\) generates an integral ideal of norm \(2b^2\); there are \(O_\epsilon(P^\epsilon)\) such ideals per \(b\), and only \(O_k(1)\) possible generators in the positive dyadic-sized band \(x+p\sqrt k\asymp P\), by unit spacing. Each generator determines \(c,p\); a prime has at most four orientations in this subfield count.

For \(\mathbf Q(\theta)=L\), reducibility is equivalent to \(\theta=\delta^2\) in \(L\), by the tower law. Then \(\delta\) is integral, and \(\delta=a+b\tau+d s+e\tau s\) gives \(a^2+2(b+e)^2+2d^2+2e^2=8\) from the trace. There are exactly 30 possibilities for \(\delta\), hence 15 opposite-sign pairs before restricting to full degree. For each such fixed element and large \(P\), the selected prime cannot divide both \(c+\delta\) and \(c-\delta\), since it would divide the nonzero fixed \(2\delta\). One of those factors is thus divisible by \(\mathfrak p^2\); its trace coordinate is \(O(\sqrt P)\) with bounded transverse coordinates. Applying (15) with \(U=O(1)\) gives \(O(1)\) possibilities. Hence neither reducibility mechanism obstructs the signed estimate at the target scale.

## Reproduction and remaining question

Run `gp -q -f notes/codex/research/abc_middle_prime_indices.gp` from the repository root. PARI/GP 2.17.2 checked the polynomial discriminant and unit resultant over the polynomial ring, the four cubic coefficients in the gap proof, and 70 absolute field discriminants by `nfdisc`. Eight inputs have nontrivial index. At \(c=109\) the index is 31; at \(c=23173\) the octic value has valuation three at 31 and the index still has valuation one, exercising both the order-index and ramification statements. These are off-scale tests; the analytic estimates are handwritten. [PARI verifier](abc_middle_prime_indices.gp)


Run `python3 -B notes/codex/research/abc_middle_prime_indices_fourier.py` for an independent standard-library control. It verifies 2,401 ternary-field norm identities, (9) exactly in auxiliary finite fields containing the required roots of unity, and the complete coset identity used in (10), for every selected ideal over 31 and 97. The integer-weighted totals are 213 and 126, respectively. A separate direct census gives 108, 312, 352, 1,280 and 2,648 ternary norm/prime-ideal pairs in (11) for \(U=4,6,8,12,16\) and \(U^3<p\le2U^3\). Finite counts do not test an asymptotic rate. [Exact finite Fourier verifier](abc_middle_prime_indices_fourier.py)

A proof of (10) controls some Fourier layers uniformly over all directions. Showing that the remaining signed primitive sum in (9) is \(o(X)\), or comparably controlling (6), would settle the central count. The field gap (4) makes small field families inexpensive, but the number of fields reached at discriminant of order \(X^4\) is unknown.
