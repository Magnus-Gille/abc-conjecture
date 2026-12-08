# A bound for a repeated cofactor of a Fermat number

Let \(N=2^a\) and \(2^N+1=p^i q^j\), with \(p,q\) distinct primes and \(i,j\ge1\). For all sufficiently large \(N\),
\[
 p\le {N^2\over16(\log N)^2}\qquad\Longrightarrow\qquad j=1 .
\]
Here \(N\) is the exponent of two, not the Fermat number. The proof uses the order of 2, a 2-adic logarithm estimate, an elementary simultaneous Padé construction, and the [squarefree-part bound](squarefree-parts-of-binary-neighbors.md).

Write \(L=\log2,\ E_0=a+1\). Both primes have order \(2N\) for the base 2, hence are 1 modulo \(2^{E_0}\). Also \(\gcd(i,j)=1\) since \(2^N+1\) is not a proper power for even \(N\): it is one above a square, and an odd proper power \(y^u\) would give an odd divisor greater than one of \(y^u-1=2^N\). With \(\alpha_1=p^{-1},\alpha_2=q\), their distinct prime supports give independence, and the 2-adic valuation of \(q^j-p^{-i}\) is \(N\). The normalized coefficient in Bugeaud's estimate is
\[
 b'={i\over\log q}+{j\over\log p}
   ={\log(2^N+1)\over\log p\log q}.
\]
Since \(b'E_0L\le N+1\), the maximum in Theorem 6 is \(6E_0L\) for large \(N\), with logarithmic height parameters \(\log p,\log q\). Thus
\[
 (\log p)(\log q)\ge {NE_0 L^2\over1299.6}.
\]
In particular \(j\le J\) for an absolute constant \(J\) under the displayed restriction on \(p\), since \(j\log q\le\log(2^N+1)\) and \(\log p\le2\log N\). This also gives the unconditional bound \(\log(pq)\gg\sqrt{N\log N}\) for any factorization into the two prime powers. [Bennett–Bugeaud–Mignotte, Theorem 6](https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf)

If \(j\) is even, \(i\) is odd and the squarefree part of \(2^N+1\) is \(p\). The plus-sign fundamental Pell trace in the linked proof has \(D=p\) and index one, hence \(N\log2<\sqrt p(\log(4p)+2)\). Under the restriction on \(p\) the right side is at most \((1/2+o(1))N\), a contradiction. We can now suppose \(3\le j\le J\).

Put \(x=p-1\), \(E=v_2(x)\ge E_0\). Reduce \(i\) modulo \(j\), writing \(p^i q^j=p^e Y^j\) with \(0<e<j,\ \gcd(e,j)=1\). In the following let all sizes and degrees use base-two logarithms. Set \(s=\log_2 x,\ t=\log_2 Y\). We have \(s=O(\log N)\), \(E\asymp\log N\), \(t\le N/j\), and
\[
 {s\over E}\le 2-c\,{\log\log N\over\log N}
\]
for a fixed \(c>0\) and all large \(N\). Let \(\alpha=-e/j\) and \(f_l(z)=(1+z)^{l\alpha}\) for \(0\le l<j\). The series at \(z=x\) converge 2-adically, since the coefficient of degree \(v\) has valuation at least \(-v(1+v_2(j))\). The unit \(\beta=f_1(x)\) obeys \(\beta^j=p^{-e}\), while \(p^e Y^j=2^N+1\). Therefore \(v_2(Y-\beta)=N\) for the odd \(j\) in question.

## Simultaneous approximation with integral coefficients

Choose nonnegative degrees \(d_l\) with \(M=\sum_l(d_l+1)=\lfloor N/E\rfloor\) and
\[
 d_l s+lt\le B_0=(1-\eta)N,\qquad
 \eta={c\over 4J}{\log\log N\over\log N}.
\]
These exist for all large \(N\). Each upper capacity \(\lfloor(B_0-lt)/s\rfloor\) is positive, and their sum is at least
\[
 {N\over s}\bigl((j+1)/2-j\eta\bigr)-j.
\]
For \(j\ge3\) this exceeds \(M\) by the bound on \(s/E\). Reduce degrees as necessary to reach exactly \(M-j\).

Construct \(j\) rows, each increasing its own degree by one. For each row let \(s_l'\) be the count of exponents in group \(l\), and form the \(M+1\) distinct rational nodes
\[
 \gamma=l\alpha+v,\qquad 0\le v<s_l',\quad 0\le l<j .
\]
Distinctness follows from \(\gcd(e,j)=1\). For each \(\gamma\) use the nonzero coefficient \(c_\gamma=1/\prod_{\gamma'\ne\gamma}(\gamma-\gamma')\). Interpolation gives \(\sum_\gamma c_\gamma {\gamma\choose b}=0\) for every \(b<M\), since the polynomial in \(\gamma\) has degree \(b\). Thus \(F(z)=\sum_\gamma c_\gamma(1+z)^\gamma\) vanishes to order at least \(M\). Grouping its terms gives \(F(z)=\sum_l P_l(z)f_l(z)\) with polynomials \(P_l\) of degree \(s_l'-1\).

One can make each row integral with the sum of absolute coefficients of each resulting \(P_l\) at most \(\exp(O_J(M))\). Here are the denominator details. Write \(a_\gamma=j\gamma\) and \(L_0=j(M+j)\), so the nonzero integral differences \(a_\gamma-a_{\gamma'}\) have magnitude at most \(L_0\). Multiply all \(c_\gamma\) by
\[
 K=\left(\prod_l s_l'!\right)\operatorname{lcm}(1,\ldots,L_0)^j.
\]
For a prime \(w\) put \(v_w(j)=u\). The denominator product in \(c_\gamma=j^M/\prod_{\gamma'\ne\gamma}(a_\gamma-a_{\gamma'})\) has valuation at most
\[
 Mu+\sum_l v_w(s_l'!)+j\lfloor\log_w L_0\rfloor .
\]
Indeed, within each group the differences form a progression with step \(j\), omitting zero if present. Count the first \(u\) powers trivially. Beyond those, a group with further divisibility has unit step after division by \(w^u\); the number of multiples of \(w^h\) is at most \(s_l'/w^h\) rounded down, plus one. On the real side, in any group of \(n_l\) nonzero differences the product of their absolute values is at least \(n_l!/2^{n_l}\), because at most two have any given magnitude. Here \(n_l=s_l'\) except for the group containing \(\gamma\), which loses one. Hence \(|Kc_\gamma|\le (M+1)(2j)^M\operatorname{lcm}(1,\ldots,L_0)^j=\exp(O_J(M))\), by the elementary Chebyshev bound for the least common multiple. Expanding the remaining powers \((1+z)^v\) preserves this exponential size estimate.

The determinant of the scaled row polynomials is a nonzero constant times \(z^M\). Its degree is at most \(\sum_l(d_l+1)=M\), with nonzero leading coefficient contributed only by the diagonal permutation. Replacing column zero by the row remainders preserves the determinant over formal series, since \(f_0=1\). Thus it vanishes to order \(M\) at zero.

Evaluate the polynomials at \(x\). Each integer \(A=\sum_l P_l(x)Y^l\) has
\[
 v_2(A)\ge \min\{N,M(E-1-v_2(j))\}=N-O_J(E+N/E)
\]
unless it is zero. Indeed the cleared remainder has its first \(M\) coefficients zero, and coefficient \(v\) has valuation at least \(-v(1+v_2(j))\), by integrality of the polynomial coefficients. Replacing \(\beta^l\) by \(Y^l\) costs a multiple of \(2^N\). Yet \(\log_2|A|\le B_0+O_J(M+s)\) for every nonzero row value. Since \(N\eta\gg N\log\log N/\log N\), this is smaller than its guaranteed valuation for all sufficiently large \(N\). All the rows would vanish on the nonzero vector \((1,Y,\ldots,Y^{j-1})\). The determinant at \(x\ne0\) forbids this, proving the claim.

## When this gives an abc bound

For any fixed \(c_1<1/52\), suppose also
\[
 p\le N\exp\!\left(c_1{\log N\over\log\log N}\right).
\]
Stewart's estimate for \(v_p(2^{2N}-1)\) gives \(i\log p=o(N)\). Indeed \(p>2N\), so \(v_p(2N)=0\) and \(p\exp(-\log p/(52\log\log p))\log p=o(N)\) in this range. Since \(j=1\) was proved above, \(\log\operatorname{rad}(2(2^N+1))=(1-o(1))N\log2\). This proves the abc estimate on this subfamily. On the wider near-quadratic range, exclusion of repeated \(q\) alone leaves the possible mass \(i\log p\) unresolved. [Stewart, Theorem 1.2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf)
