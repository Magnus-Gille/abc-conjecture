# An effective gap below the linear width

Fix a positive rational slope $A/B$ and a real algebraic number $\lambda$. For the odd consecutive input $c$ of the octic $h$, every sufficiently large positive square base $p$ with $p^2\mid h(c)$ satisfies
$$
 |Bp-Ac^2-\lambda c| \ \ge\ c\exp\{-C\sqrt{\log c\,\log\log c}\}.
$$
Here and below the constant and starting point are effectively computable in terms of the fixed data; numerical values for them are not provided. A bounded translation in the numerator, such as $8A$, is absorbed by enlarging $C$. The assertion is local to this prescribed slope. It implies the exclusion of every fixed sublinear power in this particular window.

There is a second application to the raw cofactor. For fixed $q\ge1$ and fixed $0<a<b$, let $h(c)=m p^2$ with $ac^2\le p\le bc^2$. For all sufficiently large $c$,
$$
 \min_{s\in\mathbb Z}|q^2m-s^2|
 \ \ge\ c\exp\{-C_{q,a,b}\sqrt{\log c\,\log\log c}\}.
$$
The denominator $p$ may be composite. This argument uses only elementary algebraic geometry, integrality, and polynomial coefficient bounds. It uses neither the external weighted affine counting theorem nor an effective version of Siegel's theorem. Its main arithmetic input is the curve calculation for the respective integral functions. [Prime-slope construction](abc_middle_quadratic_charts.md) · [Cofactor construction and conic argument](abc_middle_cofactor_square_gap.md)

## Quantitative elimination

Write $x=Bp-Ac^2+8A$ in the first case, and $x=qT-sp$ in the second. Restrict attention to $u=x/c$ close to the desired $\lambda$ (to zero for the stated cofactor result). The first chart has $T_0=1$, $p=(Ac^2+x-8A)/B$. The cofactor chart has $T_0=2C_0q\ne0$, where $C_0$ is the constant coefficient of $R_1$, and $p=(q^2D(c)-x^2)/\ell$. In this case $|\ell|$ is uniformly bounded because $|x|\ll c$ and $p\asymp c^2$; $\ell=0$ is impossible because $v_2(D)=7$. Treat its finitely many possible nonzero values separately. Put $t=T_0/p$ so that all even-order polynomials
$$
 F_n(x,t)=\sum_{l=1}^n f_{n,l}(x)t^l
$$
are integral at the points in question, as in the two linked constructions. Their top coefficient is a monic quartic to the power $n/2$, and $\deg f_{n,l}\le2l+1$ for every $l$. They are linearly independent on the $(x,t)$-plane. All height estimates below concern fixed chart data. Constants need not be uniform in the chosen slope, algebraic correction or multiplier $q$.

**Size of the construction.** The log of the sum of absolute coefficients of $F_n$ is $O(n\log(2n))$. Both constructions have $d=Rt$, $v=Rt^2+Jt$, with $R$ monic quartic and $J$ a fixed cubic. The monic division at index $l$ subtracts a polynomial coefficient $Q_l(x)$ times $g_l=v^{\lfloor l/2\rfloor}d^{\,l\bmod 2}$; start with $Q_n=1$ up to sign. In solving for $Q_s$ descendingly, the contribution from $Q_l g_l$ divided by $R^{\lceil s/2\rceil}$, with $i=l-s>0$, is
$$
 Q_l { \lfloor l/2\rfloor\choose i } J^i
       R^{\,\lceil l/2\rceil-i-\lceil s/2\rceil}
$$
up to a sign. The last exponent lies between $-i$ and zero. The actual quotient is the polynomial part at infinity of the sum. Give Laurent series the absolute coefficient norm $\sum |a_j|R_0^j$ for a fixed radius $R_0>1$ strictly larger than all roots of $R$ in modulus. The inverse polynomial $1/R$ has finite norm there, multiplication is submultiplicative, and dropping negative terms is a contraction. Therefore
$$
 \|Q_s\|\le\sum_{l>s}(C_1n)^{l-s}\|Q_l\|
           \le (2C_1 n)^{n-s}.
