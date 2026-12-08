# A bound with exponent 57/100 for the number of exceptional triples

For every \(\epsilon>0\), the number of positive primitive triples \(a+b=c\le X\) satisfying \(\operatorname{rad}(abc)\le c\) is \(O_\epsilon(X^{57/100+\epsilon})\). The exponent bounds the size of the exceptional set. Finiteness when \(\operatorname{rad}(abc)<c^{1-\delta}\) for a fixed \(\delta>0\) remains open here.

Use the coordinates and analytic estimates of the [23/40 proof](exceptional-count-23-40.md) and [character moment calculation](character-moments-for-abc.md). The additional inputs and the independently replayable proof of the optimization follow.

## Four additional estimates

Let \(Y\) be the dyadic upper bound on \(c\). Indices 1 and 2 are the two integers of size comparable to \(Y\), ordered by their radical masses. Index 0 is the smaller summand. Refine each exact-valuation box by a dyadic bin for the *integer product* of all powers with indices above 6 on each side, at cost \(O((1+\log Y)^3)\) boxes. Denote its limiting log size to base \(Y\) by \(T_j\), its unweighted radical mass by \(r_j=A_j-\sum_{i=1}^6 h_{ji}\), and the smaller summand's log size by \(\rho=T_0+\sum_{i=1}^6 i h_{0i}\). Then \(7r_j\le T_j\), and \(T_j+\sum_{i=1}^6 i h_{ji}=1\) on sides 1 and 2. The coordinate TA of the certificate is \(T_0\).

1. In the Fourier estimate on any side one can select the exact seventh layer. Its mass is at least \(8r_j-T_j\), since all remaining indices have weight at least eight. This estimate also holds for an empty seventh layer. For the moment bound, form two sets of actual products, one for the selected layers and one for their complements, keeping exact valuations within each. Enlarge to all cross-pairs. The divisor bound controls any resulting overlap in the product multiplicity.
2. In the lattice estimate one may select or omit the entire tail on each side. Its actual integer size lies in a factor-two interval by the additional bin. Include its unweighted mass in the selected cost and its weighted height in the product-volume term. After all complementary layers have been fixed, each selected product determines its tail by unique prime factorization. The primitive lattice bound therefore still counts all solutions. The same tail bin permits using its true weighted size in a character modulus on the smaller side.
3. For a chosen modulus costing \(Y^{s+o(1)}\) with logarithmic size at least \(z\), take any set of at most \(2k\) distinct low layers from the two free sides, for \(k=1,2,3\). Fix the other factors. The normalized \(2k\)-th moment for each selected layer gives \(D\le s+A+B-\sum\min(h/2,z/(2k))\). Here \(A,B\) are the free-side masses. In the interpolated sidewise estimate one may also use \(207/500<\sqrt2-1\) as the coefficient of \(\min(A,z)+\min(B,z)\).
4. On either full-height side select a single layer of index \(i\le6\) and mass \(h\). Fix the opposite full side and every other factor on the selected full side. The latter coordinate is then \(K u^i\); consecutive admissible positive integers \(u\) give values separated by \(\gg Y^{1-h-o(1)}\) in the full-height range. The coordinate is within \(O(Y^{\rho+o(1)})\) of the fixed opposite side. This costs at most \(Y^{\max(0,\rho-1+h)+o(1)}\) choices, and their difference fixes the smaller side. Hence \(D\le A_1+A_2-\min(h,1-\rho)\). This spacing argument uses the two full-height sides even when their order by radical reverses their order by size.

## Exact certificate

Run the following command with ordinary Python 3 from the repository root.

```sh
python3 notes/codex/check_exceptional_57_100.py notes/codex/exceptional-57-100-certificate.json.gz
```

The [checker](check_exceptional_57_100.py) reconstructs all rows and requires a complete branch tree. All linear combinations are taken over the rationals. Each positive signature weight must be covered by a permutation of \((2,4,4)\) or \((3,3,3)\), whose arithmetic bounds are proved in the earlier note. For spacing it accepts only single layers of index at most six with trivial modulus. Every variable other than the count exponent is allowed the full unit interval when bounding the residual linear objective.

The [compressed certificate](exceptional-57-100-certificate.json.gz) has SHA-256 `b7ab1c9bf35d4680de943c34870d06e166630a561cd6a409e1bae786663095a5`. It contains 27,571 leaves; the full tree has 39,899 nodes. Its maximum dual upper bound is exactly \(57/100\). As in the earlier proof, an excess by any fixed positive power on infinitely many dyadic intervals would give a limiting box contradicting this bound.
