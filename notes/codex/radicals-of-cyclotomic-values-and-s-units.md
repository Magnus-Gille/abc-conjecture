# Radical growth for fixed-base binomials

For fixed coprime integers $a>b>0$ and either sign,
\[
 \liminf_{n\to\infty}
 \frac{\log\operatorname{rad}(a^n\pm b^n)\,\log\log n}{(\log n)^2}\ge\frac34.
 \tag{1}
\]
All constants implicit in the proof below may depend on $a,b$. The order of magnitude of this lower bound, without the coefficient $3/4$, also follows directly from Pastén's subexponential bound for imbalanced abc triples, applied with the small summand $b^n$. The local cyclotomic normalization used here is the one used by Stewart to bound the largest prime factor. [Pastén, Theorem 1.4(1)](https://arxiv.org/pdf/2312.03566) · [Stewart, 1975, §§2–4](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/acta-arith-1975.pdf)

## Cyclotomic factors and the logarithm estimate

Write $h=\log n$ and $z=b/a$. In the minus case put $m=n$, $t=0$, $w=z$, $\eta=-1$, and $D=d$ for every $d\mid m$ under consideration. In the plus case write $n=2^s m$ with $m$ odd, put $t=s\log 2$, $w=z^{2^s}$, $\eta=1$, and $D=2^{s+1}d$. In these conventions the normalized cyclotomic factor is
\[
 G_d:=\Phi_D(a,b)/a^{\varphi(D)}
   =\prod_{r\mid d}(1+\eta w^r)^{\mu(d/r)}.
 \tag{2}
\]
The factors $\Phi_D(a,b)$ for $d\mid m$ multiply to the binomial in question. In the plus case this follows by removing the factors of $a^n-b^n$ from those of $a^{2n}-b^{2n}$.

Let $L_D=\sum_q\log q$, summed over primes $q\mid\Phi_D(a,b)$ with $\operatorname{ord}_q(a/b)=D$. They are disjoint for different $D$ and satisfy $q\ge D+1$. An odd $q\nmid ab$ with order $f$ satisfies $v_q(a^k-b^k)=v_q(a^f-b^f)+v_q(k/f)$ when $f\mid k$, and zero otherwise. Möbius inversion gives the same initial valuation at $D=f$, valuation 1 at $D=fq^j$ for $j\ge1$, and zero otherwise. Since $f\mid q-1$, any nonprimitive odd prime is the largest prime of $D$. For $q=2$ and odd $a,b$, the valuations of the cyclotomic factors are $v_2(a-b)$ at $D=1$, $v_2(a+b)$ at $D=2$, 1 at $D=2^j$ for $j\ge2$, and zero otherwise, by the even-prime LTE formula. If one of $a,b$ is even, all factors are odd. Thus for $D>2$ there is at most one nonprimitive prime, with exponent 1. The finitely many small indices may be absorbed in a constant throughout. [Stewart, Lemma 3](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/acta-arith-1975.pdf)

