# Depth-four hits that survive a moving square sieve

3 December 2026, ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. This is a test of the residual event in the [depth-four hit comparison](abc_consecutive_quality_bounds.md) along a sparse, explicit family. Set

$$
 t=2^m-1,\quad c=2^{m+1}-1,\quad m\ge1,
$$

and let $F(c)=f(c)g(c)h(c)$ be the quadratic, quartic and octic layer product as defined in the [consecutive-seed audit](abc_consecutive_seed_w3_audit.md). Write $R_4=\operatorname{rad}(t(t+1)c F(c))$ and $Q_4=16\log c/\log R_4$. Every exponent gives an exact hit. If $p^e\parallel m$ is odd and $2^m\equiv1\pmod p$, LTE gives $p^{e+1}\mid t$. Hence for

$$
 K(m)=\prod_{\substack{p^e\parallel m\,,\ p>2\\2^m\equiv1\bmod p}}p^e
$$

one has $\operatorname{rad}t\le t/K(m)$ and

$$
 R_4\le \frac{2tc}{K(m)}\,|f(c)g(c)h(c)|
 <\frac{(c-1)c^{15}}{K(m)}<\frac{c^{16}}{K(m)}.
$$

The factor 2 is the entire radical of $t+1$. The upper bounds for the three layer values use $|d_j|<c^{2^j}$ from the positive orbit. The same argument gives a hit at every fixed depth $n\ge1$ on this particular family.

## Positive exponent density through a moving range

Fix a constant $\lambda>0$, any finite list $S$ of primes, and an integer $k\ge0$. A set of exponents $m$ of positive natural density yields hits satisfying all of the following.

- No prime in $S$ divides $F(c)$.
- No non-Wieferich prime for base 2 with $p\le\lambda m$ has $p^2\mid F(c)$.
- $K(m)\ge 3^k$, so $R_4<c^{16}/3^k$.

Here Wieferich means $2^{p-1}=1\bmod p^2$ for an odd prime. There is also a version taking a common cutoff $p\le\lambda M$ for all $1\le m\le M$ before $M\to\infty$. These positive proportions concern exponents. The entire family has only $O(\log X)$ seeds up to height parameter $t\le X$.

For an odd prime write $r_p=\operatorname{ord}_p(2)$. At a non-Wieferich prime the order modulo $p^2$ is $pr_p$, since $2^{r_p}=1+p u\bmod p^2$ with $u\ne0\bmod p$. As $m$ runs through the $p$ lifts of one residue class modulo $r_p$, the value $2^{m+1}-1$ runs through all lifts of its residue modulo $p$. Each simple root of $F$ modulo $p$ has exactly one lift to a root modulo $p^2$. The old root classes are disjoint across the three layers. Thus after fixing $m\bmod r_p$, at most one class of $m\bmod p$ is bad. The whole event has at most 14 residue classes modulo $pr_p$.

Start on multiples of a fixed $B$ divisible by $2\cdot3^k$ and by $r_p$ for every odd $p\le Z_0$, where $Z_0$ includes $S$ and 3. Take $B$ to be their lcm, so its prime divisors are at most $Z_0$. On this progression $c\equiv1\bmod p$ for odd $p\le Z_0$, and $F(1)=-1$. At 2 all layer values are odd. Also $3^k\mid K(m)$ because $2^m\equiv1\bmod3$ for even $m$.

For a finite set of remaining tested non-Wieferich primes, expose the residues of $m$ in increasing prime order, including all powers needed to recover the various $r_p$. Since $r_p\mid p-1$, the test at $p$ involves only its fresh residue modulo $p$ and coordinates already exposed. The fresh residue is uniform conditional on earlier tests and the fixed progression by CRT. The conditional survival probability is at least $1-1/p$. Thus the probability conditional on the progression of surviving through a fixed cutoff $Z$ is at least $\prod_{Z_0<p\le Z}(1-1/p)\gg_{Z_0}1/\log Z$.

For the remaining primes an unconditional upper probability tail is

$$
 \sum_{p>Z}\frac{14}{p r_p}\ll \frac{1}{\sqrt Z\log Z}.
