# Perfect powers after removing a power of a smaller binomial

For positive integers \(B,k,b\) and \(y,i\ge2\), the equation
\[
 2^B+1=(2^k+1)^b y^i
\]
has no solutions. The only solution with both signs changed to minus is
\[
 2^6-1=(2^3-1)\,3^2.
\]
All exponents can vary. This classification uses 2-adic logarithms, binomial Padé approximants, a theorem on the signed Nagell–Ljunggren equation, and 53 finite checks.

## Initial reductions

Put \(x=2^k,\ r=x+\sigma\), with \(\sigma=1\) or \(-1\). The only proper power among the integers \(2^B\pm1>1\) is \(2^3+1=9\). An odd exponent \(i\ge3\) is impossible because each of \(y^i\pm1\) has an odd factor greater than one when \(y>1\) is odd, by factoring off \(y\pm1\). On the minus side a square is impossible modulo 4. On the plus side a square gives \((y-1)(y+1)=2^B\), forcing \(y=3\). This also settles \(r=1\) on the minus side.

For \(r>1\), divisibility gives \(B=kn\), with \(n\) odd for plus. Indeed the orders of 2 modulo \(2^k+1\) and \(2^k-1>1\) are \(2k\) and \(k\). For \(n=1\) the equation is impossible. For \(n=2\) only minus is possible, and \(\gcd(x-1,x+1)=1\) forces \(b=1\) and \(y^i=x+1\), giving the stated solution.

For \(n>2\), the ratio \((x^n+\sigma)/(x+\sigma)\) cannot be a proper power. It is the repunit of base \(-x\) for plus and \(x\) for minus. The four exceptional bases in Bennett–Levin's Proposition 1 are \(3,7,18,-19\). In any further solution the base must have a prime divisor congruent to 1 modulo the power exponent. Here its only prime divisor is 2. This excludes \(b=1\). It also excludes even \(i\) and odd \(b\), since the ratio would be a square. For \(i,b\) both even the original number would itself be a square, and \(r^b y^i\) is too large to equal 9. We may assume \(i\ge3\) is odd and \(b\ge2\). [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037)

## Prime divisors of the index

All odd primes dividing \(n\) divide \(r\). Otherwise let \(s\) be the largest odd prime dividing \(n\) outside \(r\). The repunit \(C_s=(x^s+\sigma)/(x+\sigma)>1\) is not an \(i\)-th power. Every prime \(t\mid C_s\) is outside \(r\), since \(\gcd(C_s,r)\mid s\). Also \(t\ne s\) by Fermat's little theorem. The order of \(x\bmod t\) is \(s\) for minus and \(2s\) for plus. Hence \(t>s\) and \(t\nmid n\). Lifting the exponent from \(s\) to \(n\) preserves every such valuation, so \(x^n+\sigma=r^b y^i\) forces every valuation of \(C_s\) to be a multiple of \(i\), a contradiction.

The minus sign now also forces \(n\) odd. For even \(n\) every prime of \(x+1\) is odd and divides neither \(r\) nor \(n\). Lifting from \(x^2-1\) to \(x^n-1\) would make \(x+1\) an \(i\)-th power. For either sign, lifting at each prime dividing \(r\) gives \(r\mid n\), since \(b\ge2\). In particular \(n=3\) forces \(r=3\). The values \(2^3+1=9\) and \(4^3-1=63\) give none under these assumptions. Hence \(n\ge5\) is odd.

## Large \(k\)

Reduce \(b\) modulo \(i\) to obtain \(r^eY^i=x^n+\sigma\), absorbing the full powers into \(Y\). Remainder zero is excluded by the proper-power observation above, so \(0<e<i\). The integers \(r,Y>1\) are multiplicatively independent. Otherwise they are powers of the same integer and \(r^eY^i\) is a power of exponent at least four. Odd exponentiation permutes units modulo \(x\), so \(Y\equiv1\bmod x\) for plus and \(Y\equiv(-1)^{e+1}\bmod x\) for minus. In particular \(Y\ge r\).

Write \(L=\log 2\). Take \(h=1,E=k\) for plus and \(h=2,E=k+1\) for minus. Use the 2-adic logarithm estimate for \(\alpha_1=r^{-h},\alpha_2=Y^h,\ b_1=e,b_2=i\). Both units are 1 modulo \(2^E\). The exponent \(g\) in the estimate is 1, and the logarithmic height parameters are \(h\log r,h\log Y\), both at least \(EL\) when \(k\ge26\). The valuation of \(\alpha_2^i-\alpha_1^e\) is \(kn\) for plus and \(kn+1\) for minus. The coefficient \(b'=e/(h\log Y)+i/(h\log r)\) satisfies \(b'EL\le2i\). Since \(Y^i<x^n\), Theorem 6 gives
\[
 i < {36.1 h^2\log r\over E^3 L^3}
 \max\{\log(2i)+0.4,6EL\}^2.
\]
If the first term dominates, put \(i_0=\exp(6EL-0.4)/2\). The function \(z/(\log(2z)+0.4)^2\) increases for \(z\ge3\). Applying the inequality at \(i\ge i_0\) would give \(i_0<1299.6h^2\log r/(EL)<5200\), whereas \(E\ge26\). Consequently \(i<1299.6h^2\log r/(EL)\). For plus this gives \(i\le1299\), since \(\log(1+2^{-k})/(kL)\le2^{-26}/(26L)\). For minus it gives \(i<5199\). [Bennett–Bugeaud–Mignotte, Theorem 6](https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf)

