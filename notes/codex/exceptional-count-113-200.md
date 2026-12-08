# An exceptional-triple count with exponent 113/200

The number of primitive positive triples \(a+b=c\le X\) with \(\operatorname{rad}(abc)\le c\) is \(O_\epsilon(X^{113/200+\epsilon})\). Here \(113/200=0.565\). An infinite sparse sequence with \(\operatorname{rad}(abc)<c^{1-\delta}\) remains compatible with the bound.

Use the [dyadic counting estimates and exact certificate for \(569/1000\)](exceptional-count-569-1000.md). For each permutation \(e_0,e_1,e_2\) of \(2,3,6\), select any nonempty subset of its eligible layers of index at most six. Let \(F\) be their total radical mass and \(L\) the full radical mass. The additional arithmetic estimate is
\[
 D\le L-F+\max(0,(7/12-Z)/6).
\]
Here the three fixed coefficients remaining after the selected powers are removed have heights with weighted sum \(Z\), the weights being \(6/e_j\). Finite-place separation on a fixed elliptic curve after changing coordinates, a spherical code bound, and the average size of the 3-torsion of quadratic class groups give the estimate for the entire valuation box. [Proof of the averaged estimate](averaging-the-square-cube-sixth-signature.md)

For implementation, write \(W_j\) for the weighted mass removed on side \(j\). The original heights in units of \(\log Y\) are \((\rho,1,1)\), and hence \(Z=(6/e_0)(\rho-W_0)+(6/e_1)(1-W_1)+(6/e_2)(1-W_2)\). Multiplying the second affine bound by 72 clears all denominators.

The [certificate](exceptional-113-200-refinement.json.gz) refines 7,203 inherited leaves into 19,394 leaves. It uses the averaged estimate with positive rational weight 1,089 times across five permutations. The [standard-library verifier](check_exceptional_113_200.py) checks both inherited certificates, reconstructs the added rows from their signatures and masks, checks complete coverage of every branch, and performs the dual calculation over the rationals. The maximum is exactly \(113/200\). The compressed certificate has SHA-256 digest e7eaa1041600d471c132a12a53580342c5d05ad852e124c24a97c5c3dd96d28f.

Run from the repository root with ordinary Python 3.

```sh
python3 -B notes/codex/check_exceptional_113_200.py
```
