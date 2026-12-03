# A global bound for smooth squarefree parts of octic values

Let \(r(c)\) be the positive squarefree integer with \(|h(c)|/r(c)\) a square, where \(h(c)=c^8-32c^6+160c^4-256c^2+128\). The largest prime factor of 1 is taken as 1. Count odd positive seeds \(X<c\le2X\). For every fixed \(A>0\),
\[
 \#\{c:P^+(r(c))\le (\log X)^A\}
     \le X^{\max(0,1-1/A)+o(1)}.                          \tag{1}
\]
In particular the bound for \(A=2\) is \(X^{1/2+o(1)}\). It includes **all** incidences with \(p\asymp X^2,\ p^2\mid h(c)\) under the displayed odd-valuation condition, since a seed has at most a bounded number of such primes. Removing \(p^2\) leaves the same squarefree part. The other prime divisors with even exponent can be arbitrarily large. This is a restriction on cofactors and supplies no saving for unrestricted first occurrences.

The [previous smooth-kernel bound](abc_octic_collision_literature.md) charged every kernel up to \(O(X^4)\) in the central band, yielding exponent \(4(1-1/A)\). The [endpoint refinement](abc_middle_first_occurrence_audit.md) dealt with \(A=4/3\). Here a divisibility count handles kernels beyond \(X\), using the fact that their many small prime factors must all divide the *same* polynomial value. No determinant estimate enters (1).

## Small kernels

