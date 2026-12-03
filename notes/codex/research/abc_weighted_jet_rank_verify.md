# Independent replay of the weighted jet ranks

3 December 2026. Finite-field verification for the weight vector $(3,2,1,1)$, degree at most 12 and weighted vanishing order at least 11. The script uses integer C++17 on GCC and builds the matrices from a primitive 32nd root in each test field. It uses no numerical rank calls and takes no recorded matrix or kernel as input. [Companion counting proof and scope](abc_hensel_3211_profile.md)

Let $\zeta$ have order 32, and write $\theta_j=2/(\zeta^j+\zeta^{-j})$ for odd $j$. For an arrangement $s=(1,k,\ell,m)$, use the four conjugate tuples indexed by $r=1,3,5,7$, namely $(\theta_{r s_i})_{i=1}^4$. The other four tuples are their negatives. For a polynomial even under simultaneous negation, its Hasse derivative of multiindex $\nu$ changes by $(-1)^{|\nu|}$ under simultaneous negation of the evaluation point. It follows that the four representatives give all the Galois-orbit constraints. There are 1,036 even-total-degree monomials of degree at most 12 and 256 orders of weight less than 11 at each point, giving a $1024\times1036$ jet matrix.

The 12 vectors returned by back substitution are rechecked directly against the unreduced jet matrix. Take their degree-12 parts. Multiplication by all 220 degree-9 monomials yields the rows of a $2640\times2024$ degree-21 Macaulay matrix. Exact modular elimination gives the following values. The reported minors are the pivot products in selected row order for this replay's pivot choices. The separate $4\times4$ signed tuple matrix has all four ranks as well.

| Prime | Second coordinate $k$ | Tuple minor | Jet rank | Jet minor | Macaulay rank | Macaulay minor |
|---:|---:|---:|---:|---:|---:|---:|
| 257 | 3 | 255 | 1024 | 229 | 2024 | 201 |
| 257 | 5 | 2 | 1024 | 160 | 2024 | 40 |
| 257 | 7 | 255 | 1024 | 47 | 2024 | 107 |
| 193 | 3 | 126 | 1024 | 59 | 2024 | 148 |
| 193 | 5 | 67 | 1024 | 82 | 2024 | 97 |
| 193 | 7 | 126 | 1024 | 97 | 2024 | 96 |
| 97 | 3 | 27 | 1024 | 91 | 2024 | 41 |
| 97 | 5 | 70 | 1024 | 87 | 2024 | 78 |
| 97 | 7 | 27 | 1024 | 86 | 2024 | 11 |

A selected primitive residue $z$ with $z^{16}=-1$ gives the reduction map $\mathbb Z[\zeta]\to\mathbb F_p$. The denominators $\zeta^j+\zeta^{-j}$ are units at the selected place, since their residues are nonzero for odd $j$. The rank-1024 pivot-column submatrix lifts to an invertible submatrix over the localization at that place. Its unit determinant ensures that the free-coordinate kernel basis lifts integrally there and reduces to the computed basis. Expanding the vanishing constraints to all eight conjugate tuples makes the kernel Galois-stable. For each free basis vector, uniqueness once its rational free coordinates are fixed makes all its coordinates rational. A nonzero Macaulay minor modulo any of these primes therefore gives the stated full rank over $\mathbb Q$.

In particular, writing $F_i^{[12]}$ for the degree-12 top parts of the rational jet polynomials, there are rational homogeneous degree-9 forms $G_{ji}$ such that

$$
 x_j^{21}=\sum_i G_{ji}(x) F_i^{[12]}(x)\quad (j=1,2,3,4).
$$

Thus the top forms have no common nonzero zero over any extension of $\mathbb Q$. Over $\mathbb R$, choose $j$ attaining the largest absolute coordinate. This gives $\max_i|F_i^{[12]}(x)|\gg \|x\|_\infty^{12}$. Lower-degree pieces are $O(\|x\|_\infty^{10})$, so the same lower bound holds for the full polynomials when the norm is sufficiently large. A fixed coordinate sign flip preserves total parity, the jet order ideal and the ideal-rank assertion. The last two coordinates can be permuted because their weights are equal.


