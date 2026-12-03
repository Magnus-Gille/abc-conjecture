# A logarithmic extension into the octic middle range

Independent work note for the ABC consecutive seeds, 2 December 2026. Research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. This supplement concerns odd inputs, for which the simplification in the root-count weights is exact. Put
$$
 h(c)=c^8-32c^6+160c^4-256c^2+128,
 \qquad m(c)=\operatorname{sf}(|h(c)|),
$$
where $|h(c)|/m(c)$ is a square. Let $\mathcal P$ be the primes congruent to $1$ or $-1\bmod 32$. Every prime factor of $h(c)$ for odd $c$ belongs to $\mathcal P$. Each $p\in\mathcal P$ has exactly eight roots of $h$ modulo $p$ and each lifts uniquely modulo $p^2$. The proofs are the conductor-32 primitive trace calculation in the companion audit. Only $c=3,5$ need omitting for sign in the seed range.

**Proposition.** Put $L=\log\sqrt{8}=1.03972077\ldots$. For every fixed $\gamma<L$,
$$
 \#\{3\le c\le X:\ c\text{ odd},\ m(c)\le X(\log X)^\gamma\}=o(X).
$$
Hence for every $\alpha<L/2$ only $o(X)$ odd inputs have a prime $p\ge X^{7/2}/(\log X)^\alpha$ with $p^2\mid h(c)$. One can replace a prime by any positive integer here. Changes from $c$ to $t=(c-1)/2$ cost fixed scaling constants only. The proof gives an $O_\gamma(X/\log\log X)$ exceptional-set bound for large $X$, as detailed below.

## A uniform CRT discrepancy bound

Use $z=\exp((\log X)^\theta)$ with fixed $0<\theta<1$. For the argument we take $X/\log X\le M\le X(\log X)^{O(1)}$. Consider squarefree $m\in(M,2M]$ supported on $\mathcal P$ and put $a=a(m)=\prod_{p\mid m,p\le z}p$. For each split prime $p$, choose any eight distinct residue classes $A_p\subset\mathbb F_p$. Define the $A_m$ by CRT and $r(m)=8^{\omega(m)}$ for squarefree supported $m$, zero otherwise. For fixed $0<\lambda<1$ near 1 set $\mathcal M=\{m:\omega(a(m))\ge\lambda\log\log z\}$ within this dyadic family. For any
$$
 \eta<\theta\big[1-\lambda+\lambda\log(\lambda\sqrt8)\big]
$$
one has, uniformly in all choices of the sets $A_p$,
$$
 \sum_{m\in\mathcal M}\sup_I
 \left|\#\{u\in A_m:u/m\in I\}-r(m)|I|\right|
 \ll_{\theta,\lambda,\eta}M(\log X)^{-\eta}. \tag{1}
$$
Intervals $I$ lie in the unit circle, and each $u$ denotes its representative in $[0,m)$. Absolute counts, not probability measures, occur in (1). The uniformity allows affine changes $c=b+Qn$ with varying offset $b$ and auxiliary $Q$ containing only nonsplit primes.

Write $e(t)=\exp(2\pi i t)$, $S_m(k)=\sum_{u\in A_m}e(ku/m)$. The proof uses Shiu's Brun–Titchmarsh theorem for nonnegative multiplicative functions in a dyadic interval of length $N$ and a reduced progression modulo $d\le N^{1/2}$. Its bound is
$$
 \ll {N\over\varphi(d)\log N}\exp\!\left(\sum_{p\le 2N,\,p\nmid d}f(p)/p\right).
