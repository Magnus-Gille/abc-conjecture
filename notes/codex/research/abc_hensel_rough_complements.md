# A sieve for complementary factors and the size of a secondary prime

For the odd-input octic \(h(c)=c^8-32c^6+160c^4-256c^2+128\), fix \(\delta,\eta>0\). Uniformly for \(1\le Y\le Z\le X^{1-\delta}\), the number of ordered pairs \((c,s)\) with
\[
 X<c\le2X,\quad c\text{ odd},\quad Y\le s\le Z,\quad s\mid h(c),
 \quad P^-(h(c)/s)\ge X^\eta
\]
is
\[
              \ll_{\delta,\eta} X\frac{1+\log(Z/Y)}{\log X}.            \tag{1}
\]
Here \(P^-\) denotes the least prime factor, with the convention that 1 has none, and \(h(c)>0\) for sufficiently large \(X\). The upper bound counts the divisors actually occurring in individual values, with multiplicity if there is more than one choice of \(s\) at the same seed.

### Proof

Let \(\rho(s)\) be the number of octic roots modulo odd \(s\); set it to zero for even \(s\) since odd inputs have odd values. It is multiplicative at odd coprime moduli. For \(q\equiv\pm1\bmod32\) it has \(\rho(q^e)=8\) for every \(e\ge1\), and it vanishes at other odd prime powers. For a fixed admissible \(s\), restrict the input to each of its root progressions, incorporating oddness modulo \(2s\). The variable on each progression runs over an interval of length \(L\asymp X/s\), which tends uniformly to infinity. For every split prime \(q\nmid 2s\) below \(z=X^\gamma\), the complementary roughness excludes all eight root classes in this variable. Here \(\gamma>0\) is a sufficiently small fixed constant depending on \(\delta,\eta\), chosen strictly below \(\eta\).

Apply [Montgomery's arithmetic large sieve, e.g. Theorem 16.4 in Kedlaya's notes](https://kskedlaya.org/ant/chap-largesieve2.html) with \(Q\asymp\sqrt L\). The sieve denominator is the sum up to \(Q\) of squarefree Euler weights \(\prod_{q\mid d}8/(q-8)\) over the included primes. Without the cutoff its total is \(\prod(1-8/q)^{-1}\). Under the normalized product measure the events \(q\mid d\) are independent with probabilities \(8/q\). Consequently the expectation of \(\log d\) is \(O(\log z)\), uniformly in \(s\). Choose \(\gamma\) so this is at most \(\tfrac12\log Q\). Markov's inequality retains at least half the total Euler weight below \(Q\).

Mertens' estimate for the two split classes among the sixteen odd classes modulo 32 shows that the full product with all split primes below \(z\) is comparable to \(\log z\). Removing those that divide \(s\) bounds the count for \(s\) by a constant times
\[
 \frac{X}{\log X}\frac{\rho(s)}s\prod_{q\mid s}(1-8/q)^{-1}.
\]
The product is used only for \(s\) supported on split primes. The summatory mean of the numerator weight is \(O(S)\) on \(s\le S\). Indeed \(\rho(n)\le a_K(n)\), the number of integral ideals of norm \(n\) in the fixed real cyclotomic field \(K=\mathbb Q(\zeta_{32})^+\), since a split prime has eight distinct prime ideals. The ideal-counting bound gives \(\sum_{n\le S}\rho(n)\ll S\). Expand the extra product as \(\sum_{d\mid s} k(d)\), where \(k\) is supported on squarefree split integers and \(k(q)=8/(q-8)\). Since \(\rho(dm)\le\rho(d)\rho(m)\) on odd integers, the sum with the extra product is at most a constant times \(S\sum_d k(d)\rho(d)/d\); its Euler factors are \(1+64/[q(q-8)]\). They converge absolutely. Summing over dyadic subintervals of \([Y,Z]\) proves (1).

### Two all-slope applications in the central shell

Suppose \(h(c)=p^2 q^k s\), where \(p,q\) are primes, \(aX^2\le p\le bX^2\), and the secondary prime is in \([V,W]\) with fixed polynomial lower bound \(V\ge X^\eta\). If \(V^k\ge X^{3+2\delta}\), then all resulting positive \(s\) are at most \(O(X^{1-2\delta})\le X^{1-\delta}\). They lie in one interval of ratio at most a fixed constant times \((W/V)^k\), by the upper and lower bounds on \(h(c)\) and \(p\). Each complementary factor \(p^2 q^k\) is rough at a fixed positive exponent, and a given \((c,s)\) has only boundedly many corresponding prime choices, by their sizes. Thus
\[
 \#(c,p,q)\ll X\frac{1+ k\log(W/V)}{\log X}.
\]
In particular a fixed multiplicative interval for either a secondary cube prime \(q\ge X^{1+\varepsilon}\) or a secondary prime \(q\ge X^{3+\varepsilon}\) in the raw cofactor costs \(O_\varepsilon(X/\log X)\). This remains \(o(X)\) uniformly on moving exponent intervals of width \(o(1)\). A positive population of central hits with such a secondary prime would therefore have to spread out in its **logarithmic exponent**, not merely move the center of the secondary prime range. More generally, any fixed compact measure-zero set of allowed exponents in the indicated open ranges contributes \(o(X)\) by a finite interval cover and (1). The bound summed over a fixed exponent interval of positive width can be of order \(X\).
