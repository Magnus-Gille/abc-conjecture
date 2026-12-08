# Transferring rational abc to positive primitive (2,3,5) triples

Let a,b,c be positive coprime integers with a+b=c. Write rad for the product of distinct prime divisors. An abc estimate for every positive primitive R³+T²=Z⁵ and every fixed positive exponent loss implies the usual rational abc estimate. Here is one elementary specialization. The choice of degree favors a simple check of primitivity.

## The triangle map

For coprime integer coordinates U,V set A=U⁴+45V⁴, B=U⁴−45V⁴, s=UV, W=2sB. Define
```
Z = A³ + 66s²B² − 1620As⁴
H = Z − 64W²
G = A² + 540s⁴
R = HG
T = W(3H²+4HZ+8Z²).
```
The degrees of R,T,Z are 20,30,12. The two polynomial identities
```
64G³ = 9H²+15HZ+40Z²
64Z⁵ = H³(9H²+15HZ+40Z²) + (Z−H)(3H²+4HZ+8Z²)²
```
give R³+T²=Z⁵. The first follows by substituting B²=A²−180s⁴, the second by expanding in H,Z. In characteristic zero and in characteristic greater than 5, Z=T=0 would imply W=0 by substituting H=−64W². At s=0 one has Z=A³≠0. At B=0 one has A²=180s⁴ and Z=−1440As⁴≠0. The identity then rules out any pair of common zeros.

So f=T²/Z⁵ has degree 60. Riemann–Hurwitz forces at least 62 distinct geometric points over 0,1,∞. The degrees of T,R,Z show there are at most 62. Consequently all three forms have simple roots and the map branches only over those three values.

## A specialization of degree 8640

Put t=min(a,b)/c, and in order take
```
v = t⁴
y = 4v(1−v)
w = (1+y)²/(4y)
U/V = ψ(w) = (243/20) w⁵(w⁴−1)
```
with U,V positive in lowest terms. For 0<t≤1/2, y≤1/4 and w≥25/16, hence U/V>100. At x=U/V>100 the identity H=A³−190s²B²−1620As⁴ gives H/A³≥1−190/x²−1620/x⁴>0. Also W>0, and the formulas give R,T,Z>0.

At each p=2,3,5, integral t makes y divisible by p (a unit t at 3 or 5 has t⁴≡1). Then w has negative valuation. At a pole of t, v_p(y)=v_p(4)+8v_p(t)<0 and w again has negative valuation. In both cases v_p(ψ(w))=v_p(243/20)+9v_p(w)<0. Thus p|V, p∤U, and Z≡U¹² modulo p. Together with the good-characteristic calculation this proves primitivity.

All the cubic and higher branching in this composition is accounted for by the three target values. More precisely w↦ψ(w) has critical points 0,∞ and w⁴=5/9. At the last ones ψ=−3w, hence ψ⁴=45. All those critical values lie at T=0 for the base map, as do ψ(0),ψ(1),ψ(∞). Each earlier map is branched only over 0,1,∞ and sends all three marks into that set. The composite has degree D=4·2·2·9·60=8640 and takes all three marks to f=0.

For a fixed degree-D rational map the output height is comparable to cᴰ. This follows by homogeneous coprime forms, compactness on the real unit sphere, and their resultant bounding the gcd at primitive integer inputs. Here the height is exactly Z⁵. The reduced union of the three fibers has degree D+2 by Riemann–Hurwitz, includes the three linear source marks, and its other factors therefore have combined degree D−1. Outside a fixed finite set every prime in rad(RTZ) divides the specialized reduced union. Bounding the other factors by their size gives
```
Z⁵ ≍ cᴰ,       rad(RTZ) ≪ rad(abc)c^(D−1).
```
If the restricted inequality holds with exponent 1+η, these bounds give c^[1−(D−1)η] ≪ rad(abc)^(1+η). For any ε>0 choose η=ε/[D+(D−1)ε]. This proves the implication. The converse is immediate by applying abc to the three powered terms.

## Many primes forced into the square root term

