# Can a single exceptional triple generate many more?

Fix a primitive positive seed \(a+b=c=H\), and write \(R=\operatorname{rad}(abc)\). One possible route from a counting bound to abc would turn every seed with a fixed power saving into sufficiently many further exceptions of polynomially bounded height. Multiplying all three coordinates by powers has two different limitations.

## All exponents at least three

Fix \(D>0\). Form triples by reducing
\[
 (a u^k,b v^k,c w^k),\qquad a u^k+b v^k=c w^k
\]
to lowest terms, where \(u,v,w\) are positive integers and \(k\ge3\) is allowed to vary. Among all the resulting triples of height at most \(H^D\), there are only \(O_{D,\epsilon}(H^\epsilon)\) distinct triples for every \(\epsilon>0\), uniformly in the seed. This bound even counts outputs of ordinary quality.

In fact the outputs at fixed \(k\) are **exactly** the primitive triples having the same three \(k\)-th-power-free parts as the seed. To prove this, let \(g\) be the common divisor removed. For any prime, the seed has at most one coordinate divisible by it, and the reduced output also has at most one. Among three coordinates there is one which is a unit in both. Reading that coordinate's valuation before and after division shows \(k\mid v_p(g)\). Thus \(g\) is a perfect \(k\)-th power and all three residue valuations are unchanged. Conversely, two triples with equal cores have coordinate ratios which are positive rational \(k\)-th powers. Clear their common denominator.

Make \((u,v,w)\) primitive. The raw common divisor \(g\) divides \(abc\): for every prime power dividing \(g\), some multiplier is prime to that prime, so its seed coefficient is divisible by the whole prime power. Consequently \(\max(u,v,w)^k\le H^{D+3}\). Unless all three are one, \(k=O_D(\log H)\). Given \(\epsilon\), all sufficiently large \(k\) combined give \(O(H^{\epsilon/2}\log H)\) possibilities by counting \((u,v)\), which determines \(w\).