$$

To see this in a dyadic prime interval $(P,2P]$, the primes of order at most $A$ divide $\prod_{j\le A}(2^j-1)$, whose logarithm is $O(A^2)$. Thus there are $O(A^2/\log P)$ such primes. Summing this bound in dyadic order intervals gives $\sum_{P<p\le2P,,r_p\le A}1/r_p\ll A/\log P$. Orders above $A$ contribute $O(P/(A\log P))$ by the ordinary prime-counting bound. Multiply by $1/P$ and take $A=\sqrt P$. Summing dyadically proves the displayed tail. Conditioning on the fixed progression multiplies the tail bound by at most $B$, still smaller than its finite survivor lower bound for sufficiently large $Z$. There is therefore positive probability in the full profinite exponent model.

For finite exponents $1\le m\le M$ the classes for each non-Wieferich prime have the same probabilities plus rounding error $O(14/M)$. Test $Z<p\le\lambda M$: the sum of errors is $O(\pi(\lambda M)/M)=o(1)$, and the sum of probabilities is bounded by the displayed tail. For the fixed progression the normalized error only changes by a factor $B$. The same lower and upper limiting survivor probabilities follow by first taking $M\to\infty$, then $Z\to\infty$. For a quantitative rate, the finite cutoff through $Z$ is periodic modulo a divisor of $B\prod_{p\le Z}p\operatorname{lcm}(1,\ldots,\lfloor Z\rfloor)=\exp(O_B(Z))$. Taking $Z$ a sufficiently small fixed multiple of $\log M$ makes the periodic rounding term $O_B(M^{-1/2})$. The order tail and the large-prime rounding term then give an error $O_{B,\lambda}((\log M)^{-1/2}/\log\log M)$ for the proportion. Testing $p\le\lambda m$ leaves this limit unchanged: it tests a subset of $p\le\lambda M$, and it tests every fixed prime cutoff $Z$ when $m\ge Z/\lambda$. Thus the moving-sieve density exists and is positive. The argument does not bound the contribution from untested large primes or from all Wieferich primes. Any fixed list of the latter is covered by the initial progression.


## Certified density interval on the exponent scale

Without imposing a progression, write $D_{4,\mathrm{pow}}^{\mathrm{nw}}$ for the limiting moving-sieve survivor proportion among all exponents with the non-Wieferich restriction. It is the same for every fixed $\lambda>0$. The finite residue enumeration and a fully explicit elementary tail give

$$
 0.911281733576\le D_{4,\mathrm{pow}}^{\mathrm{nw}} \le 0.912716170235.
$$

In particular this exceeds the [local product $D_4^{\mathrm{loc}}=0.910841532080945\ldots$ on the ordinary consecutive line](abc_consecutive_deeper_numerics.md). The smaller numerical value on the ordinary line concerns its local model, and the exponent restriction uses only non-Wieferich primes up to a moving cutoff. The differing limits are compatible with the sparsity of the power-of-two family.

The bound starts with the exact survival probability through $p\le97$, $0.915672277761\ldots$, computed by CRT inclusion–exclusion for 19 congruence classes. Through $p\le10^7$, bound each remaining class probability conditional on simultaneously surviving the selected tests at $7,17,23,31$. These four periods $21,136,253,155$ are pairwise coprime. A proposed bad class $m=a\bmod q$ leaves them conditionally independent, with $m$ uniform among the residues matching $a$ modulo the appropriate $\gcd$. The unconditional probability of being in the proposed class and surviving the four tests equals $1/q$ times the product of those four survival fractions. Sum these terms by a union bound, rounding each term up. The sum through $10^7$ is bounded above by $0.003011800242$.

