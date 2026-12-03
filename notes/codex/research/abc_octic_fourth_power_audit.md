# The fourth-power-free sieve for the consecutive-seed octic

Work note, 2 December 2026. This is a separate consequence of the weighted determinant calculations in `abc_octic_square_ranges.md`, ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Put
$$
 h(c)=c^8-32c^6+160c^4-256c^2+128.
$$

**Proposition.** The odd seed inputs $c=2t+1$ for which $|h(c)|$ is fourth-power-free have natural density
$$
 D_4=\prod_{p\equiv\pm1\ (32)}(1-8/p^4),\qquad
 0.9999911979853285565<D_4<0.9999911979853285593.
$$
This is a full limiting density for the fourth-power condition. It leaves large primes of exact valuation 2 or 3 in the squarefree-value problem. The subscript here indicates a power exponent only; $W_4=1$ requires squarefreeness at all four transfer layers. No priority claim is made.

The external ingredient is the general weighted affine counting theorem in OpenAI's manuscript, together with the inspected arguments for paired analytic boxes, dimension cuts, lattice grouping, and weighted Hilbert coefficients. The released octic endpoint itself is sixth-power-freeness. We give new parameter choices and control on the fiber dimension here. This specialization has a separate [source-level peer review](abc_octic_fourth_peer_review.md) and [Lean verification of its finite parameter inequalities](OcticFourthParameters.lean). An end-to-end formalization of this specialization remains open. [External manuscript, §§3–7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf) · [Released endpoint scope](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/020.md)

### Geometry and the two ranges

For a dyadic shell $X<c\le2X$ and a dyadic prime interval $P\le p\le2P$, let $\eta=\log P/\log X$. If $p^4\mid h(c)$ and $p>X$, then $p\ll X^2$. The same unramified degree-one prime in the full octic field now satisfies $\mathfrak p^4\mid(c-\vartheta)$. Balancing its generator and clearing class representatives with a fixed multiplier gives
$$
 a_i^4b_i=c-\vartheta_i,\qquad U\ge\eta/8,\qquad V\ge1-\eta/2,
$$
where $U,V$ bound coordinates in the two integral blocks. Fix one point per input. Fixed $a$ costs at most eight inputs since selected $p$ is determined by the norm and $p^4>X$. Fixed $c$ costs one. The proofs of balanced factorization, paired charts, cuts and selected-pair Hilbert formula used in `abc_octic_square_ranges.md` allow any positive integral product exponent $k$. For this argument substitute $k=4$ throughout, while the number of conjugate products remains eight.

1. For $1\le\eta\le1.08$, use *one* numerical choice across the band. Upper exponents $(\eta_+,b_+)=(1.08,4)$ bound the block coordinates. In the notation of the source take $m=0.66$, $w=m/7$, $t_*=0.29$, $\tau=10^{-6}$. The bicone has six relations of bidegree $(4,1)$, giving
   $$
   H(t)=\sum_{j=1}^7\binom8j\binom6{j-1}4^{j-1}t^j,\quad H_a=H-tH'/8,\quad H_b=H'/8 .
   $$
   The left-to-right ratios of the two conditions (5.2) exceed $1.0724$ and $1.5495$. After the two cuts, the mixed components have dimension eight and their additional equation has both bidegrees positive. All other components have dimension at most seven. Remove the infinite $a$-fibers whose base dimension is at most six, exactly as in the lower-band proof in `abc_octic_square_ranges.md`. This costs $O(X^{6U})$ per paired box. The remaining positive-dimensional subvarieties with $c$ nonconstant have full-dimensional $a$-image, so for dimensions $j=2,\ldots,7$ a choice of $j$ independent $a_i$ implies $D\ge V$ in the selected-pair Hilbert formula. For $j=8$ mixedness gives $D\ge U+V$. In dimension one, use $\delta_1=U$. With $T_0=4U+V$, the other thresholds are
   $$
   \delta_j=U(V/T_0)^{1-1/j}\ (2\le j\le7),\qquad
   \delta_8=UV/(T_0^7(U+V))^{1/8}.
   $$
   Group $s$ contains $O(X^{m-8s})$ paired boxes with $U=u+s+\tau,V=v+s+\tau$, $u=(\eta_+-m)/8$, $v=(b_+-m)/8$. Here $v>u$ and each $\delta_j$ is $U$ times an increasing function of $V/U$ bounded by one. Adding $s$ to both weights therefore adds at most $s$ to each threshold or running maximum. The rigorous upper exponent including $8\tau$ is $0.98253906$ before the arbitrary epsilon from affine counting.

2. For $1.08\le\eta\le2+O(1/\log X)$ apply the affine theorem directly without any archimedean cut. On a $j$-dimensional nonconstant subvariety, $2\le j\le8$, the selected-pair calculation gives $D\ge\min(U,V)$, independent of any fiber removal. Dimension one has $\delta_1=U$ because fixed $a$ costs only eight selected inputs. Dimension nine is the full variety; retaining all eight pairs with one free index gives the elementary monomial construction of `abc_octic_square_ranges.md`. For power 4 its constrained exponents use $r_i<4$ when $t_i>0$, so
   $$
   \delta_j={UV\over(T_0^{j-1}\min(U,V))^{1/j}}\ (2\le j\le8),\qquad
   \delta_9=((UV)^8/T_0^7)^{1/9}.
   $$
   For each fixed cell $[l,r]$ take $U=r/8$, $V=1-l/2$. The last cell allows $p\ll X^2$ via its fixed implied coordinate constant. The following entries are upward-rounded bounds for the sum of the running maxima, before the free epsilon.

| Lower exponent | Upper exponent | Rigorous upper count exponent |
|---:|---:|---:|
| 1.080 | 1.090 | 0.99772049 |
| 1.090 | 1.115 | 0.99802215 |
| 1.115 | 1.150 | 0.98942961 |
| 1.150 | 1.200 | 0.97550536 |
| 1.200 | 1.300 | 0.96291502 |
| 1.300 | 1.500 | 0.94732812 |
| 1.500 | 2.000 | 0.87956194 |

Thus $O(X^{0.999})$ dyadic-shell inputs have $p^4\mid h(c)$ for some $p>X$. The $O(\log X)$ dyadic prime bands are absorbed by the available margin; for the global boxes one may also select over the entire fixed cell at once. For $Y<p\le X$, unique Hensel lifting at the two split classes gives a total $O(X/Y^3+X/\log X)$ by summing $8(X/p^4+1)$. No non-split prime divides an odd octic value. Summing dyadic shells, then sending $Y\to\infty$, gives zero upper density for the tail. For fixed $Y$ the Chinese remainder theorem on $t$ gives exactly the finite product since $c=2t+1$ is invertible as a variable modulo each odd $p^4$. This proves the proposition.

The product through $10^6$ is $0.99999119798532855926292383244\ldots$, and omitting the remaining factors changes it by at most $8/(3\cdot10^{18})$ by integral comparison. Run `python3 -B abc_octic_fourth_check.py` with `abc_octic_determinant_check.py` in the same directory. It verifies the real-determinant input and all eight cases using rational arithmetic; radicals are rounded up and certified by integer powers.
