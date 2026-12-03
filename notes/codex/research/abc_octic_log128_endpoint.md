# An elementary cofactor endpoint at logarithmic exponent log 128

For odd consecutive-seed inputs $c$, let $h(c)=c^8-32c^6+160c^4-256c^2+128$ and $m(c)=\operatorname{sf}(|h(c)|)$. For every fixed $\gamma<\log128$,
\[
 \#\{3\le c\le X:\ c\text{ odd},\ m(c)\le X(\log X)^\gamma\}=o_h(X).
\]
This uses the balanced-generator sieve and uniform three-embedding unit-equation bound from the kernel-height note. It strengthens the separate root-discrepancy logarithmic endpoint $\log\sqrt 8$ and does not use a determinant-method estimate. The previously proposed fixed-power determinant bound already implies a stronger endpoint for this specific octic.

Write $H=\log\log X$, $M=X(\log X)^\gamma$, $\delta=1/1000$ and $z=X^{\delta/H}$. For any fixed $\lambda<1$ almost every odd $c\le X$ has at least $\lambda H$ distinct primes $p\le z$ with $p\parallel h(c)$. Indeed for the uniform distribution on odd inputs the count of split $p\le z$ dividing $h(c)$ has mean $\sum_{p\le z,\,p\equiv\pm1\,(32)}8/p+O(z/X)=H+o(H)$. By CRT the variance is $O(H+z^2/X)$. The expected number among them for which $p^2\mid h(c)$ is $O(1+z/X)$ using the eight Hensel lifts. Chebyshev and Markov give the assertion.

Choose $1/128<\lambda<1$, put $u=1/128$, $\kappa=127/128$, $v=\lfloor\lambda H\rfloor$, $k=\lfloor(\lambda-u)H\rfloor$. For a balanced coefficient vector $\beta$ associated with such $c$, every one of these primes has a unique zero residue coordinate in $\beta$, and the other seven coordinates have their prescribed quadratic signs. Call its set of correct single-zero residues $A_p$. It has density
\[
 s(p)=\frac{8u}p(1-1/p)^7\quad(p\equiv\pm1\bmod32),
\]
and is disjoint from the forbidden set $B_p$ of density $g(p)=8\kappa(1-1/p)^7/p$. At other primes use empty sets. A vector having at least $v$ correct primes through $z$ is counted at least $\binom vk$ times by selecting $k$ distinct such primes. Write $e$ for their squarefree product, so $e\le z^k\le X^\delta$.

For fixed $e$, require $\beta\bmod p$ to be in $A_p$ at each $p\mid e$, and avoid all $B_p$ with $p\nmid e$ through $R=M^{1/64}$. On an integer coefficient box of side $L\asymp M^{1/8}$, apply the Selberg weights on $d\le R$ coprime to $e$. For $D=[d_1,d_2]$ the joint box count is
\[
       L^8 s(e)g(D)+O(8^{\omega(eD)}L^7),
\]
since $eD\le X^\delta R^2<L$. This follows by CRT as in the height-sieve note, using at most $8^{\omega(eD)}(eD)^7$ residue classes. The sum of the errors over every selected $e$ and every pair of weights is $O(X^\delta R^{2+o(1)}L^7X^{o(1)})=O(X^{0.92})$. The Selberg denominator still satisfies $G_e(R)\gg(\log M)^{\kappa-o(1)}$ uniformly: deleting at most $k$ primes from the truncated Euler product costs at most $\exp(O(\sum_{i\le k}1/i))=k^{O(1)}=(\log M)^{o(1)}$, while deletion can only decrease the mean of $\log d$ in the Markov truncation. Thus, writing $\mathcal V$ for the number of viable balanced vectors with at least $v$ correct small primes,
\[
 \mathcal V\ll M(\log M)^{-\kappa+o(1)}
     \frac{(\sum_{p\le z}s(p))^k}{k!\binom vk}+O(X^{0.92}).
\]
Now $\sum_{p\le z}s(p)=(u+o(1))H$. The factorial ratio is $((u+o(1))H)^k(v-k)!/v!$. Stirling's formula shows its logarithm, divided by $H$, tends to $-\lambda\log(\lambda/u)+\lambda-u$. Therefore
\[
       \mathcal V\ll M(\log M)^{-1+\lambda-\lambda\log(128\lambda)+o(1)}+O(X^{0.92}).
\]
The exponent tends to $-\log128$ as $\lambda\uparrow1$. Choose $\lambda$ so that adding $\gamma$ leaves a strictly negative exponent. Each surviving vector accounts for $O_h(1)$ integral inputs at any height by the uniform unit-equation argument. The discarded atypical inputs form $o(X)$, proving the result.

Since $h(c)\asymp X^8$ on a sufficiently large dyadic shell $X<c\le2X$, this also removes square bases $p\gg X^{7/2}/(\log X)^{\gamma/2}$ at density level for every $\gamma<\log128$. This approach yields a logarithm at the critical exponent, not an estimate for a new fixed-power interval of middle-range primes.
