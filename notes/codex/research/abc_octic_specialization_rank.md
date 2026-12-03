# Many independent quadratic fields from consecutive odd octic values

Working note, 3 December 2026. Write $I_X=\{X<c\le2X:c\text{ odd}\}$, $N=|I_X|$, $h(c)=c^8-32c^6+160c^4-256c^2+128$, and $r(c)=\operatorname{sf}(h(c))$ for large $X$. For $A\subseteq I_X$, let $R(A)$ denote the dimension over $\mathbf F_2$ of the classes of $h(c)$, $c\in A$, in $\mathbf Q^\times/\mathbf Q^{\times2}$.

**Proposition.** Suppose that for fixed $\beta>1$, outside $o(N)$ exceptions, $r(c)\ge X^{\beta-o(1)}$ uniformly on the remaining shell. Then, uniformly in $A$,
\[
 R(A)\ge\tfrac14\left(|A|-N/\beta-o(N)\right).                       \tag{1}
\]
The project's handwritten large-square bound gives $\beta=169/100$, hence
\[
 R(I_X)\ge(69/676-o(1))N,\qquad
 [\mathbf Q(\sqrt{h(c)}:c\in I_X):\mathbf Q]\ge 2^{(69/676-o(1))N}.
\]
The multiplier $69/676$ is about 0.10207. This gives the expected order of magnitude of the exponent of the multiquadratic degree for this particular cover. A central prime square can still appear in an independent class.

**Dependency.** For the largest integer $Q_2$ with $Q_2^2\mid h(c)$, one has $r(c)=h(c)/Q_2^2$. The cited determinant and surface argument bounds $\#\{c:Q_2\ge X^{3.155}\}=o(X)$. Since $h(c)=(1+o(1))c^8$, this gives $\beta=8-2\cdot3.155=1.69$. That project proof has had separate numerical and source-level checks and merits independent expert review. Even the earlier cutoff $3.2$ would give (1) with $\beta=1.6$. The transfer from the tail to rank below is elementary. [Large-square proof](abc_octic_square_cubic_surface.md) · [Earlier cutoff](abc_octic_square_ranges.md) · [Independent project review](abc_octic_upper_surface_peer_review.md)

**Proof.** For odd split primes $q\equiv\pm1\bmod32$ there are $\nu(q)=8$ roots of $h$ modulo $q$, and all other odd primes give none. Each root occurs $N/q+O(1)$ times on the odd progression. The total of $\sum_{q\mid h(c),q\le4X}\log q$ over $I_X$ is $N\log X+O(N)$ by the prime number theorem in the two fixed progressions and partial summation. The counting error is $O(\sum_{q\le4X}8\log q)=O(X)$ and 2 never divides an odd value. Thus at most $(\beta^{-1}+o(1))N$ inputs have all odd-valuation factors $\le4X$, by the lower bound for their total $\log r(c)$.

Restrict the squareclass matrix of $A$ to columns at primes $q>4X$. Each nonzero row has a one in at least one pivot column, since these columns span the column space. Each pivot covers at most four rows. The eight roots form four sign pairs, and two positive inputs at most $2X$ cannot sum to a multiple of $q>4X$. A single root class also occurs at most once. Thus the number of nonzero rows is at most four times the rank. This proves (1). The degree identity is the ordinary multiquadratic correspondence.

**An estimate independent of the large-square tail.** The [global cofactor height sieve](abc_octic_kernel_height_sieve.md) bounds the number of positive odd inputs of all heights with $r(c)\le t$ by $O(t/(\log t)^{127/128})$. Put $\gamma=127/128$. The $j$-th smallest kernel in any shell, counted with multiplicity, is at least $Cj(\log(2j))^\gamma$ for an absolute $C>0$. Summing logs over $j\le N$ gives
\[
 \sum_{c\in I_X}\log r(c)\ge N(\log X+\gamma\log\log X-O(1)).
\]
Subtract the preceding total for $q\le4X$. The remaining log mass of odd-valuation primes above $4X$ is at least $N(\gamma\log\log X-O(1))$. Each row carries at most $8\log X+O(1)$, and the same four-row pivot argument gives
\[
 R(I_X)\ge (127/4096-o(1))\frac{N\log\log X}{\log X}.
\]
This weaker estimate uses the earlier project sieve and its published uniform unit-equation input. An elementary comparator $R(I_X)\gg N/\log N$ follows directly: for split primes $X/40<q<X/20$ each root has several odd representatives in the shell, at most one of these is a root modulo $q^2$, and each row has only $O(1)$ prime divisors in this interval. The matrix has $\gg N/\log N$ nonzero columns and $O(1)$ ones per row, and a row basis covers all columns.

