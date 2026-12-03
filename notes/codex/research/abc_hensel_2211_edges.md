# The four-root profile with two square divisors

Use the octic, signs, eight conjugate tuples and ordered data of the [four-root profile note](abc_hensel_3211_profile.md). Replace its exponents by $(2,2,1,1)$. For any fixed $b,B>0$, the number of these tuples with $|x_i|\le BN$ and $p\ge b N^{1.137}$ is $O_{b,B}(N^{0.998})$. For $p>C_B N^{6/5}$ a separate argument gives $O_{B,\epsilon}(N^{1/4+\epsilon})$. There are no such tuples with $p>C'_B N^{5/4}$, for sufficiently large $N$. The full interval immediately above the linear prime scale remains open for this profile.

**Degree five and order four.** For weights $(2,2,1,1)$ take odd polynomials of degree at most five, of weighted Hasse order at least four at the eight conjugate tuples. Opposite points determine one another for odd as well as for even polynomials. For each of the three label assignments, the jet matrix at 257 has rank 64 in 80 columns, giving 16 integral characteristic-zero solutions after lifting as in the four-root note. Their degree-five forms times the degree-three monomials span all degree-eight forms (rank 165). Therefore they have no common projective point at infinity. Off a finite set at least one of the full functions $F_i(x)$ is nonzero and is divisible by $p^4$. This gives the pointwise upper bound $p\ll_B N^{5/4}$. Fixed exceptional integer tuples permit only finitely many primes.

On a cell $N^\lambda\ll p\ll N^a$, take weights $a$ on $(x,p)$ and $b'=5-4\lambda$ on the sixteen integers $F_i(x)/p^4$. The same mixed graph proof applies, substituting degree five for twelve, and retaining the hyperplane stopping rule, the codimension bound $e\ge6-j$ and $\delta_1\le a/5$. For $2\le j\le5$ use
$$
 \delta_j^j(6-j)((u+5v)^j-(5v)^j)>1,
 \qquad b'v\in\{.48,.65,.74,.79\},\qquad au=1-b'v
$$
with the successive fractions matched to $j$. For $\lambda=i/1000$, $a=(i+1)/1000$, $1137\le i<1250$, rounding each upper parameter up to the nearest strict thousandth gives maximum running sum $2489/2500=.9956$, on the first cell. The free determinant epsilon and fixed endpoint constants fit in the stated exponent. [Exact rank and exponent verifier](abc_hensel_2211_edges.py) · [Affine counting theorem used via the mixed graph proof](abc_hensel_3211_profile.md)

