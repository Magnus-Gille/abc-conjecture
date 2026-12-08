# Complete factorizations behind all 41,061 central first pairs

On the seven [previously scanned rectangles](abc_central_trace_fingerprint.md), the 41,061 first pairs come from 40,160 distinct odd seeds. We factored the entire $h(c)$ at each of these inputs. PARI/GP 2.17.2 proved the primality of each factor with `isprime`; a separate Python-FLINT pass proved them again, multiplied each factorization back and matched the input set. The largest prime appearing to exponent at least two was **2,113 at $c=2,064,829$**. Exactly 39,701 values were squarefree, and 459 had a repeated factor. This covers all prime sizes at these **selected** inputs, including primes outside their scanned rectangles. It is not a squarefreeness frequency for a typical seed. [Canonical factor rows](abc_central_factor_candidates.rows.gz) · [Generation and independent verification](abc_central_candidate_factorization.py)

| $X$ | Selected seeds | First pairs | Squarefree values | Largest repeated prime | Seed attaining it |
|---:|---:|---:|---:|---:|---:|
| $2^{14}$ | 570 | 592 | 563 | 97 | 16,569 |
| $2^{15}$ | 976 | 1,007 | 966 | 191 | 36,549 |
| $2^{16}$ | 1,915 | 1,973 | 1,888 | 1,567 | 110,035 |
| $2^{17}$ | 3,740 | 3,866 | 3,701 | 193 | 247,773 |
| $2^{18}$ | 6,934 | 7,113 | 6,867 | 577 | 356,665 |
| $2^{19}$ | 13,064 | 13,386 | 12,922 | 1,087 | 889,179 |
| $2^{20}$ | 12,961 | 13,124 | 12,794 | 2,113 | 2,064,829 |

For a seed let $B(c)$ be the product of **all** its listed first primes. Sparse elimination over $\mathbf F_2$ gives rank **40,160** for the squareclasses of $h(c)/B(c)$ across all seven rectangles together. Fifteen stripped rows lack an odd-valuation factor private to that input among the full 40,160 values, so merely finding private columns does not certify the full rank. We also used the eight explicit roots at each prime to check all positive integer neighbors, including even ones. All but two of the stripped values had a prime of exact valuation one absent at all other input distances at most $\lfloor\sqrt X\rfloor$. The two exceptions were $c=480303,630329$; each had three first primes removed. At 40,119 seeds the strongest such witness was private even out to distance $X$. At 17,223 seeds a single extra prime of exact valuation one exceeded $h(c)/X^4$, sufficient on its own to exclude every $q^2\mid h(c)$ with $q\ge X^2$.

These residual values are first-power controls. When dividing by an individual first divisor $p$ instead, the other first primes at the same seed remain available as witnesses; this changes the count. The [full-cofactor inequalities](abc_central_full_cofactor_mass.md) concern $h(c)/p^2$ on real second-power hits, of which the selected data contain none.

From this directory the following commands regenerate and check the archive.

```sh
python3 -B abc_central_candidate_factorization.py --gp gp --jobs 3 --archive /tmp/abc-candidates.rows.gz
python3 -B abc_central_candidate_factorization.py --verify-ledger abc_central_factor_candidates.rows.gz
```

The second command requires Python-FLINT. Both runs give the uncompressed canonical SHA-256 `76e1c05d23311d877e0b61f66f66220d7a6063ed7a0d252d1ea52e1d54cef720`. A further seed-side pass in the $X=2^{19}$ shell includes inputs without any first divisor in the central band. Its coverage is reported in the [pass review](abc_central_fourth_hour_review.md).

## Consecutive odd seeds at $X=2^{19}$

The [second ledger](abc_central_factor_shell19_prefix.rows.gz) contains all 196,608 odd seeds $524289\le c\le917503$, in three blocks of 65,536. Selection did not use divisibility by any first prime. The blocks contain 64,826, 64,825 and 64,831 squarefree values, respectively, for a total of 194,482. The largest repeated primes in order were 12,161, 7,457 and 25,247. The overall maximum was attained at $c=894519$. No repeated prime exceeded $4X$ anywhere in the interval. The 10,027 first pairs within this prefix also occur in the earlier seven-rectangle ledger.

From this directory, with Python-FLINT installed, verify the input set, prime proofs, products and first-prime lists with

```sh
python3 -B abc_central_candidate_factorization.py --shell-log 19 --count 196608 --verify-ledger abc_central_factor_shell19_prefix.rows.gz
```

The canonical uncompressed SHA-256 is `768dc0cfc26280c258061abee4865a6cd23fd949a8c7fd7e7394795f6fe69ebe`. The first command from the preceding section with `--shell-log 19 --count 196608` and a fresh archive destination regenerates the entire prefix.

## Recovered batches in the last quarter

The [supplemental factor rows](abc_central_factor_shell19_supplement.rows.gz) are the 20 completed PARI batches saved when the last quarter of the shell was interrupted on December 3. Their seed set is exactly $c=917505+128k+2j$ for $0\le k<1024$ and $0\le j<20$. This gives 20,480 rows and leaves 45,056 odd inputs outside the union of this supplement and the consecutive prefix in the $2^{19}$ shell.

Exactly 1,055 of these rows also occur in the seven-rectangle candidate ledger. Their canonical rows agree byte for byte. The other 19,425 distinct inputs are additional to the two earlier ledgers. In the supplement, 20,256 values are squarefree. The largest prime occurring more than once is 3,359 at $c=939923$. These counts describe the stated seed set.

From this directory, with Python-FLINT installed, run

```sh
python3 -B abc_central_verify_shell19_supplement.py
```

The check proves primality, multiplies the factors back to $h(c)$, checks every seed in order, compares the full first-prime band and verifies every overlapping factor row. The canonical uncompressed SHA-256 is `432d3b1dbcdaf55e2fe68878e96697ea2dc2570bf6dcd869e85a2d40cd31e95a`.
