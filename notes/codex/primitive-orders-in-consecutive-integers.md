# Which neighbor carries a Pell prime?

For \(b\ge2\), let \(D\) be the squarefree part of \(b(b+1)=Da^2\), retaining primes of odd valuation. Let \(\epsilon=X+Y\sqrt D\) be the fundamental positive norm-one unit in \(\mathbb Z[\sqrt D]\), and write
\[
 2b+1+2a\sqrt D=\epsilon^n.
\]
Here \(D>1\), since \(b(b+1)\) lies strictly between consecutive squares. For every \(m\mid 2n\) with \(m\ge5,\ m\ne6\), there is an odd prime \(q_m\nmid D\) for which the reduction of \(\epsilon\) has exact order \(m\). It divides \(b\) if \(m\mid n\), and \(b+1\) otherwise. The witnesses for different orders are distinct. In particular
\[
 \operatorname{rad}(b(b+1))\ge D\prod_{\substack{m\mid 2n\\m\ge5,\ m\ne6}}(m-1).
\]
The classical Størmer–Lehmer algorithm uses a common set of smooth primes for both neighbors. Here the exact order puts the prime on a specified side. [Lehmer, *On a problem of Størmer*](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-8/issue-1/On-a-problem-of-St%C3%B8rmer/10.1215/ijm/1256067456.full) · [Stewart, Lemma 1](https://arxiv.org/pdf/1008.1274)

Take \(\alpha=\sqrt\epsilon,\ \beta=\alpha^{-1}\). Then \((\alpha+\beta)^2=2(X+1)\), \(\alpha\beta=1\), and \((\alpha^n\mp\beta^n)^2=4b,4(b+1)\), respectively. Every factor in the product defining the homogeneous cyclotomic value \(\Phi_m(\alpha,\beta)\) has absolute value strictly larger than \(\alpha-\beta=\sqrt{2(X-1)}\ge\sqrt2\). Hence that positive integer exceeds \(2^{\varphi(m)/2}\). For \(m>4\) other than 6 and 12, Stewart's lemma bounds the part of this cyclotomic value coming from primes dividing \(m\) by its largest prime factor \(P^+(m)\). If \(P^+(m)\ge7\), the lower bound exceeds \(P^+(m)\) since \(\varphi(m)\ge P^+(m)-1\). If \(P^+(m)\le3\) then \(\varphi(m)\ge4\) in the stated range. For \(P^+(m)=5\) the only remaining cases are \(m=5,10\), where the values \(4X^2\pm2X-1\) exceed 5. For \(m=12\) the value is \(4X^2-3>3\), odd and divisible by 3 to order at most one. Thus there is always a prime \(q\nmid m\) dividing the cyclotomic value.

At any prime of the splitting field over \(q\), \(\alpha/\beta=\epsilon\) is a primitive \(m\)-th root in the residue field, since \(q\nmid m\). Primes dividing \(2DY\) give \(\epsilon\equiv\pm1\) at odd places or order at most two at 2 (reduce its trace polynomial there). Hence \(q\nmid2DY\). Its order divides \(q-(D/q)\) by the norm-one property in the split or inert residue algebra. This proves \(q\ge m-1\). If \(m\mid 2n\) but \(m\nmid n\), the \(n\)-th power is \(-1\); when \(m\mid n\) it is 1. Comparing its trace with \(2(2b+1)\) gives the assigned side.

Consequently, writing \(P^-_*=P^+(b)\) and \(P^+_*=P^+(b+1)\), we have
\[
 n\le\min\{\max(6,P^-_*+1),\ \max(3,(P^+_*+1)/2)\}.
\]
This upper bound on \(n\) may be multiplied by \(O(2^{-\omega(D)}\sqrt D\log(2D))\) to bound \(\log b\). Indeed \(\log b<n\log\epsilon\). For the quadratic field the class number formula gives \(h_K R_K\ll\sqrt D\log(2D)\), using \(L(1,\chi)\ll\log(2D)\). Gauss genus theory gives \(h_K\ge 2^{\omega(D)-2}\), since the narrow and ordinary class numbers differ by a factor at most two. A fundamental field unit raised to its sixth power lies in the norm-one units of the order \(\mathbb Z[\sqrt D]\): in the index-two case the group of units of the maximal order modulo 2 has order one or three, and squaring makes the norm positive. Thus \(\log\epsilon\le 6R_K\). For instance, if \(D\le(\log b)^{2-\delta}\) for fixed \(\delta>0\), **each** side contains a prime \(\gg_\delta(\log b)^{\delta/2}/\log\log b\). [Genus formula recalled by Koymans and Pagano](https://arxiv.org/pdf/2009.08399)

If every valuation in \(b(b+1)\) is odd, then \(n=1\). For even \(n\), \(b+1\) is the square of the real coefficient of \(\epsilon^{n/2}\). For odd \(n\ge5\) a witness outside \(D\) occurs to even valuation. At \(n=3\), \(X\) is odd and the two neighbors are \(((X-1)/2)(2X+1)^2\) and \(((X+1)/2)(2X-1)^2\). An odd prime dividing either square base and its accompanying factor must divide 3. The coprime integers \(2X\pm1>1\) cannot both be powers of three. The order-six exception is genuine: \(242=2\cdot11^2,\ 243=3^5\) have \(D=6\), \(\epsilon=5+2\sqrt6\) and \(n=3\); no prime divisor of either neighbor has order six.

An exact check of all \(1\le b\le50000\) found 23,623 pairs with all prime valuations odd, all of index one. The only pairs in that range with \(6\mid 2n\) and no order-six witness began at 242 and 675. Nine additional examples covered indices 12 through 30. These order and radical inequalities give no positive fixed power of \(b\) for its radical in general.
