# A single real cut and integral line slices at the lower end

3 December 2026. For the odd input $X<c\le2X$ and the octic $h(c)=c^8-32c^6+160c^4-256c^2+128$, the number of inputs with $q^2\mid h(c)$ for some integer
$$
 X^{0.99}\le q\le X^{1.0048}
$$
is $O(X^{0.99999})$. This is a fixed-layer one-parameter estimate. It extends the earlier lower square-divisor band ending at $X^{1.001}$. The proof uses the first bihomogeneous determinant in OpenAI §5, the paired integral lattice grouping in §6, and the one-dimensional instance of the generic affine theorem in §3. It replaces the second bihomogeneous cut and the subsequent high-dimensional affine counting by line slices. It does not settle the central large-prime tail. The source's formal endpoint does not include this specialization.

The number field used here is $K=\mathbb Q(\zeta_{32})^+$, with eight distinct conjugates $\vartheta_i$ of a root. As in the previous note, fix one representative per selected input. Each $q$ chooses an ideal $\mathfrak a$ of norm $q$ supported on at most one split prime over each divisor $p\mid q$. For each of finitely many fixed ideal representatives $J$ take $(\alpha)=J\mathfrak a$, balanced by a unit. With a fixed multiplier $\mu$, $\alpha^2\beta=\mu(c-\vartheta)$. Its conjugates can be written $a_i^2b_i=c-\vartheta_i$ after fixed linear scalings. A fixed left coordinate vector determines $\mathfrak a$, and $c-c'\in\mathfrak a^2$ forces $q^2\mid c-c'$. The shell has length smaller than $q^2$ throughout the ranges considered, so each fixed left vector costs one input.

### A counting lemma on one cut

For a fixed rectangle $l\le\log q/\log X\le r$, put $\eta_+=r$, $b_+=8-2l$. Use the paired charts of §4 with exponent $w=m/7$. Only the first inequality of the source's (5.2) is needed:
$$
 w^7 H(t)>[9(\eta_++b_+t)/64]^8,\qquad
 H(t)=\sum_{j=1}^7\binom8j\binom6{j-1}2^{j-1}t^j.
$$
It yields one bihomogeneous equation on the direction variety, not identically zero. On the nonzero-$a$ locus of its bicone substitute $b_i=(N_0-\vartheta_i L_0)/a_i^2$, clear the monomial denominators and factor. Relevant geometric factors $F(a,N_0,L_0)$ are bihomogeneous in $a$ and in $(N_0,L_0)$: the two scaling actions preserve each irreducible factor up to scalar. Factors excluded by the nonzero open or $L_0=1$ are discarded. At the physical level these give irreducible $F(a,c,1)$, homogeneous in $a$ and of degree $s$ in $c$; the exact last degree follows since a relevant homogeneous factor is not divisible by $L_0$. An invertible linear change inside the first block preserves the first homogeneity and all degree bounds. These statements also follow directly from the first-component proof in §5; neither the saturated bidegree nor the second determinant is needed. [OpenAI, §5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/05-determinant-cuts.tex)

Write $x\in\mathbb Z^8$ for the rebased left coordinates and $A=X^U$ for their box bound up to a fixed factor. In the $(x,c)$ coordinates each relevant first-cut component has dimension eight. If it is not defined over $\mathbb Q$, its rational points lie in its intersection with a distinct conjugate, of dimension at most seven and bounded degree. The closure of the projection of that intersection to $x$ has the same upper dimension and bounded degree, hence contains $O(A^7)$ admissible $x$ by ordinary slicing. The fixed-left bound counts the inputs. A component with $s=0$ gives the same count from its left hypersurface directly. Constant $c$ costs one by selection. We may therefore take $F(x,c)$ absolutely irreducible over $\mathbb Q$, with $s\ge1$ and $c$ nonconstant.

If $s\ge2$, choose integer line coordinates
$$
 t=x_8,\qquad y_i=x_i-v_i x_8\quad(1\le i\le7)
