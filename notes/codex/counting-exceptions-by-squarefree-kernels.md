# Counting small-radical triples by their squarefree kernels

For a primitive positive triple \(a+b=c\), write \(a_i=d_i x_i^2\) with \(d_i\) squarefree, and put \(D=d_1d_2d_3\). Thus \(D\) records just the primes occurring to odd exponents. Uniformly for \(1\le T\le H^{1/2}\) and any fixed \(\epsilon>0\),
\[
 \#\{a+b=c:\;H/2<c\le H,\ D\le T,\ \operatorname{rad}(abc)\le H\}
 \ll_\epsilon H^{1/3+\epsilon}T^{5/6}. \tag{1}
\]
For \(D=1\), so all three sides are literal squares, the bound improves to \(O_\epsilon(H^{1/4+\epsilon})\). A count at *one exact height* \(c\), with radical cap \(R\), is \(O_\epsilon(c^\epsilon B^{1+\epsilon})\) where \(B=\min(T/d_3,R/\operatorname{rad}(c))\). Indeed \(d_1d_2\le B\), and for fixed \(d_1,d_2,c\) the binary quadratic bound below applies. Counts of zero are understood when \(B<1\).

## Moving kernels

Assume \(a\le b\). For each fixed tuple of kernels, fixing any one root leaves at most \(H^\epsilon\) choices for the other two. The signed equation is \(d_i u^2\pm d_j v^2=m\) with nonzero right side, and its coefficients, right side, and box all have size at most a fixed power of \(H\). The binary norm estimate is uniform here. Also there are \(O_\epsilon(T^{1+\epsilon})\) tuples with product at most \(T\), since each squarefree \(D\) gives at most \(3^{\omega(D)}\) assignments. [Browning and Verzobio, Lemma 2.3](https://arxiv.org/pdf/2608.24512)

Put \(K=\prod_p p^{\lfloor v_p(x_1x_2x_3)/2\rfloor}\). Since \(x_1x_2x_3=\sqrt{abc/D}\gg H\sqrt{a/D}\) and \(\operatorname{rad}(x_1x_2x_3)\le H\), we have \(K\gg(a/D)^{1/4}\). Take \(W=H^{1/6}T^{-1/3}\), \(U=H^{1/6}T^{1/6}\) and a sufficiently large constant times \(H^{2/3}T^{-1/3}\) as a cutoff \(A_0\) for \(a\). Below this cutoff count the at most \(\sqrt{A_0/d_1}\) choices of the first root. For each \(d_1\), at most \(O_\epsilon(H^\epsilon T/d_1)\) pairs of other kernels occur. The binary norm estimate gives \(O_\epsilon(H^\epsilon T\sqrt{A_0})\) triples.

Above the cutoff, \(K\ge W\). If some prime \(p>U\) divides \(K\), then \(p^2\mid x_i\) for some \(i\) by pairwise coprimality. For each tuple and \(i\) there are at most \(\sqrt H\sum_{p>U}p^{-2}\ll\sqrt H/U\) possible such roots. This branch costs \(O_\epsilon(H^{1/2+\epsilon}T/U)\). In the remaining case multiply prime factors of \(K\), including repetitions, until reaching a divisor \(W\le k\le WU\). Split \(k=k_1k_2k_3\) with \(k_i^2\mid x_i\). The conic for \(x_i/k_i^2\) has diagonal entries \(\pm d_i k_i^4\), pairwise coprime, determinant of absolute value \(Dk^4\), and gcd of the two-by-two minors equal to one. Its box has volume at most \(H^{3/2}/(\sqrt D k^2)\). The primitive conic bound gives \(O_\epsilon(H^\epsilon(1+\sqrt H/(\sqrt D k^2)))\) choices for this tuple and split. The splitting choices for \(D,k\) cost \(H^{o(1)}\) per integer pair. Sum to obtain \(O_\epsilon(H^\epsilon(TWU+\sqrt{HT}/W))\). Each of the three costs is bounded by (1). [Browning and Heath-Brown, Corollary 2](https://arxiv.org/pdf/math/0404456)

## Three actual squares

Now let \(a\asymp A\) in a dyadic interval. The primitive Pythagorean parametrization gives \(x_1,x_2,x_3=2mn,m^2-n^2,m^2+n^2\) up to exchanging the two legs, with \(m>n>0\) coprime of opposite parity and \(m\asymp H^{1/4}\). If the smaller leg is \(2mn\) then \(n\ll\sqrt A/H^{1/4}\), otherwise \(m-n\ll\sqrt A/H^{1/4}\). In coordinates \((m,n)\) or \((m,m-n)\) all points lie in an origin-based rectangle of area \(O(\sqrt A)\).

Use the five pairwise coprime factors \(m,n,m-n,m+n,z=m^2+n^2\). Their product \(F\) is half the product of the three primitive roots, and \(F\) is even. Let \(K_i^2\) be the greatest square dividing factor \(i\), \(K=\prod_i K_i\), and \(L=F/\operatorname{rad}(F)\gg\sqrt A\). We will use two further counts. All factor ranges can be split into dyadic bins at a cost of \(H^{o(1)}\).

* Suppose three distinct linear factors are divisible by \(d_i^2\), with \(d_i\asymp D_i\) and \(Q=D_1D_2D_3\). Write those factors as \(t_i d_i^2\), where \(1\le t_i\ll H^{1/4}/D_i^2\). A fixed integral linear dependence of the three forms has nonzero coefficients of bounded absolute value. It gives a nonsingular diagonal conic for the primitive \((d_1,d_2,d_3)\). Its determinant is comparable to \(t_1t_2t_3\), and its gcd of two-by-two minors is bounded since the three cofactors are pairwise coprime and the coefficients in the dependence are fixed. The primitive conic bound above gives a total of at most
\[
 H^{o(1)}\big(H^{3/4}/Q^2+H^{1/2}/Q\big).
\]
Indeed the volume of the root box is \(O(Q)\), the term one sums to the first bound, and summing \((Q/(t_1t_2t_3))^{1/3}\) gives the second. Two linear values recover the parameters up to bounded multiplicity.

* The same upper bound holds with \(Q=DE\) when \(d^2\mid z\), \(e^2\mid\ell\) for one linear factor \(\ell\), \(d\asymp D\), \(e\asymp E\). In the Gaussian integers \(m+in=\beta\gamma^2\) with \(N\gamma=d\). Indeed \(z\) is odd, its primes split, and at each rational prime only one conjugate Gaussian prime divides \(m+in\). Choose the factors of \(\gamma\) accordingly. Then \(N\beta\asymp H^{1/2}/D^2\). Write \(\gamma=u+iv\) with \(|u|,|v|\ll\sqrt D\) and \(\gcd(u,v)=1\). The equation \(\ell=t e^2\) becomes
\[
 A_0(u^2-v^2)+2B_0uv=t e^2,\qquad 1\le t\ll H^{1/4}/E^2.
\]
Here \(A_0,B_0\) are real and imaginary components, up to signs, of \(\beta\) or \((1\pm i)\beta\). They have gcd at most two. Also \(A_0^2+B_0^2\asymp N\beta\), and \(\gcd(t,N\beta)=1\) since \(\gcd(\ell,z)=1\). Thus the conic determinant is comparable to \(tN\beta\), and the gcd of the two-by-two minors is bounded. Its root box has volume \(O(DE)\). There are \(O(H^{1/2}/D^2)\) Gaussian integers in the possible norm range. Summing the bound \(H^{o(1)}(1+(DE/(tN\beta))^{1/3})\) over these integers and over \(t\) gives exactly the same two terms.

Split the five factors into two groups, \(\{z,m\}\) and \(\{n,m-n,m+n\}\). Their radical excesses (the products divided by their radicals) multiply to \(L\). One group therefore has radical excess at least \(\sqrt L\gg A^{1/4}\). In that group let \(d\) be the product of its repeated primes, and let \(M\) be the product of their full prime powers. Thus \(M/d\gg A^{1/4}\).

If \(d\le H^{1/4}\), fix \(d\), allocate each prime to a factor and specify its exponent. These choices cost \(H^{o(1)}\) per \(d\), uniformly: the sum of exponents is \(O(\log H)\), and there are at most \(O(\log H/\log\log H)\) distinct primes, by the factorial lower bound for the product of distinct integers. Stars and bars and the bounded number of factor assignments give the claim. For a linear factor, divisibility by \(p^e\) imposes one homogeneous congruence modulo \(p^e\). For the odd hypotenuse, \(p\mid z\) gives \(p\nmid n\) and at most two roots of \((m/n)^2=-1\pmod {p^e}\). The Chinese remainder theorem puts the parameters into at most \(2^{\omega(d)}\) lattices of index \(M\), including in the sheared coordinates if the small leg requires them. A box based at the origin of area \(O(\sqrt A)\) contains \(O(1+\sqrt A/M)\) primitive vectors of any such lattice. Summing over \(d\le H^{1/4}\) costs
\[
 H^{o(1)}\sum_{d\le H^{1/4}}(1+A^{1/4}/d)\ll H^{1/4+o(1)}.
\]
[Loughran, Lemma 3.2](https://pure.manchester.ac.uk/ws/portalfiles/portal/52604255/Loughran_DP4_paper.pdf)

If \(d>H^{1/4}\), the product of the maximal square-divisor roots in the selected factors is at least \(d\), since every selected prime occurs at least twice. The relevant conic estimate above applies to precisely this group. In its dyadic bin \(Q\gg H^{1/4}\), so both \(H^{3/4}/Q^2\) and \(H^{1/2}/Q\) are \(O(H^{1/4})\). This proves the bound for every smaller-leg size and summing over the dyadic ranges gives the asserted exponent.

The size argument admits a limiting configuration at its endpoint. Suppose the log radical excesses to base \(H\) are \(1/12\) for each of the four linear factors and \(1/6\) for the hypotenuse, all from exponent-two primes. Each of the two groups then supplies exactly \(1/4\), and every alternative group of three linears, or one linear and hypotenuse, gives the same figure. These are compatible size constraints. They give no construction of actual integer triples with this profile.

For example \(81+1600=1681\) is primitive with \(D=1\), \(\operatorname{rad}(abc)=1230\), \(K=6\) and \(F/\operatorname{rad}(F)=6\). There is a reason why replacing the count by fixed-deficit finiteness on this one family would matter. For an arbitrary primitive input \(u+v=w\), take the Pythagorean parameters \(m=w,n=u\), divide the three roots by their gcd (at most two), and square. The new height is comparable to \(w^4\). Its radical is at most a constant times \(\operatorname{rad}(uvw)(w+u)(w^2+u^2)\ll\operatorname{rad}(uvw)w^3\). Hence abc restricted to these all-square triples implies unrestricted abc by choosing the exponent loss arbitrarily small. The counting estimates allow an infinite sparse set.

A finite check enumerated all 1,591,579 primitive positive Pythagorean triples with hypotenuse \(z\le10^7\), counting the two legs without order. Exactly 775 satisfied \(\operatorname{rad}(xyz)\le z^2\). The largest quality in this finite range was about 1.28636647, for roots \((2057,2115624,2115625)\) and radical 6832548030. Direct testing of squares independently recovered all 158 primitive parameter triples through \(z=1000\).

## Two square coordinates and a moving coefficient

The same exponent holds with a subpower squarefree coefficient \(d\):
\[
 \#\{x^2+d y^2=z^2:\ H/2<z^2\le H,\ \gcd(x^2,d y^2)=1,\
             \operatorname{rad}(dxyz)\le C H\}
 \ll_{\epsilon,C} d^{O(1)}H^{1/4+\epsilon}.
 \tag{2}
\]
Here \(x,y,z\) are positive and the exponent implicit in \(d^{O(1)}\) is absolute. Therefore summation over \(d\le H^{o(1)}\) costs only \(H^{o(1)}\). The case \(d=1\) was proved above.

For \(d>1\), reduce \((z+x)/y=m/n\) to lowest terms. The roots \((x,y,z)\) are \((m^2-dn^2,2mn,m^2+dn^2)/g\), where \(m>\sqrt d\,n\) and \(g\mid2d\). Write \(a=\min(x^2,d y^2)\asymp A\) and fix \(g\). We have \(m\asymp\sqrt g H^{1/4}\). If \(dy^2\) is smaller then \(n\ll\sqrt{g/d}\sqrt A/H^{1/4}\). If \(x^2\) is smaller then \(m-\sqrt d\,n\ll\sqrt g\sqrt A/H^{1/4}\). In either case the physical region in \((m,n)\) is in a convex parallelogram with vertex zero and area \(O(g\sqrt{A/d})\). The primitive lattice point bound also holds for the irrational shear: consecutive primitive rays through points in the parallelogram form triangles of area at least half the lattice determinant, with disjoint interiors.

Use four integral factors \(m,n,f_-=m^2-dn^2,f_+=m^2+dn^2\). Their product \(F\) is \(g^3\sqrt{x^2\,d y^2\,z^2}/(2\sqrt d)\). Every prime dividing \(F\) divides the output triple or \(g\). We thus have \(F/\operatorname{rad}(F)\gg_C d^{-O(1)}\sqrt A\). The product of the pairwise gcds of the four factors is at most \(2d^3\): \(m,n\) are coprime, \(n\) is coprime to both norms, each gcd with \(m\) divides \(d\), and \(\gcd(f_-,f_+)\mid2d\). Assign every prime to the factor on which it has largest valuation and delete its powers on the other factors. The total removed divides the product of the pairwise gcds. The disjoint factors left still have total excess \(\gg_C d^{-O(1)}\sqrt A\).

Partition them into the pairs \(\{m,f_-\}\) and \(\{n,f_+\}\). One has repeated-prime part \(M\) with \(M/\operatorname{rad}(M)\gg_C d^{-O(1)}A^{1/4}\). When \(\operatorname{rad}(M)\le H^{1/4}\), the previous CRT argument applies. For primes dividing \(f_\pm\), \(n\) is a unit and the slope satisfies \((m/n)^2=\pm d\) modulo the prime power. There are at most two roots at odd primes outside \(d\), at most four at 2 for odd \(d\), and valuation at most one at odd primes dividing \(d\) or at 2 for even squarefree \(d\). Assigning exponents and primes costs \(H^{o(1)}\) uniformly for \(d\le H\). Together with the physical rectangle bound this gives (2) in this branch.

In the other branch retain maximal square divisors away from \(2d\) in the two selected factors. On the norm \(f=|m^2-s n^2|\) write the square root as \(d_1\asymp D\), where \(s=d\) or \(-d\). On its paired linear factor \(\ell\) call the square root \(e\asymp E\). Removing the bad primes from the *radical* costs at most \(2d\), so \(DE\gg H^{1/4}/(2d)\). We prove
\[
 \#\ll_\epsilon d^{O(1)}H^\epsilon
       \big(H^{3/4}/(DE)^2+H^{1/2}/(DE)\big).
 \tag{3}
\]
All constants in the number field step below are polynomial in \(d\).

Set \(\alpha=m+n\sqrt s\) in \(K=\mathbb Q(\sqrt s)\). At every prime dividing \(d_1\) the prime splits and only one side divides \(\alpha\), since a common divisor of \(\alpha,\bar\alpha\) would divide both \(m,n\) away from \(2d\). There is an integral ideal \(I\) of norm \(d_1\) with \(I^2\mid(\alpha)\). Minkowski's convex body theorem gives a nonzero \(\gamma\in I\) whose embeddings have absolute value \(\ll d^{1/4}\sqrt D\), using a square in the two real embeddings or a complex disk. The norm of \(\gamma\) has absolute value at least \(d_1\), so both embeddings are also \(\gg d^{-1/4}\sqrt D\). Put \(J=(\gamma)I^{-1}\), an integral ideal of norm \(R\ll\sqrt d\), and \(\beta=\alpha/\gamma^2\). The ideal \(J\) may vary. The number of candidates is \(O(\sqrt d\log(2d))\), since the number of ideals of a given norm in a quadratic field is at most the divisor function. This choice avoids any dependence on the real regulator. [Milne, *Algebraic Number Theory*, Chapter IV](https://www.jmilne.org/math/CourseNotes/ANT301.pdf)

Fix also a dyadic range \(f\asymp F_0\le O(d\sqrt H)\). In the real case the two absolute embeddings of \(\alpha\) are of respective sizes \(\asymp\sqrt g H^{1/4}\) and \(\asymp F_0/(\sqrt g H^{1/4})\), in some order. In the imaginary case the complex squared modulus is \(f\). Thus \(\beta\in J^{-2}\) lies in boxes or a disk of area \(O(d F_0/D^2)\). Nonzero differences in \(J^{-2}\) have absolute norm at least \(R^{-2}\). In a real box, divide one side into intervals so that an interval times the full other side has area less than \(R^{-2}\). Each strip contains at most one point; the disk case uses ordinary separation. There are \(O(d^{O(1)}F_0/D^2)\) possibilities for \(\beta\) at fixed \(J\), as \(F_0/D^2\gg1\).

Clear denominators with \(\Gamma=2\gamma=u+v\sqrt s\), \(B_0=2R^2\beta=b_0+b_1\sqrt s\), so \(\Gamma^2B_0=M_0\alpha\) with \(M_0=8R^2\ll d\). These are integral coordinates, since \((R)\subseteq J\) and twice any quadratic integer has integral coordinates in this basis. Consequently \(\gcd(u,v)^2\mid M_0\) and \(\gcd(b_0,b_1)\mid M_0\) by comparing coordinates and using \(\gcd(m,n)=1\). Also \(|N B_0|\mid M_0^2 f\) and \(|N B_0|\gg d^{-O(1)}F_0/D^2\). Take either real-basis coefficient of \(\Gamma^2 B_0\) giving the linear value \(M_0\ell=M_0 t e^2\), where \(1\le t\ll\sqrt d H^{1/4}/E^2\). This produces a ternary conic in \(u,v,e\). The two-by-two coefficient block for the real component is
\[
 \begin{pmatrix} b_0 & s b_1\\ s b_1 & s b_0\end{pmatrix},
\]
and for the other component it is \(\bigl(\begin{smallmatrix}b_1&b_0\\b_0&s b_1\end{smallmatrix}\bigr)\). Their determinants are \(s N(B_0)\) and \(-N(B_0)\). The gcd of all two-by-two minors of the full conic is \(\ll d^{O(1)}\): the content of either block divides \(|s|M_0\), and \(\gcd(t,f)\mid d\) since \(t\mid\ell\). The absolute determinant is \(\gg d^{-O(1)}tF_0/D^2\). The common divisors of the three variables divide \(M_0\), so applying the primitive conic bound costs only a polynomial factor in \(d\). The variable box has volume \(O(d^{O(1)}DE)\) by the embedding bounds on \(\gamma\).

For each \(\beta,t,J\) the conic count is therefore \(\ll_\epsilon d^{O(1)}H^\epsilon(1+(D^3E/(tF_0))^{1/3})\). Sum the first term over \(t\) and \(\beta\) to get \(d^{O(1)}H^{1/4+\epsilon}F_0/(DE)^2\). The second gives \(d^{O(1)}H^{1/6+\epsilon}F_0^{2/3}/(DE)\) by summing \(t^{-1/3}\). The polynomially many choices of \(J\) can be absorbed in the factor in \(d\). Substitution of \(F_0\ll d\sqrt H\) proves (3) and hence (2). For any fixed \(0<\epsilon<1\) the polynomial exponent can be chosen absolute by using the ordinary divisor bound with loss at most one when estimating its dependence on \(d\).

This gives a count for original triples with **only two coordinates constrained**. Uniformly if \(\operatorname{rad}(abc)\le c\) and some pair \(u,v\) of coordinates has \(\operatorname{sf}(uv)\le X^{o(1)}\), there are at most \(X^{1/2+o(1)}\) such primitive triples with \(X/2<c\le X\). The third coordinate's parity kernel is unrestricted. Use
\[
 (u-v)^2+4uv=(u+v)^2.
\]
If both are odd divide by four, otherwise leave the identity as written. The normalized output is primitive, has the form (2) with \(d=\operatorname{sf}(uv)\), and has height comparable to \(X^2\). One of \(u+v,|u-v|\) is the original third coordinate, so the new radical is \(O(X\operatorname{rad}(abc))=O(X^2)\). The possible parity and orientation choices give only boundedly many preimages. Summing (2) over the allowed coefficients proves the claim.
