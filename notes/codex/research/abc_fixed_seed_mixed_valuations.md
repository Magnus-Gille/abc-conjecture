# The two factors of a dyadic layer and their multiplicity profiles

Consider only the fixed primitive start \((1,8,9)\), and put \(E_j=|d_j|\), \(c_j=9^{2^j}\), \(W_n=\prod_{j<n}E_j/\operatorname{rad}(E_j)\). All logarithms are natural. In the formulas below, write \(s=\sqrt{-2}\), \(u=\sqrt 2\), \(\lambda=1+s\), and \(m=2^j\). (The opposite choice for \(s\) gives the same unordered factors.) Define integers \(a,b\) by \(a+bs=\lambda^m\) and put

\[
 B=a^2+2b^2=3^m,\qquad M_{j,\sigma}=|B+4\sigma ab|\quad(\sigma=\pm1).
\]

The identity \(E_j=|\operatorname{Re}(\lambda^{4m})|=M_{j,+}M_{j,-}\) follows by expanding \((X^4+Y^4)/2=(X^2-Y^2)^2/2+(XY)^2\) at \(X=a+bs,Y=a-bs\). The recursion \(a,b\leftarrow a^2-2b^2,2ab\) starts at \(1,1\). Modulo 3 the state is \((2,2)\) for \(j\ge1\). Any common prime divisor of \(a,b\) would divide \(B=3^m\), so they are coprime. Both factors are odd and their gcd divides \(2B\) and \(8ab\), hence is one. Since \(4|ab|\le\sqrt2 B\), each factor is at most \((1+\sqrt2)\sqrt{c_j}\). Consequently

\[
 p^v\mid E_j\Longrightarrow p^v\le(1+\sqrt2)\sqrt{c_j},
 \qquad p^2\mid E_j\Longrightarrow p\le\sqrt{1+\sqrt2}\,c_j^{1/4}.
\]

These bounds apply to individual prime powers.

## Distinct valuations on each factor

For an integer \(M>1\), let \(T=\{v_p(M):p\mid M\}\), \(k=|T|\), and let \(r_t=\prod_{v_p(M)=t}p\). Thus \(M=\prod_{t\in T}r_t^t\) and \(\operatorname{rad}M=\prod_t r_t\). There are effective absolute constants \(C_0,C_1>1\) such that, for either \(M=M_{j,\sigma}>1\),

\[
  m\le C_0 C_1^k \log(2m)\prod_{t\in T}\log r_t. \tag{1}
\]

The count is the number of different multiplicities. Grouping by equal multiplicity is essential here.

For the proof use the real quadratic field \(F=\mathbb Q(u)\), where \(\mathcal O_F=\mathbb Z[u]\), and set \(\alpha=a+(2\sigma+u)b\). Its norm is \(B+4\sigma ab\). The ideals \((\alpha),(\bar\alpha)\) are coprime, since a common odd prime ideal would divide \(2ub\) and then \(a,b\), while their norm is odd. Every prime \(p\mid M\) therefore splits, and precisely one prime ideal above \(p\) divides \(\alpha\), to exponent \(v_p(M)\). In particular all these \(p\ge7\), since \(p\equiv\pm1\mod8\). The ring is norm-Euclidean by rounding the two rational coordinates, giving absolute norm of the error at most \(1/2\). Its units are \(\pm\varepsilon^b\) for \(\varepsilon=1+u\), as follows also by observing that no unit lies strictly between 1 and \(1+u\) at the positive real embedding.

For each \(t\), form the product of the selected prime ideals over \(p\mid r_t\), and take its generator \(g_t\). Multiply by a unit to place \( |g_t|/\sqrt{r_t}\) in \([\varepsilon^{-1/2},\varepsilon^{1/2}\)). Its conjugate satisfies the same weak bounds. Writing \(\xi_t=g_t/\bar g_t\), the logarithmic absolute height obeys \(h(\xi_t)\le(\log r_t+\log\varepsilon)/2\). Indeed the denominator ideal has norm \(r_t\), while the product of the two infinite-place contributions is at most \(\varepsilon\) as their absolute values are reciprocal. We have

