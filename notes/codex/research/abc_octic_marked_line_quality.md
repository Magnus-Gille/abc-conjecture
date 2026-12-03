# The least degree of a rational abc map marking the consecutive-seed octic

Work note, 3 December 2026. A square divisor of an octic value can yield an abc triple by evaluating a fixed rational function on the input line. We determine what the polynomial degree estimate in this method can guarantee. The source curve here is the projective line parametrized by the odd integer $c$. The repository also studies marked maps on a different, elliptic, source curve.

## A real interval bound

Let $f$ be irreducible over $\mathbb Q$ with $d\ge3$ distinct real roots. Suppose a nonconstant rational map $F:\mathbb P^1\to\mathbb P^1$ over $\mathbb Q$, of degree $n$, sends all these roots into the three rational values $0,1,\infty$. Conjugacy sends all roots to the same value and gives them the same ramification index. Permute the target values to make the value zero. Let $C$ be the total ramification away from these three fibres, counted with multiplicity $e_P-1$. Write $s$ for the number of additional distinct zeros over $\mathbb C$, and $r$ for the number of them on the real projective line, including infinity if applicable. Then
$$
 n+2+2C\ \ge\ 2d+s+r.
$$

Indeed Riemann–Hurwitz gives exactly $n+2+C$ distinct points in all three fibres. The real projective line is a circle. Each of the $d+r$ open arcs between consecutive real zeros contains a pole or a nonzero critical point. In the absence of a pole the continuous function on the closed arc attains a nonzero extremum in its interior. This argument also treats the arc through infinity by a local real chart. Each arc thus needs a distinct point from the other two fibres or from the at most $C$ critical points outside the three fibres. Add the $d+s$ distinct zeros.

Necessarily $n\ge d$. If $n=d$, we obtain $2C\ge d-2$. If $d<n<2d$, the conjugate zeros are all simple, and there is at least one other zero. A real additional zero contributes twice to $s+r$ and a nonreal conjugate pair does likewise. Thus $2C\ge 2d-n$. In particular **any Belyi map with these marked roots has degree at least $2d$**. A Belyi map here means that all branch values are among the three specified rational values. For context on the general prescribed-set existence problem, see [Scherr–Zieve](https://doi.org/10.4310/MRL.2014.v21.n6.a10).

## An abc degree estimate

Write $F=P/Q$ with coprime polynomials in $\mathbb Z[c]$, and use the three values $P,Q,Q-P$ at positive integers, removing their common gcd and choosing signs and order to form a positive triple. Away from the finitely many degenerate inputs its height is comparable to $c^n$. The common gcd divides a fixed nonzero integer by the polynomial Bézout identity. Let $m$ be the number of distinct **finite** points above the three target values. The squarefree polynomial part of $P Q(Q-P)$ has degree $m$, with $m\ge n+1+C$, and contains $f$. Constants can depend on the fixed map. For a growing prime $p$ with $p^2\mid f(c)$ the evaluated radical is $O(c^m/p)$, since integer values of the other distinct polynomial factors can be bounded by their full sizes. More generally one may use any certified divisor $L$ of $|f(c)|/\operatorname{rad}f(c)$ in place of $p$, clearing fixed contents. This gives the lower guarantee $n/(m-\lambda)-o(1)$ on quality when $\log L/\log c=\lambda+o(1)$ and the denominator stays positive.

For $1<\lambda\le d-1$, this **degree-based guarantee** is at most $2d/(2d+1-\lambda)$. To check the comparison with the weaker denominator $n+1+C-\lambda$ it suffices to show
$$
 (2d-n)(\lambda-1)\le 2d C .
$$
For $n=d$ use $\lambda-1\le d-2\le2C$. For $d<n<2d$ use $2d-n\le2C$ and $\lambda-1\le d$. For $n\ge2d$ the left side is nonpositive. This bounds what the specified estimate certifies. Extra information about the prime factors, height-dependent maps and maps defined over an extension field require another argument.

For the consecutive-seed octic $h(c)=c^8-32c^6+160c^4-256c^2+128$, the roots are $1/\cos((2j+1)\pi/16)$ for $0\le j<8$. They constitute the Galois orbit generating the real subfield of the 32nd cyclotomic field. More generally the same description with $16$ replaced by $2d$ holds for the homogeneous reciprocal Chebyshev polynomials of dyadic degree $d\ge4$. The map
$$
 F(c)=T_d(1/c)^2
$$
has degree $2d$, sends all marked roots to zero, and has branch values in $0,1,\infty$. The critical values of $T_d$ are in $\{-1,1,\infty\}$, and squaring adds only $0,\infty$. Infinity maps to 1 for these even $d$, so the finite support has size $2d+1$. In the octic case the numerator is $h(c)^2$ and the denominator $c^{16}$. Thus the bound $16/(17-\lambda)$ is attained **as the guarantee from degree and that saving**. A single prime square necessarily has $\lambda\le4+o(1)$, fully covered already by the interval argument.

A [sharper octic equality-case proof](abc_octic_degree_eight_extremal.md) gives $m\ge13$ when $n=8$. This extends the optimality to the whole physically possible saving $1<\lambda\le8$, including all repeated prime mass in $h(c)$. For $8<n<16$ the preceding comparison already works up to $\lambda=8$. The [explicit classification on the project's existing factors](abc_dyadic_line_unit_equations.md) identifies which maps give the same support.

The pinned Lean file checks the general comparison assuming the two geometric inequalities, and the degree-16 homogeneous identity in its affine chart. The real interval and Riemann–Hurwitz arguments are given above. From the repository's formal directory, run the following command. [Lean source](MarkedLineQuality.lean)

    lake env lean ../notes/codex/research/MarkedLineQuality.lean
