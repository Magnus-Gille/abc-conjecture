# Actual box means and sextic fractional moments

## Box normalization and the published tails

In the notation of companion v2, the sum of the atom degrees for one
fixed `e = d^n` is `e-1`. The admissibility conditions give `|S_d(H)|`
asymptotic to `κ_d H²` for a positive `κ_d`. At an odd prime dividing
the fixed transfer degree, the normalized layer has valuation zero.
Modulo a prime power `p^h` at a good prime, each projective root has
`φ(p^h)` unit representatives. The primitive total is
`p^(2h)-p^(2h-2)`. The ratio is precisely `1/[p^(h-1)(p+1)]`
per lifted root. The root sets are disjoint between indices, including
within one normalized layer. The Möbius map from the trace `u` to the
slope is `(2-u)/(2+u)` and hence preserves its root field degree and
splitting field. [Companion v2](../../../paper/chebyshev-companion.tex)

For fixed binary quartics the usable input is the primitive raw
large-square bound in Proposition 4.12 of *On the square-free sieve*.
It counts inputs carrying a large square even if small squares also
occur. Its estimate is `O(H^(4/3)(log H)^A)` in the box for primes
`p>H`, including either sign of the nonzero form value. Proposition 4.15
for a quintic gives exponent `(5+√113)/8+ε < 2`. The cubic already
has the elementary `O(H^(3/2))` bound from size and `O(1)` spacing per
prime `p>H`. Proposition 4.13 also states a sharper bound. Its proof
has a loose `H^4` where cubic size is `O(H^3)`, and using cubic size
matches the stated exponent calculation. Degree at most two gives
`O(H)` by the same elementary argument. A fixed subfamily of the
positive quadrant is directly contained in the primitive full box of
these estimates. The forms to which they are applied are homogeneous,
irreducible over `Q` and fixed. Constant content can be divided out.
[Helfgott, Propositions 4.12, 4.13 and 4.15](https://arxiv.org/pdf/math/0309109#page=30)

The original box mean and positive-moment arguments pass. For the
positive moment tail, writing `q=v rad(v)` is essential. For each
`v` there are `O(C^ω(v))` relevant projective classes mod `q`, and
projective spacing gives `O(1+H²/q)` per class. For each `ε>0`,
`Σ C^ω(v)/(v^ε rad(v))` converges by Euler factors
`1+O(p^(-1-ε))`. Thus the mass for `z≤W` through `z≤H^(2/3)` is
`Oε(z^(-1+ε)+z^(2+ε)/H²+H^(-γ))`. The second term is absorbed by the
first. Both the endpoint `H^(2/3)` and the large-prime error can be
weighted by the deterministic `O(H^(e-1))` bound on `W`, proving
uniform integrability for `0<s<min(2/3,γ)/(e-1)`. For negative `s`,
`W^s` is bounded and the established total-variation law suffices.
Thin-band spacing agrees after replacing `H²` by `HK`: primitive
ratios `h/a` are in an interval of length `K/H`, and their determinant
spacing is at least `m/(4H²)` in one projective class mod `m`.
The large-square tail in the containing box of height `3H` is
`O(H^(4/3)(log H)^A)`, yielding the stated strip threshold
`K >> H^(1/3)(log H)^(A+1)` for the mean.

## A fractional log moment through atom degree six

When `φ(2d^n)≤12`, every sextic atom has splitting field the real
cyclotomic field of degree six. Its group is cyclic and its action
on the six roots is regular, so precisely the identity has a fixed
root. In his later 2007 paper, Helfgott bounds the *raw* event (7.18)
in the proof of Proposition 7.7. For our primitive pairs it gives
`Oε(H²(log H)^(-17/18+ε))` for some `p>H²` with `p²` dividing the
value. Here `17/18 = 1 - 1/(3·6)`. In the primitive application a
point `(a,b)` gives its rational slope without multiplicity. Replacing
`f` by `-f` handles either sign of the fixed sextic by the same estimate.
For `H<p≤H²`, spacing gives at most a constant number of primitive
pairs per prime, so the count is `O(H²/log H)`. The two bounds and a
finite union over the atoms give the same log saving for all `p>H`.
[Helfgott 2007, Proposition 7.7 and raw event (7.18)](https://arxiv.org/pdf/math/0411369#page=38)

Consequently for any `0<r<17/18`, the actual box mean of
`(log W)^r` tends to the corresponding moment of the profinite model.
For primes between a fixed cutoff and `H`, the earlier `L¹` log tail
bound and Jensen give an `L^r` bound. Fixed-prime valuation tails are
handled the same way. All primes above `H` together cost at most
`O((log H)^r)` on the exceptional set, whose probability is
`Oε((log H)^(-17/18+ε))`. Use `(x+y)^r≤x^r+y^r` and take `ε` small.
The argument at `r=1` gives only `Oε((log H)^(1/18+ε))` for the whole
mean. The classical degree-six tail therefore leaves the full sextic
mean open in this argument. Xiao's degree-six squarefree exponent
cites the earlier Helfgott input and gives no power-saving raw tail.
[Xiao, Theorem 1.1](https://arxiv.org/pdf/1505.05587#page=3)

## Long prime windows with depth allowed to increase

These bounds have no maximum atom degree restriction. Write
`e=d^n`, `r=ω(d)` and `M=min(Z+1, 2e)`. An atom has the uniform
height estimate

\[
 |A_k(a,b)|=\prod_{\zeta\text{ primitive }k}
                  |\Omega-\zeta\bar\Omega|
           \le (2\sqrt{2H})^{\varphi(k)}.
\]

Hence for each eligible pair `(p,k)`, the number of powers `p^h`,
`h≥2`, which can divide an atom, times `log p`, is
`O(φ(k)log(2H))`. Each has `φ(k)/2` projective root classes. The
spacing main terms are dominated by the summable all-layer local
series

\[
 \sum_{p\nmid 2d}\sum_{k\mid 2d^\infty,\ k\mid p\pm1}
       \frac{\varphi(k)\log p}{p(p-1)} < \infty.
\]

For the additive error at primes `p≤Z`, use
`# {p≤Z:p≡±1 mod k} = O(Z/k+1)` and `k≤Z+1`. Summing the
additive `O(1)` per root over all eligible `p,k,h` yields

\[
 O_d\!left(\frac{Z M\log(2H)\log^{r-1}(2M)}{H^2}\right).
\]

Indeed `Σ_{k≤M,k|2d^∞} k = O_d(M log^{r-1}(2M))`: after fixing the
exponents of all but one prime, sum a geometric progression over the
remaining prime. The factor 2 has bounded exponent if it is outside
the support of `d`. The root counts and height bound apply also when
`p^h>H²`; spacing still contributes at most one point per class there.
At fixed `p,h`, all eligible atom indices divide `p-1` or `p+1` and
stabilize once `n` is large. Fixed-modulus equidistribution works
with this fixed finite set. The same additive bound and the summable
main terms allow taking off a fixed prime and valuation cutoff.

Thus if `Z(H),n(H)→∞` and the displayed error tends to zero, the
actual mean of `sum_{p≤Z} v_p(W)log p` tends to the infinite-depth
profinite mean `L_d(∞)`. In particular we may take arbitrary depth and
`Z≤H/(log H)^A` with `A>r/2`. For fixed depth the same direct proof
uses `O_{d,n}(π(Z)log(2H)/H²)` for the additive error. Chebyshev's
prime count then allows any `Z→∞` with `Z=o(H²)`. In a band of width
`K→∞` with `K≤H`, replace `H²` by `HK` in the error. The height
bound still holds with `2H` replaced by a fixed multiple of `H`.

For the unweighted law only exponent `h=2` is needed to bound the
probability that a prime exceeding a fixed truncation is present.
The analogous additive error is `O_d(Z(log(2Z))^r/H²)` since
`φ(k)≤k` and there are `O_d(log^r(2Z))` possible indices. The
prime-square local series is again uniformly summable. Fixed prime
exponents converge by CRT, high powers of these finitely many primes
have summably small geometric weights, and the varying-cutoff tail
contains all possible unseen primes in the truncated variable. Thus
the law of `W` restricted to `p≤Z` converges in total variation to the
all-layer profinite law whenever `n,Z→∞` and
`Z(log Z)^r=o(H²)`. At fixed depth the alternative `π(Z)` bound
allows `Z=o(H² log H)`. In the thin band use `HK` as above.