For the remaining primes partition into $(P,2P]$ with $P=10^7\cdot2^j$. A prime with order $r$ divides $\Phi_r(2)$, since in the factorization of $2^r-1$ all cyclotomic indices other than $r$ are proper divisors of $r$. The cyclotomic product formula gives $\log \Phi_r(2)\le \varphi(r)\log2+2$, using $-\log(1-2^{-d})\le2^{1-d}$ for every $d\ge1$. Thus the number of primes in the shell with this order is at most $(\varphi(r)\log2+2)/\log P$. Also $\sum_{r\le A}\varphi(r)/r\le2A/3+6$ by including just the factors of 2 and 3 in each totient ratio and grouping into intervals of six. The number of all primes in the shell is at most $2P\log 2/\log P$ from their distinct factors in $\binom{2P}{P}$. Split the reciprocal-order sum at $A=\lfloor\sqrt{3P}\rfloor$ to obtain

$$
 \sum_{P<p\le2P}\frac{14}{p r_p}
 \le\frac{56\log2}{\sqrt{3P}\log P}
    +\frac{14}{P}\left(1+\frac{6\log2+4}{\log P}\right).
$$

Here the large-order contribution uses $1/(A+1)$ and the small-order error uses $\sum_{r\le A}1/r\le1+\log A$ and $2\log A\le\log(3P)$. The outward-rounded sum is at most $0.001378743944$ for the omitted prime tail. The checker uses rational logarithm bounds from $\log x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ for $z=(x-1)/(x+1)$, integer lower bounds on square roots and a geometric sum after 20 blocks. Subtract the finite union and infinite tail bounds from the early probability for the lower bound on $D_{4,\mathrm{pow}}^{\mathrm{nw}}$.

For the upper bound, apply two-term Bonferroni to the remaining bad classes for $97<p\le10^4$, intersected with surviving through 97. For each single-class probability, start with the exact intersection with the four selected early survival tests and subtract the probabilities of its intersections with each of the other early bad classes. For each pair of late classes the unconditional joint probability is a valid upper bound on the pair intersection with early survival. All these terms are direct CRT calculations with outward rounding. This gives a lower bound of $0.002956107527$ on the additional removed probability, so subtract it from the early survivor probability for the upper bound on the full exponent density. The interval concerns the specified moving sieve.

## Exact finite experiments

The C++ sieve enumerates the simple roots modulo $p^2$ by nested trace roots and a Hensel step. For each root $c_0$ it finds a discrete logarithm of $c_0+1$ modulo $p$ in the group generated by 2 using baby and giant steps. It then lifts the exponent to $pr_p$ by one linear step. If $2^{r_p}=1+p u\bmod p^2$ and $m_0$ is the computed exponent modulo $r_p$, solve

$$
 2^{m_0+1}(1+puk)=c_0+1\pmod{p^2},\qquad m=m_0+kr_p.
$$

At a Wieferich prime the code instead checks the actual value at $m_0$ modulo $p^2$ and has period $r_p$. The three mask bits identify a quadratic, quartic or octic square. The counts below include all primes in their finite ranges. The only Wieferich primes encountered through $10^7$ were 1093 and 3511, and neither supplied a bad exponent class in this family in that range.

| Exponent bound $M$ | Survive all square tests at $p\le M$ | Survive moving tests at $p\le m$ |
|---:|---:|---:|
| 10,000 | 9,125 | 9,128 |
| 1,000,000 | 912,705 | 912,709 |
| 10,000,000 | 9,126,900 | 9,126,904 |

In the $M=10^7$ moving experiment, 132,473 exponents first fail in the octic after the two older layers pass, 730,354 fail in the older layers but pass the octic, and 10,269 fail in both sets of layers. These are counts for simultaneous finite mark tests.

The small Python checker compares directly against modular evaluation of all three univariate polynomials for each small prime and exponent, and compares complete residue-class lists for the smaller primes. The separate completeness checker replayed all 672,045 classes through $p\le10^7$ using primitive roots of unity and the norm-one group in place of nested square roots. It computes $\operatorname{ord}_p(2)$ independently, identifies all eligible trace roots by subgroup membership, and checks each supplied exponent by Horner evaluation modulo $p^2$. The sole root-eligible Wieferich prime in the range was 3511, whose exponent group is checked by exhaustion. For example, among exponents the bad events for $p=7$ and $p=71$ are disjoint, whereas their marginal product is $1/52185$. Taking an Euler product of the exponent marginals would ignore these shared lower-order congruences.

