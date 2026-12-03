# Reachable residue classes and repeated primes on the Pell rows

Let $c_n+y_n\sqrt2=(3+2\sqrt2)^n$ for $n\ge1$, and let $F_\pm(y)=(2y^2+1)^2\pm8y(2y^2-1)$ be the two coprime quartics whose product is $h(c_n)$. Define
\[
  \kappa_* = 1-\frac{299}{7168}\prod_{\ell\ \mathrm{odd\ prime}}
                         \left(1-\frac{\ell}{\ell^3-1}\right).
\]
For each sign and fixed $0<\kappa<\kappa_*$, the number of positive indices $n$, with no height cutoff, satisfying $\operatorname{sf}(|F_\pm(y_n)|)\le M$ is $O_\kappa(M/(\log M)^\kappa)$. Thus for every fixed $\delta<\kappa_*/2$ and a density-one set of **Pell indices** $n$, every prime $p$ with $p^2\mid h(c_n)$ satisfies
\[
                 p<c_n^2 n^{-1/2}(\log n)^{-\delta}.                 \tag{1}
\]
Here $\kappa_*\approx0.9664$. A finite version uses only 16th powers and cubes and gives $\kappa=493/512$. The sparse Pell rows do not give a positive proportion of all odd seeds. The all-index effective result from the factorization still applies. [Pell factorization and all-index bound](abc_isolated_octic_pell_rows.md)

## The root condition from the Pell orbit

Set $r=\sqrt2$, $\lambda=1+r$, $\phi=\pi/16$, $L=\mathbf Q(\zeta_{16})^+$ and $K=\mathbf Q(\zeta_{32})^+$. The root $x=r\tan\phi\in L$ satisfies the monic polynomial
\[
                   f(X)=4F_+(X/2)=X^4+8X^3+4X^2-16X+4.
\]
Indeed $\tan(2\phi)=r-1$ gives $r=2-4x/(2-x^2)$, and eliminating $r$ gives $f$. Its reduction $X^4-X^3+X^2-X+1$ modulo 3 is irreducible (it is $\Phi_{10}$ and 3 has order four modulo 10). The polynomial discriminant is $2^{21}$. Thus the splitting field is $L$. The other quartic replaces $x$ by $-x$. Its degree-one primes satisfy $q\equiv\pm1\pmod {16}$. If $2y_n$ reduces to a root then $c_n^2=1+x^2/2$ in the residue field. Adjoining $\theta=\sec\phi$ gives $K/L$ by $\theta^2=1+x^2/2$, so $q$ must split in $K$ as well.

For an individual root of $f$ at a split $q$ let $t=x/r$ and $\eta=\theta+t$. One has $(\theta+t)(\theta-t)=1$. The two choices $\pm\theta$ replace $\eta$ by $-\eta^{-1}$. The choice $-x$ for the second quartic replaces $\eta$ by $\eta^{-1}$ when made at the same embedding. The equality $c_n+r y_n=\lambda^{2n}$ shows that this root can occur on the Pell sequence exactly when
\[
                     \eta\bmod q\ \in\langle\lambda^2,-1\rangle
                                      \subset\mathbf F_q^*.           \tag{2}
\]
Indeed if $\lambda^{2n}=\eta$ or $-\eta^{-1}$, subtract its reciprocal and divide by $2r$ to recover $y_n\bmod q$. All residue exponents can be represented by positive $n$. Conversely a Pell solution at $x$ gives one of these two values. This is a statement about divisibility of a single quartic value at a fixed prime to the first power. Requiring the exponent to be odd in the global squarefree kernel supplies a necessary use of (2).

## Independence in cyclotomic base fields

Both $\eta,\lambda$ are units. The tangent is integral as a quotient of $1-\zeta_{16}$ and $1+\zeta_{16}$ with equal dyadic valuation, with a root-of-unity factor. Also $\theta$ is integral and $\eta^{-1}=\theta-t$. For an odd prime $\ell$, suppose $\lambda^a\eta^b$ is an $\ell$th power in $K$. Its norm to $L$ is $\lambda^{2a}(-1)^b$ because the nontrivial automorphism fixes $t$ and negates $\theta$. Taking the norm again to $\mathbf Q(\sqrt2)$ yields $\lambda^{4a}$ equal to an $\ell$th power. The unit $1+\sqrt2$ is fundamental there, so $\ell\mid a$. The following checks show $\eta$ is not an $\ell$th power.

