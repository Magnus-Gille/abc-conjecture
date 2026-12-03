# How often the archimedean loss is small

Let $x=\theta/\pi$ be irrational, and write $A_n=-\log_2|\sin(\pi 2^nx)|$ for the excess in v5 equation (3.7), measured in bits. Thus $F_n=C_0+(n+A_n)\log 2$. The following lower-density statements concern depths of one fixed seed. They do not sample new starting triples, or impose a restriction on $W_n$.

For $u>0$ put $G(u)=\{n\ge1:A_n\le u n\}$. If $\mu(x)\le M<\infty$, then
$$
 \underline d(G(u))\ \ge\ \min\{1,u/(M-1)\}.
$$
Along the endpoints of digit runs the lower bound is $\min\{1,uM/((1+u)(M-1))\}$. For an arbitrary irrational $x$, with no hypothesis on its measure, the upper natural density of $G(u)$ is at least $u/(1+u)$.

**Proof.** Write $b_1b_2\cdots$ for the binary digits of $x$ modulo one. A maximal constant run occupying digits $s+1,\ldots,t$ governs the depths $s\le n<t$. Its first following opposite digit gives
$$
 2^{-(t-n+1)}\le\|2^nx\|\le 2^{-(t-n)},\qquad
 t-n-\log_2\pi\le A_n\le t-n .
$$
Here $2v\le\sin(\pi v)\le\pi v$ on $0\le v\le1/2$. Consequently all positions $n\ge t/(1+u)$ in this run are good. The rational with denominator $2^s$ obtained by rounding the run of zeroes down or the run of ones up approximates $x$ to within $2^{-t}$. For any $R>M$ this forces $t\le Rs$ for all sufficiently late runs. Let $g=\min\{1,uR/((1+u)(R-1))\}$. Ignoring rounding for one moment, the guaranteed fraction in a complete run is at least $g$: its good length is at least $\min\{t-s,ut/(1+u)\}$, and $(t-s)/t\le1-1/R$. Only runs with $t>(1+u)s$ require rounding a fractional position. The starts of these long runs increase at least geometrically, so the total rounding cost through $N$ is $O_u(\log N)$, even with arbitrarily many single-digit runs.

At an interior position of a new run the guaranteed cumulative fraction reaches its minimum no later than its first guaranteed good position, or at the starting endpoint if the whole run is good. There are already $gs-o(s)$ good earlier positions there, and the denominator is at most $\max\{s,Rs/(1+u)\}+O(1)$. The resulting bound is $\min\{1,u/(R-1)\}$. Let $R\downarrow M$. Without a measure hypothesis the same complete-run argument with $g=u/(1+u)$ works at every endpoint. Infinitely many endpoints exist by irrationality.

For the seed $(1,8,9)$ one has $x=2\arcsin(1/3)/\pi$. Subject to Chudnovsky's recent Corollary 12.3, the preceding statement gives $F_n\le C_0+2n\log2$ at a set of lower density at least $1/2$, and $F_n\le C_0+3n\log2$ at a set of density one. The individual all-depth estimate with arbitrary positive slack is checked in the [original audit](abc_consecutive_seed_w3_audit.md). Baker's finite irrationality measure also gives an unconditional version with its larger $M$. The frequency lemma itself needs only the indicated approximation hypothesis. [Chudnovsky, Corollary 12.3](https://arxiv.org/html/2610.28079v1#S12)

## A finite bound in the same normalization

For all $0\le n\le10{,}000{,}000$ the largest value of $-\log|\sin(2^n\theta)|$ lies strictly between 15.158577052105775063378257 and 15.158577052105775063378259. It occurs uniquely at $n=3{,}311{,}038$, whose binary run has length 23. Thus on this finite interval equation (3.7) gives $F_n\le C_0+n\log2+15.158577052106$ without using an irrationality-measure theorem. Arb interval arithmetic for $2\arcsin(1/3)/\pi$ and a separate directed MPFR computation of $2\arctan(\sqrt2/4)/\pi$ give the same 10,000,368 binary digits. The SHA-256 of those ASCII digits is `1ae36a21996c5569b098b880136708d802497151cac255daddacc957d8edcba4`. Comparing binary runs proves completeness of the maximum within the interval. [Reproduce with Python, python-flint and gmpy2](abc_fixed_seed_dyadic_angle.py)

```sh
python3 abc_fixed_seed_dyadic_angle.py --last 10000000
```

## Sharpness of the density implication at measure three

Take $x_*=\sum_{j\ge1}2^{-a_j}$ with $a_j=3^j$. The partial sums have exact denominator $2^{a_j}$ and errors between $2^{-3a_j}$ and $2^{1-3a_j}$. For any other reduced $p/q$ choose the first $j$ such that $q\le 2^{2a_j-2}$. The tail after $a_j$ is at most $1/(2q2^{a_j})$, while a distinct partial sum is at distance at least $1/(q2^{a_j})$ from $p/q$. Minimality gives $2^{a_j}<(4q)^{3/2}$ for large $q$. Thus apart from the partial sums the error is $\gg q^{-5/2}$, and $\mu(x_*)=3$. The binary zero runs have $s=a_j$ and $t=3s-1$. The preceding two-sided bound for $A_n$ identifies their good suffix length to $O_u(1)$ as $ut/(1+u)$ for $0<u<2$. At the point $N=\lfloor 3a_j/(1+u)\rfloor$ just before that suffix, previous complete runs have contributed $(3u/(2(1+u))+o(1))a_j$ good positions, by summing a geometric series. The liminf is exactly $u/2$. Improving the factor for the actual algebraic-logarithm angle needs more than its irrationality measure.
