# Scope of the squarefree-kernel height sieve

This generalizes the coefficient-box argument in `abc_octic_kernel_height_sieve.md` without class-number-one or Galois-root-field hypotheses. Let $f\in\mathbb Z[X]$ be fixed, monic and irreducible of degree $n$, $K=\mathbb Q(\theta)$ a root field, and $G$ its splitting group acting on the roots. For $g\in G$ put $r(g)=\#\operatorname{Fix}(g)$, $t(g)=\#\operatorname{cycles}(g)$, and $\rho=|\{g:r(g)>0\}|/|G|$. Write $\mathbb E_G$ for the uniform group average and set
\[
 \kappa_I=\mathbb E_G[r(1-2^{1-t})],\qquad
 \kappa_R=\mathbb E_G[r(1-2^{2-t})].
\]
For $n\ge3$ and $m(c)=\operatorname{sf}(|f(c)|)$, the bound is
\[
 \#\{c\in\mathbb Z:m(c)\le M\}\ll_f M(\log M)^{-\kappa_I}.
\]
For even $n\ge4$ and $C_d$ the smooth projective curve with affine equation $d y^2=f(x)$, it also gives
\[
 \#\{0<d\le M:d\text{ squarefree},\ C_d(\mathbb Q)\ne\varnothing\}
  \ll_f M(\log M)^{-\kappa_R}.
\]
The second assertion counts twisting parameters. It does not bound the number of rational points on the individual twists. For Galois $K$, the regular root action specializes $\kappa_I,\kappa_R$ to $1-2^{-(n-1)},1-2^{-(n-2)}$.

Fix a finite set of rational bad primes containing the discriminant of the power basis, ramification of the splitting field, and all primes used by a set of ideal class representatives. At a good prime $p$, if $p\mid\operatorname{Nm}(a-b\theta)$ with $(a,b)=1$, then $p\nmid b$ and $a/b$ reduces to a simple linear root. In $\mathcal O_K/p=\prod_j\mathbb F_{p^{f_j}}$, where the $f_j$ are the degrees of the distinct factors of $f\bmod p$, exactly one component of $a-b\theta$ vanishes and it has degree one. The norm valuation is therefore the valuation at that prime ideal. For a rational point with $b>0$, even $n$ gives $\operatorname{Nm}(a-b\theta)=dY^2$ with $Y=b^{n/2}y\in\mathbb Z$, since a negative valuation of $Y$ is incompatible with squarefree $d$. Points at infinity contribute only $d=1$.

Write $(a-b\theta)=\mathfrak a\mathfrak b^2$ with $\mathfrak a$ the squarefree ideal formed by the odd valuations. Its norm differs from $d$ only by a bounded factor from bad primes. For the integral count use $a=c,b=1$ and $d=m(c)$, with the sign handled by taking the absolute norm. Choose a fixed ideal class representative $J$ for the inverse of the class of $\mathfrak b$ and let $\gamma$ generate $J\mathfrak b$. Choose a fixed positive rational integer $D$ such that $D\mathcal O_K\subseteq J$ for every representative. Then
\[
 a-b\theta=\beta(\gamma/D)^2,\qquad
 (\beta)=\mathfrak a(D\mathcal O_K/J)^2,
\]
so $\beta$ is integral and $|\operatorname{Nm}\beta|\asymp_f d$. Multiplication by a square unit gives a balanced representative in a coefficient box of side $L\asymp M^{1/n}$ in any fixed integral basis. At complex embeddings the Dirichlet logarithmic hyperplane uses the standard weight two. It gives the same bound for all absolute values and for all coefficients. There are finitely many $J$, and the ideal of any $\beta$ determines $\mathfrak a$ once $J$ is fixed. Bad prime parities of $d$ follow from norm valuations, so counting possible $\beta$ is an upper bound on the number of twisting parameters.

At a good prime $p$, inspect residues where exactly one component of $\beta$ is zero and that component has degree one, with index $i$. The other components are units and their quadratic characters equal the respective characters of $\theta_i-\theta_j$ for integer input. In the rational case there is the multiplier $(b/p)^{f_j}$ in the $j$th component. This gives exactly two possible sign patterns, because the sum of the remaining degrees is $n-1$ odd and some remaining degree is odd. Each pattern occurs equally often among unit vectors by surjectivity of the quadratic character in each residue field. At the good primes $\gamma/D$ is integral and is a unit at the nonzero components in question. The forbidden residue frequencies are thus
\[
 g(p)=\frac{r}{p}\prod_{j\ne i}(1-p^{-f_j})\begin{cases}
 1-2^{1-t},&\text{integer input},\\
 1-2^{2-t},&\text{rational input},
 \end{cases}
\]
where $r=r(\operatorname{Frob}_p)$, $t=t(\operatorname{Frob}_p)$ and the product is the same for every available linear index. Use $g(p)=0$ if $r=0$ or $p$ is bad. The product is $1+O_f(1/p)$, so Chebotarev and Mertens give dimensions $\kappa_I,\kappa_R$. The other residual configurations can be ignored. In the standard Selberg argument use $R=M^{1/(4n)}$. At a good $p$ the forbidden set has at most $np^{n-1}$ elements, so the CRT error for squarefree $m\le L$ is $O(n^{\omega(m)}L^{n-1})$. The full weight error is $O(L^{n-1}R^{2+o(1)})=O(M^{1-1/(2n)+o(1)})$. The main term gives the bounds for viable coefficients as in the octic proof.

