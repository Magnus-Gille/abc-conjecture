# How many octic values fit in a moving space of squareclasses?

Working note, 3 December 2026. Put
\[
 h(c)=c^8-32c^6+160c^4-256c^2+128,\quad r(c)=\operatorname{sf}(|h(c)|),
 \quad I_X=\{X<c\le2X:c\text{ odd}\},\quad N=|I_X|.
\]
Here sf is the positive squarefree integer differing from its argument by an integer square. For large inputs the octic is positive. Write $[h(c)]$ for its class in the positive rationals modulo squares. Removing any square, including a central $p^2$ with $p\asymp c^2$, preserves this class.

## A uniform Dickman bound

Fix $0<\alpha<1$. For any sequence of subspaces $V_X$ of dimension $\le X^{\alpha+o(1)}$ in the rational squareclass group,
\[
 \limsup_{X\to\infty} N^{-1}\#\{c\in I_X:[h(c)]\in V_X\}
       \le \rho(1/\alpha).                                      \tag{1}
\]
Here $\rho$ is the Dickman function. The spaces, their generators and their prime supports can depend on the input interval and can be chosen after examining every value. The same estimate applies when the odd-valuation prime factors are all required to belong to an arbitrary dictionary of at most $X^{\alpha+o(1)}$ primes. These are upper bounds for all seeds in the interval. Any subpopulation of central hits lying in the specified space counts against the same budget.

**Reduction to smooth squarefree parts.** Take a basis of the span of the classes actually occurring in $V_X$ on this shell, chosen from these classes. The union $S$ of the prime supports of the basis has size $M\ll (\dim V_X)\log X$, since $h(c)\ll X^8$. Every class under consideration has support in $S$. For $y=X^{\alpha+\epsilon}$ the number of inputs with any $q\in S$, $q>y$, dividing $h(c)$ is $\ll M+XM/y=o(X)$, by the bound of eight roots modulo each prime. This includes primes larger than the input interval. By the fixed-twist estimate $\#\{c:r(c)=s\}\ll C^{\omega(s)}$, all $r\le X^{1-\tau}$ cost $X^{1-\tau+o(1)}$, for fixed $0<\tau<1$. The quartic factorization $h(c)=g(c^2)$ gives the fixed-field estimate by applying the integral-point theorem to $s g(u)=v^2$ with primes of $2s$ inverted. The leading coefficient need not be a unit at the discarded places. [Project proof and source details](abc_hensel_odd_prime_support.md) · [Evertse and Silverman, Theorem 1(b)](https://ir.cwi.nl/pub/1788/1788D.pdf#page=2)

**Divisor weights.** Choose $\epsilon,\tau>0$ with $\alpha+\epsilon<1-\tau$. Write $T=(1-\tau)\log X$ and $v=\log y/T$. For one surviving seed, the distinct prime divisors of $r$ have total log weight $\log r\ge T$. Expose them without replacement, each next prime drawn in proportion to its remaining log weight. Stop at cumulative weight $\ge (1-v)T$, or after $K$ draws, whichever comes first. The procedure cannot exhaust the primes before reaching its target. The path probabilities sum to one. For each stopped ordered path $q_1,\ldots,q_j$, writing $u_i=\log q_i/T$, its probability is bounded above by
\[
   \prod_{i=1}^{j}\frac{u_i}{1-\sum_{a<i}u_a}.
\]
Each denominator before a draw exceeds $v$. Each prime is at most $y$, so the product $d=\prod q_i$ along every admitted path satisfies $d\le e^T=X^{1-\tau}$.

**Summation across seeds.** Enlarge the indicator for an eligible seed to the divisibility condition $d\mid h(c)$. For distinct odd $q_i$, CRT counts these inputs with value $N\prod_i (\nu(q_i)/q_i)(1+O(d/N))$, where $\nu(q)$ counts the roots mod $q$. The error is uniformly relative $O(X^{-\tau})$ when the main term is nonzero. After this replacement enlarge to all ordered prime tuples, allowing repetitions. Nonnegativity permits both steps. For this octic, $\nu(q)=8$ at odd $q\equiv\pm1\pmod {32}$ and vanishes at all other odd primes, by the cyclotomic splitting calculation. The eight roots and the Dirichlet density $2/16$ give mean root count one. The prime number theorem in these fixed progressions and partial summation give weak convergence on $[0,v]$,
\[
 \sum_{2<q\le y}\frac{\nu(q)\log q}{qT}\,\delta_{\log q/T}\ \Rightarrow\ du .
\]
For fixed $K$ the domains are bounded by finitely many hyperplanes of zero measure and the remaining integrands are bounded by $v^{-K}$. Thus the normalized sum tends to at most the corresponding stopped integral. [Root and field calculation](abc_hensel_odd_prime_support.md)