Use a rational normalizing factor $C_d$ for which $0<|G_d/C_d-1|\ll w^k$, and let $H_d=\max(1,h_{\mathbf Q}(C_d))$ with $h_{\mathbf Q}$ the logarithmic rational height. View $G_d/C_d$ as a product of powers of $a$, the prime factors of $\Phi_D$, and $C_d$. All exponents are $O(n)$ since $\Phi_D(a,b)\le(a+b)^D$, $D\le2n$, and the exponent of $C_d$ is $-1$. For $r$ positive rational bases with integer exponents bounded by $B$, Matveev gives the bound
\[
 \log|\Lambda|>-1.4\,30^{r+3}r^{4.5}(1+\log B)\prod_{j=1}^r A_j,
 \qquad A_j\ge\max(h_{\mathbf Q}(\gamma_j),|\log\gamma_j|,0.16),
\]
when $\Lambda=\prod_j\gamma_j^{b_j}-1\ne0$. This explicitly permits growing $r$ and dependent bases. Absorb $r^{4.5}$ into a constant to the power $r$. Comparing with the local upper bound and taking logarithms gives
\[
 t+\log k-\log H_d
 \le O(\log h)+\sum_{q\ \mathrm{primitive}}\log(C\log q),
 \tag{3}
\]
where $C$ is fixed. The nonprimitive factor costs at most $O(\log h)$ in (3). For sufficiently large fixed $C$, the function $(\log C+\log u)/u$ decreases for $u\ge\log 2$. Since $q\ge D+1$, the last sum in (3) is at most $(\log h+O(1))L_D/\log D$. Consequently, if $t+\log k-\log H_d\ge\lambda_d-O(1)$ and $0<W_d\le\log D$, then
\[
 L_D\ge\frac{W_d(\lambda_d-O(\log h))}{\log h+O(1)}.
 \tag{4}
\]
A nonpositive right side can be ignored. We take $W_d=t+\log d$, including $W_1=t$ for the plus factor when $t>0$. [Bugeaud–Mignotte–Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

## The normalizing factors

The following list gives lower bounds for $\lambda_d$. Write $p,q$ for distinct primes.

| $d$ | $C_d$ | $k$ | $\lambda_d$ |
| --- | --- | --- | --- |
| $1$ in the plus case | $1$ | $1$ | $t$ |
| $p$ | $(1+\eta w)^{-1}$ | $p$ | $\log p$ |
| $p^j$, $j\ge2$ | $1$ | $p^{j-1}$ | $t+(j-1)\log p$ |
| $pq$, $p<q$ | $1+\eta w$ | $p$ | $\log p$ |
| $pq$, $p<q$ | $(1+\eta w)/(1+\eta w^p)$ | $q$ | $\log q-\log p$ |
| $p^j q^k$, $j,k\ge1$, $j+k>2$ | $1$ | $p^{j-1}q^{k-1}$ | $t+\log(p^{j-1}q^{k-1})$ |

The approximation estimates follow from (2) with at most four factors, and with denominators bounded below by a fixed power of $1-z$. The varying normalizers have logarithmic height $O(2^s)$, or $O(2^s p)$ for the second choice at $pq$, with $2^s=1$ by convention in the minus case. This gives the listed gains after taking the second logarithm in (3).

Here are nonvanishing checks. The prime-power comparisons are between two distinct powers of $w$, or between $1+\eta w^p$ and 1. For the second normalization at $pq$, compare $1+\eta w^{pq}$ with $1+\eta w^q$. For the first, clearing the denominator and dividing the difference by $w^p$ gives, up to sign, a monic integer polynomial with constant coefficient $\pm1$. It cannot vanish at rational $0<w<1$. In the last row, set $u=p^{j-1}q^{k-1}$ and $v=w^u$. Clearing the denominator of $(1+\eta v)(1+\eta v^{pq})/((1+\eta v^p)(1+\eta v^q))-1$ and dividing by $v$ also gives a monic integer polynomial with constant coefficient $\pm1$. This handles the plus sign even when the unnormalized difference changes sign on the real interval.

## Summing the gains

If $\tau(m)>h$, use one primitive prime for every cyclotomic index $D$ outside the finite Zsigmondy exceptions. Their total log mass is at least $\frac12\tau(m)h-O(1)$ since $\sum_{d\mid m}\log d=\frac12\tau(m)\log m$. In the plus case the factor $2^{s+1}$ only increases the bound. Hence assume $\tau(m)\le h$, so $k_0=\omega(m)=O(\log h)$. [Stewart, 1975, Introduction](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/acta-arith-1975.pdf)

Write $m=\prod_i p_i^{e_i}$ and $x_i=e_i\log p_i$. First omit the tag $t$ and write $\lambda_d^{(0)}$ for the listed gain at $t=0$. For a single prime use $p$ when $e_i=1$, both $p,p^2$ when $e_i=2$, both $p^2,p^3$ when $e_i=3$, and $p_i^{e_i}$ when $e_i\ge4$. The sum of $(\log d)\lambda_d^{(0)}$ is at least $3x_i^2/4$ in each case. A squarefree single contributes the stronger $x_i^2$.

For each pair of distinct primes choose at most three indices as follows. If both exponents equal 1, write $r\le s$ for their logarithms and use $pq$ with gain $\max(r,s-r)$. The contribution is at least $3rs/2$, by splitting at $s=2r$. If both exponents are at least 2, the full pair has gain at least $(x_i+x_j)/2$ and contributes at least $2x_i x_j$. If exactly one exponent is $e\ge3$, use $p^e q,p^{e-1}q,pq$, where $q$ is the prime of exponent one. The first two contribute at least $(2-3/e)x_i x_j$ and the third at least $3x_i x_j/(2e)$. If exactly one exponent is 2, write $r=\log p$ and $s=\log q$ with $p$ the squared prime. Use $p^2q,pq$. Their contribution is
\[
 r(2r+s)+(r+s)\max(\min(r,s),|r-s|)\ge3rs,
\]
by splitting into $s\le r$, $r\le s\le2r$, and $s\ge2r$. The pair contributions are therefore at least $3x_i x_j/2$. The selected indices are distinct. This proves that their total gain is at least $3(\log m)^2/4$ at $t=0$.

For the plus tag put $X=\sum_i x_i=\log m$. The tagged factor from $d=1$ contributes $t^2$. Every other selected factor contributes $(t+\log d)\lambda_d^{(0)}$, with another $t(t+\log d)$ when $d$ is not squarefree. Thus the coefficient of $t$ beyond the $t=0$ gain is
\[
 B_0=\sum_d\lambda_d^{(0)}+\sum_{d\ \mathrm{not\ squarefree}}\log d,
\]
where both sums here range over the selected indices $d>1$. Each nonsquarefree prime block supplies at least $3x_i/2$ through its single-prime indices. Every squarefree block supplies at least $x_i$ there. If some block is nonsquarefree, its mixed full-pair indices supply the shortfall for every squarefree block. If all blocks are squarefree and $k_0\ge3$, the pair gains are each at least half the larger of their two logarithms, and sum to at least $(k_0-1)X/4\ge X/2$. In both cases $B_0\ge3X/2$, giving the target $3(t+X)^2/4$.

The cases of zero, one, or two squarefree blocks also give the target. Zero uses $t^2$. One uses $t^2+x^2+tx\ge3(t+x)^2/4$. For two write their logarithms as $x\le y$ and their pair gain as $\lambda=\max(x,y-x)\ge y/2$. The gain at $t=0$ exceeds $3(x+y)^2/4$ by at least $(x^2+y^2)/4$. The possible loss on adding the tag, after subtracting the target's tag terms, is at most
\[
 \max_{t\ge0}\left[-t^2/4+t((x+y)/2-\lambda)\right]
 =((x+y)/2-\lambda)_+^2\le x^2/4.
\]

Finally there are $O((1+k_0)^2)$ selected factors and every $W_d\le h+\log 2$. The accumulated error in the numerator of (4) is therefore $O(h(\log h)^3)=o(h^2)$, including the repeated contribution of the 2-adic tag. The denominator is $\log h+O(1)$ and the primitive prime sets are disjoint. This proves (1).

## Fixed points of the multiplicative group over a number field

Let $K$ be a fixed number field, let $u\in K^\times$ be fixed with infinite multiplicative order, and let $\mathfrak A$ be its denominator ideal. The numerator ideal of $1\pm u^n$ is $\mathfrak N_n=(1\pm u^n)\mathfrak A^n$, because every negative valuation of $u$ gives exactly $n$ times that valuation in $1\pm u^n$. The ideal $\mathfrak N_n$ is integral and coprime to $\mathfrak A$. Write $\mathfrak R_n=\prod_{\mathfrak p\mid\mathfrak N_n}\mathfrak p$. The simpler integrated argument gives
\[
 \liminf_{n\to\infty}\frac{\log N\mathfrak R_n\,\log\log n}{(\log n)^2}\ge\frac12.
 \tag{5}
\]
Here $N$ is the absolute ideal norm. The proof permits a finite place or a complex place to supply the approximation to 1.

For $0\le\theta\le1$, let $\mathfrak V_\theta$ be the full part of $\mathfrak N_n$ at $N\mathfrak p\le n^\theta$. Such primes divide the numerator of $1-u^{2n}$, and $u$ is a unit at them. Let $r$ denote its residue order, so $r\mid2n$ and $r\le N\mathfrak p-1$. At primes of residue characteristic larger than $[K:\mathbf Q]+1$, the local logarithm is an isometry on the first principal unit group and gives
\[
 v_{\mathfrak p}(1-u^{2n})=v_{\mathfrak p}(1-u^r)+v_{\mathfrak p}(2n/r).
\]
At the finitely many remaining primes, use the residue order modulo a fixed sufficiently deep principal unit subgroup. The valuation is bounded when $u^{2n}$ is outside the subgroup. Inside it, the local logarithm gives $O_{K,u}(1+v_p(2n))$, where $p$ is the underlying rational prime. Group the initial valuations by $r$. The logarithmic norm of the numerator of $1-u^r$ is at most $[K:\mathbf Q]h_K^{\rm abs}(1-u^r)=O_{K,u}(r)$, where $h_K^{\rm abs}$ is the absolute logarithmic height. The summed lifting terms are bounded by the logarithmic norm of $(2n)$. Uniformly in $\theta$ this yields
\[
 \log N\mathfrak V_\theta\ll_{K,u}\tau(2n)n^\theta+\log n.
 \tag{6}
\]
In particular the logarithm of one plus the right side is at most $\theta\log n+o(\log n)$, since $\tau(2n)=n^{o(1)}$.

Take the fixed class number $J$ of $K$ and choose a generator $a_0$ of $\mathfrak A^J$, a generator $b_\theta$ of $\mathfrak V_\theta^J$, and a generator $\pi_{\mathfrak p}$ of $\mathfrak p^J$ for each large prime ideal dividing $\mathfrak N_n$. They may be balanced by multiplication by units, giving heights $h(b_\theta)\ll_K1+\log N\mathfrak V_\theta$ and $h(\pi_{\mathfrak p})\ll_K\log N\mathfrak p$. This is the usual bounded fundamental parallelepiped in the archimedean logarithmic unit lattice. We have $(1\pm u^n)^J=b_\theta\xi$ with $\xi$ in the group generated by a fixed unit basis, the large generators $\pi_{\mathfrak p}$, and $a_0$. If $a_0$ is a unit, absorb it into the unit group. Otherwise its valuations are supported on $\mathfrak A$, disjoint from the large-prime support. Therefore the listed generators are independent modulo torsion. The actual group element $\xi$ has height $O_{K,u}(n)$ by the height triangle inequality and $\log N\mathfrak V_\theta\le\log N\mathfrak N_n=O_{K,u}(n)$.

Kronecker's theorem and the product formula give a fixed place $v$ with $|u|_v<1$. The number $(1\pm u^n)^J$ is $O_{K,u}(|u|_v^n)$-close to 1 and differs from 1 for all large $n$, since $1\pm u^n$ tends to 1 and is neither 1 nor eventually any other $J$th root of unity. At a finite $v$, all generators are local units. Győry's Proposition 5, which combines Matveev and Yu, bounds $-\log|1-b_\theta\xi|_v$ by a constant to the power of the number of free bases times their height product, $\max(1,h(b_\theta))$, and $O(\log n)$. The finite-place norm factor is fixed. For a torsion group element the same softer bound follows directly from $h(1-b_\theta\xi)\le h(b_\theta)+\log 2$. Taking logarithms, using (6), yields uniformly in $\theta$
\[
 \sum_{N\mathfrak p>n^\theta,\ \mathfrak p\mid\mathfrak N_n}
 \log(C_K\log N\mathfrak p)\ge(1-\theta)\log n-o(\log n).
\]
Integrate over $0\le\theta\le1$. A prime ideal of log norm $w$ contributes $\min(1,w/\log n)\log(C_K w)$, at most $w\log(C_K\log n)/\log n$. This proves (5). [Győry, Proposition 5 and (5.4)–(5.7)](https://arxiv.org/pdf/1901.11289)

For a nondegenerate Lucas pair $(\alpha,\beta)$ with coprime nonzero integral trace and product, its principal ideals are coprime, so take $u=\beta/\alpha$ and $\mathfrak A=(\alpha)$. Then $\mathfrak N_n=(\alpha^n\pm\beta^n)$. The second-kind Lucas term $\alpha^n+\beta^n$ is rational integral. For the first-kind term divide $\alpha^n-\beta^n$ by the fixed $\alpha-\beta$, which only affects finitely many prime ideals. Over $K=\mathbf Q(\alpha,\beta)$ of degree at most two, the logarithmic norm of the ideal radical is at most $[K:\mathbf Q]$ times the logarithm of the rational integer radical. Thus both Lucas sequences satisfy the asserted order of lower bound, with coefficient at least $1/(2[K:\mathbf Q])$ on this normalization. The ideal theorem does not require an archimedean conjugate with unequal absolute values.

For Lucas pairs the integrated proof can also be run directly with rational primes, retaining coefficient $1/2$ for $|U_n|$ and $|V_n|$ themselves. Outside the fixed primes dividing twice the product and discriminant, the residue order $r$ of $\alpha/\beta$ divides $p-1$ at split primes and $p+1$ at inert primes, since Frobenius interchanges the conjugates in the latter case. The order is unchanged on replacing one splitting prime ideal by the other. Local LTE in these unramified quadratic completions bounds the small rational-prime log mass by $O(\tau(2n)(n^\theta+1)+\log n)$ on grouping by $r$ and using $\log|U_r|=O(r)$. Both $U_n$ and $V_n$ divide $U_{2n}$, and the fixed bad primes contribute $O(1+\log n)$ by the local logarithm. Apply Győry at the fixed place with $|\beta/\alpha|_v<1$ to $(\alpha-\beta)U_n/\alpha^n=1-(\beta/\alpha)^n$ or $V_n/\alpha^n=1+(\beta/\alpha)^n$. The grouped small rational-prime part and the fixed factor $\alpha-\beta$ go into the coefficient. The free generators are $\alpha$ and the large rational primes, with torsion signs permitted. An irrational quadratic $\alpha$ has no rational nonzero power, since conjugation would then force $\alpha/\beta$ to be a root of unity. If $\alpha$ is rational, its prime support is coprime to the two Lucas sequences, and a torsion $\alpha$ can be omitted. The same integral over $\theta$ now uses $\log p$ directly.

## Uniformity over a fixed group of $S$-units

The number-field bound (5) is uniform over all non-torsion $u\in\mathcal O_{K,S}^\times$, with $K$ and the finite prime set $S$ fixed and with no height cap on $u$. Here are the uniform changes to the proof.

Write $H_u=1+h(u)$. For a fixed prime ideal of small residue characteristic $p$ at which $u$ is a unit, its residue order $r$ is bounded, and a fixed power $p^j$ carries every first principal unit into the range where the local logarithm is an isometry. If $r\mid2n$, then
\[
 v_{\mathfrak p}(1-u^{2n})\le v_{\mathfrak p}(1-u^{rp^j})+O_K(v_p(2n)).
\]
When $v_p(2n/r)<j$, raising through the remaining $p$-powers only increases the valuation. For larger valuation, the isometric local logarithm gives the bound. The first term is $O_K(H_u)$ by the height bound on $1-u^{rp^j}$ and the product formula. The corresponding estimate at large residue characteristic is unchanged, with $O_K(rH_u)$ for the numerator log norm. Thus (6) becomes
\[
 \log N\mathfrak V_\theta\ll_K H_u(\tau(2n)n^\theta+\log n).
\]
The place $v$ is chosen from the fixed set of archimedean places and $S$. Some such place satisfies $-\log|u|_v\gg_{K,S} h(u)$ by the product formula. Northcott's theorem bounds $h(u)$ away from zero for non-torsion $u\in K^\times$. Hence $-\log|1-(1\pm u^n)^J|_v\gg_{K,S}nH_u$ for all sufficiently large $n$ uniformly. The normalized expression is nonzero uniformly because it is then closer to 1 than any other $J$th root of unity at any of the finitely many eligible places.

Use fixed principalized generators for every prime ideal in $S$ to handle the variable denominator of $u$. The other free generators are the fixed unit basis and the principalized generators of the large prime ideals outside $S$. They are independent by valuations. At a finite chosen $v$, its fixed ideal generator has exponent zero since $|u|_v<1$, and can be omitted. Place the small-part generator in the coefficient as before. In Győry's bound write $H=\max(1,h(b_\theta))$ and $B=N(v)h(\xi)$. We have $B\ll_{K,S} nH_u$ and may take $H_0\gg H_u$ with
\[
 H\le H_0\ll_{K,S}H_u(\tau(2n)n^\theta+\log n).
\]
The function $H\log^*(B/H)$ is nondecreasing in $H$, and increasing $B$ only increases the bound. It follows that the product in Győry's estimate is $O_{K,S}(H_0\log n)$. Cancel $H_u$ against the local lower-bound scale $nH_u$. Taking logarithms leaves the same $(1-\theta-o(1))\log n$ inequality for the large-prime generator product, with uniform $o(1)$. The integral proof of (5) is unchanged. [Győry, Proposition 5](https://arxiv.org/pdf/1901.11289)
