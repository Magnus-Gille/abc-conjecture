# Direct and nearby tests of the octic Hensel digit

3 December 2026. ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Set

$$
h(c)=c^8-32c^6+160c^4-256c^2+128.
$$

For odd $c=2t+1$ this is the depth-four consecutive-seed layer. Earlier work distinguishes the first digit from the lifted digit and verifies finite critical rectangles and the shell $2^{18}<c\le2^{19}$. Its smallest direct critical windows had predicted literal-zero counts below $10^{-8}$. The new experiments give complementary calibration at different digit scales. [First-occurrence audit](abc_middle_first_occurrence_audit.md) · [Previous census](abc_middle_prime_census.md)

1. A fixed calibration shell $2^{40}<c\le2^{41}$ gives **8,043 exact squares** from **170,493,061,988 first-digit incidences** over eight successive prime dyadics, against a conditional model mean of $8069.8584563$. These primes are much smaller than $c$, so the tested digit is the matching nonzero quotient of $c$.
2. In the actual critical cells on the certified $2^{18}$ shell, the zero-centered radius $2^{24}$ in digit units contains 25 cases, against 21.41 in the uniform model. The same radius around three other phases gives 25, 25 and 23. The exact zero atom is empty, with predicted count $6.38\times10^{-7}$.
3. Without first-digit screening, centered windows of radius $\lfloor p^{1/3}\rfloor$ contain 123 opposite pairs against model mean 138.17, with 121 to 140 in the controls.
4. In a separate all-prime parity control through $2^{30}$, four literal-zero witnesses have even $c$ and no witness has odd $c$. The even witnesses lie outside the consecutive-seed family.

## Exact counts in a fixed shell with power to detect lifts

Write $c=a+\ell p$ with $0<a<p$ whenever $p\mid h(c)$. Only $p\equiv\pm1\pmod {32}$ occur. At each such odd prime the eight roots are simple and come in four opposite pairs. Set

$$
b_p(a)\equiv h(a)/p\pmod p,\qquad k_p(a)\equiv-b_p(a)h'(a)^{-1}\pmod p.
$$

Expansion modulo $p^2$ proves $p^2\mid h(c)$ exactly when $\ell\equiv k_p(a)\pmod p$. Thus the tested second-digit **error** is zero. When $c<p$, this is literally $k_p(c)=0$. The calibration shell below has $p<c<p^2/2$ and hence tests literal equality $\ell=k_p(a)$ at a nonzero digit. A model for this moving target can be tested with thousands of positive incidences; carrying that result to the literal zero atom at $p\asymp c^2$ would require an additional argument.

Choose $a<p/2$ in each opposite pair and write $k=k_p(a)$. The lifts are $a+kp$ and $p^2-a-kp$, so for the shell define

$$
K_{p,a}=\{k\in\{0,\ldots,p-1\}:a+kp\text{ or }p^2-a-kp\text{ is odd and in }(2^{40},2^{41}]\}.
$$

Each membership condition is a step-two progression in $k$. They are disjoint because $2^{41}<p^2/2$. Consequently $A_{p,a}=|K_{p,a}|$ counts the exact first-digit candidates from the two roots, even though testing the actual lift requires just one membership check. The C++ scanner tests both candidates from each pair after a segmented sieve of all odd primes. It computes $a$ from traces of primitive 32nd roots and uses base-$p$ quotient arithmetic to obtain $b_p(a)$.

All rows use the same odd input shell. The four controls shift the same actual $k$ before testing membership. In `+p` and `−p`, the shifts are $-h'(a)^{-1}$ and $h'(a)^{-1}$ respectively, so they exactly test $h(c)+p$ and $h(c)-p$ modulo $p^2$. The remaining shifts are $\lfloor p/4\rfloor$ and $\lfloor p/2\rfloor$ on the chosen pair coordinate, using reflection for the opposite root. Each shift leaves $A_{p,a}/p$ unchanged under a uniform phase model.

