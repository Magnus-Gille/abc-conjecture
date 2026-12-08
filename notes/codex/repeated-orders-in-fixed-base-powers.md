# Sparse primitive repeated powers in fixed-base power differences

Let $a,b$ be fixed positive coprime bases and let the two positive exponents be $m,n$. Use either sign and omit zero differences. Put $g=(m,n)$, $H=\max(a^m,b^n)$, $A=H^{1/g}$, and $B=\min(a^m,b^n)^{1/g}$, so $A,B$ are coprime positive integers. In the nontrivial asymptotic range $A>B$. Set $M=A^g\pm B^g$ and let $Y=g\exp(\beta\log g/\log\log g)$ with fixed $0\le\beta<1/104$. For odd $p\mid M$, define $d_p=\operatorname{ord}_p(A/B)$ and $w_p=v_p(A^{d_p}-B^{d_p})$. Put
\[
 \mathcal D=\{d_p:p>Y,\ p\mid M,\ w_p\ge2\},\qquad k=|\mathcal D|.
\]
Then uniformly as $g\to\infty$,
\[
 \log\frac{M}{\operatorname{rad}M}
 \le (\log A)\sum_{d\in\mathcal D}\varphi(d)+o(g\log A)
 \ll (\log A)\varphi(g)\log(2+k)+o(g\log A).
 \]
In particular, abc holds on any such sequence with $\varphi(g)\log(2+k)=o(g)$. It permits arbitrary valuations and arbitrarily many repeated primes in the selected orders, alongside unrestricted singleton primes. It also permits arbitrary repetitions below $Y$. For bounded $k$, it is enough that $g$ be divisible by a growing primorial. The assertion is a criterion on a subfamily and supplies no infinitude claim for indices satisfying the repeated-order budget.

For the minus sign use the order universe $d\mid g$. For the plus sign use $d\mid2g$, $d\nmid g$. LTE for odd $p$ gives $v_p(M)=w_p+v_p(g)$ since $p\nmid d_p$ and a plus prime is absent from $A^g-B^g$. Summing the lifts gives at most $\log g$ of log mass. The prime 2 costs $O(\log A+\log g)$ by the even-prime LTE formula. By Möbius inversion the primitive part at any given order $d$ divides $\Phi_d(A,B)$ and
\[
 \log\Phi_d(A,B)=\varphi(d)\log A+O(\tau(d)\log A),
\]
since $1/A\le 1-(B/A)^r\le1$. Summing the errors over all $d\mid2g$ costs at most $\tau(2g)^2\log A=g^{o(1)}\log A$. Hence only the total valuation mass below $Y$ and the listed totient sum are needed. [Stewart, cyclotomic factorization and Lemma 3](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/acta-arith-1975.pdf)

Here is a short proof that the prime powers below $Y$ have total logarithmic mass $o(g\log A)$. It suffices to work with the minus sequence at exponent $N=g$ or $N=2g$, the latter covering the plus sign. Put $L=\log N/\log\log N$ and $T=e^{\gamma L}$ with $0<\gamma<1/104-\beta$. For orders $d\mid N$, $d<N/T$, use the totient bound. If $U$ is uniform modulo $N$ and $J=(U,N)$, then $\Pr(J=j)=\varphi(N/j)/N$, and
\[
 \mathbb E\log J\le\sum_{p\mid N}\frac{\log p}{p-1}=O((\log\log N)^2)=o(L).
\]
For the displayed bound split at $(\log N)^2$ and bound the small-prime sum by the corresponding integer sum. Markov gives $\sum_{d<N/T,\ d\mid N}\varphi(d)=o(N)$. For larger orders, there are at most $T+1$ indices. For each $d$, at most $O(YT/N+1)$ primes $p\le Y$ can satisfy $p\equiv1\pmod d$. Since $p\ge N/T$, Stewart bounds their primitive exponent by $p\log A\exp(-(1/52+o(1))L)$, uniformly since $\omega(AB)$ is fixed. Including the factor $\log p$, the total large-order contribution is
\[
 O\!\left(N\log A\exp((2\beta+2\gamma-1/52+o(1))L)\right)=o(N\log A).
\]
The LTE and cyclotomic errors above are also negligible. [Stewart, Theorem 1.2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf)

