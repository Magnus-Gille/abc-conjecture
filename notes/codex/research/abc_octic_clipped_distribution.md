# The law of valuations beyond order three on fixed progressions

Work note, 2 December 2026. This is a consequence of the separate octic fourth-power determinant calculation, including its nonformal prerequisites. It applies to the octic itself and, using the elementary quadratic and quartic estimates below, to all first four layers together.

Write
$$
 h(c)=c^8-32c^6+160c^4-256c^2+128,\quad f(c)=c^2-2,\quad g(c)=c^4-8c^2+8.
$$
Take either $F=h$ or $F=fgh$. Throughout $c=2t+1$ and $t$ runs on a fixed progression $t\equiv r\bmod M$. Define
$$
 K_F(c)=\prod_p p^{(v_p(|F(c)|)-3)_+},\qquad L_3(F,c)=\log K_F(c).
$$

**Proposition.** The law of $K_F$ on $1\le t\le T$, $t\equiv r\bmod M$, converges in total variation to the independent prime law specified below, with discrepancy $O_{M,\epsilon}(T^{-0.0019+\epsilon})$. This uniform bound applies to every test function of absolute value at most one. Every fixed positive integral moment of $L_3$ has the same power-saving asymptotic, with an arbitrarily small additional $\epsilon$. In particular the fourth-power-free counting probability and the first log mean have power-saving errors.

For $M=1$ the first log mean is
$$
 \mu_F=\sum_{p\text{ odd}}\frac{b_p\log p}{p^3(p-1)} .
$$
Here $b_p=8\mathbf1_{p\equiv\pm1\ (32)}$ for $F=h$. For $F=fgh$ add $2\mathbf1_{p\equiv\pm1\ (8)}+4\mathbf1_{p\equiv\pm1\ (16)}$. The probability $K_F=1$ is $\prod_p(1-b_p/p^4)$. On the whole layer product this is the probability that $W_4$ is cube-free. It leaves large primes of exact valuation 2 or 3 uncontrolled for squarefreeness of $F$.

### Local law

For an odd prime write $e=v_p(M)$ and $B=2r+1$. If $e=0$, the limiting untruncated valuation $Z_p$ satisfies $\Pr(Z_p\ge j)=b_p/p^j$ for $j\ge1$. If $e>0$ and $v_p(F(B))<e$, it is constant $v_p(F(B))$. If $e>0$ and $p^e\mid F(B)$, its tail is 1 up to $j=e$ and $p^{e-j}$ after that. The prime 2 has zero valuation. This follows by simple Hensel lifting and the uniform distribution of $c$ over its fixed $p^e$ residue. The individual layer roots are disjoint at odd primes, by the pairwise resultants, and every root is simple. The finite-prime limits are independent by CRT. The integer $K_\infty=\prod_p p^{(Z_p-3)_+}$ is finite almost surely by $\sum_{p\nmid M}b_p/p^4<\infty$. Its fixed-progression log mean is $\sum_p\log p\sum_{j\ge4}\Pr(Z_p\ge j)$. If any local condition forces valuation at least four, the fourth-power-free probability on that progression is zero.

### Prime tail needed

Use a dyadic shell $X<c\le2X$ and set $Q=X^{197/200}=X^{0.985}$. The determinant computation in `abc_octic_fourth_power_audit.md` together with the widened lower band gives $O(X^{0.9981})$ odd inputs with $p^4\mid h(c)$ for some $p>Q$. In the first band take $b_+=4.06$ in place of 4 and retain $\eta_+=1.08,m=0.66,w=m/7,t_*=0.29,\tau=10^{-6}$. The inequalities have ratios greater than 1.00806017 and 1.46783599, and its upper count exponent including $8\tau$ is 0.98374719. The seven global cells are unchanged with worst exponent 0.99802215. Reserve the remaining margin for the affine-counting epsilon and dyadic prime bands. The inequality $p^4>X$ used for a fixed left block still holds. These are source-level mathematical proofs using OpenAI's generic weighted determinant arguments; the specialization has no end-to-end Lean proof here. [Manuscript, §§3–7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

The smaller layers have the same prime bound. No $p>Q$ can have $p^4\mid f(c)$ at large $X$. If $p^4\mid g(c)$, put $k=g(c)/p^4\ll X^{0.06}$, and write $k=da^2$ with $d$ squarefree. Then $(c^2-4)^2-d(ap^2)^2=8$. For $d=1$ factor 8 over the rationals. For $d>1$ the totally positive generator $c^2-4+ap^2\sqrt d$ has norm 8 and its large embedding lies in an interval $[C_1X^2,C_2X^2]$ of fixed multiplicative length. There are at most four integral ideals of norm 8 in a quadratic number field, by the possibilities for the prime 2. Two generators of any such ideal differ by a totally positive norm-one unit, whose large embedding, if above one, is at least $(3+\sqrt5)/2$ by integer trace. Hence each $k$ has $O(1)$ possibilities on this shell, uniformly in $k$. The number of additional inputs is $O(X^{0.06})$. This extension and the cutoff 0.985 were independently supplied in the companion peer review.

### Total variation by divisor inversion

