# Hit comparison with the integral line-slice bound

3 December 2026, ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. This uses the single-cut line-slice proof in the companion note `abc_octic_square_line_cut.md`. Read the [widened lower-band argument](abc_w4_hit_power_saving.md) for the comparison with the existing two-determinant input. The first- and second-layer polynomials and the octic are $f(c)=c^2-2$, $g(c)=(c^2-4)^2-8$ and $h(c)=2g(c)^2-c^8$.

For $X<t\le2X$, set $c=2t+1$, let $B$ be the event of an odd prime $p>c/4$ with $p^2\mid f(c)g(c)h(c)$, and let $G_L$ mean that every layer prime $p\le L$ passes the square test. Then $B\subseteq\{\mathrm{hit}\}$ and the new estimates are

$$
 \#(\{\mathrm{hit}\}\setminus B)=O(X^{0.99525}),\qquad
 \#\{W_4=1\}+\#(\{\mathrm{hit}\}\cap G_{X^{0.99}})
    =D_4^{\mathrm{loc}}X+O(X^{0.99525}).
$$

Here a hit still means $R_4<c^{16}$. The central range of large octic prime squares remains outside these bounds. The single-cut proof depends on the external generic affine counting theorem and earlier determinant infrastructure, in addition to geometric Bertini. The comparison and clipping argument below are elementary once these quantitative bridge bounds are supplied. [OpenAI, §§3–6 and 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf) · [Poonen–Slavov, Theorem 1.5](https://arxiv.org/abs/2001.08672)

## Bridge at both degrees four and eight

Use an input shell $N<c\le2N$ and the square-prime band $N^{199/200}\ll p\ll N$, with fixed constants. For the degree-$d$ polynomial, $d=4$ or $8$, choose $k=2$ in the arithmetic equation. The coordinate upper weights are $\eta_+=1$, $b_+=d-2(199/200)$, since the balanced factor and cofactor are of sizes $p^{1/d}$ and $N/p^{2/d}$. The fixed-left count uses $p^2>N$ and simple roots modulo $p^2$. The polynomial, field and excluded primes are fixed. The following is the same line-slice reduction in either dimension.

After the first real cut and separate unimodular rebasing, each relevant geometric component gives an irreducible $F(x,c)$ of bounded degree, with $x\in\mathbb Z^d$ and $\|x\|\ll A=N^U$. It is homogeneous in $x$ because the first cut is bihomogeneous and each substituted cofactor scales with degree $-2$ in $x$. More explicitly, substitute $b_i=(N_0-\vartheta_i L_0)/a_i^2$ before clearing denominators and factoring. A bihomogeneous cut that vanished at every physical point of the torus slice $L_0=1$ would vanish on the dense $L_0\ne0$ locus by scaling the right block. The nonzero raw cut therefore remains a nonzero equation on the physical torus. Dehomogenizing the relevant factors at $L_0=1$ preserves irreducibility and their degree $s$ in $c$, since they are homogeneous before specialization and have no factor $L_0$.

A component with $s=0$ costs $O(A^{d-1})$ left vectors. If a geometric component fails descent to $\mathbb Q$, its rational points lie in a proper intersection with a distinct coefficient-conjugate component, whose left projection closure has dimension at most $d-1$ and bounded degree. This gives the same count using elementary coordinate slicing and the fixed-left estimate. A component with constant $c$ costs only one selected input. For the remaining components, the projection to left coordinates is dominant with generically finite, separable fibres. The locus of coefficient vectors where every coefficient of $F$ as a polynomial in $c$ vanishes has codimension at least two by primitivity. Discard it, so all nonempty fibres are zero-dimensional. Successive generic hyperplane pullbacks by Bertini give a geometrically irreducible curve on a general line. A general line meets the dense separable, leading-coefficient open and misses the codimension-two base locus. Therefore the restricted plane equation is irreducible as a polynomial as well. There is no vertical factor and its generic multiplicity is one.

The line direction can be chosen as a bounded integer vector $(v_1,\ldots,v_{d-1},1)$, uniformly in the equations. On the fixed generic total-degree stratum, homogenized reducible plane forms belong to a fixed closed union of projective multiplication images, indexed by degree splits. Choose a defining polynomial avoiding the generic coefficients and substitute line parameters. Also impose nonvanishing of the top and leading-$c$ coefficients on their generic strata. The resulting nonzero polynomial condition on direction and intercept has uniformly bounded degree. Keep one intercept coefficient nonzero by choosing the direction from a bounded integer grid. At most $O(A^{d-2})$ integer intercepts in the resulting parallel slicing are exceptional. Each bad line costs $O(A)$ left vectors.

For $s\ge2$ the good line carries an affine curve with integral coordinates of weights $(U,1)$, function-field degree $s$ over $\mathbb C(t)$ in the integral line parameter $t=x_d$. Independent monomials $t^j c^a$ for $0\le a<s$ give the uniform lower bound $sT/U-O(1)$ for the filtered Hilbert function. Theorem 3.1 applies with $\delta_1=U/s$, and costs $O(N^{U/s+\epsilon})$ points per good line. For $s=1$, the equation is $c=A_0(x)/B_0(x)$ with coprime homogeneous numerator and denominator of the same degree. As $c$ varies, the degree is positive. Choose a bounded integral direction with $B_0(v)\ne0$ and omit parallel lines meeting their codimension-two common zero locus. Then the denominator retains positive degree and has no cancellation along a good line. The source's uniform rational-values lemma applies and costs $O(N^\epsilon)$ points per good line. This supplies the same fixed-degree and coefficient uniformity as the octic proof.

The number of parallel lines is $O(A^{d-1})$, giving per-box exponent $(d-1/2)U+\epsilon$. The paired-lattice group uses $O(N^{m-dj})$ boxes and $U=(\eta_+-m)/d+j+\tau$. Thus the total exponent before free epsilon is $m+(d-1/2)((\eta_+-m)/d+\tau)$. The adjacent certificate uses the exact raw first-cut ratio

$$
 \frac{(m/(d-1))^{d-1}\sum_{j=1}^{d-1}\binom dj\binom{d-2}{j-1}2^{j-1}t_*^j}
      {((d+1)(\eta_++b_+t_*)/d^2)^d}>1.
$$

| Degree | $m$ | $t_*$ | Ratio lower bound | Box exponent ($\tau=10^{-6}$) |
|---:|---:|---:|---:|---:|
| 4 | 0.76 | 0.4 | 1.040476 | 0.9700035 |
| 8 | 0.9234 | 0.06708 | 1.000706 | 0.99522 |

Hence the bridge counts are $O(N^{0.9701})$ for the quartic and $O(N^{0.99525})$ for the octic, absorbing the finite dyadic intervals and choosing the free epsilon with slack.

## Hit residual and the cutoff count

On the seed shell use $U=(2X)^{199/200}$ as a cutoff for individual repeated primes. There are no $p>U$ from the three linear factors once $X$ is large. For the quadratic, $c^2-a p^2=2$ with $a\ll X^{1/100}$, so the uniform geometric spacing of positive Pell solutions gives $O(X^{1/100}\log X)$ pairs. The quartic and octic bridge bounds just established apply for $U<p\le c/4$. Thus, except on $O(X^{0.99525})$ seeds, a hit outside $B$ has all repeated primes at most $U$. The squarefull crossing estimate in the widened-band note then bounds the remaining hits by $O(X^{0.995})$ using $H=X^{1/4}$. This proves the first comparison.

To count $G_L$ for $L=X^{0.99}$, let $b_p$ be its bad indicator and $b_d=\prod_{p\mid d}b_p$ for squarefree $d$ supported in the tested primes. Expand $\prod_{p\le L}(1-b_p)$ through products $d\le B_0=X^{1/200}$. In the full expansion, group larger products by the first increasing-prime prefix exceeding $B_0$. The exact remaining factor over larger primes is bounded by one. The omitted norm is at most $\sum_{B_0<d\le B_0 L}b_d$. Each $b_d$ has at most $14^{\omega(d)}\ll_\epsilon d^\epsilon$ classes modulo $d^2$. The integer sum of the omitted terms is at most

$$
 O_\epsilon(XB_0^{-1+\epsilon}+(B_0L)^{1+\epsilon}),
$$

and the local expected sum times $X$ is bounded by its first term. The retained CRT cost is $O(B_0^{1+\epsilon})$. With $\epsilon=10^{-4}$ each of these errors is $O(X^{0.99525})$. Replacing the finite local product by $D_4^{\mathrm{loc}}$ costs $O(X/L)$. This proves the count of $G_L$ without a complete earlier-layer squarefree input. Finally a non-hit in $G_L$ with $W_4>1$ has a square prime in $(L,c/4]$. The part up to $U$ is $O(X/L+U)$ by ordinary CRT, and the rest uses the bridge. A hit with $W_4=1$ is in the first residual bound. Subtracting these two errors proves the missing-density identity. The surviving hits with larger-prime squares remain the unknown term.

## Consequence for the older-layer distribution rate

The degree-four bridge also adjoins the source's $O(N^{997/1000})$ estimate for primes $p>N$ to cover every $p>N^{0.995}$ with count $O(N^{997/1000})$. Dyadic summation gives the analogous global count for $t\le X$ and $p>X^{0.995}$, with constant changes from $c=2t+1$. The quadratic large-prime Pell count remains smaller. Thus the [quantitative W3 audit](abc_consecutive_quantitative_law.md) can take its old prime cutoff at $U=X^{0.997}$ and replace $\eta=3/1997$ by $\eta=3/1000$ in the squarefull-cap error. For the joint law of old squarefull part and later marks, retain the earlier signed-prefix proof with $L=X^{0.99}$, $B=X^{0.004}$ and $a=0.999$. The new-prefix errors are $O(X^{-0.003996}+X^{-0.005006})$, so the joint TV rate becomes $O(X^{-0.003})$. The old logarithmic moment error becomes $O_k(X^{-0.003}(\log X)^k)$. The same weighted prime-band estimates as before give positive fractional moments for $0\le s<3/5003$, using $W_3\ll X^6/p$ for a repeated prime and $p>X^{0.997}$ in the end range.
