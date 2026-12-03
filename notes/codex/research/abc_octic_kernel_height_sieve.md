# Counting all octic squarefree kernels by their height

Research note, 3 December 2026, ABC research baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Write $h(x)=x^8-32x^6+160x^4-256x^2+128$ and $m(x)=\operatorname{sf}(|h(x)|)$. The following bounds have no input-height cutoff. As $M\to\infty$,
\[
 \#\{c\ge7:\ c\text{ odd},\ m(c)\le M\}
       \ll_h M(\log M)^{-127/128}.
 \tag{1}
\]
For positive odd squarefree $d$ whose smooth projective twist $C_d:\ d y^2=h(x)$ has a rational point, one has
\[
 \#\{d\le M:\ C_d(\mathbf Q)\ne\varnothing\}
       \ll_h M(\log M)^{-63/64}.
 \tag{2}
\]
In the family of positive odd squarefree $d\equiv1\pmod {32}$ supported on primes $\pm1\bmod32$, every $C_d$ has points everywhere locally. This family has size $\asymp M(\log M)^{-7/8}$ and therefore a proportion $1-O_h((\log M)^{-7/64})$ of its members violate the Hasse principle. The squarefree kernels represented by the integral consecutive seeds comprise at most an $O_h((\log M)^{-15/128})$ proportion of this family. The two estimates sieve at primes **dividing the varying cofactor**. They complement the fixed-place obstruction and its mixed-cofactor saturation in the accompanying descent note.

## Counting coefficient vectors in a balanced box

Take $K=\mathbf Q(\zeta_{32})^+$, $\alpha=2\cos(\pi/16)$ and $\theta=2/\alpha$. Then $\mathcal O_K=\mathbf Z[\alpha]$ and $h(X)=\operatorname{Norm}(X-\theta)$. The companion note gives a direct Minkowski proof of class number one. The order $\mathbf Z[\theta]$ is maximal away from 2 and the eight conjugate differences are all supported over 2. Thus away from 2 every rational prime dividing a primitive value $\operatorname{Norm}(a-b\theta)$, $\gcd(a,b)=1$, splits completely. Exactly one prime ideal above it divides $a-b\theta$ and its valuation is the rational norm valuation. In fact $p\mid b$ forces $a$ a unit and hence cannot divide the norm. At $p\nmid b$ use the eight distinct roots of the reduction. These split primes are $p\equiv\pm1\pmod{32}$.

For an integral input $c\ge7$ the factor $c-\theta$ is totally positive. Let the oriented ideal $\mathfrak a$ consist of the unique prime ideals over primes dividing $m(c)$ to odd order, each with exponent one. Then
\[
      (c-\theta)=\mathfrak a\mathfrak b^2,
      \quad N\mathfrak a=m(c),\qquad
      c-\theta=\beta\gamma^2,
\]
with $\beta,\gamma\in\mathcal O_K$, by principality and absorption of a unit into $\beta$. Given the element square class of $\beta$, multiply it by a square unit so that all $|\sigma_i\beta|\le C_K m(c)^{1/8}$. This follows by reducing its log embedding minus its mean in a fixed fundamental domain of the lattice of log absolute values of square units. The corresponding change of $\gamma$ is a unit. In power-basis coordinates $\beta=\sum_{k=0}^7 b_k\alpha^k$ the inverse embedding matrix is fixed, so $|b_k|\le C'_K M^{1/8}$. Counting every integral vector in this box gives an upper bound and also permits several balanced representatives of one ideal. For the rational case below the same balancing works with arbitrary real signatures since it uses absolute values and square units.

