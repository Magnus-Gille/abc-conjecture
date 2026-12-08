# Three large prime powers and an effective height bound

Let \(a+b=c\) be positive and primitive. Put \(R=\operatorname{rad}(abc)\), \(h=\log c\), \(U=\log R\), and \(V=\log U\). Combining an estimate for a multiplicative group of rationals with Stewart's 2013 form of Yu's theorem gives, for every fixed \(0<\kappa<1/(21e^2)\) and all sufficiently large \(R\),
\[
h\le R^{1/3}\exp\!\left(-\kappa\frac{\log R}{\log\log R}\right).
\tag{1}
\]
Here \(e\) denotes the base of the natural logarithm. The familiar Stewart–Yu estimate is \(h\ll R^{1/3}(\log R)^3\). Both estimates permit \(h\) larger than every fixed multiple of \(\log R\). The proof below concerns the rational positive triple. [Stewart–Yu, Theorem 1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf)

## Locating the three primes

Suppose \(h\ge R^{1/3}\exp(-\kappa U/V)\) along a sequence with \(R\to\infty\). The published estimate gives \(\log h=O(U)\). Let \(K\ge2\) be a sufficiently large absolute constant and set \(J(q)=\max(1,K\log q)\). Uniformly in squarefree positive integers \(S\),
\[
\prod_{q\mid S}J(q)\ll_\epsilon S^\epsilon \quad(\epsilon>0).
\tag{2}
\]
Indeed \(J(q)\le q^\epsilon\) outside a finite set.

