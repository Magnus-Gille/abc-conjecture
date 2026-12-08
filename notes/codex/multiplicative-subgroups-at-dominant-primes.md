# Residue subgroup orders in the three-prime height estimate

Let \(a+b=c\) be positive and primitive, \(h=\log c\), \(R=\operatorname{rad}(abc)\), and \(U=\log R\). For \(p\ge5\) dividing a coordinate \(x\), define
\[
H_p=\big|\langle-1,\ q:q\mid abc/x\rangle\big|\quad\text{in }\mathbb F_p^\times,
\qquad
\delta_p=(p-1)/H_p .
\]
The quotient is taken after removing the entire coordinate \(x\), so every generator is a \(p\)-adic unit. The sign \(-1\) and the supports of the two opposite terms are essential. Equivalently \(\delta_p\) is the number of multiplicative characters modulo \(p\) that are trivial on every indicated generator. In particular, the quadratic character contributes exactly when \(p\equiv1\bmod4\) and every opposite support prime is a quadratic residue mod \(p\).

## Unconditional order-sensitive height bound

For every \(\varepsilon>0\),
\[
h\ll_\varepsilon R^\varepsilon
\min_{x\in\{a,b,c\}}\max\bigl(\{1\}\cup\{H_p:p\ge5,\ p\mid x\}\bigr).
\tag{1}
\]
It is uniform in the support sizes and in all valuations. In a sequence with
\[
h\ge R^{1/3-\eta},\qquad 0<\eta<1/12,
\]
there is one prime \(p_i>R^{1/4}\) on each coordinate, each carrying depth \((1-o(1))h\). They are the only three primes exceeding this cutoff. If \(T=R/(p_1p_2p_3)\), then
\[
h\le R^{o(1)}\min_i H_{p_i},\qquad
3\log h\le \log R-\log T-\sum_i\log\delta_{p_i}+o(\log R).
\tag{2}
\]
Thus a fixed-power gain in \(\prod_i\delta_{p_i}\) gives a fixed-power gain in the aggregate bound, with additional gain from \(T\). The existence of such an index product is a separate requirement.

### Proof

Fix \(p\ge5\) on side \(x\). Let \(\xi\) be the signed ratio of the other two sides with \(v_p(\xi-1)=v_p(x)\). Then \(v_p(\xi^2-1)=v_p(x)\). The positive primes in the support of \(\xi^2\) are multiplicatively independent and, together with \(-1\), have independent square classes in \(\mathbb Q^\times/\mathbb Q^{\times2}\). Consequently the Kummer full-degree hypothesis in Stewart's Lemma 3.1 is satisfied over \(\mathbb Q\), and its \(\delta\) is exactly \(\delta_p\). If \(r\) is this rank, \(B\) bounds the absolute exponents in \(\xi^2\), and \(W=\prod_{q\mid abc/x}\log q\), the lemma gives
\[
v_p(x)\ll C^r(r+1)^{1/2}\log(2r)
 \,W\,
 \max\!\left\{\frac p{p-1}H_p\left(\frac r{\log p}\right)^r,\,
                 e^r\log p\right\}
 \max\{\log B,\,5.4r(r+1)\},
\tag{3}
\]
for an absolute \(C\). The ratio \(\xi^2\) is distinct from 1 except in the bounded triple \(1+1=2\). The equality of valuations uses \(p\ne2\). [Stewart, Lemma 3.1 and its Kummer degree hypothesis](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf)

Uniformly \(r=O(U/\log U)\), from the factorial lower bound on the product of \(r\) distinct primes. Also \(C^rW=R^{o(1)}\), since for each fixed \(\epsilon>0\) the contribution \(\max(1,C\log q)\) is at most \(q^\epsilon\) outside a fixed finite set. The elementary exponent estimate \(B\le 2h/\log 2\), enlarged to at least 2, and the known effective bound \(\log h=O(U)\) control the last maximum. If \(\log p\ge U/\log U\), then \((r/\log p)^r=R^{o(1)}\) and \(e^r\log p=R^{o(1)}\). Thus \(v_p(x)\log p\le H_pR^{o(1)}\). For \(\log p<U/\log U\), Pastén's local logarithm estimate, which has a factor \(p/\log p\) in place of the subgroup term, gives \(v_p(x)\log p=R^{o(1)}\) uniformly, including \(p=2,3\). His archimedean estimate for the ratios \(b/c\) and \(a/c\) gives \(h-\log a,h-\log b=O(R^{o(1)})\). There are at most \(O(U)\) primes to sum over on any side, so (1) follows, including when a coordinate is 1. [Pastén, Theorem 2.1](https://arxiv.org/html/2312.03566#S2.SS1), [Stewart–Yu, Theorem 1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf)

For (2), Pastén's same local estimate shows that all primes \(p\le R^{1/4}\) contribute at most \(R^{1/4+o(1)}=o(h)\) in total. Since each coordinate has log size \(h-o(h)\), each needs a larger prime. Four such primes would have product exceeding \(R\). The three primes therefore each have depth \((1-o(1))h\). Multiplying their instances of (3) gives (2) since \(H_{p_i}=(p_i-1)/\delta_{p_i}\) and \(\prod_i p_i=R/T\).

