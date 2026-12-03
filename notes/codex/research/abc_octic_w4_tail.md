# The upper prime range for the consecutive-seed octic

Work note, 2 December 2026. ABC baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Let
$$
h(x)=x^8-32x^6+160x^4-256x^2+128.
$$
Write $s(v)$ for the positive squarefree integer with $|v|/s(v)$ a square. All constants in limits below are fixed before the input bound tends to infinity.

**Proposition.** For every fixed $B>0$,
$$
 \#\{1\le x\le X:s(h(x))\le BX\}=o_h(X).
$$
Hence for every fixed $b>0$, only $o_h(X)$ such inputs have $p^2\mid h(x)$ for some prime $p\ge bX^{7/2}$. The same statement holds if $p$ is any positive integer of that size. The latter follows since $s(h(x))\le |h(x)|/p^2\ll_b X$. Restriction to odd $x=2t+1$ and rescaling $X$ by a fixed factor gives the corresponding seed result. The finitely many $x$ with $h(x)<0$ can be omitted. This is an upper tail, not the $W_4=1$ density. No priority claim is made.

## External input and what is averaged

For a fixed primitive polynomial $J\in\mathbb Z[x]$ of degree at least two irreducible over $\mathbb Q$, write $r_J(u)$ for its number of roots modulo $u$, and $A_J$ for its mean. Hooley's Theorem 2 gives the convergence
$$
 \frac{1}{\sum_{u\le T}r_J(u)}
 \sum_{u\le T}\ \sum_{0\le a<u,\,J(a)\equiv0\ (u)}\delta_{a/u}
 \ \longrightarrow\ \text{Lebesgue measure on }[0,1).
