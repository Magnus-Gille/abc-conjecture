# How many short rational candidates does a fixed prime support supply?

For finite sets of primes $S$, let $D_S=\prod_{p\in S}p$ and let $N_S(H)$ count the vectors $z\in\mathbb Z^S$ for which $\sum_{p\in S}|z_p|\log p\le H$. Equivalently these are reduced positive fractions $U/V$ supported on $S$ with $\log(UV)\le H$. Then

$$
\log\sup_S\frac{N_S(H)}{D_S}
   =(4+o(1))\frac{\sqrt{2H}}{\log H}.
$$

The same holds if every prime in $S$ must occur in the fraction, or if finitely many fixed primes are excluded from all supports. The definition includes both orientations of a fraction. For $U/V$ in a fixed interval bounded away from zero and infinity and $c=\max(U,V)$, the unbalanced count provides an upper bound corresponding to coefficient 8 on the $\sqrt{\log c}/\log\log c$ scale. The assertion concerns counts. Even one candidate may satisfy a much larger congruence than the count would predict.

## Upper bound

Set $y=\sqrt{2H}$, $L=\log y$, and $t=\log((y+1)/(y-1))/L$. For all $S$,

$$
\frac{N_S(H)}{D_S}\le e^{tH}
 \prod_p\max\{1,\coth(t\log p/2)/p\}.
$$

Indeed the single-prime exponential sum over signed exponents is $(1+p^{-t})/(1-p^{-t})$. The increasing function $p$ and decreasing function $\coth(t\log p/2)$ cross precisely at $y$. For $p\le y$, the logarithm of the latter function is $\log(2/t)-\log\log p+O(y^{-2})$, uniformly, with $\log(2/t)=L+\log L+O(y^{-2})$. Write $n=\pi(y)$ and $W=\sum_{p\le y}\log p$. Partial summation in the prime number theorem gives $W/n=L-1+o(1)$ and $\sum_{p\le y}\log\log p=n(\log L+o(1))$. For the first identity, $\sum_{p\le y}\log(y/p)=\int_2^y\pi(v)\,dv/v\sim y/L\sim n$. For the second, integrate against $1/(v\log v)$ instead to obtain an $o(n)$ difference. Thus the log of the product is $(1+o(1))n$. Also $tH\sim y/L\sim n$. This gives an upper bound $(2+o(1))y/L$.

## Lower bound

Take the primes through $y$. In the positive orthant the simplex $\sum_{p\le y} x_p\log p\le H-W$ has volume $(H-W)^n/(n!\prod_{p\le y}\log p)$. Map $x_p$ to $\lfloor x_p\rfloor+1$ independently. The resulting integers have positive coordinates and total weight at most $H$, and each preimage has volume at most one. Each positive point gives $2^n$ distinct signed vectors. The lower bound for the log count divided by $D_S$ is therefore

$$
n\log(2(H-W))-\log(n!)-\sum_{p\le y}\log\log p-W .
$$

Here $W\sim y$, $\log n=L-\log L+o(1)$ and $\log(2(H-W))=2L+o(1)$. Stirling's formula gives $(2+o(1))n$ as claimed. Removing finitely many primes changes none of the asymptotic averages. If the modulus is fixed and arbitrary, the extremal count alone supplies no distribution of the surviving candidates in its unit group. [Bright, prime asymptotics and the prime lattice](https://arxiv.org/pdf/2301.11056)

Retaining another term gives $2y/L+3y/L^2+O(y/L^3)$ for both estimates. Indeed $n=y/L+y/L^2+O(y/L^3)$, $W=nL-n-y/L^2+O(y/L^3)$ and $\sum_{p\le y}\log\log p=n\log L-y/L^2+O(y/L^3)$ by partial summation with the classical prime number theorem error. For the upper estimate $tH=y/L+O(1/(yL))$. For the lower one $\log n=L-\log L+1/L+O(1/L^2)$, and the height rounding costs $O(nW/H)$. These give the same second term even on exact supports. The handoff gives the corresponding unsigned integer count. [Unsigned support count](../handoff-2026-11-29/smooth-support.md)

## An obstruction to averaging over the radical

For a finite set of odd primes $P$ put $a_p=p^{-t}$ and give $z\in\mathbb Z^P$ weight $\prod_{p:z_p\ne0}a_p^{|z_p|}/p$. Each local Fourier transform is positive: it is the sum of $1-1/p$ and $1/p$ times the Poisson kernel $(1-a_p^2)/(1-2a_p\cos\theta+a_p^2)$. For a *fixed* modulus $2^k$ character orthogonality therefore gives at least

$$
 \frac{1}{\varphi(2^k)}\prod_{p\in P}\left(1+\frac{2}{p(p^t-1)}\right)
$$

in total weight on differences whose associated rational is $1$ modulo $2^k$. The zero vector contributes one. Beating its weight ensures a nonzero collision, but the bound does not control the radical of its particular support.

The tempting radical-dependent test already fails positive definiteness on two primes. Put $k(z)=b+\lceil\log_2 D_{\operatorname{supp}z}\rceil$ for fixed $b\ge1$, and let $I(z)$ indicate that the associated rational is $1$ modulo $2^{k(z)}$. Take $x=2^b e_3$ and $y=2^{b+1}e_5$. The 2-adic valuations of $3^{2^b}-1$ and $5^{2^{b+1}}-1$ are $b+2$ and $b+3$, respectively, by lifting the exponent. Their product minus one has valuation $b+2$. Hence $I(x)=I(y)=1$ and $I(x+y)=0$, because $D_{\operatorname{supp}(x+y)}=15$. For a positive definite $\{0,1\}$-valued function with $I(0)=1$, the set of points taking value one must be a subgroup: in the Gram representation, vectors with inner product one and unit norm coincide, so their differences also have inner product one. This example prevents applying the fixed-modulus Fourier lower bound to that varying modulus.
