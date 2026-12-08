# Counting exceptional triples with exponent 569/1000

Write \(N(X)\) for the number of primitive positive triples \(a+b=c\le X\) with \(\operatorname{rad}(abc)\le c\). We obtain \(N(X)\ll_\epsilon X^{569/1000+\epsilon}\). This estimate allows infinitely many triples with a fixed positive radical deficit.

Use the exact valuation layers of the [57/100 argument](exceptional-count-57-100.md). Let \(Y\) be the dyadic height, \(A_j\) the logarithmic radical mass of coordinate \(j\) to base \(Y\), and \(L=\sum_j A_j\). The two large coordinates have size exponent one and the smaller summand has exponent \(\rho\). Write \(D\) for the count exponent.

## Rational spacing with a modulus

Choose a product \(Q\) of powers on one side at enumeration cost \(Y^{s+o(1)}\), of size at least \(Y^{z-o(1)}\), using the original modulus estimates. On the other two sides \(j,l\), select one layer each with indices \(i,k\le6\) and radical masses \(f,g\). Put \(d=\gcd(i,k)\), \(r=if/d\), \(t=kg/d\). Set \(\delta=1-\rho\) if both free sides are the large coordinates, and zero otherwise. Then
\[
 D\le A_j+A_l+s-f-g+\max(0,r+t-z-\delta).
\]
Fix \(Q\) and the complementary factors on the free sides. Their values are now \(C_1u^d,C_2v^d\), with \(u=Y^{r+o(1)},v=Y^{t+o(1)}\). The two values are equal up to a fixed sign modulo \(Q\). All four factors are units modulo \(Q\), so \(u/v\) belongs to \(Y^{o(1)}\) residue classes. Indeed the \(d\)-power map on units modulo an odd prime power has at most \(d\) elements in its kernel and at most \(2d\) for a power of two. Apply the Chinese remainder theorem and the divisor bound.

These are reduced positive fractions by primitivity. The cross-determinant of distinct fractions in one class is a nonzero multiple of \(Q\), so their spacing is at least \(Y^{z-2t-o(1)}\). Their real interval has length \(O(Y^{r-t+o(1)})\). If both free coordinates are large their relative difference is \(O(Y^{\rho-1+o(1)})\). Taking the \(d\)-th root then restricts the interval around \((C_2/C_1)^{1/d}\) to length \(O(Y^{r-t+\rho-1+o(1)})\), using comparability of the two coordinates. The reduced fraction fixes \(u,v\) and then the third coordinate. Counting the fractions and paying for the fixed factors proves the inequality.

## Quadratic equations

On any two sides, remove the even layers of index at most six with total radical mass \(F\). Fix the complementary factors and the third coordinate. The equation has the form \(A u^2\pm B v^2=m\), with \(m\ne0\) and all parameters polynomially bounded in \(Y\). The binary quadratic representation bound gives \(Y^{o(1)}\) choices, hence \(D\le L-F\). [Browning and Verzobio, Lemma 2.3](https://arxiv.org/pdf/2608.24512)

Alternatively remove these layers on all three sides. Let \(F\) be their total radical mass and \(W\) their total valuation-weighted mass. Their fixed complements are pairwise coprime and serve as diagonal coefficients of a nonsingular ternary conic. Its absolute determinant is \(Y^{2+\rho-W+o(1)}\), the greatest common divisor of the two-by-two minors is one, and the box for the three roots has volume \(Y^{W/2+o(1)}\). The roots form a primitive vector. The conic estimate gives
\[
 D\le L-F+\max(0,W/2-(2+\rho)/3).
\]
In both arguments each remaining root determines its removed layers by unique factorization. [Browning and Heath-Brown, Corollary 2](https://arxiv.org/pdf/math/0404456)

## Exact optimization

The [refinement certificate](exceptional-569-1000-refinement.json.gz) replaces 1,768 of the 27,571 original leaves by 4,972 leaves. The [verifier](check_exceptional_569_1000.py) replays the original tree, reconstructs the three estimates above, checks branch coverage and applies nonnegative rational combinations. The maximum rational bound is approximately \(0.568999842742\), below \(569/1000\). The compressed refinement has SHA-256 digest 5bcb98736644dde9900028eb19c538ca2a7e45440fcf5092dbd478e1f517f55b.

Run from the repository root with ordinary Python 3.

```sh
python3 -B notes/codex/check_exceptional_569_1000.py notes/codex/check_exceptional_57_100.py notes/codex/exceptional-57-100-certificate.json.gz notes/codex/exceptional-569-1000-refinement.json.gz
```