$$
The second inequality follows by downward induction and the geometric sum. Since $\|g_l\|$ (also summing absolute coefficients in $t$) is at most an exponential in $l$, this proves the claimed height bound. All polynomial degrees are $O(n)$ by the explicit degree calculation for $f_{n,l}$.

For $u$ in a fixed small interval about $\lambda$ write $p=c^2 K(u)+O(c)$. Here $K=A/B$ in the first chart and $K=(1792q^2-u^2)/\ell$ in the second. $K$ stays bounded away from zero. The terms of degree $2l+1$ in $f_{n,l}$ then give a rational function $A_n(u)$ with
$$
 F_n(uc,T_0/p)=c A_n(u)+O(\exp(C_1 n\log(2n))).
$$
The estimate is uniform for $n\le\log c$ and follows by expanding $(p/c^2)^{-l}$ about $K(u)^{-l}$ on this interval. The error in the reciprocal power is at most $O(l C_2^l/c)$, while the terms of $x$-degree at most $2l$ have size $O(\exp(C_3 n\log(2n)))$. Multiplication by $K(u)^n$ gives $A_n$ a polynomial numerator of degree $O(n)$ and log norm $O(n\log(2n))$ after clearing a fixed rational denominator to an $O(n)$ power.

Choose $k\ge1$, let $d_\lambda$ be the degree of the minimal polynomial of $\lambda$, and put $N=2d_\lambda k+4$. In the span of $F_2,\ldots,F_{2N}$ require the leading rational function to vanish to order $k$ at $\lambda$. Clear the common denominator $K(u)^{2N}$ and reduce the numerator modulo the $k$-th power of the minimal polynomial. These are at most $d_\lambda k$ rational linear conditions on $N$ coefficients. Their integer matrix has log height $O(N\log(2N))$. For the fixed minimal polynomial of leading coefficient $a_0$, the first $O(N)$ coefficients of the reversed inverse $k$-th power have common denominator dividing $a_0^{k+O(N)}$: each term of order $u^i$ introduces at most $i$ additional factors of $a_0$ when expanding at infinity. A fixed sufficiently large coefficient radius bounds their absolute sizes by $\exp(O(N))$. Polynomial division therefore preserves the asserted log-height bound.

Two independent short integer kernel vectors suffice. Write $H\ge1$ for the matrix height and $r\le d_\lambda k$ for its number of rows. Among the integer vectors in $[0,M]^N$, $M=\lceil(3NH)^2\rceil$, there are at most $(2NHM+1)^r$ images. One fiber has more than $M+1$ points by $N\ge2r+4$. A line has at most $M+1$ integer points in the box (project to any nonconstant coordinate). Two independent differences thus lie in the kernel and their log norm is $O(N\log(2N))$. The corresponding $G_1,G_2$ have degree $O(N)$, log norm $O(N\log(2N))$ and are integral at every observation. Their leading functions have magnitude at most $\exp(C_4 N\log(2N))|u-\lambda|^k$ by the divisibility just imposed, bounding the coefficients of the polynomial quotient after division. Hence
$$
 |G_i(x,T_0/p)|\le \exp(C_5 N\log(2N))\,(1+c|u-\lambda|^k).
$$

**Why the levels cannot share a curve.** For any fixed rational levels $b_i$, the equations $G_i=b_i$ have no common curve on $t\ne0$. Indeed on the original $(c,x)$-plane the pole lemmas in the two linked notes give a single normalized branch on which $F_2,\ldots,F_{2N}$ have strictly increasing positive pole orders, apart from at most one cancellation index. At a finite bad point the top generator power dominates all subtractions. At infinity the two highest terms have orders $n(2r-s)$ and $n(2r-s)+(s-r)$, with signed $p$ pole order $s<2r$ and $x$ pole order $r$. The larger is strictly increasing with $n$; at $s=r$ the leading ratio is $n$ times a fixed nonzero constant. Thus the restrictions have rank at least $N-1$ even modulo constants. Two independent kernel vectors cannot both restrict to constants on the whole curve.

