# Constructing smaller arithmetic derivatives

Let \(a+b=c\) be primitive and positive, \(c>2\), \(R=\operatorname{rad}(abc)\), and \(Q=P^+(abc)\). Pastén assigns integers \(\psi_p\) to the primes dividing the triple and sets
\[
 D(n)=n\sum_{p\mid n}\frac{v_p(n)\psi_p}{p},\qquad
 W=aD(b)-bD(a).
\]
Write \(N(a,b,c)\) for the minimum of \(\max_p|\psi_p|\) subject to \(D(a)+D(b)=D(c)\) and \(W\ne0\). Exclude permutations of \((1,m,q)\) with \(q\) prime, as in Pastén's small derivatives conjecture. The following bounds are uniform:
\[
 N(a,b,c)\le c^{o(1)}
 \begin{cases}
 Q(1+c/R),&Q\le\sqrt c,\\
 \sqrt c,&Q>\sqrt c .
 \end{cases} \tag{1}
\]
In particular, **abc implies \(N(a,b,c)\le c^{1/2+o(1)}\)**. Even without assuming abc, the square-root bound holds as soon as a prime divisor exceeds \(\sqrt c\). Pastén's Theorem 4.5 and Corollary 4.6 give the conditional exponent \(3/4+o(1)\). In the opposite direction the known Wronskian inequality gives \(c\le R\,N(a,b,c)\log c/\log 2\). A square-root bound alone would therefore give an abc exponent of two. [Pastén, Theorems 3.3 and 4.5](https://arxiv.org/pdf/2106.16165) · [Laniewski–Müller, Sections 4 and 5](https://arxiv.org/html/2610.26490v1)

## A rational solution with controlled denominators

Put \(R_n=\operatorname{rad}(n)\), \(R_1=1\). These three denominators are pairwise coprime. Choose \(u\) of least absolute residue satisfying
\[
 uR_b\equiv-c/R_c\pmod{R_a},
\]
using \(u=0\) if \(a=1\). Define
\[
 \xi_a=u/R_a,\qquad \xi_b=\xi_a+c/R,\qquad \xi_c=\xi_a+b/R.
\]
Then \(n\xi_n\) are additive on the triple, \(\xi_b-\xi_a=c/R\), and \(R_n\xi_n\in\mathbb Z\) for each side. For \(b\) the last statement follows directly from the congruence. For \(c\) multiply it by \(R_c\) and use \(b\equiv c\pmod{R_a}\). The pairwise differences are at most \(c/R\), and \(|\xi_a|\le1/2\). Interchange \(a,b\) initially if necessary to put any unit coordinate first.

For an integer \(k\ge1\), replace \(k\xi_n\) by \(h_n=k\xi_n+j\) for a common integer \(j\); use \(j=0\) if \(a=1\). For every \(p\mid n\) there is a unique residue \(z_p\bmod p\) given by
\[
 z_p\,(R_n/p)\equiv R_n h_n\pmod p .
\]
It depends linearly on \(k\) and is independent of \(j\). Use least absolute representatives. The difference \(h_n-\sum_{p\mid n}z_p/p\) is an integer by the Chinese remainder theorem. Adding its product with one chosen prime \(U\mid n\) to \(z_U\) gives the exact sum \(h_n\), at cost at most \(U(|h_n|+\omega(n)/2)\) beyond the initial residue. A unit coordinate requires no variables.

Take \(L\) to be the least common multiple of all positive exponents \(v_p(abc)\) and put \(\psi_p=L z_p/v_p(n)\). Then \(D(n)=Ln h_n\) and \(W=Lkabc/R\ne0\). Uniformly \(L=c^{o(1)}\): the sum of the exponents is \(O(\log c)\); those up to \(\sqrt{\log c}\) have lcm bounded by the corresponding factorial, and the remaining \(O(\sqrt{\log c})\) exponents are each \(O(\log c)\).

## One large prime

If \(Q\le\sqrt c\), choose \(k=1,j=0\). Any correcting prime is at most \(Q\), and all slopes have size at most \(1+c/R\). This proves the first line of (1).

Suppose next that \(q\) is the unique prime exceeding \(\sqrt c\). Let \(K=\lceil q/\sqrt c\rceil\). Apply the pigeonhole principle to the \(K+1\) points \(i z_q(1)/q\bmod1\), \(0\le i\le K\), in \(K\) equal intervals. Some \(1\le k\le K\) gives \(|z_q(k)|\le q/K\le\sqrt c\). All other residues already have this bound.