| $j$, primes in $[2^j,2^{j+1})$ | Split primes | First-digit candidates | Exact squares | $+p$ | $-p$ | Quarter | Half | Conditional mean |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 22 | 33,542 | 24,438,842,503 | 4,252 | 4,239 | 4,156 | 4,239 | 4,135 | 4213.780 |
| 23 | 64,228 | 23,394,867,943 | 1,982 | 2,016 | 2,059 | 2,094 | 2,066 | 2016.370 |
| 24 | 123,170 | 22,434,978,970 | 970 | 985 | 916 | 932 | 918 | 966.953 |
| 25 | 236,769 | 21,560,644,431 | 454 | 436 | 517 | 463 | 488 | 464.566 |
| 26 | 455,785 | 20,748,986,568 | 218 | 235 | 213 | 220 | 201 | 223.502 |
| 27 | 878,503 | 19,993,168,281 | 96 | 98 | 115 | 103 | 102 | 107.668 |
| 28 | 1,694,491 | 19,284,083,660 | 49 | 54 | 62 | 57 | 67 | 51.930 |
| 29 | 3,275,852 | 18,637,489,632 | 22 | 26 | 27 | 26 | 26 | 25.091 |
| Total | 6,762,340 | 170,493,061,988 | 8,043 | 8,089 | 8,065 | 8,134 | 8,003 | 8069.858 |

### Two conditional null models

For the first model perturb $h(x)$ by $pG(x^2)$, where the four coefficients of $G$ of degree at most three are independent uniform elements of $\mathbb F_p$. The four $a^2$ from the opposite pairs are distinct. Their Vandermonde evaluation map is invertible, so the four resulting phase shifts are independent uniform. Different primes are randomized independently. A real deterministic polynomial can have additional relationships across its Hensel phases. This model gives a specified finite comparison.

Under that model the mean and variance of the count are

$$
\mu=\sum_{p,a}A_{p,a}/p,\qquad V=\sum_{p,a}A_{p,a}(p-A_{p,a})/p^2.
$$

Let $D=4I_0-I_1-I_2-I_3-I_4$ at a pair, with the five indicators corresponding to the actual and four shifted phases. The five events reuse a phase. The code counts all intersections of the rotated step-two progressions to compute $p^{-1}\sum_{k=0}^{p-1}D(k)^2$ exactly. The aggregate actual count is $-0.30229$ model standard deviations from $\mu$, and the aggregate matched contrast $4\cdot8043-(8089+8065+8134+8003)=-119$ is $-0.29723$ standard deviations from zero. The eight bandwise count deviations range from $-1.125$ to $0.600$. Under this model the largest absolute matched deviation is 1.532 standard deviations.

In the second model perturb $h$ by $pu$ with only one uniform $u\in\mathbb F_p$ per prime. This retains the three other even-polynomial coefficients and allows dependent hits within the prime. Given $d_a=h'(a)^{-1}$, the perturbed digit is $k_a-u d_a$. For two pairs, express the second digit in terms of the first by an affine map of $\mathbb F_p$. The joint event reduces to counting how many terms of an affine modular sequence indexed by one step-two progression lie in the other step-two progression. For an index interval $0\le i<n$ and a target index interval $0\le j<m$, the count is

$$
\sum_{i=0}^{n-1}\left(\left\lfloor\frac{Ai+B+p}{p}\right\rfloor-
\left\lfloor\frac{Ai+B+p-m}{p}\right\rfloor\right),
$$

with the factor two in each progression absorbed into $B$ by its inverse modulo $p$. Euclidean recursion evaluates the floor sums. The variance under this model is $7894.5078906$, compared to $7894.5126712$ under independent pairs, so the count deviation is also $-0.30229$ at the shown precision. Across all primes, 235 primes have two hits, five primes have three, and every hit uses a different seed. This yields 250 observed unordered same-prime hit pairs. Their model means are $263.0186776$ under independent pairs and $263.0162873$ under one constant per prime.

C++ stores floors of every moment term after multiplication by $10^{18}$. The error in the reported floor of a sum is at most the number of terms divided by $10^{18}$. The full mean is in $[8069.858456284751791516,8069.858456284778840876]$. Counts and modular decisions use integers throughout.

## Literal zero near the critical scale

Use the previous certified ledger for all odd $X<c\le2X$ with $X=2^{18}$. This adds new phase and radius diagnostics to the existing count of zero incidences. At $p>2X$ the first digit is $a=c$. There are 273,884 input–prime incidences with $p>2X$ in all, none with $k_p(c)=0$. Their model mean for the atom is about $0.0177462$.