For each fixed integer m≥1 there is an abc-equivalent subfamily in which, for sufficiently large Z,
```
rad(T) ≫_m [log Z / (loglog Z)³]^(3m)
# {distinct output triples with rad(T)≤X} ≪_m X^(1/m) (log(2X))^C
```
for some absolute constant C. The subfamily and degree may depend on m.

Before the above transfer, mark −1,…,−3(m−1) in addition to 0,1,∞. For m=1 omit this step. First send t to 1/(1−t), putting the additional marks inside (0,1). For an unmarked image q=i/(i+j) with i,j positive, postcompose with
```
z ↦ zⁱ(1−z)ʲ/[qⁱ(1−q)ʲ].
```
This map sends q to 1, has critical values only at 0,1,∞, maps the old marks into these three values, and maps the closed real unit interval into itself. Repeat until all marks are accounted for. Apart from finitely many source parameters with image at a cusp, permute 0,1,∞ to put the resulting rational into (0,1/2], then use the positive transfer. These finitely many orientations retain the degree and the radical transfer. Outside finitely many primes, every added or original marked prime divides the single output root T by good reduction.

Write L_j=a+jc for 1≤j≤3(m−1), using the oriented source coordinate a/c with 0<a≤c/2. The original group a,b,c and the groups of three consecutive L_j have disjoint prime support outside a fixed finite set since gcd(L_i,L_j) divides |i−j| and gcd(a,c)=1. Each adjacent triple gives L_j+L_{j+2}=2L_{j+1}, with a common gcd of at most 2. Its height is comparable to c. Stewart and Yu's unconditional bound log c ≪ N^(1/3)(log(2N))³ implies each such group has radical ≫_m [log c/(loglog c)³]³. It applies also to the original group. Multiply and use height comparison to get the stated lower bound.

If rad(T)≤X, then some group radical n is ≪_m X^(1/m). At fixed n an S-unit equation x+y=1, with S the primes dividing 2n, gives at most C₀^(1+ω(n)) possible source parameters by the uniform unit-equation theorem. For the adjacent groups x=(t+j)/(2(t+j+1)) determines t. For the original group take x=t. Summing the bound using the divisor function and the finite number of orientations proves the count.

The estimates rely on C. L. Stewart and Kunrui Yu, *On the abc conjecture, II*, and on F. Beukers and H. P. Schlickewei, *The equation x+y=1 in finitely generated groups*. This deduction does not establish a fixed positive power of Z for the radical, or resolve abc.

## A quantitative failure at the endpoint

The transfer above preserves large failures of the exponent-one inequality. Indeed if M=Z⁵ and N=rad(RTZ), then M/N ≫ c/rad(abc). Here is a self-contained smooth-number pigeonhole construction of infinitely many examples with
```
M/N ≥ exp(κ sqrt(log M)/loglog M)
```
for some absolute κ>0. The construction at the input is of the classical type used for lower bounds in the abc problem. This is far smaller than M to any fixed positive exponent.

Take the first s odd primes, with largest p_s, and let L=2p_s. Use the L^s distinct odd integers ∏p_i^{e_i} with 0≤e_i<L. Choose an integer h such that 2^{h−1}<L^s≤2^h. There are 2^{h−1} odd classes modulo 2^h, so two different products U>V coincide. With g=gcd(U,V), the triple ((U−V)/g,V/g,U/g) is positive and primitive, and 2^h divides its first coordinate because g is odd. Its radical is at most 2c·∏p_i/2^h for c=U/g. Consequently c/rad(abc)≥L^s/(2∏p_i)≥2^{s−1}. Also log c≤L s log p_s≪s²(log(2s))² by the elementary Chebyshev bound p_s≪s log(2s). The ratios force c→∞; the height bound gives s≫sqrt(log c)/loglog c by monotonicity. The claimed estimate on the pure outputs follows since log M=D log c+O(1) for fixed D. This establishes infinitely many distinct outputs. A fixed positive exponent loss would require a gain of order log M in the logarithm of M/N.
