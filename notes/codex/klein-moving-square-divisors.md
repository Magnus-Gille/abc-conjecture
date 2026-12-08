# Where a square divisor must occur in a Klein specialization

Use the homogeneous Klein forms of the [positive endpoint construction](../handoff-2026-11-29/positive-235.md), now allowing arbitrary coprime positive \(u,v\). Write \(B=\max(u,v)\) and take a specialization with positive primitive \(R^3+T^2=Z^5=M\). Put
\[
F(u,v)=uv\,Q(144u^5,v^5) H(144u^5,v^5) K(144u^5,v^5).
\]
Then \(M\ll B^{60}\), and the radical of \(RTZ\) differs from the radical of \(F\) by at most the fixed factor 6. Constants below may depend on the forms.

## Any fixed set of primes

For every finite set of primes \(S\) and every \(\epsilon>0\),
\[
\frac{M}{\operatorname{rad}(RTZ)}
  \ll_{S,\epsilon} B^\epsilon
  \prod_{p\notin S,\ p\mid F}p^{v_p(F)-1}.
\]
This holds even for inputs close to a real zero of the form. The binary form has degree 62 and no repeated projective root. One can verify this directly by setting \(v=1\): the resulting degree-61 integer polynomial has discriminant \(-2^{3102}3^{1546}5^{825}\), and the missing root at infinity is simple. Proposition 3.1 of Bugeaud, Evertse and Győry gives \(|F|/[F]_S\gg B^{60-\epsilon}\), where \([F]_S=\prod_{p\in S}p^{v_p(F)}\). Write the part of \(|F|\) outside \(S\) as its radical times the displayed product. Dividing the height upper bound by this lower bound proves the claim. [Bugeaud–Evertse–Győry, Proposition 3.1](https://arxiv.org/html/1708.08290#S3)

In particular, if \(M/\operatorname{rad}(RTZ)\ge B^\delta\) infinitely often, then \(D=\prod_{p\notin S}p^{\lfloor v_p(F)/2\rfloor}\gg B^{(\delta-\epsilon)/2}\) on that subsequence. The constant can depend on the fixed set \(S\). The estimate is ineffective.

## How much can two two-generator specializations share?

In the balanced family \(u=5^n,v=7^m\), use \(G_{n,m}=|QHK|\), omitting the two monomial factors. Fix a bounded interval for \(n\log 5-m\log7\). Uniformly for **distinct** indices \(i,i'\) in this strip with \(N\le n,n'\le2N\),
\[
\log\gcd(G_i,G_{i'})=o(N).
\]
The roots \(\gamma\) of the fixed monic polynomial \(P(w)=Q(w,1)H(w,1)K(w,1)\) are algebraic units. Work in one splitting field. For two roots \(\gamma,\gamma'\), set
\[
s=144\,5^{5n}7^{-5m}/\gamma,\qquad
s'=144\,5^{5n'}7^{-5m'}/\gamma'.
\]
A multiplicative relation with exponents \(a,b\) gives \(a+b=0\) at a prime above 2. The primes above 5 and 7 then imply \(a(n-n')=a(m-m')=0\), forcing \(a=b=0\). Both numbers belong to a fixed group of units outside a finite set of primes, and their logarithmic heights are \(O(N)\) and tend to infinity. Corvaja–Zannier's Corollary 1, equation (1.3), bounds the sum of the positive common local valuations of \(s-1,s'-1\), in normalized logarithmic weights, by \(o(N)\) uniformly. The finite exceptional pairs in that estimate leave every sufficiently large block. [Corvaja–Zannier, Corollary 1](https://arxiv.org/html/math/0311030)

Outside \(2,3,5,7\) the denominators and roots are units. Factor both polynomial values and use \(\min(\sum a_j,\sum b_k)\le\sum_{j,k}\min(a_j,b_k)\) for nonnegative normalized valuations. Sum over all places and the finitely many root pairs. At \(2,3,5,7\) the two values \(G\) are units. This proves the gcd estimate. It improves the pair estimate for separations of order \(N\) in the [displacement argument](../handoff-2026-11-29/nearby-specializations.md).

For any fixed \(c>0\) and sufficiently large \(N\), a prime power of size at least \(\exp(cN)\) can occur at most once in the block. A different large square divisor at each index is compatible with this result.