In the seven fixed cells $p\in[2^j X^2,2^{j+1}X^2)$ for $-3\le j\le3$, there are 25,315 candidates, and their primes are all distinct. The positive-count control enlarges the zero atom to a circular interval of fixed **integer** radius $R$ in $\{0,\ldots,p-1\}$. Compare it to equal-cardinality intervals with centers $\lfloor p/4\rfloor,\lfloor p/2\rfloor,\lfloor3p/4\rfloor$. The conditional uniform mean of each is exactly $(2R+1)\sum_{(p,c)}1/p$.

| Integer radius $R$ | Zero center | Quarter | Half | Three quarters | Uniform mean each |
|---:|---:|---:|---:|---:|---:|
| 0, actual zero atom only | 0 | — | — | — | $6.3810\cdot10^{-7}$ |
| $2^{16}$ | 0 | 0 | 0 | 0 | 0.08364 |
| $2^{20}$ | 2 | 2 | 4 | 0 | 1.33819 |
| $2^{24}$ | 25 | 25 | 25 | 23 | 21.41109 |

The closest integer distance to zero is 295,461, at $(p,c,k)=(96142909087,515579,96142613626)$. Under independent uniform phases the probability of a minimum no larger than this is approximately $0.31414$, from the product of the exact complement fractions. In circular windows of width $1/256$ on $k/p$, the four counts are $103,99,101,86$ against $98.89$ each. The corresponding counts on the central dyadic $j=0$ alone are $21,8,18,16$, from 3,585 candidates. These measured windows have enough expected hits to inspect approximate phase balance, but their widths are many integer digits. At the exact atom the same sample has effectively no detection power.

There is a useful size control on the **raw** quotient $b=h(c)/p\bmod p$ outside the middle scale. Since $p\mid h(c)$, $b/p=\{h(c)/p^2\}$ exactly. For every $p\ge c^5$ joining the ledger, $0<h(c)<c^8$ gives $b/p<1/c^2$. Thus all 66,019 such raw digits fall in the zero-centered window of width $1/256$, and none in the other three windows. Their corresponding normalized digits give $236,261,234,238$ with conditional mean $257.89$ each. Multiplication by $-h'(c)^{-1}\pmod p$ can wash out the raw size control at this resolution. Using a raw quotient as a proxy for the normalized phase would conflate two different size distributions.

The same ledger covers a small-prime calibration with fixed odd $c$. For all split primes below $2^{14}$, the script collects the mod-$p$ roots from the ledger and reconstructs first and second counts exactly by decomposing the progressions of odd inputs into full periods plus residual masks. All actual counts agree prime by prime with the ledger. This provides a direct check when some roots have multiple matching odd inputs, unlike the large calibration shell.

## Centered endpoint windows without first-digit screening

The centered digit $(k+1/2)/p$ is the coordinate in the positive Fejér criterion. On the same eight prime dyadics as the large-shell test, let $d=\min(k,p-1-k)$ and count a pair if $d<M_p$. This treats the two opposite roots together. There are exactly $2M_p$ allowed digits as long as $2M_p<p$. The event is also exactly one positive lifted root $c<M_pp$, with either parity allowed. The two radii are $M_p=\lfloor p^{1/2}\rfloor$ and $M_p=\lfloor p^{1/3}\rfloor$. The square-root radius is of the same order as the centered-digit window at Fejér order $P^{1/2}$ for $P\le p<2P$. [Positive Fejér criterion](abc_middle_first_occurrence_audit.md)

| Radius $M_p$ | Actual pairs | $+p$ | $-p$ | Quarter | Half | Conditional mean |
|---|---:|---:|---:|---:|---:|---:|
| $\lfloor p^{1/2}\rfloor$ | 3,198 | 3,254 | 3,220 | 3,118 | 3,206 | 3222.615 |
| $\lfloor p^{1/3}\rfloor$ | 123 | 121 | 140 | 136 | 128 | 138.173 |

