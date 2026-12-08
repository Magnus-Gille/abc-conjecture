# The quotient at a Fermat prime index

Let \(k=2^a\), \(x=2^k\) and suppose \(r=x+1\) is prime. Then
\[
 N=\frac{x^r+1}{r^2}
\]
is an integer, and **never a perfect power with base greater than one**. The proof covers hypothetical Fermat primes beyond those presently known. In the three-prime abc problem this eliminates the possibility \(2^{kr}+1=r^2p^i\) with \(i>1\).

## An explicit exponent bound sufficient for large indices

Since \(x=-1+r\) and \(r\) is odd, expansion modulo \(r^2\) proves integrality. The case \(a=0\) gives \(N=1\). For \(a\ge1\), \(kr\) is even. If \(N\) were an even power, \(2^{kr}+1\) would be a square immediately above the positive square \(2^{kr}\), an impossibility. Suppose \(N=y^i\) for an odd \(i\ge3\) and an integer \(y>1\). Then \(y\ge3\) is odd.

Consider \(k\ge512\). The positive rational product \(2^{-kr}r^2y^i\) differs from one by exactly \(2^{-kr}\). Apply the normalized real logarithm bound in Bugeaud's Theorem 2.2 with \(A_1=e,A_2=r,A_3=y\). Its numerical constant for three rational bases is \(8\cdot30^6\cdot3^{9/2}<10^{12}\). As
\[
 \frac{kr\log 2}{2i}\le\log y<\frac{kr\log 2}{i},
\]
the normalized coefficient \(B=\max(1,kr/\log y,2\log r/\log y,i)\) is at most \(3i\). The lower bound for \(\log y\) follows from \(2\log r\le(kr\log2)/2\), and the strict upper bound from \(N<x^r\). It follows that
\[
 kr\log2 < 10^{12}\log r\,\log y\,\log(3ei),
 \qquad i<10^{12}\log r\,\log(3ei).
\]
Since \(i<kr\), \(\log r<k\), and \(\log(3ekr)<2k\) in this range, we have \(i<2^{41}k^2\). In particular \(x>(32i^2)^3\), because \(k>261+12\log_2 k\) at 512 and the difference is increasing thereafter. [Bugeaud, §2, Theorem 2.2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf)

## Two approximations to the same 2-adic root

Set \(\alpha=-2/i\), \(f(z)=(1+z)^\alpha\). The binomial power series has coefficients in \(\mathbb Z_2\), since \(i\) is odd. At \(z=x\) the identity \((x+1)^2y^i=x^r+1\) gives \(y\equiv f(x)\pmod{x^r}\). Indeed taking an odd power permutes the units modulo every positive power of two.

