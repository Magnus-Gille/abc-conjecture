# A hybrid bound for the largest prime factor of an abc triple

Let \(a\le b\) and \(a+b=c\) be positive and primitive. Put \(P=P^+(abc)\), \(R=\operatorname{rad}(abc)\), \(q=\min(P^+(a),P^+(b),P^+(c))\), with \(P^+(1)=1\). Write \(U=\log\log c\), \(M=\log(3R)\), and \(Z=\log\log(3P)\). There is an absolute constant such that, for all sufficiently large \(c\),
\[
 U\ll\sqrt{MZ}+\log(3q),\qquad
 P\gg \frac{(\log\log c)^2}{\log\log\log\log c}. \tag{1}
\]
The first estimate holds with the last summand omitted when \(a\le\sqrt c\). This applies Pastén's 2026 choice of a cutoff for the high exponents to the two places used in his 2024 proof for general abc triples. His 2024 Corollary 1.5 has \(\log\log\log c\) in the denominator of the prime bound. His 2026 theorem gives the four-log denominator for \(n^2+1\). [Pastén, Theorems 2.1 and 2.5 and Corollary 1.5](https://arxiv.org/pdf/2312.03566) · [Pastén, 2026, §2](https://arxiv.org/html/2609.01327v1)

## Separating the high exponents

In the following \(\xi\) is a signed quotient of two coordinates of the triple, with \(\xi\ne1\) and logarithmic height at most \(\log c\). Thus \(\xi=\pm\prod p^{s_p}\), with \(|s_p|=v_p(abc)\) at its support. For \(B=\exp(\sqrt{MZ})\) put all factors with \(|s_p|\le B\) in a single rational generator \(g\). Its logarithmic height is at most \(B M\). Use the prime \(p\) as an individual generator for each remaining factor. The product-of-valuations bound in Theorem 2.5 gives
\[
 j=\#\{p:|s_p|>B\}\ll M/\log B.
\]
The sign is torsion and causes no additional height. In Theorem 2.1 the contribution from the generators and the rank is bounded by
\[
 K^{j+1}\max(1,h(g))\prod_{|s_p|>B}\max(1,\log p)
 \le B M (K'\log(3P))^{j+1}
 \le \exp(C\sqrt{MZ})
\]
for absolute constants. Indeed \(Z\ll M\), \(\log M\ll\sqrt{MZ}\), and \(j Z\ll\sqrt{MZ}\). Omitting an empty or torsion generator is harmless.

If \(a\le\sqrt c\), take \(\xi=b/c\). Then \(-\log|1-\xi|\ge(\log c)/2\). The archimedean form of Theorem 2.1 bounds the same expression by \(O(1+U)\exp(C\sqrt{MZ})\). Taking logs and absorbing \(\log(1+U)\) gives the claim.

Otherwise each coordinate has absolute value at least \(\sqrt c\). Write the three signed coordinates as \(x+y+z=0\), with \(P^+(|x|)=q\). Some \(p\mid x\) has \(v_p(x)\log p\ge (\log c)/(2\omega(|x|))\). Set \(\xi=-y/z\). The local depth \(-\log|1-\xi|_p\) equals \(v_p(x)\log p\). The nonarchimedean form of the same theorem bounds it by
\[
 O\!\left(\frac{p}{\log p}\log\max(e,p\log c)\right)\exp(C\sqrt{MZ}).
\]
After logarithms, the terms from \(\omega(|x|)\) and \(\log\max(e,p\log c)\) cost \(O(\log(2M)+\log(1+U)+Z)\). Absorbing these as above gives the first inequality in (1).

For the second, Chebyshev's bound gives \(M\ll P\), while \(\log(3q)\ll\sqrt{PZ}\). Thus \(U^2\ll P\log\log(3P)\). If \(P\ge U^2\) the claimed lower bound holds directly. Otherwise the double logarithm is \(O(\log\log U)\), proving (1). In the range \(P\le U^A\) for fixed \(A\), also \(\log(3q)=o(U)\). Hence \(\log R\gg U^2/Z\). Splitting its prime sum at a sufficiently small fixed multiple of \(U^2/Z\), Chebyshev's bound shows that at least \(\gg U^2/(Z\log P)\) primes dividing the triple exceed that threshold.

The exponent of the radical in abc would require \(\log R\ge (1-o(1))\log c\) on every sequence. The iterated logarithms here give a smaller scale.

## How many prime exponents must be large?

Put \(h=\log c\), and fix positive \(\theta,\beta\) with \(3\theta+\beta<1\). If \(P\le h^\theta\), then **each pair of coordinates together** has at least
\[
 \gg_{\theta,\beta}\frac{\log h}{\log\log(3P)}
\]
distinct prime divisors of exponent greater than \(h^\beta\), for all sufficiently large \(h\). In particular at least two coordinates each have this many up to a fixed factor. For example any fixed \(0<\delta<1/4\) permits \(\theta=\beta=\delta\). This concerns exponents and is separate from the lower bound on the *sizes* of the prime divisors in (1).

To prove it, write \(x\) for the omitted coordinate and express \(1-\xi=\pm x/z\) for a signed quotient of the two others. Group the primes of that quotient with exponents at most \(h^\beta\) in one rational generator. By Chebyshev its height is \(O(h^\beta P)\). There are \(j\) remaining primes in the quotient, each of height at most \(\log P\). Thus Theorem 2.1 of Pastén gives a common factor
\[
 F=C h^\beta P\log(ePh)(K\log(3P))^j.
\]
The archimedean depth is at most \(F\); at any prime \(p\mid x\), \(v_p(x)\log p\le(p/\log p)F\). The signs in the generator have finite order. If \(x\le\sqrt c\) take \(z=c\) and the archimedean depth is at least \(h/2\). This already gives the stated conclusion for \(\theta+\beta<1\).

Otherwise the omitted coordinate has log size at least \(h/2\). The total log weight of its primes of exponent at most \(h^\beta\) is \(O(h^\beta P)=o(h)\). Let \(J_x\) count the remaining primes of this coordinate. Summing the finite-place bounds just over them gives
\[
 h\ll F\min\big(J_x P,\,P^2/\log^2(3P)\big).
\]
The second term follows by partial summation from the elementary prime counting upper bound. Taking logarithms proves the claim for every pair. The smallest pair sum is no larger than twice the middle individual count. [Pastén, Theorem 2.1](https://arxiv.org/pdf/2312.03566)

More generally, when \(2\theta+\beta<1\), any pair with \(j=o(\log h/\log\log(3P))\) forces \(J_x\ge h^{1-\beta-2\theta-o(1)}\) on its complementary coordinate. Therefore the same pair lower bound holds in the larger range if the omitted coordinate has \(J_x=h^{o(1)}\). The weighted sum over all contributing rational primes prevents that argument from giving the larger range uniformly. The estimates still concern a power of \(\log c\).