* For $\ell=3$ use a degree-one place at $q=223$ with $x=98$, $r=15$, $\theta=41$. The equations for $f$, $r$ and $\theta^2$ verify the place. Here $\eta=107$ and $107^{74}\equiv39\not\equiv1\pmod {223}$.
* For $\ell\ge5$, all conjugate absolute values of $\eta$ and its inverse are at most $\cot(\pi/32)<32/\pi<11<((1+\sqrt5)/2)^5$. If $\eta=\gamma^\ell$ in $K$, then $\gamma$ is a totally real algebraic unit and each conjugate of $\gamma-\gamma^{-1}$ has absolute value strictly below one. Its integer norm forces $\gamma-\gamma^{-1}=0$, contradicting $\eta\ne\pm1$.

This proves the two classes independent modulo $\ell$ in $K$. They stay independent in any cyclotomic field containing $K$ and $\zeta_\ell$. Otherwise for a nontrivial product $u=\lambda^a\eta^b$ a real $\ell$th root belongs to the cyclotomic field, by adjusting a root by a power of $\zeta_\ell$. Its subfield generated over $K$ lies in the totally real cyclotomic subfield. The binomial $T^\ell-u$ is irreducible over $K$ by the prime-degree binomial criterion, and has nonreal roots, giving a contradiction. For $\ell=2$ use signatures. The unit $\lambda$ has both signs. The sign of $\eta$ is that of $\theta$ at every real place, since $|\theta|>|t|$. The involution of $K/L$ preserves the sign of $\lambda$ and reverses the sign of $\eta$. Thus all three nontrivial products have mixed signs and are positive at a choice of embedding. Their square roots cannot belong to an abelian cyclotomic field, since a real choice there has totally real conjugates.

In a cyclotomic base containing the $m$th roots of unity, for each fixed prime power $m=\ell^v$ these independent classes generate a subgroup $(\mathbf Z/m)^2$ modulo $m$th powers. One can extend the base to include $\mu_{m^2}$ when checking independence so that intermediate root-of-unity factors are $m$th powers, or use the standard lifting criterion for Kummer independence. Explicitly in the union of cyclotomic fields the quotient of its multiplicative group by roots of unity is torsion-free and roots of unity of every order are available. A dependence at $\ell^v$ divided by the minimal $\ell$-valuation of its two exponents would yield a dependence at $\ell$. Independence in this larger field implies independence in the given base. Kummer theory now gives the full pair of residue characters. This remains true after any further cyclotomic base change. In particular those characters are uniform independently of any fixed extra congruence placed on a degree-one prime. Extensions for distinct prime powers with distinct underlying primes have coprime degrees and are linearly disjoint over the common cyclotomic base. One can condition on a compatible progression even when it is nonsplit in a larger cyclotomic level by using disjointness over the base containing the required roots of unity. All uses of Chebotarev here involve finite extensions fixed before taking the prime limit.

## The finite congruence averages

In a cyclic group write $a,b$ for the discrete logarithms of $\lambda,\eta$, respectively. At an odd $\ell$ with $v_\ell(q-1)=v$, (2) requires $\gcd(a,\ell^v)\mid b$. The unit factors 2 and $-1$ impose no restriction in this odd-primary projection. For two independent uniform residues modulo $\ell^v$ the success probability is
\[
                \frac\ell{\ell+1}+\frac{\ell^{-2v}}{\ell+1}.
\]
The prime-progression densities for $v=0$ and $v=j\ge1$ are $(\ell-2)/(\ell-1)$ and $\ell^{-j}$, respectively, retaining the split conductor-32 condition. The total mean success is $1-\ell/(\ell^3-1)$.

For $q\equiv-1\pmod {32}$ the sign $-1$ removes the entire 2-primary quotient. At $q\equiv1\pmod {32}$ write $j=v_2(q-1)\ge5$. Factoring out $-1$ leaves exponent $2^{j-1}$ and the condition $\gcd(2a,2^{j-1})\mid b$. Its mean is $1/3+(2/3)4^{-(j-1)}$. Weighting $j$ by $2^{4-j}$ gives $75/224$. The joint mean of these 2-primary tests in the two split progressions is $299/448$.

