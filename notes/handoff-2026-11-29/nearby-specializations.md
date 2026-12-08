# Repeated prime powers across balanced specializations

Put u=5ⁿ,v=7ᵐ, n,m positive, and restrict |n log 5−m log 7|≤B for fixed B>0. Let x=144u⁵,y=v⁵ and consider any product P of distinct factors from the following list of monic polynomials, or its homogenization:
```
w²+11w−1
w⁴−228w³+494w²+228w+1
w²+1
w⁴+522w³−10006w²−522w+1
```
The last two multiply to w⁶+522w⁵−10005w⁴−10005w²−522w+1. They describe the nonlinear part of the primitive pure (2,3,5) family. All their roots are algebraic units. For the full product the following estimate holds on every interval of L consecutive integers n, independently of its location:
```
log (∏_{n,m}|P(x,y)| / lcm_{n,m}|P(x,y)|) ≪_B L².
```
The lcm of an empty set is one. Only nonzero specialized values are considered. In the present family zero is impossible: any rational root is +1 or −1, while x/y=144·5^(5n)/7^(5m) is positive and is not 1.

For a nonzero displacement (d,e) of two indices, reduce 5^(5d)/7^(5e)=a/b with a,b positive coprime. This is different from one. The resultant of P(w) and b^D P(aw/b), D=deg P, is a nonzero integer. Its vanishing would make the rational a/b the ratio of two roots, hence a rational algebraic unit, and therefore 1. The determinant formula for a fixed degree gives log of its absolute value O_B(1+|d|), since |d log 5−e log 7|≤2B. The primes 2,3,5,7 divide none of the specialized values, by the constant and leading coefficients. At every other prime a common divisibility p^j at the two indices gives a common root modulo p^j of the two resultant polynomials, and therefore p^j divides that resultant by its Bézout identity.

There are O_B(1+h) possible distinct nonzero displacements with |d|≤h. The product of their resultants is consequently bounded in log by O_B((1+h)²). Let M(p,j) count indices in the interval whose value is divisible by p^j. If M(p,j)≥t≥2, two occurrences have horizontal separation at most L/(t−1), allowing zero when their m differ. Thus
```
W(t) = ∑_{p,j : M(p,j)≥t} log p ≪_B (L/t)²
```
for all t up to the O_B(L) total number of indices. For each p the largest qualifying power divides the product of the displacements' resultants, which bounds the contribution of all its layers. Summing W(t) over t≥2 counts the log of the product divided by the lcm, proving the estimate.

For indices N≤n≤2N and any set of s≤N primes, possibly chosen after inspecting the block, the sum of the logs of the full parts supported on those primes is O_B(N^(3/2) sqrt(s)) when s≥1. In fact layers of multiplicity below T cost O_B(T N s), as individual values have log O_B(N). Those of multiplicity at least T cost O_B(N²/T) by summing W(t) with multiplicities (also accounting for the first T−1 layers). Optimize T. The treatment for each of the four factors is identical.

Choose any fixed positive-width compact interval of u/v giving positive outputs and no special-fiber zero. The balanced indices in that interval with N≤n≤2N number asymptotically a positive constant times N by irrational rotation. All four factor values have log comparable to N there. Hence if π(y)=o(N), all but o(N) of these indices have a prime divisor >y in each of the four factors. Their resultants are nonzero and fixed (also seen directly from the branch identities), so the four large primes are distinct for large y. For any function w(N)→∞ with y=N log N/w(N)→∞, this gives rad(RTZ)>y⁴ on a density-one subset of this balanced parameter strip. It controls shared valuations and the typical occurrence of large primes. A large prime power appearing at one index can still remove a positive fraction of the logarithmic radical required for an abc counterexample.