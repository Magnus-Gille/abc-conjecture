# Two partial cube-divisor ranges for the consecutive-seed octic

Work note, 2 December 2026. For odd $X<c\le2X$ and $h(c)=c^8-32c^6+160c^4-256c^2+128$ there are $O(X^{0.9992})$ inputs with $q^3\mid h(c)$ for some integer $X^{0.98}\le q\le X^{1.02}$, and $O(X^{0.996})$ inputs with $q^3\mid h(c)$ for $q\ge X^{1.84}$. Fixed multiplicative constants in the endpoints are harmless. Thus the cubic-free core, the integer $u$ in the unique expression $|h(c)|=u q^3$ with $u$ cube-free, satisfies $u/c^{62/25}\to\infty$ in probability. Exact cubic prime multiplicities can still affect the squarefree-value density in the sizeable interval $X^{1.02}<p<X^{1.84}$. Exact square multiplicities have the wider unresolved interval in `abc_octic_square_ranges.md`.

The ideal selection, change to balanced integral blocks $a,b$, affine theorem, and the weighted Hilbert arguments are as in `abc_octic_square_ranges.md`, now taking $k=3$. For composite $q$ form the ideal with exponents $v_p(q)$ at the unique prime over each divisor $p$ containing $c-\vartheta$; every $p$ is unramified and of degree one. Its norm is $q$. For a fixed ideal-class representative $J$, a fixed left block $a$ determines the entire ideal $\mathfrak a=(\alpha)J^{-1}$. If two inputs $c,c'$ correspond to it, their difference belongs to $\mathfrak a^k$. For each prime $p\mid q$, its selected prime $\mathfrak p$ is unramified, so $v_{\mathfrak p}(c-c')=v_p(c-c')\ge k v_p(q)$. Thus $q^k\mid c-c'$, yielding at most one shell input when $q^k>X$. This works for composite $q$ and all earlier powers, and sharpens the harmless $8^{\omega(q)}$ norm-only bound in the earlier notes. Exactly one representative is used per input. [Generic weighted affine source, §§3–7 and 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

### Lower band

For the paired cut use $\eta_+=1.02,b_+=5,m=0.795,w=m/7,t_*=0.134,\tau=10^{-6}$. The two determinant ratios are respectively above $1.04609$ and $1.18269$. The fiber discard, mixed top-dimensional bound, and other dimensions apply without a change: $D\ge V$ below the top, $D\ge U+V$ at dimension eight, $\delta_1=U$. The rational checker gives the resulting total exponent at most $0.99895805$ before the external epsilon and dyadic summation. To include $X^{0.98}\le q<X$, use the independently obtained parameter rectangle $\eta_+=1.02$, $b_+=5.06$, $m=1589/2000$, $t_*=17/125$. The first two determinant ratios now exceed 1.00227487 and 1.14297533, and the same count including $8\tau$ is at most 0.99913335. The modulus $q^3$ remains larger than $X$ throughout this wider interval.

### Upper band

No paired cut is needed. Take $U=\eta_+/8$, $V=1-3\eta_-/8$ on the finite cells below. The dimension 2 through 8 estimates need only the general selected-pair result $D\ge\min(U,V)$, and dimension 9 is the elementary monomial construction. Thus
$$
 \delta_j=UV/[(3U+V)^{j-1}\min(U,V)]^{1/j},\qquad
 \delta_9=[(UV)^8/(3U+V)^7]^{1/9}.
$$
For curves use Proposition 9.2 of the source with $g=(d-1)(k-1)=14$. Its proof uses the fixed-$a$ and fixed-$c$ alternatives, block size bounds, and the distinct conjugates. For a nonlinear $a$-image, or projection of degree at least two to a line, two independent families of functions give $\delta_1\le U/2$. For a rational line parameter $s$ with a nonpolynomial rational coordinate, the resultant/divisor lemma of §9 and the fixed-$a$ bound give $O(X^\epsilon)$ points. Otherwise $a_i=r_i s+q_i$ with all conjugate slopes nonzero, all $b_i$ are polynomial and $(s+q_i/r_i)^3\mid c(s)-\vartheta_i$ with eight distinct roots of the linears. Thus $\deg c\ge17$ by counting zeros in the derivative, and $\deg b_i\ge14$. Independent families $s^j b_i^m$ for $0\le j<14$ give the second curve bound. Together these alternatives give $\delta_1=\max(U/2,\min(U,V/14))$ or the negligible exceptional intersection. This proof does not invoke the source's quartic-only exceptional quintic step.

| Lower exponent | Upper exponent | Rigorous bound before final epsilon |
|---:|---:|---:|
| 1.84 | 1.846 | 0.99561348 |
| 1.846 | 1.866 | 0.99306228 |
| 1.866 | 1.91 | 0.98091333 |
| 1.91 | 2 | 0.95085803 |
| 2 | 2.1 | 0.88359388 |
| 2.1 | 2.3 | 0.84830322 |
| 2.3 | 8/3 | 0.72747362 |

The height of $h(c)$ bounds $q\ll X^{8/3}$, and $8-3(1.84)=62/25$ gives the core consequence on dyadic shells. Run `python3 -B abc_octic_cube_check.py` with `abc_octic_determinant_check.py` beside it. This is a source-level specialization, not part of the cited formal endpoint.
