# Large-prime masking and the defect distribution

Work with the consecutive seeds \(c=2t+1\) at a fixed depth \(n\), on \(X\le t<2X\). Write \(e_p(t)=(v_p(\prod_{j<n}E_j(t))-1)_+\), so \(W=W_n=\prod_p p^{e_p}\), and \(L_Y=\prod_{p\le Y}p^{e_p}\). The layers are pairwise coprime. For fixed \(n\), Hensel and exact order give a bounded number \(r_p\) of joint root classes modulo each \(p^j\), with \(r_2=0\). Under Haar measure on \(\widehat{\mathbf Z}\), the \(e_p\) are independent and \(\Pr(e_p\ge u)=r_p/p^{u+1}\) for \(u\ge1\). Their product is finite almost surely by \(\sum_p r_p/p^2<\infty\). Let \(\mu\) be the resulting probability on the positive integers.

Let \(H=H_n(X)\) be the abc hit set, and \(A_X\) the seeds with an excess prime \(p>c/4\). The elementary hit criterion gives \(A_X\subseteq H\) with \(|H\setminus A_X|\ll_n X/\log X\). The same root count gives \(O_n(X/Y+\pi(2X))\) seeds with a repeated prime \(Y<p\le c/4\).

## Uniform distribution identity

With \(Y=(\log X)/10\), there is a uniform error in total variation
\[
  \frac1X\sum_{t\notin H}\delta_{W(t)}
  +\frac1X\sum_{t\in H}\delta_{L_Y(t)}
     =\mu+O_n(1/\log X).
  \tag{1}
\]
Every count is inside the shell. On nonhits there is no excess prime above \(c/4\). Outside the elementary intermediate-prime exception, \(W=L_Y\) on nonhits. The left side of (1) consequently differs from the empirical law of \(L_Y\) by \(O_n(1/\log X)\).

To compare \(L_Y\) to Haar in total variation, for each \(p\le Y\) let \(J_p\) be the least exponent with \(p^{J_p}>Y^2\), and cap the polynomial valuation at \(J_p\). Hensel bounds the probability that any cap is used by \(O_n(\pi(Y)/Y^2+\pi(Y)/X)\) on the shell and \(O_n(\pi(Y)/Y^2)\) under Haar. The capped law is periodic with modulus \(Q=\prod_{p\le Y}p^{J_p}\). Since \(J_p\log p\le2\log Y+\log p\), PNT gives \(\log Q\le(3+o(1))Y\). The discrepancy between the shell and uniform residues modulo \(Q\) is \(O(Q/X)\) in TV. Under Haar the full and truncated laws differ only with probability \(O_n(1/Y)\). Together these prove (1). The argument also holds for submeasures restricted to any fixed congruence cylinder \(C_0\): enlarge the modulus to \(\operatorname{lcm}(Q,M_0)\), and replace \(\mu\) by the Haar law restricted to \(C_0\).

For every \(A\subseteq[1,X/2]\cap\mathbf N\), a hit in \(A_X\) has \(W>X/2\), so the nonhit restriction in the first term can be removed at the same error. Thus, uniformly in \(A\),
\[
 \Pr_X(W\in A)+\Pr_X(H,\ L_Y\in A)
   =\mu(A)+O_n(1/\log X).
 \tag{2}
\]
This includes the single squarefree identity. It also identifies which finite local stratum masks each hit. Taking \(A=\{m\}\), each subsequential empirical mass deficit \(\mu(m)-\Pr_X(W=m)\) is a nonnegative masked-hit mass in the limit.

## Exact implications and scalar tests