The fixed twist bound gives at most \(C_0 C_1^{\omega(r)}\) integer inputs for each signed squareclass. One source is [Evertse and Silverman, Theorem 1(b), p. 238](https://ir.cwi.nl/pub/1788/1788D.pdf#page=2) applied to \(r g(u)=(rv)^2\) with \(g(c^2)=h(c)\), \(S\) consisting of the infinite place and primes dividing \(2r\). The quartic has distinct roots in a fixed number field, and its scaled discriminant is a unit outside \(S\). Each positive integral \(u\) gives at most one positive \(c\). The fixed-field unit-equation proof in [the kernel height audit](abc_octic_kernel_height_sieve.md) gives another way to see the required uniformity.

For \(r\le X\) and \(y=(\log X)^A\), Rankin's inequality bounds the count by
\[
 C_0 X^\sigma\prod_{q\le y}(1+C_1 q^{-\sigma}).
\]
For \(A>1\) take \(\sigma=1-1/A\). The logarithm of the product is \(O_A(y^{1-\sigma}/\log y)=o(\log X)\), by partial summation over primes. For \(A\le1\) take \(\sigma=0\); the logarithm is \(O(\pi(y))=o(\log X)\). This is sufficient for (1) on the small-kernel portion.

## Large kernels

Put \(u=\log X/\log y\). For a prime \(q\le y\), assign weight \(w_q=\log q/\log y\le1\), and let \(W\) be the sum of those weights for the distinct primes dividing \(h(c)\). If \(r>X\) is \(y\)-smooth, then \(W>u\). For each integer \(k<u\), let \(e_k(c)\) sum the products of the weights over unordered subsets of \(k\) distinct such primes. Whenever \(W>u\),
\[
           k!e_k(c)\ \ge\ \prod_{i=0}^{k-1}(W-i)\ \ge (u-k+1)^k.
\]
Indeed, at every step in an ordered selection the total weight remaining is at least \(W-i\).

For any such subset with product \(d\), \(d\le y^k\le X\). Let \(\rho(q)\) count the roots of \(h\) modulo \(q\), so \(\rho(q)\le8\); at 2 the crude bound is harmless. By CRT there are \(\prod_{q\mid d}\rho(q)\) root classes modulo \(d\). Counting all integers in the input interval, including even ones for this upper bound, gives
\[
 \sum_{X<c\le2X}k!e_k(c)
 \le 2X\left(\sum_{q\le y}\frac{\rho(q)\log q}{q\log y}\right)^k
 \le 2X C^k,
\]
where \(C\) is an absolute constant by the elementary prime harmonic estimate with logarithmic weights. Thus the large-kernel count is at most \(2X(C/(u-k+1))^k\). Take \(k=\lfloor(1-\delta)u\rfloor\), first for fixed \(0<\delta<1\). For \(A>1\), \(u\log u=(1/A+o(1))\log X\); taking \(\delta\downarrow0\) gives (1). For \(A=1\) the same limit gives exponent zero. For \(A<1\) even the product of every prime up to \(y\) is \(X^{o(1)}\), so this case of the large-kernel count is eventually empty.

The elementary moment bound also works when \(2\le y=X^{o(1)}\) varies arbitrarily. Split at \(r=X^{1/2}\). The twist estimate gives \(X^{1/2+o(1)}\) below the split, regardless of smoothness. Above it replace \(u\) by \(u/2\) in the threshold for \(W\) and take \(k=\lfloor u/4\rfloor\), to get at most \(X\exp(-(1/4+o(1))u\log u)\). Hence all subpower-smooth squarefree parts together cost \(o(X)\) for each prescribed such \(y\).

## Almost all seeds have many distinct simple prime divisors beyond a moving threshold

There is a complementary elementary estimate even if arbitrarily large exceptional factors are allowed. Assume \(y\to\infty\) with \(\log y=o(\log X)\), and again put \(u=\log X/\log y\). For almost all odd seeds the number of primes \(q>y\) of exponent exactly one in \(h(c)\) is \((1+o(1))\log u\). The same normal order holds for the number of primes of odd exponent. It therefore applies outside \(o(X)\) exceptional seeds in the central incidence problem as well. In particular, allowing any fixed number of unrestricted prime factors in addition to the subpower-smooth part still leaves only \(o(X)\) seeds. This last assertion is qualitative and makes no power-saving claim for the enlarged class.

For the proof truncate at \(z=X^{1/4}\). Across the odd inputs a split odd prime has eight roots and inclusion probability \(8/q+O(1/X)\); for distinct split primes the joint probability is \(64/(q_1q_2)+O(1/X)\). The errors are uniform since the odd input interval is one complete linear progression and 2 is invertible. Every other odd prime has zero roots. The prime harmonic theorem in the two classes \(\pm1\bmod32\) gives the mean \(\mu=\log(\log z/\log y)+O(1)=\log u+O(1)\). The variance is \(O(1+\mu+z^2/X)\) by CRT. Chebyshev gives the asserted normal order below \(z\). The probability of a square of any \(q\in(y,z]\) dividing a value is \(O(1/y+z/X)\) by Hensel and the union bound. There are at most \(O(1)\) prime factors above \(z\), since \(|h(c)|\ll X^8\). Removing a particular central square changes the number of simple or odd factors by at most one. A density-one statement on all seeds does not imply a conditional distribution among an unmeasured sparse set of central hits.

These arguments use established methods for divisibility of polynomial values. The new comparison is against the earlier bound in this checkout, without a priority claim.

## The product of large primes in the squarefree part

A weighted extension clarifies the strength of (1). For fixed \(0\le\kappa<1\), let \(r_{>y}\) be the product of those primes dividing \(r\) which exceed \(y=(\log X)^A\). Then
\[
  \#\{c:r_{>y}(c)\le X^\kappa\}
  \le X^{\kappa+(1-\kappa)\max(0,1-1/A)+o(1)}.
\]
Write \(r=s b\), with \(s\) smooth and \(b=r_{>y}\). For \(s\le X^{1-\kappa}\) one can sum the small-kernel Rankin estimate with cutoff \(X^{1-\kappa}\) and the trivial \(X^{\kappa+o(1)}\) bound for weighted \(b\le X^\kappa\). For larger \(s\), the moment argument applies with \(W>(1-\kappa)u\) and \(k=\lfloor(1-\delta)(1-\kappa)u\rfloor\). The two exponents agree when \(A\ge1\). For \(A<1\) the large-\(s\) case is empty. This also applies if \(r\) is the squarefree part of the complementary factor after removing any selected square.

For scale, the smallest largest prime factor of \(r(c)\) in the earlier full shell \(2^{18}<c\le2^{19}\) was 22,522,849, at \(c=273343\). It was computed from the independently certified [factor rows](abc_middle_prime_shell_18.rows.gz), retaining precisely the odd exponents. The finite observation is separate from the asymptotic proof.

## A quantitative sieve for the number of large primes of exponent one

There is a stronger estimate for the exceptional set in the normal-order argument. Set
\[
 J_y(c)=\#\{q>y:v_q(|h(c)|)=1\},\qquad U=\max(1,\log X/\log(2y)).
\]
For each fixed nonnegative integer $K$ and $2\le y\le X$,
\[
  \#\{X<c\le2X:c\text{ odd},\ J_y(c)\le K\}
  \ll_K \frac{X}{U}(1+\log U)^K.                                  \tag{2}
\]
For $0<\alpha<1$ one likewise obtains
\[
  \#\{c:J_y(c)\le\alpha\log U\}
  \ll_\alpha X U^{-(1-\alpha+\alpha\log\alpha)}.                   \tag{3}
\]
For $y=(\log X)^A$ and fixed $K$, (2) is $O_{K,A}(X(\log\log X)^{K+1}/\log X)$. This applies to every central hit with at most $K$ such simple primes in its complementary factor $|h(c)|/p^2$, even when its other factors of higher multiplicity are unrestricted. Removing the square can create a simple prime at $p$ when $v_p(h)=3$ and cannot destroy an existing simple prime. The bounded number of central primes per seed allows counting pairs by the same upper bound.

Here is a direct proof. Take $R=X^{1/16}$ and $z=X^\gamma$ for a sufficiently small fixed $\gamma>0$. It suffices to treat $y<z$, since otherwise $U$ is bounded. An odd split prime $q$ has $8(q-1)$ classes modulo $q^2$ where its exact valuation is one. The local density is $g(q)=8(q-1)/q^2$. Choose each split prime $y<q\le z$ independently with probability $\theta$, with $0\le\theta<1$. For any realization, count odd seeds avoiding these simple-prime events. For a squarefree product $d$ of selected primes, CRT counts the intersection with main term $N g(d)$, where $N$ is the number of odd seeds. The remainder is $O(d8^{\omega(d)})$, by counting each allowed class modulo $d^2$ along the odd-input progression.

The Selberg upper-bound sieve at level $R$ consequently gives
\[
   S\le N/G(R)+O(R^{4+o(1)}),\qquad
   G(R)=\sum_{d\le R}\prod_{q\mid d}\frac{g(q)}{1-g(q)}.
\]
Here the sum ranges over squarefree products of selected primes. To recall the error bound, square the usual divisor majorant with $\lambda_1=1$, supported at $d\le R$. Its optimal local quadratic form is $1/G(R)$ and its coefficients have absolute value at most one. These identities follow by diagonalizing the lcm form: with $k(q)=g(q)/(1-g(q))$ the optimal coefficient is $\mu(d)\prod_{q\mid d}(1-g(q))^{-1}G_{(d)}(R/d)/G(R)$, where $G_{(d)}$ omits primes dividing $d$. Expanding the product shows the numerator in absolute value is a subsum of $G(R)$. The error sums over at most $R^2$ lcm's with repetition, each at most $R^2$ and with $8^{\omega([d,e])}=R^{o(1)}$ uniformly.

Normalize the unrestricted Euler sum to probability one. Its independent prime inclusions have probabilities $g(q)$, so the expected $\log d$ is at most $\sum_{q\le z}8\log q/q\ll\log z$. Choose $\gamma$ to make this at most $(\log R)/2$. Markov's inequality gives $G(R)\ge\tfrac12\prod(1-g(q))^{-1}$ for every selected set, with the product over that set. Averaging over the original random choices now yields
\[
 \sum_c(1-\theta)^{J_y(c)}
   \le 2N\prod_{\substack{y<q\le z\\q\equiv\pm1\ (32)}}(1-\theta g(q))
         +O(X^{1/4+o(1)})\ll X U^{-\theta}.
\]
The left side only decreases when all simple primes beyond $z$ are included. The last estimate uses Mertens in the two split classes, and its constant is uniform in $\theta$. Choosing $1-\theta=1/(1+\log U)$ proves (2). Choosing $1-\theta=\alpha$ proves (3). These are applications of standard one-dimensional sieve estimates. Related polynomial-value bounds for multiplicative functions appear in [Henriot, *Mathematical Proceedings of the Cambridge Philosophical Society* 152 (2012)](https://doi.org/10.1017/S0305004111000752).

## Exact-exponent moments and a certified finite shell

For a squarefree product $d$ of split primes, the local counting remainder improves to $O(16^{\omega(d)})$. Expand the intersection of exact-exponent-one events as $\prod_{q\mid d}(1_{q\mid h(c)}-1_{q^2\mid h(c)})$. Each of its $2^{\omega(d)}$ terms has $8^{\omega(d)}$ CRT classes at the corresponding mixed modulus, with one odd-input class modulo twice that modulus above each class. The main terms subtract to $N g(d)$ as before. Thus the Selberg quadratic error can be taken as $R^{2+o(1)}$, for example with $R=X^{1/4}$ and correspondingly small fixed cutoff exponent for $z$.

When $U\to\infty$, the normalized count $(J_y(c)-\log U)/\sqrt{\log U}$ converges to the standard normal law on the odd input shell. For a fixed positive integer moment order $m$, truncate at $z=X^{1/(4m)}$. The mixed expectation for $r\le2m$ distinct prime indicators differs from the product of their local densities by $O_m(X^{-1})$ by the same expansion. For repeated indicators use idempotence. Expanding centered moments through $2m$ and summing at most $O_m(z^{2m})$ terms leaves $O_m(X^{-1/2})$ error compared with independent Bernoulli variables of means $g(q)$. The model mean is $\log U+O_m(1)$ and the variance differs from the mean by $O(1)$ since $\sum_q g(q)^2<\infty$. Each higher fixed cumulant is $O_m(\log U)$, from the cumulant polynomial of a Bernoulli variable. The number of primes above $z$ for each input is at most $32m+O(1)$ by $|h(c)|\ll X^8$. Its effect on the normalized $m$-th moment tends to zero by the bounds on the lower normalized moments. The normal law is moment-determinate. This limit describes the typical range, while (2) bounds the tail for fixed small $K$.

The full independently certified shell $X=2^{18}$ contains 131,072 odd inputs. The following counts are exact. The final column is $U$ times the sample mean of $t^{J_y(c)}$ with $t=(1+\log U)^{-1}$.

| $y$ | $J\le0$ | $J\le1$ | $J\le2$ | $J\le3$ | $J\le4$ | $U\,\mathrm{mean}(t^J)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 7,263 | 32,999 | 71,504 | 104,328 | 0.43546 |
| 31 | 0 | 9,892 | 40,833 | 81,693 | 111,667 | 0.41420 |
| 127 | 0 | 11,518 | 45,805 | 87,801 | 115,698 | 0.46628 |
| 1,023 | 0 | 16,251 | 58,496 | 101,185 | 123,118 | 0.60076 |
| 8,191 | 0 | 21,371 | 70,888 | 111,834 | 127,567 | 0.75666 |
| 65,535 | 0 | 27,036 | 82,408 | 119,710 | 129,839 | 0.93492 |
| 131,071 | 0 | 28,967 | 85,977 | 121,657 | 130,232 | 1.00000 |

For this finite shell the least largest simple prime is 22,522,849, attained at $c=273343$. There the nine prime factors of $h(c)$ all have exponent one. Every input has a simple prime $q$ with $q^{20}>c^{27}$, and exactly four inputs have no simple prime with $q^5>c^7$. All power comparisons used exact integers. The replay verifies the certified factor rows' decompressed checksum. [Factor rows](abc_middle_prime_shell_18.rows.gz) · [Ledger replay](abc_octic_simple_prime_ledger.py)

```sh
python3 -B abc_octic_simple_prime_ledger.py abc_middle_prime_shell_18.rows.gz
```
