# Exact integer hit threshold for consecutive seeds

3 December 2026. For consecutive seed $(t,t+1,2t+1)$, write $c=2t+1$, $P_n=t(t+1)c\prod_{j=1}^{n-1}|d_j|$, $R_n=\operatorname{rad}P_n$, and $D_n=P_n/R_n$. The exact strict hit criterion above an explicit height is

$$
 R_n<c^{2^n}\quad\Longleftrightarrow\quad 4D_n>c
 \qquad \left(c>\frac{4^n+2}{6}\right).
$$

For $n=4$ the same equivalence holds for all positive $t$ except $t=2$ and $t=16$. Both are actual hits with $4D_4<c$. A direct finite check through $t=21$ verifies the exceptions using integer trial division.

For $j\ge1$ choose the signed polynomials $E_1(c)=c^2-2$ and $E_{j+1}=2E_j^2-c^{2^{j+1}}$, so $|E_j(c)|=|d_j|$. Put $x_j=E_j(c)/c^{2^j}$. Then $x_1=1-2/c^2$, $x_{j+1}=2x_j^2-1$, and $|x_j|\le1$. The nonnegative deficit $u_j=1-x_j$ satisfies

$$
 u_{j+1}=4u_j-2u_j^2\le4u_j,\qquad u_j\le\frac{4^j}{2c^2}.
$$

In the claimed range these lower bounds and $1-1/c^2$ are positive. Their product is at least one minus the sum of their deficits. Since $t(t+1)c=(c^3-c)/4$, this gives

$$
 \frac c4-\frac{4^n+2}{24c}\le\frac{P_n}{c^{2^n}}<\frac c4.
$$

The left side exceeds $c/4-1/4$. For odd $c$ the fractional part of $c/4$ is at least $1/4$, so $P_n/c^{2^n}$ and $c/4$ have the same floor. An integer exceeds $P_n/c^{2^n}$ exactly when it exceeds $c/4$.

If $P_n$ is cubefree, $D_n$ is exactly the square root of the largest square divisor of $P_n$. Where the threshold criterion applies, a cubefree input is a hit exactly when some integer $q>c/4$ satisfies $q^2\mid P_n$. If there is exactly one repeated prime and its valuation is two, the comparison is just $p>c/4$. Thus when $c>4$ and the threshold criterion applies, a hit outside the full-product large-prime-square event requires either at least two distinct repeated primes or a cube divisor. These refinements compare the full radical and the sizes of divisors, while the power-saving exceptional count in the [hit-band argument](abc_w4_single_cut_hit_corollary.md) still uses quantitative information on the octic.


`ExactConsecutiveHit.lean` kernel-checks the abstract integer equivalence, the explicit depth-four polynomial height bracket, and the composition using the transfer product formula as an input. It applies for $c>43$ and odd $c$. The file uses only Mathlib and was replayed with Lean 4.32.2. The handwritten recurrence proof gives the all-depth statement. The finite exceptions use the trial-division verifier below.

```sh
python3 abc_w4_exact_hit_verify.py
# From the repository formal/ directory:
lake env lean ../notes/codex/research/ExactConsecutiveHit.lean
```
