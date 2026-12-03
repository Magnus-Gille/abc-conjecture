# A power saving for four conjugate representatives of depths 3, 2, 1, 1

Research note, 3 December 2026. Put $h(T)=T^8-32T^6+160T^4-256T^2+128$. Fix positive $b,B$. The number of ordered data sets consisting of a prime $p\ge bN$ and four integers $|x_i|\le BN$ which represent four different sign pairs of the roots of $h$ modulo $p$ and satisfy
$$
 p^3\mid h(x_1),\qquad p^2\mid h(x_2),\qquad p\mid h(x_3),h(x_4)
$$
is $O_{b,B}(N^{0.94})$. Moreover $p\ll_B N^{12/11}$ pointwise. Reordering and independently signing the four representatives costs a fixed factor. The counting assertion uses the weighted affine determinant theorem in the September 2026 OpenAI manuscript. The finite-field matrices and the present application are separate from that manuscript's Lean result. The prime is common to the four representatives; this theorem leaves the count of isolated single squares near $N^2$ open. [Source for the affine theorem, §3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

## Twelve polynomials and the prime bound

Let $K=\mathbb Q(\zeta_{32})^+$ and $s_k=\sec(k\pi/16)$. The eight roots of $h$ are Galois conjugate algebraic integers. The sign involution negates all four tuple coordinates simultaneously. Choose the first coordinate $s_1$ and the remaining $s_k$ for $k=3,5,7$, permuting the second coordinate to be the one of depth two. The last two coordinates are interchangeable. For a given observation this choice is possible after changing signs: map $s_1$ at the unique split place corresponding to $x_1\bmod p$ and label the other three sign pairs by their reductions there. The simple root at that place lifts to any required depth; the signed coordinates are congruent to their corresponding $s_k$ modulo the indicated place powers. These choices give three systems in total. [Conjugate identities and local orientations](abc_hensel_companion_separation.md)

At every one of the eight conjugate tuples $a$ require the Hasse coefficient $[y^\nu]F(a+y)$ to vanish for all $3\nu_1+2\nu_2+\nu_3+\nu_4<11$. Use all 1,036 monomials of even total degree at most 12. The two opposite tuples give redundant conditions. Each of the 256 Hasse multiindices requires four rational conditions: the value under the central sign involution changes by $(-1)^{|\nu|}$, putting it in the appropriate four-dimensional rational eigenspace. At a completely split auxiliary prime $q$, evaluation at one place from each opposite pair identifies the reduction of that eigenspace in the local ring of integers with $\mathbb F_q^4$. This follows also by splitting the eight evaluation factors and projecting with $(1\pm\sigma)/2$.

For each of the three coordinate orders the $1{,}024\times1{,}036$ jet matrix has row rank 1,024 over $\mathbb F_{257}$. Its 12-dimensional nullspace therefore lifts from the rational system: choose a unit pivot minor and solve over $\mathbb Z_{(257)}$ in a compatible local lattice basis. Equivalently, start with a rational integral basis of the appropriate eigenspace saturated at 257; splitting changes its rows by an invertible matrix. Fix an integral basis of twelve rational solutions after clearing denominators prime to 257. Write them $F_1,\ldots,F_{12}$, and write $G_i$ for their degree-12 homogeneous parts. All products of the reduced $G_i$ by degree-nine monomials span the entire 2,024-dimensional space of degree-21 homogeneous polynomials in four variables over $\mathbb F_{257}$; the matrix has 2,640 rows. Thus the same spanning holds in characteristic zero. In particular the $G_i$ have no common nonzero vector even over $\mathbb C$, since otherwise every coordinate's 21st power would vanish on it. The four tuple vectors before simultaneous negation have rank four; the determinant can be checked in the same split field. I also obtained jet rank 1,024 and product rank 2,024 for each order at both 97 and 193, independently of the companion's exact C++ calculation at 257. [Independent matrix certificate and replay instructions](abc_weighted_jet_rank_verify.md)

