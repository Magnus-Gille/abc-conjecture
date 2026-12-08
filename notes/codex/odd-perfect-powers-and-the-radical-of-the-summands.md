# The exponent of an odd perfect power in terms of the summands

Let \(a,b\) be positive coprime integers and \(a+b=z^e\) for **any odd integer** \(z>1\) and positive integer \(e\). Put \(U=\operatorname{rad}(ab)\). There is an absolute constant such that
\[
 e\ll \sqrt U\log(2U).
\]
The estimate applies to the entire exponent, including its powers of two and three. In particular it forces \(U\gg e^2/(\log(2e))^2\). Its right side is independent of the size, number of prime divisors, and factorization of the base \(z\). It gives a restriction on the exponent of a power in a triple. The abc inequality additionally requires control of the base itself relative to the radical.

Write \(a=Ax^2,b=By^2\) with \(A,B\) squarefree, let \(D=AB\), \(K=\mathbb Q(\sqrt{-D})\), and let
\[
 \alpha=x\sqrt A+y\sqrt{-B},\qquad \xi=\alpha/\bar\alpha\in K.
\]
Thus \(\alpha\bar\alpha=z^e\) and \(\alpha^2=z^e\xi\). All primes of \(z\) are odd and avoid \(ABxy\). In \(\mathbb Q(\sqrt A,\sqrt{-B})\) they are unramified, and no prime above one of them divides both \(\alpha,\bar\alpha\), since their sum is a unit there. In \(K\) the valuations of \(\xi\) above each \(q\mid z\) are therefore \(\pm e v_q(z)\). Conjugation interchanges their signs, forcing each \(q\) to split. Let \(\mathfrak P\) be the product of the positively oriented primes with multiplicities \(v_q(z)\), so \(\mathfrak P\bar{\mathfrak P}=(z)\) and the two factors are coprime. Put \(J=\mathfrak P/\bar{\mathfrak P}\). Then \((\xi)=J^e\).

Let \(d\) be the order of \([J]\) in the ideal class group and put \(N=e/d\). Take a generator \(\gamma\) of \(J^d\). Its norm is 1 since the ideal has norm one and the field is imaginary. Write \(\xi=\epsilon\gamma^N\) with \(\epsilon\) a unit of \(K\). Then \(\mu=z^d\gamma\in O_K\) has ideal \(\mathfrak P^{2d}\), relatively prime to its conjugate, and
\[
 \mu^N=\epsilon^{-1}\alpha^2 .
\]
The element \(\mu\) and its conjugate form a Lucas pair. Their trace is a nonzero rational integer coprime to their norm, since the two ideals over the primes dividing that norm are disjoint. Their ratio has nonzero ideal valuations, so is not torsion.