If the coordinate containing \(q\) has any other prime, select a correcting prime distinct from \(q\) on each nonunit side. Choose \(j\) to center \(k\xi_a+j\) in \([-1/2,1/2]\), which also respects the unit case. All \(|h_n|\le 1+k c/R\). If the coordinate containing \(q\) has no other prime, it equals \(q\). The excluded cases ensure that every coordinate exceeds one. Choose the integer \(j\) so that on this coordinate \(h_q=z_q(k)/q\); the residue congruence makes this possible. This coordinate now needs no correction, and again \(|h_n|\le1+k c/R\) throughout. Every correcting prime \(U\) satisfies \(U\le\sqrt c\) and \(qU\le R\). Hence
\[
 Ukc/R\le 2Uq\sqrt c/R\le2\sqrt c .
\]
All coefficients after the lifts are at most \(c^{1/2+o(1)}\).

If two or more primes exceed \(\sqrt c\), choose two of them on distinct coordinates. They occur to exponent one. In the single additivity equation they have signed integer coefficients \(A_p=\pm n/p\), \(A_q=\pm m/q\). Set \(\psi_p=A_q,\ \psi_q=-A_p\) and all others zero. Both values have magnitude \(\le\sqrt c\). Two nonzero coordinate derivatives and one zero derivative preclude proportionality of \((D(a),D(b),D(c))\) to \((a,b,c)\). Hence \(W\ne0\). This completes (1).

If only the weak abc bound \(R\ge c^{1/M-o(1)}\) is assumed, for \(1<M<2\), (1) gives the exponent \(3/2-1/M+o(1)\) for all the permitted triples. When \(a,b,c>1\), an unconditional refinement is
\[
 N(a,b,c)\le c^{o(1)}(\sqrt c+c/\sqrt R).
\]
Only the all-small-prime case requires a change. Choose a smallest prime on each side and denote the largest of the three chosen primes by \(U_0\). Choose the integer shift to center that coordinate's slope in \([-1/2,1/2]\). Its correction then costs at most \(O((1+\omega(abc))\sqrt c)\). For each other correcting prime \(U\), \(U^2\le U U_0\le R\) by coprimality, so its contribution from the difference of slopes is at most \(Uc/R\le c/\sqrt R\). This gives exponent \(1-1/(2M)+o(1)\) on nonunit triples under the same weak abc hypothesis.

## A positive exponent really is necessary for the ordinary norm

In fact \(\limsup_{c\to\infty} N(a,b,c)/c^{1/4}=\infty\) over triples with all entries greater than one. The companion proof uses prime outputs \(p^2+4^m q^2\), lets \(m\) be fixed at each application of Green–Sawhney, and proves a uniform upper bound for small-norm pairs by sieving on the lines forced by additivity. Thus any exponent in Pastén's conjecture must strictly exceed \(1/4\). [Proof of the endpoint obstruction](quarter-exponent-for-arithmetic-derivatives.md)

For infinitely many primitive triples with all three coordinates greater than one,
\[
 N(a,b,c)\gg \frac{c^{1/4}}{(\log c)^{3/2}}.
\]
Indeed, take \(a=p^2,\ b=4q^2,\ c=r=p^2+4q^2\) with \(p,q,r\) prime and \(X\le p,q\le 2X\). Green and Sawhney's theorem, with a fixed nonnegative smooth weight supported inside this box after rescaling, gives \(\gg X^2/(\log X)^3\) such pairs as \(X\) grows. Here \(p,q\) are odd and distinct since the diagonal gives \(5p^2\). [Green–Sawhney, Theorem 1.1 and the prime-only formulation in §4](https://arxiv.org/abs/2410.04189)

