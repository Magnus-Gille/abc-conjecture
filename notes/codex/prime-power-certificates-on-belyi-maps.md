# Counting rational-map images certified by one fixed supply of prime powers

Let \(f:\mathbf P^1\to\mathbf P^1\) be a fixed rational Belyi map of degree \(d\) over \(\mathbf Q\). Let \(F(U,V)\) be the primitive integral binary form whose divisor consists of the distinct points above \(0,1,\infty\), each once. It is squarefree over \(\overline{\mathbf Q}\), and Riemann–Hurwitz gives \(\deg F=d+2\). The height of the primitive output triple at a reduced fraction \(u/v\), with \(B\le\max(|u|,|v|)<2B\), is comparable to \(B^d\). Indeed a homogeneous presentation by coprime forms has bounded common divisor at primitive inputs by the resultant, and bounded ratios of archimedean maxima by compactness. Outside a fixed set of primes the output radical is supported on \(F(u,v)\). Exclude the finitely many inputs above the three special values.

Suppose one certifies a small radical solely by finding \(M\mid F(u,v)\) and using
\[
 |F(u,v)|\,\operatorname{rad}(M)/M\le C B^d .
\]
The expression on the left is an upper bound for \(\operatorname{rad}(F(u,v))\). Fix \(C\). Uniformly in \(B,M\) the number of primitive projective inputs that admit this *particular certificate* is \(O_{f,C}(K_f^{\omega(M)})\), with a constant \(K_f\) depending only on \(f\).

In the chart \(|u|\le|v|\), put \(x=u/v\) and \(G(x)=F(x,1)\). The size test gives
\[
 |G(x)|\ll_C M/(\operatorname{rad}(M) B^2).
\]
For \(0<t<1\), the subset \(|G(x)|\le t\) of \([-1,1]\) is contained in a bounded number of intervals of length \(O_F(t)\). This follows by separating its simple real roots, bounding the derivative from below there, and using compactness elsewhere. For larger \(t\) the same covering follows from the full interval. Interchange \(u,v\) in the other chart.

There are \(O_F(K_f^{\omega(M)})\) admissible classes in \(\mathbf P^1(\mathbf Z/M)\). At a good prime each simple projective root lifts uniquely. At a bad prime use either unit chart. Bezout applied to the univariate polynomial and its derivative bounds the minimum of their valuations uniformly. For a root modulo \(p^e\) at sufficiently high \(e\), Hensel then places the residue within \(p^{-(e-O_F(1))}\) of an actual root in \(\mathbf Z_p\). This bounds the number of lifts modulo \(p^e\) independently of \(e\). Combine the local bounds by CRT.

In a fixed projective residue class the cross determinant of distinct reduced inputs is a nonzero multiple of \(M\). In a chart the slopes are separated by at least \(M/(4B^2)\), even when its denominators share a prime with \(M\). Every interval above therefore contains \(O_{f,C}(1)\) inputs in that class.

In particular, if all permitted \(M\)'s divide a fixed integer \(N\le H^k\) and the input height is at most \(H^k\), then only \(H^{o(1)}\) images can be certified in this way. Sum over dyadic heights and \(\sum_{M\mid N}K_f^{\omega(M)}\le \tau(N)K_f^{\omega(N)}=H^{o(1)}\). This estimate allows a different divisor choice and different root choices for every input and includes archimedean cancellation. It controls certificates based on the prescribed pool. New repeated primes of \(F(u,v)\) can still yield other small-radical images.

## A lower bound in every fixed image with three rational special points

