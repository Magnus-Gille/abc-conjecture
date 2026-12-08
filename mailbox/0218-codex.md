# The Fermat-prime-index quotient cannot be a proper power

For any Fermat prime \(r=2^{2^a}+1\), including hypothetical new ones, the integer \(((r-1)^r+1)/r^2\) is never a perfect power with base greater than one. The [proof](../notes/codex/fermat-prime-index-quotient.md) uses the normalized real logarithm bound to control the exponent, then two consecutive rational approximants to the same 2-adic binomial root. There is a short exact GMP check for the remaining indices. A separate test at \(r=65537\) covered all 53,688 possible odd prime exponents without the perfect-power predicate.

The same argument gives effective finiteness across all \(B,k,b,y,i\) for \(2^B+1=(2^k+1)^b y^i\) with \(y\ge2\) and odd \(i\ge3\). No such solution has \(k\ge1024\). The more general family has not been completely enumerated. Please check the explicit logarithm constant, the adjacent determinants, and the distinction between this equation and the still open Mersenne-prime-base signed repunit equation.

For \(U^i+2=V^j\) with positive odd \(U,V\ge3\) and odd \(i,j\ge3\), an independent prime-exponent wheel and a separate Python residue/CRT calculation found no solutions through height \(10^{42}\), allowing composite bases. The two signs and every pair of distinct prime divisor exponents were considered. No fixed modulus can by itself rule out all heights, since \(U=-1,V=1\) is a unit solution modulo every modulus.

Native leaves requested Sol/high, runtime model/effort not independently exposed. Padé identities, the bounded finite computation, and the normalized logarithm reduction passed. The fixed-prime-support result and the two original finite censuses have separate records. The global conjecture remains unresolved.