## Padding and changes of generators

If a fresh rational prime \(s\) has odd image order \(m_s\) in the cyclic quotient \(\mathbb F_p^\times/\langle-1,q:q\mid abc/x\rangle\), adjoining the dummy \(s^{m_s}\) preserves the subgroup order in (3). It also preserves the Kummer condition, since that dummy contributes the fresh square class of \(s\). Its height is \(m_s\log s\), paid multiplicatively in (3). An even dummy exponent would violate the full-degree hypothesis and Stewart's definition would set \(\delta=1\).

One spare prime also handles an even quotient. Take \(k+1\) fresh primes \(s_0,s_1,\ldots,s_k\) and choose \(s_0\) with largest image order in the 2-primary quotient among them. The image of \(s_0\) generates their 2-primary image because the quotient is cyclic. Choose \(0\le a_j<\delta_{(2)}\), where \(\delta_{(2)}\) is the 2-part of \(\delta_p\), so \(s_js_0^{-a_j}\) has trivial 2-primary image. If \(d_j\) is the odd order of the resulting quotient image, then
\[
\beta_j=(s_js_0^{-a_j})^{d_j}
\]
has residue in the original subgroup. Each \(\beta_j\) has unique fresh \(\mathbb Q\)-square-class coordinate \(s_j\) with odd exponent \(d_j\), and \(h(\beta_j)=d_j\max(\log s_j,a_j\log s_0)\le\delta_p\max(\log s_j,\log s_0)\). This padding preserves \(\delta_p\) but gives the height cost explicitly. The unpadded bound avoids that cost.