Fix a split $p$. Express $\mathcal O_K/p$ as the product of eight copies of $\mathbf F_p$ labelled by the corresponding reductions $\theta_i$. If exactly one coordinate $\beta_i$ vanishes then $c\equiv\theta_i\pmod p$. The seven nonzero coordinates must consequently obey
\[
   (\beta_j/p)=((\theta_i-\theta_j)/p),\qquad j\ne i.
 \tag{3}
\]
In particular $\gamma_j\ne0$ at these coordinates. For each fixed zero index, the $(p-1)^7$ vectors of remaining units give the $2^7$ sign patterns equally often. The proportion of **forbidden** vectors in the full eight-dimensional residue space is
\[
       g(p)=\frac8p(1-1/p)^7(1-1/128).
 \tag{4}
\]
With no zero coordinate, or more than one, this sieve imposes no condition; this only enlarges the counted set. The statistic is well-defined on coefficient vectors because evaluation at the eight conjugate $\alpha$ residues is invertible modulo $p$.

For the projective problem a finite rational point supplies primitive integers $a,b$ with $b>0$ and
\[
   \operatorname{Norm}(a-b\theta)=b^8h(a/b)=dY^2.
\]
Here $Y=b^4 y$ is integral: if a rational square has denominator at a prime then multiplying by a squarefree $d$ cannot remove it. In this application with $d$ odd, the unique prime ideal above 2 has even valuation in $a-b\theta$ as its residue degree is one; hence the same ideal-square factorization has norm-$d$ oriented part, even if the norm is even. The signs in (3) carry the common multiplier $(b/p)$, with $p\nmid b$ by primitivity. Both the original pattern and its bitwise opposite are admissible, so replace $1-1/128$ by $1-2/128$. Each possible global unit multiple is included among the integral coefficient vectors. At infinity a point requires $d$ square, so $d=1$ contributes at most one cofactor.

## Sieve bound and uniformity

Write $L\asymp M^{1/8}$ for the side length of an integral coefficient box chosen large enough as above. Put $g(p)=0$ at omitted primes. For a squarefree $D$ supported on split primes, CRT identifies simultaneous forbidden residues with at most $8^{\omega(D)}D^7$ residue classes in $(\mathbf Z/D)^8$. On an axis-parallel box every such class has $L^8/D^8+O((1+L/D)^7)$ representatives, uniformly. Thus for $D\le L$ the number of box elements simultaneously forbidden at all primes of $D$ is
\[
       L^8 g(D)+O(8^{\omega(D)}L^7),
       \qquad g(D)=\prod_{p\mid D}g(p).
\]
Use Selberg's elementary upper bound with squarefree weights supported on $d\le R=M^{1/32}$ and sieve primes $p\le R$. Every least common multiple of two supported indices is at most $M^{1/16}<L$. With the usual quadratic weights the main term is $L^8/G(R)$, where
\[
  G(R)=\sum_{d\le R}\mu^2(d)\prod_{p\mid d}\frac{g(p)}{1-g(p)}.
\]
For reference, the standard weights satisfy $|\lambda_d|\le\prod_{p\mid d}(1-g(p))^{-1}\ll (\log R)^{O(1)}$, so the total error is $O(L^7 R^{2+o(1)})=O(M^{15/16+o(1)})$.

Set $\kappa=127/128$ or $63/64$, respectively. Equation (4) and Mertens in the two fixed residue classes yield $\sum_{p\le z}g(p)=\kappa\log\log z+O(1)$ and $\sum_{p\le z}g(p)\log p=(\kappa+o(1))\log z$. To see $G(R)\gg(\log R)^\kappa$, take the Euler product for primes through $z=R^{1/4}$. It is $\gg(\log R)^\kappa$. Under these product weights the expectation of $\log d$ is $\sum_{p\le z}g(p)\log p<\tfrac12\log R$ for large $R$, so at least half the weight survives $d\le R$. The number of surviving coefficient vectors is therefore $O_h(M/(\log M)^\kappa)$, proving (2) and the analogous count of viable integral orientations.

## Uniformly bounded number of integral inputs per orientation

