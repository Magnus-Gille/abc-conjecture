# Large forced quality excess through a moving square sieve

3 December 2026. A uniform estimate for multiplicative orders extends the [power-of-two hit construction](abc_power_two_hit_sieve.md) to a progression whose modulus grows as a power of its exponent bound. This is a result about sparse consecutive seeds.

Fix $0<\beta<1$, $\lambda>0$, any finite set $S$ of primes, and $0<\epsilon<1$. For all sufficiently large $M$, let $n$ be an integer with

$$
 2\le n\le(1-\epsilon)\log_2\log M.
$$

There are $\gg M^{1-\beta}/\log\log M$ exponents $M/2<m\le M$ such that the seed $t=2^m-1$, $c=2^{m+1}-1$ has all three properties below. The implied constant may depend on the fixed parameters but is uniform in $n$.

- No prime in $S$ divides the product of the layers up to depth $n$.
- No non-Wieferich prime for base 2 with $p\le\lambda m^{1-\beta}$ has a square in any layer up to depth $n$.
- $K(m)\ge M^\beta/3$. Thus $R_n<c^{2^n}/K(m)$ and

  $$
  Q_n-1>\frac{\beta\log m-\log3}{2^n(m+1)\log2}.
  $$

In particular at depth four the certified quality margin is asymptotically at least $(\beta/16)(\log\log t)/\log t$ along these exponents in the sense that the ratio has lower limit at least $\beta/16$. The result controls the stated moving prime range. Primes beyond that range and Wieferich primes outside $S$ can still contribute layer squares.

## Uniform order tail on a progression

Choose $Z_0$ to include $S$ and 3. Let $B_0$ be the lcm of 2 and the orders $r_p=\operatorname{ord}_p(2)$ for odd primes $p\le Z_0$. Its prime divisors are at most $Z_0$. Put $B=B_0 3^k$ and restrict to $m=0\pmod B$. For the final count take $k=\lfloor\beta\log_3 M\rfloor$. For $p\le Z_0$ the layer condition follows from $c\equiv1\pmod p$ at odd $p$, since every normalized layer polynomial has value $1$ or $-1$ at $c=1$. At 2 all layer values are odd. Also every $m$ in the progression is even and $3^k\mid m$, so the definition and LTE give $K(m)\ge3^k$.

For non-Wieferich $p>Z_0$, the period of the exponent square test divides $pr_p$. A tested layer has simple roots modulo $p$ and a unique Hensel lift for each root, and the layer root sets are disjoint. Consequently, on fixing the residue of $m\bmod r_p$, at most one class of $m\bmod p$ is bad. The full bad set occupies at most $2^n-2$ residues modulo $pr_p$. On the progression $m=0\bmod B$, its probability is at most

$$
 (2^n-2)\frac{\gcd(B,r_p)}{pr_p}.
$$

Uniformly in $k$ one has

$$
 \sum_{p>Z}\frac{\gcd(B,r_p)}{p r_p}\ll_{B_0}\sqrt{\frac{\log Z}{Z}}
 \qquad (Z\ge\max(3,Z_0)).
$$

To prove this in a dyadic shell $(P,2P]$, bound $\gcd(B,r_p)\le B_0 3^j$ with $j=\min(k,v_3(r_p))$, and write $r_p=3^j u$. There are $O(\log P)$ possible groups $j$. For any fixed $j,u$ the number of primes in that group is at most $3^j u\log2/\log P$ by the distinct prime divisors of $2^{3^j u}-1$. Weighted by $3^j/r_p=1/u$, the part $u\le A$ therefore contributes $O(3^j A/\log P)$. The entire group has $O(P/3^j)$ primes, since $p\equiv1\pmod {3^j}$ and $3^j\le2P$. The complementary weighted contribution is $O(P/(3^j A))$. Balance at $A\asymp \sqrt{P\log P}/3^j$ if this is at least one. Otherwise using the whole group count already costs $O(\sqrt{P/\log P})$. Each group thus contributes $O(\sqrt{P/\log P})$ to the sum before dividing by $p$. Summing the groups, dividing by $P$, and summing dyadically proves the uniform tail.


To allow the depth to grow, use the root count

