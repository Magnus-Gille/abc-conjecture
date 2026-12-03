# A bounded dyadic fiber for each oriented power-free ideal

Write $r_e(n)=\prod_p p^{v_p(|n|)\bmod e}$ for $n\ne0$. Let $f\in\mathbb Z[t]$ be fixed and irreducible of degree at least two and let $e\ge2$ be fixed. For $X\ge2$ and $T\ge1$,
\[
 \#\{X<c\le2X:r_e(f(c))\le T\}\ll_{f,e} T. \tag{1}
\]
For the project octic $h$ and odd $c$, a more precise statement is
\[
 \#\{X<c\le2X:r_e(h(c))=r\}\ll_e 8^{\omega(r)}. \tag{2}
\]
Every single residual ideal in the octic field supports $O_e(1)$ inputs on the shell. The constants are independent of $X,T,r$. This is a height-local bound, so it avoids needing a height-independent theorem about all integral points on a twist. For example (1) gives a zero-density exceptional set at every $T=o(X)$, including $T=X/\log\log\log X$. It does not give a superlinear core exponent, a necessary ingredient of the project's previous strong-diversity approach.

## Two conjugates and the archimedean gap

Start with a fixed monic irreducible $f$, let $K=\mathbb Q(\theta)$ for a root, and factor uniquely
\[
 (c-\theta)=\mathfrak b\,\mathfrak a^e
\]
with $\mathfrak a,\mathfrak b$ integral and all exponents of $\mathfrak b$ between zero and $e-1$. Fix $\mathfrak b$. The ideal class of $\mathfrak a$ has boundedly many choices since the class group of the fixed field is finite. For each such class choose once an integral ideal $\mathfrak j$ in its inverse class, so $\mathfrak a\mathfrak j=(x)$ for an integral $x$. Then $\mathfrak b\mathfrak j^{-e}$ is principal on every realized class. Choose a generator and absorb a representative from the finite group $\mathcal O_K^\times/(\mathcal O_K^\times)^e$ into it. We have at most a fixed number of possibilities for $u\in K^\times$ and, for each realized input,
\[
 c-\theta=u x^e .
\]
There is no bound needed on the height of the chosen $u$.

Fix a different embedding $\sigma$ of $K$ into its normal closure $K_0$, so $\sigma\theta\ne\theta$. For one such $u$ work in
\[
 L=K_0(\zeta_e,u^{1/e},(\sigma u)^{1/e}).
\]
Its degree is bounded solely in terms of $f,e$. Fix the indicated roots once. Put $U=u^{1/e}x$ and $V=(\sigma u)^{1/e}\sigma(x)$. Both are algebraic integers since their $e$-th powers $c-\theta,c-\sigma\theta$ are integral. For all $e$-th roots of unity $\zeta$ set $Y_\zeta=U-\zeta V$; thus
\[
 \prod_{\zeta^e=1}Y_\zeta=\sigma\theta-\theta\ne0.
\]
Each $(Y_\zeta)$ has only boundedly many possibilities as an ideal of $L$, uniformly in $u$ and the extension. It divides the principal ideal of a fixed nonzero integer of $K_0$ in extensions of uniformly bounded degree. There are finitely many rational primes in its support and boundedly many valuations and exponents over each.

Fix $\zeta$. At an embedding $\tau:L\hookrightarrow\mathbb C$, write $\tau U$ and $\tau(\zeta V)$ as the respective principal analytic $e$-th roots of $c-\tau\theta,c-\tau\sigma\theta$ times $e$-th roots of unity. For large positive $c$ those principal roots equal $c^{1/e}(1-\tau\theta/(ec)+O_{f,e}(c^{-2}))$ and the corresponding expression with $\tau\sigma\theta$. If the phases are different then $|\tau Y_\zeta|\asymp_{f,e}X^{1/e}$. When equal, the leading term of the difference has nonzero coefficient $(\tau\sigma\theta-\tau\theta)/e$ and $|\tau Y_\zeta|\asymp_{f,e}X^{1/e-1}$. These constants are uniform even as $L,u$ change. There are only boundedly many choices of the two regimes over all embeddings. For fixed ideal and such a choice, divide each actual $Y_\zeta$ by any one observed value. All resulting ratios are algebraic units, all of whose complex absolute values are bounded above by a fixed constant. By bounded degree and Northcott, there are only $O_{f,e}(1)$ possibilities. Equivalently, one can bound the integer coefficients of the monic minimal polynomial of each unit directly by the elementary symmetric polynomials in its conjugates. Small $X$ is absorbed in the same bound.

Hence each of two distinct $Y_\zeta$ has only $O_{f,e}(1)$ possibilities for our fixed $u$ on the dyadic shell. Their values determine $U,V$ by a nonsingular linear system, and $c=U^e+\theta$. This proves the claimed bounded count per residual ideal.

## From ideals to rational power-free cores

