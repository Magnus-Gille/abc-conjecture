# How often the auxiliary-root rational arcs can reject a first pair

3 December 2026. The [auxiliary-root argument](abc_central_tangent_rational_arcs.md) gives a necessary condition on a true central square. We measured its ability to distinguish the 41,061 verified false first pairs in the seven archived seed shells and counted exactly how many of the alternative high digits the flat test could have rejected at each *same* first root.

**No false pair was excluded by the necessary curved condition**, even after searching every permitted denominator. Under the uniform-high-digit comparison at those same roots, the expected number excluded lies between **0.2611888562 and 0.2626644716**. Both endpoints are outward rounded bounds. The first roots, prime bands, seed parities and denominator cutoffs in the comparison are identical to the data. A general counting bound below also shows why the previously proved power-saving regimes for wider rational arcs have very little null exposure.

## Actual data and finite model

At each $p\mid h(c)$ let $y=c^4/[8(c^2-2)]\bmod p^2$ in $[0,p^2)$ and $z=y\bmod p$. The denominator is a unit at every odd first root. Put $D=c^2-1$ and let $B$ be the greatest integer strictly below $\sqrt2p/\sqrt D$. The previous necessary condition excludes any primitive witness $a/b$ with $1\le b\le B$ and
$$
 2w^2<2p^2+b^2D,\qquad w=by-ap^2.
$$
It applies to true non-Pell seeds, and the previous work separately handles the Pell progression. In this experiment we simply count violations on all false first pairs. We also count the wider flat tests $|w|<Hp$. At $H>1$ membership in a flat arc is a diagnostic; the curved condition does not give a pointwise rejection at this larger width.

| Flat width $H$ | Actual pairs in an arc | Expected number, conditional on the observed first roots |
|---:|---:|---:|
| 1 | 0 | 0.2281983199 |
| 4 | 2 | 0.9127847386 |
| 16 | 8 | 3.6511385840 |
| 64 | 17 | 14.6045486091 |
| 256 | 57 | 58.4182068196 |

The two width-four examples are $(c,p,b)=(735115,687492199903,109706)$ and $(1472335,2063107126433,185563)$. Their circular distances $|w|/p$ are about 3.21996 and 1.77080 respectively. The second is the smallest flat distance in the whole sample. The expected width-one count needs no independence across pairs. Under an additional independent-row assumption the probability of seeing zero is 0.79596403. The widths in the table are nested, so their counts are dependent.

The null changes $y$ to $z+kp$, $0\le k<p$, keeping the actual $c,p,z,B$ fixed. Its marginal has a concrete arithmetic calibration. The derivative of the rational function is $c^3(c^2-4)/[4(c^2-2)^2]$, a unit at every odd first root since $h(0)$ and $h(\pm2)$ have no odd prime factors and $c^2=2\bmod p$ is also impossible. The $p$ odd translates $c+2ps$ therefore induce all $p$ high auxiliary digits exactly once. Their heights differ from the original central seed. In the model the original $c$ is held fixed in $B$ and in the curved threshold. The replay verifies the identity $(2y^2-c^2+1)/p\equiv [h(c)/p]/[32(c^2-2)^2]\bmod p$. The [Lean algebra file](CentralTranslationCarry.lean) checks the cleared residual identity and supplies an integral Bézout identity of value 256 for $h(c)$ and $c(c^2-4)(c^2-2)$. Sampled positive controls use actual translates chosen to put $y$ in an arc with denominator one.

## Exact high-digit population of the flat tests

The measured windows satisfy $2HB<p$, so the denominator intervals for *reduced* rationals are disjoint on the circle. Their center separation is at least $1/(bb')$, larger than the sum $H/(bp)+H/(b'p)$ of their radii. For a fixed $b$, a high digit lands in one arc if and only if there is an integer $w\equiv bz\bmod p$ with $|w|<Hp$ and $\gcd(w,b)=1$. This gcd equals $\gcd(a,b)$ since $p\nmid b$. Each such $w$ determines exactly one high digit modulo $p$ by division by $b$ modulo $p^2$. Thus the population for the entire union is exactly
$$
 C(B,L;p,z)=\sum_{b\le B}\#\{w:\ |w|\le L,\ w\equiv bz\bmod p,\ (w,b)=1\},
 \qquad L=Hp-1 .
