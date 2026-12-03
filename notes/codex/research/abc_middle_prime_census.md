# Counting octic prime squares in finite middle cells

3 December 2026, ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Write

$$
 h(c)=c^8-32c^6+160c^4-256c^2+128,\qquad c=2t+1.
$$

Two exact methods reach the difficult finite region $p\asymp X^2$ for odd $X<c\le2X$. The prime-driven method has exhausted the new dyadic prime intervals $[2^{36},2^{37})$ and $[2^{37},2^{38})$. It found zero incidences in the critical seed shell $X=2^{18}$, and eleven witnesses in a wider search $c\le256p$. The seed-driven method factors all values of $h(c)$ in a prescribed input interval, so it can also count in prime cells far beyond a practical prime loop. A third, [thin-chart method and explicit exclusions](abc_middle_prime_census_chart.md) handles strips around rational multiples of $c^2$. The results concern finite ranges.

## Prime-driven enumeration

The permitted odd primes are $p\equiv\pm1\pmod {32}$. The C++ scanner reuses the [established wide-scan arithmetic](abc_octic_wide_prime_scan.cc). A segmented sieve enumerates the two progressions. A primitive 32nd root in the split or norm-one torus gives four odd traces. Inverting them gives one root from each opposite pair modulo $p$. For a representative $a\in(0,p)$, let

$$
 b=h(a)/p\pmod p,\qquad k=-b/h'(a)\pmod p.
$$

Then $r=a+kp\in(0,p^2)$ is the unique root above $a$, and the opposite root is $p^2-r$. One is odd, and this is the only odd occurrence from the pair below $p^2$. In `near` mode the bound $c\le M p<p^2$ ensures that testing this occurrence counts the entire requested window. The inverse traces and derivative inverses are both batched. Base-$p$ digits avoid native multiplication modulo an overflowing $p^2$.

For a fixed rectangle, the other mode identifies the roots modulo $p$ that have an odd occurrence in the input interval, then computes the Hensel digit only for those occurrences. Each rectangle is half-open in primes $P_0\le p<P_1$ and open-closed in inputs $C_0<c\le C_1$. The code accepts prime intervals with $P_1\le2^{48}$ and uses exact integer arithmetic for all prime and root decisions. Reported model sums use floating-point addition. To cross-check the prime enumeration and the parity choices, the Python checker directly enumerated the small rectangle $31\le p<200000$, $2<c\le300$, recovering all 192 candidates and their lifts, including two actual squares. A separate direct small `near` sweep $31\le p<2000$, $c\le16p$, checked all eight octic hits and all three qualifying small quartic roots.

## New complete prime intervals and broader witnesses

| Prime interval | Eligible primes | Hits with $c\le256p$ | Minimum $c/p$ | Uniform-root model mean |
|---|---:|---:|---:|---:|
| $[2^{36},2^{37})$ | 339,013,256 | 5 | 48.1169154587 | 3.50707399 |
| $[2^{37},2^{38})$ | 659,974,717 | 6 | 38.5497516955 | 3.41355300 |
| $[2^{40},2^{40}+2^{34})$ | 77,433,074 | 1 | 195.890088923 | 0.07155765 |

Every reported witness was separately checked with proved primality and integer division of $h(c)$, with both FLINT and a standard-library trial-division replay. All twelve have $v_p(h(c))=2$. In particular the [record $p/t=31/54$](abc_octic_w4_tail.md) previously verified below $2^{32}$ and retained in the [prime scan below $2^{36}$](abc_consecutive_quantitative_law.md) remains the exact maximum for all odd $c=2t+1\ge3$ and prime $p<2^{38}$. In the two new complete dyadics, any $c>256p$ has smaller ratio automatically. The new witnesses are in the wider linear-size relation and have $p$ much smaller than $c^2$.


A targeted additional check also extends the exact maximum $p/c=31/109$ to $p<2^{38}$. Below $2^{32}$ this was already established, and the two new complete dyadics exclude any larger ratio. In the intervening $[2^{32},2^{36})$, the prior $p/t$ test leaves open only

