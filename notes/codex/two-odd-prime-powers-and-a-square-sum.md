# A four-prime square-sum restriction

Let \(q,r\) be distinct odd rational primes, let \(W>1\) be an integer, and let \(I,J,K,u\) be positive integers with
\[
q^{2J}+r^{2K}=2^u W^I.
\]
Then \(u=1\). Either \(I\) is a power of two, including \(1\), or the two square roots and the right-hand power are, up to exchanging the roots,
\[
9^2+13^2=2\cdot5^3,\qquad 3^2+79^2=2\cdot5^5.
\]

## Gaussian factorization

Write \(X=q^J\), \(Y=r^K\), and write \(\mathrm i\) for the imaginary unit. Odd squares sum to 2 modulo 8, so \(u=1\) and \(W\) is odd. An inert Gaussian prime dividing \(X+\mathrm iY\) would divide both coordinates, so every prime divisor of \(W\) splits. The Gaussian gcd of \(X+\mathrm iY\) and \(X-\mathrm iY\) has support only at \(1+\mathrm i\). Both have exactly one factor there, since their norm has 2-adic valuation one. Unique factorization therefore gives
\[
X+\mathrm iY=\varepsilon(1+\mathrm i)\pi^I,\qquad N(\pi)=W,
\]
with a Gaussian unit \(\varepsilon\). Multiplication by the unit can change signs or exchange the coordinates. In the proof, absolute values of coordinate pairs are taken without order.

For any odd \(m\mid I\), set \(\gamma=\pi^{I/m}=A+\mathrm iB\), \(s=A-B\), \(t=A+B\), and \(\alpha=(s+\mathrm it)/\sqrt 2\). Here \(A,B\) are coprime and of opposite parity, since \(N(\gamma)=W^{I/m}\) and for each rational prime dividing \(W\) at most one prime in its Gaussian conjugate pair divides \(\gamma\). Thus \(s,t\) are nonzero coprime odd integers and \(\gcd(st,W)=1\). For example, a prime \(p\mid W,A-B\) would imply \(0\equiv N(\gamma)\equiv 2B^2\pmod p\), contradicting coprimality. We have \(\alpha=\zeta_8\gamma\), an algebraic integer. The pairs \((\alpha,\bar\alpha)\) and \((\alpha,-\bar\alpha)\) are both Lehmer pairs. Their squared traces are \(2s^2\) and \(-2t^2\), respectively, and their products are \(W^{I/m}\) and \(-W^{I/m}\). The ratios are non-torsion since their valuations at the two split primes above any prime dividing \(W\) are nonzero.

For odd \(m\), put
\[
U_m=\frac{\alpha^m-\bar\alpha^m}{\alpha-\bar\alpha},\qquad
V_m=\frac{\alpha^m+\bar\alpha^m}{\alpha+\bar\alpha}.
\]
These are the \(m\)-th Lehmer terms for those two pairs. Since \(\alpha^m=\zeta_8^{m-1}\varepsilon^{-1}(X+\mathrm iY)/\sqrt 2\) and \(\zeta_8^{m-1}\) is a Gaussian unit, \(\{|tU_m|,|sV_m|\}=\{X,Y\}\).