Let \(\Delta=\limsup_X\Pr_X(A_X)\). The elementary intermediate-prime count gives
\[
 \Delta=\lim_{P\to\infty}\limsup_X\Pr_X(\exists p>P:e_p(t)>0)
        =\lim_{M\to\infty}\limsup_X\Pr_X(W>M).
 \tag{3}
\]
For the last equality a prime above \(M\) forces \(W>M\), and for any fixed \(P\) the finite-product laws of \(L_P\) are tight by Hensel. This bounds the rightmost limit above by the prime-tail limit. When every finite value has a natural density \(a_m\), (3) gives \(\Delta=1-\sum_m a_m\). Full tail zero and convergence of the whole integer law in total variation are equivalent.

For any subsequence, pass to a further one along which the hit submeasures \(\Pr_X(H,L_Y\in\cdot)\) converge. They are tight by their domination by the laws of \(L_Y\), which converge in total variation. Write \(\nu\le\mu\) for the limit. The limit of the actual law on the one-point compactification \(\mathbf N\cup\{\infty\}\) is
\[
       (\mu-\nu)+\nu(\mathbf N)\delta_\infty.
\]
Thus equality of the expected \(W=1\) density imposes precisely \(\nu(\{1\})=0\) on these measures. Equality on all fixed progressions is equivalent to equality globally for that event. To see the forward implication from global equality, let \(G_P=\{L_P=1\}\). Then \(S=\{W=1\}\subseteq G_P\) and \(\Pr_X(G_P\setminus S)=\mu_P(1)-\mu(1)+o(1)\). This bounds its intersection with every fixed cylinder. Shrink the local excess by sending \(P\) to infinity. The same proof works for a fixed numerical value \(m\), by taking \(P\) to include all prime factors of \(m\). Progression-specific agreement adds no constraint beyond the corresponding global numerical mass.

One bounded scalar test does characterize the full tail. For any fixed \(s>0\),
\[
  \mathbf E_X W^{-s}
       +\mathbf E_X[1_H L_Y^{-s}]
        =\mathbf E_\mu W^{-s}+O_{n,s}(1/\log X+X^{-s}).
 \tag{4}
\]
The only extra point beyond (1) is that \(W^{-s}\le(X/2)^{-s}\) on \(A_X\), and \(H\setminus A_X\) is negligible at the stated rate. The local positive moments are finite for every \(0<r<1\), by the geometric Euler factors. Split hits at \(L_Y\le M\) and use (4) and \(\Pr_X(L_Y>M)\ll_{n,r}M^{-r}+O_n(1/\log X)\). With \(\delta_X\) the positive part of \(\mathbf E_\mu W^{-s}-\mathbf E_X W^{-s}\) plus a suitable multiple of \(1/\log X\), optimizing \(M\) gives
\[
      \Pr_X(H)\ll_{n,r,s}\delta_X^{\,r/(r+s)}.
\]
In particular equality of one negative moment in the limit is equivalent to no large-prime tail. For a general bounded observable \(f:\mathbf N\to\mathbf R\) with limit \(\ell\) at infinity, its expectation deficit along a subsequence is \(\sum_m (f(m)-\ell)\nu(m)\). A strictly positive or strictly negative difference on the local support forces no escape upon matching that one observable. The indicator of \(m=1\) tests only one stratum.

## Corrected squarefree tests and fixed arithmetic transfers

For a finite prime set \(B\), let \(S_B\) mean no excess prime outside \(B\). If its natural density equals the Euler product with the \(B\)-factors deleted, then for every limit measure \(\nu\) above, \(\nu(\{m:\operatorname{supp} m\subseteq B\})=0\). Indeed, for \(t\in A_X\) and large \(X\) the large prime is outside \(B\). Off \(H\), outside the intermediate-prime exception, the test is determined by \(L_Y\). Equation (1) and the domination give the claim. A collection \(\mathcal B\) of such exact tests forces \(\Delta=0\) once their allowed supports cover Haar-almost every defect. As every finite subset of active primes has positive local probability as a support, this means \(\mathcal B\) is cofinal over finite active-prime sets. In particular any increasing exhaustion of the primes suffices. A single fixed set \(B\) leaves possible escapes on every other support.

