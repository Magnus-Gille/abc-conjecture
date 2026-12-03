# Five rational abc identities on the dyadic transfer factors

Work note, 3 December 2026. Fix a dyadic degree $d=2^s\ge4$. For the consecutive-seed family consider **every** nonconstant rational map on the input line defined over $\mathbb Q$ whose zeros, poles and points over 1 belong to the existing transfer factors, and suppose that the degree-$d$ layer occurs in one of those three fibres. Up to permutation of $0,1,\infty$ there are exactly five such maps. Three have degree $d$. Two have degree $2d$ and use the entire support. At every odd seed $c\ge3$, the standard transfer triple has strictly larger height than the other full-support triple, and both have exactly the same radical. This identifies the best quality amongst those full-support identities at each individual seed.

## The support on the input line

Use homogeneous coordinates $[X:Z]$, so that $c=X/Z$. Set $G_1=X^2-2Z^2$ and $G_{i+1}=2G_i^2-X^{2^{i+1}}$ for $i\ge1$. The degree of $G_i$ is $2^i$. For $i\ge2$ its affine form is $c^{2^i}T_{2^i}(1/c)$; for $i=1$ the sign is reversed. Each $G_i$ is irreducible over $\mathbb Q$. At a primitive $2^{i+2}$-th root $\zeta$, the root $2/(\zeta+\zeta^{-1})$ generates the real cyclotomic subfield of degree $2^i$, as can also be seen from the reciprocal Chebyshev description.

The available support $S$ comprises the zeros of $X,Z,X-Z,X+Z,G_1,\ldots,G_s$. It has $2d+2$ distinct geometric points. Put
$$
 A=X^d,\qquad B=G_{s-1}^2,\qquad D=A-B,\qquad H=G_s=2B-A,\qquad t=B/A.
$$
Here $D=4^{s-1}Z^2(X-Z)(X+Z)\prod_{j=1}^{s-2}G_j^2$, by successive differences of squares, with an empty product for $s=2$. In particular $S=t^{-1}(\{0,1,1/2,\infty\})$, and the marked layer is the fibre $t=1/2$.

## Specializing a rational function at the marked orbit

Permute the three rational target values so the marked orbit maps to 1. The map can then be written over $\mathbb Q$ as a constant times a product of the above homogeneous factors with possibly negative exponents, excluding $G_s$ and with total homogeneous degree zero. Denote the exponents by $e_X,e_Z,e_-,e_+,e_1,\ldots,e_{s-1}$. On substitution $X=2z$, $Z=1+z^2$, the two linear forms $X-Z,X+Z$ are $-(1-z)^2,(1+z)^2$. Also
$$
 G_j(2z,1+z^2)=\pm 2^{2^j-1}(1+z^{2^{j+1}}),
$$
with minus sign precisely at $j=1$. At a primitive $4d$-th root $\zeta$ all these factors are nonzero and the product has rational value 1.

Taking absolute values at all conjugates, the factor $\zeta^{e_X}$ disappears. The automorphism $\zeta\mapsto-\zeta$ fixes $\zeta^2$ and interchanges $|1-\zeta|$ and $|1+\zeta|$. Their values differ because $\zeta$ has order at least eight. Hence $2e_-=2e_+$. Replace the paired factors using $|1-w|\,|1+w|=|1-w^2|$. Repeat the comparison on $w=\zeta^2,\zeta^4,\ldots$ as long as $w$ has order at least eight. The automorphism $w\mapsto-w$ lifts to an automorphism of the original cyclotomic field (use any odd lift of its exponent), so the remaining product has equal absolute value at the two conjugates. This proves
$$
 2e_-=2e_+=e_Z=e_1=\cdots=e_{s-2}.
$$
At order four the absolute values agree, so the top exponent $e_{s-1}$ remains free. Homogeneity and the displayed product for $D$ now express the original rational function as
$$
 K(1-t)^{e_-}\left(G_{s-1}/X^{d/2}\right)^{e_{s-1}},\qquad K\in\mathbb Q^\times.
$$
At the marked orbit the last base has value $\pm1/\sqrt2$ and $1-t=1/2$. Rationality forces $e_{s-1}$ even. Thus every map under consideration factors through $t$.

## The four-point calculation

Write the map as $v(t)$. Surjectivity of $t$ and the equality defining $S$ force all three special fibres of $v$ to lie in $T=\{0,1,1/2,\infty\}$. By Riemann–Hurwitz their union has at least $\deg v+2$ points, so $\deg v\le2$. A degree-one map has any three of the four points in its support, with $1/2$ required. There are exactly three choices up to target permutation.

For degree two there must be two ramified singleton fibres and one fibre containing the two remaining points. Sending the two ramified points to zero and infinity in source coordinates shows the two other points must have opposite coordinates. Equivalently the ramified pair and the remaining pair are harmonic conjugates. For $T$, the only unordered partition with this property is $\{0,1\}\mid\{1/2,\infty\}$, as a cross-ratio computation gives $-1,2,1/2$ for the three possibilities with suitable ordering. Either pair can be the ramified pair. Representatives are $(2t-1)^2$ and $((1-t)/t)^2$.

The five homogeneous identities, with signs subsequently ordered to make an integer abc triple, are
$$
 H+D=B,\quad H+A=2B,\quad H+2D=A,\qquad
 H^2+4BD=A^2,\quad AH+D^2=B^2 .
$$
For an odd integer $c\ge3$, evaluate at $[c:1]$. Then $A$ is odd and coprime to $B$ because $G_{s-1}(c)$ has constant coefficient a signed power of two. Both displayed degree-$2d$ identities give primitive triples and both have prime support equal to the union of the supports of $A,B,D,H$ (here $2\mid D$). Also $0<B<A$, since $|T_{d/2}(1/c)|<1$ and the integer polynomial $G_{s-1}$ has no such root. For strictness in the Chebyshev inequality, equality would imply $D=0$, excluded by its factored formula. The first height is $A^2$. The second is $B^2$ if $H>0$ and $D^2$ if $H<0$, both strictly smaller. These comparisons concern positive primitive triples after taking absolute values. They do not determine the frequency of square divisors in $H(c)$.

At degree eight the [independent exact enumeration](abc_dyadic_line_unit_check.py) enumerates rational homogeneous identities directly and returns the same five. The proof above holds at all the indicated fixed degrees. The general cyclotomic unit-equation problem allows more functions and coefficient fields. Zhao treats the related complex unital functions at small level. We make no priority assertion. [Zhao, version 5](https://arxiv.org/abs/2103.15745v5)
\nThe optional switch --next-full additionally checks all 3,160,258 full-support candidates of degree 32 at the following layer. A modular three-point test discards only impossible dependencies. The survivors are checked at 33 distinct integer inputs, enough to certify degree-32 polynomial identities exactly. It finds the two predicted full-support charts.\n