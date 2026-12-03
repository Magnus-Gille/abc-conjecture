# Isolated prime squares of size comparable to the square of the input

Research session, 3 December 2026, approximately 18:29–19:29 Stockholm time (17:29–18:29 UTC). Two exploratory agents, two verification agents and a literature agent investigated the same central obstruction. The checkout is Magnus-Gille/abc-conjecture, with HEAD and live origin/codex/abc-research at cc5a89c3caaa79d634b7097625a6764c3d2f25e2. Public main is 2e3c38af48d25046bf8345ba68e968b8df77b313; the research baseline is 30 commits ahead and zero behind. The preceding session had already shown that almost all central incidences form disjoint input–prime pairs. The issue here is whether the number of such pairs itself is small. [Previous matching estimate](abc_octic_middle_matching.md)

For odd $X<c\le2X$ put $h(c)=c^8-32c^6+160c^4-256c^2+128$. We restrict to $aX^2\le p\le bX^2$ for fixed positive $a,b$ and ask when $p^2\mid h(c)$. Every headline below counts or constrains this one-parameter family. The local fourth-layer prediction $0.910841532080945\ldots$ is still open as a natural density. The results are new working arguments for review, with no assertion of publication priority.

## What a large population of isolated squares would have to look like

1. **The ratios must spread out.** Uniformly in one real number $\alpha$ in a fixed positive compact interval, the number of incidences satisfying $|c^2-\alpha p|\le C$, for any fixed $C$, is $O_\epsilon(X^{1/3+\epsilon})$. The center can change with $X$. At width $CX^{1/2}$ the corresponding exponent is approximately $0.550511$, and every width $CX^{1-\delta}$ with fixed $0<\delta<1$ gives a power saving. The proof combines an integer determinant with a real change of basis used solely to bound its absolute value. Two agents examined the local divisibility and the adaptive counting step independently. This is a new application of the source proof, outside its formal endpoint. [Uniform real-center calculation, proof and exact parameter checks](abc_middle_quadratic_charts.md) · [Underlying determinant argument, §3](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/03-affine-counting.tex)
2. **Consequently, a shell with $\gg X$ incidences must occupy $\gg_\epsilon X^{2/3-\epsilon}$ distinct ratio bins of width $X^{-2}$.** Indeed one bin for $c^2/p$ places all its incidences in a strip of fixed width since $p\le bX^2$. Any prescribed compact ratio set of upper box dimension below $1/3$ supplies $o(X)$ incidences. This last assertion is about a set containing the actual ratios (or a band of width $O(X^{-2})$ about that set). At the finer resolution $X^{-9/4}$, the same method gives $O_\epsilon(X^{1/4+\epsilon})$ per bin and hence forces $\gg_\epsilon X^{3/4-\epsilon}$ occupied bins. The full interval has room for many more bins.
3. **Fixed rational slopes admit a stronger estimate.** For rational slopes and bounded error, elementary resultant divisibility already excludes sufficiently large primes even at the first power. The larger windows are the stronger assertion here. For fixed positive integers $A,B$, at most $O_\epsilon(X^\epsilon)$ inputs have $|Bp-Ac^2|\le C X$. More generally a window $CX^{1+\delta}$ has $O_\epsilon(X^{2\sqrt\delta+\epsilon})$ hits for $0\le\delta<1/4$. For each fixed real algebraic $\lambda$, all sufficiently large hits satisfy $|Bp-Ac^2-\lambda c|\ge c\exp(-C'\sqrt{\log c\,\log\log c})$. The last bound is effective in principle and does not use the external counting theorem. For the raw cofactor $m=h(c)/p^2$, the same pointwise gap separates $q^2m$ from squares for every fixed positive integer $q$. There is also a power saving for gap width $qX^{8/7}$, and for the union of gap widths $qX$ over $q\le X^{2/21}$. The geometry, size bounds and integer elimination were checked independently within the group. [Rational slope estimates](abc_middle_quadratic_charts.md) · [Effective exclusion](abc_middle_effective_linear_gap.md) · [Cofactor proof](abc_middle_cofactor_square_gap.md)
4. **There is a largely elementary result for moving rational approximations.** Put $e=ac^2-bp$ with coprime positive $a,b$. The number of incidences having $a,|e|\le H$ is $\ll_\epsilon H^{1+\epsilon}(1+H^4/X^2)^{3/2}$ for $H\ll X$. Thus all such approximations at height $H\le X^{4/7-\delta}$ cost $o(X)$. The proof counts lines in a cofactor lattice and excludes common polynomial factors on every line using the opposite signs of the extrema of a real quartic. It complements fixed-slope results and does not require the mixed determinant. Generic rational approximation at this height only guarantees $|e|$ of order $p/H$, which is too large. [Proof, exact lattice checks, and recent literature](abc_middle_small_roots_literature.md)

An additional independent quadratic-field approach gives an effective repulsion from certain fixed irrational slopes and constraints on square representations of a discriminant form attached to a hit. It distinguishes the projective height of a second root from restrictions which are automatic for the root the seed already supplied. [Cyclotomic and quadratic-slope geometry](abc_middle_cyclotomic_geometry.md)

## Finite tests, including a known cofactor

The two new complete prime intervals $[2^{36},2^{37})$ and $[2^{37},2^{38})$ contain 339,013,256 and 659,974,717 primes in the two eligible residue classes. For the 131,072 odd inputs $2^{18}<c\le2^{19}$ the exact number of central incidences in their union is zero. The uniform-root model predicts only $5.61\cdot10^{-8}$ incidences in that rectangle, so the zero carries very little weight about an infinite density. The complete factorization lists contain 7,113 primes dividing a value once in these two intervals. Across the full factor tables there are 452,174 input–prime entries and 1,420 repeated-prime entries, the largest repeated prime being 46,273. Thus for this finite input shell all larger prime squares are excluded without a prime cutoff. The broader search $c\le256p$ gave eleven real square-divisor witnesses, all with $c>38p$. They validate the distinction between the diagnostic region and $p$ of order $c^2$. [Enumeration, larger-prime input samples and reproduction instructions](abc_middle_prime_census.md)

At the first power, the two halves gave 3,585 and 3,528 incidences. All 7,113 primes were distinct and they hit 6,934 different seeds. For scale, the eight local roots and the two eligible classes among sixteen odd classes give the leading smooth model $2^{17}\log(38/36)=7086.70$ for the whole rectangle (replace the reciprocal-prime sum by its prime-number-theorem integral). This is a coarse benchmark. It explains how a rectangle large enough to see thousands of prime divisors can still be far too small to test rare lifts to prime squares.

Combining the two new prime intervals with the earlier scans gives an exact finite-range record. For every odd $c\ge3$ and every prime $p<2^{38}$ with $p^2\mid h(c)$ one has $p/c\le31/109$, attained at $(c,p)=(109,31)$. The previous bound on $p/t$, $t=(c-1)/2$, left a narrow gap in the implication for $p/c$. The additional scan of that gap at $2^{32}\le p<2^{36}$ tested 43,087,319 possible first-power representatives and found none passing the second-power test. [Gap check and reproduction command](abc_middle_prime_census.md)

The complete compressed factor table is included so the recorded counts can be audited without repeating the factorizations. Its SHA-256 is `e15d2060d6938d75f8fc139df26c6ad53391d749a8398b276787964ff25d1733`. The profiler in the enumeration note accepts this gzip file directly. [All 131,072 factor rows, gzip](abc_middle_prime_shell_18.rows.gz)

Using the actual first digits, the predicted number of surviving lifts is $5.63\cdot10^{-8}$ under a uniform second digit. The smallest observed nonnegative digit as a fraction of its prime was $3552368/168979978081$, at $c=497257$. Nine of the 7,113 digit fractions lay below $1/1000$, and 77 below $1/100$. This checks the lift arithmetic on the full rectangle. The asymptotic estimate requires control all the way down to the single digit zero. The following independent standard-library replay verifies the first-power counts and those two thresholds.

```python
import gzip
from fractions import Fraction
from pathlib import Path

digits = []
rows = Path("abc_middle_prime_shell_18.rows.gz")
with gzip.open(rows, "rt") as source:
    for row in source:
        seed, *factors = row.split()
        c = int(seed)
        y = c*c
        h = (((y-32)*y+160)*y-256)*y+128
        derivative = 8*c*(((y-24)*y+80)*y-64)
        for factor in factors:
            p, exponent = map(int, factor.split(":"))
            if 2**36 <= p < 2**38:
                assert exponent == 1 and h % p == 0
                k = -(h//p)*pow(derivative, -1, p) % p
                assert (h//p + k*derivative) % p == 0
                digits.append((Fraction(k, p), c))
assert len(digits) == 7113
assert min(digits) == (Fraction(3552368, 168979978081), 497257)
assert [sum(d < Fraction(1, n) for d, c in digits) for n in (1000, 100)] == [9, 77]
```

For a concrete first-stage hit, $c=466003$ and $p=144772455071$ satisfy $3p-2c^2=-226805$, so this prime lies inside a linear-width rational strip. Exact division gives $p\mid h(c)$ and $h(c)/p\equiv17498720751\bmod p$. The lifted root is $c+28913323692p\bmod p^2$; the input itself fails the square condition. For the unit slope across the two complete prime intervals the nearest first-power candidate was $(411915,169673430337)$, with $p-c^2=-536888$. These finite calculations used every factor row in the shell.

An independent prime-count audit used Legendre's recursion for the sixteen odd residue classes on the distinct quotient blocks $\lfloor N/i\rfloor$. For each small prime it deletes precisely the numbers whose least prime factor is that prime. It does not construct Hensel roots. The inclusive counts $(\pi_1,\pi_{31})$ modulo 32 at $2^{36}-1,2^{37}-1,2^{38}-1$ were $(179647218,179652304)$, $(349155200,349157578)$ and $(679140493,679147002)$. The differences match all four group counts of the independent root scanner exactly. [Quotient-block counter](abc_middle_split_prime_count.cc)

For a **specified** cofactor $m$, a Farey-fraction search reconstructs every pair in the shell with $h(c)=m y^2$ and $P\le y\le2P$, including composite $y$. It tests at most $2+3840P/X^2$ candidate fractions independent of $m$ and the number of seeds in the shell. This makes an externally supplied cofactor list testable without factoring $h(c)$. At $X=10^{40}$ it certified a complete empty shell for $m=X^4+1$, $P=X^2$, using 3,840 candidates. [Proof and exact program](abc_middle_cofactor_farey.md)

## What would decide the unrestricted question

The outstanding count is still the first occurrence of a small root of $h$ modulo $p^2$. A real center chosen separately for each incidence can fit every pair perfectly. Uniform estimates for one center allow for a large population spread over many centers. An analytic route is to control the average of the second Hensel digits at root-selected residues for primes of order $X^2$. The new audit gives a positive trigonometric-kernel criterion and shows why cancellation in too short a frequency range is insufficient. Another sufficient input would be a sharp bound for the radical of the least common multiple of the octic values; the published lower bounds give much smaller constants than the conjectured one. Recent papers on square moduli and Fermat quotients do not estimate the required root-selected average. [First-occurrence criterion](abc_middle_first_occurrence_audit.md) · [Source checks including 2026 papers and the radical comparison](abc_middle_small_roots_literature.md)

A concrete target for the next attempt is the following estimate in one central prime interval. Let $P\asymp X^2$, $H=\lfloor P/X\rfloor$, and let $A_m$ sum $\exp(2\pi i mR/p^2)$ over $P<p\le2P$ and all roots $R$ of $h$ modulo $p^2$. Proving an upper bound $o(P)$ for $\operatorname{Re}\sum_{1\le m<H}(1-m/H)A_m$ would give $o(X)$ incidences there. The zero-frequency term already costs only $O(X/\log P)$ after normalization. This target tests an average over all slopes, where the outstanding difficulty lies. [Proof and limits of the criterion](abc_middle_first_occurrence_audit.md)

The local Lean file proves the exact integral-coordinate identities used in the cofactor proof, including arbitrary composite bases. It contains no assumption on a hypothetical prime distribution. The full determinant, Hilbert-function, curve and asymptotic arguments were checked by hand and remain open to external review. [Lean 4.32.2 proof](MiddleSquareCofactor.lean) · [Symbolic identity and exponent verifier](abc_middle_cofactor_gap_check.py) · [Explicit finite cofactor certificate](abc_middle_cofactor_explicit.py)