There is an exact progression formulation for the corrected tests. On a cylinder \(t\equiv t_0\pmod M\) that fixes each finite valuation \(v_p(P(t))=u_p\) at \(p\in B\), for \(P=\prod E_j\), take \(M\) divisible by \(p^{u_p+1}\) for every \(p\in B\). The polynomial \(P(t_0+Mu)\) has all coefficients divisible by \(\prod_{p\in B}p^{(u_p-1)_+}\). Its constant term has this divisibility by the fixed valuations, and all other coefficients contain \(M\). Divide by that integer. The resulting integer polynomial has valuation at most one at \(B\), and its squarefree test is exactly \(S_B\) restricted to the cylinder. On a cylinder where the earlier squarefree statistic is identically zero, this correction creates a genuinely different density question. Exact valuation cylinders cover all except the Haar-null event of an infinite valuation. Their tails can be capped by the same Hensel bound used in (1).

A fixed rational Möbius map cannot transfer octic root hits into different local masks. If a rational Möbius map sends even one octic root modulo \(p\) to another at infinitely many distinct good primes \(p\), the cleared polynomial resultant is zero. Irreducibility then makes the map permute the octic roots in characteristic zero. In the coordinate \(u=2/c=\zeta+\zeta^{-1}\), primitive order 32, the real field is cyclic of order eight and a central involution sends \(u\) to \(-u\). So if \(R(u)=\sigma(u)\), then \(R(-u)=-R(u)\). The cleared equality has degree at most two, less than the degree of \(u\), so the Möbius function itself is odd. It is of the form \(\lambda u\) or \(\lambda/u\). In the first case finite Galois order implies \(\lambda=\pm1\). In the second, \(\sigma^2=1\), so \(\sigma(u)=\pm u\) and \(\lambda=\pm u^2\notin\mathbf Q\). Thus only \(c\mapsto\pm c\) preserve infinitely many good root primes, and they preserve all layer-square masks. This also follows directly for fixed nonzero translations using the nonzero shifted resultant. A rational function with nonconstant denominator has finitely many integer values on integer inputs, by a Bezout resultant identity after clearing coefficients. Polynomial maps of degree at least two have a zero-density integer image. Their image requires additional controls beyond densities on fixed progressions.

## Explicit sharp masking model

The following construction preserves the actual quadratic and quartic layers, the eventual valuation at each fixed prime in the octic, coprimality with earlier factors, and the degree-eight height exponent. It shows what follows from the listed density and local data alone. The replacement is an integer sequence.

Put \(B(t)=\lfloor\log\log(t+3)\rfloor\) and let \(D_0(t)\) be the part of \(|h(2t+1)|\) supported on \(p\le B(t)\). Define \(L(t)=W_{n,\le B(t)}(t)\) using the actual layer product. The empirical law of \(L(t)\) tends in TV to \(\mu\), also on each fixed progression. For fixed \(P\), the extra primes between \(P\) and \(B(t)\) have probability \(O_n(1/P+B(2X)/X)\) by Hensel. CRT at the fixed small primes gives the assertion.