$$
 (108/31)p+1\le c<(109/31)p.
$$

Each odd representative in this gap is $a+3p$ for an even root $a\in(0,p)$ modulo $p$. The `record-gap` mode applied a square test only to such roots. It checked 21,542,958 and 21,544,361 candidates for the minus and plus residue classes and found zero hits. The eligible prime counts 166,946,206 and 166,942,913 agree independently with the quotient-block prime counter. A direct small control at $31\le p<2000$ matched the five mod-$p$ candidates and found zero square hits. Thus both finite maxima hold, with equality at $(p,c,t)=(31,109,54)$.

| $p$ | $c$ | $v_p(h(c))$ |
|---:|---:|---:|
| 83915559263 | 13225782173361 | 2 |
| 84172712191 | 21018793893981 | 2 |
| 97840658561 | 4707790696401 | 2 |
| 99284118719 | 17904129595165 | 2 |
| 114291331871 | 7547057355367 | 2 |
| 166795363039 | 13971591802827 | 2 |
| 196182864161 | 7562800700319 | 2 |
| 204205939711 | 49596054984283 | 2 |
| 214240849919 | 47637714049549 | 2 |
| 245334850367 | 22726192391559 | 2 |
| 255829046591 | 46277843882819 | 2 |
| 1105847217281 | 216624509728529 | 2 |

For even $M=256$, there are exactly $M(p-1)/2$ odd inputs through $Mp$ that are units modulo $p$. Treating the eight roots as uniformly distributed among $p(p-1)$ unit residues modulo $p^2$ gives the model mean $4M\sum_p1/p$. The values in the table use the sum over the actual eligible primes. For a fixed odd input rectangle of size $N$ with $c<p$, the displayed small-root models are $8N\sum_p 1/p$ and $8N\sum_p1/p^2$. They use $p,p^2$ in place of the unit counts, a negligible relative difference in these prime ranges. The conditional hypothesis treats each observed first-digit candidate as having a uniform lift digit, giving mean $\sum_{(c,p):\ p\mid h(c)}1/p$. These are model expectations. The enumeration makes no independence assumption.

## Critical-window first and second digits

| Prime interval | Odd input interval | Exact mod-$p$ incidences | Mod-$p$ model | Exact mod-$p^2$ incidences | Conditional model mean |
|---|---|---:|---:|---:|---:|
| $[2^{36},2^{36}+2^{33})$ | $(2^{18},2^{19}]$ | 643 | 617.21811 | 0 | $8.83946\times10^{-9}$ |
| $[2^{40},2^{40}+2^{34})$ | $(2^{20},2^{21}]$ | 310 | 293.10012 | 0 | $2.79798\times10^{-10}$ |

In the first rectangle all 643 distinct primes contributed one candidate each, on 642 different inputs. In the high rectangle all 310 candidate primes and inputs were distinct. The high-rectangle arithmetic of every reported lift was independently reproduced in Python. The inspection of 16 equal bins for $k/p$ produced counts $17,23,31,20,19,20,19,20,19,21,15,20,22,20,18,16$ for the 320 primes in the minus class of the first rectangle, against 20 per bin for the uniform model. The least circular lift distance $\min(k,p-k)/p$ there was $33677929/75181263841$ in the full rectangle, attained at $c=470421$. The corresponding high-rectangle minimum was $1570797057/1106326544863$ at $c=1070667$. The absence of zeros at these model means supplies little calibration of the exact-zero probability. The smaller validation rectangle, in which both square hits actually occur, had 192 first-digit incidences versus the unconditioned model 191.20. The model conditional on these observed incidences gives 1.634 square hits for the two observed.

Squaring an opposite pair gives one lifted root $U=r^2\bmod p^2$ of $g(u)=h(\sqrt u)$. When $U$ is a small positive integer square, $\sqrt U$ or its opposite residue is already a lifted root of $h$. In the high prime interval the exact counts of $U\le p,2p,4p$ are all zero, with uniform quartic-root model means $0.00027952$, $0.00055904$, $0.00111809$. In the small $[31,2000)$ control, $U\le4p$ gave $(p,U)=(127,231),(257,763),(641,1974)$, none square. Both $U$ and the ordinary Hensel lifts are computed through the polynomial arithmetic, without casting roots to floating point.

