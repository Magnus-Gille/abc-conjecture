# Multiplicative uniqueness above prime fifth powers

Let \(p\in[P,2P]\) be prime. Consider the integers \(c\) in \((p^5,p^5+p^3]\) with largest prime factor \(P^{o(1)}\) and \(\operatorname{rad}(c)\le P^{r+o(1)}\), where \(r>0\) is fixed and all errors are uniform. The number of distinct successful primes and the total number of pairs satisfy
\[
 \#\{p\}\le P^{2r/3+o(1)},\qquad
 \#\{(p,c)\}\le P^{4r/5+o(1)} .
\]
For [Carella's original conditions](carella-v3-audit.md) one has \(r=5/7\), giving exponent \(10/21\) for primes. Using the exponents of the factors as well gives \(66/119\) for the total number of pairs, as proved below. The earlier [one-layer bound](carella-v3-fifth-power-count.md) also treats unrestricted largest prime factors. The sharper estimates here use the smoothness of the individual primes. Each still allows infinitely many successful prime bases.

## Recovering a prime product exactly

For two hits, write \(c_i^{1/5}=p_i+u_i\). The mean value theorem gives \(0<u_i\le1/(5p_i)\), so
\[
 0<(c_1c_2)^{1/5}-p_1p_2
 \le\tfrac15(p_1/p_2+p_2/p_1)+(25p_1p_2)^{-1}
 \le\tfrac12+(25P^2)^{-1}<1 .
\]
Thus the integer part of the fifth root of a product recovers the unordered *prime* pair, by unique factorization. This applies even when two different integers are hits at the same prime.

For any fixed \(C\), the number of integers up to \(C P^5\) with radical at most \(M\) is at most \(M P^{o(1)}\), uniformly in \(M\ge1\). Each radical determines the support. Its cardinality is \(k=O(\log P/\log\log P)\) by the factorial lower bound, and at most \(\binom{O(\log P)}{k}=P^{o(1)}\) exponent vectors fit the size bound.

## Counting distinct bases

Select one hit per prime. Write each selected \(c=UV\) by assigning its complete prime powers to two groups. Stop adding powers to \(U\) when its radical first reaches \(P^{r/3}\), or take all powers when there is insufficient mass. The overshoot costs \(P^{o(1)}\) by the largest prime hypothesis. There are at most \(N_U=P^{r/3+o(1)}\) possible first factors and \(N_V=P^{2r/3+o(1)}\) second factors.

Use each selected pair of factors as an edge of a bipartite graph. A rectangle would give equality of the two products of opposite edge labels \(c\) and hence equality of the corresponding unordered prime pairs. All four edges belong to distinct primes, which rules out a rectangle. Counting pairs of first-side vertices with a common second-side neighbor bounds the number of edges by \(O(N_V+N_U\sqrt{N_V})\). This proves the first estimate.

## Counting all hits, including repeated bases

We need three groups \(A,B,C\) and a product \(h\) of at most four exceptional prime powers, so that \(c=hABC\) and
\[
 A\le c^{1/5},\quad B,C\le c^{2/5},\qquad
 \operatorname{rad}(A)\le\operatorname{rad}(c)^{1/5},\quad
 \operatorname{rad}(B),\operatorname{rad}(C)\le\operatorname{rad}(c)^{2/5}.
\]
To obtain them, attach the two weights \((\log q,e\log q)\) to every exact prime power \(q^e\) of \(c\). Fractional inclusion variables in \([0,1]\) can select exactly one fifth of each total weight, by taking every variable equal to one fifth. A vertex of this bounded polytope has at most two fractional entries, since otherwise the two weight equations admit a nonzero perturbation on its fractional coordinates in both directions. Put the unit entries in \(A\), save the fractional entries in \(h\), and retain the zero entries for the next step. They have at most four fifths of each initial total. Use the same construction to bisect the remaining two weights, assigning at most two more fractional entries to \(h\). The two integral groups give \(B,C\). There are \(P^{o(1)}\) possibilities for \(h\), since each underlying prime is \(P^{o(1)}\) and each exponent is \(O(\log P)\). Choose any one decomposition per hit.

Fix \(h,C\) and draw the bipartite graph of pairs \((A,B)\). A pair determines its integer \(c\) and hence a unique base (the original windows are disjoint). Label the edge by its prime \(p\). For fixed \(B,p\), the admissible values of \(A\) lie in an interval of length \(p^3/(hBC)=O(P^{-1})\) if it has any hit, since \(A=O(P)\). Thus large \(P\) admits at most one such \(A\). For fixed \(A,p\) there are \(O(1)\) possible \(B\), because the analogous interval has length \(O(B/P^2)=O(1)\).

Suppose two rows \(A_1,A_2\) have multiple common columns. In a rectangle made from two such columns, opposite products of the \(c\) values agree. The equality of unordered prime pairs forces either the two rows individually or the two columns individually to have constant prime labels. The column possibility is excluded by uniqueness at fixed \(B,p\). Fixing one common column now shows that all common columns have the same prime in the first row. There are \(O(1)\) such columns by the fixed-\(A,p\) bound.

There are at most \(P^{r/5+o(1)}\) rows and \(P^{2r/5+o(1)}\) columns. Counting pairs of rows through common columns again bounds the number of edges by \(P^{2r/5+o(1)}\) for each \(h,C\). The total number of choices of \(C\) is \(P^{2r/5+o(1)}\), proving the second estimate.

## Using squares and seventh powers in the column

For the original cutoffs, let \(r\) now denote the actual logarithmic radical mass, with logarithms to base \(P\). The total height is \(5+o(1)\), and \(r\le5/7+o(1)\). Suppress these vanishing errors in the weight inequalities. They only cost \(P^{o(1)}\) in counts. Group values of \(r\) into intervals of width \(1/\log\log P\) before counting graphs. For \(r<43/64\) the preceding \(4r/5\) bound suffices.

For \(43/64\le r\le5/7\) put \(t=(9r-1)/34\), \(v=2t\). Write \(u_j\) for the radical mass in primes of exact exponent \(j\), so that \(\sum u_j=r\) and \(\sum j u_j\le5\). We first choose a fractional group of mass \(v\) that has ordinary height at most two, or uses only even exponents and has half-height at most two, or uses only exponent seven and has seventh-root height at most two.

Taking the lightest mass \(v\) gives ordinary height \(\max_{k\ge1}(kv-\sum_{j<k}(k-j)u_j)\), by filling the layers in increasing order. Indices \(k\le6\) give less than two. For \(k\ge8\), the expression is at most \(5-k(r-v)\le2\), since \(r-v=(8r+1)/17\ge3/8\). Thus ordinary selection works unless \(L_7=\sum_{j<7}(7-j)u_j<7v-2\). In this latter case use the elementary inequality
\[
j+2(7-j)_++\mathbf1_{2\mid j}+2\mathbf1_{j=7}\ge9\quad(j\ge1).
\]
It gives \(V+2u_7\ge9r-5-2L_7>9r-1-14v=3v\), where \(V\) is the even-layer mass. If \(u_7\ge v\) the seventh-power option works. Otherwise \(V\ge v\). All even layers together have height at most \(5-7(r-V)+L_7<3+7V-7(r-v)\). Taking fraction \(v/V\) of those layers gives height at most \(7v+\max(0,3-7(r-v))<4\). This proves the square option.

From the remaining mass \(r-v\), select a second group of mass \(t\) proportionally. Its height is at most \(t(5-v)/(r-v)<2\) throughout the displayed range, with a uniform positive margin. Round both group selections simultaneously. For each prime its allowed fractional allocations form a triangle (or a face when membership in the column group is restricted). Preserve both masses and both heights and take a vertex. At most four primes have nonintegral assignments, since otherwise more than four independent tangent directions on their respective minimal faces satisfy four linear constraints. Freeze those prime powers in \(h\). Each has radical mass \(o(1)\), even if its height is large. Removing them preserves both upper height bounds. The third group has radical mass at most \(r-3t+o(1)\), since before rounding it had exactly \(r-3t\) and every fractional prime was removed.

Freeze the third group and \(h\). The row factor has mass at most \(t\) and size at most \(P^{2-\eta}\) for some fixed \(\eta>0\). The column factor has mass at most \(2t\) and is \(w^m\) for a fixed \(m\in\{1,2,7\}\) with \(w\le P^{2+o(1)}\). For a column and prime, the row interval has length \(O(P^{-\eta})\); for a row and prime the possible integers \(w\) lie in an interval of length \(P^{o(1)}\), by the relative width \(O(P^{-2})\). Thus the rectangle count above applies with codegree \(P^{o(1)}\), giving at most \(P^{2t+o(1)}\) edges for each frozen choice. Restoring the third group and \(h\) gives at most \(P^{r-t+o(1)}\) pairs. At \(r=5/7\) the largest exponent is \((25r+1)/34=66/119\).

## A narrower window and a large fifth-power layer

If \(0<c-p^5\le p\), the bound for distinct bases improves to \(P^{3r/5+o(1)}\), hence to \(P^{3/7+o(1)}\) at the original radical cutoff. Subdivide the dyadic interval into a bounded number of intervals of ratio \(1.05\). Write \(c_i^{1/5}=p_i+u_i\), now with \(0<u_i\le1/(5p_i^3)\). In a product of four roots the linear terms are at most \(4(1.05)^3/5<1\) in total and the higher terms are \(o(1)\). In products of two or three roots the error tends to zero. The integer parts therefore recover the products of the corresponding prime bases.

Choose one hit per prime. Split its full prime powers greedily as in the first graph, stopping at radical mass \(2r/5\). There are at most \(U=P^{2r/5+o(1)}\) left vertices and \(V=P^{3r/5+o(1)}\) right vertices. A simple cycle of length \(2j\), for \(j=2,3,4\), gives equal alternating products of \(j\) edge labels. Recovery contradicts distinctness of their primes. Write \(E\) for the number of edges. Repeatedly remove vertices of degree below \(E/(4U)\) on the left or \(E/(4V)\) on the right. At most \(E/2\) edges are lost. If either threshold is below two, \(E\ll U+V\) already suffices. Otherwise extend each surviving left-to-right edge by three nonbacktracking steps. There are \(\gg E^4/(UV^2)\) such paths, all simple. Two different paths between the same ordered left endpoints would give a cycle of length at most eight, so there are at most \(U^2\) paths. Hence \(E\ll U+V+(U^3V^2)^{1/4}\), as required.

In the full \(p^3\) window there is a different saving when the primes whose exact exponent in \(c\) is divisible by five have radical product at least \(P^s\). The fifth-power-free core \(m\) then has radical at most \(P^{r-s+o(1)}\). The support count above supplies at most \(P^{r-s+o(1)}\) cores. Each admits at most one reduced hit in the dyad: if \(p_i/t_i\) both lie below \(m^{1/5}\), their difference is at most \(1/(5p_i t_i)\) for the smaller fraction. Distinctness would imply \(1\le t_{3-i}/(5p_i)\le2/5\), an impossibility. The same reduced fraction gives the same base. At \(r=5/7\), \(s>5/21\) therefore improves the full-window bound on this subfamily.

## Prescribing the gap or its fifth-power-free part

Write \(g=c-p^5>0\). Uniformly for any set \(\mathcal G\subseteq[1,8P^3]\), the number of hits with \(g\in\mathcal G\) is at most
\[
 |\mathcal G|P^{r/5+o(1)}.
\]
In particular a fixed gap gives at most \(P^{1/7+o(1)}\) pairs at Carella's radical cutoff. For the full interval \(g\le p^\theta\) this improves the four-product estimate for distinct bases when \(0\le\theta<2/7\).

For a real target \(P\le H\le P^{5-\eta}\), choose a divisor \(M\mid c\) with \(H\le M\le H P^{o(1)}\) and
\[
 \log\operatorname{rad}(M)\le
 (\log H/\log c)\log\operatorname{rad}(c)+o(\log P).
\]
In detail, assign each exact prime power \(q^e\parallel c\) a fraction \(x_q\in[0,1]\). Minimize \(\sum_q x_q\log q\) subject to \(\sum_q e x_q\log q=\log H\). The constant fraction \(\log H/\log c\) is feasible. A minimizing vertex has at most one fractional coordinate. Round its exponent \(e x_q\) up to an integer. The excess in each log bound is at most \(\log q=o(\log P)\), even if \(e\) is large. Thus for \(H=P^{\alpha+o(1)}\) the support count above leaves at most \(P^{r\alpha/5+o(1)}\) possible moduli.

Use \(H=P\) and fix \(M,g\). Since all prime factors of \(c\) are smaller than \(p\) for large \(P\), the congruence \(p^5\equiv-g\pmod M\) is among units. If \(g\) is not a unit there are no solutions. Each odd prime-power factor of \(M\), including powers of 5, contributes at most five roots by cyclicity of the unit group. At powers of 2 the fifth-power map is bijective. Hence there are at most \(5^{\omega(M)}=P^{o(1)}\) classes by the Chinese remainder theorem. Each contains at most two integers of \([P,2P]\). Summing proves the bound.

For gaps \(g=d w^5\) with a prescribed positive integer \(d\) there is a different estimate. If \(dw^5\le (2P)^\theta\), \(0\le\theta\le3\), put \(W=((2P)^\theta/d)^{1/5}\). When \(W\ge1\), the count is at most
\[
 (PW)^{r/5}P^{o(1)} .
\]
Indeed, take \(H=4PW\). Both \(p,w\) are units modulo every admissible \(M\), and \(p/w\bmod M\) is a fifth root of \(-d\). If two hits have the same root class, \(M\) divides \(p_1w_2-p_2w_1\). Its absolute value is less than \(M\). Hence the fractions coincide as rational numbers. Since \(w\le W<p\) and \(p\) is prime, they are reduced, so the hits coincide. Count the moduli and root classes as before. For fixed \(d\), \(\theta=1\) and \(r=5/7\) this gives exponent \(6/35\).

## Two hits at the same base

If \(c_1<c_2\) are both hits at one base, set \(g=\gcd(c_1,c_2)\). The primitive triple with height \(H=c_2/g\) and difference \((c_2-c_1)/g\) has radical
\[
 R'\le (P^{3+2r+o(1)})/g,\qquad H/R'\ge P^{2-2r-o(1)} .
\]
For \(r=5/7\), infinitely many such double hits would give \(R'\le H^{31/35+o(1)}\) on an unbounded sequence. Indeed \(g\le c_2-c_1\ll P^3\), so \(P^{2-o(1)}\le H\ll P^5\). This implication uses only that the two integers lie in the same short interval and have the specified radicals.

## Sharpness of the multiplicative uniqueness argument

There are actual seventh powers in \((P^5,(2P)^5]\) meeting Carella's two factor restrictions and forming a multiplicative Sidon set of size \(P^{10/21-o(1)}\). This demonstrates the limitation of the pair-product argument by itself. Closeness to a prime fifth power imposes more conditions than multiplicative uniqueness.

Set \(L=\log\log(P^5)\), \(k=\lceil L\rceil+2\), \(T=P^{5/(7k)}\). Choose primes in \([(1+1/(20k))T,(1+1/(5k))T]\), divided into \(k\) disjoint equal-size groups after discarding a remainder. Their group size \(q\gg T/(k^2\log T)\) follows from the ordinary prime number theorem with its classical zero-free-region error, since \(k=O(\log\log T)\). A word of length \(k\) selects one prime per group; take \(c\) to be the seventh power of their product. Every such integer exceeds \(P^5\) and is at most \(P^5\exp(7/5)<(2P)^5\). Its \(k\) distinct primes are each below \(y(P^5)=P^{5/(7L)}\) for all large \(P\), and \(k\le L+3\sqrt L\).

A nontrivial equality between two products of words involves four distinct words: equality with a common word cancels and a squared word can only equal itself at every coordinate. The number of ordered nontrivial collisions is at most \(2^k q^{2k}\), since the first pair determines at each coordinate the unordered pair of symbols for the second. Select words independently with probability \(t=(2^{k+1} q^k)^{-1/3}\). The expected number of words minus the number of nontrivial collisions is at least \(t q^k/2\). Delete one word for each surviving collision. The remaining actual integers have unique unordered pair products and number at least \(2^{-O(k)}q^{2k/3}=P^{10/21-o(1)}\). This argument is the direct deletion construction for two-separable codes applied to disjoint prime alphabets. [Blackburn, separable codes](https://arxiv.org/abs/1505.02597)
