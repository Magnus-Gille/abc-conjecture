# Power-saving calibration of depth-four hits

3 December 2026, ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Work on the shell $X<t\le2X$, with $c=2t+1$ and

$$
 f(c)=c^2-2,\quad g(c)=(c^2-4)^2-8,\quad h(c)=c^8-32c^6+160c^4-256c^2+128.
$$

Use $P=t(t+1)c f(c)g(c)|h(c)|$, $R=\operatorname{rad}P$, and call $R<c^{16}$ a hit. Let $B$ be the event that some $p>c/4$ has $p^2\mid f(c)g(c)h(c)$. The deterministic implication $B\subseteq\{\mathrm{hit}\}$ is in the [quality audit](abc_consecutive_quality_bounds.md). The following strengthens its error term using the source-level octic determinant argument:

$$
 \#\big(\{\mathrm{hit}\}\setminus B\big)=O(X^{0.9988}).
$$

Let $G_L$ be the event that $f(c)g(c)h(c)$ has no square prime divisor $p\le L=X^{199/200}$. The missing-density identity then holds with a power error and this larger cutoff:

$$
 \#\{W_4=1\}+\#\big(\{\mathrm{hit}\}\cap G_L\big)
     =D_4^{\mathrm{loc}}X+O(X^{0.9988}).
$$

This reduces the density question to the hits surviving the tested primes. The remaining octic squares beyond the near-linear range are still uncontrolled. The octic determinant step below is a source-level adaptation, with an exact rational check of its constants. It has no end-to-end Lean claim. The older-layer estimates and clipped law are those in the [quantitative W3 audit](abc_consecutive_quantitative_law.md).

## An exponent range below the input

Use an odd-input shell $N<c\le2N$. The lower-band proof in the [octic square range audit](abc_octic_square_ranges.md) extends to $N^{99/100}<p\le C N$ for any fixed $C>0$. For fixed $p$ the degree-one ideal factorization and balanced generator still work for all sufficiently large $N$. The potentially excluded primes are fixed, and the bound of eight seeds per fixed left block uses $p^2>N$. Both properties hold in the widened band. The arithmetic argument in source §4 uses $p>X$ only to obtain these properties. In the projective coordinates of §§4–6, the shell parameter is $z=1/c=O(N^{-1})$. The weights for the generator and cofactor are upper bounds for $p^{1/8}$ and $N/p^{1/4}$, respectively. Thus one may use $\eta_+=1$ and $b_+=8-2(99/100)=301/50$, including the fixed constants at the upper end. The grid parameter $m=0.93$ remains below either upper exponent. All local determinant and lattice reductions in the earlier octic lower-band argument are in the same dimension and require the same two strict inequalities.

The adjacent checker uses $m=93/100$, $w=m/7$, $t_*=41/500$ and the earlier polynomial

$$
 H(t)=\sum_{j=1}^7\binom8j\binom6{j-1}2^{j-1}t^j,
 \qquad H_a=H-tH'/8,\quad H_b=H'/8.
$$

It checks $w^7H(t_*)/[9(\eta_++b_+t_*)/64]^8>1$ and $w^6\min(H_a,H_b)/[(\eta_++b_+t_*)/7]^7>1$. Their ratios exceed $1.027079$ and $1.009978$. The same lower-band Hilbert thresholds, with only the cofactor weight changed, give the upward-rounded total exponent $0.99875247$ before choosing the affine-counting epsilon and the finite dyadic intervals in the prime. There is slack for both to give $O(N^{0.9988})$. If the upper endpoint is $N^{1001/1000}$, keeping $b_+$ as above and replacing $\eta_+$ by $1001/1000$ gives the corresponding bound $O(N^{0.9998})$ from the same checker. [OpenAI manuscript, §§3–7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

## The small-square contribution to a hit

The six factors in $P$ are pairwise coprime on this line. Their old layer root classes are disjoint modulo odd primes and have unique lifts, including the three linear factors. At 2 the layer values and $c$ are odd and just one of $t,t+1$ is even. Hence there are at most 17 root classes of $P$ modulo each prime power, and at most $17^{\omega(d)}$ classes modulo $d$.

Put $U=(2X)^{1994/1997}$ and $H=X^{1/4}$. The event that $P$ has a prime square with $U<p\le c/4$ has cardinality $O(X^{0.9988})$. There are no such primes from the linear factors for large $X$. For the older quadratic and quartic apply their quantitative tails over $t\le 2X$. For the octic apply the widened band after changing to the $c$ shell. The constants in the prime ranges are harmless since $U\gg X^{99/100}$ and $c/4\ll X$.

Off this bridge, every hit outside $B$ has all repeated primes at most $U$. Its excess $P/R$ is $\gg X$, since $P\asymp c^{17}$ on the shell. Let $A=\prod_{p^e\parallel P,e\ge2}p^e$. Then $A\ge P/R>H$ for sufficiently large $X$. First consider the inputs on which some contributing prime power $p^e$ exceeds $H$. For $p\le\sqrt H$ use the least power of that prime larger than $H$, with at most $17(X/H+1)$ inputs per prime. This contributes $O(X^{7/8}+X^{1/8})$. For $\sqrt H<p\le U$ it suffices to use $p^2$, costing $O(XH^{-1/2}+U)$. If all the contributing powers are at most $H$, choose a product of them that first exceeds $H$. This is a squarefull divisor $d\in(H,H^2]$. There are $O(T^{1/2})$ squarefull integers up to $T$ by writing each as $a^2b^3$ with $b$ squarefree. Also $17^{\omega(d)}\ll_\epsilon d^\epsilon$. The CRT count in this last case is

$$
 O_\epsilon(XH^{-1/2+\epsilon}+H^{1+2\epsilon}),
$$

which is $O(X^{9/10})$ at $\epsilon=1/10$. This controls all remaining hits outside $B$. The same proof bounds non-hits with quality above $16/17+\delta$ by a power-saving error for every fixed $\delta>0$, using a smaller fixed power $H=X^a$ if the required excess threshold is $X^b$ with $b<1/4$.

## Moving the cutoff in the missing-density identity

The signed-prefix law for old $W_3$ and later square marks gives the count of $W_3=1$ with no new square mark at $p\le L$ as $D_4^{\mathrm{loc}}X+O(X^{1994/1997})$ on the shell. To pass to a shell, apply the proof at $X$ and $2X$ with the same $L\asymp X^{199/200}$, which does not change any exponents in its integer or local errors. Replacing the complete $W_3=1$ test by its cutoff at $L$ costs $O(X/L+U)=O(X^{1994/1997})$. Indeed for $L<p\le U$ count old prime-square classes directly and for $p>U$ use the older quantitative tails again. This proves the claimed count for $G_L$.

Every $W_4=1$ lies in $G_L$. A seed with $W_4=1$ that is nevertheless a hit is in the hit residual already bounded. A seed in $G_L$ with $W_4>1$ that is a non-hit has some square prime in $(L,c/4]$ by the deterministic implication. The interval up to $U$ is covered by the same CRT bound, and the interval above $U$ by the bridge. Taking the difference of these two error counts gives the stated identity. All prime cutoffs here vary with the seed-height shell. Nothing in this argument exchanges a seed average with increasing orbit depth.

```sh
python3 abc_w4_hit_band.py
```