Let \(f\) have three distinct rational points over the three special values collectively. Precompose with the fixed rational projective change sending \(0,1,\infty\) to those points. Each exceptional input triple gives a reduced fraction \(u/v\), with \(0<u<v\), height \(H=v\) and radical \(R=\operatorname{rad}(uv(v-u))\). The form of degree \(d+2\) above is divisible by \(UV(U-V)\). Its remaining factor has degree \(d-1\) and takes absolute value \(O_f(H^{d-1})\). Hence the output, written as a primitive positive triple by taking the absolute values of its signed coordinates, satisfies
\[
H'\asymp_f H^d,\qquad R'\ll_f R H^{d-1},\qquad H'/R'\gg_f H/R.
\]
Here we omit the finite special fibers. Each output has at most \(6d\) inputs because signs and permutations give at most six rational ratios. Bright's construction therefore gives infinitely many distinct triples in this image with
\[
\log(H'/R')\ge\left(\frac{6.563}{\sqrt d}-o(1)\right)
\frac{\sqrt{\log H'}}{\log\log H'} .
\]
For example, the degree-four map \(t\mapsto(1-t^2)^2/(1+t^2)^2\) gives the three squares of a primitive Pythagorean triple after cancellation. The lower bound there has constant \(3.2815\). A sequence with a fixed positive input deficit would likewise give a positive output deficit, reduced by a factor \(d\) in the logarithmic height. [Bright, Theorem 3.1](https://cs.uwaterloo.ca/~cbright/reports/abc-lower.pdf)

## How many normalized maps can amplify a single input?

Allow the degree and the rational map to vary. Mark three distinct special points of each map and normalize them to \(0,1,\infty\) in its source. There are at most \(C^d\) normalized maps of degree \(d\), for some absolute \(C\), even over \(\mathbb C\). The dessin associated to the map is a connected bipartite map on the oriented sphere with \(d\) edges. Each unmarked dessin determines one map up to source automorphism. Marking three of its \(d+2\) special points costs at most \((d+2)^3\), and the normalization then fixes the source automorphism. [Pakovich–Zvonkin, §2.2](https://pakovich.github.io/der.pdf)

For an elementary exponential count, include a rooted spanning tree of \(t\) edges in the planar map. There are at most \(4^t\) rooted plane tree shapes. Cut the sphere open along the tree, using one boundary slot for each of its \(2t\) corners. Distributing \(2(d-t)\) chord endpoints among the slots costs at most \(2^{2d}\) by stars and bars. The noncrossing pairing of the endpoints costs at most \(4^{d-t}\). Each connected bipartite graph has at most two choices of its vertex coloring. Cyclic-root choices and the sum over \(t\) cost only a polynomial in \(d\). A connected bipartite map with positive edge count has \(t\ge1\). Every such map has a spanning tree, so overcounting by tree choices is harmless.

Write a rational normalized map as \([F:G]\) with coprime integral homogeneous forms of degree \(d\), primitive joint coefficients of absolute value at most \(B\). For coprime input coordinates of height \(H\), the output height obeys
\[
\log H'\ \ge\ d\log H-(2d-1)\log B-O(d\log(2d)).
\]
In fact the adjugate of the degree-\(d\) Sylvester matrix gives representations of \(\operatorname{Res}(F,G)X^{2d-1}\) and \(\operatorname{Res}(F,G)Y^{2d-1}\) by \(F,G\) with cofactors of degree \(d-1\). Each coefficient of a cofactor is bounded by \((2d-1)!\,B^{2d-1}\). Evaluating at coprime inputs shows that the common divisor of the two output values divides the resultant. Using the input coordinate of largest absolute value in the archimedean inequality, the quotient of the absolute resultant by that common divisor is at least one, giving the bound.

Consequently, for one seed of height \(H\to\infty\), suppose the candidate normalized maps satisfy \(\log B+\log(2d)=o(\log H)\) uniformly. Among outputs of height at most \(X\), one then has \(d\le(1+o(1))\log X/\log H\). Summing the exponential count over these degrees gives \(X^{O(1/\log H)}\) outputs. This allows all dessins and unrestricted degree subject to the stated coefficient and degree growth. An amplifier yielding a fixed positive power of the output height would have to leave these bounds or vary some other part of the construction.