We use the primitive-divisor theorem for Lucas and Lehmer pairs. For index \(m>30\) it gives a rational prime dividing the term while avoiding the discriminant factor and earlier terms. For a Lucas quotient of conjugates the residue order of their ratio is exactly \(m\). For an odd index of a Lehmer pair the same follows because every divisor of \(m\) is odd and the linear denominator is a unit at a primitive prime. If the ratio is a norm-one element of \(K\), its residue order divides \(r-1\) at a split prime, \(r+1\) at an inert prime, and 2 at a ramified prime. In particular these witnesses are odd and avoid \(D\). [Bilu, Hanrot and Voutier, §1 and Theorem 1.4](https://oskar-bordeaux.fr/handle/20.500.12278/166397)

## Units equal to a sign

First suppose \(D\ne1,3\), so \(\epsilon=\pm1\). If \(N\) is odd and exceeds 30, absorb the sign into \(\gamma\), giving \(\xi=\gamma^N\). Put \(\lambda=\alpha(z^d\gamma)^{(1-N)/2}\). Then \(\lambda^N=\alpha\), so \(\lambda\) is integral. Also \(\lambda\in\sqrt A K\), so the squares of its real and imaginary traces \((\lambda\pm\bar\lambda)^2\) are rational integers. They are nonzero and coprime to \(z\), by disjointness over its primes, and \(\lambda\bar\lambda=z^d\). The two pairs \((\lambda,\bar\lambda)\) and \((\lambda,-\bar\lambda)\) are Lehmer pairs. Their quotients are norm-one elements in \(K\). At index \(N\) their primitive primes divide \(\alpha-\bar\alpha=2y\sqrt{-B}\) and \(\alpha+\bar\alpha=2x\sqrt A\), respectively. Thus two distinct primes \(r,t\) occur, one to positive even valuation in each summand, and each is at least \(N-1\).

If \(N\) is even and \(N>60\), take primitive primes of the Lucas pair \((\mu,\bar\mu)\) at indices \(N/2\) and \(N\). Their respective exact orders \(N/2,N\) distinguish the primes, since orders at conjugate places of the same rational prime are equal. Both divide
\[
 \mu^N-\bar\mu^N=\pm(\alpha^2-\bar\alpha^2)=\pm4xy\sqrt{-D}.
\]
In fact they occur on opposite summands. At the first prime, \(\mu^{N/2}-\bar\mu^{N/2}\) vanishes, and at the second, \(\mu^{N/2}+\bar\mu^{N/2}\) vanishes. Since \(\mu^{N/2}=\pm\alpha\) or \(\pm\mathrm i\alpha\), these two expressions are the sum and difference of \(\alpha,\bar\alpha\) up to signs and a Gaussian unit. The primes avoid \(2D\), so one divides \(x\), the other \(y\). Their sizes are at least \(N/2-1\) and \(N-1\). This argument also shows that if \(N\) is even then one of \(a,b\) is a square. Indeed \(\mu^{N/2}\in K\), whose elements have rational real parts. Applying this to \(\pm\alpha\) or \(\pm\mathrm i\alpha\) gives \(A=1\) or \(B=1\).

We have therefore proved either \(N\le60\) or \(N\ll\sqrt{rt}\), where \(r\mid a,t\mid b\) and \(rt\) is coprime to \(D\). The imaginary quadratic class-number bound gives \(d\le h_K\ll\sqrt D\log(2D)\), using \(|\operatorname{disc}K|\le4D\). The bound follows from the analytic class-number formula and \(L(1,\chi)\ll\log(2|\operatorname{disc}K|)\), the latter by summing to the character conductor and bounding the tail by partial summation and periodicity. As \(Drt\mid U\) in the large-index case, multiplication gives the claimed estimate. In particular when one summand has no odd prime of positive even valuation, \(e\le60h_K\) here. [Quadratic-field class number bound in the trace argument](two-repeated-primes-and-a-trace-form.md)

## The two fields with extra units

If \(D=1\) then \(\alpha=x+\mathrm i y\). Gaussian unique factorization gives \(\alpha=\epsilon'\pi^e\) with \(N(\pi)=z\) and coprime conjugate ideals. The Gaussian unit can change signs and exchange the real and imaginary coordinates. If \(D=3\), exchange the summands to take \(\alpha=x+y\sqrt{-3}\) with \(a=x^2,b=3y^2\). In the Eisenstein integers the same factorization holds by unique factorization. Since \(z\) is odd, \(x,y\) have opposite parity and \(\alpha\equiv1\bmod 2O_K\). Multiplying \(\pi\) by a unit makes \(\pi\equiv1\bmod 2O_K\), because the six units map onto \(\mathbb F_4^\times\). Now \(\epsilon'\equiv1\bmod 2O_K\) forces \(\epsilon'=\pm1\).

In both fields \((\pi,\bar\pi)\) is a Lucas pair with coprime trace and norm by the same ideal argument. For \(e>30\), the primitive primes at indices \(e,2e\) respectively divide \(\pi^e-\bar\pi^e\) and \(\pi^e+\bar\pi^e\). They have orders \(e,2e\) and avoid \(2D\). The two factors are, up to units, twice the real and imaginary components of \(\alpha\), so once more the primes occur on opposite summands and \(e\ll\sqrt{rt}\le\sqrt U\). The case \(e\le30\) is bounded outright.

For an explicit constant, the imaginary quadratic Minkowski bound gives one integral ideal per class with norm at most \(M=(2/\pi)\sqrt{|\operatorname{disc}K|}\). There are at most \(\tau(n)\) ideals of norm \(n\), by the split, inert and ramified prime factorizations. Hence \(h_K\le M(1+\log M)\le2\sqrt D\log(2U)\) for \(U\ge2\). In the large-index cases \(N\le2\min(r+1,t+1)\le(8/3)\sqrt{rt}\), and in the others \(N\le60\). The two principal fields obey the same final bound. Thus \(e\le120\sqrt U\log(2U)\) works with natural logarithms.

For an even base, the prime above 2 can divide both conjugate factors. For example, if \(a,b\) are odd and \(8\mid a+b\), then \(-D\equiv1\bmod 8\) and 2 splits in \(K\). The two valuations of \(Ax+y\sqrt{-D}\) above 2 are 1 and \(v_2(a+b)-1\). Both are positive because the residues of the two terms are equal, their sum is the norm valuation \(v_2(a+b)\), and their minimum is one by the difference with the conjugate. After dividing by 2 the remaining valuation is \(ev_2(z)-2\). The ideal-power calculation above uses the odd-base hypothesis. No claim of priority is made for the bound.

## A quarter-power height bound for a mixed-parity family

Suppose the odd prime divisors of \(a\) all have even valuation, and those of \(b\) all have odd valuation. Allow either coordinate to be even, with arbitrary valuation at 2. Put \(R=\operatorname{rad}(abz)\) and \(h=\log(a+b)\). Then uniformly
\[
 e h\le R^{1/2+o(1)},\qquad
 h\le R^{1/4+o(1)}(\log z)^{1/2}.
\]
In particular \(h\le R^{1/4+o(1)}\) if the odd base \(z\) is squarefree, including a moving prime base. No restriction is imposed on the number of prime factors in the three coordinates.

Indeed the lack of an odd prime of positive even valuation in \(b\) excludes the two large-index witnesses. Thus \(e\ll\sqrt D\log(2D)\) in all fields by the proof above. Also \(D\mid2\operatorname{rad}(b)\). The local rational logarithm estimates, summed over a coordinate \(x\) and combined with its archimedean depth, give \(h\le P^+(x)R^{o(1)}\) for each \(x\in\{a,b,c\}\), with \(P^+(1)=1\). This follows from the product bound and depth formula in the linked height note, using \(\log h=O(\log R)\) by Stewart–Yu. Apply it to \(a,c\). Now \(D P^+(a)P^+(c)\le2R\), by coprimality and the parity pattern. Multiplying the two local bounds by \(e^2\ll D\log^2(2D)\) gives \(e^2h^2\le R^{1+o(1)}\). The displayed conclusions follow from \(h=e\log z\). For instance this applies to \(2^u p^i+q^j=r^k\) with odd distinct primes and exactly one of \(i,j\) even, after exchanging the summands if necessary. [Height note, estimates (2)–(3)](three-prime-powers-and-the-abc-height.md) · [Pastén, Theorem 2.1](https://arxiv.org/html/2312.03566#S2.SS1)
