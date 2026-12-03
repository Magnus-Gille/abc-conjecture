# How far apart the conjugate roots of the octic must lie

Fix the consecutive-seed octic
\[
 h(x)=x^8-32x^6+160x^4-256x^2+128.
\]
Let \(M=p^j\) for an odd prime dividing a value, with \(j\ge1\). There are exactly eight simple roots modulo \(M\), grouped into four sign pairs. Throughout, the size of a pair is the least absolute value of either of its representatives. These conclusions concern simultaneous occurrences at one prime. A single prime square can still divide an octic value in the central band.

## Three explicit cubic congruences

Use \(x=\sec(\pi/16)\), writing \(s_k=\sec(k\pi/16)\). The four sign pairs have representatives \(s_1,s_3,s_5,s_7\). The Galois group acts transitively on the eight roots and cyclically on the four sign pairs. After any one root is designated as the first, any other pair is represented by a Galois conjugate of one of the oriented pairs \((x,s_k)\), with \(k=3,5,7\). In those three cases the following polynomials vanish:
\[
\begin{split}
 F_3(x,y)&=x^3+(3x^2-4)y,\\
 F_5(x,y)&=x^3-4x^2y+xy^2-4x+4y,\\
 F_7(x,y)&=x^3+4x^2y+xy^2-8x-8y.
\end{split}
\]
For example, the first is the cosine triple-angle formula. For all three a reproducible polynomial check substitutes \(y=1/T_k(1/x)\) and reduces the numerator modulo \(h(x)\), where \(T_k\) is the Chebyshev polynomial. These algebraic-integer identities persist at every split place at every depth. One can equivalently use the Hensel evaluation homomorphism in the ring with 2 inverted. The eight distinct reductions already exhaust the roots at the first power, and lift uniquely. Consequently, for integer roots \(c,d\) in different sign pairs, with \(c\) designated first, \(M\) divides one of \(F_k(c,\pm d)\).

For odd first coordinate the last two cubics already cannot vanish modulo 4: both reduce to $c(c^2+y^2)$, which is nonzero modulo 4. None of these divisible integers can be zero. For completeness the following check includes even representatives. By simultaneous negation take \(c>0\). For \(F_3=0\), \(3c^2-4\) divides \(c^3\), hence divides 64 since \(\gcd(3c^2-4,c)\mid4\). It follows that \(c\le4\). For \(F_5=0\) or \(F_7=0\), write \(y/c=n/d\) reduced, \(d>0\). Reduction modulo \(c\) shows that \(d\mid4\) or \(d\mid8\), respectively. Substitution gives
\[
 c^2(n^2-4nd+d^2)=-4d(n-d),\qquad
 c^2(n^2+4nd+d^2)=8d(n+d),
\]
respectively. Both quadratic factors are nonzero. When \(|n|\ge5d\), their absolute values are at least \(d(|n|+d)\). Otherwise they are nonzero integers and the right side is at most \(48d^2\), giving \(c\le55\). Exact enumeration through 55 gives \((c,y)=(1,1),(2,-1)\) for the first cubic, \((2,0),(2,6)\) for the second, and no positive \(c\) for the third. The excluded inputs \(0,1,2\) have values \(128,1,-128\) respectively. No odd prime divides them.

In particular, two different sign pairs of size at most \(B\ge1\) require \(M\le 6B^3+16B\). Thus a prime square in the central band can have **at most one** positive root in \((X,2X]\) for sufficiently large \(X\), even without a parity restriction. More generally this is true for every \(p>\sqrt{48X^3+32X}\), apart from repeated representatives of the same sign pair, which are automatically impossible when \(p^2>4X\). The earlier collision estimate had an exceptional set at this scale. [Earlier norm argument](abc_transfer_recent_literature.md) · [Earlier central matching](abc_octic_middle_matching.md)

## A reciprocal relation among any three sign pairs

The product-to-sum identity at angle \(\theta=\pi/16\) gives
\[
                  s_5(s_1+s_3)=4.
\]
Indeed \(4\cos\theta\cos3\theta\cos5\theta=\cos9\theta+\cos\theta+\cos3\theta+\cos7\theta\) and the first and last terms cancel. The cyclic Galois action on the four sign pairs is transitive on their three-element subsets. In particular any three pairs can be ordered and signed as \(z,x,y\) with \(z(x+y)\equiv4\pmod M\). Each of the four pairs also occurs as the multiplier \(z\) in one of these identities.

If all three absolute representatives are at most \(B\), then \(M\le 2B^2+4\): otherwise the relation holds over the integers and \(z\mid4\). The only possible odd prime in the latter exception is 223 to its first power, since \(h(4)=-128\cdot223\). Below we exclude \(M=223\) when using this particular inequality (it is irrelevant to the asymptotic statements).