**Degree six and order five.** The even space gives a full-row-rank $120\times130$ jet matrix, hence ten lifts. Their leading sextics need not have empty simultaneous zero set on $\mathbf P^3$. Restrict instead to $x_4=x_1+2x_2+3x_3$. Multiplying the restricted sextics by all quadratic monomials spans the 45-dimensional degree-eight space in three variables in every label assignment. Thus the original projective common zero locus at infinity is finite: any positive-dimensional projective subvariety would intersect this hyperplane. The common affine zero locus in the four inputs consequently has dimension at most one. For $p>C_B N^{6/5}$ all ten functions must vanish identically at the input, by their $p^5$ divisibility and size. There are finitely many fixed curves and points. A rationally defined component in a rational hyperplane permits only finitely many primes by the orbit-span norm argument in the linked four-root proof. A geometrically integral nondegenerate curve in affine four-space has degree at least four. A generic fixed rational linear projection to the plane is birational and preserves its degree (the centre at infinity avoids the curve and a general secant); the finite exceptional points and fibres have bounded size. Bombieri–Pila therefore gives $O_\epsilon(N^{1/4+\epsilon})$ projected integral points after clearing fixed coordinate denominators. A curve defined only over a proper number field contributes finitely many rational points via a conjugate intersection. Each observed tuple admits only a bounded number of primes in the indicated range, since $h(x_1)$ is a nonzero integer bounded polynomially in $N$. [Bombieri–Pila](https://doi.org/10.1215/S0012-7094-89-05915-2)

## A top-dimensional limitation at the linear scale

At $p\asymp N$ consider a finite set of integral quotient coordinates $F_i(x)/p^{t_i}$, with ordinary numerator degrees $d_i$ and their naive positive integral archimedean weights $w_i=d_i-t_i$. All have weighted order $t_i$ at each orbit point. Give the original coordinates of $(x,p)$ weight one. Set $\tau=\max_i t_i/w_i$. Consider a sufficiently divisible weighted degree budget $M$. Clear all denominators by $p^{\tau M}$, using a homogeneous coordinate $z$ to homogenize the numerators to degree $(1+\tau)M$ on $\mathbf P^5$. Every section thus obtained has weighted order at least $\tau M$ at the eight points in $p=0$, with weights $(2,2,1,1,1)$ in the five affine coordinates. Indeed each extra denominator-clearing factor of $p$ contributes exactly one to this order. The map given by these sections is birational onto its image because the original affine coordinates are included.

If this section system has only finitely many base points, five general members meet properly. At every orbit point, substitution of squares in the first two local coordinates is finite flat of rank four. The substituted ordinary orders are all at least $\tau M$, giving local intersection length at least $(\tau M)^5/4$ before substitution. General linear sections of the image away from the base count its degree. Hence its projective degree is at most
$$
 M^5((1+\tau)^5-2\tau^5).
$$
A sufficiently divisible Veronese is generated in degree one, so its projective degree divided by $5!M^5$ gives the leading weighted Hilbert coefficient. The affine counting theorem's top-dimensional parameter must satisfy
$$
 \delta_5 \ \ge\ \bigl(\max_{t\ge0}((1+t)^5-2t^5)\bigr)^{-1/5}
 =\left(\frac{2}{(2^{1/4}-1)^4}\right)^{-1/5}>0.229.
$$
The maximum follows by a derivative, and its value is less than $1561$. Five running maxima are each at least $\delta_5$. These finite-base-locus quotient graphs with naive weights cannot supply an exponent below one at the linear scale, even if all pure and mixed image degrees are used.

For $\tau\le5$ the obstruction survives possible positive-dimensional base components. Enlarge the space to all homogeneous sections of degree $D=(1+\tau)M$ and weighted order $T=\min(\tau M,4D/5)$, with $M$ divisible enough. This larger system has finite base locus. To verify this, use the degree-five/order-four lifted forms above, homogenized in $z,x$, as well as all forms $p^4 L$ for linear $L$ in all six homogeneous coordinates. Their base is contained in $p=0$, and on that hyperplane the degree-five system has finite base. Their products of degree $T/4$, multiplied by arbitrary forms to reach degree $D$, are in the larger system and still have finite base. The smaller weighted Hilbert leading coefficient cannot exceed that of the enlarged Veronese: restriction spaces multiply, and any linear combination of weighted monomials at level $nM$ is an element of the corresponding larger section space at $nD,nT$. Equivalently compare the dimension of powers of the smaller and larger degree-$M$ systems, using generation for the smaller Veronese. The same proper-intersection argument applied to the larger system bounds degree by $D^5-2T^5$. If $\tau\le4$, the preceding numerical bound applies. If $4\le\tau\le5$ the bound divided by $M^5$ is at most
$$
   6^5\left(1-2(4/5)^5\right)<2681<5^5.
$$
This proves $5\delta_5>1$ for every such collection with $\tau\le5$, including the two explicit systems here even together. At $p\asymp N$ direct prime counting already gives $O(N/\log N)$ tuples; the determinant obstruction concerns the exponent at this scale and the attempt to extend a power saving to $N^{1+o(1)}$ and a fixed open power interval. Systems with $\tau>5$ and positive-dimensional base loci, different archimedean weights, lower-dimensional arithmetic restrictions and other counting methods are outside this obstruction. The preceding rank tests are finite certificates; the asymptotic arguments use the stated geometric and counting theorems.

**One triple and three simple roots.** The same separate calculation with weights $(3,1,1,1)$, degree four and weighted order three gives a full-row-rank $40\times46$ jet matrix. Six leading forms times all degree-five monomials span all 220 degree-nine forms. The three equal weights and the sign choices leave only one labelling. Thus $p\ll_B N^{4/3}$ and the mixed graph applies with $b'=4-3\lambda$, degree four in place of five. On thousandth cells from $1.222$ up to $4/3$, using the same four fractions and truncating the last cell at $4/3$, the maximum running sum is $2479/2500=.9916$. This gives $O_{b,B}(N^{0.995})$ ordered tuples for $p\ge bN^{1.222}$. The count of the entire triple-and-three-simple profile above a constant times $N$ is still open. [Exact verifier for both profiles](abc_hensel_2211_edges.py)

**Pointwise interpolation barriers without a base-locus assumption on the attempted cut.** If a single nonzero polynomial of degree $D$ has weighted order $T$ at all eight labelled tuples, the verified finite-base systems supply three auxiliary hypersurfaces for the local Bézout argument of the four-root note. For $(2,2,1,1)$ this proves
$$
 D/T\ \ge\ (8/4)(4/5)^3=128/125.
$$
For $(3,1,1,1)$ it proves
$$
 D/T\ \ge\ (8/3)(3/4)^3=9/8.
$$
Only the three testing hypersurfaces need a common finite base locus; the attempted polynomial is arbitrary. This specifically obstructs forcing $p^T\mid F(x)$ and $|F(x)|<p^T$ uniformly by degree alone in the missing lower subranges. The counting conclusions above use nonzero integer quotients and therefore do not require individual vanishing.

The finite-base-locus graph calculation also explains why discarding simple representatives does not directly cure the top-dimensional bound. For $r-1$ distinct signed input coordinates, one prime coordinate, and eight distinct tuples with Hasse weights $w_1,\ldots,w_{r-1}$, put $g=8/\prod_i w_i$. Provided $g>1$, the same argument gives
$$
 r\delta_r\ge r\left[\frac{g}{(g^{1/(r-1)}-1)^{r-1}}\right]^{-1/r}.
$$
For $(2,2,1,1),(2,2,1),(2,2)$ the numerical lower bounds are respectively $1.1489$, $1.2244$, and $1.3231$. For $(3,1,1,1)$ the lower bound is $1.4752$. For $(3,2,1)$ the corresponding bound is only $0.6651$; the independently verified three-root estimate is consistent with it. [Three-root profile](abc_octic_profile_321.md)

**Modular stress test.** Running the standard-library verifier with `--prime 97`, `--prime 193` or `--prime 257` reproduces the certificates. At 193 the hyperplane with coefficients $(1,2,3)$ gives rank 44 instead of 45 for the label with second coordinate 7. The alternative hyperplane $(1,2,4)$ restores all 45 dimensions. The fixed $(1,2,3)$ certificate at 97 or 257 already proves its characteristic-zero assertion.

There is a geometric reason to inspect positive-dimensional bases in higher-order experiments. If a degree-$d$, order-$t$ system in the four $(2,2,1,1)$ variables had only finitely many projective base points, four general sections would meet properly, giving $d^4\ge 2t^4$ by the same local intersection bound. For example, degree seven and order six violate this inequality, since $2401<2592$. Every such system necessarily shares a positive-dimensional component in its projective base locus. Disposing of that component arithmetically would be a different step from the finite-base argument.