## Seed-driven factorization and independent verification

A complete factorization of $|h(c)|$ exposes every $p$ and its exact valuation at that input. This removes any upper prime cutoff in the selected input interval. Every row produced by PARI is multiplied back to the exact polynomial value and each returned prime is proved with `isprime`, including factors too large for a probable-prime return from `factor`. The independent replay uses FLINT's proved `is_prime`, checks products and preserves the exact odd interval without duplicate or missing rows. [PARI factorization and primality documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Arithmetic_functions.html#isprime) · [FLINT proved primality](https://flintlib.org/doc/fmpz/fmpz_is_prime.html)

The prime-driven rectangle scans roughly the eligible primes in its width and needs modular trace generation at each of them. The seed-driven scan needs one complete factorization per odd input, of values with bit length $O(\log X)$. Its running time depends on the cofactor factorization difficulty. The chart scan requires at most $2R+1$ quartic factorizations for fixed displacement $|x|\le R$, regardless of the upper prime height. These operational tradeoffs determine which method is practical for each finite region.

The short high input interval $2^{22}<c\le2^{22}+8192$ comprises 4,096 odd seeds, all completely factored and independently replayed. In the fixed cells $2^j X^2\le p<2^{j+1}X^2$ for $j=-3,-2,-1,0,1,2,3$ with $X=2^{22}$, the exact mod-$p$ counts were $99,99,106,100,79,90,81$ and every valuation was one. In the central cell $j=0$ the conditional digit model mean was $4.03472\times10^{-12}$. The largest ratio $p/c$ among the 52 repeated-prime occurrences across this short interval was at $(p,c)=(2719,4202023)$, with $p/c=0.000647069\ldots$.

As a small efficiency check, removing known factors through $2\cdot10^7$ with a prime pre-sieve before factoring the same 512 high inputs produced byte-for-byte identical rows. The timed factoring stages took about 46.7 and 46.8 CPU seconds with and without the pre-sieve, respectively, before charging the pre-sieve itself. The simpler complete factor loop is the default.

The complete main shell $2^{18}<c\le2^{19}$ contains 131,072 odd inputs. Its factor rows have 452,174 distinct input–prime entries, with exponents included. FLINT independently reproved the factors and reconciled every row. The 643 first-digit candidates from the independent prime-side probe matched the factor rows exactly, and all their Hensel digits were replayed. Exactly 1,420 entries have valuation at least two, spread over 1,417 inputs. The largest repeated prime anywhere in the shell is $46273$ at $c=282933$, so the zero count for prime squares is exact throughout the central region and indeed for every prime $p>46273$ in this finite shell.

| $j$ | Mod-$p$ incidences in $[2^jX^2,2^{j+1}X^2)$ | Mod-$p$ incidences in $[2^jc^2,2^{j+1}c^2)$ | Fixed-cell conditional lift model mean |
|---:|---:|---:|---:|
| −3 | 3,867 | 3,822 | $3.27459\times10^{-7}$ |
| −2 | 3,876 | 3,703 | $1.63147\times10^{-7}$ |
| −1 | 3,687 | 3,571 | $7.78098\times10^{-8}$ |
| 0 | 3,585 | 3,469 | $3.78193\times10^{-8}$ |
| 1 | 3,528 | 3,418 | $1.84916\times10^{-8}$ |
| 2 | 3,438 | 3,289 | $9.00373\times10^{-9}$ |
| 3 | 3,334 | 3,284 | $4.37037\times10^{-9}$ |

Every incidence in this table has valuation one. The 25,315 primes in the seven fixed cells are all distinct. In the $j=0$ cell, 42 inputs had two candidate primes and one had three. The $j=1$ cell had 50 inputs with two and one with three. The independently sieved prime sums predict 3,591.24 and 3,495.48 first-digit incidences for these two cells and $3.77565\times10^{-8}$ and $1.83741\times10^{-8}$ second-digit incidences under the uniform root model. The observed first-digit counts are close in this particular finite shell. The zero square counts are compatible with the model's very small expected numbers.