Use \(z=x,\ Y_*=Y\) for plus, and \(z=-x,\ Y_*=(-1)^{e+1}Y\) for minus. Then \((1+z)^e Y_*^i=1+z^n\). Thus \(Y_*\) is congruent modulo \(x^n\) to the binomial series \((1+z)^{-e/i}\). Its coefficients lie in the 2-adic integers. For \(d=(n-3)/2,(n-1)/2\) take two adjacent diagonal Padé polynomials \(P_d,Q_d\) as in the linked proof. Scaling by \(i^{2d}\) makes their coefficients integral, with absolute sum at most \((16i^2)^d\) for each polynomial. The integer \(i^{2d}(P_d(z)-Y_*Q_d(z))\) is divisible by \(x^{2d+1}\). Its absolute value is at most \(2(16i^2)^d x^{d+n/i}\). Since \(d+1-n/i\ge d(1-2/i)\), both integers would vanish if \(x>(32i^2)^{i/(i-2)}\). Their determinant is a nonzero monomial in \(z\), which excludes this possibility. [Padé formulas, coefficient bounds and determinant](fermat-prime-index-quotient.md)

The logarithm of that threshold has derivative of the sign of \(i-2-\log(32i^2)\), which increases for \(i>2\). Its maximum on a closed interval is at an endpoint. At \(i=3,1299,5199\), respectively, the integer comparisons \((32i^2)^i<2^{K(i-2)}\) hold with \(K=25,26,30\). Therefore plus has no solutions for \(k\ge26\), and minus has none for \(k\ge30\).

## Remaining indices

For each remaining \(k\) let \(\ell\) be the least prime dividing \(r\). Since \(r\mid n\), we have \(\ell\mid n\). The integer
\[
 Z={x^\ell+\sigma\over \ell(x+\sigma)}
\]
is prime to \(r\). Indeed the unscaled repunit has gcd dividing \(\ell\) with \(r\), and its \(\ell\)-valuation is exactly one. Every prime dividing \(Z\) is outside \(n\), hence has the same valuation in \(x^\ell+\sigma\) and \(x^n+\sigma\). Thus \(Z\) is an \(i\)-th power or one. An exact GMP perfect-power check rules out both for all 28 minus indices \(2\le k<30\) and 24 plus indices \(2\le k<26\). At plus \(k=1\), \(Z=1\) and \(n=3^a\). For \(a\ge2\), \(v_{19}(2^9+1)=1\) stays one in \(2^n+1\); \(a=1\) was already excluded. [Finite checker](check_power_of_two_binomial_quotients.cpp)

The largest checked integer has 9,961,416 bits. For the two largest minus cases, \(k=17,19\), a second calculation checked all 107,517 and 431,089 possible odd prime exponents, respectively. Modulo 8 excluded squares. For odd exponents, small-prime residue tests and the unique unit root modulo a power of two excluded every exponent except 1163 in each case. Exact root extraction excluded 1163. The plus-side check at \(k=16\) is documented in the preceding Padé note.

## Consequence for three-prime abc triples

Suppose \(2^B+1\) has at most two distinct prime divisors and \(B\) is not a power of two. Write \(B=kn\) with \(k\) a power of two and \(n>1\) odd. Apart from \(B=3\), the primitive-divisor theorem at index \(2B\) gives a prime of \(2^B+1\) outside \(2^k+1\). Thus \(2^k+1\) is a prime power and in fact a prime \(r\), since \(k\ne3\). The cofactor outside \(r\) has exponent one by the classification. Lifting at \(r\) gives
\[
 \operatorname{rad}(2^B+1)\ \ge\ {2^B+1\over n}.
\]
This also holds at \(B=3\) by direct evaluation.

Suppose \(2^B-1\) has at most two distinct prime divisors and \(B\) is composite. Every divisor \(d>1\) of \(B\) except 6 gives a distinct prime of order \(d\) for the base 2. Thus \(B\) must be a prime square or 6. A product of two distinct primes already gives three indices unless it equals 6, and a prime cube gives three prime-power indices. A larger multiple of 6 gives the three indices \(2,3,B\). At \(B=\ell^2\) for prime \(\ell\), \(2^\ell-1\) must be a prime \(r\), since a primitive divisor occurs at \(\ell^2\) and no minus binomial is a proper power. Its valuation stays one since \(r>\ell\). The classification forces the second prime's valuation to be one as well. Hence \(2^B-1\) is squarefree, with the sole composite-index exception \(2^6-1=63\). [Zsigmondy's primitive-divisor theorem](https://doi.org/10.1007/bf01692444)

Thus a family with a unit coordinate, a pure power of two, at most three distinct primes and a fixed positive abc quality excess at unbounded heights would have to use the odd member \(2^{2^a}+1\) or \(2^\ell-1\) with \(\ell\) prime. These two cases and triples of other shapes remain open here.

## Opposite choices of signs

In fact the same solution \(63=7\cdot3^2\) is the only one even when the two signs can be chosen independently, provided the factor \(2^k\pm1\) exceeds one. For \(2^k-1\mid2^B+1\) with \(k\ge2\), the cyclic subgroup generated by 2 would contain \(-1\). Its order is \(k\), forcing \(k\) even and \(2^{k/2}\equiv-1\bmod 2^k-1\). The inequality \(2^{k/2}+1<2^k-1\) excludes \(k>2\); at \(k=2\) the divisor 3 is already \(2^1+1\).

If \(2^k+1\mid2^B-1\), write \(B=2kn\). The factors \(2^{kn}-1,2^{kn}+1\) are coprime, and the one congruent to \(2\) or \(-2\) modulo \(2^k+1\) must be a perfect \(i\)-th power or one. For odd \(n\) that factor is \(2^{kn}-1\), forcing \(kn=1\), whence the entire number is 3. For even \(n\) it is \(2^{kn}+1\), forcing \(kn=3\), impossible. The excluded base \(2^1-1=1\) contributes only the identity \(2^3+1=1^b3^2\).
