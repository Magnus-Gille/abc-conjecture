# The least prime in a layer and reflected shifted exponentials

For the fixed seed `(1,8,9)`, let $E_j=|d_j|$, $k=j+3$ and $P^-(E_j)$ be the least prime factor. The [fixed-orbit factor audit](abc_fixed_seed_mixed_valuations.md) proves that each possible prime has the form $h2^k+s$, $s=\pm1$. Its reciprocity test requires $6\mid h$ for even $h$ and $h\equiv(-1)^k s\pmod3$ for odd $h$. The endpoints $2^k\pm1$ can be prime only when $k$ is prime or a power of two, a set of density zero.

## Certified lower densities without analytic conjectures

For each candidate apart from the two endpoints, use the primes $q\le50000$ for which $\operatorname{ord}_q(2)$ divides $L=720720$. If $h2^r+s\equiv0\pmod q$, that candidate is composite for every sufficiently large $k\equiv r\bmod\operatorname{ord}_q(2)$. Mark those classes and the parity restrictions in a binary array of length $L$. In each unmarked candidate class the test is inconclusive. The counts below are exact counts of the classes where *every* candidate with $h<H$ was ruled out, up to the density-zero endpoint exception. They prove lower bounds for the lower natural density of $P^-(E_j)\ge H2^{j+3}-1$. The argument gives no upper density and no bound on a prime's valuation. [Standard-library verifier](abc_fixed_seed_prime_floor.py)

| $H$ | Certified classes out of 720720 | Lower proportion |
|---:|---:|---:|
| 5 | 720720 | 1 |
| 6 | 434855 | 0.60336 |
| 7 | 191048 | 0.26507 |
| 10 | 118862 | 0.16492 |
| 16 | 17655 | 0.02449 |
| 24 | 5121 | 0.00710 |
| 32 | 8 | 0.00001110 |

The same eight classes remain valid on removing a finite initial segment and all exceptional endpoint depths. The [earlier progression argument](abc_fixed_seed_audit.md) gives a positive lower density for every fixed $H$ with a much larger unspecified period.

## A conditional density-one limit

Assume GRH and Järviniemi–Teräväinen's Hypothesis 1.2 for the pairs $(2,b)$ used below. Then for each fixed $H$ the density in the preceding statement is one. Equivalently, $P^-(E_j)/2^{j+3}$ tends to infinity **in natural density**. Mersenne prime depths can realize the lower endpoint, so this statement imposes no pointwise divergence. [Järviniemi–Teräväinen, Advances in Mathematics 429 (2023), §§1 and 5](https://arxiv.org/pdf/2010.01789v2#page=14)

Here is why integer shifts in the published sieve also handle an integer *coefficient* in front of $2^k$. For odd $g>1$, let $b=\pm g$ and use the proof for $2^n-b$. For the chosen primes $p\le\sqrt x$ its events are $n\equiv\ell(p)\bmod\operatorname{ord}_p(2)$, with at most one point removed. Reflect each event to the class of $-\ell(p)$. Its cardinality on $1\le n\le x$ changes by $O(1)$. Likewise each pairwise intersection is either empty for both signs or a single reflected progression with count changed by $O(1)$. Removing or restoring the isolated exceptions has the same bounds. Summing and dividing by $x$ changes the first moment by $O(\pi(\sqrt x)/x)$ and the raw second by $O(\pi(\sqrt x)^2/x)=o(1)$. Thus the diverging mean and the variance $o(\mathrm{mean}^2)$ in their (5.1)–(5.2) persist. Almost every $n\le x$ has such a prime divisor of $b2^n-1$. Except for $O(\log x)$ initial indices its absolute value exceeds $\sqrt x$. For an even coefficient write $h=2^e g$ and translate $n=k+e$. For $g=1$ the ordinary Mersenne and Fermat exponent restrictions suffice. Intersect these density-one sets for the finitely many $h<H$ and both signs. The passage to all fixed $H$ is a statement of convergence in density and supplies no uniform rate in $H$. [Source equations (5.1) and (5.2)](https://arxiv.org/pdf/2010.01789v2#page=14)
