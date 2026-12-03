# The untruncated transfer defect in primitive seed boxes

Research note, 2 December 2026, at HEAD cc5a89c. Use the admissible pairs
$S_d(H)$ in $[1,H]^2$, the normalized layers $E_{d,j}$ and the integer
$W=W_{d,n}$ of the companion paper. Fix $d,n$ and write $e=d^n$,
$n\ge1$. All limits refer to varying seeds. [Companion v2, §§3, 6](../../../paper/chebyshev-companion.tex)

## Result and scope

If $\varphi(2e)\le10$, then the **actual** box mean exists:
\[
  \lim_{H\to\infty}\frac1{|S_d(H)|}\sum_{(a,b)\in S_d(H)}\log W_{d,n}(a,b)
       = L_d(n)=\sum_{p\nmid 2d}\frac{R_p\log p}{p^2-1}.
\]
Here $R_p$ is the sum of $\varphi(k)/2$ over $k>2$ dividing $2e$ for
which $k\mid p-1$ or $k\mid p+1$. The hypothesis permits exactly
$e\in\{2,3,4,5,6,7,8,9,10,11,12,15\}$. In particular it includes
the first three quadratic layers and the first two cubic layers. The
positive moments described below also give convergence of all fixed
moments of $\log W$. This proves (6.22) within this range. Phase 9
provides the root counts, normalization and finite local probabilities.
The additional input is a bound for **all** primitive pairs with a
large square divisor of an individual binary form. [Phase 9 ledger](../../../STATUS.md) ·
[Helfgott, Propositions 4.12, 4.13, 4.15](https://arxiv.org/pdf/math/0309109#page=30)

Put $V_p=v_p(W)$. The limiting integer has independent prime exponents,
with
\[
  {\Pr}(V_p\ge u)=\frac{R_p}{p^u(p+1)}\quad (u\ge1,\ p\nmid2d).
\]
At primes dividing $2d$ the exponent is zero. In particular
\[
  {\Pr}(W=1)\longrightarrow \prod_{p\nmid2d}\left(1-\frac{R_p}{p(p+1)}\right).
\]
On the left the probability is taken in the finite box. The formula
for the whole limiting law actually holds through $\varphi(2e)\le12$:
a qualitative binary sextic square sieve suffices there. We give no
full mean conclusion at degree six from that qualitative input.
[Greaves, *Power-free values of binary forms*](https://doi.org/10.1093/qmath/43.1.45) ·
[Helfgott, *On the square-free sieve*, Theorem 5.2 and §4.11](https://arxiv.org/pdf/math/0309109#page=43)

For $d=2,n=3$, $R_p=1+2\mathbf1_{p\equiv\pm1\bmod8}
+4\mathbf1_{p\equiv\pm1\bmod16}$ at odd primes. Direct outward rounding
at $P=10^7$ gives the full-box density between 0.78326995055663 and
0.78327049884599. The third decimal already distinguishes it from
0.9208429375906268 on the consecutive-seed line. The box permits repeated
factors in $a-b$, and assigns one projective root weight $1/[p(p+1)]$
modulo $p^2$. The line has $a-b=-1$ and assigns an affine root weight
$1/p^2$. At $H=512$ exactly 83,512 of the 106,516 ordered admissible
pairs have $W_{2,3}=1$. The sample mean of $\log W$ is 0.51831290;
the partial limiting mean through $10^7$ is 0.55661082. The script's
mean numbers use floating point; its density enclosure uses integers
and the union bound $7/P$. [Exact census and product checker](abc_transfer_box_check.py) ·
[Previous one-parameter audit](abc_consecutive_seed_w3_audit.md)

## Large prime and high valuation estimates

The layer product consists, outside $2d$, of the atoms $A_k$ for
$k\mid2e,\ k>2$. Each is irreducible up to constant content. Indeed
its root slope is $(2-u)/(2+u)$, with $u=\zeta+\zeta^{-1}$ for
$\zeta$ of exact order $k$. The inverse is $u=2(1-\rho)/(1+\rho)$,
and $[\mathbb Q(u):\mathbb Q]=\varphi(k)/2$, equal to the full degree.
No root is at infinity in characteristic zero. All these degrees are
bounded by $\varphi(2e)/2$. For good primes $p\nmid2d$ the companion
shows that roots of distinct atoms are disjoint, none at infinity,
and each simple root lifts uniquely to every $p^h$. Fixed content can
be divided out before applying the binary-form results; for all
sufficiently large primes this has no effect. Every admissible pair
gives nonzero layers prime to $2d$, including for odd $d$. The sum of
the atom degrees is $e-1$, by summing $\varphi(k)$ over the divisors of
$2e$. Therefore $1\le W\ll_{d,n}H^{e-1}$. [Companion, (3.5)–(3.8) and (6.3)–(6.10)](../../../paper/chebyshev-companion.tex)

In one projective class modulo $m$, the determinant of any two
representatives is divisible by $m$. In each half of the box order
positive primitive points by the smaller coordinate divided by the
larger. Distinct fractions in the same class differ by at least
$m/H^2$. This gives $O(1+H^2/m)$ pairs per class. CRT applies to
simultaneous prime-power classes. For an integer modulus supported at
good primes, at most $(e-1)^{\omega(m)}$ classes occur. The admissibility
restriction can only reduce the count, and $|S_d(H)|\asymp_d H^2$.
[Projective spacing proof already used on this branch](abc_binary_power_small_prime_excess.md)

For $p\le H$ the spacing bound at $p^h$, $h\ge2$, gives a normalized
contribution to the mean from primes $p>Y$ bounded by
\[
 O_{d,n}\left(\sum_{p>Y}\frac{\log p}{p(p-1)}
     + H^{-2}\pi(H)\log(2H)\right).
\]
Indeed there are $O_{d,n}(\log(2H)/\log p)$ possible exponents on
each pair. For $p\le Y$ fixed, the same argument with $h>K$ gives
a geometric tail tending to zero with $K$. These estimates justify
discarding both truncations for primes up to the box height.

For $p>H$, a linear or quadratic atom has $p\ll H$ by size
whenever $p^2$ divides its nonzero value. There are $O(1)$ pairs per
root per such prime, hence $O(H)$ exceptional pairs. For irreducible
binary cubics and quartics use Helfgott's primitive-pair tail, and for
quintics use Proposition 4.15. For the cubic the weaker $O(H^{3/2}
(\log(2H))^A)$ is ample; we use the explicit quartic bound
$O(H^{4/3}(\log(2H))^A)$ and quintic bound
$O_\epsilon(H^{(5+\sqrt{113})/8+\epsilon})$. There are finitely many
atoms. Thus the probability of some such large square is
$O_{d,n,\gamma}(H^{-\gamma})$ with some $\gamma>0$. For $(d,n)=(2,3)$
any $\gamma<2/3$ is allowed (the degrees are 1, 2, 4). Multiplying by
the deterministic $O_{d,n}(\log(2H))$ bound for the full defect
shows that the large primes have vanishing mean. Applying (6.20)
at finite $Y,K$ and then removing the cutoffs proves the claimed mean.
For the law at maximal degree six only $o(H^2)$ exceptional pairs
are needed. The logarithmic savings for the primitive binary sextic
square sieve suffice for that statement. [Helfgott, §§4.4–4.6 and §4.11](https://arxiv.org/pdf/math/0309109#page=30)

For completeness, to get the limiting law take the finite event that
all required valuations at $p\le Y$ have specified values (each is a
finite congruence). The probability that an omitted prime divides $W$
has limit superior $O_{d,n}(\sum_{p>Y}p^{-2})$ by spacing and the
large-square estimate. The same bound holds in the limiting model.
The product law exists because the sum of the probabilities of nonzero
exponents converges. These comparisons give each integer mass and
tightness, hence convergence in total variation on the positive integers.

## Positive moments

Let $\gamma$ be any power saving valid above for primes $p>H$. For every
fixed real $s<\min(2/3,\gamma)/(e-1)$ one has
\[
 \lim_{H\to\infty}\mathbb E_{S_d(H)} W^s
  =\prod_{p\nmid2d}
   \left(1+\frac{R_p(p^s-1)}{(p+1)(p-p^s)}\right).
\]
For $(d,n)=(2,3)$ this includes all $s<2/21$. The product on the
right converges on a larger range $s<1$. The smaller stated range is
where we have proved convergence of the actual box moments.
This distinction matters even when all integer masses converge.

Here are details of the uniform tail needed for this step. If
$2\le z\le H^{2/3}$ and $W\ge z$, either a prime $p>z$ divides $W$,
or multiplying the prime factors of $W$ one at a time gives a divisor
$v\mid W$ with $z\le v\le z^2$. In the second case
$v\operatorname{rad}(v)\mid\prod_{j<n}E_{d,j}$. In the first case,
spacing up to $H$ and the large-prime input give probability
$O(1/z+1/H+H^{-\gamma})$. In the second case spacing and the CRT bound
the probability by
\[
 \ll\sum_{z\le v\le z^2} C^{\omega(v)}
              \left(\frac1{v\operatorname{rad}(v)}+\frac1{H^2}\right)
 \ll_\epsilon z^{-1+\epsilon}+\frac{z^{2+\epsilon}}{H^2}.
\]
Indeed the Euler product for
$\sum_v C^{\omega(v)}/(v^\epsilon\operatorname{rad}(v))$ converges
for each $\epsilon>0$, and $C^{\omega(v)}\ll_\epsilon v^\epsilon$.
Constants can depend on fixed $d,n$. Since $z^3\le H^2$, the second
term is absorbed by the first. Integrate the resulting tail with
weight $sz^{s-1}$ up to $H^{2/3}$, for $s>0$. Above $H^{2/3}$ bound
$W^s$ by $O(H^{s(e-1)})$ and use the tail estimate at $z=H^{2/3}$.
With strict inequality in the bound on $s$, choose $\epsilon$ small:
this proves uniform integrability. Finite congruence laws and summing
the geometric series at each prime give the product. Negative $s$ are
bounded directly. A small positive moment dominates every fixed power
of $\log W$. The divisor-extraction and spacing ingredients already
appear in a different family on this branch. [Earlier small-prime estimate](abc_binary_power_small_prime_excess.md)

## Shrinking toward the consecutive-seed line

There is a range in which the full-box law persists as the relative
width of the sample tends to zero. Order the quadratic seeds by
$H<a\le2H,\ b=a+h,\ 1\le h\le K$, retaining opposite parity and
primitivity. For each fixed $\eta>0$ with $H^{1/3+\eta}\le K\le H$,
both the limiting law and the mean of $\log W_{2,3}$ are those of
the full box above.

Indeed at fixed moduli the rectangle in $(a,h)$ equidistributes since
both sides go to infinity. To impose primitivity, exclude primes up to
a fixed threshold then use $(a,h)=1$: for $\ell>T$ dividing both
coordinates necessarily $\ell\le K$, and
$\sum_{T<\ell\le K}(H/\ell+1)(K/\ell+1)=O(HK/T+H\log(2K)+K)$,
even summing over integers. This proves positive normalization
$\asymp HK$ and the same finite local probabilities by CRT. In any
projective class the fractions $h/a$ belong to an interval of length
$K/H$ and have spacing at least $m/(4H^2)$, giving
$O(1+HK/m)$ pairs. The small-prime mean estimate through $3H$ now
has an additive $O(1/K)$ error. For larger primes use the primitive
full-square-box quartic estimate at height $3H$, with all these pairs
lying inside the box. Its contribution to the mean is
$O(H^{1/3}(\log(2H))^{A+1}/K)=o(1)$. The linear and quadratic forms
contribute $O(\log(2H)/K)$ or less above $3H$. This proves both
claims. It gives no uniform statement down to bounded $K$.

To reproduce the numerical check run
`python3 -B notes/codex/research/abc_transfer_box_check.py --height 512 --prime-limit 10000000`
from the repository root.