Both comparisons use the same shifts as before. The per-prime model mean is $8M_p/p$. Model-standardized deviations of the two totals are $-0.434$ and $-1.291$. A proof of an upper bound $O(P^{1/2-\delta})$ for the cube-root-radius row in an arbitrary dyadic interval would bound the exact critical-cell incidence count by $O(X^{1-2\delta})$ at $P\asymp X^2$, because every exact zero is in the positive endpoint test. The uniform model predicts $O(P^{1/3}/\log P)$ for that enlarged row. The measured counts test the behavior of precisely that finite majorant.

## Literal zero parity controls

Scan all **6,799,281** split primes $31\le p<2^{30}$. For each of the eight branches write the lifted root as $a+kp$ with $0<a<p$. The exact census of $0<c<p$ gives the following counts. The same first-digit data and uniform perturbation model gives $0.90811276$ expected in every cell. Each pair has one root of each parity modulo $p$, so every parity and every control has one accepting phase per pair. The two parity events are mutually exclusive within a pair at digit zero.

| Parity of $c$ | Exact $k=0$ | $+p$ | $-p$ | Quarter | Half |
|---|---:|---:|---:|---:|---:|
| Even | 4 | 0 | 3 | 0 | 0 |
| Odd | 0 | 3 | 2 | 0 | 0 |

| $p$ | $c$ | $v_p(h(c))$ |
|---:|---:|---:|
| 191 | 68 | 2 |
| 929 | 616 | 2 |
| 1,663 | 1,172 | 2 |
| 148,692,127 | 33,193,258 | 2 |

The maximum $p/c$ for positive even $c$ and an odd prime $p<2^{30}$ with $p^2\mid h(c)$ is therefore $148692127/33193258\approx4.479588204$. Any omitted $c\ge p$ has $p/c\le1$. The odd zero count is implied by the earlier finite bound $p/c\le31/109$. Tests for nearby nonzero integer digits $0\le k<16$ produced 29 total witnesses across both parities, including the four even literal zeros. These small-prime detections validate literal-zero arithmetic in the same polynomial. They give no odd-seed hit in the critical range, and all four have $p<c^2$.

## Detection power at each scale

For a fixed odd shell with $N\asymp X$ candidates for the input variable, the unconditional uniform residue model in a prime dyadic $P\le p<2P$ gives order $N/(P\log P)$ square hits. Its conditional analogue replaces the underlying first-digit expectation with the observed local population. At $P\asymp X^2$ the predicted dyadic count is order $1/(X\log X)$, whereas the first-digit population is order $X/\log X$. Near $P\asymp X$, a single dyadic still has predicted square count only order $1/\log X$. This explains the choice of a moving-target regime with $P$ smaller than $X$ for one test and radius expansion at the original critical scale for the other. The practical experiment can check arithmetic and phase balance at measured resolutions. The asymptotic large-square tail and the natural density of $W_4=1$ remain open.

## Reproduction and independent checks

The three scripts are beside this note. Compile the C++ scanner from this directory. The regular build uses the established wide-prime trace and base-$p$ implementation. The `ABC_SECOND_HENSEL_VERIFY` build uses three separate trace-halving steps from zero, Horner arithmetic modulo $p^2$ with 128-bit products, and a finite-difference derivative. Independent Python replays verify the small windows by direct enumeration and the first large dyadic by the trace-halving construction plus independent progression and floor-sum calculations. The quotient-block prime counter verifies split-prime totals by residue class without enumerating the primes in the target range. All 8,043 square witnesses in the fixed large shell and all 29 nearby-digit and 12 shifted-control witnesses in the canonical scan were checked with trial-division primality and integer congruences.