**Evaluation.** Start a stick of size one. At each step choose a piece uniformly from zero to the current remaining size and remove it. Conditional on the earlier choices, the density of the new piece is exactly the reciprocal of the remaining size, as in the integral. The stopped integral counts paths whose revealed pieces are all at most $v$, accepting as soon as the remainder is at most $v$, and provisionally accepting survivors at $K$. Its difference from the probability that *all* pieces meet the bound is at most $2^{-K}/v$ by the expected remaining length after $K$ steps. Starting with length $s$, the infinite-horizon probability $P(s)$ equals one for $s\le v$ and satisfies $sP(s)=\int_{s-v}^s P(t)\,dt$ for $s>v$. Differentiation on successive intervals and the value at $v$ give $P(s)=\rho(s/v)$. First take $X\to\infty$, then $K\to\infty$, and finally $\epsilon,\tau\downarrow0$. This proves (1).

For example $\rho(2)=1-\log2=0.3068528\ldots$, $\rho(3)=0.0486084\ldots$, and $\rho(4)=0.0049109\ldots$. No space of dimension at most $X^{1/4+o(1)}$ can contain the classes of a population comprising one percent of all odd inputs along an infinite sequence of shells. The bound also holds for a single affine translate: adjoining its offset increases dimension by at most one.

## Polylogarithmic rank

If $\dim V_X\le(\log X)^A$ with $A>0$, then
\[
  \#\{c\in I_X:[h(c)]\in V_X\}\le X^{\max(0,1-1/A)+o(1)}.       \tag{2}
\]
This allows arbitrary prime sizes and improves on applying a cardinality bound to *all* possible classes in a space of that rank. Choose pivot prime coordinates $P$ giving an injective projection on the realized span by Gaussian elimination. Set $b(c)=\prod_{q\in P,\,q\mid r(c)}q$. Each realized $b$ determines a unique class, whose representative has size $O(X^8)$ and contributes $X^{o(1)}$ inputs by the twist bound.

For $s>\max(0,1-1/A)$ the number of squarefree $P$-supported products up to $X$ is at most $X^s\prod_{q\in P}(1+q^{-s})=X^{s+o(1)}$. Indeed the $j$th pivot prime by size is at least $j+1$, and $\sum_{j\le(\log X)^A}(j+1)^{-s}=o(\log X)$. This handles $b\le X$. For $b>X$ fix $0<\eta<1$. Its pivot prime factors above $X^\eta$ can occur in only $(\log X)^{O_{A,\eta}(1)}$ patterns since $b\le O(X^8)$. If their product $B\ge X$, each such $B$ contributes $X^{o(1)}$ inputs by CRT, since $B\ll X^8$. If $B<X$, start with $B$ and add small prime factors of $b$ until a divisor $d\in[X^{1-\eta},X]$ is reached. The upper endpoint holds because each factor added is at most $X^\eta$. There are at most $X^{s+o(1)}$ such divisors by the same Rankin estimate, each dividing $h(c)$ at most $X^{\eta+o(1)}$ times by CRT. Let $\eta\downarrow0$ and $s\downarrow\max(0,1-1/A)$. This proves (2), including $A=1$.

## Prime factors private in a neighborhood