Write \(u=\psi_p,\ v=\psi_q,\ z=\psi_2,\ w=\psi_r\). The additive constraint is
\[
 2pu+8qv+4q^2 z=w.
\]
If the norm is at most \(T=o(X)\), then \(z=0\). Nondegeneracy implies \((u,v)\ne(0,0)\) and \(|pu+4qv|\le T/2\). Both entries are nonzero, of opposite sign and comparable in absolute value. Even among **all integer** pairs \(p,q\) in the box, at most \(O(XT^2)\) can satisfy this restriction. For \(|u|=j\le T\) there are \(O(j)\) choices for \(v\). For each \(q\) the admissible interval for \(p\) has length at most \(T/j\), hence at most \(1+T/j\) integers. Sum over \(j\). Take \(T=\kappa\sqrt X/(\log X)^{3/2}\) with a sufficiently small fixed \(\kappa>0\). A positive fraction of the prime triples remains. For each \(\eta<1/4\) the fraction with \(N\le c^\eta\) tends to zero.

Conversely \(N\ll c^{1/4}\) for **every** prime triple in this box. Dirichlet approximation gives \(1\le v\le\lceil\sqrt X\rceil\) and an integer \(u\) with \(|4qv/p+u|\ll1/\sqrt X\). Then \(u,v,w=2pu+8qv\) are all \(O(\sqrt X)\) and \(z=0\). A zero Wronskian would require \(qu=pv\), impossible since \(q\nmid v\) for sufficiently large \(X\). Thus the exponent \(1/4\) is sharp within this family. Its radical \(2pqr\) already exceeds its height \(r\).

### A separate obstruction with a unit coordinate

For every \(\eta<0.2368\) the bound \(N(a,b,c)<c^\eta\) fails on infinitely many **nonexcluded** triples. Fix \(0<\gamma<0.4736\). For every sufficiently large \(k\), the theorem of Banks and Shparlinski on progressions to powers of a fixed prime gives a prime \(p\equiv1\bmod 3^k\) with \(p\le (3^k)^{1/\gamma}\). In the primitive triple
\[
 1+(p^2-1)=p^2
\]
both nonunit terms are composite. Every integer prime assignment has \(3^{k-1}\mid D(p^2-1)\), since in each term of the derivative the division by one prime removes at most one factor of 3. Additivity and nondegeneracy imply \(0\ne 2p\psi_p=D(p^2-1)\). As \(3\nmid 2p\), this gives
\[
 N(1,p^2-1,p^2)\ge 3^{k-1}\ge \tfrac13 (p^2)^{\gamma/2}.
\]
The primes tend to infinity and \(\gamma\) may be taken arbitrarily close to 0.4736. This disproves the demand for *every* positive exponent in the ordinary prime-value norm. Pastén's original small derivatives conjecture asks for *some* exponent below one. As a simpler input, Chang's Corollary 11 alone yields the threshold \(5/24\). [Banks–Shparlinski, published Theorem 3.6](https://doi.org/10.1007/s11854-019-0060-4) · [Shparlinski's statement of the prime-power range, slide 4](https://nutmic2024.usz.edu.pl/wp-content/uploads/2024/07/NuTMiC-2024-slides-Shparlinski.pdf) · [Chang, Corollary 11](https://arxiv.org/pdf/1201.0299)

## The loss from passing to unweighted prime values

For all triples, including the excluded ones with \(c>2\), define \(N_{\rm rel}\) as the same minimum with norm \(\max_{p\mid abc}|\psi_p|/p\). Taking \(k=1,j=0\) in the first construction gives
\[
 1+N_{\rm rel}=c^{o(1)}\max(1,c/R)
\]
in the sense of upper and lower multiplicative factors \(c^{\pm o(1)}\). For the lower bound, \(R W/(abc)\) is a nonzero integer for any admissible derivative. Indeed the three equal forms \(W= aD(b)-bD(a)=aD(c)-cD(a)=cD(b)-bD(c)\) show that \(W\) is divisible by each of \(a/R_a,b/R_b,c/R_c\); those integers are pairwise coprime. On the other hand \(|W|/(ab)\le N_{\rm rel}\sum_{p\mid ab}v_p(ab)\ll N_{\rm rel}\log c\). Consequently subpower growth of the relative norm for every triple is equivalent to abc. The explicit construction uses the radical in its slopes and leaves the size of \(c/R\) open.

The [exact integer and rational check](check_small_arithmetic_derivatives.py) tests all 13,698 unordered positive primitive triples with \(2<c\le300\) and nine larger examples. It verifies additivity and the predicted nonzero Wronskian. The excluded triple \(1+256=257\) illustrates the size issue: additivity forces \(\psi_{257}=1024\psi_2\).