```sh
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_second_hensel_diagnostic.cc -o /tmp/abc-hensel
c++ -O3 -std=c++17 -Wall -Wextra -Werror -DABC_SECOND_HENSEL_VERIFY abc_second_hensel_diagnostic.cc -o /tmp/abc-hensel-alt
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_middle_split_prime_count.cc -o /tmp/abc-hensel-primes
mkdir -p /tmp/abc-hensel-replay
/tmp/abc-hensel 2 300 31 2000 dump > /tmp/abc-hensel-replay/tiny.log
python3 -B abc_second_hensel_replay.py independent --brute /tmp/abc-hensel-replay/tiny.log
for j in {22..29}; do
  /tmp/abc-hensel 1099511627776 2199023255552 "$((1<<j))" "$((2<<j))" dump > "/tmp/abc-hensel-replay/band-$j.log"
  /tmp/abc-hensel-alt 1099511627776 2199023255552 "$((1<<j))" "$((2<<j))" dump > "/tmp/abc-hensel-replay/alt-$j.log"
  diff -u <(sort "/tmp/abc-hensel-replay/band-$j.log") <(sort "/tmp/abc-hensel-replay/alt-$j.log") || exit
  /tmp/abc-hensel endpoint "$((1<<j))" "$((2<<j))" > "/tmp/abc-hensel-replay/endpoint-$j.log"
  /tmp/abc-hensel-alt endpoint "$((1<<j))" "$((2<<j))" > "/tmp/abc-hensel-replay/endpoint-alt-$j.log"
  diff -u "/tmp/abc-hensel-replay/endpoint-$j.log" "/tmp/abc-hensel-replay/endpoint-alt-$j.log" || exit
done
python3 -B abc_second_hensel_replay.py independent /tmp/abc-hensel-replay/band-22.log
python3 -B abc_second_hensel_replay.py witnesses /tmp/abc-hensel-replay/band-{22..29}.log
python3 -B abc_second_hensel_replay.py summary /tmp/abc-hensel-replay/band-{22..29}.log
/tmp/abc-hensel endpoint 31 2000 > /tmp/abc-hensel-replay/endpoint-tiny.log
python3 -B abc_second_hensel_replay.py endpoint --brute /tmp/abc-hensel-replay/endpoint-tiny.log
python3 -B abc_second_hensel_replay.py endpoint /tmp/abc-hensel-replay/endpoint-{22..29}.log
/tmp/abc-hensel canonical 31 2000 dump > /tmp/abc-hensel-replay/canonical-tiny.log
python3 -B abc_second_hensel_replay.py canonical --brute /tmp/abc-hensel-replay/canonical-tiny.log
/tmp/abc-hensel canonical 31 1073741824 dump > /tmp/abc-hensel-replay/canonical.log
/tmp/abc-hensel-alt canonical 31 1073741824 dump > /tmp/abc-hensel-replay/canonical-alt.log
diff -u <(sort /tmp/abc-hensel-replay/canonical.log) <(sort /tmp/abc-hensel-replay/canonical-alt.log)
python3 -B abc_second_hensel_replay.py canonical /tmp/abc-hensel-replay/canonical.log
/tmp/abc-hensel-primes 30 4194303 8388607 16777215 33554431 67108863 134217727 268435455 536870911 1073741823 > /tmp/abc-hensel-replay/prime-counts.log
python3 -B abc_second_hensel_replay.py primes /tmp/abc-hensel-replay/prime-counts.log /tmp/abc-hensel-replay/band-{22..29}.log /tmp/abc-hensel-replay/endpoint-{22..29}.log /tmp/abc-hensel-replay/canonical.log
```


For checksums, concatenate the `LC_ALL=C sort` of each `band-$j.log`, in increasing $j$, to get `996ec54033b8364b5149e7d9e26cefcb9a36fff1c07500e78059627f8db5df87`. The SHA-256 of `LC_ALL=C sort canonical.log` is `a7a776709ca437e9c62b083858013d8c0f3c7d832ca2158094a1548d9011fa2c`. The concatenation of the unsorted `endpoint-$j.log` files in increasing $j$ has SHA-256 `93eb91890b5e6e18395d3ff79bfec4fb67e34c5bc3f1885187f933c21c7c69d2`.

The ledger is the output `abc-shell.rows` of the previous census instructions. Recreate it with PARI if needed, or use the existing decompressed or gzip-compressed certified ledger. The SHA-256 of the decompressed bytes is `049156e0efc209c03f8603b5e5cb41393d1ce208b5d9eae822d84ff3688a60fa`. The `--verify` flag independently proves the primality of all listed factors with Python-FLINT and recomputes every octic value from the factors. Direct phase witnesses in the deterministic subsample cross-check the full lifted congruence by arbitrary-precision evaluation.

```sh
python3 -B abc_middle_prime_census.py generate 262144 524288 > /tmp/abc-shell.rows
sha256sum /tmp/abc-shell.rows
python3 -B abc_second_hensel_ledger.py /tmp/abc-shell.rows
python3 -B abc_second_hensel_ledger.py /tmp/abc-shell.rows --verify
```