For fixed \(k\) divisible by 3, replace the variables by their \(k/3\)-th powers. The uniform counting theorem for primitive solutions on diagonal cubic curves gives \(O_{D,\epsilon}(H^\epsilon)\). [Heath-Brown, Theorem 1.3](https://arxiv.org/html/2601.07817v1#S1)

Every other fixed \(k\ge3\) has a prime-power divisor \(m=\ell^s\ge4\). Replacing the variables by their \(k/m\)-th powers gives a rational point on the smooth plane curve \(aX^m+bY^m=cZ^m\). Its genus \((m-1)(m-2)/2\) is at least three. For fixed \(m\) its **total** number of rational points, without any height restriction, is at most \(C_m^{1+\omega(abc)}\).

Indeed, choose a fixed number field \(K\) containing \(\mu_m\) and the coordinates of the \(\ell\)-torsion of the Jacobian of \(X^m+Y^m=Z^m\). Over \(K\) the twist becomes trivial after adjoining \(m\)-th roots of \(a/c,b/c\), an extension with Galois group an \(\ell\)-group. Its action on the twisted Jacobian's \(\ell\)-torsion has a filtration with trivial one-dimensional factors over \(\mathbb F_\ell\). Let \(S\) contain the archimedean places and primes above \(mabc\). The curve has good reduction outside \(S\), so the Mordell–Weil group modulo \(\ell\) injects by Kummer theory into the first Galois cohomology unramified outside \(S\). For each trivial factor this cohomology group has dimension \(O_K(1+|S|)\), by the \(S\)-unit theorem and the class group of the fixed field. Successive long exact sequences give rank \(O_m(1+\omega(abc))\). The uniform Mordell–Lang bound now proves the claimed estimate. Since \(abc\le H^3\), its number of distinct primes is \(O(\log H/\log\log H)\). The finitely many small exponents and the large-exponent bound together prove the result. [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04)

## Square multipliers

At exponent two the conic generally supplies many points. For a positive rational \(s\), the chord of slope \(s\) through \((1,1)\) gives homogeneous coordinates
\[
 (b s^2-2bs-a,\ a-2as-bs^2,\ a+bs^2)
\]
on \(a u^2+b v^2=c w^2\). Take reduced slopes \(s=r/t\) with \(1\le r,t\le L\), and clear the factor \(t^2\) in the denominator. Discard zero coordinates and take absolute values. There are \(\gg L^2\) distinct normalized output triples as \(L\to\infty\), since a second point determines its chord and squaring has fibers of bounded size. Their heights are \(O(H^3L^4)\).

For **all** square-multiplier outputs, regardless of quality, put \(d_i\) equal to the three seed squarefree parts obtained by reducing exponents modulo two. The core identity above gives the single equation \(d_1 x^2+d_2 y^2=d_3 z^2\) in primitive variables. The diagonal matrix has determinant of absolute value \(d_1d_2d_3\), and its two-by-two minors have gcd one because the three cores are pairwise coprime. The primitive ternary quadratic box bound at side lengths \(\sqrt{X/d_i}\) gives
\[
 O_{D,\epsilon}\left(H^\epsilon\left(1+\sqrt{X/(d_1d_2d_3)}\right)\right),\qquad X=H^D .
\]
A core larger than \(X\) gives no outputs. This family from one seed is too small to exceed an \(X^{57/100}\) counting bound even if every output were exceptional. [Browning–Heath-Brown quadratic box bound, reproduced in Heath-Brown's proof of Lemma 3.1](https://arxiv.org/html/2601.07817v1#S3)

How many outputs can the numerical estimate \(\operatorname{rad}(\text{output})\le Ruvw\) alone certify to have radical at most their height? Put \(\Delta=H/R\). At any solution it certifies, \(Ruvw\le H w^2/g\), so \(uv\le\Delta w/g\). Also \(w\le\max(u,v)\) by the positive conic equation and \(a+b=c\). Thus \(\min(u,v)\le\Delta\). For each fixed smaller multiplier there are \(O_{D,\epsilon}(H^\epsilon)\) solutions up to output height \(H^D\). To see this with \(u\) fixed, take norms in \(\mathbb Q(\sqrt{bc})\):
\[
 (cw)^2-bc\,v^2=ac u^2 .
\]
Every principal ideal obtained divides the fixed ideal generated by \(ac u^2\). Its number of ideal divisors is \(O_\epsilon(H^\epsilon)\), uniformly in this quadratic field, by the ordinary divisor bound and the coordinate bound above. In each ideal class of generators, admissible generators differ by a unit. Their two real embeddings and inverses are polynomially bounded in \(H\); the logarithms of positive units have a uniform positive minimum spacing in real quadratic fields. This gives \(O_D(1+\log H)\) generators per ideal. If \(bc\) is square, factor the norm as two rational integers instead. Fixing \(v\) is identical with \(a\) and \(b\) interchanged.

The elementary size estimate therefore certifies at most \(O_{D,\epsilon}((1+\Delta)H^\epsilon)\) outputs. A seed with \(\Delta=H^{\delta+o(1)}\) for small \(\delta>0\) cannot contradict a count with exponent \(57/100\) this way for \(D\ge1\). Actual repeated prime factors or common support in the multipliers can improve the radical. Controlling those improvements is the part that the conic parametrization leaves open.

## Different exponents on the three sides

Write \(h_i\) for the seed coordinates and \(h'_i\) for a prospective primitive output. Allow separate exponents \(k_i\ge2\). The output is reachable if and only if, at every prime \(p\), the differences \(v_p(h'_i)-v_p(h_i)\) for each pair \(i,j\) coincide modulo \(\gcd(k_i,k_j)\). Indeed, the common scale \(g\) requires \(v_p(g)\equiv v_p(h_i)-v_p(h'_i)\pmod{k_i}\). The generalized Chinese remainder theorem is exactly the pairwise condition. Choose the least compatible value at least \(\max_i(0,v_p(h_i)-v_p(h'_i))\) and choose zero outside the joint support. All three ratios \(g h'_i/h_i\) are then positive integral powers of the desired orders.

In particular pairwise coprime exponents can reach **every** primitive triple from any seed. The scaling can absorb substantial height and radical. For example, using \((2,3,5)\) from \((1,1,2)\) to reach \((p,1,p+1)\) at an odd prime forces \(v_p(g)\ge15\).

If at least one pair of exponents has a common prime factor, there are at most \(X^{1/2+o(1)}\) reachable outputs with height and radical both at most \(X\), uniformly over seeds of height at most \(X\), even if the exponents vary. To prove this, put \(S=\{p:p\mid abc\}\), and
\[
 m_i=\operatorname{lcm}(\gcd(k_i,k_j),\gcd(k_i,k_l)).
\]
Outside \(S\), the \(i\)-th output has exponents divisible by \(m_i\), by applying the congruences above at its own prime divisors. Each \(S\)-supported factor below \(X\) costs only \(X^{o(1)}\) choices, since \(|S|\ll\log X/\log\log X\) and the sum of its exponents is \(O(\log X)\). Sort the \(m_i\). Each divides the lcm of the other two: at each prime, if the original three exponent valuations in increasing order are \(a,b,c\), the three resulting valuations are \(a,b,b\). Counting the two sides with the largest \(m_i\) bounds the exponent by the sum of their reciprocals. One can take the union over varying exponents uniformly by counting exponents up to \(\log_2 X\), plus one case for a trivial outside part. If a side has trivial outside part it has \(X^{o(1)}\) possible values regardless of its exponent.

The reciprocal sum is at most \(1/2\) except for \((1,2,2),(2,2,2),(1,3,3),(3,3,3)\) and \((1,1,1)\). The last is excluded by hypothesis. In the remaining cases fix the two \(S\)-parts at the equal exponents \(m=2\) or 3. In dyadic radical boxes with upper sizes \(R_1,R_2,R_3\), take the first side to be the other coordinate. If it is fixed, one has a norm equation \(A u^m\pm B v^m=N\ne0\) with the coefficients fixed. It has at most \(X^{o(1)}\) solutions with the given bounds. For \(m=2\) the quadratic norm argument above applies with either sign. For \(m=3\) take the norm of \(A u-\alpha v\) with \(\alpha^3=\mp A^2 B\); its norm is \(A^2N\). If this cubic is irreducible, count ideal divisors and unit multiples as above. All absolute values of a generator and their inverses are polynomially bounded in \(X\). The logarithmic vectors of distinct units modulo torsion have uniform positive spacing by Northcott in degree three, giving at most a power of \(\log X\) representatives. In the reducible case there is an integer linear factor dividing \(A^2 N\), and fixing it leaves at most two solutions by the remaining quadratic factor. The same divisor bound applies. A coordinate of radical at most \(R_i\) has \(R_iX^{o(1)}\) possible values. Therefore fixing the first side costs at most \(R_1X^{o(1)}\) in total. Counting the other two directly costs at most \(R_2R_3X^{o(1)}\). Their minimum is at most \(X^{1/2+o(1)}\) by the radical bound and primitivity.

Thus eliminating all *nonuniversal* power patterns as a source of too many exceptional triples still leaves exactly the pairwise coprime patterns. Constructing integral roots by the Chinese remainder theorem in those patterns gives no estimate for the output radical.
