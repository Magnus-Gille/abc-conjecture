# A uniform count over all heights for smooth fifth-power windows

Let \(S\) be any set of \(s\) rational primes. There are at most \(C^{1+s}\) pairs of positive integers \((p,c)\), over all heights, with

\[
 p^5<c\le p^5+p^3,\qquad \gcd(c,p)=1,\qquad
 \{q:q\mid c\}\subseteq S .
\]

Here \(C\) is absolute, including independence from the sizes of the primes in \(S\). The base \(p\) may be composite. This shows that any infinite family of Carella's prime windows must introduce infinitely many different primes into the smooth integers. It bounds the total number of windows for each support without giving an explicit cutoff on the height of the last one.

The base \(p=1\) contributes at most the single integer \(c=2\). Henceforth take \(p\ge2\). Write \(c=m a^5\) with fifth-power-free \(m\). The exponents in \(m\) belong to \(\{0,1,2,3,4\}\), so there are at most \(5^s\) choices. The case \(m=1\) cannot hit, since the next integer fifth power is too far away. Put \(\alpha=m^{1/5}\). Each hit gives a primitive pair satisfying

\[
 a<p,\qquad 0<\varepsilon=\alpha a-p\le1/(5p).
\]

For two distinct pairs on the same core, ordered by \(p_1<p_2\), their nonzero integer determinant has absolute value \(|p_2\varepsilon_1-p_1\varepsilon_2|/\alpha\le p_2/(5\alpha p_1)\). The numerator of the fraction before absolute values has two nonnegative terms, each at most \(p_2/(5p_1)\). Equal \(p\) fixes \(a\) because the admissible interval for \(\alpha a\) has length less than one. Thus \(p_2\ge 5\alpha p_1\). There are \(O(1)\) hits per core through \(p\le\max(m,256)\).

For larger \(p\) we have \(a>p/\alpha>p^{4/5}\). The case \(s=0\) is empty. Put

\[
 k_q=\left\lfloor\frac{4s\,v_q(a)\log q}{\log p}\right\rfloor .
\]

Then \(\sum k_q\le4s\), and \(\sum k_q/(4s)>4/5-1/4>1/2\). There are at most \(\binom{5s}{s}\le2^{5s}\) such patterns. For each pattern apply the quantitative Subspace Theorem in dimension two over \(\mathbb Q\), in the unnormalized formulation of Evertse. At infinity use \(X-\alpha Y,Y\), with exponents \((-1,1)\), and at each \(q\in S\) use \(X,Y\) with exponents \((0,-k_q/(4s))\). Evaluate at \((p,a)\) of height \(p\). All inequalities hold with constants one. The exponent sum is at most \(-1/2\); the sum of local maximum exponents is one. The determinants have absolute value one at their places. There are only three distinct forms, the coefficient field degrees are at most five, and their heights are at most \(\alpha\). The large-solution threshold in Theorem 2.1 is satisfied for \(p>\max(m,256)\). Thus an absolute number of lines contains the solutions for each pattern. A line contains at most one primitive pair in the positive quadrant. Multiplying the bounds proves the claim. [Evertse, Theorem 2.1 and conditions (2.4)](https://arxiv.org/pdf/1008.2268) · [Evertse and Ferretti, Theorem 3.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf)

A separate consequence of the determinant bound concerns moving cores. Write \(B=Q/P\ge1\). Among all hits in \([P,Q]\), the number belonging to cores that occur at least twice there is \(O(B^5)\), uniformly without smoothness assumptions. Indeed, a core occurring at least \(j\ge2\) times satisfies \(m\le B^{5/(j-1)}/5^5\), and \(j=O(1+\log B)\). The total is bounded by twice the number of cores occurring at least twice, plus the sum of the corresponding counts for \(j\ge3\), which is \(O(B^5+B^{5/2}(1+\log B))\). In a single dyadic interval every core occurs at most once.
