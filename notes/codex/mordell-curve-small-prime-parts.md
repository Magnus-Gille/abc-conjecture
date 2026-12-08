# Which primes can carry repeated factors on a Mordell curve?

Fix a nonzero integer \(B\), the elliptic curve \(E:y^2=x^3+B\), and an infinite-order point \(P\in E(\mathbb Q)\). In lowest terms let
\[
 nP=(A_n/D_n^2,C_n/D_n^3),\qquad D_n>0.
\]
Write \([m]_{\le Y}=\prod_{p\le Y}p^{v_p(|m|)}\) for the entire part on primes at most \(Y\), including multiplicities. For \(2\le Y\le n\),
\[
 \log [A_n C_n D_n]_{\le Y}
 \ll_{E,P} \log(2n)+\sum_{k\mid6n,\ k\le4Y} k^2
 \ll_{E,P} \log(2n)+nY. \tag{1}
\]
In particular **abc holds on any sequence on this orbit on which the part of the three roots above \(Y=o(n)\) is squarefree**, or on which its log loss in passing to the radical is \(o(n^2)\). The primes below this moving threshold may occur to arbitrary powers. If \(n>3\) is prime, the total contribution of all primes with \((\sqrt p+1)^2<n\) is \(O_{E,P}(\log n)\).

## Proof of the small-prime bound

At a prime \(p\nmid6B\), at most one of \(A_n,C_n,D_n\) is divisible by \(p\). The zeros of \(x\) are smooth flexes of order three and the zeros of \(y\) are smooth points of order two. Each function vanishes simply there. If the reduction lands at such a zero, Hensel lifting gives the corresponding torsion point over \(\mathbb Z_p\). Since multiplication by six is étale, the local distance valuation to this point equals the formal-parameter valuation at the origin after applying \([6]\), namely \(v_p(D_{6n})\). If \(p\mid D_n\) the same argument uses the origin itself. Other torsion points killed by six need not be coordinate zeros; only the implication from a root prime to a denominator prime is used.

Let \(k_p\) be the order of the reduction of \(P\) in \(E(\mathbb F_p)\). For every contributing good prime we have \(k_p\mid6n\) and \(k_p\le(\sqrt p+1)^2\le4p\). On the formal group at this odd good prime the formal logarithm preserves the valuation of a parameter in \(p\mathbb Z_p\). Hence
\[
 v_p(D_{6n})=v_p(D_{k_p})+v_p(6n/k_p).
\]
Summed with weights \(\log p\), the lifting terms are at most \(\log(6n)\). Group the first terms by \(k_p\): their sum for a given \(k\) is bounded by \(\log D_k\ll_{E,P}k^2\) by the canonical height. In the resulting divisor sum set \(k=6n/d\) and bound the tail of \(\sum_{d\ge6n/(4Y)}d^{-2}\) by \(O(Y/n)\). This proves the good-prime contribution in (1). For prime \(n>3\), any divisor \(k\mid6n\) smaller than \(n\) divides six. The contributing good primes below the stated threshold then all divide the fixed denominator \(D_6\). [Elliptic divisibility sequences, formal-group and denominator estimates in Everest and Shparlinski](https://arxiv.org/abs/math/0404129)

At a fixed exceptional prime \(p\mid6B\), work on the smooth elliptic curve over \(\mathbb Q_p\). Outside neighborhoods of the rational coordinate zeros and the origin the valuations in question are bounded by compactness. Near a zero, the coordinate itself is a local parameter up to a nonzero constant; \([6]\) maps it to the origin with nonzero derivative over \(\mathbb Q_p\). Near the origin the usual formal parameter has valuation \(v_p(D_n)\) once sufficiently deep. Thus
\[
 v_p(A_n C_n D_n)\le v_p(D_{6n})+O_{E,p}(1).
\]
Take the order of \(P\) modulo a fixed sufficiently deep formal subgroup. The quotient is finite, and on this subgroup the formal logarithm is valuation-preserving. It follows that \(v_p(D_m)=O_{E,P,p}(1+v_p(m))\) for all \(m\), proving the exceptional-prime bound.

## The radical and the remaining condition

Signed rearrangement and division by the common divisor of \(A_n^3, B D_n^6,C_n^2\) give a primitive abc triple of height \(H_n\). The common divisor divides \(|B|\), since \(A_n,D_n\) are coprime, and the radical differs from \(\operatorname{rad}(|A_n C_n D_n|)\) by bounded factors. Archimedean approach to the finitely many coordinate zeros and poles costs \(o(n^2)\). For example, translate to the corresponding torsion point over a fixed number field and apply the archimedean elliptic logarithm estimate to its \(x\)-coordinate. With the usual normalization of canonical height this gives
\[
 \log D_n=n^2\widehat h(P)+o(n^2),\quad
 \log |A_n|=2\log D_n+o(n^2),\quad
 \log |C_n|=3\log D_n+o(n^2).
\]
Thus \(\log H_n=6n^2\widehat h(P)+o(n^2)=\log|A_n C_n D_n|+o(n^2)\). By (1), for every \(Y=o(n)\) the entire small-prime part is negligible on this scale. Repeated factors above that threshold remain the obstacle to proving abc on every index of the orbit. [Bosser and Surroca, Proposition 4.1](https://arxiv.org/html/1208.2693)

For \(B=-2\) and \(P=(3,5)\), the point is nontorsion by Nagell–Lutz, and \(2P=(129/10^2,-383/10^3)\). It gives \(383^2+2\cdot10^6=129^3\). An exact rational group-law check of all sixty positive indices through 60 and all 23 good primes below 100 gave 309 nonzero valuations in 1,380 cases. Each agreed exactly with the corresponding valuation of \(D_{6n}\).

The proof applies also in a fixed cyclic subgroup of a curve of higher rank. Bounds that hold for *all* points in a fixed Euclidean-signature family, with a smaller moving threshold, follow instead from [local elliptic logarithm estimates](abc-for-fixed-valuation-layers.md#allowing-arbitrary-multiples-at-a-growing-set-of-primes).