On any chosen mask among these local strata, and only when \(D_0(t)\le t\), multiply \(D_0(t)\) by a fresh prime square \(P_t^2\), taking \(t^{3/2}<P_t<2t^{3/2}\), \(P_t\equiv\pm1\bmod32\), and avoiding primes dividing the seed or earlier factors. Choose the \(P_t\) injectively in increasing order of \(t\). PNT in these fixed progressions supplies \(\gg t^{3/2}/\log t\) choices, and fewer than \(t\) have been used. The number of exclusions from previous polynomial factors is bounded by their degrees. The cap excludes a set of density zero even within any fixed progression: Hensel and the trivial valuation cap give \(\mathbf E_X\log D_0\ll\sum_{p\le B(2X)}\log p/(p-1)+o(1)=o(\log X)\). The product \(D\) with or without the new square is \(<c^8\) for all large \(t\). If \(R=c^8/D>(\log c)^2\), multiply \(D\) by a fresh prime \(Q_t\in[R/2,R)\), again split if desired and coprime to all previously chosen factors, including \(D\). The interval contains \(\gg R/\log R\) such split primes and at most \(O(\log c/\log R)\) excluded primes. Otherwise leave \(D\) unchanged. The resulting replacement \(\widetilde E_3\) satisfies \(c^8/(\log c)^2\le\widetilde E_3<c^8\). Both new primes tend to infinity, so each fixed prime valuation in the octic is eventually exactly the original one. The final multiplier is prime and adds no defect. Injectivity means a uniform single-prime divisibility count for the replacement still has the same elementary strength: for each \(j\ge2\), the count per \(p\) is at most \(8(X/p^j+1)+1\). The added prime lies inside the outstanding octic exponent interval, and any square base on a modified seed is \(O(t^2)\), since its size is at most \(P_t\sqrt{D_0(t)}\). Third and higher prime valuations come only from the actual small factors of the original octic.

For the simplest mask, use the fixed progression \(t=29\bmod49\), where \(c=10\bmod49\) and \(49\mid c^2-2\). The new prime is added on a positive proportion of inputs and is always hidden by the quadratic. These insertions preserve the squarefree prediction on all fixed progressions. The baseline uses the genuine \(W_3\) and the truncated octic, so its squarefree prediction follows from the known earlier-layer tail and the same CRT argument. One can instead insert the square at every input with \(L(t)>1\), still preserving all the squarefree densities. The full escaping mass is then \(1-\mu(1)\), saturating the general upper bound from (2).

More generally, every submeasure \(\nu\le\mu\) on integers is realizable by taking the square-insertion rule to be
\[
 \{\sqrt 2\,t\}<\lambda(L(t)),\qquad \lambda(m)=\nu(m)/\mu(m)
\]
on the support of \(\mu\). The irrational rotation is equidistributed on every fixed arithmetic progression, so it is asymptotically independent of any finite local valuation window. Simultaneous approximation by these windows and tightness of \(L(t)\) give insertion mass \(\lambda(m)\mu(m)\) within each stratum. Non-inserted seeds have the truncation law, apart from the zero-density earlier-layer escape. Thus the finite-value masses are exactly \(\mu-\nu\) and the escaping mass is \(\nu(\mathbf N)\). For agreement of all fixed-progression squarefree densities impose \(\lambda(1)=0\), which leaves every other local stratum available. Restricting insertion to supports outside an allowed \(B\)-family gives the corresponding sharpness for the corrected tests.

### Keeping a growing cutoff of exact defect marks

The replacement can keep the exact octic excess exponent at every prime \(p\le t\), pointwise in \(t\), by replacing its initial factor \(D_0(t)\) with
\[
 \prod_{\substack{p\le t\\v_p(h(2t+1))\ge2}}p^{v_p(h(2t+1))}
 \ \prod_{\substack{p\le B(t)\\v_p(h(2t+1))=1}}p.
\]
Use \(L(t)=W_{\le t}(t)\) for the numerical masking rule. The repeated contributions to \(\mathbf E_X\log D_0\) are bounded, since \(v\le2(v-1)\) for \(v\ge2\) and the elementary log-tail count through \(2X\) is bounded. The singleton contributions are at most \(\vartheta(B(t))\) pointwise. Thus the same cap \(D_0(t)\le t\) holds outside a density-zero set. Insertion and the squarefree filler preserve all the stated exact marks. The empirical law of \(W_{\le t}\) converges as before, since unseen primes between any fixed \(P\) and \(2X\) have probability \(O(1/P+1/\log X)\). The cutoff can even be raised to \(t\log t/\log\log t\). The additive frequency bound becomes \(O(1/\log\log X)\), and the additive log-mean is still \(o(\log X)\), adequate for the cap and all limit statements.