Write $D=\deg F$ and $H=C X^D$ for a fixed upper bound on $|F(c)|$. Let $w$ be any function on positive integers with $|w|\le1$, and put $a=w*\mu$. Then $|a(d)|\le2^{\omega(d)}$, $w(K)=\sum_{d\mid K}a(d)$. If $q=\operatorname{rad}(d)$, then
$$
 d\mid K_F(c)\quad\Longleftrightarrow\quad d q^3\mid F(c).
$$
For each $d$, the number of such inputs on the progression equals the number of inputs in the progression times its exact local probability $\lambda_M(d)=\Pr(d\mid K_\infty)$, with error $O_M(14^{\omega(d)})$. Indeed there are at most $14^{\omega(d)}$ root classes modulo $d q^3$ for odd $d$. Intersect each with the fixed residue class for $c\bmod2M$ and count the resulting progression with endpoint error $O(1)$. Even $d$ contribute nothing. Likewise $\lambda_M(d)\le 2M\,14^{\omega(d)}/(d q^3)$.

For $q\le Q$, the number of $d\le H$ with support exactly $q$ is $O_\epsilon(X^\epsilon)$ uniformly. For any fixed $\delta>0$ bound it by
$$
 H^\delta\prod_{p\mid q}(1-p^{-\delta})^{-1}\le H^\delta (1-2^{-\delta})^{-\omega(q)}.
$$
Uniformly for $q\le H$, $C^{\omega(q)}=X^{o(1)}$ for fixed $C$. Taking $\delta$ small proves the claim. Consequently the sum of all rounding errors, including the coefficients $a(d)$, is $O_{M,\epsilon}(Q X^\epsilon)$.

To remove $q>Q$ on the finite sample, if $q>Q$ divides $K_F(c)$ then $q^4\mid F(c)$. Either $q$ has a prime divisor above $Q$, covered by the prime-tail bound, or some squarefree $v\mid q$ satisfies $X^{1/4}\le v\le Q$. Indeed take any such single prime if available. Otherwise, multiply prime divisors until crossing $X^{1/4}$, which gives $v\le X^{1/2}$. The latter case lies in the union $v^4\mid F(c)$, of size
$$
 \ll_\epsilon\sum_{X^{1/4}\le v\le Q} v^\epsilon (X/v^4+1)
 \ll_\epsilon X^{1/4+\epsilon}+Q X^\epsilon .
$$
Each exceptional input costs at most $\sum_{d\mid K_F(c)}2^{\omega(d)}\le\tau(K_F(c))^2=X^{o(1)}$ in the inversion. Thus every discarded finite-sample term together costs $O_{\epsilon}(X^{0.9981+\epsilon})$.

The limiting series is absolutely convergent. For $q>Q$ its absolute tail is at most
$$
 2M\sum_{q>Q}\frac{28^{\omega(q)}}{q^4}\prod_{p\mid q}(1-1/p)^{-1}
 \ll_{M,\epsilon} Q^{-3+\epsilon}.
$$
For $d>H$, a Rankin bound with multiplier $(d/H)^{1/2}$ bounds the tail by $O_M(H^{-1/2})$, since $\prod_p(1+28p^{-3}\sum_{a\ge1}p^{-a/2})<\infty$. We can therefore replace the truncated series by $\sum_d a(d)\lambda_M(d)=\mathbb E w(K_\infty)$. Division by the number of progression inputs $\asymp_M X$ proves the uniform error. Dyadic summation extends the same exponent to initial intervals. The constants may depend on the fixed progression modulus and the determinant specialization.

Finally $\mathbb E K_\infty^s<\infty$ for every $0<s<1$, by the local geometric tails and a convergent Euler product. To transfer fixed powers of $\log K$, truncate the test at $(\log H)^j$ and divide by this bound to apply total variation. Values in the actual sample never exceed $H$. The omitted limiting log moment is $O_{M,j}(H^{-1/4})$, for example by the $s=1/2$ moment. This proves the claimed log-moment asymptotics. More generally the same truncation gives convergence of the Mellin moments for $0<s<0.0019/D$.

### Simpler independent check of the first moment

Expand $L_3=\sum_p \log p\sum_{j\ge4}\mathbf1_{p^j\mid F(c)}$. Each prime $p\le Q$ has $O(\log X/\log p)$ exponents $j$ with $p^j\le H$. Its total CRT rounding error is $O_M(\log X)$, giving $O_M(Q\log X)$ over these primes. Omitting geometric tails with $p^j>H$ costs $O_M(XQ\log X/H)$ for the expected shell sum. For $p>Q$ each of the $O(X^{0.9981})$ exceptional inputs contributes at most $\log H$ in the aggregate. The limiting mean from $p>Q$ is $O_{M,\epsilon}(Q^{-3+\epsilon})$. These estimates recover the same first-mean error independent of the total-variation argument.

This law records only valuations in excess of three. It gives neither the natural density of $W_4=1$ nor the law of $W_4$. Its fixed-progression constants have no claimed uniformity as the modulus grows with sample size.

For the unrestricted $t$ progression, directed summation through $p\le10^6$ gives
$$
 0.00003140584493942909<\mu_h<0.00003140584493946683,\qquad
 0.00219509120036949742<\mu_{fgh}<0.00219509120036956346 .
$$
The corresponding absolute tails are at most $b_{\max}\,(N/(N-1))(\log N/3+1/9)/N^3$ at $N=10^6$, by comparison with the integral of $\log(x)/x^4$. The independent enclosure script is `abc_octic_clipped_mean_check.py`.
