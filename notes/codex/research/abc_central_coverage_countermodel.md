# A shell construction separating chart avoidance and private prime factors from central sparsity

Put $h(c)=c^8-32c^6+160c^4-256c^2+128$ and take odd $X<c\le2X$. There is an artificial array of positive integers $n_c$ on this shell such that:

* Uniformly $n_c/h(c)=1+O(1/\log X)$ and $n_c\equiv h(c)$ modulo every fixed positive integer for all sufficiently large $X$. All exact valuations at primes $\le\log\log X$ agree. Every prime factor lies in the same split classes $\pm1\bmod32$ as for the octic.
* A positive proportion of inputs have **distinct** designated central primes $p_c\in[X^2,2X^2]$ with $v_{p_c}(n_c)=2$. Each modified input also carries a globally private odd prime of valuation exactly one within the shell.
* Given any fixed $0<\eta<1$, these same designated pairs avoid **every** integer equation $G(c,p_c)=0$ of positive $y$-degree $d\le\log\log X$, of any input degree, whenever its coefficient polynomials of $y^j$ have heights $H_j\ge1$ with $\prod_{j=0}^d H_j\le X^{1-\eta}$. This includes the equal height $X^{(1-\eta)/(d+1)}$. In particular the avoidance includes all quadratic charts below $X^{1/3-\epsilon}$ on choosing the fixed parameter appropriately.
* Every private-prime witness of an unmodified seed on any originally good subwindow either remains private there or was already replaced at a modified seed by its own new private witness. In particular every subwindow of the original array with an exact-order private witness at each seed retains that property, for each fixed Kummer exponent.

Here “private” means it divides no other value in the window. A private prime at the seed with valuation coprime to a given prime exponent supplies its usual Kummer witness. The construction is an obstruction to a logical inference from local statistics, split-prime restrictions, rank or chart avoidance alone. It leaves out the global polynomial identity $n_c=h(c)$. In particular it supplies no counterexample for the actual polynomial and says nothing about whether an argument using its moving Hensel digits can succeed.

## A positive population of possible inputs

Let $z=\lfloor\log\log X\rfloor$, $M=\operatorname{lcm}(1,\ldots,z)$ and $g_c=\prod_{q\le z}q^{v_q(h(c))}$. For large $X$, $32\mid M$ and $M\le(\log X)^2$ by the Chebyshev bound $\log M\le2z$ for sufficiently large $z$. Summing exact prime-power congruences gives
\[
  \sum_{X<c\le2X,\;c\ \rm odd} \log g_c
       \ll X\log(2z)+\pi(z)\log X .
\]
Indeed each odd prime-power modulus admits at most eight roots by the simple Hensel lifting for this octic. Sum $\log q$ times $8(X/q^j+1)$ for integers $j\ge1$ with $q^j\ll X^8$; $q=2$ contributes nothing. Therefore all but $o(X)$ odd seeds have $g_c\le X^{1/4}$.

The odd inputs that have a prime divisor $r>X^{1-\eta/2}$ have relative density $-\log(1-\eta/2)+o(1)$ among the odd seeds, by summing $X/(2r)+O(1)$ over primes $X^{1-\eta/2}<r\le2X$. No two such primes can divide the same seed for sufficiently large $X$. The prime Mertens formula gives the stated main term; the $O(\pi(2X))$ total endpoint error is $o(X)$. Modify exactly those of these inputs which also pass the small-part bound. Their number remains a positive proportion of the shell.

## Choosing a central prime and excluding all light charts

For any nonzero $G(x,y)\in\mathbb Z[x,y]$ of $y$-degree $d$, first divide away the largest common power of $x$ among its monomials. The resulting integer polynomial $G(0,y)$ is nonzero of degree at most $d$. For $r\mid c$, the equality $G(c,p)=0$ requires $G(0,p)\equiv0\bmod r$. Writing $T=X^{1-\eta}$, every nonzero vector $(a_0,\ldots,a_d)$ of possible integer coefficients has $\prod_j\max(1,|a_j|)\le T$. Consequently it stays nonzero modulo $r>T$. The total number of all such vectors is at most $3^{d+1}T(1+\log T)^d$. Bound the choice of the last absolute factor by $T$ divided by the product of the preceding absolute factors, and sum their reciprocal weights using the harmonic series; each positive absolute factor allows at most three signed coefficients. As each vector excludes at most $d$ residues modulo $r$, summing over $1\le d\le\log\log X$ gives at most $X^{1-\eta+o(1)}$ forbidden residues, regardless of the input degree. They exclude $O((X^2/r+1)X^{1-\eta+o(1)})=o(X^2/\log X)$ candidates from $[X^2,2X^2]$. Fixed-modulus PNT supplies $\gg X^2/\log X$ primes $p\equiv1\bmod32$ there.

Select different admissible primes $p_c$ for all modified seeds, avoiding all prime divisors $>X$ of any original $h(b)$ on the shell. These exclusions cost $O(X)$ because each $h(b)\ll X^8$ has boundedly many such large divisors. Also select mutually different primes $s_c\equiv1\bmod32$ in $[400X^2,500X^2]$ avoiding all original large prime divisors.

## Restoring small local data and relative size

For a modified seed set $Y=h(c)/(g_cp_c^2s_c)$. Then $Y\gg X^{7/4}$ and $Y\le(0.65+o(1))X^2$, by the first coefficient of $h$. Choose a prime $t_c$ in
\[
  [Y,Y(1+1/\log X)],\qquad
  t_c\equiv (h(c)/g_c)(p_c^2s_c)^{-1}\pmod M .
\]
The right hand side is invertible modulo $M$, since all primes $\le z$ dividing $h(c)$ were fully removed. It is $\pm1\bmod32$ since every original prime divisor is in those classes. There are $\gg Y/(\varphi(M)\log^2 X)\gg X^{7/4}/(\log X)^4$ available primes uniformly for large $X$. Apply Siegel–Walfisz in modulus $M$ to the two endpoints, with error $O(Y/\log^7X)$. In particular all $t_c$ can be taken different and disjoint from the true large-prime divisors. The three size ranges for $p_c,s_c,t_c$ are mutually disjoint. [Siegel–Walfisz, Theorem 11.5](https://kskedlaya.org/ant/chapter-11.html)

Set $n_c=g_cp_c^2 s_c t_c$ at modified seeds, and $n_c=h(c)$ elsewhere. The congruence and size assertions follow from the construction. At modified seeds $s_c$ occurs to first power and divides no other value in the entire artificial shell. A formerly private prime at an unmodified seed keeps its exact valuation there; if it is $\le z$, divisibility at other seeds remains unchanged, and if it is larger, it divides no newly introduced large prime. This proves the window assertion. In addition, the squarefree core of each modified value is $\ge s_ct_c\gg X^{15/4}$, so the shell construction tolerates all the established lower bounds on typical power-free cores.

The exact octic reduction $v_p(h(c))\ge2$ fixes a specific second Hensel digit, and is precisely the coupling omitted by this construction. A height or private-prime theorem in a covering approach needs additional information connecting that digit with the proposed charts. [Hensel criterion](abc_middle_first_occurrence_audit.md) · [True low-height chart exclusion](abc_central_singular_cover_test.md)
