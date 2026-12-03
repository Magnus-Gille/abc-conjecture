# A real quadratic identity for every primitive twice-square-product seed

For coprime integers \(a,b\) with \(a\) odd, set \(B=a^2+2b^2\), \(N_\sigma=B+4\sigma ab\), \(u=\sqrt2\), \(\varepsilon=1+u\), \(\alpha=a+(2\sigma+u)b\), and \(T=\alpha/(\varepsilon^\sigma\bar\alpha)\). Here \(N_\sigma\) retains its sign and \(\alpha\bar\alpha=N_\sigma\). Direct expansion in \(\mathbb Z[u]\) gives
\[
  \alpha^2-u\varepsilon^\sigma\alpha\bar\alpha+
       \varepsilon^{2\sigma}\bar\alpha^2
  =(2+\sigma u)B=u\varepsilon^\sigma B .
\]
Therefore
\[
 T+T^{-1}-u=uB/N_\sigma,\qquad
 T^4+1=2T^2(B/N_\sigma)(2+B/N_\sigma).
\]
For every odd \(p\mid B\), coprimality gives \(p\nmid ab N_\sigma\). At every prime ideal \(P\mid p\) of the real quadratic field, \(T,\alpha,\bar\alpha\) are units, and \(p\) is unramified. The second identity gives \(v_P(T^4+1)=v_p(B)\). Since \(T^4-1\equiv-2\bmod P\), also \(v_P(T^8-1)=v_p(B)\). This proves the exact local input for both factors entirely in \(\mathbb Q(\sqrt2)\), simultaneously at all \(p\mid B\).

For every primitive seed with \(a_0b_0\) equal to twice a square, one may write \(\{a_0,b_0\}=\{x^2,2y^2\}\) with \(x\) odd and \(\gcd(x,y)=1\). Put \(\lambda=x+y\sqrt{-2}\), \(c_0=x^2+2y^2\), and \(m=2^{j-1}\), \(j\ge1\). Since \(|d_0|=|\operatorname{Re}\lambda^2|\), doubling the real part via the norm gives \(E_j=|\operatorname{Re}((\lambda^m)^4)|\). Write \(\lambda^m=a+b\sqrt{-2}\), so \(B=c_0^m\). The coefficients \(a,b\) are coprime: if an odd \(p\) killed both, then the image of \(\lambda^m\) in \(\mathbb F_p[s]/(s^2+2)\) would be zero. This algebra is reduced, so \(\lambda=0\) there, contradicting \(\gcd(x,y)=1\). Also \(a\) stays odd. The two integers \(|N_+|,|N_-|\) are coprime as their gcd divides \(2B\) and \(8ab\). Their product is \(E_j\). For any prime divisor \(p\) of either factor, \((\lambda/\bar\lambda)^{4m}=-1\bmod p\) in the split or inert norm-one group, so \(8m\mid p-(-2/p)\).

Take \(M=|N_\sigma|\). Follow the balanced multiplicity grouping in the main note, with \(r_t=\prod_{v_p(M)=t}p\) and \(k\) distinct valuations. Then
\[
 T^8=\varepsilon^{16h-8\sigma}\prod_t \xi_t^{8t}.
\]
As \(|\alpha|,|\bar\alpha|\le3\sqrt B\) and \(M\le\varepsilon B\), \(|h|\le3\log B\), \(t\le2\log B\), and all exponents are at most \(56\log B\) for \(B\ge3\). Summing Bérczes–Evertse–Győry Proposition 3.10 over the prime divisors of \(B\) as in (9) gives
\[
 \log B\ \le\ 12(32e)^{3k+8}\Delta(c_0)
       \log(56\log B)\prod_t\log r_t ,
 \qquad
 \Delta(c_0)=\sum_{p\mid c_0}\frac{p^{f_p}}{f_p^2\log p},
\]
where \(f_p\) is the residue degree in \(\mathbb Q(\sqrt2)\). The extra three powers of \(32e\) handle \(M=1\) by padding with a base 1. This bound applies separately to both atoms and is explicit. With \(X=\log\log B\), \(y=\log(8m-1)\) and \(C=(32e)^3\), each factor satisfies
\[
 \log\operatorname{rad}M\ \ge\
 \frac{y}{\log(Cy)}
 \left[X-\log\bigl(12(32e)^8\Delta(c_0)(\log56+X)\bigr)\right].
\]
In particular \(\log\operatorname{rad}E_j\ge(2(\log2)^2-o(1))j^2/\log j\) jointly over this family whenever \(P^+(c_0)=\exp(o(j))\), since \(X\ge(j-1)\log2+O(1)\) and \(\Delta(c_0)\ll P^+(c_0)^3\). No further restriction on the exponents in \(c_0\) is needed. The grouping, discarding small multiplicities, or nearest-multiple argument each applies before adding the two factors, with explicit height costs as above. For the special seed \((1,8,9)\), the shorter representation \(\lambda=1+\sqrt{-2}\), \(m=2^j\), gives the sharper order shift and explicit specialized constants in the main note. [Published logarithmic bound, Proposition 3.10](https://arxiv.org/pdf/1301.7168#page=12)
