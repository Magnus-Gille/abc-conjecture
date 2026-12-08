# Three exact valuations in positive primitive (2,3,5) endpoint examples

For every nonempty open interval I in (0,1) there are infinitely many primitive positive solutions R³+T²=Z⁵ with R³/Z⁵ in I, and integers k tending to infinity, such that
```
v₂₉(R) = v₁₃(T) = v₁₉(Z) = k,
log(Z⁵) ≍_I 7163^k,
Z⁵/rad(RTZ) ≫_I log(Z⁵).
```
All three moduli are fixed and 7163=29·13·19. The unpowered inputs u and v in the construction below have prime support in one fixed finite set, independent of I and k. These estimates exhibit repeated factors in each coordinate. The guaranteed logarithmic gain does not disprove rational abc, which allows every fixed positive exponent loss.

Use x=144u⁵,y=v⁵ and put
```
Q = x²+11xy−y²
H = x⁴−228x³y+494x²y²+228xy³+y⁴
K = x⁶+522x⁵y−10005x⁴y²−10005x²y⁴−522xy⁵+y⁶
R = −H,   T = K,   Z = 12uvQ.
```
The Klein identity K²−H³=1728xyQ⁵ verifies the equation. Choose P=7163, u₀=135, A=P+1=7164, and B=2P+1=14327. Use u=u₀ Aⁿ and v=Bᵐ. The value of u₀ is 19 modulo 29, 5 modulo 13 and 2 modulo 19. Also B=2A−1 and B is coprime to 135 and 6, hence u,v are coprime and v is coprime to 6. At each prime dividing 12uv exactly one of x,y is a unit, so H is a unit. In particular at 5 one has 5|u and 5∤v. At any other prime divisor of Q one has H≡3125x²y² modulo Q with x,y both units. Therefore gcd(R,Z)=1 and the three outputs are pairwise coprime.

In the coordinate t=u/v define h(t)=−H(144t⁵,1), j(t)=K(144t⁵,1), q(t)=Q(144t⁵,1). The roots h(19)=0 modulo 29, j(5)=0 modulo 13 and q(2)=0 modulo 19 are simple. The respective derivatives modulo the three primes are 2,5,15. Lift each root by Hensel's lemma to a p-adic root ρ_p. Requiring t≡ρ_p+p^k mod p^(k+1) forces valuation exactly k on the corresponding form. The denominators in t and the extra factor 12uv for Z are all units at the prime concerned.

The integer A has v_p(A−1)=1 at these odd primes, so the one element A generates the product of the principal-unit groups modulo p^(k+1). Their orders are the pairwise coprime integers p^k. Thus the three requirements on t/u₀ select a coset of the subgroup Λ_k of Z² given by AⁿB^(−m)≡1 in those three local groups. Its index is L_k=P^k. The subgroups nest, and their intersection is zero because a rational AⁿB^(−m) congruent to 1 to arbitrary depth equals 1, and A,B are multiplicatively independent. Only the kernels need to nest.

Write α=log B/log A and fix a small positive δ. In coordinates Φ_k(n,m)=(δm/L_k,(n−αm)/δ), the lattice Φ_kΛ_k has covolume one. Choose s>0 with 2Ps²<1. Infinitely many k have shortest sup-norm at least s. Otherwise choose short nonzero v_k at every sufficiently large k. In the same k-th coordinates v_{k+1} has norm at most Ps and lies in Φ_kΛ_k. Its determinant with v_k is an integer of absolute value <1, so every successive pair is collinear. Only finitely many integer points on a fixed rational line satisfy |n−αm|<sδ, because α is irrational. Nesting would then place one nonzero point in the entire intersection, a contradiction.

At each good k, Minkowski's second theorem for a square gives two independent lattice vectors of sup-norm at most 1/s. Their parallelogram implies an upper bound C=1/s on the covering radius, also for any coset. Approximate the point (2C, log(t₀/u₀)/(δ log A)) by a point of the prescribed coset in the scaled coordinates. This gives m between C L_k/δ and 3C L_k/δ, hence n,m positive comparable to L_k for large k, and |log(u/v)−log(t₀)|≤Cδ log A. Thus u/v lies in any preassigned open neighborhood of t₀.

There is an available t₀ for every I. Write w=x/y. At w=1 the value K(w,1)=−20008 is negative, and the leading term is positive. At its largest real zero w₀>1 one has Q>0 and H<0 by the identity. At the first zero w₁>w₀ of H the value K is positive. The interval (w₀,w₁) has Q,K>0, H<0. The ratio R³/Z⁵ is continuous, with endpoint values 1 and 0. Choose w and t₀=(w/144)^(1/5) so a fixed compact neighborhood of t₀ gives ratios in I and strict positivity.

On that neighborhood |HKQ|≪v⁶⁰ and Z⁵≍v⁶⁰. The support of 12uv is bounded. The three prescribed primes therefore give rad(RTZ)≪|HKQ|/P^(k−1). Finally log Z⁵≍m≍L_k proves the claim.

For a finite exact-arithmetic check take n=2838 and m=2633. Then 4/5<u/v<81/100, the three outputs are positive and satisfy the identity, and the unit residues of R/29², T/13² and Z/19² modulo 29,13,19 are 21,4,15. In particular all three valuations equal 2 in this example. The infinite subsequence follows from the lattice proof.
