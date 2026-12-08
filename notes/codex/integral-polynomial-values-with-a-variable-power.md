# Polynomial values with a prescribed cofactor and a variable power

Fix a squarefree polynomial \(f\in\mathbb Z[X]\) of degree \(d\ge2\) and a finite set \(S\) of rational primes. Write \(O_S=\mathbb Z[1/p:p\in S]\). Fix a positive integer \(B\) coprime to the primes in \(S\). Count the distinct \(x\in O_S\) for which
\[
 f(x)=u B y^n,\qquad u\in O_S^\times,\quad y\in O_S,
\]
for at least one integer \(n\ge3\). If \(d\ge3\), include \(n=2\) as well. The total over all heights and all these exponents is at most
\[
 C^{1+\omega(B)}(1+\log B)^C,\qquad C=C(f,S).
\]
Summing over \(B\le V\) gives \(O_{f,S}(V(1+\log V)^{O_{f,S}(1)})\). This summation counts representations by different cofactors separately, so it also bounds the union. For example, if the only requirement is that the part of \(n_0^d+1\) left after removing a perfect power be at most \(V\), the bound counts the possible positive integers \(n_0\) of any size. The admissible exponent starts at three for \(d=2\). Including squares for a quadratic would allow Pell families such as \(x^2-1=2y^2\).

## Bounding the exponent and separating the roots