For integral inputs uniformly bound the number represented by one $\beta$ using three conjugate embeddings. Adjoin the three square roots of its conjugate values to the fixed splitting field, obtaining degree at most $8|G|$. The numbers $x_i=\sqrt{\beta_i}\gamma_i/D$ are algebraic integers because $x_i^2=c-\theta_i$. The products $(x_i-x_j)(x_i+x_j)=\theta_j-\theta_i$ have support only over the fixed bad primes. The pair $u=(x_1-x_2)/(x_1-x_3)$, $1-u=(x_2-x_3)/(x_1-x_3)$ belongs to an $S$-unit group of uniformly bounded rank, with all archimedean places and those over the bad primes in $S$. Beukers–Schlickewei gives a uniform number of such pairs, and the same rational recovery formula in the octic note yields at most one $c$ per $u$. This proves the integral-input claim at all input heights. For homogeneous rational inputs the corresponding products involve $b$, and this argument does not give a uniform number of rational points.

For even $n\ge4$, a positive proportion within the semigroup of squarefree products of good primes where $f$ has a root lies in the residue class $1$ modulo a fixed modulus that makes $d$ locally square at all bad and small primes. For the lower bound, take the finite group generated by the supported prime residues modulo that modulus. Each residue used to generate it occurs at infinitely many supporting primes by Chebotarev in the splitting field joined with the relevant cyclotomic field, after omitting finitely many primes. For each group element $a$ choose a fixed squarefree product $k_a$ of supporting primes of residue $a^{-1}$, using distinct representatives as needed. Omit those finitely many primes when counting initial products $m$. The map $m\mapsto k_a m$, where $a$ is the residue of $m$, gives squarefree products of residue one. The height increases by a bounded factor and the fibers are bounded by the group order. The semigroup and its version with finitely many primes omitted both have order $M(\log M)^{\rho-1}$ by the nonnegative Frobenian mean-value theorem, so the designated subfamily does too. A good prime dividing $d$ has a simple root of $f\bmod p$, which lifts to $f(x)=d$ by Hensel. At a sufficiently large good prime not dividing $d$, the Weil character-sum bound for squarefree $f\bmod p$ ensures both nonzero signs among $(f(x)/p)$, so $f(x)/d$ can be made a local square. At the remaining primes, $d$ is locally square and the curve has a point at infinity. At the real place use $x$ large. Conversely an everywhere locally soluble twist has every good divisor prime in the same prime support, by the primitive homogeneous calculation over $\mathbb Z_p$. Consequently the full locally soluble family has the same order of magnitude.

Burnside's lemma gives $\mathbb E_G r=1$. The logarithmic gap for rational points among locally soluble twists is therefore
\[
 \kappa_R-(1-\rho)=\mathbb E_G[\mathbf1_{r>0}-r2^{2-t}].
\]
For even $n\ge6$ each integrand is nonnegative. For $r=1,2$ one has $t\ge r+1$. For any nonidentity with $r\ge3$ this same bound yields $r2^{2-t}\le r2^{1-r}<1$. For the identity the value $n2^{2-n}$ is strictly below one when $n\ge6$. Thus the gap is at least $(1-n2^{2-n})/|G|>0$ even without a Galois root field. A proportion $1-O_f((\log M)^{-(\kappa_R-1+\rho)})$ of positive squarefree everywhere locally soluble twists fail the Hasse principle. The rational count in degree four still holds, but its relative gap is zero under these local sign conditions.

For example, for $G=S_6$ the gap is $1-265/720-2\binom{10}{5}/4^5=161/1152$. The group average uses $\mathbb E_{S_n}[r y^t]=y\,\mathbb E_{S_{n-1}}[y^t]$ by marking a fixed point, and the standard cycle generating function $\mathbb E_{S_m}[y^t]=y(y+1)\cdots(y+m-1)/m!$. The conductor-32 octic has the regular cyclic action, giving gap $7/64$.

For integral local solubility, choose an integer $c_0$ with $f(c_0)>0$ and let $d_0=\operatorname{sf}(f(c_0))$. Among squarefree products $e$ of good root primes coprime to $d_0$, require $e\equiv1$ modulo a fixed modulus large enough for $e$ to be a local square at all bad and small primes and those dividing $d_0$. The twists $d_0e$ then have integral points separately at every finite place. At those specified primes use $c_0$ and divide its existing square coordinate by a unit square root of $e$. At the other good primes use Hensel or the two signs as above. Conversely any good divisor prime must be a root prime. Thus the everywhere integrally locally soluble positive family has order $M(\log M)^{\rho-1}$. Its proportion with an integer solution is at most $O_f((\log M)^{-(\kappa_I-1+\rho)})$. Here the gap is strictly positive already for all $n\ge3$, since $r2^{1-t}\le\mathbf1_{r>0}$ pointwise, with strict inequality at the identity.

These are source-level logarithmic upper bounds. The known conditional results on specializations and twists of fixed covers concern stronger height estimates or broader families. This calculation makes no priority claim. [Krumm on squarefree parts of all rational values](https://doi.org/10.5802/jtnb.959), [Granville on twists under abc](https://doi.org/10.1093/imrn/rnm027), [König–Legrand on specialization sets](https://doi.org/10.1017/S1474748019000537), [Loughran–Matthiesen on Frobenian multiplicative means](https://arxiv.org/abs/1904.12845).