One large explicit witness is

$$
 m=9{,}961{,}434=2\cdot3^3\cdot7\cdot19^2\cdot73,\qquad K(m)=4{,}980{,}717>2^{22}.
$$

The checker verifies each forced base prime power directly modulo $p^{e+1}$ and independently verifies no layer square prime $p\le10^7$ at this exponent. It does this without constructing the full octic, using binary exponentiation for $2^{m+1}$ modulo each tested $p^2$. The integer inequality $22\cdot7{,}250{,}001>16(m+1)$ proves $K(m)^{7{,}250{,}001}>c^{16}$ since $c<2^{m+1}$. Thus $Q_4>1+1/7{,}250{,}000$ exactly. The full value of $W_4$ at this seed requires prime-square information past the finite cutoff.

A smaller witness $m=957{,}906$ passes $p\le10^6$ with $K(m)=478{,}953$ and $Q_4>1+10^{-6}$. The check tests the residual hit event against a cutoff well above $(\log t)/10$ even for the giant seed.


## Completed factorizations

The certificate bundle proves $W_4=1$ and the strict hit inequality for the following 24 exponents:

```
14 15 16 17 18 19 20 21 22 23 24 25 27 29 30 32 33 36 38 39 47 48 55 60
```

This is a set of completed factorizations, with no assertion about omitted exponents. PARI supplied candidates and elliptic certificates. The checker independently multiplies every factorization, verifies the elliptic and recursive Pocklington certificates for 287 distinct prime entries and elliptic leaves, checks that the listed layers have distinct prime factors, and forms the radical exactly. Outward-rounded bounds on $16\log c/\log R_4-1$ illustrate both the size and variation of the hit margin.

| $m$ | $t=2^m-1$ | Lower endpoint for $Q_4-1$ | Upper endpoint |
|---:|---:|---:|---:|
| 20 | 1,048,575 | 0.0155023809086445893810680 | 0.0155023809086445893810681 |
| 36 | 68,719,476,735 | 0.0053834291692073211508001 | 0.0053834291692073211508002 |
| 55 | 36,028,797,018,963,967 | $2.23453\cdot10^{-20}$ | $2.23454\cdot10^{-20}$ |
| 60 | 1,152,921,504,606,846,975 | 0.0040190497780632338955682 | 0.0040190497780632338955683 |

The inequalities $Q_4>1+1/65$, $Q_4>1+1/190$ and $Q_4>1+1/250$ for $m=20,36,60$ are also checked directly by integer exponentiation. The instance $m=55$ shows why a floating-point test can miss an exact hit.

Run the following commands together from `notes/codex/research`. The C++ sieve and the four Python programs beginning `abc_power_two_` are adjacent companions. The exact hit verifier imports the density script for rational logarithm bounds and reuses `abc_fixed_seed_verify_layer9.py` for elliptic checks and `../pocklington_certificate.py` for its prime leaves. Its JSON bundle is `abc_power_two_hit_certificates.json`. The alternate class verifier imports elementary helpers from `abc_power_two_hit_verify.py`. All verification is C++17 or Python standard library. The generated class stream is about 30 MB and can stay in `/tmp`. A scratch replay may pass `--research /path/to/notes/codex/research` to the exact hit verifier so it can locate the existing shared proof helpers.

```sh
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_power_two_hit_sieve.cc -o /tmp/abc-power-two-hit-sieve
/tmp/abc-power-two-hit-sieve 10000000 classes > /tmp/abc-power-two-hit-classes.txt
python3 abc_power_two_class_verify.py < /tmp/abc-power-two-hit-classes.txt
python3 abc_power_two_density_bound.py < /tmp/abc-power-two-hit-classes.txt
python3 abc_power_two_hit_verify.py /tmp/abc-power-two-hit-sieve \
  --small 1200 --m 9961434 --limit 10000000 --margin-denominator 7250000
python3 abc_power_two_exact_hit_verify.py abc_power_two_hit_certificates.json
```