For primes outside $\mathrm{disc}(f)$, the only prime of $K$ above a divisor $q\mid f(c)$ which divides $c-\theta$ is the degree-one prime picked out by reducing $\theta$ to $c\bmod q$. Indeed the good prime avoids the index of the monogenic order, and the linear factor $t-c$ is simple. Its ideal valuation equals $v_q(f(c))$ by the norm. At the finitely many bad rational primes all exponents of $\mathfrak b$ are less than $e$, so their total contribution to its norm is bounded independently of $c$. Thus $N\mathfrak b\ll_{f,e} r_e(f(c))$. The fixed field has $O_K(T)$ integral ideals of norm at most $T$. To see this upper bound, make each ideal principal by a multiplier from finitely many ideal classes and choose a unit multiple of its generator balanced in the archimedean embeddings. The generators live in a fixed lattice box of volume $O_K(T)$ with all side lengths comparable to $T^{1/[K:\mathbb Q]}$. This proves (1). For a nonmonic polynomial of degree $d$ and positive leading coefficient $a$, use the monic $g(t)=a^{d-1}f(t/a)$ at $t=ac$ and $r_e(g(ac))\le a^{d-1}r_e(f(c))$. Changing the sign of the fixed polynomial handles a negative leading coefficient.

For the octic every odd divisor prime splits completely, with one of eight possible orientations. For fixed $r$, each prime $q\mid r$ independently permits at most eight choices for the prime underlying $\mathfrak b$, with exponent already specified by $v_q(r)$. No other primes occur in the residual ideal at odd seeds. Therefore (2) follows from the per-ideal bound. It gives the $X^{o(1)}$ per-squareclass estimate used in [private windows](abc_octic_private_windows.md) and [the Dickman-rank estimate](abc_central_cofactor_rank_dickman.md), by an elementary argument on the dyadic shell. The former's separate effective *pointwise* all-starting-window result still uses an effective height theorem. The compact [all-power determinant calculation](abc_octic_all_power_cores.md) reaches $T=X^{1.05}$; that stronger inequality does not follow from (1).

## An all-height corollary from a classical unit equation

For $e=2$, the project already uses this three-conjugate argument and a stronger cofactor sieve, both for the octic and in general. The elementary dyadic proof above uses only two conjugates. The extension below allows every fixed $e$. [Earlier octic unit-equation argument](abc_octic_kernel_height_sieve.md) · [Earlier general square case](abc_octic_twist_generalization.md)

If $\deg f\ge3$, the same $O_{f,e}(T)$ bound holds for **all** integers $c$ with $r_e(f(c))\le T$, without a shell restriction, on invoking a uniform unit-equation theorem. Here is the additional argument, separate from the elementary shell estimate. Enlarge $L$ by adjoining the $e$-th roots of three conjugates of the fixed $u$, so $U_i^e=c-\theta_i$ at three distinct conjugates of $\theta$. As above each $U_i-U_j$ is a nonzero algebraic integer whose ideal divides the fixed conjugate difference $\theta_j-\theta_i$. Consequently each is an $S$-unit in $L$, where $S$ consists of the archimedean places and those above the fixed discriminant of the monic polynomial. The degree and $|S|$ are bounded in terms of $f,e$. In the equation
\[
  \frac{U_1-U_2}{U_1-U_3}+\frac{U_2-U_3}{U_1-U_3}=1
\]
both summands are $S$-units. The rank of the product of two copies of the $S$-unit group is at most $2(|S|-1)$. The uniform theorem of Beukers and Schlickewei therefore bounds the number of possible ratios by a constant depending only on $f,e$. Their Theorem 1.1 actually works in the divisible hull of a finitely generated group in $(\mathbb C^\times)^2$. [Beukers–Schlickewei, Acta Arithmetica 78 (1996), Theorem 1.1](https://doi.org/10.4064/aa-78-2-189-199)

Fix the first ratio $t\notin\{0,1\}$. The curve of the three radicals is geometrically irreducible since the three classes $c-\theta_i$ freely generate $(\mathbb Z/e)^3$ modulo $e$-th powers over $\mathbb C(c)$, by the three simple valuations. Thus the hyperplane $(1-t)U_1-U_2+tU_3=0$ does not contain it: an automorphism can change just $U_2$ by a primitive $e$-th root of unity. More explicitly after eliminating $c$ we have two degree-$e$ equations in the three $U_i$. Their projection to $c$ is finite and their coordinate algebra is free over $\mathbb C[c]$ on the $e^3$ power monomials, hence embeds in its field of fractions after localization. Bézout now bounds the intersection with the hyperplane by $e^2$ points. This proves an all-height $O_{f,e}(1)$ bound for each fixed oriented residual ideal, and summing ideal norms proves the stated corollary. For the octic, (2) also holds without restricting $c$ to one shell. This argument gives a count; bounding the sizes of the individual seeds is a different question.