$$
All functions used below are supported on squarefree numbers and satisfy $f(p)\le 8e$. Consequently $f(p^j)\le(8e)^j$ and $f(n)\le(8e)^{\omega(n)}\ll_\epsilon n^\epsilon$ with a uniform constant, as required by the theorem. With modulus 1 this also yields $\sum_{M<m\le2M}r(m)\ll M$, using $8\sum_{p\le t,p\in\mathcal P}1/p=\log\log t+O(1)$ and its corresponding interval bound. [Shiu, Theorem 1](https://doi.org/10.1515/crll.1980.313.161) · [Nair–Tenenbaum, original statement and uniformity](https://doi.org/10.1007/BF02392880)

The contribution from $a>M^{1/4}$, bounded with $|S_m(k)|\le r(m)$, is $\ll M\exp(-\log M/(4\log z))$. Indeed apply Rankin's inequality with $s=1/\log z$ and use Shiu at modulus 1 for $r(m)a(m)^s$. The added prime sum is bounded absolutely since $p^s-1\ll s\log p$ for $p\le z$, and $\sum_{p\le z}\log p/p\ll\log z$.

For $a\le M^{1/4}$ write $m=av$. All prime factors of $v$ exceed $z$. CRT gives
$$
 |S_m(k)|\le |S_a(k\bar v)|\ r(v)
$$
where $\bar v$ is the inverse modulo $a$. For each reduced residue $v\bmod a$, with $N=M/a$, apply Shiu to $f(n)=r(n)\mathbf1_{P^-(n)>z}$. The modulus satisfies $a\le N^{1/2}$ and the truncated split Euler sum has exponential $\ll\log N/\log z$. Thus the dyadic mass of $r(v)$ per reduced class is $\ll M/[a\varphi(a)\log z]$. For $a=1$ the same assertion is its modulus-1 form.

Averaging $|S_a(k\bar v)|$ over the reduced classes $v\bmod a$ factors as a product of local means. For $p\mid a$ with $p\nmid k$, Parseval and Cauchy–Schwarz bound this mean by $u=\sqrt8$, since
$$
 {1\over p-1}\sum_{t=1}^{p-1}\left|\sum_{y\in A_p}e(ty/p)\right|^2
 ={8(p-8)\over p-1}.
$$
For $p\mid k$ use 8. Multiplying the dyadic sum by the Rankin majorant $v_0^{\omega(a)-\lambda\log\log z}$, $v_0=8\lambda/u>1$, gives a bound for the nonexceptional $a$ of
$$
 \ll {M\over\log z}v_0^{-\lambda\log\log z}
 \prod_{p\le z,p\in\mathcal P}(1+v_0u/p)
 \prod_{p\mid k}(1+8v_0/p).
$$
This is $\ll M(\log z)^{-1+\lambda-\lambda\log(8\lambda/u)}(\log\log(10+|k|))^{O(1)}$. The bound for the product over $p\mid k$ follows by splitting at $\log(10+|k|)$ and using Mertens' estimate for the smaller primes. Erdős–Turán separately for each $m$, with frequencies up to $H=(\log X)^{10}$, now proves (1). The harmonic sum over $k$ and factors $\log\log(10+H)$ cost powers of $\log\log X$ which the strict inequality on $\eta$ absorbs. This proof uses neither equidistribution for prime moduli nor an unspecified dependence on coefficients of transformed polynomials.

## Why the cofactor lies in the sifted class

For uniformly sampled odd positive $c\le X$, let $V(c)$ count $p\le z$, $p\in\mathcal P$, with $p\mid h(c)$. Each event has probability $8/p+O(1/X)$. Each pair of distinct events has joint probability $64/(pr)+O(1/X)$ by CRT on the odd sequence. Consequently $\mathbb EV=\log\log z+O(1)$ and $\operatorname{Var}V=O(\log\log z+z^2/X)$. The number of these primes with $p^2\mid h(c)$ has expectation $O(1)$ by unique lifting. Chebyshev and Markov show that, except for $O_\lambda(X/\log\log X)$ odd inputs, at least $\lambda\log\log z$ of these primes divide $h(c)$ to exact exponent one. All divide $m(c)$. This justifies applying (1) with this restriction to the cofactor, even when it is larger than $X$.

## Detecting the square cofactor

Choose the first $k$ primes $q>200$ congruent to $3\bmod32$ and let $Q$ be their product. None divides an octic value. For a fixed admissible $m$, the relation $h(c)=m y^2$ forces $(h(c)/q)=(m/q)$ at every such $q$. The Weil bound for the separable polynomial $h\bmod q$ shows that at most $3q/4$ residues $c$ have either prescribed sign. Thus at most $Q(3/4)^k$ residues $b\bmod Q$ are allowed for any one $m$.

For each $b$ and split prime $p$ take $A_p=\{n\bmod p:h(b+Qn)=0\bmod p\}$. This is an affine transform of the eight previous roots. In $c=b+Qn$ with $c\le X$, each initial interval $0\le n\le X/Q$ contains at most $r(m)X/(Qm)+O(D_m)$ roots, where $D_m$ is the unnormalized interval discrepancy from (1). Split into full periods and one remaining interval; endpoint inclusion can be handled by enlarging it by an arbitrarily small amount. Applying the allowed-residue bound to the main term for every $m$, and summing the errors over every $b$ using (1), bounds this dyadic band's contribution by
$$
 \ll X(3/4)^k + Q M(\log X)^{-\eta}.
$$
Choose $\gamma<\eta<\theta[1-\lambda+\lambda\log(\lambda\sqrt8)]$, possible for $\gamma<\log\sqrt8$. With $k=C\log\log\log X$ and sufficiently large fixed $C$, the main term summed over the $O(\log\log X)$ dyads from $X/\log X$ to $X(\log X)^\gamma$ is $O(X/\log\log X)$. The fixed-AP prime number theorem gives $\log Q=O(k\log(2k))=o(\log\log X)$, so the sum of errors is $O(Q X(\log X)^{\gamma-\eta})=o(X/\log\log X)$.

For $m<X/\log X$, use the small-cofactor dyadic proof in the earlier octic note. In $X/2^{j+1}<m\le X/2^j$ use $\gg j/\log(2+j)$ nonsplit primes with product at most $2^j$. A complete-period count on each of the $r(m)$ progressions gives $\ll X\exp(-c j/\log(2+j))$. Summing over $j\ge (\log\log X)/\log 2-O(1)$ gives $o(X/\log\log X)$. This finishes the proposition and its stated count. The central range ending below this logarithmically lowered threshold still needs a new estimate.

## Source correction for relative norm arguments

Zapata Ceballos–Jalalvand's v1 proposed to reduce the sieve to a relative quadratic norm. The authors withdrew the paper on 15 October 2026. In their v2 notice they identify the missing estimate in Proposition 2.3 for square divisors at prime ideals of large norm and report no proof of their squarefreeness conclusion. In addition the degree $2q$ theorem they proposed required $q$ prime, whereas half of eight is four. The present arguments do not use that paper. [Withdrawal and author's reason](https://arxiv.org/abs/2608.10335v2) · [Proposed original proof, §2](https://arxiv.org/html/2608.10335v1#S2)