The broad repeat at $(p,c)=(46273,282933)$ has $p/c=0.16354755366\ldots$. The full depth-four factorization, including the base and older layers, gives $P_4/\operatorname{rad}(P_4)=1{,}249{,}371$ and $Q_4\simeq1.01450418$. The integer radical verifies a strict hit. The repeats at $(10687,314879)$ and $(5279,264511)$ likewise give strict hits with exact excesses 1,367,936 and 253,392. They are examples in the broader range and do not enter the critical cells.

On this workspace the two full dyadic prime scans took about 5.3 and 10.5 minutes at one CPU each. Complete factor discovery and PARI primality checks on the main seed shell took about 44 minutes at one CPU. The short high seed slab took about 6.5 minutes. Splitting the prime interval or the odd-input interval into disjoint contiguous pieces permits independent workers. The factor-row verifier checks input coverage, and the candidate-set crosscheck tests equality with the complete factored rectangle. The full ledger SHA-256 is `049156e0efc209c03f8603b5e5cb41393d1ce208b5d9eae822d84ff3688a60fa`. After `gzip -n`, the 3.5 MB ledger SHA-256 was `e15d2060d6938d75f8fc139df26c6ad53391d749a8398b276787964ff25d1733`.

## Reproduction

Run in the research-note directory with `abc_octic_wide_prime_scan.cc` beside the new C++ source. A manually selected PARI environment here used cypari 2.5.7 / PARI 2.15.4, and the independent replay used Python-FLINT 0.9.0, with C++ compiled using GCC 14.2.0. All row verification calls below accept ordinary ASCII or gzip-compressed rows.

```sh
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_middle_prime_census.cc -o /tmp/abc-middle
/tmp/abc-middle 31 200000 2 300 dump > /tmp/abc-small.log
python3 -B abc_middle_prime_census.py check-probe /tmp/abc-small.log
/tmp/abc-middle near 31 2000 16 > /tmp/abc-near-small.log
python3 -B abc_middle_prime_census.py check-near /tmp/abc-near-small.log
/tmp/abc-middle near 68719476736 137438953472 256 > /tmp/abc-near-first.log
/tmp/abc-middle near 137438953472 274877906944 256 > /tmp/abc-near-second.log
/tmp/abc-middle sums 68719476736 137438953472
/tmp/abc-middle sums 137438953472 274877906944
/tmp/abc-middle record-gap 4294967296 68719476736
python3 -B abc_middle_prime_census.py check-near /tmp/abc-near-first.log
python3 -B abc_middle_prime_census.py check-near /tmp/abc-near-second.log
/tmp/abc-middle 68719476736 77309411328 262144 524288 dump > /tmp/abc-window1.log
/tmp/abc-middle near 1099511627776 1116691496960 256 > /tmp/abc-near-high.log
/tmp/abc-middle 1099511627776 1116691496960 1048576 2097152 dump > /tmp/abc-window-high.log
python3 -B abc_middle_prime_census.py check-probe /tmp/abc-window-high.log --witnesses-only --verifier trial
python3 -B abc_middle_prime_census.py generate 262144 524288 > /tmp/abc-shell.rows
gzip -n -c /tmp/abc-shell.rows > /tmp/abc-shell.rows.gz
sha256sum /tmp/abc-shell.rows /tmp/abc-shell.rows.gz
python3 -B abc_middle_prime_census.py profile 262144 /tmp/abc-shell.rows
python3 -B abc_middle_prime_census.py check-probe /tmp/abc-window1.log /tmp/abc-shell.rows
python3 -B abc_middle_prime_census.py generate 4194304 4202496 > /tmp/abc-slab.rows
python3 -B abc_middle_prime_census.py profile 4194304 --c-hi 4202496 /tmp/abc-slab.rows
python3 -B abc_middle_prime_census.py examples 282933 314879 264511
```