\[
 \alpha=\pm\varepsilon^h\prod_t g_t^t,\qquad
 (\alpha/\bar\alpha)^2=\varepsilon^{4h}\prod_t\xi_t^{2t}. \tag{2}
\]

Both real embeddings of \(\alpha\) are \(O(\sqrt B)\), and each has size at least \(1/O(\sqrt B)\) by integrality and its nonzero norm. Since \(\sum_t t\ll\log M\ll m\), the balancing inequalities give \(h=O(m)\).

Work now in \(L=\mathbb Q(u,s)=\mathbb Q(\zeta_8)\). The prime 3 is unramified in \(L\). Choose a prime ideal \(P\mid(1+s)\), so \(v_P(\lambda)=1\) and \(v_P(a+bs)=m\), with valuation normalized to give \(v_P(3)=1\). Set
\[
 Z=\alpha/\bar\alpha,\qquad A=2\sigma+u,\quad A'=2\sigma-u,\qquad
 \eta=(-s+A)/(-s+A').
\]
At \(P\), both numerator and denominator of \(\eta\) are units, because their product is \( -4\sigma s\). Both conjugates of \(\alpha\) are units at \(P\), since \(3\nmid M\). Direct subtraction gives
\[
 Z-\eta=\frac{-2u(a+bs)}{(a+A'b)(-s+A')}.
\]
In particular \(v_P(Z-\eta)=m\) exactly. Direct multiplication in \(L\) gives the more specific identity
\[
  \eta=\varepsilon^\sigma\zeta_8,\qquad \zeta_8=(u+s)/2 .
\]
Since \(3\nmid8\), the nonzero number \((Z/\eta)^8-1\) still has valuation exactly \(m\). It already lies in the real quadratic field:
\[
  \Lambda=\varepsilon^{16h-8\sigma}\prod_t \xi_t^{8t}-1\in F.
\]
At the unique prime of \(F\) over 3 the ramification index is one and residue norm is 9; passing to \(L\) did not change that valuation.

Apply Proposition 3.10 of Bérczes, Evertse and Győry. In a field of degree \(d\) it bounds \(-\log|\Lambda|_v\) by
\[
 12(16ed)^{3n+2}(\log^*d)^2
 \frac{N(v)}{\log N(v)} \log\max(3,|b_1|,\ldots,|b_n|)
 \prod_{i=1}^n\max(h(\alpha_i),m(d)),
\]
where \(n\ge2\), \(m(2)=1/(\log6)^3\), and \(e\) in the constant is the base of natural logarithms. Here \(d=2,n=k+1,N(v)=9\) and \(-\log|\Lambda|_v=m\log9\). The unit height \(h(\varepsilon)=\log(\varepsilon)/2<1\), and every other height maximum is at most \(\log r_t\). For explicit exponent bounds, Cauchy–Schwarz gives \(|\alpha|,|\bar\alpha|\le3\sqrt B\); the bound on their ratio gives
\[
 |h|\le \frac{\log(3\sqrt B)}{\log\varepsilon}+\frac12\sum_t t
 \le\frac{\log3+(m/2)\log3}{\log\varepsilon}
     +\frac{\log\varepsilon+m\log3}{2\log7}\ \le 3m.
\]
Also \(t\le2m\), so the logarithm of the exponent bound is at most \(\log(56m)\). As \(108/(\log9)^2<23\), we have the completely explicit form of (1)
\[
 \boxed{\quad m<23(32e)^{3k+5}\log(56m)\prod_t\log r_t.\quad} \tag{1a}
\]
The only cited logarithmic estimate is the nonarchimedean part of the published theorem, which invokes Yu. [Article, Proposition 3.10](https://arxiv.org/pdf/1301.7168#page=12)

Let \(L_j=\log\operatorname{rad}M\). AM–GM in (1) gives \(m\ll\log(2m)(C L_j/k)^k\). In particular, if \(k\le k_0\) on a set of layers, \(L_j\gg_{k_0}(2^j/j)^{1/k_0}\) on that set. Unconditionally every \(p\mid E_j\) has \(p\ge2^{j+3}-1\). Indeed \(w=\lambda/\bar\lambda\) obeys \(w^{4m}=-1\pmod p\) in the split or inert norm-one group, so its order is \(8m\) and divides \(p-(-2/p)\). Write \(y_j=\log(2^{j+3}-1)\), and enlarge \(C\) so \(\log(Cx)/x\) is decreasing on \(x\ge\log7\). Then
\[
 \sum_t\log(C\log r_t)\le\frac{\log(C y_j)}{y_j}\,L_j .
\]
Taking logarithms of (1) yields, **on each of the two coprime factors**,
\[
  \log\operatorname{rad}M_{j,\sigma}\ge
  ((\log2)^2-o(1))\,j^2/\log j. \tag{3}
\]
For \(M=1\), there are no moving generators and the exact local valuation becomes \(m=v_3(\varepsilon^{8(2h-\sigma)}-1)\). From \(\varepsilon^8-1=576+408u\) one gets \(v_3(\varepsilon^8-1)=1\) at the inert prime. The odd-residue-characteristic lifting formula gives \(m=1+v_3(2h-\sigma)\le1+\log_3(6m+1)\), impossible for \(m\ge4\). Thus (3) applies to both factors at all sufficiently large depths. The corresponding coefficient for \(\log\operatorname{rad}E_j\) is \(2(\log2)^2\), and that for \(\log R_n\) is \(2(\log2)^2/3\) at scale \(n^3/\log n\). The order for \(E_j\) was already supplied by Stewart in v5 §4. The present argument locates a contribution of that order on each factor and retains the individual multiplicities before AM–GM. It makes no claim that the constants are sharp.

For a directly usable lower bound set \(C=(32e)^3\), \(D=23(32e)^5\). For any \(j\) and either nonunit atom, (1a) and the decreasing-ratio inequality give
\[
 \log\operatorname{rad}M\ \ge\
 \frac{y_j}{\log(Cy_j)}
 \left(\log m-\log\bigl(D\log(56m)\bigr)\right).
\]
For \(j=100,1000,10000\) the right-hand sides exceed \(159,23049,2150000\), respectively. The usual trivial bound applies if the display is negative. Both factors are nonunits for all \(j\ge2\) by the preceding lifting argument.

## Very large multiplicities in a hypothetical small-radical layer

Take \(K\ge1\) and \(L=L_j\). Bundle all \(p\) with \(v_p(M)\le K\) into one ideal generator, using their actual exponents, so its norm \(P_0=\prod_{v_p(M)\le K}p^{v_p(M)}\le\exp(KL)\). After balancing, the height of its conjugate ratio is \(O(1+\log P_0)\), and its exponent in (2) is 2. Omit an empty bundle. The other generators are indexed by \(t>K\) as before, and the same bounds on the unit exponent hold. With \(k_K=\#\{t>K\}\), \(L_{>K}=\sum_{t>K}\log r_t\), the same application of Proposition 3.10 yields
\[
 j\log2\le O(\log(j+1))+\log(1+KL)+
 \sum_{t>K}\log(C\log r_t). \tag{4}
\]
The sum is at most \(k_K\log(C L_{>K}/k_K)\) when \(k_K>0\). It is also at most \(L_{>K}\log(Cy_j)/y_j\). If along a sequence of layers \(L=O(j^A)\) for some fixed \(A\ge2\), and \(K=2^{\beta j}\) with \(0\le\beta<1\), then
\[
 k_K\ge\left(\frac{(1-\beta)\log2}{A-1}-o(1)\right)\frac{j}{\log j},\qquad
 L_{>K}\ge ((1-\beta)(\log2)^2-o(1))\frac{j^2}{\log j}. \tag{5}
\]
For the first bound, (4) initially gives \(k_K\gg j/\log j\) using \(\log(C L/k_K)\le A\log j+O(1)\). Substituting this bound gives the denominator \((A-1)\log j+O(\log\log j)\). The second follows from the decreasing-ratio bound. In particular a polynomial-sized **logarithm of the radical** on both factors would require this many distinct very large multiplicities on each. Controlling all such mixed profiles on the scale required for the fixed-orbit abc limit remains open.

## A fixed-support variant for other odd sums

Let \(S\) be a finite set of odd primes, and let \(H>1\) be supported on \(S\), \(D\) odd and coprime to \(H\), with \(0<|D|<H\). Put \(M=|H^2-2D^2|>1\), with groups \(r_t,k\) as above. Then
\[
 \log H\ll_S C^k\log(2\log H)\prod_t\log r_t. \tag{6}
\]
Use \(\alpha=H+Du\) in the same quadratic field \(F\). The conjugate ideals are coprime by the same norm argument. Choose \(\ell\mid H\) such that \(v_\ell(H)\log\ell\ge\log H/|S|\), and a prime \(P\mid\ell\) in \(F\). Since \(\ell\) is odd, \(P\) is unramified, \(D,u,\bar\alpha\) are units at \(P\), and
\[
 v_P((\alpha/\bar\alpha)^2-1)=v_P(4HDu/\bar\alpha^2)=v_\ell(H).
\]
Now \(d=2,n=k+1\ge2\) and the bounded powers in (2) are \(O(\log H)\), since \( |\alpha|,|\bar\alpha|\le(1+\sqrt2)H\). The finite set of possible places is absorbed by the implied constant. This proves (6) for the next-layer value of any fixed odd-sum orbit; no individual split of the layer is needed. The deep-multiplicity argument of (4) carries over, using the corresponding prime floor at a dyadic rank when available.

## Distance of the multiplicities from the multiples of an integer

For either atom and every integer \(2\le q\le m\), put
\[
 D_q(M)=\sum_{p\mid M}\operatorname{dist}(v_p(M),q\mathbb Z)\log p .
\]
Then, uniformly in \(q\),
\[
  1+D_q(M)\gg q/\log(2m). \tag{7}
\]
Choose nearest integers \(u_p\) to \(v_p(M)/q\), with residuals \(v_p(M)-q u_p=s_p\). Factor the oriented ideal \((\alpha)\) as \(I^qJ\), using the exponents \(u_p\) in \(I\) and signed exponents \(s_p\) in the fractional ideal \(J\). Each has a generator balanced by \(\varepsilon\), as before. More generally, for a fractional ideal supported at just the chosen orientations with signed exponents \(d_p\), its balanced generator \(g\) has
\[
 h(g/\bar g)\le\bigl(\sum_p|d_p|\log p+\log\varepsilon\bigr)/2.
\]
At a split pair the denominator of \(g/\bar g\) has exponent \(|d_p|\) on exactly one orientation, and the same archimedean normalization applies to a fractional norm. Hence the heights for \(I,J\) are \(O(1+(\log M+D_q)/q)\) and \(O(1+D_q)\), respectively. The residual unit power is \(O(m+q)\): the balanced logarithms differ from half the corresponding log absolute norms by \(O(1)\), and \(q\log N(I)+\log N(J)=\log M\). In the 3-adic linear form there are now three bases including the fixed fundamental unit. It follows that
\[
 m\ll \log(2m)\bigl(1+(\log M+D_q)/q\bigr)(1+D_q).
\]
Since \(\log M\ll m\), (7) follows by distinguishing \(D_q\le m\) from \(D_q>m\). If the distance of every multiplicity to \(q\mathbb Z\) is at most \(d>0\), this confines a log radical of at least \((c q/\log(2m)-1)/d\) to primes whose multiplicity is not divisible by \(q\). This estimate allows arbitrarily many distinct exponents. The same proof in the fixed-support setting of (6) replaces \(m\) by \(\log H\), with constants depending on \(S\).

## Radicals beyond the Stewart prime window

Define \(h=\log m\), \(H'=h/\log h\), \(a_*=1/51.9\), and fix \(0<\gamma<a_*/2\). For \(Y=m\exp(\gamma H')\), each atom separately satisfies
\[
 \sum_{\substack{p\mid M_{j,\sigma}\\p>Y}}\log p
 \ \ge\ (a_*-2\gamma-o(1))\,\frac{h^2}{(\log h)^2}. \tag{8}
\]
To see this, the sharpened order test places every possible prime in the two progressions \(\pm1\bmod 8m\). Stewart's valuation lemma applied to the fixed pair \(1+s,1-s\) at \(n=8m\) gives \(v_p(M)\ll p\exp(-a_*\log p/\log\log p)\log(8m)\). The ratio has infinite order since its trace \(-2/3\) is nonintegral. The pair has \((\lambda+\bar\lambda)^2=4,\lambda\bar\lambda=3\). For \(p\mid M\), \(w^{4m}=-1\bmod p\) and the factors \(w^{4m}-1\) and \(\bar\lambda\) are units, giving the required comparison of valuations. The unramified normalization applies. There are \(O(1+Y/m)\) progression candidates \(p\le Y\). With \(P_0=\prod_{p\mid M,\,p\le Y}p^{v_p(M)}\), this proves
\[
 \log P_0 \le m\exp(-(a_*-2\gamma-o(1))H').
\]
This type of estimate for small primes already appears in the companion manuscript. To localize the radical, group this entire small-prime part into one oriented generator of height \(O(1+\log P_0)\), and group the remaining primes by their exact valuations in (2). The bound analogous to (4) gives
\[
 \sum_{t}\log(C\log r_{t,>Y})\ge(a_*-2\gamma-o(1)) H'
\]
where the sum uses only nonempty groups of primes above \(Y\). Each \(\log r_{t,>Y}\ge\log Y\), and \(\log(Cx)/x\) is decreasing there. Thus the log radical above \(Y\) is at least the last display times \(\log Y/\log(C\log Y)\), which proves (8). If \(\log\operatorname{rad}M=O(j^A)\) along a sequence of layers, there are \(O(j^{A-1})\) actual primes in place of \(O(1+Y/m)\) candidates. On this sequence (8) holds with \(a_*-\gamma\) for the enlarged range \(0<\gamma<a_*\). [Stewart, Lemma 8 in the preprint](https://arxiv.org/pdf/1008.1274#page=10) · [Published paper, Lemma 4.3](https://doi.org/10.1007/s11511-013-0105-y)
## Endpoint primes and the first missing coindices

Put \(k=j+3\), \(w=\lambda/\bar\lambda\) and \(\chi=(-2/p)\). The selected norm-one group has size \(p-\chi\). In its split case \(w=\lambda^2/3\), so \(w^{(p-1)/2}=(3/p)\). In its inert case \(w=\lambda^{1-p}\), hence \(w^{(p+1)/2}=\lambda^{-(p^2-1)/2}=3^{-(p-1)/2}=(3/p)\). As \(w\) has exact order \(2^k\) when \(p\mid E_j\), writing \(p=2^k h+\chi\) gives \((3/p)=-1\) if and only if \(h\) is odd.

For \(p\mid E_j\), we have \(p\equiv\chi\bmod8\). Thus quadratic reciprocity gives \((3/p)=\chi(p/3)\). If \(h\) is even this forces \(p\equiv\chi\bmod3\), so \(6\mid h\). If it is odd then \(p\equiv-\chi\bmod3\), hence \(h\equiv(-1)^k\chi\bmod3\). All three coindices \(h=2,3,4\) are impossible. At \(j\ge1\) the two signed atoms satisfy \(B+4\sigma ab\equiv1\bmod8\) and \(B+4\sigma ab\equiv\sigma\bmod3\). Accounting also for negative values gives \((3/M_{j,\sigma})=\sigma\). Hence the minus atom always contains an odd-multiplicity prime with odd coindex. The corresponding parity-weighted number is even for the plus atom.

Both endpoints \(N=2^k\pm1\) satisfy the exact formula
\[
  \gcd(N,E_{k-3})=
  \begin{cases}
  N &\text{if }N\text{ is prime},\\
  1 &\text{if }N\text{ is composite}.
  \end{cases}
\]
Indeed, if \(N=2^k-1\) is prime, \(k\ge3\) is odd and \(N\equiv7\bmod24\), giving \(\chi=-1,(3/N)=-1\). If \(N=2^k+1\) is prime for \(k\ge3\), \(k\) is a power of two, \(N\equiv17\bmod24\), and \(\chi=+1,(3/N)=-1\). In either case the group has order \(2^k\), and the half-group power proves \(w\) generates it. Hence \(w^{4m}=-1\bmod N\), giving \(N\mid E_{k-3}\). If \(N\) is composite, each of its prime divisors is below \(2^k-1\), the rank floor. More generally, if \(N=h2^k\pm1<(2^k-1)^2\) has any common prime \(p\) with this layer then \(N/p<2^k-1\) and \(N/p\equiv\pm1\bmod2^k\), forcing \(N=p\). At \(k\) other than primes and powers of two the endpoints are composite, so
\[
  P^-(E_j)\ge5\cdot2^{j+3}-1
\]
on a set of depths of natural density one. The exceptional endpoint cases are explicit. For example, the published primality of \(2^{136279841}-1\) identifies it as the least prime divisor at depth \(136279838\), without a claim on its square. [GIMPS list](https://www.mersenne.org/primes/)

The companion program independently Lucas–Lehmer-tests its Mersenne exponents, then computes \(y_j=d_j/c_j\bmod p^2\) from \(y_0=-7/9\) by \(y\leftarrow1-2y^2\). It decomposes \(y=a+pb\) and uses \(2^k=p+1\) for the modular products. With \(a^2=r+pq\), the lifted square is \(r+p(q+2ab)\bmod p^2\). At the requested depth, \(a=0,b\ne0\) certifies multiplicity exactly one. The output shows \(k,j\), the result, and the low 64 bits of \(b\) in hexadecimal for comparison. An ordinary independent modular loop verifies every state through \(k=607\). The source list begins at \(k=3\); \(2^2-1=3\) divides the starting sum.

## Number-field-sieve polynomials for the next composite layers

There is a compact algebraic input for an independent second factorization method. For an integer \(d\ge1\), write \(m=dn+r\), \(0\le r<d\), and \(x+ys=\lambda^n\). Form polynomials \(P,Q\) by
\[
  P(X)+sQ(X)=\lambda^r (X+s)^d.
\]
Then \(f(X)=P(X)^2+2Q(X)^2+4\sigma P(X)Q(X)\), homogenized to degree \(2d\), takes the value \(B+4\sigma ab\) at \((x,y)\). Thus \(f\) and \(g(X)=yX-x\) share a root modulo every residual factor coprime to \(y\). This supplies an exact special number field sieve polynomial pair. The Python script checks the integer identity and modular common root before printing CADO-format coefficients. At \(j=9,d=3\), the sextics for the minus and plus atom, respectively, in ascending coefficients are
\[
 (8,336,588,-560,-186,84,17),\qquad (136,-336,-372,560,294,-84,1).
\]
Both are irreducible over \(\mathbb Q\) by exact polynomial factorization (also checkable by PARI). The common linear coefficients have 41 decimal digits. The formulas also apply to any later composite residual. At layer 9 both demonstrated residuals are in fact primes, as certified below.

```sh
g++ -O3 -std=c++17 abc_fixed_seed_mersenne.cpp -o /tmp/mersenne_endpoint -lgmpxx -lgmp
/tmp/mersenne_endpoint 216091
python3 abc_fixed_seed_snfs.py 9 -1 --half-degree 3
python3 abc_fixed_seed_snfs.py 9 1 --half-degree 3
```
## Concentration over a prefix

At fixed \(n\), the two atom streams each have log mass
\[
  \sum_{j<n}\log M_{j,\sigma}=(2^n-1)\log3+O(n).
\]
The individual upper bounds follow from \(M_{j,\sigma}\le(1+\sqrt2)3^{2^j}\), while the sum of the two left-hand sides is exactly \(\log c_n-\log R_0-F_n\) in the normalization of v5. Its unconditional Baker estimate gives \(F_n=O(n)\). Therefore any set of \(r\) distinct prime divisors of the prefix can contribute to \(\log W_n\) at most \(\log c_n\) times the sum of the \(r\) largest numbers in
\[
  1/4,\ 1/4,\ 1/8,\ 1/8,\ 1/16,\ 1/16,\ldots
\]
plus \(O(r)\) in the unnormalized logarithm. Indeed each touched factor contributes at most \(2^j\log3+\log(1+\sqrt2)\), irrespective of how many of the selected primes it contains. The displayed sequence lists the possible normalized capacities in decreasing order. On removing an arbitrary moving set of at most \((2-\delta)n\) primes for fixed \(0<\delta<2\), at least \(\delta n\) of the \(2n\) factors are untouched, since the factors have pairwise disjoint support across depths and signs (unit factors can be counted at the first two depths). Summing (3) over even the earliest such remaining factors shows the surviving radical has log at least \(((\log2)^2\delta^3/12-o_\delta(1)) n^3/\log n\). This estimate concerns removal of prime supports that may depend on the entire observed prefix.

## Height dependence when the starting sum varies

In the fixed-support proof (6) one can sum the local bounds over all prime divisors \(\ell\) of \(H\). Put \(f_\ell=1\) if \((2/\ell)=1\) and \(f_\ell=2\) otherwise, and define
\[
  \Delta(H)=\sum_{\ell\mid H}\frac{\ell^{f_\ell}}{f_\ell^2\log\ell}.
\]
For \(M=|H^2-2D^2|\ge1\) as in (6), and \(k,r_t\) its multiplicity groups, one has
\[
 \log H\ \le\ 12(32e)^{3k+8}\Delta(H)\,
             \log(11\log H)\prod_t\log r_t. \tag{9}
\]
Indeed the source provides \(v_\ell(H)\log N(P_\ell)\) on the left and a factor \(N(P_\ell)/\log N(P_\ell)\) on the right, with \(N(P_\ell)=\ell^{f_\ell}\). Multiply the result by \(\log\ell/\log N(P_\ell)\) and sum. In (2), \(|h|\le1+(\log H)(1/\log\varepsilon+1/\log7)\), by \(|\alpha|,|\bar\alpha|\le\varepsilon H\) and \(M\le H^2\). Thus \(4|h|,2t\le11\log H\) for \(H\ge 3\). For \(k=0\) the unit expression is nontrivial since \(HD\ne0\); pad with the base 1 of exponent zero so that \(n=2\). The extra three powers of \(32e\) give a single uniform inequality including this case.

For an arbitrary primitive odd-sum start and \(j\ge1\), apply (9) with \(H=c_0^{2^{j-1}}\), \(D=d_{j-1}\), \(M=E_j\). Write \(X=\log\log H\), \(y=\log(2^{j+2}-1)\) and \(C=(32e)^3\). For \(p\mid E_j\), the general-seed norm-one group has an element of exact order \(2^{j+2}\): one may use
\[
 z=\frac{b_0-a_0+2\sqrt{-a_0b_0}}{c_0},\qquad
 d_j=-c_j\,(z^{2^j}+z^{-2^j})/2.
\]
At good odd \(p\) the vanishing term implies \(z^{2^{j+1}}=-1\); primality and support disjointness exclude all ramified primes and denominator divisors. Thus \(\log p\ge y\). Just as in (3), (9) gives
\[
 \log\operatorname{rad}E_j\ \ge\
 \frac{y}{\log(Cy)}
 \left[X-\log\bigl(12(32e)^8\Delta(c_0)(\log11+X)\bigr)\right]. \tag{10}
\]
In particular the coefficient \((\log2)^2-o(1)\) at scale \(j^2/\log j\) holds uniformly over **varying** starts whose largest prime divisor of \(c_0\) is \(\exp(o(j))\), since \(\Delta(c_0)\ll P^+(c_0)^3\) and \(X\ge(j-1)\log2+O(1)\). This includes all fixed finite supports with no restriction on initial height. For fixed \(j\) and support, (10) instead gives a positive fixed power of \(\log c_0\) in the radical as \(c_0\to\infty\). One fixed odd prime divisor \(\ell\mid c_0\) also suffices for the uniform depth coefficient if \(\log\log\log c_0=o(j)\): keep that single place, giving a left side at least \(2^{j-1}\log\ell\) in (9) and the loss \(\log(\log11+X)=o(j)\). These statements concern the ordinary radical and preserve the distinction between varying starts and one fixed infinite orbit.

## Finite layer 8

At depth 8, \((1,8,9)\) has the following two absolute factors:
\[
\begin{aligned}
M_{8,-}&=300763574863926648505537128214767651011604235161282835747783045847573962058217862744685271883683936645478950261877360334849,\\
M_{8,+}&=22746670109637182975657554635445044783166533544224559764573396987501816798684990862681733575464717601855619180779561463807.
\end{aligned}
\]
The minus factor has four distinct primes:
\[
 72093265919,\quad 836364235409407,\quad 10660104653105153,\quad
 467922163704625702106890374071833829632112130620455624270004936953812859526195201.
\]
The plus factor consists of the following four distinct primes:
\[
  51199,\quad 19269833616359423,\quad
  35346628747352665486520851545365559798134962335743,\quad
  652274480182619534229931574462613050238582150055937.
\]
YAFU 3.1.9 SIQS split the final 101-digit cofactor at 22:52 UTC on 2026-12-02 after 4,482,824 polynomials, 125,334 relations, 1,888 Lanczos iterations and seventeen dependencies. The factor discoverer's probable-prime labels are superseded by complete recursive Pocklington certificates from the \(n-1\) factorizations. The standard-library checker computes \((c_j,d_j)\) and both factors from the seed, checks the complete allocation of all eight distinct prime roots, and verifies all certificate nodes. The E8 number has 244 decimal digits. Together with the previously certified prefix through layer 7, this proves \(W_9=1\). With the independent layer-9 certificate below it proves \(W_{10}=1\).

The separate file `abc_fixed_seed_atom_valuation.py` checks the coefficients of \(\alpha^8-\varepsilon^{8\sigma}\bar\alpha^8\) in \(\mathbb Z[\sqrt2]\) modulo \(3^{2^j+1}\) and verifies the exact valuation on each atom through \(j=13\). The field proof above covers arbitrary \(j\).

For the endpoint experiment, `abc_fixed_seed_fermat.py` checks one proper divisor for each \(F_5,\ldots,F_{19}\) by modular powering, and checks the exact positive-endpoint quotients \(13,175,10245\) at \(p=17,257,65537\). The search uses the GIMPS published completeness of the Mersenne-exponent list in this low range; it independently confirms each candidate's primality and square lift, without repeating the exclusion of every nonlisted exponent. Since coindices \(2,3,4\) are impossible, these are also exhaustive checks of a moving prime interval at every intermediate rank. [FermatSearch factor table](https://www.fermatsearch.org/factors/faclist.php) · [GIMPS Mersenne list](https://www.mersenne.org/primes/)

## Certified squarefreeness at layer 9

The earlier \(10^{14}\) census singles out 270337 to exponent one. The entire 245-digit minus atom is prime. Dividing the plus atom by 270337 leaves a 239-digit prime. This gives three distinct primes and proves \(W_{10}=W_9\). The two large factors have independently replayed elliptic primality certificates with 30 and 32 rows, respectively. Their two terminal primes and 270337 are proved by 24 recursive Pocklington nodes; exact integer evaluation of both the orbit and the factorization is part of the verifier. PARI generated the elliptic-curve data. Verification only needs Python's standard library and the repository's existing Pocklington verifier. In each row the auxiliary prime is larger than the Hasse bound at any possible prime factor no larger than the square root of the candidate. A certified nonzero affine point of that order then excludes every such divisor. The files are `abc_fixed_seed_verify_layer9.py`, `abc_fixed_seed_layer9.ecpp.json`, and `abc_fixed_seed_layer9_leaves.pocklington.json`.


The completed Mersenne run proved exact multiplicity one for all 30 listed exponents \(3\le k\le216091\), up to a prime of 65,050 digits at depth 216088. The next GIMPS-listed Mersenne exponent is 756839. The Fermat certificate covers all powers of two below that exponent. Using the established completeness of the Mersenne list in this range, the following moving-window computation therefore covers every intermediate depth:
\[
  0\le j\le756835,\quad p<5\cdot2^{j+3}-1
  \quad\Longrightarrow\quad v_p(E_j)\le1 .
\]
This is a finite statement about the low-coindex window. The independent all-depth census through \(10^{14}\) concerns an absolute bound on \(p\); the two ranges complement each other.

At layer 10, the prior small-prime census gives \(4087807,897769471\) on the minus factor and \(8191,65934172159\) on the plus factor, all to valuation one. The remaining cofactors have 472 and 475 digits respectively. Both fail the exact base-2 Fermat primality condition, providing direct compositeness witnesses. Their squarefreeness remains unresolved.

[A shorter real-quadratic proof and its extension to square/twice-square legs](abc_fixed_seed_real_atom_extension.md) · [All ten squarefree layers, standard-library replay](abc_fixed_seed_layer8.md)