Averaging over prime ideals of $K$ counts every rational split prime with equal multiplicity eight and every root of $f$ twice; choosing the other lift of a root changes (2) by the allowed sign and inversion. The preceding means therefore give an upper bound of
\[
             \frac{299}{448}\prod_{\ell\ \mathrm{odd\ prime}}
                         \left(1-\frac{\ell}{\ell^3-1}\right)         \tag{3}
\]
for the upper fraction of reachable root incidences at split primes of $K$. To justify (3), use only finitely many $\ell$ and truncate the range $v_\ell(q-1)$ at fixed levels, imposing no condition above each truncation. These fixed tests have exact Chebotarev means, and the progression tails for each chosen prime vanish as the level increases. Then take increasingly many odd primes. This proves the upper bound without asserting an exact density for (2). The product is the odd-prime part of Stephens' constant. Moree and Stevenhagen treat the subgroup condition for rational elements under GRH. Its exact-density conclusion does not automatically apply to these algebraic units. [Moree and Stevenhagen](https://arxiv.org/abs/math/9912250)

For a finite example condition only on cubes when $q\equiv1\pmod3$, and on 16th-power characters when $q\equiv1\pmod{32}$. The mean for the latter progression is $43/128$, and the mean for the single cube test over both mod-3 classes is $8/9$. These give the sieve dimension $1-(1/16)((1+43/128)/2)(8/9)=493/512$.

## From permitted roots to the cofactor count

For $Y=2y_n$, $f(Y)=4F_+(y_n)$, so the dyadic valuation is exactly two. The odd squarefree kernel is the norm of the oriented squarefree ideal of $Y-x$ in $L$. Use the balanced-generator argument and the three-embedding uniform bound for integral inputs, as for the fixed dyadic quartic. The only ingredients there are a fixed monic cyclic quartic, a dyadic polynomial discriminant, square parity at 2, and integer inputs, all verified here. Finitely many ideal-class representative primes may be omitted. [Balanced-generator sieve and the unit equation](abc_octic_kernel_height_sieve.md) · [Ideal-class version](abc_octic_higher_dyadic_kernels.md)

Fix finitely many of the preceding tests. At $q$ split in $L$, let $t_q\in[0,4]$ be the number of permitted roots. Set $t_q=0$ whenever $q$ does not also split in $K$. A balanced coefficient vector with exactly one zero coordinate modulo $q$ must vanish at a permitted root, and its three other Legendre signs must be those of the three differences from that root. Thus the forbidden density is $(1-1/q)^3(4-t_q/8)/q$. The full contribution from the 4 is sieve dimension one. The subtracted contribution comes only from primes splitting in $K$, of rational density $1/8$, with four roots and a $1/8$ triple-sign fraction. Its dimension is $1/16$ times the mean proportion of roots passing the finite tests there. Chebotarev–Mertens in the fixed finite fields and the existing box sieve give $O(M/(\log M)^\kappa)$ eligible vectors, where $\kappa$ is that finite sieve dimension. The uniform three-embedding unit-equation bound gives $O(1)$ integral inputs per vector. Finitely many negative quartic values are harmless. The same argument works for $F_-$, replacing $x$ by $-x$. Taking a sufficiently strong fixed finite test proves the assertion for each $\kappa<\kappa_*$. No uniformity in the fields as the test list grows is required.

Since $|F_\pm(y_n)|\ll c_n^4$, a contrary prime in (1) at $n\le N$ would imply a kernel $\ll N(\log N)^{2\delta}$ on one factor. Choose $2\delta<\kappa<\kappa_*$. The union of the two bounds is $o(N)$, proving (1). For $\delta<0$ the claim already follows from the case $\delta=0$.

A finite check directly enumerated the full multiplicative-order condition (2) on 2396 quartic-root incidences at $q\le100000$, $q\equiv1\pmod{32}$, of which 642 were reachable. On the minus progression 1897 of 2380 were reachable. For every such prime up to 3000 the script independently iterates the actual Pell recurrence through a full period and checks precisely the same root set. [Reproduce the root and orbit counts](abc_isolated_octic_pell_orbit.py)

Testing the four conjugate units together gives an explicit set of split primes excluded for the whole Pell orbit. [Whole-prime exclusions](abc_isolated_octic_pell_prime_exclusions.md)
