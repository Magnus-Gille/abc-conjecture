# The size of the elementary smooth-number pigeonhole bound

Let H grow, X=log H, and let S range over all finite sets of odd primes. Write P(S)=∏_{p∈S}p and Ψ_S(H) for the number of positive S-smooth integers at most H, including 1. Then
```
log max_S Ψ_S(H)/P(S) = (4+o(1)) sqrt(X)/log X.
```
Here the logarithm applies to the entire maximum of the quotients. Both estimates follow from the prime number theorem. This describes the number of residue classes one can fill relative to the cost of the fixed prime support. Especially strong coincidences between individual smooth integers are outside the scope of the upper bound.

**Upper bound.** For σ=2/(sqrt(X) log X), the elementary Dirichlet-series bound gives
```
log(Ψ_S(H)/P(S)) ≤ σX + ∑_p max(0, −log(p(1−p^(−σ)))).
```
Terms can occur only for p log p≤2/σ, since positivity implies σ log p≤log 2 and 1−exp(−t)≥t/2 there. In this range replacing 1−p^(−σ) by σ log p changes the sum of the positive parts by O(σ∑log p)=o(1), using θ(t)=O(t) and the cutoff O(1/(σ log(1/σ))). Set y=sqrt(X), so y log y=1/σ. The new sum is exactly the sum over p≤y of log(y/p)+log(log y/log p), if all primes are allowed. Allowing 2 for this upper bound is harmless. The prime number theorem and partial summation give
```
∑_{p≤y} log(y/p) = ∫₂ʸ π(t)dt/t ~ y/log y,
∑_{p≤y} log(log y/log p) = ∫₂ʸ π(t)dt/(t log t) = O(y/(log y)²).
```
Together σX and y/log y give (4+o(1))sqrt(X)/log X.

**Lower bound.** Choose S to be the odd primes at most y=sqrt(X), and write s=|S|. Nonnegative exponent vectors with weighted sum ∑e_p log p≤X parametrize exactly the integers counted by Ψ_S. Taking coordinatewise floors of the entire real simplex shows its volume X^s/(s!∏log p) is a lower bound for this number of lattice points. By Stirling, log(s!)/s=log s−1+o(1). The prime number theorem gives log s=log y−loglog y+o(1), the average of loglog p is loglog y+o(1), and the average of log p is log y−1+o(1) by the first integral above. Thus
```
log(Ψ_S(H)/P(S)) ≥ (2+o(1))s = (4+o(1)) sqrt(X)/log X.
```

**Application.** Choose the largest power-of-two collision modulus as in the elementary proof in the transfer note. Among Ψ_S(H) odd integers, two different U>V collide modulo 2^h with 2^h≥Ψ_S(H). After dividing (U−V,V,U) by their common gcd, c=U/g≤H and c/rad(abc)≥Ψ_S(H)/(2P(S)). The ratios tend to infinity. By eventual monotonicity of sqrt(X)/log X this yields infinitely many primitive abc triples with
```
log(c/rad(abc)) ≥ (4−o(1)) sqrt(log c)/loglog c.
```
This reproduces the scale and coefficient of the classical Stewart–Tijdeman construction (*On the Oesterlé–Masser conjecture*, 1986). No priority is asserted for the optimization. In any fixed proved degree-D transfer with M=Z⁵ comparable to cᴰ and N=rad(RTZ) ≪ rad(abc)c^(D−1), the same inputs give infinitely many positive primitive pure triples with
```
log(M/N) ≥ (4/sqrt(D)−o(1)) sqrt(log M)/loglog M.
```
The required counterexample criterion would instead be log(M/N)≥δ log M for some fixed δ>0 on an infinite sequence. The sharp upper bound above controls only the count-based guarantee relative to the chosen search cutoff H, and does not bound the quality of an individual triple.