**Literature.** For $Y^2=h(t)$ the finite branch values of the map $t$ are the eight roots of $h$, each of degree eight. The two points over infinity are unramified. The known theorem for a critical value of degree two or three therefore does not apply directly. The geometric group is abelian, and the irrational critical values place this map in Schinzel's prediction for the degree of the compositum of fibers. Exponential degree on this sequence of odd inputs implies the same order of lower bound over all positive inputs up to the endpoint. No priority claim is made. [Bilu and Luca, introduction and Conjecture 1.4](https://arxiv.org/html/1606.09164v3#S1)

**Finite check.** At $X=2^{18}$ the exact rank is $131072=N$. Each row has a prime of exact valuation one dividing no other value in this shell, even when even inputs are included. In fact for every row some such prime divides no other positive input at distance at most 1,662,782. At $c=273343$, the best nearest competing distance is exactly 1,662,783, witnessed by $q=22522849$. In 130,238 rows the best distance exceeds $X^2$, and in 118,610 it exceeds $X^3$. For every prime considered the verifier constructs all eight distinct roots, checks them directly, and compares the nearest positive integers in each class. The finite result is independent of the asymptotic estimates. [Sparse rank replay](abc_central_cofactor_rank_check.py) · [All positive neighboring roots](abc_octic_private_radius.py) · [Complete factor ledger](abc_middle_prime_shell_18.rows.gz)

## Congruence classes, including a prescribed square hit

The same relative rank bound holds in every fixed admissible progression $c\equiv a\pmod M$ of odd inputs. Indeed the exceptional global tail is still negligible relative to this progression, and primes dividing $2M$ contribute only $O_M(1)$ to the per-seed logarithmic mass. The other primes give the same normalized mean and the same four-row pivot bound. If one uses the stronger variance estimate in the [independent proof and literature check](abc_octic_strong_diversity_sources.md), deleting the finitely many fixed primes likewise preserves the normalized mean and variance. For example, $c\equiv109\pmod {1922}$ forces $31^2\mid h(c)$ because $h(109)\equiv0\pmod{961}$. Here $31\mid W_4$ for every seed in the progression. Yet its octic quadratic specializations still have a positive linear rank. This shows concretely that even a forced square is compatible with that diversity. The forced prime is fixed as $c$ increases.

A uniform version allows moving classes. Assume the source power bound $O(X^{1-\delta})$ on the kernel-height exceptions (one may take $\delta=0.0001$ with the cited endpoint). For fixed $\epsilon>0$ let $M\le X^{\delta-\epsilon}$ and choose any residue $a$ whose odd-input progression is nonempty. Write $N_M$ for its size. For $q\le4X/M$ coprime to $2M$, each allowed root costs $N_M/q+O(1)$; the sum of the rounding errors weighted by $\log q$ is $O(X/M)=O(N_M)$. Primes dividing $M$ contribute at most $\log M$ per seed. Thus the normalized mean small-prime mass is at most $\log(4X/M)+\log M+O(1)=\log X+O(1)$. The exceptional set is $o(N_M)$ uniformly. For each $q>4X/M$ the odd progression, parametrized by its successive indices, visits each root at most once, and $q\nmid M$. This gives eight rows per pivot, hence uniformly $R(A)\ge(|A|-N_M/\beta-o(N_M))/8$ for subsets of the progression. This version allows the sieve conditions defining the family to depend on the shell. The sign pairs alone do not improve eight to four at this moving cutoff.