To bound the budget, observe that $\varphi(d)\varphi(N/d)\le\varphi(N)$, for every $d\mid N$. Also $\#\{j:\varphi(j)\le X\}=O(X)$. Indeed $\sum_{j\le U}(j/\varphi(j))^2=O(U)$ by expanding the Euler factors into a squarefree divisor sum with absolutely summable mean. On each interval $2^i X<j\le2^{i+1}X$, the condition requires $j/\varphi(j)>2^i$, so the number is $O(X2^{-i})$. It follows that the sum of $1/\varphi(j)$ over any $k$ distinct integers is $O(\log(2+k))$, by ordering their totients. Apply this to $j=N/d$ for the selected orders, with $N=g$ or $N=2g$, and $\varphi(2g)\le2\varphi(g)$. The logarithm is necessary for this abstract totient estimate since, if $N$ is a square multiple of $\operatorname{lcm}(1,\ldots,k)$, then $\varphi(N/j)=\varphi(N)/j$ for every $j\le k$.

Finally $\log M=g\log A+O(\log A)$ since $A>B$ are distinct integers. The radical of the original primitive triple is $\operatorname{rad}(ab)\operatorname{rad}M$, and its largest entry has logarithm $g\log A+O(1)$. This proves the stated abc criterion.

## A lower bound with no condition on the common exponent

