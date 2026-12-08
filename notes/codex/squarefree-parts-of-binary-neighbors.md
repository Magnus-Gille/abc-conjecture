# Squarefree parts of the two neighbors of \(2^N\)

Write \(2^N+\sigma=d y^2\) for \(\sigma\in\{-1,1\}\), \(N\ge2\), and \(d\) squarefree. Apart from \(2^3+1=9\), one has the effective bound
\[
 d\gg {N^2\over\log^2(2N)} .
\]
Here \(d\) uses only primes of odd valuation, and divides the radical. This gives a constraint on the large repeated prime factors which survive the [same-sign classification](same-sign-neighbors-of-powers-of-two.md).

Put \(D=2^{N\bmod2}d\), \(T=2^{N+1}+\sigma\), \(U=2^{\lfloor N/2\rfloor+1}y\). Then \(T^2-DU^2=1\). For \(d>1\), \(D\) is nonsquare and has an odd prime factor. Let \(t+u\sqrt D>1\) be the fundamental positive integral norm-one solution. If \(T+U\sqrt D=(t+u\sqrt D)^m\), then **\(m=1\) for plus, \(m=1\) for minus and odd \(N\), and \(m=2\) for minus and even \(N\)**.

Indeed \(T=C_m(t)\) for the Chebyshev polynomial \(C_m\) of the first kind. For odd \(m>1\), \(t\) is odd since \(C_m(t)\equiv t\bmod2\). The positive integer
\[
 {C_m(t)-\sigma\over t-\sigma}
\]
exceeds one and is odd. Its parity follows by evaluating the polynomial quotient modulo 2 at \(t\equiv\sigma\), where its value is \(C_m'(\sigma)=m^2\). This contradicts \(T-\sigma=2^{N+1}\).

For \(m=2h\), write \((t+u\sqrt D)^h=v+w\sqrt D\). The plus sign would give \(T-1=2D w^2\), impossible. For minus we get \(T+1=2v^2=2^{N+1}\). Thus \(N\) is even and \(v=2^{N/2}\) is even. Since \(v=C_h(t)\), both an even \(h\) and an odd \(t\) are impossible, by the doubling identity and the Chebyshev recurrence. If \(h>1\), \(C_h(t)/t\) is an odd integer greater than one. Its parity follows from \(C_h'(0)=(-1)^{(h-1)/2}h\) at even \(t\). Therefore \(h=1\). Conversely in this minus/even case \(2^{N/2}+y\sqrt D\) is already a positive integral solution whose square is \(T+U\sqrt D\).

Hua's bound for this integral Pell equation gives \(\log(t+u\sqrt D)<\sqrt D(\log(4D)+2)\). Thus \(N\log2<2\sqrt{2d}(\log(8d)+2)\). If \(d\le N^2\), replace the logarithm by \(\log(8N^2)\); if \(d>N^2\), the displayed lower bound for \(d\) already holds. A direct continued-fraction census for \(2\le N\le100\), with recursive factorization certificates, found 147 fundamental traces, 50 traces of index two, and the exceptional square 9. [Hua's theorem](https://doi.org/10.1090/S0002-9904-1942-07768-8) · [Integral Pell regulator and explicit bound, Lenstra, p. 16–17](https://library.slmath.org/books/Book44/files/01lenstra.pdf)

In particular, suppose \(2^N\pm1=p^i q^j\) with two different primes and \(j\) even. Then \(i\) is odd, since the binomial is not a square with two prime factors. Its squarefree part equals \(p\). Consequently this case is excluded along any unbounded sequence with \(p=o(N^2/\log^2 N)\), on **both** sides. When \(p,q\) both occur to odd exponents the squarefree part is \(pq\); the bound alone permits large repeated factors.