Take $H=\lfloor X^\alpha\rfloor$. For a lower bound of $1-\rho(1/\alpha)$ on the limiting lower proportion of all odd seeds, there is some $q\mid r(c)$ dividing no $h(c')$ at an integer $c'$ with $0<|c-c'|\le H$. Indeed every shared prime divides one of $\operatorname{Res}_x(h(x),h(x+t))$ for $1\le t\le H$. These are nonzero since the monic irreducible polynomial and its nonzero translate are distinct. Their product in absolute value has log $O(H\log(2H))$ by the fixed degree and coefficient heights. It has $O(H)$ distinct prime divisors by the elementary primorial bound. Apply (1) to that dictionary. The conclusion concerns *rational* primes, and allows odd exponents above one at the chosen input. The private factor lies in the same squareclass even if a central square was divided out. Positive density here is relative to all odd inputs; no density for the subpopulation of central square hits follows.

For comparison, Mine studies smoothness of the entire polynomial value and prime ideals dividing a single shifted algebraic integer in a finite interval. The odd-valuation restriction in this note permits unrestricted even exponents, and the dictionary can be chosen from the data. The stopping argument is given directly and makes no claim of historical priority. [Mine, arXiv:2410.09558, Theorems 1.1–1.2](https://arxiv.org/abs/2410.09558)

## A sharper constant using the project's large square-divisor estimate

The Dickman bound above uses only that $\log r\ge(1-o(1))\log X$ off a negligible set. The project's handwritten square-divisor tail gives $r(c)/c^{1.69}\to\infty$ in probability. Using that extra input, the upper bound at $\alpha=1/2$ improves from $0.306853$ to $0.069393$. In particular the resulting lower bound for a private prime of odd valuation within distance $\sqrt X$ is **93.06 percent**. This number has an additional dependency on the project's determinant estimate. The unconditional-in-that-input 69.31 percent lower bound above is independent of this section. [Large-square tail](abc_octic_square_cubic_surface.md) · [Independent audit of that estimate](abc_octic_upper_surface_peer_review.md)

Here is the modification. Measure log weights in units of $\log X$. Let the lower bound on the available mass be $\beta>1$ and keep the CRT level $D=X^{1-\tau}$. Allow pieces at most $a=\alpha+\epsilon$. Stop once the removed mass reaches $1-\tau-a$. Thus the terminal remainder for the comparison stick starting at $\beta$ is at most $r_0=\beta-1+\tau+a$. The same bounded-depth argument works, by the same weak convergence and the bound $\beta 2^{-K}/r_0$ on unfinished paths. The resulting acceptance probability is $f(\beta)$, where $f(s)=1$ for $s\le r_0$ and $s f(s)=\int_{s-a}^s f(t)\,dt$ for $s>r_0$ in the range considered ($r_0>a$). The threshold is a genuine stop, so the right limit at $r_0$ is $a/r_0$, which can be less than one. On $r_0<s\le r_0+a$, differentiation gives $s f'(s)=-1$, hence $f(s)=a/r_0-\log(s/r_0)$. At $\alpha=1/2$ we may take $a>1/2$, so $\beta$ lies in that first interval. Passing to the endpoint and setting $\beta=1.69$ gives
\[
  f(1.69)=\frac{0.5}{1.19}-\log\frac{1.69}{1.19}
     =0.0693928454153\ldots .
\]
The numerical constant bounds concentration in any moving space of rank $X^{1/2+o(1)}$, or in any moving prime dictionary of that size. The statement for private primes follows as before.

## Finite replay

On the complete consecutive shell $X=2^{18}$ all 131,072 odd seeds have a prime of exact valuation one that divides no other value at an odd input in that shell. In particular the 131,072 squareclasses are linearly independent. Sparse elimination independently returns that full rank. Of these, 6,934 distinct seeds have a *first-power* divisor in $[X^2,4X^2)$; their 6,934 classes also have full rank, and none has a square in that prime band. Neighborhoods of radii 16, 64, 256, 512 and 4,096 restricted to centers having their entire odd neighborhood in the shell give the same finite private-prime property. The calculation tests only the odd inputs covered by the certified factor ledger. [Replay script](abc_central_cofactor_rank_check.py) · [Complete compressed factorizations](abc_middle_prime_shell_18.rows.gz)

The separate [full-rank short-window proof](abc_octic_private_windows.md) bounds the exceptional integer starting positions for windows of stretched-exponential length. The [whole-shell rank proposition](abc_octic_specialization_rank.md) gives a complementary near-linear or linear lower bound on the dimension in a much longer window, depending on the input used.