## Exact exponent checks

For dimension $j$ in 2 through 5, put $e=6-j$, $u_j=(1-v_j)11/12$, and use the proposed upper bounds $\delta_j$ shown below. The replay verifies $e[(u_j+12v_j)^j-(12v_j)^j]\delta_j^j>1$ by clearing the denominator $240000^j$ and comparing unsigned 128-bit integers.

| $j$ | $v_j$ | $\delta_j$ | Inequality left side, rounded |
|---:|---:|---:|---:|
| 2 | $1/2$ | $210/1000$ | 1.00725625 |
| 3 | $13/20$ | $177/1000$ | 1.01478065 |
| 4 | $3/4$ | $165/1000$ | 1.02909698 |
| 5 | $4/5$ | $166/1000$ | 1.01958503 |

Using the separate dimension-one estimate $\delta_1\le (12/11)/5=12/55$, the envelope of these upper bounds running from dimension five down to dimension one has sum at most $(.219+.210+.177+.166+.166)=.938<.94$. The finite replay checks the exponent arithmetic after the geometric and weighted Hilbert bounds are supplied.


## Extending the profile below the linear prime scale

Keep the same four-representative profile and the box $|x_i|\le BN$ from the companion proof. For $p\ge bN^\gamma$ with $\gamma>1/2$, normalize the two depth-one representatives $x_3,x_4$ to their least absolute residue classes modulo $p$. This preserves the required signs up to the allowed signing, the distinct root pairs and all congruences, and cannot increase the input box. The two deeper coordinates are left intact. The hyperplane stopping rule still gives boundedly many primes, since each prime divisor counted in a norm of size $N^{O(1)}$ is at least $bN^\gamma$. There are a bounded number of normalized tuples per such prime, because $p^2,p^3\gg N$ and the remaining two coordinates are canonical. Returning to unrestricted depth-one representatives costs at most $O_{b,B}(N^{2(1-\gamma)})$ per tuple.

The pointwise estimate $p\ll_B N^{12/11}$ is unchanged. Only the quotient coordinates change weight, from 1 to $\ell=12-11\gamma$. For fractions $w_j=(.48,.65,.74,.79)$ of the weighted budget spent in that block, take $v_j=w_j/\ell$ and $u_j=(1-w_j)11/12$. The same mixed-degree lower bound then applies. The replay verifies $e[(u_j+12v_j)^j-(12v_j)^j]\delta_j^j>1$ exactly for both rows below, using $e=6-j$ and the displayed rational choices.

| $\gamma$ | $\ell$ | $(\delta_2,\delta_3,\delta_4,\delta_5)$ | Envelope ceiling | Consequence |
|---:|---:|---|---:|---|
| $99/100$ | $111/100$ | $(.220,.189,.177,.180)$ | $.989$ | $O_{b,B}(N^{.990})$ normalized observations or distinct primes |
| $124/125$ | $136/125$ | $(.218,.187,.175,.177)$ | $.978$ | $O_{b,B}(N^{.995})$ unrestricted observations, including the loss $.016$ |

Both bounds refer to the full $(3,2,1,1)$ profile and allow the same fixed $b,B$. Moderate fractions in the second block make the inequalities strict even after lowering the prime cutoff. [Companion proof of the quotient-coordinate Hilbert bound](abc_hensel_3211_profile.md)

```sh
c++ -O3 -std=c++17 -Wall -Wextra -Werror abc_weighted_jet_rank_verify.cc -o /tmp/abc-weighted-jet
/tmp/abc-weighted-jet 257
/tmp/abc-weighted-jet 193
/tmp/abc-weighted-jet 97
```
