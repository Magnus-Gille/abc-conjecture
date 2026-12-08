# Square classes in a prime fifth-power window

Fix coprime positive squarefree \(A,B\) with \(D=AB>1\). Let \(P\ge2\). The number of primitive hits
\[
 P\le p\le 2P,\quad c=Av^2=p^5+Bw^2,\quad
 0<Bw^2\le p^3,\quad p\text{ an odd prime},\quad v,w>0
\]
is at most \(5|\operatorname{Cl}(\mathbb Q(\sqrt D))[5]|\). Here primitive means \(\gcd(p,c)=1\). The bound is independent of the sizes of the fundamental unit, the ideal representatives and \(P\).

Put \(K=\mathbb Q(\sqrt D)\). The positive conjugates of \(\gamma=Av+w\sqrt D\) have product \(Ap^5\). The prime \(p\nmid 2ABvw\). It cannot divide both conjugates at a prime ideal, by their sum and difference. Hence it splits, and in integral ideals
\[
 (\gamma)=\mathfrak a\mathfrak p^5,\qquad N\mathfrak p=p.
\]
Every prime \(q\mid A\) ramifies in \(K\), and its exponent in the norm is one. Thus \(\mathfrak a\) is uniquely specified by \(A\), the product of the ramified primes over \(q\mid A\). The possible classes of \(\mathfrak p\) form either the empty set or a coset of the kernel of multiplication by five in \(\operatorname{Cl}(K)\).

For each such class fix an integral ideal \(I\) representing its inverse. Write \((z)=I\mathfrak p\). The quotient \(\gamma/z^5\) generates the fixed fractional ideal \(\mathfrak a I^{-5}\). The unit group modulo fifth powers has size five. After rescaling \(z\) by a unit, we get \(\gamma=\rho z^5\) with one of five fixed values of \(\rho\). In each branch \(z\in I\), \(|N(z)|=N(I)p\), and the signs of its two real embeddings are fixed.

We show that a branch contains at most one hit in the dyad. Write a prime for conjugation of elements of \(K\), and set \(s=\sqrt{Bw^2/c}\). Then \(0<s\le1/p\) and \(\log(\gamma/\gamma')=2\operatorname{artanh}(s)\). For two hits in one branch,
\[
 |z_1 z'_2-z'_1 z_2|
 \le 4P N(I)\sinh\big(\tfrac15\operatorname{artanh}(1/P)\big)
 <\sqrt5\,N(I).
\]
Indeed the two logarithms lie in the same positive interval, and their difference divided by five is the difference of \(\log|z_i/z'_i|\). The bound follows by taking half that difference in the hyperbolic sine and using \(2\sqrt{|N(z_1z_2)|}\le4PN(I)\). For the strict inequality use \(\operatorname{artanh}(1/P)\le4/(3P)\) and \(\sinh u\le2u\) here. A nonzero determinant in the two real embeddings of \(I\) is at least \(N(I)\sqrt{\Delta_K}\ge\sqrt5\,N(I)\). Hence \(z_1/z_2\in\mathbb Q\). Its norm is \(p_1/p_2\), a rational square, so \(p_1=p_2\). The proportionality factor is then one by the signs. This proves the count.

Summing over \(AB\le X\), the number of hits in one dyad is \(O_\epsilon(X^{19/14+\epsilon})\). Each squarefree \(D\) yields at most \(2^{\omega(D)}\ll_\epsilon X^\epsilon\) ordered splittings and field discriminant at most \(4D\). Apply the quadratic-field first-moment bound for 5-torsion. For \(D=1\), the two squares give \((v-w)(v+w)=p^5\). At odd \(p\), primitivity forces \(v-w=1\); then \(w=(p^5-1)/2\) violates the window. At \(p=2\) only finitely many small integers need checking in any case. [Frei–Widmer, Theorem 1.1](https://arxiv.org/html/1810.04732)

For fixed \(A,B\), the [height inequality for the spherical signature](abc-for-fixed-valuation-layers.md) also gives finiteness in the thinner windows \(Bw^2\le p^{3-\epsilon}\). In the ideal model this follows directly. Both embeddings of \(z\) have absolute value comparable to \(\sqrt p\). In an integral basis their coordinates \(x,y\) have common divisor bounded in terms of \(I\), since its square divides \(N(I)p\). The difference \(\rho z^5-\rho' z'^5\) is a binary quintic with distinct projective roots: over the splitting field it is the difference of fifth powers of independent linear forms with nonzero coefficients. The bound on \(w\) approximates a fixed real projective root at distance \(O(H^{-2-\epsilon})\), where \(H\asymp\sqrt p\) is the height of \((x:y)\). Roth gives finiteness. A rational target already has separation \(\gg 1/H\) unless equality holds, which would give \(w=0\).

For an explicit example \(p=3,A=1,B=13,v=16,w=1\) gives \(3^5+13=16^2\). With \(\omega=(1+\sqrt{13})/2\) one has \((\omega-2)\omega^5=16+\sqrt{13}\). This illustrates the unit factor in the ideal decomposition.