For a coordinate \(x\), form the signed ratio \(\xi\) of the other coordinates so that \(1-\xi\) equals \(x\) divided by one of those coordinates, up to sign. Its logarithmic height is at most \(h\). At each \(p\mid x\) the local depth is exactly \(v_p(x)\log p\). Use the distinct primes of the other two coordinates as generators, allowing the sign as torsion. The rational case of the local logarithm estimate gives
\[
v_p(x)\log p\ll \frac p{\log p}\log\max(e,ph)\prod_{q\mid abc/x}J(q).
\tag{3}
\]
The archimedean estimate applied to \(b/c\) and \(a/c\) bounds both \(\log(c/a)\) and \(\log(c/b)\) by \(O(\log(2+h)\prod_{q\mid R}J(q))\). Thus every coordinate has logarithm \(h-o(h)\). The isolated case \(a=b=1\) has bounded height. [Pastén, Theorem 2.1](https://arxiv.org/html/2312.03566#S2.SS1)

On each coordinate the total depth at primes \(p\le R^{1/4}\) is at most \(R^{1/4+o(1)}\), by (2), \(3\) and \(\omega(R)=O(U)\). This is \(o(h)\). Each coordinate has a prime exceeding \(R^{1/4}\), and there are at most three such primes in the whole radical. Denote these three by \(p_1,p_2,p_3\), one on each side. Each carries depth \((1-o(1))h\). Write \(T=R/(p_1p_2p_3)\). At \(p_i\), the ratio of logarithms in (3) is bounded. The other two large primes cost \(O(U^2)\). Multiplying \(3\) at the three primes gives
\[
h^3\ll \frac{R}{T}\,U^6\left(\prod_{q\mid T}J(q)\right)^2 .
\tag{4}
\]
Each extra prime is a generator at exactly two of the places. Applying (2) to \(T\), with a fixed small positive exponent, and using the lower bound assumed on \(h\), gives \(\log T=O_\kappa(U/V)\). Separately each \(p_i\ge hR^{-o(1)}\) by (3). Since their product is at most \(R\), we have \(\log p_i=(1/3+o(1))U\) for each \(i\).

## A local estimate with additional independent rational primes

Fix one of these three primes \(p\) and put \(u=\log p\), \(v=\log u\). Let \(r\) be the number of primes of the other two coordinates. The bound on \(T\) gives \(r=O_\kappa(U/V^2)=o(u/v)\). Here we used that the product of \(k\) distinct primes is at least \((k+1)!\). For all these \(r\) primes the product of their logarithmic heights is bounded by \(U^2\prod_{q\mid T}J(q)=\exp(o_\kappa(u/v))\). The little-oh follows from (2) with arbitrarily small fixed exponent and \(\log T=O_\kappa(u/v)\).

Form \(n=\lfloor u/(7e^2 v)\rfloor\) multiplicatively independent generators. Keep the \(r\) original primes and fill the other \(n-r\) slots with the smallest unused primes different from \(p\). Each added prime is at most the \((n+1)\)-st prime. By the prime number theorem its logarithmic height is at most \(v+O(\log v)\). Take the exponent vector of \(\xi^2\) on the original primes and zero on the added ones. This vector is nonzero, and its maximum absolute entry \(B\), enlarged to at least 2, has \(\log B=O(U)\). For \(p>2\), since \(\xi\equiv1\bmod p\), the local depth of \(\xi^2-1\) equals the depth of \(\xi-1\). All generators are \(p\)-adic units. The only excluded case \(\xi^2=1\) would force equality of two positive coordinates and is bounded.

Apply Lemma 3.1 of Stewart to this list over \(\mathbb Q\), where the local degree is one and the residue subgroup factor \(\delta\ge1\). The lemma allows integer exponents not all zero. Its maximum has terms \(p(n/u)^n/\delta\) and \(e^n u\). The auxiliary factor \(\max(\log B,(n+1)5.4n)\), the conversion from valuation to depth, and the factors polynomial in \(n\) have logarithms \(O(\log U)=o(u/v)\). The dependence exponential in \(n\) before the maximum is \((7e(p-1)/(p-2))^n\). [Stewart, Lemma 3.1, pp. 300–302](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf)

For the first term, after multiplication by all heights and these factors, the resulting depth is bounded by
\[
p\left[7e(1+o(1))\frac{n(v+O(\log v))}{u}\right]^n\exp(o(u/v))
=p\exp\!\left[-\left(\frac1{7e^2}+o(1)\right)\frac uv\right].
\]
We used the upper bound \((v+O(\log v))^n\) for the product of the added heights. For the second term the logarithm of the entire bound is \(O(n\log(2v))+o(u/v)=o(u)\), smaller than the preceding bound. This proves the displayed local gain at each of \(p_1,p_2,p_3\).

Multiplying and using \(\sum_i\log p_i=U-\log T=(1-o(1))U\) and \(\log\log p_i=(1+o(1))V\) gives
\[
3\log h\le U-\left(\frac1{7e^2}+o(1)\right)\frac UV.
\]
This contradicts the assumed lower bound on \(h\) whenever \(\kappa<1/(21e^2)\). All estimates can be made effective for fixed \(\kappa\) using the effective logarithm inequalities, elementary effective bounds for primes, and the finite exceptional product in (2). No claim of priority is made here.

## Keeping the endpoint constant

Put \(A=7e^2\). For every fixed \(\lambda<(1+\log(3A))/(3A)\), the same method gives, for all sufficiently large \(R\),
\[
 \log h\le \frac U3-\frac{U}{3A V}-\lambda\frac{U}{V^2}.
\]
To prove it, assume a contrary sequence. The location and tail bounds above still hold, as their derivation only needs \(h\ge \exp(U/3-O(U/V))\). Fix \(p=p_i\), \(u=\log p\), \(v=\log u\), \(n=\lfloor u/(Av)\rfloor\). Keep the original generator heights in a factor \(B_i=\prod_{q\mid abc/x_i}J(q)\) instead of immediately bounding its logarithm by a little-oh. The extra generators belong to the first \(n+1\) rational primes, so their height product is at most a constant times \(\prod_{j\le n+1}\log p_j\). Only \(p_1=2\) among the primes in this product has \(\log p_j<1\), where here \(p_j\) denotes the \(j\)-th rational prime.

The prime number theorem gives \(\log p_n=v-\log A+o(1)\). More precisely,
\[
 \sum_{j\le n+1}\log\log p_j
 = n\log v-(1+\log A+o(1))\,n/v.
\]
For \(j\ge n/(\log n)^3\), use \(\log p_j=\log j+\log\log j+o(1)\) uniformly to write \(\log p_j=v-\log A+\log(j/n)+o(1)\). In the Taylor expansion of its logarithm the mean of \(\log(j/n)\) tends to \(-1\) and its second moment is bounded, by comparison with the integrals on \((0,1]\). The omitted range costs \(O(n\log v/(\log n)^3)=o(n/v)\) even if one bounds each term individually. Endpoints and rounding cost \(O(\log v)\).

Use \(\delta\ge1\) in Stewart's local bound. The first arm with this upper replacement exceeds the second for large \(u\), since \(u+n\log(n/u)=(1-o(1))u\). All polynomial prefactors have logarithm \(O(\log U)\). The logarithm of the depth on side \(i\) is therefore bounded by
\[
 u-\frac{u}{Av}-\frac{1+\log A+o(1)}{A}\frac{u}{v^2}
       +\log B_i+O(\log U).
\]
Here \(n\log(7e n/u)+n\log v=-n+O(1)\). The depths on these three primes are \((1-o(1))h\). Write \(u_i=\log p_i,\ v_i=\log u_i\) for the three dominant primes again. Since \(u_i/U\to 1/3\) and \(\sum_i u_i=U-\log T\),
\[
 \sum_i u_i/v_i=(U-\log T)/V+
       (\log3+o(1))U/V^2,\qquad
 \sum_i u_i/v_i^2=(1+o(1))U/V^2.
\]
The three \(\log B_i\) sum to at most \(O(\log U)+2\sum_{q\mid T}\log J(q)\). By (2) the latter sum is at most \(\tfrac12\log T+O(1)\). Hence the negative \(-\log T\) from the sum of the \(u_i\) absorbs this cost and the \(+\log T/(AV)\) term. The resulting upper bound for \(3\log h\) contradicts the assumed lower bound for the indicated \(\lambda\).

The technique of adding small primes as independent generators is due to Stewart. Yu describes its origin in joint work on abc and the negative local correction it gives. Its use above combines that local estimate with the restriction on the other primes in a putative large-height triple. [Yu, *p-adic logarithmic forms and a problem of Erdős*, pp. 316–317](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf)