Fix one $\beta$ as selected in the integral case. Choose three distinct embeddings. Write $\theta_i,\beta_i,\gamma_i$ for their images in $K$ and fix square roots of the three $\beta_i$ in $E=K(\sqrt{\beta_1},\sqrt{\beta_2},\sqrt{\beta_3})$, of degree at most 64 over $\mathbf Q$. For each input take $x_i=\sqrt{\beta_i}\gamma_i$, so $x_i^2=c-\theta_i$. These are algebraic integers. The nonzero factors $x_i-x_j$ and $x_i+x_j$ multiply to the fixed dyadic unit $\theta_j-\theta_i$ (an $S$-unit, not necessarily a unit at 2). Thus all the factors are units outside the places over 2. If $S$ contains the archimedean places and those above 2, the group of pairs of $S$-units has rank at most $2(|S|-1)\le254$, uniformly in $E$.

The quantities $u=(x_1-x_2)/(x_1-x_3)$ and $1-u=(x_2-x_3)/(x_1-x_3)$ are nonzero $S$-units. The Beukers–Schlickewei bound gives at most $2^{8(254+1)}$ solutions to this normalized unit equation, independently of $\beta$. To recover $c$ from $u$, put $V=x_1-x_3$, $A=\theta_2-\theta_1$, $B=\theta_3-\theta_1$. Direct subtraction gives
\[
 V^2=(A-uB)/(u(1-u)),\qquad
 c=\theta_1+\frac{(B+V^2)^2}{4V^2}.
\]
The denominators are nonzero by distinctness of the roots. Hence one $u$ gives at most one $c$. Summing this uniform bound over all surviving $\beta$ proves (1). For rational inputs the root differences are multiplied by $b$ with unrestricted support, so this last uniform argument applies only with integer input. [Beukers–Schlickewei, Theorem 1.1](https://dspace.library.uu.nl/bitstream/handle/1874/26372/beukers_07_equation_xplusy.pdf?sequence=1)

## Hasse principle and scope

For odd positive $d\equiv1\pmod {32}$ supported on the split primes, the local equation has integral solutions at every finite place as shown directly in the cofactor descent note; real solutions exist at large $x$. Conversely an odd prime dividing a locally soluble squarefree twisting parameter must be split: for a primitive local numerator and denominator, reduction of the norm at a nonsplit odd prime gives a unit. At 2, if the denominator of $x$ is even then the primitive homogenization is $1\bmod8$, and if numerator and denominator are odd, it is likewise $1\bmod8$. For an even numerator and odd denominator the 2-adic valuation of $b^8h(a/b)$ is exactly 7, incompatible with odd $d$. Thus the specified class describes all odd positive everywhere-locally-soluble twists. A point at infinity at a place with $d$ a local square does not introduce additional cofactor classes. The count of the split-prime squarefree semigroup is $\asymp M/(\log M)^{7/8}$; its sign modulo 32 has mean zero on its supporting primes, so asymptotically half have sign plus. These conclusions also follow from Frobenian multiplicative mean values. [Loughran–Matthiesen, Lemma 2.8](https://arxiv.org/pdf/1904.12845)

Clark and Watson already give bounds for locally soluble twists when the defining polynomial is an irreducible generator of an even cyclic number field (Theorem 6 and Example 8(c)). Their results on general hyperelliptic Hasse failures use an abc-dependent global bound. Bhargava–Gross–Wang vary all coefficients; their theorem orders a different family. The present proof treats one fixed conductor-32 octic and uses an elementary lattice upper sieve for the global estimate. A search of these sources does not establish priority. [Clark–Watson](https://www.numdam.org/articles/10.1016/j.crma.2018.07.007/) · [Bhargava–Gross–Wang](https://doi.org/10.1090/jams/863)

The exponents in (1)–(2) are logarithmic. In particular with $M=X^{1+\delta}$ for fixed $\delta>0$, (1) alone is larger than $X$ for large $X$. Even with a uniform constant per orientation, it yields no power-width improvement for the outstanding square-divisor band in $W_4$. Its strength is uniformity over **all** heights and the small relative size of actual kernels among locally admissible cofactors.
