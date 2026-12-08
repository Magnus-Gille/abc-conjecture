# Where the prime powers of an exponential abc family occur

Let \(a>b\ge1\) be coprime and \(M_n^\pm=a^n\pm b^n\). The triples obtained from \(a^n,b^n,M_n^\pm\) are primitive. For fixed \(a,b\), proving abc on the minus family is equivalent to proving \(\log(M_n^-/\operatorname{rad}M_n^-)=o(n)\). The plus family has the same criterion. Both signs allow a uniform restriction on the primes where a failure could arise.

Put \(L=\log n/\log\log n\). Fix \(K\), \(0\le\beta<1/104\) and \(0<\eta<1/104-\beta\). For all sufficiently large \(n\), uniformly even for changing \(a,b\) with \(\omega(ab)\le K\),
\[
 \sum_{p\le n\exp(\beta L)} v_p(M_n^\pm)\log p
 \ll_{K,\beta,\eta} n\log a\;\exp(-\eta L).
\]
This bounds the prime powers with their full multiplicities. For fixed bases the logarithm of either whole number is \(n\log a+o(1)\). Hence a positive proportional radical deficit would have to come from repeated powers at primes above the displayed cutoff.

For the minus sign, the order \(d\) of \(a/b\) modulo an odd prime divisor divides \(n\). Write \(w_p=v_p(a^d-b^d)\). The lifting-the-exponent identity gives \(v_p(M_n^-)=w_p+v_p(n)\). The lifting terms have total logarithmic weight at most \(\log n\); the prime 2 costs \(O(\log a+\log n)\) by the corresponding identity at 2. At order \(d\), the primes to their initial powers divide the homogeneous cyclotomic value \(\Phi_d(a,b)\). It satisfies
\[
 \big|\log\Phi_d(a,b)-\varphi(d)\log a\big|\le\tau(d)\log a,
\]
by Möbius inversion and \(1/a\le1-(b/a)^j\le1\). The sum of these errors over \(d\mid n\) is at most \(\tau(n)^2\log a\).

To estimate the orders well below \(n\), take \(U\) uniform modulo \(n\) and \(J=\gcd(U,n)\). Then \(\Pr(J=j)=\varphi(n/j)/n\) for \(j\mid n\). For fixed \(0<\alpha<1\), the Chinese remainder theorem and a geometric series give
\[
 \log\mathbb E[J^\alpha]\ll_\alpha\sum_{p\mid n}p^{\alpha-1}
 \ll_\alpha(\log n)^\alpha=o(L).
\]
For the last bound split at \(\log n\); above this point use \(\omega(n)\ll\log n/\log\log n\). Put \(T=\exp(\gamma L)\) for fixed \(\gamma>0\). Markov's inequality bounds the mass from \(d<n/T\) by \(n\log a\exp(-\alpha\gamma L+o(L))\), plus the divisor-function error.

At large orders \(d=n/j\) with \(j\le T\), primes \(p\le Y=n\exp(\beta L)\) must satisfy \(p\equiv1\bmod d\). There are at most \(Yj/n\) possibilities for each \(j\). Since \(\varphi(n/j)\gg (n/j)/(1+\log\log n)\),
\[
 \sum_{j\mid n,\;j\le T}j
 \ll (1+\log\log n)\,\mathbb E[J^2\mathbf1_{J\le T}]
 \le \exp((2-\alpha)\gamma L+o(L)).
\]
Stewart's Theorem 1.2 at \(d\mid p-1\) gives \(w_p\le p\log a\exp(-\log p/(52\log\log p))\) once \(p\) exceeds a threshold depending only on \(K\). Here \(p\ge d+1\ge n/T\), so it bounds the mass at these orders by \(n\log a\exp((2\beta-1/52+(2-\alpha)\gamma)L+o(L))\), including the logarithm of each prime. Take \(\gamma=1/104-\beta\) and \(\alpha\) sufficiently close to one. For the plus sign apply the minus estimate at \(2n\), since \(a^n+b^n\mid a^{2n}-b^{2n}\). [Stewart, Theorem 1.2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf)

Excluding repeated powers at the remaining primes entails an independent arithmetic question. For odd \(p\), \(w_p=v_p(a^{p-1}-b^{p-1})\). If even the logarithmic mass of primes occurring exactly once were unbounded as \(n\) varies for \((a,b)=(2,1)\), this would prove infinitude of non-Wieferich primes in base 2. One cannot replace an order condition by a first-power condition. For example the entire fresh factor \(\Phi_6(19,1)=343=7^3\) has order six and contributes no valuation-one prime. [Murty and Séguin](https://qspace.library.queensu.ca/server/api/core/bitstreams/8c17cee3-6b0e-46ec-bcb9-9f0f335992d5/content)
