# A common exponent bounded by the remaining radical

Take any primitive positive triple \(a+b=c\), and label one coordinate \(Z\) and the others \(A,B\), in any order. Choose a nonempty set \(E\) of primes of \(Z\) and suppose \(m\ge1\) divides all their valuations. Define the remaining radical and its logarithm by
\[
 U=\operatorname{rad}(ABZ)/\prod_{p\in E}p,\quad L=\log U,
\]
so \(U\) is the product of the primes of \(abc\) outside \(E\). For every fixed \(\kappa<1/(14\exp(2))\) with \(\kappa>0\), sufficiently large \(U\) satisfies
\[
 m\le\sqrt U\exp\!\left(-\kappa\frac{\log U}{\log\log U}\right).
\]
For all \(U\) one also has \(m\ll\sqrt U\log(2U)\) with an absolute effective constant. For example if \(a+b=z^m\), one may take \(U=\operatorname{rad}(ab)\) for any base \(z>1\), even or odd. Choosing just one prime gives a bound for its entire valuation in terms of the other primes, independent of its own size. These bounds do not give a linear-logarithmic bound for the height of abc triples.

## Reducing all exponents modulo the common exponent

Write \(h=\log c\). In the ratio \(Z/B\), write the numerator and denominator separately as a power-free remainder times an \(m\)-th power. Thus
\[
 Z/B=\gamma^m\prod_{q\in S_A}q^{b_q},\qquad
 S_A=\{q:q\mid ZB,\ q\notin E\},\qquad |b_q|<m.
\]
The positive rational \(\gamma\) has logarithmic height at most \(h/m\), because its reduced numerator and denominator are respectively at most \(Z^{1/m}\) and \(B^{1/m}\). It has a nonzero valuation at each prime of \(E\); in particular \(h/m\ge\log 2\), and it is multiplicatively independent of the primes of \(S_A\). Define \(S_B\) by exchanging \(A,B\). If \(U=1\) only the bounded triple with two unit coordinates can occur.

For \(q\mid A\), write \(J(t)=\max(1,C\log t)\) with a sufficiently large absolute \(C\). The ordinary rational \(q\)-adic logarithm estimate gives
\[
 v_q(A)\log q\ll \frac h m\,\frac{q}{\log q}\,\log(2m)
                  \prod_{t\in S_A}J(t).
 \tag{1}
\]
Indeed, apply Yu's bound to \((Z/B)^2-1\); the coefficients have modulus at most \(2m\) and the height of the moving generator costs just \(O(h/m)\). When \(A=Z+B\) the square handles the sign. The only equal-coordinate case is bounded. In degree one the rank factor before the product of heights grows at most exponentially with the number of generators; the height floor is absolute, and the place-dependent term before multiplication by \(\log q\) is \(O(q/(\log q)^2)\). If only one generator remains, add two copies of 2 with exponents \(1,-1\), using 3 at \(q=2\). The ordinary theorem permits dependent rational bases when the multiplicative form minus one is nonzero. The ordinary real logarithm bound applied to the same expression gives
\[
 h-\log A\ll(h/m)\log(2m)\prod_{t\in S_A}J(t).
 \tag{2}
\]
When \(A=c\) the left side vanishes; otherwise the other coordinates differ by \(A\). If they are within a factor two use the logarithm bound, and otherwise the real depth is at most \(\log2\). The same estimates hold with \(A,B\) exchanged. [Bugeaud, Theorems A and G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf) · [Yu, ordinary bound, p. 190](https://doi.org/10.1515/FORUM.2007.009)

The product of \(J(t)\) over the distinct prime factors of any \(V\) is \(V^{o(1)}\) uniformly, because \(J(t)\le t^\epsilon\) outside a finite set for each fixed \(\epsilon>0\). Summing (1) over a coordinate and adding (2), then taking the better coordinate, gives \(m/\log(2m)\le U^{1/2+o(1)}\), since \(P^+(A)P^+(B)\le U\) with the convention \(P^+(1)=1\). Thus \(m\le U^{1/2+o(1)}\), in particular \(\log(2m)=O(\log(2U))\).

## Two large primes carry the opposite local depths

To prove the sharper estimate it suffices to consider a sequence with \(m\ge\sqrt U\exp(-\kappa L/\log L)\). On each of \(A,B\), the total depth contributed by primes \(q\le U^{1/3}\), plus the real depth, is \(o(h)\) by (1)–(2). There are at most two larger primes in \(U\), so each coordinate has one, say \(q_i\), contributing \((1-o(1))h\). Write \(T=U/(q_1q_2)\). At each \(q_i\), (1) and \(\log(2m)/\log q_i=O(1)\) give
\[
 m^2\ll (U/T)L^2\left(\prod_{t\mid T,\ t\ {\rm prime}}J(t)\right)^2 .
\]
Since the squared product is \(\ll_\epsilon T^\epsilon\), this also proves \(m\ll\sqrt U\log(2U)\). The lower bound on the sequence additionally forces \(\log T=O_\kappa(L/\log L)\). Each \(q_i\ge mU^{-o(1)}\) by (1); consequently \(\log q_i=(1/2+o(1))L\).

For the logarithmic saving, use Stewart's rational local estimate with additional independent primes, as in the three-prime height argument. At \(q=q_i\), put \(u=\log q\), \(v=\log u\), and \(n=\lfloor u/(7\exp(2)v)\rfloor\). Keep \(\gamma\) and the primes with nonzero remainder in \(S_A\) or \(S_B\) as appropriate, and fill the remaining places through rank \(n\) with the smallest unused primes. Exclude \(q\) and one reserved prime of \(E\) so \(\gamma\) remains independent of all other generators. Every added prime is at most the \((n+2)\)-th prime. The original rank is \(O(1+\log T/\log(2+\log T))=o(u/v)\). After removing the factor \(h/m\) for \(\gamma\), the original height product is at most \(O(L)\prod_{t\mid T,\ t\ {\rm prime}}J(t)=\exp(o(u/v))\). Each additional logarithmic height is at most \(v+O(\log v)\). The squared ratio has exponents at most \(2m\), and zero coefficients are allowed on the added primes.

In Stewart's Lemma 3.1 the auxiliary factors polynomial in \(n,u,\log(2m)\) cost \(\exp(o(u/v))\). The first arm after division by \(h/m\) is at most
\[
 q\left[7\exp(1)(1+o(1))\,n(v+O(\log v))/u\right]^n\exp(o(u/v))
 =q\exp\left[-\left(\frac{1}{7\exp(2)}+o(1)\right)u/v\right].
\]
The second arm after the same division is \(\exp(O(n\log(2v))+o(u/v))=\exp(o(u))\). Each local depth is \((1-o(1))h\), so the last bound of the first arm is an upper bound for \(m\) up to \(1+o(1)\). Multiplying the two, using \(q_1q_2\le U\) and \(\log\log q_i\sim\log L\), contradicts the lower bound on the sequence for each stated strict \(\kappa\). [Stewart, Lemma 3.1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf) · [Three-prime calculation](three-prime-powers-and-the-abc-height.md)