The roots of \(f\) contribute at most \(d\) choices of \(x\). If \(y\) is nonzero and not an \(S\)-unit, apply Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha to the rational equation with coefficient \(uB\). Its \(S\)-norm is \(B\), so their bound gives \(n\ll_{f,S}(1+\log B)(1+\log(2+\log B))\), uniformly in the unit. [Theorem 2.2](https://arxiv.org/pdf/2310.09704)

Fix a splitting field \(K\) of \(f\). In \(K\) take a fixed set \(T\) of places containing the infinite places, the places over \(S\), and all places needed to make the leading coefficient and every root difference units, the roots integral, and \(O_T\) a principal ideal domain. This is possible by finiteness of the class group. Write the roots as \(\alpha_i\). At a finite prime ideal \(\mathfrak p\notin T\) at most one \(x-\alpha_i\) has positive valuation. At that root the full valuation is \(v_{\mathfrak p}(B)+n v_{\mathfrak p}(y)\). For each prime ideal over a rational prime dividing \(B\), assign its entire \(B\)-valuation to the root in question. There are at most \(d^{[K:\mathbb Q]\omega(B)}\) assignments. Primes over \(B\) already in \(T\) are absorbed as units in this construction. Fix the resulting residual ideals and generators. Outside \(T\), the remainder in the ideal of each \(x-\alpha_i\) is an \(n\)-th power. Principalization and the unit theorem now give
\[
 x-\alpha_i=\beta_i z_i^n,\qquad z_i\in O_T.
\]
The unit multiplier in \(\beta_i\) is chosen modulo \(n\)-th powers. There are \(O_{K,T,d}(n^{O_{K,T,d}(1)})\) choices across all roots. Distinct \(\beta_i\) have coprime ideals in \(O_T\).

If \(y\) is an \(S\)-unit, the same equation can be written with exponent three and root one by changing \(u\). This counts every such \(x\) in a single exponent case.

## A count polynomial in the exponent

For \(n\ge3\), subtract the first two identities to obtain the binary form
\[
 F(z_1,z_2)=\beta_1z_1^n-\beta_2z_2^n=\alpha_2-\alpha_1\in O_T^\times.
\]
The form is primitive over the principal ideal domain \(O_T\), and its geometric linear factors are distinct. Factor it there into primitive homogeneous forms irreducible over \(K\). At a solution every factor has a unit value. If a factor has degree at least six, Evertse's uniform estimate for the irreducible Thue–Mahler equation gives at most \((5\cdot10^6 n)^{|T|}\) projective ratios \(z_1/z_2\). If all irreducible factors have degree at most five, choose at most three containing at least three distinct geometric linear factors. Their product has bounded degree and splitting field of bounded relative degree. The uniform Thue–Mahler bound for forms with three distinct linear factors gives \(O_{K,T}(1)\) projective ratios. In either case the value of the displayed nonzero form determines \(z_2^n\) from the ratio, and hence determines \(x\). [Evertse, *The number of solutions of the Thue–Mahler equation*](https://pub.math.leidenuniv.nl/~evertsejh/95-Thue-Mahler.pdf) · [Evertse and Győry, Theorem 6](https://ir.cwi.nl/pub/1828/1828D.pdf)

For \(n=2\) and \(d\ge3\), use three roots. Adjoin the square roots of their \(\beta_i\) to \(K\), making an extension \(L/K\) of degree at most eight. Write \(t_i=\sqrt{\beta_i}\,z_i\) and let \(T'\) be the places above \(T\). Each \(t_i\) is integral outside \(T'\), and
\[
 (t_i-t_j)(t_i+t_j)=\alpha_j-\alpha_i\in O_{T'}^\times.
\]
Thus each factor is a \(T'\)-unit. The number of possibilities for \(u_0=(t_1-t_2)/(t_1-t_3)\) is bounded in terms of \(K,T\) alone, because both \(u_0\) and \(1-u_0\) are \(T'\)-units and \(|T'|\le8|T|\). The bound for the unit equation is independent of the discriminant of \(L\). To recover \(x\), set \(D=t_1-t_3\). Then
\[
 u_0(1-u_0)D^2=(\alpha_2-\alpha_1)-u_0(\alpha_3-\alpha_1),\qquad
 2t_1D=(\alpha_3-\alpha_1)+D^2.
\]
All the denominators are nonzero. The two identities determine \(t_1^2\) and therefore \(x\). This completes the per-exponent count. Summing its polynomial dependence on \(n\) through the exponent bound proves the result. Finally \(C^{\omega(B)}\le\tau_k(B)\) for an integer \(k\ge C\), and the divisor-function mean proves the asserted sum over \(B\).

## Local root counts and moving cofactors

There is a sharper count when the primes of the cofactor have few possible roots. Choose \(T\) over a fixed rational set \(T_0\), enlarging it to include the primes of bad reduction and ramification. At each good \(p\mid B\), \(x\bmod p\) is a root of \(f\bmod p\), with \(\rho_f(p)\) choices. At one fixed prime ideal above \(p\) this specifies which \(x-\alpha_i\) has positive valuation, since all roots are distinct there. Galois conjugacy specifies the assignment at every other prime above \(p\). Consequently one can replace the factor exponential in \(\omega(B)\) by
\[
 A(B)=\prod_{p\mid B,\ p\notin T_0}\rho_f(p)
\]
in the count of nonroot solutions. Evertse–Silverman's Propositions 1 and 2 give a second proof of the per-profile bound in a fixed splitting field. For \(z=(x-\alpha_1)/(x-\alpha_2)\), the profile fixes the ideal of \(z\) modulo \(n\)-th powers outside \(T\), and \(v(1-z)=\min(0,v(z))\) there. This is their first proposition for \(n\ge3\). For \(n=2\) apply their second proposition to \(z_i=(x-\alpha_i)/(x-\alpha_3)\), \(i=1,2\). The ratio \((1-z_1)/(1-z_2)\) is a fixed nonzero constant different from one, and \(v(z_1-z_2)=\min(v(z_1),v(z_2))\) outside \(T\). The square-root argument above also uses the absolute two-variable unit-equation bound. [Evertse–Silverman, Propositions 1 and 2](https://ir.cwi.nl/pub/1788/1788D.pdf) · [Beukers–Schlickewei](https://doi.org/10.4064/aa-78-2-189-199)

For a fixed admissible exponent the count through \(B\le V\) is \(O_{f,S,n}(V(1+\log V)^{r-1})\), where \(r\) is the number of rational irreducible factors of \(f\). In particular it is \(O_{f,S,n}(V)\) for irreducible \(f\). At a good \(p^e\Vert B\), each possible root gives a degree-one prime ideal in the root field of one factor, by Dedekind factorization after discarding finitely many index primes. Record its \(e\)-th power. Over all good primes this injects assignments into \(r\)-tuples of ideals with product of norms the good part of \(B\). Each field has \(O(V)\) integral ideals of norm at most \(V\). Partial summation in the \(r\)-fold convolution gives the bound. The finitely many excluded primes cost at most \(\prod_{p\in T_0}(1-1/p)^{-1}\) on summation. Root solutions \(f(x)=0\) contribute at most \(d\) to the union. [Ideal counting over number fields](https://arxiv.org/abs/2203.00389)

If the rational irreducible factors untouched by the primes of \(B\) outside \(T_0\) have total degree at least two for \(n\ge3\), or at least three for \(n=2\), all such \(x\) lie in one finite set, even when \(B\) varies without bound. For their product \(g\), the valuations of \(g(x)\) outside \(T_0\) are multiples of \(n\); apply the \(B=1\) result to \(g\) with this enlarged fixed prime set. There are only finitely many possible products \(g\). A split polynomial can therefore tolerate up to \(d-2\) moving good prime divisors of \(B\) for \(n\ge3\), or \(d-3\) for squares.

## Application to primitive triples

Let \(W,V,Z\) be the three coordinates of a positive primitive triple in any order. Suppose \(W\) is supported on \(S\), all valuations of \(V\) outside \(S\) are divisible by a fixed \(d\ge2\), and \(Z\) outside \(S\) is \(B\) times an \(n\)-th power with \(n\) in the range above. Divide by \(W\) and reduce the signed valuations of \(V/W\) at primes in \(S\) modulo \(d\). Then \(V/W=D X^d\) with \(X\in O_S\), for one of finitely many \(S\)-units \(D\). Up to signs, \(Z/W\) is a value of \(1\pm D X^d\). Each \(X,D\) and sign determines the primitive triple since \(V/W\) is reduced. Hence at most \(C^{1+\omega(B)}(1+\log B)^C\) triples occur over all heights, uniformly over the exponents \(n\). The integer \(B\) measures the cofactor with multiplicities. The unrestricted radical can be small even when that cofactor is large.