$$
Here $\sum_{u\le T}r_J(u)\sim A_JT$. This weights every root equally and averages over all positive integer moduli, including composites. The finite-interval version follows by taking differences at $T$ and $2T$. For the mean one can alternatively use Ford–Qian, Lemma 2.2. [Hooley, Mathematika 11 (1964), 39–49](https://doi.org/10.1112/S0025579300003466) · [Kowalski–Soundararajan §2.2, exact measures](https://doi.org/10.1016/j.aim.2021.107776) · [Ford–Qian, Lemma 2.2](https://arxiv.org/pdf/1910.02832)

In particular, for fixed $a>0$, $b>0$, $R=aX$, $L=bX$, summing over $R<u\le2R$, the number of pairs $(u,n)$ with $0\le n\le L$ and $u\mid J(n)$ is at most
$$
 (A_J+o_{a,b,J}(1))L.
$$
Indeed, for each root $a'/u$, bound its number of representatives by the count of $k\in\mathbb Z_{\ge0}$ with $0\le k+a'/u\le L/R$. The resulting bounded function of $a'/u$ is Riemann integrable with integral $L/R$. This estimate is only an upper bound because $u\ge R$. An endpoint at $n=0$ causes no problem, and $J(0)\ne0$.

The irreducibility and root counts for $h$ follow from the primitive trace description at conductor 32 in the parent audit. In particular at odd $q\equiv\pm1\pmod {32}$, $r_h(q^k)=8$ for every $k\ge1$. At every other odd prime $r_h(q)=0$. These two sets of primes both have positive density by the prime number theorem in arithmetic progressions.

## Cofactors between two fixed multiples of the input bound

Fix $0<\delta<B$. Write $h(x)=m y^2$, $\delta X<m\le BX$. Choose a finite set $S$ of split primes larger than $Z$ and put $Q=\prod_{q\in S} q$. Exclude any $x$ for which $q^2\mid h(x)$ for a $q\in S$; the excluded upper density is at most $8\sum_{q\in S}q^{-2}$. On an unexcluded residue class $b\bmod Q^2$ put
$$
 d_b=\prod_{q\in S,\,q\mid h(b)}q,\qquad J_b(n)=h(b+Q^2 n)/d_b .
$$
Each prime in $d_b$ occurs to exponent exactly one in $h(x)$ and therefore divides $m$. On writing $m=d_b u$ we have $u\mid J_b(n)$. $J_b$ has integer coefficients. Its leading coefficient is $(Q^2)^8/d_b$, whose only prime divisors are in $S$. The constant coefficient $h(b)/d_b$ is a unit at every $q\in S$. Thus $J_b$ is primitive. It is irreducible by the invertible rational affine substitution. Moreover
$$
 r_{J_b}(u)=r_h(u)\,\mathbf1_{(u,Q)=1}.
$$
At $q\in S$, all its nonconstant coefficients are divisible by $q$ and its constant coefficient is a unit. Away from $S$, the affine change is bijective and $d_b$ is a unit.

Let $E_Q(s)=\prod_{q\in S}(1+8q^{-s}/(1-q^{-s}))$. By multiplicativity, the Dirichlet series of $r_h$ is $E_Q(s)$ times that of $r_{J_b}$ on $s>1$. Their mean-value asymptotics imply by partial summation that multiplying either series by $s-1$ and letting $s\downarrow1$ gives its mean. Consequently
$$
 A_{J_b}= A_h\prod_{q\in S}(1+8/(q-1))^{-1}.
$$
No equidistribution theorem with moduli restricted to arithmetic progressions is needed. The fixed polynomial $J_b$ already removes the forbidden moduli.

In $x=b+Q^2n$ we have $0\le n\le X/Q^2$. The range $\delta X/d_b<u\le BX/d_b$ is covered by $K\le 1+\lceil\log_2(B/\delta)\rceil$ dyadic intervals with lower ends that are fixed multiples of $X$. The preceding interval bound, summed over at most $Q^2$ residue classes, gives
$$
 \limsup_{X\to\infty}X^{-1}\#\{x\le X:\exists m\in(\delta X,BX],\ h(x)=m y^2\}
 \le 8\sum_{q\in S}q^{-2}
 +K A_h\prod_{q\in S}(1+8/(q-1))^{-1}.
$$
Choose $Z$ large to make the first term small. Then take sufficiently many split primes above $Z$ to make the product small, since their reciprocal sum diverges. Crucially $S$, $b$, $d_b$ and $J_b$ were all fixed before taking $X\to\infty$. This proves zero density on every such fixed band.

## Cofactors smaller than a small multiple of the input bound

For $X/2^{j+1}<m\le X/2^j$ we have $X/m\ge2^j$. Pick distinct primes $q>200$ in the progression $3\bmod32$. They divide no value of $h$. For each such $q$, non-squareness of $h$ as a polynomial modulo $q$ follows from the eight distinct roots over the algebraic closure, and the quadratic character bound gives
$$
 \left|\sum_{a\bmod q}(h(a)/q)\right|\le 7\sqrt q.
$$
For either prescribed sign there are at most $3q/4$ allowed residues when $q\ge 196$. For all sufficiently large $j$, the product $Q_j$ of the first $L_j\gg j/\log(j+2)$ such primes can be chosen $\le2^j$. Indeed $q_i\ll i\log(2i)$ by the fixed-modulus prime number theorem, so $\sum_{i\le L}\log q_i=O(L\log(2L))$. [Weil bound, Theorem 5.41 of Lidl–Niederreiter, *Finite Fields*](https://doi.org/10.1017/CBO9780511525926)

Only $m$ with $r_h(m)>0$ matter; for these $(m,Q_j)=1$. On each of the $r_h(m)$ root classes $x=a+mv$, squarehood of $h(x)/m$ forces $(h(a+mv)/q)=(m/q)$ for every $q\mid Q_j$. The change $v\mapsto a+mv$ is a permutation modulo each $q$. By CRT the allowed fraction modulo $Q_j$ is at most $(3/4)^{L_j}$. Since the progression length is at most $X/m+1$ and $Q_j\le X/m$, at most $O((X/m)(3/4)^{L_j})$ allowed inputs lie in each class. From the mean bound for $r_h$, $\sum_{M<m\le2M}r_h(m)/m\ll_h1$ uniformly for $M\ge1/2$. Thus the number of pairs in this band is
$$
  \ll_h X\exp(-c j/\log(j+2)).
$$
The series in $j$ converges. Taking $\delta=2^{-J}$ and $J\to\infty$ makes the entire small-$m$ range negligible. Together with the preceding fixed-band result this proves the proposition.

## Independent comparison and remaining interval

The branch note `abc_cyclotomic_large_square_twists.md` has an all-heights rational-point count $K^{1+\omega(s)}$ for a fixed-form twist. Its two-descent proof applies verbatim to $y^2=s h(x)$, since the curve has genus three. Summing this bound yields $O_h(Y(1+\log Y)^C)$ integer inputs of *any* height with $s(h(x))\le Y$. For $p\ge X^{7/2+\eta}$ this gives a power saving $O_{h,\eta}(X^{1-2\eta}(1+\log X)^C)$ for $0<\eta<1/2$. The endpoint proposition above avoids the logarithmic loss at $\eta=0$ but gives no explicit rate. [Dimitrov–Gao–Habegger, Ann. Math. 194 (2021)](https://doi.org/10.4007/annals.2021.194.1.4)

For the lower end, at most eight residue classes modulo $p^2$ give $O(X/Y+\pi(U))$ inputs for $Y<p\le U$. Taking $U=X\log X/\log\log X$ gives $O(X/Y+X/\log\log X)$. The broad intermediate range from this cutoff to $bX^{7/2}$ remains. Ford–Qian's divisor-interval theorem assumes $y\le X^{1-\eta}$; it cannot be invoked for the fixed band near $X$. The degree-$2q$ preprint assumes $q$ is prime, whereas half the octic degree is 4. General quartic squarefree and octic sixth-power-free theorems do not provide the octic squarefree density. We found no published full square tail for this polynomial. [Ford–Qian, Theorem 1](https://arxiv.org/pdf/1910.02832) · [Degree-$2q$ scope](https://arxiv.org/abs/2608.10335)

## Stronger qualitative fixed-band statement

In fact $o_h(X)$ inputs $x\le X$ have *any* positive divisor of $h(x)$ in $(\delta X,BX]$ for fixed $0<\delta<B$. This proposition quantifies only over a band whose ratio to $X$ stays fixed. It does not assert Ford–Qian's conjectured asymptotic order at the endpoint.

Use the same finite $S$ and $Q$. Put $M=\sum_{q\in S}8/q$ and $k_b=\#\{q\in S:q\mid h(b)\}$ for each residue $b\bmod Q^2$. Under the uniform measure on these residues the indicators are independent by CRT, the mean is $M$ and the variance is at most $M$. Discard the residues with $k_b>(1+\epsilon)M$ at cost at most $1/(\epsilon^2 M)$. Also discard those with $q^2\mid h(b)$ at the same cost as before, $8\sum_{q\in S}q^{-2}$. For a divisor $d$ in the target band, let $a=(d,Q)$, so $a\mid d_b$, and $u=d/a$ is coprime to $Q$ and divides $J_b(n)$. There are at most $2^{k_b}$ options for $a$. The dyadic bound now gives the previous $K A_{J_b}$ contribution with a multiplier of at most $2^{(1+\epsilon)M}$. On the other hand
$$
 \log(A_h/A_{J_b})=\sum_{q\in S}\log(1+8/(q-1))
 =M+O\!\left(\sum_{q\in S}q^{-2}\right).
$$
Choose $(1+\epsilon)\log 2<1$. After $X\to\infty$, first make the square-divisibility cost arbitrarily small with a large $Z$, then make $M$ arbitrarily large using split primes above $Z$. Both remaining costs tend to zero. This argument uses only the mean and equidistribution for the finitely many fixed $J_b$. The square-cofactor proof is shorter and needs no concentration estimate.

For a general primitive irreducible $F$ of degree $d\ge2$ analogous ingredients are the positive density of totally splitting primes and of primes with no root, by Chebotarev and a derangement in every transitive action of degree $>1$. Primes dividing the leading coefficient must be kept out of $S$. The leading coefficient of $J_b$ can then have additional primes, but for any such prime outside $S$ the invertible affine change preserves nonzero polynomial reduction, giving primitivity. We found no direct published claim of $s(F(n))/n\to\infty$ in probability in the checked sources. Existing squareclass-specialization work also concerns *numbers of distinct fields*, a different statistic. There is no priority assessment. [Cutter–Granville–Tucker](https://doi.org/10.4153/CMB-2003-007-0) · [Luca–Shparlinski](https://doi.org/10.1007/s00013-008-2656-2) · [Browning–Shparlinski, Lemma 2.5](https://research-explorer.ista.ac.at/download/15312/18794/2024_JourNumberTheory_Browning.pdf)

## A cyclotomic norm and a rank test

Set $w=c^2-1$. Then
$$
 h(c)=(w^2-14w+1)^2-128w^2=(w+1)^4-32w(w-1)^2 .
$$
The first identity is a norm from $\mathbb Q(\sqrt2)$ with small irrational coordinate. It does not factor into rational polynomials of lower degree. If $h(c)=D z^2$, put $s=(c^2-2)/c^2$ and $u=z/c^4$. The identity $D u^2=8s^4-8s^2+1$ gives the rational point
$$
 (X_0,Y_0)=(8Ds^2,8D^2 s u)\quad\text{on}\quad
 E_D:\ Y_0^2=X_0(X_0^2-8D X_0+8D^2).
$$
For odd $c\ge3$, $\gcd(c,8D(c^2-2))=1$ because $h(c)\equiv128\pmod c$. Thus $X_0$ has reduced denominator $c^4$. On transforming to an integral short model by $U=9X_0-24D$, $V=27Y_0$, the denominator of $U$ is still greater than one, even for $c$ a power of three. Nagell–Lutz now proves the point has infinite order. This elementary rank certificate applies to the signed squareclass of $h(c)$.

For positive values take squarefree $D$. As every odd prime divisor of $h(c)$ is $\pm1\bmod32$, $z^2\equiv1\bmod32$; also $h(c)\equiv c^8\equiv1\bmod32$. Hence $D\equiv1\bmod32$. The curve $E_1$ is isomorphic by $X_0=x+3$ to $y^2=x^3+x^2-13x-21$, the rank-one CM curve 256.a1, with $j=8000$, CM discriminant $-8$ and analytic root number $-1$. Root numbers of all these positive twists agree with the base since their fundamental discriminant $D$ is coprime to 256 and $D\equiv1\bmod8$. Thus testing for root number $+1$ cannot eliminate any of the positive octic squareclasses. The rank certificate supplies no counting bound in the central prime interval. [Base curve data](https://www.lmfdb.org/EllipticCurve/Q/256/a/) · [Root-number formula, Theorem 2.15](https://doi.org/10.1112/blms.12931)

For an additional pointwise check put $T=c^4-16c^2-48$. Expansion gives $T^2-h(c)=1792c^2+2176$. For $c\ge31$ this lies strictly between $0$ and $2T-1$ since $2T-1-(1792c^2+2176)=2c^2(c^2-912)-2273>0$. Hence $h(c)$ lies between two consecutive squares. The fourteen odd inputs $3\le c<31$ can instead be checked by `isqrt(abs(h(c)))**2 != abs(h(c))`; $c=3,5$ are the only negative values in the odd seed domain. Thus every positive octic squareclass exceeds one; its support and congruence restrictions force $D\ge97$, since the only eligible prime below 97 is 31, of residue $-1$. In particular any prime square in a positive octic value satisfies $p\le\sqrt{h(c)/97}$. This is a pointwise constant improvement near the trivial height cutoff only.

The same expansion gives a continued-fraction constraint inside the lower part of the unresolved range. For odd $c$, $\gcd(T,h(c))=1$. Indeed any odd common prime divides $14c^2+17$ and hence cannot be 7. Substituting $14c^2\equiv-17$ into $196T$ gives $-5311=-47\cdot113$, and neither candidate prime is $\pm1\bmod32$. The prime 2 is excluded by oddness. If $p^2\mid h(c)$ and $m=h(c)/p^2$ for $c\ge31$, $T/p$ is reduced and
$$
 p^2\left|\frac{T}{p}-\sqrt m\right|=\frac{p(1792c^2+2176)}{T+\sqrt{h(c)}}.
$$
For $p\le c^2/4000$, the numerator is at most $(1795/4000)c^4$ and the denominator exceeds $0.98c^4$. Thus $T/p$ is a continued-fraction convergent of $\sqrt m$ by Legendre's criterion. This covers an actual subrange $X\ll p\ll X^2$ on $c\asymp X$, but counting these simultaneous convergents as $m$ varies remains necessary.

## Finite search independent of the analytic proof

For every prime $p<2^{32}$, every odd $c\ge3$ with $p^2\mid h(c)$ satisfies $p/c\le31/109$. Equality occurs at $p=31,c=109$. As $p\ge31$ for such a divisor, $c\ge109$, so also $p/t\le31/54$ for $t=(c-1)/2$, with equality at the same input. These maxima concern this finite prime range while allowing all odd $c$. Least positive odd representatives suffice to maximize $p/c$; the zeros modulo $p^2$ come in opposite pairs and their least positive representatives have opposite parity. If the smaller positive representative of a particular class is even, its next odd occurrence is above $p^2$, hence larger than the positive odd representative of the opposite class.

Two independent C++17 programs both counted 25,410,403 split primes and obtained the same maximum. The first uses three trace-halving steps from zero, Horner evaluation and the symbolic derivative for Hensel lifting. The second sieves the two arithmetic progressions directly, uses a primitive 32nd root in the split or norm-one torus, computes cosines of four odd multiples, lifts using a finite difference modulo $p^2$ and checks every resulting root with the quadratic norm identity. Thus 203,283,224 roots were covered. An arbitrary-precision Python control enumerated all 663,944 roots for $p\le10^7$. It also verified the Weil-sign bounds at 38 nonsplit primes below 5,000 and enumerated the classes modulo $(31\cdot97)^2$. With forced divisors $1,31,97,3007$, the surviving class counts were $6,155,329$, $2,071,920$, $547,584$, $184,320$ respectively. None of these checks asserts a bound on primes above $2^{32}$.

A complementary full-factorization census of $1\le t\le5000$, using the baseline Lucas/Pocklington primality verifier for all factors, found 4,549 with $W_4=1$. Among the other 451, 397 failed only an earlier layer, 52 failed only the octic and two failed both. The maximum $p/t$ over all primes squaring into these 5,000 octic values was $31/54$, now with no prime-size restriction. The smallest positive squareclass in that finite sample was 2,371,777 at $t=3$.

Reproduction from this directory:

```sh
g++ -std=c++17 -O3 -Wall -Wextra -Werror abc_octic_prime_scan.cpp -o prime_scan
g++ -std=c++17 -O3 -Wall -Wextra -Werror abc_octic_prime_scan_verify.cpp -o prime_scan_verify
./prime_scan 4294967295
./prime_scan_verify 4294967295
python3 -B abc_octic_finite_check.py --prime-limit 10000000
python3 -B abc_octic_seed_census.py /workspace/abc-conjecture 5000
```

The authors withdrew arXiv:2608.10335 on 15 October 2026. Their notice identifies the large-prime-ideal-square estimate in Proposition 2.3 as the missing step. Its original claimed result cannot supply the middle-range estimate here. [Withdrawal notice, version 2](https://arxiv.org/abs/2608.10335v2)