For precision about fields, a putative common complex component defined by these rational equations is defined over $\overline{\mathbb Q}$. Lift it to the $(c,x)$-plane by $p=T_0/t$; $c$ satisfies a monic quadratic equation over the open chart. Take an irreducible lifted component and the squarefree product of its distinct Galois conjugates. The prime-slope proof applies even to an individual complex component (on $c$ constant the infinity case applies, since $p$ is affine in $x$). In the cofactor proof the conic intersection argument also applies to the squarefree product: if all branches were regular at the conic and missed its two directions at infinity, Galois invariance gives the equal intersection multiplicities and the same cubic-versus-quadratic contradiction. The local Puiseux calculation already counts all branches with multiplicity. There is therefore a branch of a conjugate on which the rank is at least $N-1$. All conjugates would have satisfied the same rational level equations. This is impossible.

**A bound on the denominator.** On an observed point satisfying $c|u-\lambda|^k\le1$, take $b_i=G_i(x,t)\in\mathbb Z$. The two polynomials $G_i-b_i$ have log norm $O(N\log(2N))$. Remove powers of $t$ individually since $t\ne0$. Their gcd over $\mathbb C[x,t]$ is one by the preceding argument. A nonzero constant would immediately exclude the point. Otherwise the resultant eliminating $x$ is a nonzero integer polynomial in $t$ of degree $O(N^2)$ and log norm $O(N^2\log(2N))$ by the Sylvester determinant of order $O(N)$. If one polynomial already depends only on $t$, use it directly. The denominator of the rational root $T_0/p$ in lowest terms divides the leading coefficient. In particular
$$
 \log p \le C_6 N^2\log(2N)+\log |T_0|.
$$
The estimate is uniform over the actual levels.

Finally put $k=\lfloor\eta\sqrt{\log c/\log\log c}\rfloor$, with fixed $\eta>0$ small enough that the last bound contradicts $p\asymp c^2$ for all large $c$. If $|u-\lambda|\le\exp(-C_7\sqrt{\log c\,\log\log c})$, then $c|u-\lambda|^k\le1$ for a sufficiently large $C_7$. This proves the claimed gap for $x$. For the raw cofactor use $|qT-sp|\ll q/c^2+|q^2m-s^2|/q$ and absorb the fixed factor into $C$. Every estimate used in choosing the constants admits a direct finite bound from the fixed integer polynomials and a rational neighborhood of $\lambda$; this note does not optimize their sizes.

This is a pointwise result around each fixed prescribed direction. The excluded proportion of the entire central prime interval still tends to zero. The proof does not give a population bound for unstructured isolated squares.

## A separate explicit instance

For $c\ge2^{504}$ and $c^2/2\le p\le2c^2$, the inequality $|m-s^2|\le 2^{-40}c^{6/7}$ is impossible. Unlike the preceding asymptotic estimate, this statement gives a numerical starting point and constants. To verify it, $j=T-sp$ would have $|j|\le 2^{-37}c^{6/7}$ by $T-\sqrt h<960/c^2$ and $p/\sqrt m\le64/15$. Consequently $895<\ell\le3590$. Use $t=L/(\ell p)$ for this calculation, so $|t|\le2^{19}/c^2$. The new $d=R(j)t$ and $v=R(j)t^2+H(j)t$ become integral on multiplication by $\ell$ and $\ell^2$, respectively.

The verifier uses the 26 monomials $j^i t^l$ with $1\le l\le4$ and $3i\le7l$. Membership in the integer-coordinate ring is imposed by exact monic remainders in the triangular basis. The resulting 24-by-26 matrix yields two independent integral forms, each an integer after multiplication by $\ell^4$. At the quoted size the sums of absolute term bounds are below $9\cdot10^{-21}$ and $5\cdot10^{-17}$. Both forms would vanish. After the harmless factor $t$ is removed, their resultant in $t$ factors as a constant times $R(j)^8$ times a quadratic with nonsquare discriminant. Neither factor has an integer zero. [Exact low-degree certificate](abc_middle_cofactor_explicit.py)