$$
For the actual lookup a reduced width-$H$ witness satisfies $|y/p^2-a/b|<1/(2b^2)$ and hence is a regular continued-fraction convergent. A qualifying nonreduced witness divides down to a qualifying primitive one, for flat as well as curved thresholds. This avoids scanning all 39,612,493,480 possible denominators across the data.

For the conditional populations use Möbius inversion with $b=dv$ and $w=du$. For each $d$ the constraints are $v\le B/d$, $u\equiv vz\bmod p$, and $|u|\le L/d$. Small $d$ yield counts of multiples of $z$ in a modular interval, evaluated exactly by Euclidean floor sums. For $d>T\ge L/p$ we have $|u|<p$; given $v$ only the two signed representatives of $vz\bmod p$ need consideration. Their contributions over $T<d\le\min(B/v,L/|u|)$ are two differences of the precomputed Mertens function. This costs $O(T\log p+B/T)$ arithmetic operations per pair and test, after a sieve of size $\max B$.

For the curved thresholds divide $[1,B]$ into 64 contiguous bins and use the smallest and largest radii in that bin as flat lower and upper thresholds. Differences of cumulative counts of the form $C(b,L;p,z)$ count a bin exactly for a constant radius. Over all rows the resulting rigorous population expectation bracket has endpoints $261188856250795875/10^{18}$ and $262664471596927490/10^{18}$ after integer-directed rounding. The five flat expectations each have rounding-interval width at most $41061/10^{18}$. Direct enumeration of **every** high digit agreed in 425 small flat cases, and 256 independently brute-forced curved checks fell inside the computed brackets.

## Why the power-saving ranges have negligible null exposure

For any given $b$, the interval $|w|\le Hp$ contains at most $2H+1$ integers in the prescribed residue class modulo $p$ for integer $H$. Thus a given first pair's fraction of uniform high digits in the full union is at most $(2H+1)B/p$, even without disjointness. For $B\ll p/c$ and $H=1$ the corresponding full expectation is $O(1)$ over $N=O(X)$ central first pairs. For the curved threshold with $B<\sqrt2p/\sqrt D$, there are at most three available $w$ per denominator since $|w|<\sqrt2p$. This allows almost every high digit to pass every auxiliary exclusion at each individual first root.

The prior *counting* estimate for true squares lying inside the width-$H$ arcs is $O(B(B+H)H^2 X^\epsilon)$ for $B\le X$. Its polynomial cost is at least $(BH)^2$. Whenever that estimate proves a fixed power saving through $B(B+H)H^2\le X^{1-\eta}$, one must have $BH\le X^{1/2-\eta/2}$. Over $O(X)$ actual first pairs at $p\asymp X^2$ the conditional uniform-digit expectation of the **entire union** is then $O(X^{-1/2-\eta/2})$. This is an upper bound on the model exposure of those regimes, not a probabilistic hypothesis about where true squares occur. The older upper bound remains valid for the restricted hit set. The result here quantifies the extra concentration of the actual arithmetic digit that a density argument through those arcs would need.

## Reproduction

Run in the research-note directory. The binary consumes one integer row per first pair and prints exact flat populations or a pair of enclosing curved populations. The Python check reads the certified input ledgers and recomputes all actual convergents from scratch.

```sh
python3 -B abc_central_arc_power.py --emit > /tmp/abc-arc-input
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_central_arc_exposure.cc -o /tmp/abc-arc-exposure
/tmp/abc-arc-exposure check
/tmp/abc-arc-exposure < /tmp/abc-arc-input > /tmp/abc-arc-flat
/tmp/abc-arc-exposure curved 64 < /tmp/abc-arc-input > /tmp/abc-arc-curved
python3 -B abc_central_arc_power.py --flat /tmp/abc-arc-flat --curved /tmp/abc-arc-curved
```

[Exact input and actual checks](abc_central_arc_power.py) · [Integer population counter](abc_central_arc_exposure.cc) · [Original rational-arc theorem](abc_central_tangent_rational_arcs.md) · [Source of the 41,061 pairs](abc_central_trace_fingerprint.md)
