# A type-class construction for an abc endpoint lower bound

Write R=rad(abc) for a positive primitive a+b=c. The following counting argument yields
```
limsup log(c/R) · loglog c / sqrt(log c) ≥ 4 sqrt(e).
```
This is an endpoint statement, not a violation for any fixed ε>0. It was derived without consulting current literature. Neither novelty nor a record is being claimed.

## Cluster estimate

For a real probability distribution μ with finite first moment, let G(μ)=E|X−X′| for two independent samples. The identity G(μ)=2∫F(x)(1−F(x))dx shows that G is concave under mixing of probability measures. If μ,ν can be coupled with mean absolute displacement ≤h then |G(μ)−G(ν)|≤2h.

Fix finitely many consecutive disjoint half-open intervals [b_j,b_j+h) of equal width h and a probability vector π of positive masses. Let ℋ(π)=−∑π_j log π_j. Denote by μ₀ the distribution assigning π_j to the j-th midpoint. Fix these data before letting y tend to infinity. Let p₁,…,p_s be all odd primes up to y, L=log y, and let A=⌊y/e⌋. Choose integers n_j with ∑n_j=s and n_j/s→π_j. Take every integer vector x of length s for which precisely n_j of the x_i/A lie in interval j. If there are N vectors, Stirling and the integer counts ≥Ah−1 per chosen interval give
```
(log N)/s ≥ log A + ℋ(π)+log h + o(1).
```
Distinct vectors give distinct odd rational numbers t_x=∏p_i^{x_i}.

Group the vectors into bins of width 1 in log t_x. There are B=O(s A log y) such bins, since the fixed support is bounded. Further group by t_x modulo 2^k in the odd units, where k is chosen to be the largest integer with 2^{k−1} B s≤N. This integer exists for large y and k log 2 ≥ log N−log B−log s. Some cell contains m≥s vectors. For uniform random vector in that cell, let μ_i be the law of coordinate x_i/A. Their pooled law has mass n_j/s in bin j regardless of the cell. By concavity,
```
s⁻¹∑G(μ_i) ≤ G(s⁻¹∑μ_i) ≤ G(μ₀)+h+o(1).
```
The last step rounds each observation to its midpoint and then uses convergence of the finite set of bin masses. Under two independent draws the mean unweighted l¹ distance is A∑G(μ_i). Removing the diagonal multiplies the mean by m/(m−1); hence some two distinct rows x,x′ have difference satisfying
```
∑ log(p_i)|x_i−x′_i| ≤ (1+o(1)) s A L (G(μ₀)+h).
```

Write their quotient in lowest terms as U/V and interchange rows if necessary so U>V. In the primitive triple (U−V,V,U) write c=U. The bin on the real logarithm ensures |log(U/V)|≤1. Therefore log c≤[1+∑log(p_i)|x_i−x′_i|]/2. At 2 the congruence gives 2^k | U−V. Thus
```
log(c/R) ≥ (k−1)log2 −∑log p_i.
```
The prime number theorem and partial summation give s~y/L and ∑log p_i/s=L−1+o(1), since ∑log(y/p_i)~s. The log-cost of reserving s rows per cell and archimedean binning is O(log y)=o(s).

## Choice of type

For a standard logistic variable with cdf F(x)=1/(1+e^(−x)), its density is F(1−F). Thus G=2∫F(1−F)=2, and its differential entropy is ∫₀¹−log(u(1−u))du=2. Truncate this smooth law on a fixed symmetric bounded interval and renormalize. On letting the truncation grow, its first moment and entropy converge to those of the original law by exponential decay. For that fixed truncation, take the equal-bin histogram with h sufficiently small. Riemann sums and midpoint rounding give ℋ(π)+log h as close to 2 and G(μ₀) as close to 2 as desired.

For every fixed error tolerance δ>0 this yields, for large y,
```
log(c/R) ≥ (2−O(δ))y/log y,
log c ≤ (1+O(δ)) y²/e.
```
The first inequality ensures c tends to infinity. As sqrt(t)/log t is eventually increasing, these bounds imply the claimed limsup after δ tends to zero. No uniformity in a varying histogram is needed.

The logistic choice is extremal for the entropy-versus-mean-distance step within smooth types. If Q(u) is a differentiable quantile, G=2∫₀¹u(1−u)Q′(u)du and h(μ)=∫₀¹log Q′(u)du. Jensen gives h(μ)≤2+log(G/2), with equality for logistic laws up to translation and scaling. This optimality concerns this particular choice of counting inequality and says nothing about the true supremum over abc triples.

For a fixed degree-D abc transfer with H=Z⁵≍c^D and rad(RTZ)≪R c^(D−1), the limsup on that positive primitive (2,3,5) family is consequently at least 4 sqrt(e/D).