If \(m>30\), Theorem 1.4 of Bilu, Hanrot and Voutier supplies a primitive prime divisor for each term. A primitive prime divisor cannot divide \((\alpha^2-\bar\alpha^2)^2=-4s^2t^2\). Since each product \(tU_m,sV_m\) has just one prime divisor, this forces \(|t|=|s|=1\), contradicting \(N(\gamma)=W^{I/m}>1\). In particular each odd prime divisor \(\ell\) of \(I\) lies in \(\{3,5,7,11,13,17,19,23,29\}\). [Bilu–Hanrot–Voutier, §1 and Theorem 1.4](https://oskar-bordeaux.fr/handle/20.500.12278/166397) · [Author's copy](https://www.researchgate.net/profile/Paul_Voutier/publication/2397582_Existence_of_Primitive_Divisors_of_Lucas_and_Lehmer_Numbers/links/559999c308ae99aa62cc6983/Existence-of-Primitive-Divisors-of-Lucas-and-Lehmer-Numbers.pdf)

## Exact finite check

Fix such an odd prime \(\ell\mid I\) and use \(m=\ell\) in the notation above. For \(D=2^{(\ell-1)/2}\), binomial expansion gives
\[
D U_\ell=\sum_{j=0}^{(\ell-1)/2}(-1)^j
\binom{\ell}{2j+1}s^{\ell-2j-1}t^{2j}.
\]
If \(|t|>1\), then \(U_\ell\) is a unit or a signed power of the unique odd prime dividing \(t\). If that prime divides \(U_\ell\), it must be \(\ell\) by reduction modulo the prime. Its valuation in \(U_\ell\) is exactly one. The initial summand has valuation one and all the other summands are multiples of \(t^2\). This shows \(|U_\ell|\le\ell\) if \(|t|>1\). Exchanging \(s,t\) amounts to taking \(\mathrm i\bar\alpha\) and exchanges the magnitudes of \(U_\ell,V_\ell\). Thus \(|V_\ell|\le\ell\) if \(|s|>1\).

But \(\alpha^\ell=(sV_\ell+\mathrm itU_\ell)/\sqrt 2\), so
\[
\max(|U_\ell|,|V_\ell|)\ge |\alpha|^{\ell-1}
=W^{(I/\ell)(\ell-1)/2}\ge 5^{(\ell-1)/2}>\ell.
\]
One of \(s,t\) is therefore a unit. By exchanging coordinates and changing signs, take \(s=1,t=w\) with \(w\ge3\) odd. This exchanges or changes signs of the output coordinates only. Now \(U_\ell\in\{\pm1,\pm\ell\}\) and the expansion gives \(D U_\ell\equiv\ell\pmod{w^2}\). The difference is nonzero, since \(D\) is even and \(\ell\) odd. Thus
\[
w^2\le \ell(D+1),\qquad W^{I/\ell}=\frac{1+w^2}{2}.
\]
The companion Python verifier checks all 561 pairs \((\ell,w)\) in these ranges. It computes \((1+\mathrm iw)^\ell\) using exact Gaussian multiplication and tests whether the imaginary coordinate divided by \(wD\) is \(\pm1\) or \(\pm\ell\). Its only candidates are \((\ell,w)=(3,3),(5,3)\). Dividing the real and imaginary coordinates by \(D\) gives the two identities in the theorem. In both cases \((1+w^2)/2=5\), so \(W=5\) and \(I=\ell\). Run `python3 -B notes/codex/check_two_odd_prime_powers.py`.

Zhu, Le and Togbé already list both numerical identities in the case of a power of 3 on one side. Their theorem treats one arbitrary square and one square of a prime power, and gives parameterized cases elsewhere. The restriction above uses the prime-power hypothesis on both sides. [Zhu–Le–Togbé, Theorem 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/97676C90A1609ED06136DAAA23F517F6/S000497271200010Xa.pdf/on_the_exponential_diophantine_equation_x2p2m2yn.pdf)

## Both remaining prime bases have large order and size

For the rest of the note suppose \(W=p\) is a prime. For \(I=2^a\), the two odd primes \(q,r\) separately satisfy
\[
4I\mid \ell-\left(\frac{-1}{\ell}\right)\qquad(\ell=q,r).
\]
Indeed, write \(\pi^I=A'+\mathrm iB'\), so \(X,Y\) are \(|A'\pm B'|\). Modulo any Gaussian prime above \(\ell\mid XY\), one has \((\pi/\bar\pi)^I=\pm\mathrm i\). Since \(I\) is a power of two, the order is exactly \(4I\). At split \(\ell\) the residue is in \(\mathbf F_\ell^\times\). At inert \(\ell\) it is a norm-one element in \(\mathbf F_{\ell^2}^\times\), since Frobenius conjugates it to its inverse.

In fact each \(\ell=q,r\) satisfies
\[
\ell\ge I\exp\left(\left(\frac{1}{51.9}-o(1)\right)\frac{\log I}{\log\log I}\right),
\]
uniformly in \(p\) as \(I\to\infty\). To see this, \((\pi,\bar\pi)\) is a Lucas pair, with nonzero coprime trace and norm. Its quotient generates \(\mathbf Q(\mathrm i)\). Also
\[
\Phi_{4I}(\pi,\bar\pi)=\pi^{2I}+\bar\pi^{2I}=\pm2XY.
\]
Stewart's Lemma 4.1 with \(\varphi(4I)=2I\), \(2^{\omega(4I)}=2\), and \(\log|\pi|=\tfrac12\log p\) gives \(\log(XY)\ge (I-O(\log I))\log p\). Each coordinate separately satisfies \(\log X,\log Y\le (I/2)\log p+\tfrac12\log 2\), giving \(\log X,\log Y\ge (I/2-O(\log I))\log p\).

For a Gaussian prime \(\mathfrak l\mid\ell\) at \(\ell=q\) or \(r\), \(\ell\) is unramified and does not divide \(\pi\bar\pi=p\). Each coordinate valuation is at most \(v_{\mathfrak l}((\pi/\bar\pi)^{4I}-1)\) by the cyclotomic factorization. The threshold in Stewart's Lemma 4.3 depends only on the fixed field and \(\omega(p)=1\). For either \(\ell\), the lower bound for its coordinate and Lemma 4.3 give
\[
I\ll \ell\exp\left(-\frac{\log\ell}{51.9\log\log\ell}\right)\log\ell\log(4I).
\]
The order already gives \(\ell\ge4I-1\). If \(\ell\ge I^2\) the claim holds directly, and on \(4I-1\le\ell<I^2\) the two logarithmic factors contribute \(O(\log\log I)\) after taking logs. The function \(\log\ell/\log\log\ell\) is increasing in this range and is at least \((1-o(1))\log I/\log\log I\). [Stewart, Lemmas 4.1 and 4.3](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf)

Finally fix \(0<\theta<1/2\), let \(R=2pqr\), and count unordered square-sum triples with \(M\le R\le2M\) and \(\log(2p^I)\ge M^\theta\). For fixed \(p,I\), Gaussian unique factorization determines the pair \(\{X,Y\}\). The finite exceptions are absent for large \(M\), and \(I\gg M^\theta/\log M\). The two prime bounds imply
\[
p\ll \frac{M}{I^2}\exp\left(-\left(\frac{2}{51.9}-o(1)\right)\frac{\log I}{\log\log I}\right).
\]
Sum this integer count over the powers of two \(I\) starting at \(I\gg M^\theta/\log M\). The factor \(I^{-2}\) is geometrically decreasing, and the exponential bound decreases for every fixed coefficient strictly below \(2/51.9\). This gives an upper bound
\[
M^{1-2\theta}\exp\left(-\left(\frac{2\theta}{51.9}-o(1)\right)\frac{\log M}{\log\log M}\right).
\]

## Counting all heights under a radical bound

There is a stronger count using the two primes on the left. For \(M\ge2\) and \(I_0\ge2\), the number of these triples with \(W=p\) prime, \(M\le 2pqr\le2M\) and \(I\ge I_0\), over all heights, is
\[
 \ll (1+\log M)^3\sqrt M/I_0.
\]
In particular for fixed \(0<\theta<1/2\), imposing \(\log(2p^I)\ge M^\theta\) gives \(O_\theta(M^{1/2-\theta}(1+\log M)^4)\).

For any fixed pair \(q,r\), every even \(I\) yields \(x=q^J/r^K,\ y=p^{I/2}/r^K\) satisfying \(2y^2-x^2=1\). In \(\mathbb Q(\sqrt2)\), \(A=\sqrt2y+x\) and \(B=\sqrt2y-x\) are integral outside the prime ideals above \(2qr\) and \(AB=1\). Hence \(A/(2x)\) and \(-B/(2x)\) are units outside that same set, and they sum to one. There are at most six finite places in this set and two real places. The unit group has rank at most seven, and the pair group has rank at most fourteen. The uniform unit-equation theorem gives an absolute bound for the number of pairs independent of \(q,r\). The product of the two coordinates of a normalized pair is \(-1/(4x^2)\), recovering positive \(x\). Its reduced fraction determines \(q^J,r^K\), and then the odd prime power \(p^I\) is fixed. This proves an absolute count for fixed \(q,r\), including all heights and all even \(I\). [Beukers–Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf)

In dyadic ranges \(p\asymp A_0,q\asymp B_0,r\asymp C_0\), one has \(A_0B_0C_0\asymp M\). For each fixed power of two \(I\), the Gaussian factorization gives \(O(A_0)\) possibilities and the unit equation gives \(O(B_0C_0/I^2)\), using \(q,r\equiv\pm1\bmod 4I\). Both \(q,r\ge4I-1\), so the additive one in counting each residue class can be absorbed. The smaller bound is \(O(\sqrt M/I)\). Sum over dyads and then over the powers of two \(I\ge I_0\), whose reciprocals sum to \(O(1/I_0)\). The two fixed exceptional triples only occur at bounded \(M,I_0\). The height condition implies \(I\gg M^\theta/\log(2M)\). These counts leave open finiteness and the abc inequality for the entire power-of-two branch.