Suppose there are at most $r$ repeated primes of $M$ outside a fixed finite set $S$, with no bound on the singleton primes or on the exponents of the repeated primes. Write $M=Q M_S\prod_{i=1}^{j}p_i^{e_i}$ with $j\le r$, $Q$ squarefree, and $M_S$ supported on $S$. Then
\[
 \log\operatorname{rad} M\gg_{a,b,S,r}
 \left(\frac{\log H}{\log\log(3H)}\right)^{1/(r+1)}.
\]
Choose a fixed prime of the base that gives $H$, at which the signed quotient of $M$ by the other power is $1$ plus or minus a quotient of depth $\gg_{a,b}\log H$. This place is a unit place for the other power and for $M$, by coprimality. Apply the local logarithm bound with $Q$ as the moving coefficient and the fixed base primes, the primes in $S$, and the $j$ moving repeated primes as generators. Omit the chosen place from the list if necessary, as its exponent is zero. The actual quotient omitting $Q$ has height $O(\log H)$. The resulting upper bound for the depth is
\[
 O_{a,b,S,r}\left(\max(1,\log Q)\prod_{i=1}^{j}\log p_i\cdot\log\log(3H)\right).
\]
All the height factors are $O(1+\log\operatorname{rad}M)$. If the group element is torsion, the same weaker bound follows directly from the height of $Q$. This proves the result without an archimedean imbalance assumption. [Győry, Proposition 5](https://arxiv.org/pdf/1901.11289)

The bare bounded-repeat hypothesis still leaves a quantitative primitive-Wieferich obstruction at prime common exponent. For example, for a prime index $\ell$ and $M=2^\ell-1$, a unique repeated prime $p$ has order $\ell$, and its entire loss is $(v_p(2^{p-1}-1)-1)\log p$. To finish abc in this branch would require showing this is $o(\ell)$ even if all other primes form an unrestricted squarefree cofactor. Stewart rules out a fixed positive loss from a bounded number of primes $p\le \ell\exp(\gamma\log\ell/\log\log\ell)$ for $\gamma<1/52$, by his individual valuation bound. The larger primitive powers are uncontrolled by these arguments. Even squarefreeness of every prime-index Mersenne number is a separate conjectural question, and the size bound needed here does not require full squarefreeness. [Rotkiewicz, On the square-freeness of Fermat and Mersenne numbers](https://msp.org/pjm/1967/22-3/pjm-v22-n3-p15-s.pdf)

## The sharp primorial budget

Write $P(z)=\prod_{p\le z}p$ and let $\rho$ be the Dickman function. Define
\[
 F(u)=e^{-\gamma}\int_0^u\rho(v)\,dv\qquad(u\ge0),
\]
where $\gamma$ is Euler's constant. For fixed $u>0$, if $g=P(z)$ and $k=\lfloor z^u\rfloor$, the sum of the $k$ largest $\varphi(d)/g$ over $d\mid g$ converges to $F(u)$. For the plus order set $d\mid2g$, $d\nmid g$, the same limit holds. More generally, for every $g$ divisible by $P(z)$ and any selection of at most $z^u$ orders, their normalized totient sum has limsup at most $F(u)$, uniformly in the extra factors of $g$.

For $g=P(z)$, write $J=g/d$. In the probability distribution giving $d$ weight $\varphi(d)/g$, the prime inclusions in $J$ are independent with probability $1/p$. Equivalently, the weight of each $J=j$ is $(\varphi(g)/g)/\varphi(j)$. We first compute the distribution of $\log J/\log z$ directly. Put $f(j)=\mu^2(j)j/\varphi(j)$ and write $f=1*b$ as a Dirichlet convolution. Its prime-power factors are
\[
 b(p)=1/(p-1),\quad b(p^2)=-p/(p-1),\quad b(p^r)=0\ (r\ge3).
\]
Thus $\sum_{j}|b(j)|/j<\infty$ and $\sum_j b(j)/j=1$, the last Euler product having every factor equal to 1. Writing $\Psi(x,z)$ for the number of $z$-smooth integers at most $x$, convolution gives
\[
 A(x,z):=\sum_{j\le x,\ P^+(j)\le z}f(j)
       =\sum_{d\le x,\ P^+(d)\le z}b(d)\Psi(x/d,z).
\]
For fixed $v>0$, Dickman's asymptotic and dominated convergence give $A(z^v,z)/z^v\to\rho(v)$. For each fixed $d$, the cutoff is $z^v/d$, whose log ratio tends to $v$ in the uniform fixed-range smooth-number asymptotic. Every summand divided by $x$ is bounded by $|b(d)|/d$. Partial summation and this same uniform bound give
\[
 \frac1{\log z}\sum_{j\le z^u,\ P^+(j)\le z}\frac{\mu^2(j)}{\varphi(j)}
 =\frac{A(z^u,z)}{z^u\log z}+\int_0^u\frac{A(z^v,z)}{z^v}\,dv
 \longrightarrow\int_0^u\rho(v)\,dv.
\]
Mertens' prime product now shows $\Pr(J\le z^u)\to F(u)$. In particular $F(u)<1$ for finite $u$, since $\rho$ is positive and $F(u+1)\le1$. [de Bruijn, (1.1)–(1.5)](https://people.clas.ufl.edu/alladik/files/de-bruijn-on-the-number-of-positive-integers-le-x-and-free-of-prime-factors-gt-y-1951.pdf)

In the squarefree primorial, sorting the largest $\varphi(d)$ means sorting the smallest $\varphi(j)$. For fixed $0<\delta<u$, all $j\le z^{u-\delta}$ occur among the first $k$, since the total number of integers with $\varphi(j)\le z^{u-\delta}$ is $O(z^{u-\delta})$. Conversely there are $\gg z^{u+\delta}$ squarefree $z$-smooth integers at most $z^{u+\delta}$. This follows by expanding $\mu^2(j)=\sum_{d^2\mid j}\mu(d)$, applying Dickman's asymptotic after each fixed $d$, and dominating by $d^{-2}$. The limiting density is $\rho(u+\delta)/\zeta(2)$. Thus the $k$-th smallest totient is at most $z^{u+\delta}$, and all selected $j$ satisfy $j\le z^{u+\delta}P(z)/\varphi(P(z))=z^{u+\delta+o(1)}$. Squeezing and then sending $\delta$ to zero proves the limit for the top weights.

For an arbitrary multiple $g$ of $P(z)$, any selection of at most $z^u$ divisors with $\varphi(g/d)>z^{u+\delta}$ has total weight at most $z^{-\delta}$, since $\varphi(d)\varphi(g/d)\le\varphi(g)\le g$. For the others their total is bounded by $\Pr(\varphi(J_g)\le z^{u+\delta})$, where $J_g=(U,g)$ for uniform $U\bmod g$. Under this distribution the prime-adic valuations of $J_g$ are independent, and each inclusion has probability $1/p$. Couple the primorial variable $J$ to the first-level inclusions among primes $p\le z$. Then $J\mid J_g$, so $\varphi(J)\le\varphi(J_g)$. This bounds the last probability by
\[
 \Pr\left(J\le z^{u+\delta}P(z)/\varphi(P(z))\right),
\]
whose limit is $F(u+\delta)$. This proves the uniform limsup upon sending $\delta$ to zero.

For the plus sign write $g=2^s m$ with $m$ odd. Its order factors are $d=2^{s+1}d'$, $d'\mid m$, and $\varphi(d)/g=\varphi(d')/m$. The odd primorial version of the distribution above omits just the independent factor 2 in $J$, which changes $\log J/\log z$ by $O(1/\log z)$. The ordering argument is unchanged since there are still $\gg z^v$ odd squarefree smooth integers below $z^v$ (map each even one to its odd half). The coupling now uses the odd part $m$, proving the plus claim for both the exact primorial and its multiples.

Thus for the conditional repeated-order budget $k\le z^u$ on common exponents divisible by $P(z)$, the power-pair radical has logarithm at least $(1-F(u)-o(1))\log H$. If $k=z^{o(1)}$, let $u\downarrow0$ to recover the full abc estimate. For exact $g=P(z)$ this is $k=(\log g)^{o(1)}$. The sharpness refers to the available totient mass of the order set, with no claim that the arithmetic repeated primes realize its optimum.
