# An abc bound when prime-exponent layers are sums of fixed-prime units

Fix a finite set \(S\) of rational primes and positive integers \(E,h\). For a positive integer \(x\) define
\[
D_j(x)=\prod_{p\notin S,\ v_p(x)=j}p .
\]
Assume that every prime outside \(S\) in a primitive positive triple \(a+b=c\) occurs with exponent at most \(E\). Suppose each nonempty layer \(D_j(a),D_j(b),D_j(c)\) can be written as a sum of at most \(h\) signed rational \(S\)-units. Then for every \(\epsilon>0\) these triples satisfy
\[
c\ll_{S,E,h,\epsilon}\operatorname{rad}(abc)^{1+\epsilon}.
\]
Exponents at the primes of \(S\) may be arbitrarily large. The primes in the layers can vary. In a second version, one term can be any integer squarefree outside \(S\), with the hypotheses on layers imposed only on the two other terms. Both statements are ineffective.

## Fixing the identity for a hypothetical sequence of exceptions

Assume a sequence violates the conclusion, with \(c\to\infty\). There are finitely many patterns of numbers of nonzero summands and signs, so fix one. Use torus coordinates for the summands and for the \(S\)-parts of each of the three numbers. The terms are now values of fixed Laurent polynomials
\[
A=U_A\prod_{i\in I_A}F_i^{e_i},\qquad B=U_B\prod_{i\in I_B}F_i^{e_i},\qquad
C=U_C\prod_{i\in I_C}F_i^{e_i}
\]
on points of a fixed group of \(S\)-units. The \(U\) are monomials; each \(F_i\) gives one layer and each exponent is fixed. When one term is unrestricted and squarefree outside \(S\), define it by adding or subtracting the other two and use that entire Laurent polynomial as a single factor of exponent one. All coefficients remain fixed.

Restrict to a translate of a connected subtorus of least dimension carrying an infinite exceptional subsequence of unbounded heights. Translate by a point of the sequence. In torus coordinates on this subtorus, a nontrivial character cannot take one fixed value on an infinite subsequence, because a character level set is a finite union of translates of smaller connected subtori. Consequently a nonzero Laurent polynomial cannot vanish on such a subsequence. Otherwise choose a minimal vanishing subsum of its distinct monomials and divide by one term. The nondegenerate unit equation has finitely many possible tuples of ratios, contrary to the character property. Thus \(A+B=C\) becomes a Laurent polynomial identity. [Evertse–Schlickewei–Schmidt](https://annals.math.princeton.edu/2002/155-3/p04)

After enlarging the fixed set of primes to clear coefficients, no two of \(A,B,C\) have a common nonunit Laurent factor. To prove this, clear fixed denominators of a putative factor \(J\) and its cofactors. The value of \(J\) divides both primitive integers outside the enlarged prime set, so it is a unit there. If \(J\) has at least two distinct monomials, \(J(t)=\sum c_e t^e\) equates an \(S\)-unit to such a sum. No proper block consisting solely of monomials can vanish infinitely often by the preceding argument. For the resulting nondegenerate equation, dividing by \(J(t)\) forces a fixed ratio of two distinct monomials on a subsequence. This too is impossible. Laurent monomials are units of the Laurent polynomial ring.

## Comparing the height and the actual radical

If \(A/B\) is constant, primitivity bounds the output pair. Otherwise take a logarithmic derivative \(D=X_l\partial/\partial X_l\) for which \(W=BDA-ADB\ne0\). Set \(J_0=\prod_i F_i^{e_i-1}\). Within each group differentiation preserves these factors, including when an \(F_i\) is reducible. Across groups use coprimality and the two other expressions for \(W\) given by \(A+B=C\). Thus \(W_0=W/J_0\) is Laurent. For a place \(v\), let \(H_F(v)\) be the largest \(\log|t^e|_v\) over its support. Products add supports in the sense \(H_{FG}=H_F+H_G\), and \(H_{DF}\le H_F\) for a nonzero derivative. Each of the three expressions bounds \(H_W\) by the sum for one pair of \(A,B,C\). Subtracting \(H_{J_0}\) gives
\[
\max(H_A,H_B,H_C)+H_{W_0}
\le H_{U_A}+H_{U_B}+H_{U_C}+\sum_i H_{F_i}.
\]
On summing over the enlarged set of places including infinity, the monomial weights sum to zero, and \(\sum_v H_{W_0}(v)\ge0\) by any monomial of \(W_0\). The triangle inequality and primitivity give \(\log c\le\sum_v\max(H_A,H_B,H_C)+O(1)\).

For completeness, put \(L_F=\sum_v H_F(v)\) for each factor. Along the chosen sequence the Subspace Theorem gives, for every fixed \(\eta>0\),
\[
\sum_v\log|F(t)|_v\ge(1-\eta)L_F-O(1).
\]
Indeed \(L_F\) is the logarithmic projective height of the vector of monomials of \(F\), because they are all units outside the chosen places. If the inequality failed with unbounded \(L_F\), replace a maximizing coordinate at each place by the linear form for \(F\). The product over all places and forms is \(\prod_v |F(t)|_v/\max_e|t^e|_v\), since the coordinates are units. A loss of \(\exp(-\eta L_F)\) forces a fixed proper linear relation along a subsequence. The unit equation argument rules this out. With at least two monomials, bounded \(L_F\) would force one of their ratios to be constant on a subsequence by Northcott finiteness. Single monomials satisfy the bound directly. [Subspace Theorem, §2](https://arxiv.org/html/math/0311030)

The left side here is the logarithm of the outside part of the positive integer \(F(t)\). The layer values are squarefree and pairwise coprime outside the enlarged set; their outside parts multiply to at most \(\operatorname{rad}(abc)\). The same holds for the optional unconstrained squarefree term. Summing now gives \(\log c\le(1-\eta)^{-1}\log\operatorname{rad}(abc)+O(1)\) on the supposed exceptional sequence. Choose \(\eta\) with \((1-\eta)^{-1}<1+\epsilon\) to get the contradiction. Fixing a minimal translate only within a hypothetical infinite sequence suffices for this finiteness argument.

A route to unrestricted abc through this result would need control when \(S\), the number of summands or the outside exponents vary. Even the layers of \(2^n+1\) need not have bounded representations for a fixed \(S\). The argument gives no such bounds.