At a true observation every $F_i(x)$ is divisible by $p^{11}$. Indeed the polynomial Taylor expansion about the oriented tuple has integral Hasse coefficients, and every surviving term has the requisite valuation. The prime is unramified and contraction of its 11th power to the rational integers gives $(p^{11})$. The common affine zero set of the $F_i$ is finite, since its projective closure has no point at infinity. Its finitely many integer tuples admit finitely many primes, as $h$ has no integer root. For every other tuple a nonzero $F_i(x)$ has absolute value $O_B(N^{12})$, proving the pointwise prime bound.

## Counting the quotient coordinates

Set $k_i=F_i(x)/p^{11}$. On one box for the whole range, the coordinates $(x_1,\ldots,x_4,p)$ have weight $a=12/11$ and the twelve integral $k_i$ have weight 1, all in scale $N$. The latter bound uses $p\ge bN$. Fixed multiplicative constants in the coordinate bounds can equally be absorbed with an arbitrarily small enlargement of the free epsilon in the affine theorem.

Take the affine closure of the graph of these quotients over $p\ne0$, keeping the five original coordinates. It has dimension five. For an irreducible rationally defined subvariety of dimension $j$ containing observations, take the projective closure $V\subseteq\mathbf P^5$ of its projection to the five original coordinates. Over the open graph projection is an isomorphism, so $\dim V=j$. Write $e=\deg V$. Dimensions and degrees of relevant subvarieties are bounded at each stage of the affine theorem.

There is a uniform arithmetic stopping rule whenever the projected observations lie in a proper rational hyperplane. A hyperplane
$$
 A_0+\sum_{i=1}^4 A_i x_i+A_5 p=0
$$
through them may be chosen with primitive integer coefficients $N^{O(1)}$, by solving the system on a maximal independent subset of the bounded observation rows. For a nonempty set this cannot be the hyperplane $p=0$. The algebraic integer $A_0+\sum A_i s_i$ has nonzero norm: its vanishing would give all eight conjugate equations; opposite pairs force $A_0=0$ and the four independent signed tuple vectors then force every $A_i=0$ for $1\le i\le4$. On reduction at the selected place, every observed prime divides that nonzero norm of size $N^{O(1)}$. There are $O_b(1)$ primes of size at least $bN$ dividing it. Each such prime supports boundedly many tuples since each coordinate comes from eight root classes modulo $p$ in an interval of length $O_B(N)$. This stopping rule also applies if $V$ is linearly degenerate. In the remaining case $V$ spans $\mathbf P^5$ and the standard degree bound for a nondegenerate projective variety gives $e\ge6-j$. For $j=1$ the ordinary projected coordinate Hilbert polynomial alone therefore gives the affine threshold $\delta_1\le a/5<0.219$.

For $2\le j\le5$ introduce the two projective coordinate blocks
$$
 [z:x_1:\cdots:x_4:p],\qquad [zp^{11}:F_1^{\rm hom}:\cdots:F_{12}^{\rm hom}],
$$
where the $F_i$ are homogenized to ordinary degree 12 using $z$. The second block is $[1:k_1:\cdots:k_{12}]$ on the affine observed graph. Its common base locus in $\mathbf P^5$ is finite. In the affine chart it consists of $p=0$ and the finite common zero set of the $F_i$. At infinity the lack of a common nonzero root for the $G_i$ leaves only the vertex $[0:0:0:0:0:1]$.

Consider the closure of this two-block graph on $V$. Its mixed degree from $j-h$ general hyperplanes in the first block and $h$ in the second is $e\,12^h$ for $0\le h<j$. In fact the first $j-h$ hyperplanes avoid the finite base locus on their common section. There the second map has no base points, with hyperplane line bundle the restriction of $\mathcal O(12)$. Thus the intersection degree is that of $h$ such divisors on the section. Fibres of the graph over the original base points do not meet the general first-block slice. The remaining pure second-block degree lies between zero and $e\,12^j$ by Bézout away from the finite base locus (and is zero for a smaller-dimensional second image). It follows that the space of products of at most $u$ first-coordinate factors and $v$ quotient-coordinate factors has dimension at least
$$
 \frac{e}{j!}\big((u+12v)^j-(12v)^j\big)-O((u+v+1)^{j-1})