$$
 \rho_n(p)=\sum_{j'=1}^{n-1}2^{j'}{\bf1}_{p\equiv\pm1\bmod 2^{j'+2}}.
$$

The stronger tail is

$$
 \sum_{p>Z}\frac{\rho_n(p)\gcd(B,r_p)}{p r_p}
 \ll_{B_0} 2^{n/2}\sqrt{\frac{\log Z}{Z}}+ 2^n\frac{\log Z}{Z}.
$$

For this bound keep a dyadic prime shell and one dyadic layer modulus $q=2^{j'+2}$, so $q/4=2^{j'}$. In each rank group put $g=3^j$ as above. The congruences $p\equiv1\pmod g$ and $p\equiv\pm1\pmod q$ give $O(P/(gq)+1)$ possible primes, as $g,q$ are coprime. If $gq\le P$, the large-$u$ bound before dividing by $p$ becomes $O(P/(gq A))$, while the small-$u$ bound stays $O(g A/\log P)$. Balancing now costs $O(\sqrt{P/(q\log P)})$. If the balancing point is below one, the bound for the whole group is already this small. If $gq>P$, there are only $O(1)$ primes in the group and their weight $g/r_p$ is at most one. After multiplying by $q/4$ and dividing by $P$, the group bound in both cases is $O(\sqrt{q/(P\log P)}+q/P)$. Summing $O(\log P)$ rank groups, the dyadic sequence of $q$ up to $2^{n+1}$, and then the prime shells yields the stronger tail.

## Finite exponent transfer

On the progression, expose the residues at primes in increasing order for a fixed cutoff $Z\ge Z_0$, to all powers needed to recover the various orders. The condition $r_p\mid p-1$ means each bad class excludes at most one of the $p$ fresh residues conditional on the lower-prime information and all earlier tests. The progression fixes only coordinates at primes at most $Z_0$. Therefore the conditional probability of passing all non-Wieferich tests through $Z$ is at least $\prod_{Z_0<p\le Z}(1-1/p)\gg_{Z_0}1/\log Z$, uniformly in $k,n$.

Write $m=Bv$. The cutoff test on $v$ is periodic modulo a divisor of $\prod_{p\le Z}p\operatorname{lcm}(1,\ldots,\lfloor Z\rfloor)=\exp(O(Z))$. This follows because reducing or restricting a residue class mod $pr_p$ can only divide its period. In the exponent shell the $v$ interval has size $\asymp M/B\asymp M^{1-\beta}$. Take $Z$ to be a sufficiently small fixed multiple of $\log M$, depending on $\beta$. Counting complete periods transfers the conditional proportion with error $O(M^{-(1-\beta)/2})$.

For $Z<p\le\lambda M^{1-\beta}$ each class of $m$ tests at most one class of $v$ modulo $pr_p/\gcd(B,r_p)$, as $p\nmid B$. The union bound for all these primes costs, in relative proportion on the shell,

$$
 \ll_{B_0,\beta,\lambda} 2^{n/2}\sqrt{\frac{\log\log M}{\log M}}
    +2^n\frac{\log\log M}{\log M}
    +2^n\frac{B}{M}\pi(\lambda M^{1-\beta}).
$$

The first two terms are the conditional order tail. The last term pays one integer rounding error for each actual residue class and is $O_{B_0,\beta,\lambda}(2^n/\log M)$. Under the assumed growth of $n$ this is $o(1/\log\log M)$, smaller than the low-prime survivor lower bound. Passing the common prime cutoff implies passing the moving cutoff. Finally $R_n<c^{2^n}/K(m)$ follows from the radical formula, $c_n=c^{2^n}$, the estimates $|d_j|<c^{2^j}$, and the exact radical $\operatorname{rad}(t+1)=2$. Subtracting logarithms and using $\log R_n<2^n\log c<2^n(m+1)\log2$ gives the quality bound.

## Fixed bases other than two

The existence argument also applies to a fixed integer base $b>1$ and $t=b^m-1$. Exclude primes dividing $2b$ from the order tests. The odd primes dividing $b$ already give $c\equiv-1$, which the even layer polynomials avoid. For the other primes replace $\operatorname{ord}_p(2)$ by $\operatorname{ord}_p(b)$ and replace $2^r-1$ by $b^r-1$ in the order-tail estimate. The layer input $2b^m-1$ still traverses every lift above any fixed lower-order exponent class at a non-Wieferich prime for base $b$.

To force a large excess, choose a fixed odd prime $\ell\nmid b$ and a progression with $\ell^k$ and $\operatorname{ord}_\ell(b)$ dividing the modulus. The rank grouping uses $\ell$ in place of 3, still coprime to every dyadic layer modulus. LTE gives $\ell^{k+1}\mid t$ on the progression. The base radical is now $\operatorname{rad}(t+1)=\operatorname{rad} b$, so

$$
 R_n< c^{2^n}\frac{\operatorname{rad}b}{2\ell^k}.
$$

The same number of exponents pass the moving range with respect to the new base, while $\ell^k\asymp M^\beta$ absorbs the fixed base radical. For fixed $n$, the lower limit of $(Q_n-1)\log t/\log\log t$ on the resulting seeds is at least $\beta/2^n$.
