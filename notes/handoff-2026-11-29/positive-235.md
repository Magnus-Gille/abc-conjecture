# The endpoint for positive primitive (2,3,5) triples

Write rad(n) for the product of distinct primes dividing a positive integer n. There are positive pairwise coprime solutions of R³+T²=Z⁵ for which Z⁵/rad(RTZ) is arbitrarily large, even with T²/Z⁵ in a fixed compact subinterval of (0,1). The exponent here is exactly one. The construction does not give a fixed positive exponent in the abc sense. This is an application of the classical Klein icosahedral identity and carries no claim of priority.

## A direct parametrization

Write u=5^n and v=7^m, with n,m positive, x=144u⁵ and y=v⁵. Define
```
Q = x² + 11xy − y²
H = x⁴ − 228x³y + 494x²y² + 228xy³ + y⁴
K = x⁶ + 522x⁵y − 10005x⁴y² − 10005x²y⁴ − 522xy⁵ + y⁶
R = −H,    T = K,    Z = 12uvQ
```
Direct expansion gives K²−H³=1728xyQ⁵=(12uvQ)⁵. At x/y=144 the normalized values of Q,H,K are 22319, −240546239 and 36934790165857. Fix a small compact interval about u/v=1 on which the signs and strict positivity of T²/Z⁵ and R³/Z⁵ persist. Write B=max(u,v). On this interval R is comparable to B²⁰, T to B³⁰ and Z to B¹², with constants depending only on the interval.

The values x and y are relatively prime. At 2,3,5 the value of H is congruent to y⁴, and at 7 it is congruent to x⁴. At a prime outside this set dividing Q, both x and y are units. Polynomial reduction gives H≡3125x²y² modulo Q, so this prime cannot divide R. This proves gcd(R,Z)=1; the identity now gives pairwise coprimality.

## A growing divisor of Q

Fix k≥1. The simple root 1 modulo 11 of r²+11r−1 lifts modulo 11ᵏ. Choose m≡0 modulo 10·11^(k−1), so y≡1. Since 144≡1 modulo 11 and v₁₁(5⁵−1)=1, the powers of 5⁵ cover the subgroup 1+11Z modulo 11ᵏ. Choose n modulo 11^(k−1) with 144·5^(5n)≡r. These choices imply 11ᵏ|Q. Within the two specified residue classes, the irrational rotation with step log(5)/(10log(7)) gives arbitrarily large n,m for which nlog(5)−mlog(7) approaches zero. Thus we may also impose the fixed interval on u/v.

Because uv has prime support in {5,7}, rad(Z)≤210·rad(Q)≪ B¹⁰/11^(k−1). Using rad(RT)≤RT≪B⁵⁰ gives rad(RTZ)≪B⁶⁰/11^(k−1). Since Z⁵ is comparable to B⁶⁰, the claimed unbounded endpoint ratio follows. One can take k→∞ and choose B arbitrarily large for each k. These inequalities alone do not produce a positive lower bound for log(Z⁵/rad(RTZ))/log(Z⁵), as would be required for an abc counterexample.

For a finite certificate take n=18 and m=15. Exact arithmetic gives 11³|Q, gcd(R,Z)=1 and 4Z⁵>7·210·(Q/121)RT. This certifies Z⁵/rad(RTZ)>7/4 without factoring the 783-digit integer Z⁵.

## Where the real linear-factor strategy stops

Consider a fixed real rational map of degree D whose geometric multiplicities above three values are all divisible by 2,3,5 respectively. Normalize the values to 0,1,∞. Over the complex numbers it factors as the degree-60 regular icosahedral triangle cover β after a rational map h of degree d=D/60. Indeed the normalized pullback of β is unramified over the source, by ramification divisibility at every geometric point. Every connected component is therefore degree one over the source sphere.

Identify the deck group of β with its rotation action A₅ on the sphere. The antipodal map commutes with the rotations, and induces complex conjugation on the target since it preserves the three distinct branch values. Conjugation on the source consequently yields a real structure g times the antipodal map on the intermediate sphere, with g a deck rotation. The real source has points, hence g is a half-turn and its fixed locus after composition with the antipodal map is a mirror circle. For order e=2,3,5, each of the 60/e distinguished points lies on exactly e mirrors: the rotations taking such a point to its antipode form a coset of its stabilizer and each is a half-turn. The 15 possible half-turns are conjugate, so each mirror contains (60/e)e/15=4 points in each fiber. Going back through h gives at most 4d distinct real points per fiber and at most 12d in total.

Now assume the map is rational over Q and t is a rational source parameter of multiplicative height H with f(t) outside the three branch values. Write X for the height of f(t), comparable to Hᴰ for the fixed map. All homogeneous rational irreducible factors whose roots are entirely real contribute at most O_f(X^{1/5}) to the union of the three evaluated radicals: their total distinct degree is ≤D/5. For each fiber the corresponding bound is O_f(X^{1/15}). This includes real rational linear marks. In a primitive positive realization X=Z⁵ with R³+T²=Z⁵, one has RZ≤X^{8/15}. Hence abc would require rad(T) ≫ X^{1/(1+ε)−8/15}. In particular the factors of the square fiber having a nonreal root must supply ≫ X^{1/(1+ε)−3/5}. This barrier concerns the factors that are tracked, and supplies no contradiction to abc.

## Moving the number of linear marks

For every fixed 1/2<δ<1, uniformly in coprime integers 1≤a<c as c grows, let k=floor(c^δ) and P be the product of a+jc, 1≤j≤k. The log of the product of primes p>k+1 occurring exactly once in P is (1+o(1))k log c. Each such prime is coprime to a(c−a)c: a common divisor would divide c, j or j+1. It occurs in only one term.

Indeed log P=k log c+log(k!)+O(log(2k)). For p≤k with p∤c, every residue class mod p^e occurs k/p^e+O(1) times in the index interval. Thus the total log contribution from primes ≤k including multiplicities is k log k+O(k loglog(3c)+π(k)log((k+1)c)), using the elementary sums of log(p)/p and log(p)/(p−1) up to k. Omitting primes dividing c costs O(k loglog(3c)) by splitting the sum at log c. For p>k with p²|a+jc write a+jc=b p² with b≪c/k. Then p²≡a/b mod c, with at most 2^{ω(c)+1}=c^{o(1)} residue classes for p per b. Also p≤sqrt((k+1)c)≤2c. Hence there are O((1+c/k)c^{o(1)})=o(k) such pairs for fixed δ>1/2. Each prime hits one term, so their full log contribution is o(k log c). Discarding p=k+1 also costs O(log((k+1)c)) if it occurs once or is already covered by the repeated-prime estimate.

In particular for k=floor(c^{2/3}), at least (3/5−o(1))k terms have such a prime, since each term contributes at most log((k+1)c) to the log product. These primes lie outside the input conductor. For a fixed outer morphism of degree D, even every prime of an intermediate primitive triple u+v=w contributes at most uvw≤w³≪X^{3/D} if the outer height is X≍wᴰ. Varying the preparatory map cannot change this upper bound in terms of the intermediate height.