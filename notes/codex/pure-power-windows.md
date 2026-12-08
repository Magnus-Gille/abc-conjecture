# Fifth powers near powers of exponent at least seven

For every integer \(2\le p\le10^{16}\), and all integers \(q\ge2,k\ge7\), the only distinct numerical hit
\[
 0<|q^k-p^5|\le p^3
\]
is \(2^8-3^5=13\). The base \(p\) can be composite. The check includes both signs. Carella's known smooth hit at \(p=92\,057\,916\,751\) has several unrelated prime exponents and hence belongs to a different class.

We used independent integer fifth-root and seventh-root endpoint checks. For a ceiling \(P\) set \(T=P^5+P^3\) and range over \(7\le k\le\lfloor\log_2 T\rfloor\) and \(2\le q\le\lfloor T^{1/k}\rfloor\). Multiples of five for \(k\) only produce fifth powers, whose neighbors differ by more than \(p^3\). For the other exponents compute the exact integer fifth root and remainder of \(q^k\). The neighboring integers on each side of its root are the only possible bases. The gap is evaluated exactly; a hit whose base \(q\) is itself a perfect power is recorded at its maximal exponent. A maximal exponent divisible by five produces no nonzero hit. These observations give complete coverage.

At \(P=10^{16}\) the interval contains 279,069,383,181 base/exponent combinations at 207 exponents. All upper endpoints were independently checked by raising the recorded endpoint and its successor to their respective exponent in Python. At \(P=10^{12}\) the direct GMP run tested 409,485,199 combinations at 155 exponents. Its complete output agreed byte for byte with the filtered algorithm below at the same ceiling. A separate enumeration in the opposite direction, starting at each \(p\), agreed for ceilings 2, 3, 10, 25, 100 and 500. [C++ source](pure_power_windows.cpp) · [Direct census to \(10^{12}\)](pure-power-window-1e12.tsv) · [Filtered census to \(10^{16}\)](pure-power-window-1e16.tsv)

## Exact filter for exponents 7, 8 and 9

Write \(q=a+j\) in a block of length \(B\le a\), and let \(S=2^{64}\), \(\alpha=k/5\), \(R=\lfloor S a^\alpha\rfloor\). Compute \(b_1=\lfloor\alpha R/a\rfloor\), \(b_2=\lfloor\alpha(\alpha-1)R/(2a^2)\rfloor\) by integer division. The quadratic \(T(j)=R+b_1 j+b_2 j^2\) approximates \(S(a+j)^\alpha\) to within
\[
 E=\max\{4+B+B^2,\;\lceil(R+1) B^3/a^3\rceil\}.
\]
Indeed, replacing the exact Taylor coefficients by their lower roundings reduces the polynomial by less than \(1+B+B^2+\alpha B/a+\alpha(\alpha-1) B^2/(2a^2)\le 4+B+B^2\). The third derivative is negative because \(1<\alpha<2\). Its Taylor remainder has magnitude at most \((R+1)B^3/a^3\), so the two errors have opposite signs.

Any actual hit has \(|q^\alpha-p|\le1/p\), by factoring the difference of fifth powers and retaining the term \(p^4\) in the denominator. Hence \(p\ge q\ge a\), since \(q^\alpha>q\) and \(q^\alpha<p+1\). Reject a base only if the distance from \(T(j)\) to the nearest multiple of \(S\) exceeds \(E+\lceil S/a\rceil\). Unsigned first and second differences compute the residue exactly modulo \(2^{64}\). The floating-point choice of block length affects only runtime. For all other exponents the program uses exact GMP powers and integer fifth roots directly.

Build with a C++17 compiler linked to GMP and GMPXX, then run `pure_power_windows --filtered 10000000000000000`. Omitting `--filtered` selects direct enumeration.

For a fixed finite set of possible prime factors of \(q\), all heights together give only finitely many coprime hits, by the same fifth-power-free-core and Ridout argument as for [fixed supports](fifth-power-fixed-support-count.md), applied on either side of the real fifth root. The sufficiently large prime and unrestricted-base questions remain open here. The literature on near powers includes both integer constructions and polynomial parametrizations. [Beukers and Stewart, *Neighboring powers*](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/1-s2.0-s0022314x09002534-main.pdf)

For unrestricted bases the [dyadic count by the determinant method](dyadic-count-of-neighboring-powers.md) bounds the total across exponents at least seven by \(O_\epsilon(P^{13/28+\epsilon})\) in each band \([P,2P]\).
