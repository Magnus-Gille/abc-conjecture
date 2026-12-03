# Local constants and finite counts beyond depth three

Research checkout `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. For the consecutive seeds $(t,t+1,2t+1)$ use the disjoint simple root counts in the [depth-three audit](abc_consecutive_seed_w3_audit.md). Write

$$
 r_n(p)=\sum_{j=1}^{n-1}2^j\mathbf 1_{p\equiv\pm1\bmod 2^{j+2}},\qquad
 D_n^{\rm loc}=\prod_{p>2}(1-r_n(p)/p^2).
$$

The squarefree quartic theorem gives the natural density $D_3^{\rm loc}$ as in the previous audit. At greater depth these local products bound the upper natural densities. Equality needs a large-prime-square estimate.

## Outward enclosures

| Product | Lower endpoint | Upper endpoint |
|---|---:|---:|
| $D_3^{\rm loc}$ | 0.920842937590626824108579688 | 0.920842937590626824108582414 |
| $D_4^{\rm loc}$ | 0.910841532080945074633639667 | 0.910841532080945074633673163 |
| $D_5^{\rm loc}$ | 0.908525870120506336992390624 | 0.908525870120506336992718058 |
| $D_6^{\rm loc}$ | 0.905838291109847539335226759 | 0.905838291109847539338105998 |
| $D_7^{\rm loc}$ | 0.904798074990388345630201082 | 0.904798074990388345654335088 |
| $D_\infty^{\rm loc}$ | 0.904643863389551305 | 0.904643877328214496 |

The finite-depth intervals take corrected Euler factors through $10^5$. The infinite-depth interval uses a direct segmented sieve through $10^9$. The local decrement at six exceeds the decrement at five. At $p=127$ the number of new forbidden classes doubles from 16 to 32. For any fixed depth $n\ge3$, the lower density of seeds with $W_3=1$ and $W_n>1$ is at least $D_3^{\rm loc}-D_n^{\rm loc}$. This gives 0.01000140550968 at depth four and 0.01231706747012 at depth five, rounding both down. Each follows by subtracting an upper-density bound from the known depth-three density. The same argument for all depths gives the lower bound 0.01619906026241 for the event that $W_3=1$ and some later $W_n>1$.

### Exact character correction

Let $\mathcal X$ be the multiset union of all even characters at moduli $2^{j+2}$, $1\le j<n$, regarded as characters at modulus $2^{n+1}$. A character that occurs at several moduli has a separate slot at each. By character orthogonality the sum of values at an odd prime is $r=r_n(p)$. Let $\mathcal Y$ be the multiset of products from distinct unordered pairs of slots in $\mathcal X$. Its sum of values is $e=(r^2-\sum_{\chi\in\mathcal X}\chi(p)^2)/2$. Put $z=p^{-2}$ and

$$
 B_2(p)=\prod_{\chi\in\mathcal X}(1-\chi(p)z),\quad
 B_4(p)=\prod_{\psi\in\mathcal Y}(1-\psi(p)z^2),\quad
 C_p=\frac{1-rz}{B_2(p)B_4(p)}.
$$

The two lowest terms of $\log(B_2(p)B_4(p))$ are $-rz-r^2z^2/2$, exactly those of $\log(1-rz)$. The product $D_n^{\rm loc}$ equals $\prod_{p>2} C_p/(A_2A_4)$, where $A_i$ is the product of $L(i,\cdot)$ over the corresponding multiset. The character products are positive because real factors are positive and other factors pair with their conjugates.

For exact Euler factors, let $G_k=(\mathbb Z/2^k)^\times/\{\pm1\}$ for $k\ge2$. The product of $1-\chi(p)w$ over all its characters is $(1-w^{\ell})^{|G_k|/\ell}$, where $\ell$ is the order of $p$ in $G_k$. Write $v=\max(v_2(p-1),v_2(p+1))$. The representative $p$ or $-p$ congruent to $1\bmod4$ has order $2^{\max(0,k-v)}$, by successive squaring. For primitive characters of conductor $2^k$ divide the full product at $k$ by the full product at $k-1$. The exponents in each multiset are constant on the primitive characters of a given conductor. This follows because raising the characters to any odd power permutes the slots of $\mathcal X$ and its unordered pairs. The principal character on the odd integers uses $G_2$.

For primitive even $\chi$ of conductor $q=2^k$, $k\ge3$, let $S_s(\chi)=\sum_{a\bmod q}\overline{\chi(a)}B_s(a/q)$. The finite Fourier transform of $\overline\chi$ at odd $m$ equals $\chi(m)$ times its value at 1. It vanishes at even $m$ by pairing $a$ and $a+q/2$, because $5^{q/8}\equiv1+q/2\pmod q$ and $\chi$ is primitive. Thus its magnitude at 1 is $\sqrt q$ by Parseval. The character is even, so the cosine transform has the same value as the exponential transform. Inserting the Fourier series of $B_s$ gives

$$
 |L(2,\chi)|^2=\pi^4|S_2(\chi)|^2/q,\qquad
 |L(4,\chi)|^2=\pi^8|S_4(\chi)|^2/(9q).
$$

The principal odd-argument values are $\pi^2/8$ and $\pi^4/96$. [Bernoulli Fourier series, DLMF 24.8.1](https://dlmf.nist.gov/24.8.E1)

Write $m=q/4$, $d=m/2$ and let $x_i$ be the least positive representative of $5^i\bmod q$ for $0\le i<m$. The primitive even characters take at 5 the primitive $m$th roots of unity. Pair $x_i$ and $q-x_i$ in the sums and omit the constant coefficients of $B_2,B_4$, which give zero for nonprincipal characters. The numerators of $S_2,S_4$ are the evaluations at these roots of

$$
 C_2(Y)=2\sum_{i=0}^{m-1}x_i(x_i-q)Y^i,\qquad
 C_4(Y)=2\sum_{i=0}^{m-1}x_i^2(x_i-q)^2Y^i,
$$

with denominators $q^2,q^4$ respectively. The product of the evaluations is the determinant of multiplication by $C_s$ in $\mathbb Z[Y]/(Y^d+1)$, by diagonalizing over the distinct complex roots. Thus after stripping $\pi^{2sd}$, the product of $|L(s,\chi)|^2$ over this primitive set is the square of that integer determinant divided by $q^{(2s+1)d}$, and additionally by $9^d$ at $s=4$. The positive square root gives the $L$-product. The script uses fraction-free integer elimination, rational square-root bounds and alternating rational bounds from Machin's identity for $\pi$.

For $R=2^n-2$, $E=R(R-1)/2$, and $\delta=(P+1)^{-2}$, the remainder bound for the logarithmic series yields

$$
 \left|\sum_{p>P}\log C_p\right|\le b=\frac1{5P^5}
 \left(\frac{R^3}{3(1-R\delta)}+\frac{R}{3(1-\delta)}
             +\frac{E\delta}{2(1-\delta^2)}\right).
$$

The first two terms bound the remainders after the quadratic term for $\log(1-rz)$ and the $R$ factors of $B_2$. The last bounds the remainder after first order in $z^2$ for the $E$ factors of $B_4$. Use the integral bound $\sum_{m>P}m^{-6}\le1/(5P^5)$. The omitted product lies in $[1-b,1/(1-b)]$. Rounding each multiplication down and up in units of $10^{-45}$ encloses the corrected finite product. Interval exponentiation by repeated squaring keeps the intermediate arithmetic small. The depth-three product also overlaps the previously established independent interval. An independent Hurwitz-zeta evaluation reconstructed the primitive products at $s=2,4$ for the six conductors 8 through 256. At 75-digit working precision the largest relative discrepancy from the exact formulas was $3.9\times10^{-75}$. Root counts and root sets are checked exhaustively modulo $p^2$ for $p\le101$.

### Infinite local depth

At an odd prime $p$, the all-depth root count is $r_\infty(p)=2^{v-1}-2$ with $v$ as above. Write $q=2^{j+2}$. The contribution of one layer to the sum of bad-class proportions is at most

$$
 2^j\sum_{k\ge1}\big((kq-1)^{-2}+(kq+1)^{-2}\big)
 \le 2^{j+1}\zeta(2)/(q-1)^2.
$$

This is summable in $j$, so the infinite-depth Euler product converges to a positive number. It is the limit of the finite-depth local products by absolute convergence. The all-depth good set along integer seeds has upper natural density at most this product, since a finite prime cutoff only involves finitely many layers. For the cutoff $p>P$ and each $q\le P+1$, let $a$ be the first integer exceeding $P$ in each signed progression, with $k\ge1$. The progression sum is at most $a^{-2}+1/(qa)$ by integration. For $q\ge q_0$ with $q_0$ the first power of two exceeding $P+1$, use $\zeta(2)<5/3$ and the preceding bound, which decreases by at least one half when $q$ doubles. The entire contribution from these remaining moduli is at most $5q_0/[3(q_0-1)^2]$. Subtracting these relative tail bounds from one gives the lower interval endpoint.

The product is the measure of the all-depth no-defect set in the profinite completion of the seed parameter under Haar measure. This closed set has empty interior. Every nonempty congruence cylinder can be extended by a bad residue class at a new prime $p\equiv1\bmod 8$, of which there are infinitely many. Indeed, any odd prime dividing $m^4+1$ for even $m$ has $m$ of order eight, and choosing $m$ divisible by any fixed list avoids that list. Consequently the set has positive-measure boundary. Equidistribution of integers on individual congruence cylinders does not imply the corresponding natural density.

## Certified finite samples

| Seeds | $W_2=1$ | $W_3=1$ | $W_4=1$ | $W_5=1$ |
|---|---:|---:|---:|---:|
| $1\le t\le100$ | 95 | 92 | 90 | 89 |
| $1\le t\le300$ | 284 | 279 | 276 | 275 |
| $1\le t\le500$ | 471 | 464 | 459 | 457 |
| $1\le t\le1000$ | 941 | 921 | 912 | 910 |
| $1\le t\le7500$ | 7061 | 6905 | 6834 | |

Among the 71 fourth-depth first failures at $t\le7500$, the repeated prime frequencies were $31:57$, $97:5$, $127:4$, $191:1$, $353:1$, $577:1$, $1409:1$, $1823:1$. The fifth-depth first failures for $t\le1000$ are $t=92$ and $t=409$. The former has $127^2$ in $d_4$, and the latter has both $127^2$ and $193^2$ in $d_4$ and $W_5=24511$. At $t=92$ the repeated prime exceeds 100, so a sieve through $p\le X$ misses an actual failure at $X=100$. The layer value at this seed is $|d_4|=127^2\cdot1413439\cdot99444671\cdot827285361706244993$, with every factor prime. Two other certified $W_3=1$ seeds illustrate higher or overlapping exponents. At $t=11586$ one has $v_{31}(d_3)=3$ and $W_4=31^2$. At $t=27701$ one has $31^2 97^2\mid d_3$ and $W_4=31\cdot97$. The large seed examples were found by lifting the local roots and using CRT. The density of the latter joint local event with $W_3=1$ is $D_3^{\rm loc}[8/(31^2-6)][8/(97^2-6)]$, by the same restriction to fixed congruences as in the depth-three audit.

The census obtains candidate factors of the absolute layer values from GNU `factor`, verifies their products, and proves primality by trial division or recursive Lucas–Pocklington witnesses. For each distinct prime $q$ dividing $p-1$, the witness for $p$ has order divisible by the entire $q$-part of $p-1$ modulo every prime divisor of $p$. Their combined orders force every prime divisor of $p$ to be at least $p$. All layers are tested by absolute value. The optional `--high-layer-sympy` flag uses SymPy 1.14.0 to propose factors at depth five and beyond. The `--high-layer-flint` flag uses python-flint 0.9.0 for those layers and for factoring the certificate inputs $p-1$. The independent primality checks are the same in all cases. GNU `factor` was sufficient for the depth-four census. The depth-five census through 1000 used python-flint and obtained 11,803 certified Lucas-chain candidates and 3,608 trial-certified candidates.

As a separate large finite sieve, testing only prime squares through $p\le 10^6$ for $t\le10^6$ leaves respectively 920854, 910860, 908532, 905839 and 904806 survivors at depths three through seven. Testing all layers relevant to those primes leaves 904662 survivors. These counts are upper bounds for the actual counts in that interval. The sieve finds roots by iterating the inverse of $x\mapsto x^2-2$ starting from zero, maps the resulting traces to $t$, and lifts them with the modular finite difference of the orbit polynomial. Exhaustive small-prime root comparisons verify this implementation independently of the character calculation.

For the quadratic layer, an exact bound is available. If an odd prime $p>t$ had $p^2\mid c^2-2$, then $c\le2p-1$ and the odd quotient $(c^2-2)/p^2$ would be 1 or 3. The first is impossible modulo 8, the second modulo 3. The cutoff $p\le X$ therefore gives the entire $W_2=1$ count for $t\le X$. At the quartic layer $t=15$ already has $|d_2|=17^2\cdot3169$, while $d_1=7\cdot137$.

A separate exact modular search through $p\le10^9$ tested all root representatives $1\le t<p$ in layers two, three and four. It tested 50,845,844, 50,842,976 and 50,830,976 roots respectively. The only hits were $(j,t,p)=(2,15,17)$ and $(4,92,127)$. These finite tests leave larger primes outside their range. The C++ reproducer computes roots by the same trace recursion and checks them in the orbit directly modulo $p^2$.

```sh
python3 abc_consecutive_deeper_check.py local --depth 7 --prime-limit 100000
python3 abc_consecutive_deeper_check.py infinite --prime-limit 1000000000
python3 abc_consecutive_deeper_check.py census --depth 4 --seeds 7500
python3 abc_consecutive_deeper_check.py census --depth 5 --seeds 100
python3 abc_consecutive_deeper_check.py census --depth 5 --seeds 300 --high-layer-sympy
python3 abc_consecutive_deeper_check.py census --depth 5 --seeds 1000 --high-layer-flint
python3 abc_consecutive_deeper_check.py witness --depth 5 92 409
python3 abc_consecutive_deeper_check.py witness --depth 4 --sympy 11586 27701
python3 abc_consecutive_deeper_check.py sieve --depth 18 --seeds 1000000 --prime-limit 1000000
```

The separate near-cutoff scan is reproducible with a C++17 compiler supporting `unsigned __int128`.

```sh
c++ -O3 -std=c++17 abc_consecutive_prime_search.cc -o /tmp/abc-search-near-cutoff
/tmp/abc-search-near-cutoff 1000000000 2
```