For \(d\ge1\), use the two polynomials
\[
 P_d(z)=\sum_{h=0}^d\binom{d+\alpha}{h}\binom{2d-h}{d}z^h,\qquad
 Q_d(z)=\sum_{h=0}^d\binom{d-\alpha}{h}\binom{2d-h}{d}z^h .
\]
They satisfy \(P_d-f Q_d=O(z^{2d+1})\) as formal series. The cited binomial Padé formula proves this for \(\alpha=1/q\) for every odd prime \(q\); each coefficient claimed to vanish is a polynomial in \(\alpha\), giving the identity also at \(-2/i\). Its order is exactly \(2d+1\). Indeed \((1+z)(P'_dQ_d-P_dQ'_d)-\alpha P_dQ_d\) vanishes to order at least \(2d\), and its coefficient of degree \(2d\) is the nonzero product of the leading coefficients times \(-\alpha\). Consequently \(P_{d+1}Q_d-P_d Q_{d+1}\) is a nonzero constant times \(z^{2d+1}\), by its degree and the two different error orders. [Bennett–Bugeaud, §3, equations (12)–(15)](https://personal.math.ubc.ca/~bennett/BeBu-Math-2014.pdf)

Multiplying both degree-\(d\) polynomials by \(i^{2d}\) makes them integral. At a prime not dividing \(i\), the numerator progression of each binomial coefficient has at least \(v_p(h!)\) factors of \(p\), counted with multiplicity. At primes dividing \(i\) the denominator valuation is at most \(h v_p(i)+v_p(h!)\le2d v_p(i)\). On the real side the coefficients are positive and \(\binom{d\pm\alpha}{h}\le\binom{d+1}{h}\). The sum of the coefficients of each scaled polynomial is at most \((16i^2)^d\), by \(\binom{2d-h}{d}\le4^d\).

Use both \(d=(r-3)/2\) and \(d=(r-1)/2\). Then \(2d+1\le r\) and \(d+1-r/i\ge d/3\). For each choice the integer
\[
 T_d=i^{2d}(P_d(x)-yQ_d(x))
\]
is divisible by \(x^{2d+1}\), by the power series identity and the congruence for \(y\). Its real magnitude is at most \(2(16i^2)^d x^{d+r/i}<x^{2d+1}\) whenever \(x>(32i^2)^3\). Both integers would therefore vanish, in contradiction to the nonzero determinant at \(x\). This excludes every \(k\ge512\).

## Finite verification

For \(k<512\) there are nine possible \(a\). At \(a=5,6,7,8\) the following respective proper divisors of \(2^{2^a}+1\) exclude primality:
\[
 641,\quad274177,\quad59649589127497217,\quad1238926361552897.
\]
At \(a=0\) the quotient is one. At \(a=1,2,3,4\) its bit lengths are 6, 60, 2040 and 1048560. The exact GMP perfect-power predicate returned zero in all four cases. The following checker reproduces the entire finite step. It needs GMP and the C++ standard library.

```cpp
#include <gmpxx.h>
#include <stdexcept>
int main() {
    const char* divisors[] = {"641", "274177", "59649589127497217", "1238926361552897"};
    for (unsigned a = 0; a <= 8; ++a) {
        const unsigned long k = 1UL << a;
        mpz_class x = mpz_class(1) << k, r = x + 1;
        if (a >= 5) {
            mpz_class d(divisors[a - 5]);
            if (d <= 1 || d >= r || r % d != 0) throw std::runtime_error("divisor");
        } else {
            mpz_class n = (mpz_class(1) << (k * r.get_ui())) + 1;
            if (n % (r*r) != 0) throw std::runtime_error("integrality");
            n /= r*r;
            if (n != 1 && mpz_perfect_power_p(n.get_mpz_t()))
                throw std::runtime_error("perfect power");
        }
    }
}
```

An independent finite check for \(a=4\) examined every possible prime exponent without the perfect-power predicate. Put \(E=1048592\). There are 53,688 odd primes \(\ell\le\lfloor\log_3 N\rfloor=661567\). For each \(\ell>1300\), take \(m=\lceil E/\ell\rceil+24\). Since \(m<E\), an \(\ell\)-th root of \(N\) must be the unique unit root of \(65537^{-2}\bmod 2^m\), obtained by raising that unit to the inverse of \(\ell\bmod 2^{m-2}\). In all 53,478 such cases its least positive representative was already at least \(2^{\lceil E/\ell\rceil}\). The 210 smaller exponents all failed exact integer-root extraction. The Padé coefficients, denominators, remainder orders and adjacent determinants were also checked by rational arithmetic in 352 low-degree instances.

The residual arises when the odd neighbor of a power of two has only two distinct odd prime factors and the exponent of two is \(2^a r\), with the odd index prime equal to the factor \(2^{2^a}+1\). Other possibilities, including a prime-index Mersenne number or a Fermat number itself having a large repeated prime factor, still survive.

## Effective finiteness when both exponents of two vary

More generally, the equation
\[
 2^B+1=(2^k+1)^b y^i,\qquad k,b\ge1,\quad y\ge2,\quad i\ge3\text{ odd},
\]
has only effectively finitely many positive integer solutions, and none have \(k\ge1024\). Here neither \(2^k+1\) nor \(y\) needs to be prime. The assertion gives an effective reduction for the general equation; only the preceding Fermat-prime specialization has been exhausted numerically.

Put \(x=2^k,\ r=x+1\). The order of two modulo \(r\) is \(2k\). Before exponent \(k\) the powers are strictly between one and \(r-1\) for positive indices, and the next \(k\) residues are their negatives starting at minus one. Thus \(B=kn\) with \(n\) odd. The case \(n=1\) cannot occur. For \(n=3\) and \(b\ge2\), reduction modulo \(r^2\) gives \(r\mid3\), leaving only \(x=2\) and \(x^3+1=9\). For \(n=3,b=1\) the equation gives \(y^i=x^2-x+1\). The cofactor in \((y^i-1)/(y-1)\) is odd, so \(v_2(y-1)=k\); this forces \(y\ge x+1\), impossible.

For \(n\ge5\), divide \(b\) by \(i\), absorb the full powers of \(r\) into \(Y\), and denote the remainder by \(e\). Remainder zero would give \(Y^i-1=2^B\), impossible since \((Y^i-1)/(Y-1)\) is an odd integer greater than one. Otherwise set \(H=x^n\) and \(T=\log H/\log Y>i\). The normalized real estimate applied to \(2^{-B}r^e Y^i-1=H^{-1}\) now has normalized coefficient at most \(2T\): the first coefficient contributes \(B/\log Y=T/\log2\), and \(e\log r<\log H\). Thus \(T<10^{12}\log r\log(2\mathrm e T)\). Using \(\log(2\mathrm e T)\le3\sqrt T\) for \(T\ge1\) gives \(i<(3\cdot10^{12}\log r)^2<2^{84}k^2\) for \(k\ge3\).

Repeat the Padé argument with \(\alpha=-e/i\in(-1,0)\) and the two adjacent degrees \((n-3)/2,(n-1)/2\). The coefficient and denominator bounds are unchanged. Now \(Y^i=(H+1)/r^e<H\) and \(Y\equiv(1+x)^{-e/i}\pmod{x^n}\). The same determinant contradiction excludes \(x>(32i^2)^3\), which holds at every \(k\ge1024\) since \(k>519+12\log_2 k\). This proves the uniform bound on \(k\).

For the remaining finite set of \(k\), the bound for \(T\) makes \(i\), and hence \(e\), effectively bounded. Fix also the residue \(u=B\bmod i\). With \(A=2^{(B-u)/i}\) the equation becomes \(2^u A^i+1=r^e Y^i\). The polynomial on the left is fixed and has \(i\) simple roots, so the effective superelliptic height bound gives computable upper bounds on \(A,Y\). These bound \(B,b,y\) as well. [Bérczes–Evertse–Győry, Theorem 2.1](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf)