$$
with a suitable bounded integral direction $v=(v_1,\ldots,v_7,1)$. For all but $O(A^6)$ of the $O(A^7)$ vectors $y$, the specialized plane polynomial $F(y+v't,t,c)$ is absolutely irreducible and has degree $s$ in $c$. Here and below a line with no retained inputs does no harm. To check uniformity, first work with general lines. Projection of the hypersurface on the $x$-space is generically finite, separable in characteristic zero and dominant. Its line-preimage is geometrically irreducible for a general line by successive applications of geometric Bertini irreducibility to the pullback linear system while its image has dimension at least two. The finite nonzero discriminant locus gives generic reducedness. The coefficient base of positive-dimensional $c$-fibers has codimension at least two by primitivity of $F$ in $c$, so a general line misses it; in particular this restriction has no vertical factors. Preserve total degree and the degree in $c$ on their open strata. For each fixed possible total degree, homogenized reducible plane forms are the fixed closed union of projective multiplication images for the splittings into two positive degrees. Equations of their complement test absolute irreducibility by requiring at least one of a bounded list of polynomials in the coefficients to be nonzero. After substitution the data give a nonzero polynomial condition on $(v,y)$ of uniformly bounded degree. Keep one nonzero $y$-coefficient by taking $v$ on a sufficiently large bounded integral grid, possible by the elementary polynomial zero bound. Its exceptional $y$ form a degree-bounded proper hypersurface. All constants here depend on the fixed degree bound, irrespective of coefficients. [Bertini irreducibility background, Poonen–Slavov](https://arxiv.org/abs/2001.08672)

Each bad line costs $O(A)$ by fixing the left vector along it. On a good line the integral pairs $(t,c)$ have weights $(U,1)$ and the geometric function field has degree $s$ over $\mathbb C(t)$. The functions $1,c,\ldots,c^{s-1}$ are independent over this field of rational functions in $t$. Multiplication by powers of $t$ gives the filtered Hilbert bound $H(T)\ge sT/U-O_{D,U}(1)$, uniformly in the plane curve coefficients for its fixed degree bound $D$. Thus the one-dimensional affine Theorem 3.1 gives $O(X^{U/s+\epsilon})$ points on each good line. [OpenAI, §3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/03-affine-counting.tex)

If $s=1$, then $c=P(x)/Q(x)$ with coprime homogeneous polynomials of the same degree. This degree is positive by nonconstancy, so $Q$ is nonconstant. Choose direction with $Q(v)\ne0$. All but $O(A^6)$ lines avoid the codimension-two base $P=Q=0$ and have $Q$ of positive degree. On such a line $c(t)$ is a nonpolynomial rational function over $\mathbb Q$ of bounded degree. The source's elementary uniform integral-values lemma (interpolation of coefficient heights and a nonzero resultant) gives $O(X^\epsilon)$ counted integer $t$, since $c$ is integral and $|c|\le2X$. This also covers a pure right-block component; all that was used was the bihomogeneity of $F$ before choosing the physical level. [OpenAI, §9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/build/sections/09-curves.tex)

The common bound per paired box is consequently $O(X^{(7+1/2)U+\epsilon})$. In lattice group $j$ the box count is $O(X^{m-8j})$ and $U=(r-m)/8+j+\tau$. Since $7+1/2<8$, the total exponent is at most
$$
 m+(15/2)((r-m)/8+\tau)+\epsilon .
$$
Only finitely many groups occur; dyadic divisor bands add $O(\log X)$, absorbed in the strict margins. Fixed coefficient or endpoint multiplicative constants enter the height-bound constants. Neither primality of $q$ nor any special distribution of the Hensel roots is used in this step.

### Exact parameter check

Take $t=0.068$ and $\tau=10^{-6}$ in both rectangles. The rational checker `abc_octic_square_line_cut_check.py` gives the following values.

| $l$ | $r$ | $m$ | First-cut ratio (lower decimal bound) | Exponent before final epsilon |
|---:|---:|---:|---:|---:|
| 0.99 | 1.0045 | 0.93 | 1.02133570 | 0.99985125 |
| 1.002 | 1.0048 | 0.9275 | 1.00985737 | 0.99997625 |

The rectangles overlap. The margins allow the stated $0.99999$ power-saving exponent. This is a source-level specialization, not a Lean theorem.