$$
along any fixed rational ray of positive bidegrees. This is the usual leading term of the bigraded Hilbert polynomial. Dehomogenizing the two blocks at their displayed nonzero first coordinates preserves the rank of the bihomogeneous sections on the affine graph.

For uniformity as the subvariety varies, write the fixed rational bidegree ray as multiples of an integer pair $(u_0,v_0)$. Embed its graph by the corresponding Segre–Veronese embedding. Its ordinary degree is uniformly bounded in terms of $e,u_0,v_0$ and the fixed ambient spaces by the mixed-degree bounds just proved. Its ordinary degree-$n$ Hilbert piece is exactly the image of the original sections of bidegree $(nu_0,nv_0)$: any monomial at that bidegree splits into $n$ factors of bidegree $(u_0,v_0)$. Irreducible projective varieties of bounded degree in a fixed projective space have a uniform lower Hilbert estimate $d' n^j/j!-O((n+1)^{j-1})$, where $d'$ is their degree. For example, project birationally by general linear forms to a hypersurface of degree $d'$ in dimension $j+1$ and count its independent monomials; a linear space has the direct binomial estimate. This gives the required uniform lower bound without any restriction on the coefficients of the changing subvariety.

For a polynomial weight budget $W$ choose the fractions $v/W$ equal to $1/2,13/20,3/4,4/5$ at $j=2,3,4,5$, respectively, and $u/W=(1-v/W)/a$, taking a common integral multiple on each fixed ray rounded down to lose at most a constant in $W$. The cost is at most $W$. In the notation of the source theorem, the displayed Hilbert bound and $e\ge6-j$ give
$$
 (\delta_2,\delta_3,\delta_4,\delta_5)
 \ \le\ (0.210,0.177,0.165,0.166).
$$
For each $j$ this is an inequality between rationals after raising to the $j$th power: multiply the proposed $\delta_j^j$ by $(6-j)((u/W+12v/W)^j-(12v/W)^j)$ and obtain a number greater than one. The five running maxima sum to at most $0.219+0.210+0.177+0.166+0.166=0.938$. The affine theorem with slack gives $O_{b,B}(N^{0.94})$; the bounded exceptional fibres and the finitely many zero tuples are included. This proof concerns all four representatives together. It supplies no bound of this size for a single root of multiplicity two at an unrelated prime.

## A limitation of pointwise jet interpolation alone

There is also a lower threshold for the simpler strategy of forcing individual polynomial values to zero from their size. If a nonzero polynomial $G$ of degree $d$ has weighted order at least $t$ at all eight tuples, then
$$
 \frac d t\;\ge\;\frac 86\left(\frac{11}{12}\right)^3
 =\frac{1331}{1296}>1.02.
$$
Intersect $G=0$ with three general members of the verified order-11, degree-12 system. The homogeneous system has finite base locus in $\mathbf P^4$, so three generic members intersect properly on the hypersurface $G=0$. At each tuple make the finite flat local substitution $x_i-a_i=y_i^{w_i}$, with $w=(3,2,1,1)$, of rank six. The pullbacks have ordinary multiplicities at least $t,11,11,11$. The local intersection lower bound is their product, while pullback multiplies the original local intersection length by six. Summing at the eight distinct tuples and comparing with the global Bézout degree $d\,12^3$ proves the claim. It is the integer quotient coordinates, retained even when they are nonzero, that allow the counting proof to reach $p\gg N$.

Related calculations cover the lower-prime extension and the profile with a second double root. [Independent verifier and lower-prime corollary](abc_weighted_jet_rank_verify.md) · [The $(2,2,1,1)$ upper range and its linear-scale obstruction](abc_hensel_2211_edges.md)

A separate three-root calculation now removes the fourth representative while retaining a power saving. [The $(3,2,1)$ profile](abc_octic_profile_321.md)