Let \(u_1<u_2<u_3<u_4\) be the sizes of the four pairs. For \(M\to\infty\), the cubics and the reciprocal relation imply
\[
  M\ll u_1 u_2^2,\qquad
  M-4\le 2u_2u_3,\qquad M-4\le 2u_1u_4.
\]
For the first inequality evaluate the appropriate cubic at the smallest two pairs, using \(1\le u_1\le u_2\). For the second, use the three smallest pairs. For the third, make the smallest pair the multiplier. As a result, when one root is of order \(\sqrt p\) modulo \(p^2\), it is the smallest, the next pair is \(\gg p^{3/4}\), the third is \(\gg p\), and the largest is \(\gg p^{3/2}\). The last assertion also follows from the spacing of the two companions whose signed sum is \(4/c\) modulo \(p^2\).

## What the stronger matching means

If a single input had two different primes \(p,q\ge aX^2\) with \(p^2q^2\mid h(c)\), then \(h(c)=m(pq)^2\) for a positive integer \(m=O_a(1)\) at large \(X\). Each fixed twist has finitely many integer points by the integral-point theorem for hyperelliptic curves. The same holds for \(p^4\mid h(c)\). Thus every sufficiently large shell has an **actual matching** in a fixed central band, on both the seed and prime sides. The seed-side observation uses familiar fixed-twist finiteness. The explicit cubic estimate is the improvement on the prime side. Neither limits the number of disjoint pairs. [Uniform per-twist integral bound used in the project](abc_octic_collision_literature.md) · [Explicit hyperelliptic height bound, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)

[Lean proof for the three cubic and reciprocal identities in any commutative ring where 2 is a unit](HenselSecantCompanions.lean) · [Exact field identities, integer zero tests, and modular replay](abc_hensel_companion_separation.py)

## An explicit seed-side bound valid for every odd input from 7

The existing octic cofactor descent admits an exhaustive finite application. If $d$ is the squarefree part of $h(c)$, then for **every odd $c\ge7$**
\[
              d>65536=16^4,\qquad
              \sqrt{h(c)/d}<c^4/256 .
\]
Hence there is at most one prime $p\ge c^2/16$ such that $p^2\mid h(c)$, and that prime's exponent is at most three. More generally the same exclusion holds for two square divisors $a^2,b^2$ whenever $(ab)^2\mid h(c)$ and $ab\ge c^4/256$. These inequalities rely on $0<h(c)<c^8$, which follows directly from the polynomial for $c\ge7$.

Indeed every prime divisor is split, hence $\pm1\bmod32$, and $h(c)\equiv1\bmod32$ for odd $c$. The square of its maximal square divisor base is $1\bmod32$, so $d\equiv1\bmod32$. There are exactly 443 squarefree $1<d\le65536$ with these properties. In $K=\mathbb Q(\zeta_{32})^+$ write $\theta=\sec(\pi/16)$ and $h(c)=N(c-\theta)$. The class number is one and every totally positive unit is a square. Each prime factor of $d$ picks one of eight conjugate prime ideals. The factorization $c-\theta=\beta\gamma^2$ with $\gamma$ integral consequently fixes $\beta$, up to a square unit, to be a product of the selected totally positive generators. This is the established descent. [Ideal orientation, unit signatures and splitting proof](abc_octic_cofactor_descent.md)

At a prime $q\mid d$, exactly one component of $\beta$ vanishes modulo $q$ in the eight embeddings. This fixes $c\bmod q$ to the corresponding residue of $\theta$. The quadratic characters of the other seven components must agree with those of $c-\theta$. These tests remove all orientations for 412 kernels. At an auxiliary split prime $\ell\nmid d$, the signs of $\beta$ must be attainable for some $c\bmod\ell$, allowing either sign at a zero of $c-\theta$. Six auxiliary primes $31,97,127,191,193,577$ suffice to eliminate the remaining kernels. The independently written replay proves total positivity by isolating all eight real roots in rational intervals, takes integer determinants for generator norms, enumerates admissible kernels by a multiplicative sieve and checks the sign conditions. It also retains at least one orientation for the known positive control $h(7)=193\cdot12289$. The supplied generators are verified input and need no trusted class-group computation at replay time. [Generator certificate](abc_octic_positive_generators_65536.txt) · [Independent standard-library replay](abc_octic_small_kernel_independent.py)

Finally $d=1$ is impossible. For odd $7\le c<33$ check by integer square root. For $c\ge33$ put $v=c^4-16c^2-48$. Direct expansion gives $v^2-h(c)=1792c^2+2176$, strictly between $0$ and $2v-1$, so $h(c)$ lies strictly between consecutive squares. This completes the all-height statement. In particular for $X<c\le2X$ and $p\ge X^2/4$, seed-side uniqueness already holds without any ineffective threshold. At a smaller fixed positive fraction of $X^2$, the earlier finiteness argument still applies.
