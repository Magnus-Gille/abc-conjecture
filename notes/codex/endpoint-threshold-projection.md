# A spherical-code bound for exponents in the abc construction

For primitive positive triples $a+b=c$, put $R=\operatorname{rad}(abc)$. The construction below gives

$$
 \limsup_{c\to\infty}\frac{\log(c/R)\log\log c}{\sqrt{\log c}}
 >4\sqrt e\,(1.0008).
$$

In particular every coefficient up to the displayed right-hand side is attained as a strict inequality infinitely often. Bright proved the corresponding inequality with coefficient 6.563. The cloud handoff supplies the prime-exponent construction with limiting coefficient $4\sqrt e$. The change here is to retain exponentially many exponent vectors in one congruence class and to bound their pairwise distances by a spherical-code theorem. The resulting lower bound for $\log(c/R)$ grows sublinearly in $\log c$. A counterexample family to abc would need a fixed positive fraction of $\log c$. [Bright, introduction](https://arxiv.org/pdf/2301.11056) · [Handoff construction](../handoff-2026-11-29/endpoint-type-classes.md)

## Close pairs in a prescribed histogram

Fix a compact interval, a finite partition into coarse intervals $I_j$ of width at most $h$, and an aligned refinement of equal width $b$. Start with a bounded probability density $f$ and take the fine-bin masses from its law. Round the masses to multiples of $1/n$, with sum one and with each mass converging to its original value as $n\to\infty$. All rows have exactly these counts, so rounding each coordinate to its fine midpoint produces the same empirical distribution $\nu_n$ for every row. All parameters of the partition are fixed before this limit, including $b$. Write $G_n=\mathbb E|X-X'|$ for independent $X,X'\sim\nu_n$.

In $L^2$ of the compact interval with Lebesgue measure, let $F_x(t)=\mathbf1_{t<x}$ and let $P$ be orthogonal projection onto functions constant on the coarse intervals. Put $m=\mathbb E F_X$ and $r_x=(1-P)F_x$. Then $\|F_x-F_y\|^2=|x-y|$. The residual $r_x$ is supported on the coarse interval containing $x$. For two points in that interval of width $w$, at relative positions $u,v\in[0,1]$,

$$
 \langle r_x,r_y\rangle=w(\min(u,v)-uv)\ge0,\qquad \|r_x\|^2\le h/4.
$$

Residuals in different intervals are orthogonal. For a midpoint row $x=(x_1,\ldots,x_n)$, concatenate $P(F_{x_i}-m)$ into $z_x\in\mathbb R^{Kn}$, where $K$ is the number of coarse intervals. Every row has squared length $nV$, where

$$
 V=\mathbb E\|P(F_X-m)\|^2\ge G_n/2-h/4.
$$

Put $B=\|\mathbb E r_X\|^2$. If a coarse interval has mass $p_j$ under $\nu_n$, the residual expectation restricted to it has norm at most $p_j\sqrt{h/4}$. Consequently $B\le(h/4)\sum_jp_j^2\le (h/4)\max_jp_j$. The common histogram and orthogonal decomposition give the following bound for any two rows, without averaging over their ordering,

$$
 n^{-1}\sum_i|x_i-x'_i|
 =G_n+2B-2n^{-1}\langle z_x,z_{x'}\rangle
       -2n^{-1}\sum_i\langle r_{x_i},r_{x'_i}\rangle
 \le G_n+2B-2n^{-1}\langle z_x,z_{x'}\rangle .
$$

Indeed $G_n/2=V+\mathbb E\|r_X\|^2-B$. Passing from two midpoint rows back to the original rows adds at most $b$ to their mean distance.

For $0<t<1$, put $u=(1-\sqrt{1-t^2})/(2\sqrt{1-t^2})$ and $J(t)=(1+u)\log(1+u)-u\log u$. In dimension $d$, unit vectors with all distinct mutual inner products at most $t$ have cardinality at most $\exp(d(J(t)+o(1)))$, for fixed $t$ and $d\to\infty$. Thus if $V>0$ and a cell contains at least $\exp(n\rho)$ rows with $\rho>KJ(t)$, two distinct original rows have normalized projected inner product greater than $t$. This also holds if two projected vectors coincide. Their mean distance in the original coordinates is at most $G_n+2B-2tV+b$. [Cohn and Zhao, equation (2.6), stating the Kabatiansky–Levenshtein bound](https://arxiv.org/pdf/1212.5966)

## A choice with equal bins

Use the standard logistic law conditioned on $[-20,20]$. The unconditioned law has entropy 2 and mean pair distance 2, since its density is $F(1-F)$ and $G=2\int F(1-F)$. Set

$$
 h=1/160,\quad K=6400,\quad b=10^{-8},\quad t=10^{-5},\quad \rho=4.2\cdot10^{-6}.
$$

The tail mass $q\le2e^{-20}$ and the conditional density is at most $1/[4(1-q)]$. On either tail $-\log f_0(x)\le |x|+\log4$ and $f_0(x)\le e^{-|x|}$ for the original density. Removing the tails costs at most $2(21+\log4)e^{-20}$ in the entropy integral. Renormalization adds $\log(1-q)\ge-2q$, besides dividing the positive remaining integral by $1-q$. Thus the conditional differential entropy $H>2-1.1\cdot10^{-7}$. Jensen's inequality makes the histogram entropy plus $\log b$ at least $H$.

The conditional Gini mean distance $G_T\le2$ since its CDF on $[-20,20]$ is farther from $1/2$ than the full CDF, and it has zero Gini integrand outside. Also $G_T\ge 2-92e^{-20}$. Indeed the contribution to the unconditioned pair distance when either variable lies outside is bounded by twice $\mathbb E[|X|\mathbf1_{|X|>20}]+2q\mathbb E|X|$, which is at most $92e^{-20}$ using $\mathbb E|X|\le2$. The non-tail contribution is $(1-q)^2G_T$. Midpoint rounding gives $ |G_n-G_T|\le b+o(1)$, and alignment gives $\max_jp_j\le h/[4(1-q)]+o(1)$. Hence $V>.998$ for all large $n$. The mean distance upper bound above has limsup at most

$$
 D=2+2b+\frac{h^2}{8(1-q)}-2t\,(.998)<2-1.49\cdot10^{-5}.
$$

For the code rate, $u=t^2/[2\sqrt{1-t^2}(1+\sqrt{1-t^2})]<2.51\cdot10^{-11}$. Using $J\le u(1+u-\log u)$ gives $KJ(t)<4.2\cdot10^{-6}$.

This calculation proves the factor $1+10^{-6}$ by the passage to integers below. Nonuniform bins give the larger stated factor.

## A choice with 22 bins

Condition the same logistic law on $[-12,12]$. Reflect the positive edges

$$
 0,\ .25,\ .50,\ .76,\ 1.03,\ 1.34,\ 1.68,\ 2.08,\ 2.59,\ 3.29,\ 4.52,\ 12
$$

about zero. Set $b=10^{-7}$, $t=.0076$ and $\rho=.00386$. Write $F$ for the unconditioned logistic CDF, $u=F(-12)$, $s=1-2u$, $L(x)=\log(1+e^x)$, and $V_0=G_T/2$ for the conditioned law. Write $H$ for its differential entropy, $B=\|\mathbb E r_X\|^2$ and $T=\mathbb E\|r_X\|^2$ for its continuous residual moments, before midpoint rounding. Integrals and differences in the sums below run over the eleven bins $[l,r]$ on the positive half, with $w=r-l$.

$$
\begin{aligned}
H&=2[(1-u)(1-\log(1-u))-u(1-\log u)]/s+\log s,\\
V_0&=[s-24u(1-u)]/s^2,\\
B&=(2/s^2)\sum [\Delta L-\Delta F-(\Delta L)^2/w],\\
T&=(2/s)\sum\int_l^r F'(x)(x-l)(r-x)/w\,dx.
\end{aligned}
$$

For the entropy substitute $v=F(x)$, uniform on $[u,1-u]$ under conditioning. For $V_0$ the integrand is $(F-u)(1-u-F)/s^2=[F'-u(1-u)]/s^2$. For $B$ the mean residual on a bin equals the centered survival function there. Subtracting its bin average gives an integrated squared deviation of $F/s$, evaluated using $L'=F$ and $F^2=F-F'$. For $T$ use the diagonal $w(v-v^2)$ of the residual kernel.

On a fixed coarse bin the absolute change of the residual kernel on moving one argument is at most its displacement. It vanishes on bin boundaries and between different bins, so the same Lipschitz bound holds on the full interval. The diagonal itself is 1-Lipschitz, by its displayed quadratic formula. After moving points to fine midpoints and rounding type counts, changes in $G_n/2,B,T$ are bounded by $b/2,b,b/2$, respectively, up to $o(1)$ each. The projected variance before rounding is $V_0-T+B>0.9$, and stays positive afterwards. Substituting $V=G_n/2-T_n+B_n$ in the close-pair estimate gives a valid limiting half-distance bound

$$
 D/2=(1-t)(V_0+B)+tT+2b .
$$

The outward interval check gives $H>1.9998525$, $V_0<.999865$, $B<.001538$, $T<.0793$, and $22J(t)<.003859$. To bound the integral for $T$, subdivide each bin into steps of length $.001$. On each step take the conditioned probability mass times the value of the diagonal at the midpoint plus $.0005$ times that mass. The Lipschitz bound makes this an upper sum. All numerical inputs are rational and all transcendental functions in the check use 40-digit interval arithmetic. It gives $(H-\rho)/(2\sqrt{D/2})>1.0008054$ and $(D/2)\exp(2+\rho-H)<.998388$. [Reproducible interval calculation](endpoint_projection_certificate.py)

## Passage to integers

Let $p_i$ range over the $n$ odd primes up to $y$, $L=\log y$, and $A=\lfloor y/e\rfloor$. Use rows of integer exponents $v_i$ requiring $v_i/A$ to have the specified fine-bin counts. Each bin offers at least $Ab-1$ integers. The multinomial formula gives at least $N=\exp(n(\log A+H+o(1)))$ rows as a lower bound. Group $T_v=\prod p_i^{v_i}$ by unit-width bins in $\log T_v$ and by their odd residue modulo $2^k$. There are $O(nAL)$ real bins. Choose the largest $k$ for which $2^{k-1}$ times the number of real bins times $\lceil e^{n\rho}\rceil$ is at most the number of rows. Then $k\log 2\ge n(\log A+H-\rho+o(1))$ and a cell contains the required number of rows. Unique factorization distinguishes the original rationals even when their midpoint vectors coincide.

For a close pair write its quotient $U/V_0>1$ in lowest terms. Then $2^k\mid U-V_0$, $\log(U/V_0)\le1$, and $\log U\le (1+nAL(D+o(1)))/2$. In the primitive triple $(U-V_0,V_0,U)$, the radical of $UV_0$ is at most the product of the odd primes through $y$, while $\operatorname{rad}(U-V_0)\le(U-V_0)/2^{k-1}$. The prime number theorem and partial summation give $\sum_i\log p_i/n=L-1+o(1)$. Thus

$$
 \log(c/R)\ge (H-\rho+o(1))y/L,\qquad
 \log c\le (D/(2e)+o(1))y^2.
$$

The first inequality forces unbounded $c$. Since $\sqrt{s}/\log s$ is eventually increasing, the claimed limsup is at least $2\sqrt e(H-\rho)/\sqrt{D/2}$. With equal bins the ratio to $4\sqrt e$ exceeds $(1-2.155\cdot10^{-6})(1+3.725\cdot10^{-6})>1+10^{-6}$. With the 22 bins the certificate puts the same ratio above $1.0008$.

## Where the extra divisibility and small real gap occur

The same coefficient can be attained with a small summand, or with repeated factors at any fixed set of specified primes. Choose nonnegative weights $\gamma_\infty,\gamma_1,\ldots,\gamma_j$ with sum one and distinct fixed primes $q_1,\ldots,q_j$. There is a sequence of the triples above for which, in addition to the endpoint bound with coefficient $6.6$,

$$
 \liminf\frac{\log(c/a)}{\sqrt{\log c}}
 \ \ge\ \gamma_\infty\sqrt{2e/D},
 \qquad
 \liminf\frac{v_{q_i}(a)\log q_i}{\sqrt{\log c}}
 \ \ge\ \gamma_i\sqrt{2e/D}\quad(1\le i\le j).
$$

Here $a=U-V_0$. To prove this, omit the $q_i$ from the exponent primes. This removes finitely many primes and preserves both prime asymptotics. Let $C_A\ge1$ be an upper bound of order $O(nAL)$ on the length of the real log range plus two. Put $W=\log N-n\rho-\log C_A-2$, with $N$ the actual number of rows. In the argument one may replace $\log N$ by the multinomial lower bound $n(\log A+H+o(1))$ to ensure $W/y\to1$; alternatively the multinomial upper bound gives this convergence directly. Use real bins of width $\exp(-\gamma_\infty W)$ and residue classes modulo $\prod_i q_i^{\lfloor\gamma_i W/\log q_i\rfloor}$. The number of cells is at most $C_A e^W$. The reserve of rows therefore suffices for the identical spherical-code estimate. Each residue is a unit at the selected primes, so \(a\) is divisible by every prescribed power. The real bin implies $a/c\le\gamma'$ with $\gamma'=\exp(-\gamma_\infty W)$ since $1-e^{-x}\le x$ for $x\ge0$.

Together the real gain and the removable repeated factors give $\log(c/R)\ge W-\sum_i\log p_i-O_{q_1,\ldots,q_j}(1)$; here the sum is over the exponent primes. More explicitly, each $q_i$ with prescribed exponent $k_i\ge1$ saves $(k_i-1)\log q_i$ in $\log\operatorname{rad}(a)$. Thus the original lower bound on $\log(c/R)$ holds, and $\log c\le (D/(2e)+o(1))y^2$ gives the stated simultaneous inequalities. With all weight at infinity this gives primitive smooth neighbors $V_0<U$ with $(U-V_0)/U\le\exp(-(1+o(1))y)$.

## Connection with translative packing

The same fixed histogram defines a subset $S_n\subset\mathbb R^n$ of volume at least $\exp(n(H+o(1)))$ by the multinomial formula with bin volume $b$. For any fixed $D'>D$ and large $n$, a translate contains fewer than $\lceil e^{n\rho}\rceil$ mutually $nD'$-separated points in the ℓ1 norm. In a packing by translates of the ball of radius $nD'/2$, average the number of centers in a translate of $S_n$ over a large cube. For fixed $n$, the boundary enlargement by the bounded diameter of $S_n$ contributes a relative $o(1)$ as the cube grows. The packing density is therefore at most $\lceil e^{n\rho}\rceil\operatorname{vol}(B_1(nD'/2))/\operatorname{vol}(S_n)$. The ball volume is $(nD')^n/n!\$. Sending $n\to\infty$ and then $D'\downarrow D$ proves

$$
 \limsup_n \Delta_1(n)^{1/n}\le eD\exp(\rho-H)
 < (2/e)\,(.9984).
$$

This comparison concerns translates with a common orientation. Sah, Sawhney, Stoner and Zhao give Rankin's comparison bound in §3.2. No priority claim is made. [Superball packing bounds, equation (3.1)](https://arxiv.org/pdf/1904.11462)
