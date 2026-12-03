# Descent obstructions for the squarefree kernel of the consecutive-seed octic

Research note, 3 December 2026. ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. For odd $c=2t+1$ set
\[
 h(c)=c^8-32c^6+160c^4-256c^2+128,
 \qquad m(c)=\operatorname{sf}(|h(c)|).
\]
Here $\operatorname{sf}(n)$ denotes the positive squarefree integer with square quotient. We work with $c\ge7$, where every conjugate factor below is positive. The two omitted seed inputs have $h(3),h(5)<0$.

* Among rational primes $q\equiv1\pmod {32}$, the upper natural density **relative to that prime progression** of those realized as $m(c)$ at any height is at most $0.000018187472142$. Every prime in the progression has an odd integral solution of $h(c)=qy^2$ at every finite place separately. The bound comes from requiring one global ideal factorization to work at all the places.
* For any squarefree $d$ supported on primes $1\bmod32$, even with arbitrarily many prime factors, $m(c)=d$ requires $\prod_{q\mid d}(2/q)_4=1$. Exactly half of that multiplicative family violates this condition in relative natural density. Here $(2/q)_4=2^{(q-1)/4}\bmod q\in\{1,-1\}$.
* Among consecutive seeds themselves, $\#\{c\le X:\omega(m(c))\le k\}\ll_k X(\log\log X)^{k-1}/\log X$ for each fixed $k\ge1$. The upper bound for inputs whose kernel contains only primes $1\bmod32$ is $O(X/\sqrt{\log X})$.

These statements allow a large square divisor with a composite cofactor. No estimate here removes a new fixed-power interval of possible square divisors for $W_4$.

## An elementary criterion for unbounded cofactor support