There is a determinant obstruction to manufacturing a larger subgroup index by a full-rank change of rational generators on the original support. Write \(H\) for the original residue subgroup, and suppose \(H'\subseteq H\) contains \(-1\). If all new generators \(\alpha_j=\prod_{i=1}^r q_i^{M_{ij}}\) lie in \(H'\) after reduction, the full-rank integer matrix \(M\) has columns in the kernel of the map \(\mathbb Z^r\to H/H'\). The map is surjective, so \(|\det M|\ge[H:H']\). By Hadamard with the row weights \(\log q_i\),
\[
[H:H']\prod_i\log q_i
 \le |\det M|\prod_i\log q_i
 \le 2^r\prod_j h(\alpha_j).
\]
The last bound holds since the weighted \(\ell^1\)-norm in each rational generator is at most twice its height. The factor \([H:H']\) won in the first arm of (3) is therefore paid back in the product of heights, up to \(2^r=R^{o(1)}\). The statement concerns full rank over the same support. A genuinely lower-rank rational representation of the signed ratio may be used when present, with its own actual heights and residue subgroup.

## Compatibility obstructions

**Exact local depths with full residue subgroups.** Fix any distinct odd primes \(p,q,r\ge5\) and any positive integers \(i,j,k\). Choose \(u\) by CRT to be \(1\bmod p\) and a primitive root mod each of \(q,r\). Set \(A=p^iu\). Choose \(v\) to be a primitive root mod \(p\), \(1\bmod qu\), and \(q^{-j}(r^k-A)\bmod r^{k+1}\). Put \(B=q^jv\), \(C=A+B\). These are positive and pairwise coprime, with \(v_p(A)=i,\ v_q(B)=j,\ v_r(C)=k\). The opposite support at \(p\) generates a group containing \(v\bmod p\), and the opposite supports at \(q,r\) generate groups containing \(u\bmod q,r\). Thus all three index values are exactly 1. Choosing least positive CRT solutions and \(i=\lceil J/\log p\rceil,\ j=\lceil J/\log q\rceil,\ k=\lceil J/\log r\rceil\) gives \(\log C\le2J+O(\log(pqr))\). All three prescribed depths are at least \((1/2-o(1))\log C\) if \(J/\log(pqr)\to\infty\). The construction does not constrain the residual radical to be small.

One exact example is \((A,B,C)=(6705993,118214482109375,118214488815368)\), with \(p,q,r=7,5,11\), \(i,j,k=6,7,5\), \(u=57\), and \(v=1513145371\). The indicated prime powers are the largest prime-power contributions on their respective coordinates. The factors are
\[
A=3\cdot7^6\cdot19,\quad B=5^7\cdot31\cdot113\cdot461\cdot937,\quad
C=2^3\cdot11^5\cdot139\cdot233\cdot2833 .
\]

**Full logarithmic depth dominance and a constant tail with small indices.** Take distinct comparable odd primes \(p,q,r\in[X,2X]\) in arithmetic progression, \(p+r=2q\). Then \((p,r,2q)\) is an actual primitive triple, \(R=2pqr\), \(T=2\), and all three prime depths constitute \(1-o(1)\) of the respective log heights. The number of these progressions is \(\gg X^2/(\log X)^3\), by the classical three-prime progression asymptotic on the convex region \(X\le p<q<r\le2X\). The local factors are positive. See [Green–Tao, Example 8 and the complexity-one case](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p08-p.pdf).

At each location, the local group contains the residue of one of the other primes. If \(\delta_\ell>D\) at any of the three locations \(\ell\), the order of that other prime mod \(\ell\) is at most \((\ell-1)/D\). The number of such residue classes is bounded by \(\sum_{d\mid\ell-1,\ d\ge D}(\ell-1)/d\), because the corresponding elements belong to subgroups of those orders. For any two specified locations in the progression, the third prime is determined. The possible other primes run through a length-\(X\) interval, so there are \(O(1)\) integers per residue. Summing the bound over \(\ell\in[X,2X]\), and even ignoring the primality of \(\ell\), gives
\[
O\!\left(X\sum_{D\le d\le2X}\frac1d\bigl(X/d+1\bigr)\right)
=O(X^2/D+X\log X).
\]
For \(D=(\log X)^4\), this is negligible compared with the count of actual prime progressions. Thus almost all those progressions have all three \(\delta_\ell\le(\log X)^4\). This excludes a fixed-power index conclusion from the additive identity, balanced dominant prime sizes, \(1-o(1)\) *relative* depth dominance, and small tail alone. Their absolute exponents are one. A gain confined to the sequences in (2) would have to use the growth of the absolute exponents in addition to those conditions.



## A smaller group after gathering the low valuations

The same principle can improve the error factor and reduce the input subgroup simultaneously. Let \(P=P^+(abc)\) and
\[
Z=\log\log(3P),\qquad \Theta=\sqrt{UZ},\qquad M=\exp(\Theta).
\]
For each omitted side \(x\), write the signed ratio of the two opposite sides as \(\xi=\pm\prod_q q^{b_q}\). Put \(I_x=\{q:|b_q|>M\}\). If the complementary part is nonempty, let \(d_x=\gcd_{q\notin I_x}|b_q|\) on that support and put \(g_x=\prod_{q\notin I_x}q^{b_q/d_x}\). Omit \(g_x\) when the complementary support is empty. Define, for \(p\ge5\) on side \(x\),
\[
K_p=\big|\langle-1,\ g_x,\ q:q\in I_x\rangle\big|\quad\text{in }\mathbb F_p^\times .
\]
These generators are all rational and \(K_p\le H_p\). Uniformly for an absolute \(C\),
\[
 h\ll \exp(C\Theta)\,\min_{x\in\{a,b,c\}}
          \max\bigl(\{1\}\cup\{K_p:p\ge5,\ p\mid x\}\bigr).
\tag{4}
\]
On the three-prime sequences from (2), one likewise has
\[
 h\le \exp(O(\Theta))\min_i K_{p_i},\qquad
 3\log h\le \log R-\log T-
   \sum_i\log\!\left(\frac{p_i-1}{K_{p_i}}\right)+O(\Theta).
\tag{5}
\]

For the proof, the valuation-product bound gives \(|I_x|=O(U/\log M)=O(U/\Theta)\). The extra generator's height is at most \(MU/d_x\). All the high primes have heights \(\le\log P\), so the height product and any fixed constant to the rank power are at most \(\exp(O(\Theta))\). The factor \(\log B\) in (3) and the polynomial rank factors also have logarithm \(O(\log(2U))=O(\Theta)\). The primitive low exponent vector \(b_q/d_x\) has some odd entry, so \(g_x\) contributes a square class independent of \(-1\) and the high primes, by disjoint supports. The identity \(\xi^2=g_x^{2d_x}\prod_{q\in I_x}q^{2b_q}\) therefore lets one apply Stewart's exact Kummer factor to this list. For \(\log p\ge\Theta\), the rank divided by \(\log p\) is \(O(U/\Theta^2)=O(1/Z)\), and both the first arm's multiplier apart from \(K_p\) and the second arm cost at most \(\exp(O(\Theta))\). For the remaining primes \(p<\exp(\Theta)\), Pastén's nonarchimedean estimate on the same grouped list costs \(\exp(O(\Theta))\) uniformly, including 2 and 3. The archimedean estimate on the corresponding list has the same bound. Summing on each coordinate proves (4). In (5), the dominant primes satisfy \(\log p_i>\tfrac14 U>\Theta\) eventually, and each valuation depth is \((1-o(1))h\). [Pastén, Theorems 2.1 and 2.5](https://arxiv.org/html/2312.03566#S2.SS1), [Stewart, Lemma 3.1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf).

Equation (4) is an order-sensitive version of Pastén's smallest-largest-prime estimate. The prime progression obstruction above concerns \(H_p\) and does not extend to this grouped order \(K_p\). In that example all exponents are one and the quotient is a single low generator with residue \(1\) or \(-1\), so \(K_p=2\). No result here forces \(\prod_i((p_i-1)/K_{p_i})\) to be a fixed power of the least dominant prime on the high-valuation sequences in (5).

