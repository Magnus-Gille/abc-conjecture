# Prime factors of quadratic norms with a varying second coordinate

Fix a nonzero integer \(D\) and \(0<\delta<1\). Let \(x,y\) be coprime positive integers with \(y\le x^{1-\delta}\), let \(F=x^2+Dy^2\), and put \(R=\operatorname{rad}(|F|)\), \(P=P^+(|F|)\). For sufficiently large \(x\) one has
\[
 (\log\log x)^2\ll_{D,\delta}
 \log\big(3R\operatorname{rad}(y)\big)\log\log(3P).
 \tag{1}
\]
When \(y=t^3\) the stronger bound
\[
 (\log\log x)^2\ll_{D,\delta}\log(3R)\log\log(3P) \tag{2}
\]
holds uniformly in \(t\). The latter includes both \(x^2+t^6\) and \(x^2-t^6\). Allowing \(y\) to vary requires uniform control of the conductor. Pastén proved the fixed case \(D=y=1\) and Cuevas Barrientos and Pastén treated other fixed one-variable polynomials. [Pastén, §2](https://arxiv.org/html/2609.01327v1) · [Cuevas Barrientos–Pastén, §§3 and 5](https://arxiv.org/html/2504.15971v1)

## Two choices of elliptic curve

Use \(S=\{p:p\mid 6D\}\) throughout. In the cube case take the integral model
\[
 E_1:\quad Y^2=X^3+3Dt^2X+2Dx.
\]
Its invariants are \(\Delta=-1728D^2F,\ c_4=-144Dt^2,\ c_6=-1728Dx\). At every \(p\mid F\) outside \(S\) its \(c_4\) is a unit. Thus the model is minimal there with multiplicative reduction. Outside \(S\cup\{p:p\mid F\}\) it has good reduction. At each \(p\in S\), coprimality implies a uniform bound depending only on \(D\) for at least one of \(v_p(c_4),v_p(c_6)\). A change to a minimal integral model can lower \(v_p(\Delta)\) by only \(O_D(1)\), since each loss of 12 costs 4 and 6 respectively in the valuations of the two invariants. The conductor \(N\) satisfies \(N\ll_D R\), using the absolute bounds on local conductor exponents of elliptic curves over \(\mathbb Q\).

For general \(y\) use
\[
 E_2:\quad Y^2=X^3+2xX^2+FX,\qquad
 \Delta=-64Dy^2F^2,\quad c_4=16(x^2-3Dy^2).
\]
Every prime outside \(S\) dividing \(yF\) is multiplicative: if \(p\mid y\), then \(p\nmid x\), and if \(p\mid F\), then \(c_4=64x^2-48F\) is a unit. The other primes outside \(S\) are good. Here \(N\ll_D R\operatorname{rad}(y)\). At a fixed \(p\in S\) with \(v_p(F)>v_p(D)\), coprimality gives \(p\nmid y\) and \(2v_p(x)=v_p(D)\). For sufficiently large \(v_p(F)\) this bounds \(v_p(c_4)\) through the same identity. Hence \(v_p(F)\ll_D 1+v_p(\Delta_{\min})\) in all cases.

For either curve, apply the product bound on minimal discriminant valuations at bad primes outside \(S\). Factors are positive integers, so any subset has no larger product. For the finitely many primes in \(S\) use the individual bound \(v_p(\Delta_{\min})\ll N\log(2N)\). Consequently
\[
 \sum_{p\mid F}\log v_p(F)\ll_D \log(3N).
 \tag{3}
\]
[Pastén, Corollary 2.3 and Theorem 2.4](https://arxiv.org/pdf/2312.03566)

## Approximating one

Fix \(s=\sqrt{-D}\), \(K=\mathbb Q(s)\), and its class number \(h\) (one if \(K=\mathbb Q\)). At an archimedean embedding the number
\[
 \xi=\left(\frac{x+sy}{x-sy}\right)^h
\]
satisfies \(0<|1-\xi|\ll_D y/x\) for large \(x\). Indeed the quotient approaches one, is distinct from one, and hence avoids all the other finitely many \(h\)-th roots of unity when \(x\) is large. Its logarithmic height is \(O_D(\log x)\).

In the quadratic case the valuations of the quotient vanish at inert and ramified primes by conjugation. For each split prime \(p\mid F\), choose a generator \(\pi_p\) of the \(h\)-th power of one prime ideal above \(p\), balanced by a unit at the real places if necessary. Then \(h(\pi_p/\overline{\pi_p})\ll_D\log p\), where \(h(\cdot)\) denotes logarithmic height. In the product for \(\xi\) the integer exponent of this generator ratio has absolute value at most \(v_p(F)\), by nonnegativity of the ideal valuations of \(x+sy\) and its norm \(F\). What remains is a unit, accounted for by a torsion factor and at most one fixed fundamental unit with unrestricted exponent. In the rational case simply use the ordinary primes dividing \((x+sy)(x-sy)=F\) with the same exponent bounds.

Put \(M=\log(3R\operatorname{rad}(y))\) in (1), \(M=\log(3R)\) in (2), \(Z=\log\log(3P)\), and \(B=\exp(\sqrt{MZ})\). Combine all prime generators whose exponents have absolute value at most \(B\) into one element of height \(O_D(B\log(3R))\). By (3) at most \(O_D(M/\log B)\) individual generators remain, each of height \(O_D(\log(3P))\). Include the fixed unit separately. The archimedean approximation theorem for a finitely generated multiplicative group now gives
\[
 \delta\log x-O_D(1)\le -\log|1-\xi|
 \ll_D (1+\log\log x)\exp(O_D(\sqrt{MZ})).
\]
Here the product of generator heights and the exponential dependence on their number cost at most the exponential displayed, since \(\log M\ll\sqrt{MZ}\). Taking logarithms and absorbing \(\log(1+\log\log x)\) proves both estimates. [Pastén, Theorem 2.1](https://arxiv.org/pdf/2312.03566)

For example, suppose \(t^6+d v^2=e w^2=c\) is primitive with fixed positive \(d,e\) and \(t^6\le c^{1-\delta}\). Apply (2) separately to \(dc=(dv)^2+d t^6\) and \(e d v^2=(ew)^2-e t^6\). The variables in each norm are coprime because \(\gcd(t,dvew)=1\). Thus **both** of the large coordinates \(d v^2\) and \(e w^2\) obey (2) with their respective radicals and largest primes, up to constants depending on \(d,e,\delta\). The iterated logarithms in these inequalities still allow both radicals to be smaller than any fixed power of \(c\).