Put $a=c^4-16c^2+16$, $b=8(c^2-1)$. Then $H=h(c)=a^2-2b^2>0$, $a,H\equiv1\pmod8$, and $\gcd(a,b)=1$ since $a\equiv1\pmod{c^2-1}$. Ordinary Jacobi reciprocity, also removing the power of 2 in $b$, gives
\[
 (ab/H)=(H/a)(H/b_{\rm odd})=(-2/a)=1.
\]
Indeed $H\equiv a^2\pmod {b_{\rm odd}}$. At a prime $q\mid H$, $a/b$ is a square root of $2\bmod q$. At $q\equiv1\pmod {32}$ its quadratic character is $(2/q)_4$, independent of the chosen square root. At $q\equiv-1\pmod {32}$ the two square roots have opposite characters. Consequently
\[
 \prod_{\substack{q\mid m(c)\\q\equiv1\ (32)}}(2/q)_4
 =\prod_{\substack{q\mid m(c)\\q\equiv-1\ (32)}}(ab/q).
\]
The right side is 1 when the support is entirely $+1$. For example $m(7)=193\cdot12289$ has two negative quartic characters. The criterion excludes the prime kernel 97. Chebotarev gives the two quartic characters with equal densities among $q\equiv1\pmod {32}$. Indeed $\mathbf Q(\zeta_{32},\sqrt[4]2)/\mathbf Q(\zeta_{32})$ is quadratic, since a nonnormal real pure quartic cannot lie in an abelian extension of $\mathbf Q$. The unsigned squarefree multiplicative indicator of the $+1$ prime semigroup has prime mean $1/16$, and the version signed by this character has prime mean zero. The mean-value theorem for Frobenian multiplicative functions gives the asserted relative half. [Loughran–Matthiesen, Lemma 2.8](https://arxiv.org/pdf/1904.12845)

## The local equation before descent

Let $\alpha=2\cos(\pi/16)$, $K=\mathbf Q(\zeta_{32})^+$ and $\theta=2/\alpha$. Then $h(X)=\operatorname{Norm}_{K/\mathbf Q}(X-\theta)$, $K/\mathbf Q$ is cyclic of degree eight, and $\sigma(\alpha)=\alpha^3-3\alpha$ generates its Galois group. The trace polynomial is $\Psi(X)=X^8-8X^6+20X^4-16X^2+2$. The discriminants of the two monic polynomials $h,\Psi$ are powers of 2; at odd primes $\theta$ and $\alpha$ determine the same residue field. Thus for odd $\ell$ all factors of $h\bmod\ell$ have degree the order of $\ell$ in $(\mathbf Z/32)^\times/\{\pm1\}$, and the factors are distinct. In particular every prime divisor of $h(c)$ splits in $K$.

A positive squarefree $d$ admits odd-at-2 integral local solutions of $h(c)=dy^2$ with $y$ a unit at every finite place separately if and only if $d\equiv1\pmod8$ and all $q\mid d$ are $\pm1\bmod32$. Necessity follows from the mod-8 value and factorization above. At 2 take $c=1$ since $d$ is a square unit. At $q\mid d$ lift a simple root of $h-d$ with $y=1$. At an odd prime $\ell\nmid d$, both signs occur among the nonzero Legendre symbols $(h(c)/\ell)$. For $\ell\ge53$, genus-three Hasse–Weil gives $|\sum_c(h(c)/\ell)|\le6\sqrt\ell+1<\ell-8$. Direct enumeration handles $3\le\ell\le47$. Choose a residue of the required sign and take a square root in $\mathbf Z_\ell^\times$. For a designated split $p\nmid2d$ one can instead set $y=p$ locally and lift a root of $h-dp^2$, prescribing valuation exactly two. Each residue at an odd prime can also be lifted to avoid squares in $c^2-2$ and $c^4-8c^2+8$, since these have simple, disjoint roots there, disjoint from $h$. At the lifts with fixed $y$ at a zero of $h$ the other two values are already units.

## Global oriented factors

The ring of integers of $K$ is $\mathbf Z[\alpha]$ (the integral real cyclotomic subring). The discriminant of the displayed trace polynomial is $2^{31}$, so the Minkowski class bound is less than 112. The only possible prime ideal norms below 112 lie over 2, 31 and 97. For primes greater than 10 a degree above one is too large; for 3, 5 and 7 the residue degrees are 8, 8 and 4. The integral elements $\alpha$, $\alpha^2-2\alpha-1$, $\alpha^4-\alpha^3-3$ have norms $2,-31,97$, respectively. Their conjugates generate all the required prime ideals, hence $K$ has class number one.

The unit $1+\alpha$ has norm $-1$ since $\Psi(-1)=-1$. Its signature is an odd-weight vector in the regular module $\mathbf F_2[C_8]=\mathbf F_2[T]/(T+1)^8$. Such a vector is a unit of the group algebra, so its conjugates span all signatures. The unit group modulo squares has order $2^8$ by Dirichlet's theorem. Consequently every ideal has a totally positive generator and all such generators agree modulo unit squares.

For $q\mid h(c)$, precisely one prime ideal above $q$ divides $c-\theta$. Its residue degree is one and its valuation equals $v_q(h(c))$. This follows by reducing the root at every one of the eight distinct embeddings. Moreover $c-\theta$ is totally positive for $c\ge7$ (the largest positive root is $1/\cos(7\pi/16)<7$). Thus $h(c)=d y^2$ implies
\[
              c-\theta=\gamma^2\prod_{q\mid d}\pi_q,
                    \qquad \gamma\in\mathcal O_K,
\]
where one totally positive prime generator $\pi_q$ must be selected above each $q$. All selections must work simultaneously at the auxiliary places. If $d=q$ is prime there are exactly eight possible ideal orientations, conjugate under $\sigma$.

## Odd auxiliary places

Let $\ell\nmid 2d$, let $f$ be its residue degree in $K$, and set $g=8/f$. For $t\in\mathbf F_\ell$ compute the $g$ quadratic characters of $t-\theta$ in the residue fields of the primes above $\ell$. They equal the Legendre symbols at $t$ of the monic irreducible factors of $h\bmod\ell$, by the finite-field norm. Record each nonsquare as a bit 1. At a zero allow either bit, since $t$ has lifts at arbitrarily large even valuation with either unit square class after dividing out that even power. This case occurs only when $f=1$, and the root is unique at the given $t$. Write $R_\ell$ for the resulting set of masks. For a prescribed orientation the vector of the $g$ unit characters of $\prod\pi_q$ must lie in $R_\ell$. Conversely any allowed mask can be realized by an integral local $c$ with $c-\theta$ in the prescribed square class throughout $K\otimes\mathbf Q_\ell$. At a simple zero, one lifts the coordinate near that specific $\ell$-adic root; elsewhere unit square class is determined by the residue alone.

Only finitely many $R_\ell$ are proper. For signs $s_i$ and factors $F_i$, expand $\sum_{t\bmod\ell}\prod_i(1+s_i(F_i(t)/\ell))$. A positive value supplies the required mask. All nonempty products are squarefree, so the Weil bound gives a lower bound
\[
 \ell-\bigl(8\cdot 2^{g-1}-(2^g-1)\bigr)\sqrt\ell.
\]
For $g=1,2,4,8$ it suffices to check primes through $7^2,13^2,49^2,769^2$. The independent C++ enumeration checks respectively 8, 10, 42, 6033 primes and finds precisely 32 proper mask sets. In particular $|R_{31}|=37$, with 180 masks after all cyclic rotations. Its missing all-square mask gives an infinite unconditional family of composite exceptions: take any squarefree product of positive-norm-one-mod-32 primes all of whose totally positive generators are squares at every prime over 31. This prime family has positive density by the ray-class argument below. The full table and the exact rational products are checked by the accompanying scripts.

For $f=2$ the four factors are $c^2-u_i$, where the $u_i$ are the roots of $u^4-32u^3+160u^2-256u+128$. The unique involution in the cyclic group negates $\theta$. For $f=4$ the two quartics are $a\pm b\sqrt2$ from the elementary identity. For $f=8$ use $h$ itself.

## The dyadic place and the density for prime kernels

Normalize $v(\alpha)=1$ in $K_2=K\otimes\mathbf Q_2$; $v(2)=8$. The dyadic unit squareclass space $A$ has dimension 9 over $\mathbf F_2$, with ordered basis
\[
      1+\alpha^i,\qquad i=1,3,5,7,9,11,13,15,16.
\]
Indeed $1+\alpha^{2i}$ for $2i<16$ can be canceled to higher order by $(1+\alpha^i)^2$. No square has first nonzero depth odd below 16, nor exactly 16: for $1+t$ with $v(t)=8$, the two terms in $2t+t^2$ at depth 16 cancel in the residue field $\mathbf F_2$. Every depth greater than 16 is square by Hensel. Successive cancellation therefore gives exactly this basis and tests square classes modulo $8\mathcal O_K$. The minimum of $8 v_2(a_i)+i$ gives the valuation of $\sum_{i=0}^7a_i\alpha^i$ by distinct residues modulo eight.

In little-endian bit coordinates the nine columns for $\sigma$ on $A$ are
\[
   (55,446,76,504,48,224,192,128,256).
\]
The unit norms modulo 8 are $7,1,1,1,1,1,1,1,1$. Every odd ideal norm is $\pm1\bmod32$ by residue degrees, so the first coordinate character detects the norm sign modulo 32 of a totally positive generator. Write $B\subset A$ for its norm-plus kernel, of size 256. The classes $[c-\theta]$ for $c\equiv1,3,5,7\pmod8$ are, respectively, $8,264,264,8$, using $\theta=-\alpha^7+8\alpha^5-20\alpha^3+16\alpha$. The two distinct classes form two disjoint $\sigma$-orbits of length eight. Thus at 2 a rational prime $q\equiv1\pmod{32}$ has at most one surviving orientation. The finite computations use only the multiplication rule $\Psi(\alpha)=0$ modulo 8.

The joint map from ideals coprime to the chosen auxiliary primes to the dyadic unit square class and the odd masks of their totally positive generators is a surjection onto $A\oplus\bigoplus_\ell\mathbf F_2^{g_\ell}$. It is a homomorphism since positive units are squares. Prescribe representatives at the dyadic place modulo 8 and in each odd residue field, then apply CRT and add a sufficiently large positive rational multiple of the modulus to achieve positivity in all embeddings. The kernel contains the principal narrow-ray subgroup with this modulus. The prime ideal theorem in ray classes therefore gives uniform distribution on the stated product. Prime ideals of residue degree greater than one have density zero by norm. After conditioning on rational $q\equiv1\bmod32$, the oriented dyadic factor is uniform in $B$, independent of all odd masks; the same reasoning for its complement gives norm-minus prime types. Rotation-invariant conditions on these orientations have the same relative probability on rational split primes because each has eight orientations.

Fixed-orientation probabilities multiply. The dyadic orbits are disjoint, so multiplying by eight to allow all orientations is exact. Excluding the finite set of auxiliary primes themselves, the relative natural density among $q\equiv1\pmod {32}$ passing *all these unramified-place descent tests and the dyadic test* is
\[
     \frac{16}{256}\prod_{\ell:\, |R_\ell|<2^{g_\ell}}
                 \frac{|R_\ell|}{2^{g_\ell}}
       =0.000018187472141465100743\ldots .
\]
This is an upper bound for primes actually represented as kernels. The ramified cofactor place $q$ has additional conditions. At its selected prime ideal $\mathfrak q=(\pi)$, for $1\le k\le7$ one needs
\[
 \left(\frac{\sigma^k\pi}{\mathfrak q}\right)
 =\left(\frac{\theta-\sigma^k\theta}{\mathfrak q}\right).
\]
These symbols involve a generator and its own conjugate. No independence or distribution law for these symbols has been used. [Friedlander–Iwaniec–Mazur–Rubin on prime-ideal spin](https://arxiv.org/abs/1110.6331)

## Why a fixed set of such places saturates on mixed cofactors

Fix a finite set $T$ of odd auxiliary primes, omit the primes dividing $2\prod_{\ell\in T}\ell$ from the cofactor support, and let $V=A\oplus\bigoplus_{\ell\in T}\mathbf F_2^{g_\ell}$. On an odd block $\sigma$ permutes the $g_\ell$ coordinates in one cycle. For a prime divisor of $d$, pick the vector $v$ given by one orientation. Choosing its conjugate changes the sum for $d$ by $(\sigma-1)v$. The subspace $J=(\sigma-1)V$ has a basis consisting of such differences. Each needed vector $v$ occurs at a positive-density Chebotarev set of rational split primes, allowing choice of orientation, by the ray-class argument. A cofactor with sufficiently many distinct prime divisors of each of these finitely many types allows independent switches for the basis, reaching its entire affine coset modulo $J$. If two types are the same orbit, assign different prime divisors to the two switches.

Almost all squarefree $d$ supported in primes $\pm1\bmod32$ have any fixed prescribed number of factors from each of these types. For a type of prime density $\eta>0$ inside the support of prime density $\delta=1/8$, weight $d$ by $2^{-\omega_{\rm type}(d)}$. The squarefree Frobenian multiplicative weight has prime mean $\delta-\eta/2$. Relative to the unsigned count $\asymp X(\log X)^{\delta-1}$, the proportion with fewer than $r$ such factors is $O_r((\log X)^{-\eta/2})$. Conditioning on $d\equiv1\pmod {32}$ preserves the conclusion, since the nontrivial sign character has prime mean zero and the condition selects asymptotically half the cofactor set. [Loughran–Matthiesen, Lemma 2.8](https://arxiv.org/pdf/1904.12845)

Every odd-block quotient by $(\sigma-1)$ records only mask parity. Both parities occur in every $R_\ell$, by the local solubility result. From the displayed dyadic matrix $|(\sigma-1)A|=128$, it lies in $B$, and the classes $8,264$ hit both elements of $B/(\sigma-1)A$. Therefore all cosets with total norm plus contain a simultaneous locally allowed vector. In particular **almost every admissible mixed-support cofactor passes every one of these fixed-place descent tests**, with one orientation chosen for each prime factor. This assertion concerns the distribution of squarefree integers $d$, conditional on avoiding $T$, and says nothing about rational points at the places dividing $d$.

If only primes $+1\bmod32$ are allowed, replace $A$ by $B$. Here $|(\sigma-1)B|=64$ and the two candidate classes hit two out of four cosets. The two allowed cosets form the subgroup cut out by bit 1 (the $1+\alpha^3$ coefficient) in $B$. This character is $(2/q)_4$. In fact, for a totally positive generator $\pi$ above such a $q$, let $A_0+B_0\sqrt2=N_{K/\mathbf Q(\sqrt2)}\pi$. Then $A_0>0$ is odd, $B_0$ is even (reduce its norm modulo 8), and $\gcd(A_0,B_0)=1$. Quadratic reciprocity gives $(2/q)_4=(A_0 B_0/q)=(-2/A_0)$ by $q\equiv A_0^2\bmod |B_0|$ and $q\equiv-2B_0^2\bmod A_0$. The sign of $B_0$ is harmless since $q\equiv1\bmod4$. On the norm-plus unit classes this last character is multiplicative: the real coefficients multiply modulo 8 when both $\sqrt2$-coefficients are even. A square of an odd-norm element has real coefficient 1 or 3 modulo 8, both of character $+1$. For the eight norm-plus unit basis elements, direct relative norms in the finite ring modulo 8 give real coefficients $5,1,1,1,1,1,1,1$, in the order $i=3,5,7,9,11,13,15,16$. This identifies the claimed bit. Thus on the plus-only semigroup the same helper-prime proof shows that the persistent quartic character is the only obstruction of this fixed-place kind for almost all cofactors.

## Quantitative bounds in the input variable

At each split odd prime, the condition $p\parallel h(c)$ occupies exactly $8(p-1)$ residues modulo $p^2$. For squarefree $D$ composed of these primes its joint frequency is $g(D)=\prod_{p\mid D}8(p-1)/p^2$, with counting error at most $8^{\omega(D)}D$ on an integer interval. The same holds for any progression of step prime to $D$, including the odd-input progression. For split primes of both signs this is a sieve of dimension 1. Restricting to one sign gives dimension $1/2$, by Mertens' theorem in fixed progressions.

For clarity the required upper sieve follows directly by Selberg's quadratic weights supported on squarefree $d\le R$ with prime factors in the sieve. The main-term denominator is $G(R)=\sum_{d\le R}\prod_{p\mid d}g(p)/(1-g(p))$, with the sum over those squarefree $d$. For sieve primes through $z$, with fixed-factor omissions, $G(R)\gg(\log z)^\kappa$ provided $z\le R^u$ for a sufficiently small fixed $u>0$, where $\kappa$ is the dimension. To see the lower bound, take the full product over primes up to $\min(z,R^{u})$ and view $\log d$ with the resulting product weights. Its mean is $\sum g(p)\log p=(\kappa+o(1))\log\min(z,R^u)$, hence at least half the weight has $d\le R$. Mertens supplies the product size. The standard Selberg coefficients have $|\lambda_d|\le\prod_{p\mid d}(1-g(p))^{-1}\ll (\log R)^{O(1)}$. Thus for an interval of length $L$, the total remainder over pairs of weights is $O(R^{4+o(1)})$ using $[d,e]\le R^2$. Taking $R=L^{1/10}$ gives $O(L/(\log L)^\kappa)$ when $z$ is a fixed small power of $L$. Removing at most a fixed number of sieve primes preserves the constants, since $g(p)$ is bounded strictly below one. This proves $O(X/\sqrt{\log X})$ for inputs whose kernel contains no prime $-1\bmod32$.

For $k\ge1$ put $z=X^{1/(100k)}$. First discard all $m\le z^k$. For each such squarefree $m$ the root congruence $h(c)\equiv0\bmod m$ has at most $8^{\omega(m)}$ classes. In any one progression $c=a+mv$, impose the Legendre conditions $(h(c)/\ell)=(m/\ell)$ for the first $r$ auxiliary primes $\ell>200$, $\ell\equiv3\bmod32$, with $r$ chosen maximal so their product $Q$ is at most $X^{1/10}$. They are coprime to all possible $m$. Each condition allows at most $3\ell/4$ residues by Hasse–Weil. As $mQ\le X^{0.11}$ a complete-period upper bound gives $O((X/m)(3/4)^r)$ per progression. Here $r\gg\log X/\log\log X$, and $\sum_{m\le X^{0.01}}8^{\omega(m)}/m\ll(\log X)^8$ by the Euler product and Mertens. This discards $O_H(X/(\log X)^H)$ for any fixed $H$.

For the remaining $m$ with $\omega(m)\le k$, at least one of its prime factors exceeds $z$, so at most $k-1$ sieve primes at most $z$ can satisfy $p\parallel h(c)$. For a specified set of these primes with squarefree product $M\le z^{k-1}$, partition into the $\prod_{p\mid M}8(p-1)$ residue classes modulo $M^2$. Sieve the remaining primes on each progression as above; its length is $\gg X^{0.98}$ and removal of at most $k-1$ sieve primes is harmless. Summing costs $O_k(Xg(M)/\log X)$ for that $M$. The total of $g(M)$ over at most $k-1$ prime factors at most $z$ is $O_k((\log\log X)^{k-1})$. This proves the claimed input bound, uniformly over the possible sizes and factorizations of the square part of $h(c)$.

The cofactor-place residue tests, which grow with $d$, remain a possible route beyond the saturation theorem. A density theorem in the varying-input variable would have to count such tests jointly with $p^2\mid h(c)$ in the outstanding middle band. The very small prime-cofactor fraction above is a density in a different variable.

### Reproduction

Run `python3 abc_octic_cofactor_descent_check.py`. It recomputes every positive mask-table loss, dyadic actions, coset counts, the exact prime fraction, and the small point counts used in the geometric supplement. For the exhaustive search through the respective Weil cutoffs, compile `c++ -O3 -std=c++17 abc_octic_cofactor_masks.cpp -o /tmp/octic-cofactor-masks` and run `/tmp/octic-cofactor-masks`. Neither program needs an external package or downloaded table.
