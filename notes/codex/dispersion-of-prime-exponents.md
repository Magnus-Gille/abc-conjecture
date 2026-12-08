# What a radical deficit implies about common valuation moduli

Let \(a+b=c\) be a primitive positive triple, \(X=\log c\), \(R=\operatorname{rad}(abc)\), \(Y=\log R\), and \(e_p=v_p(abc)\) for \(p\mid abc\). The exact logarithmic mass of the prime atom is \(e_p\log p\), whereas its logarithmic radical weight is \(\log p\). These have different divisibility-sieve behavior.

## Two unconditional consequences for actual triples

**A growing modulus retains nearly all of a positive-scale radical.** For any collection \(\mathcal M\) of integer moduli \(\ge M\ge2\), let \(R_{\rm keep}\) be the product of primes whose \(e_p\) are divisible by none of these moduli. Since any removed prime has \(e_p\ge M\),
\[
\log(R/R_{\rm keep})\le \frac1M\sum_{p\ {\rm removed}}e_p\log p
\le \frac{\log(abc)}M\le\frac{3X}M.
\]
This holds for arbitrarily many moduli at once. In particular, on any subsequence with \(Y/X\to\rho>0\), all growing moduli combined retain radical \(c^{\rho-o(1)}\). To retain at most \(R^\eta\), \(0\le\eta<1\), at least one modulus must be at most \(\log(abc)/[(1-\eta)Y]\). For Frey level lowering the same statement applies to the odd radical exactly. The conductor contribution at 2 can only change its logarithm by \(O(1)\), and the multiplicative valuation there uses \(2(e_2-4)\).

For the complementary logarithmic regime one has the general bound, for each \(T>1\),
\[
\#\{p:e_p\ge T\}\le
 \frac{(8/3+\epsilon)Y+O_\epsilon(1)}{\log(T+1)},\qquad
\sum_{e_p<T}e_p\log p\le TY.
\]
The first follows from \(d(abc)=\prod_p(e_p+1)\ll_\epsilon R^{8/3+\epsilon}\), and the second is exact prime-weight bookkeeping. If \(Y=o(X)\), take \(L=\log(X/Y)\) and \(T=\exp(L-\sqrt L)\). Then at most \((8/3+o(1))Y/L\) atoms carry all but \(o(X)\) of the logarithms of the three coordinates, coordinatewise. In particular, along \(R\le(\log c)^{K+o(1)}\), at most \(\lfloor 8K/3\rfloor\) atoms carry all but \(O_K(X/\log X)\) of the mass if one takes \(T=X/(\log X)^2\). This is at most eight primes at the polynomial-log scale \(K=3\), the scale of the Stewart–Yu bound. The prime 2 cannot belong to this set, since \(e_2\ll_\epsilon R^\epsilon\). Choosing a prime divisor of each of the remaining high exponents gives a bounded collection of moduli removing essentially all valuation mass at this scale. The moduli need not have any common factor, and the conclusion concerns mass rather than retained levels. [Pasten, Theorem 16.7 and Lemma 15.2](https://arxiv.org/pdf/1705.09251v4), [Stewart–Yu, *On the abc conjecture, II*](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf).

An additional bookkeeping identity records the possible effect of simultaneous prime-power tests. If \(R_m\) is the product retained by the single modulus \(m\), then
\[
 \sum_{\ell\ {\rm prime}}\sum_{r\ge1}
  (\log\ell)\log(R/R_{\ell^r})
  =\sum_{p\mid abc}(\log p)\log e_p
  \le Y\log\frac{\log(abc)}Y.
\]
The equality follows by factoring each \(e_p\) and the inequality by Jensen with weights \(\log p/Y\). It bounds total deletion across tests, and supplies no common divisor.

## An explicit model with a fixed radical deficit and dispersed exponents

Fix \(0<\delta<1\) and any prescribed positive integers \(M_j\). There exist pairwise coprime positive integers \(A_j,B_j,C_j\) with
\[
R_j=\operatorname{rad}(A_jB_jC_j)<C_j^{1-\delta},\qquad
\frac{\log R_j}{\log C_j}\to 1-\delta,
\]
and with \(A_j,B_j\sim C_j/2\), \(0<C_j-A_j-B_j=o(C_j)\), and \(A_j+B_j\equiv C_j\bmod M_j\). In these integers the exponents at the odd repeated prime atoms are pairwise coprime and all tend to infinity. A single modulus \(m\ge2\) removes at most one odd repeated atom. Any \(o(j)\) chosen moduli remove \(o(\log C_j)\) total valuation mass, and even deleting all repeated atoms removes \(o(\log R_j)\) of the radical. The deliberately positive gap makes these a model of valuation profiles and local conditions, with no claim of an exact additive identity.

### Exact target weights and prime placement

Select \(3j\) distinct primes \(\ell_i>\max(23,j)\) so large that \(U_j=(1/j)\sum_{i=1}^{3j}1/e_i<\rho_j\), with \(e_1=\ell_1^j,\ e_i=\ell_i\) for \(i>1\), and \(\rho_j=1-\delta-\frac{1-\delta}{j+2}>0\). Let
\[
\lambda_j=\frac{\rho_j-U_j}{3-U_j}>0,\qquad
w_j=\frac{1-\lambda_j}{j}.
\]
Give each of three coordinates \(j\) of the distinct repeated prime atoms \(p_i^{e_i}\), with target radical weight \(w_j/e_i\) times the logarithmic height. Add a separate exponent-one odd prime \(q_A,q_B,q_C\) to each coordinate, with target weight \(\lambda_j\). Include the fixed prime 23 to the first power in \(A\), and \(2^{4+e_1}\) in \(B\). For fixed stage \(j\), these last weights are \(O_j(1)\) in the logarithms. The exact target total radical fraction is \(3\lambda_j+(1-\lambda_j)U_j=\rho_j\).

Take a relative tolerance \(\eta_j>0\) tending to zero, and allow the height target \(Z\) to tend to infinity at fixed \(j\). Enlarge \(M_j\) to include 2 and 23, calling the larger modulus \(M\). Choose distinct \(p_i\equiv1\bmod M\) in the intervals
\([Z^{w_j/e_i},(1+\eta_j)Z^{w_j/e_i}]\).
Write \(H_A,H_B,H_C\) for the three products of these prime powers with the fixed factors 23 and \(2^{4+e_1}\) included. Put \(T_A=T_B=Z/2\) and \(T_C=(1+2\eta_j)Z\). Choose each \(q_s\) in
\([T_s/H_s,(1+\eta_j)T_s/H_s]\)
in a prescribed reduced residue class modulo \(M\), with \(s=A,B,C\). The three intervals have lower endpoints \(Z^{\lambda_j}\exp(O_j(1))\). The prime number theorem in each fixed arithmetic progression gives all of these choices when \(Z\) is large. The intervals contain more than \(3j+3\) permitted primes, which lets the choices avoid coincidences and the fixed primes and exponent primes.

The residue classes of the \(q_s\) are as follows. At odd prime powers dividing \(M\) other than 23, prescribe \((A,B,C)\equiv(1,1,2)\), dividing the fixed factors out to obtain the required \(q_s\) residues. At powers of 23, prescribe \((A,B,C)\equiv(23,1,24)\), taking \(q_A\equiv1\) and compensating for the factor of 2 in \(H_B\). At powers of 2, prescribe \((A,B,C)\equiv(1,2^{4+e_1},1+2^{4+e_1})\), taking \(q_B\equiv1\) and compensating for 23 in \(H_A\). These prescriptions are reduced residue classes for the three \(q_s\), so CRT applies. They ensure the additive congruence even if \(M\) includes high powers of 2 or 23.

The resulting pairwise coprime numbers \(s=H_s q_s\) have \(T_s\le s\le(1+\eta_j)T_s\). Thus the gap is between \(\eta_j Z\) and \((3\eta_j+2\eta_j^2)Z\). Also
\[
\log p_i=\frac{w_j}{e_i}\log Z+O_j(1),\quad
\log q_s=\lambda_j\log Z+O_j(1),\quad
\log R_j=\rho_j\log Z+O_j(1).
\]
Choose \(Z\) sufficiently large at each stage that the \(O_j(1)\) errors in the displayed logarithms are negligible compared with \((\rho-\rho_j)\log Z\), where \(\rho=1-\delta\). The radical deficit is then an exact strict inequality. The modulus \(M_j\) and its prime-power valuations can grow arbitrarily with \(j\) provided they are prescribed before this choice of \(Z\). This does not provide a modulus comparable to the chosen height.

Since the \(e_i\) are pairwise coprime, each modulus \(m\ge2\) divides at most one of the \(e_i\), and none below \(\min_i\ell_i\) divides any of them. Each removed high atom carries \(w_j\log Z+O_j(1)\) of valuation mass, and the contribution at 2 is \(O_j(1)\) before the diagonal choice. All the odd repeated atoms together have radical weight \((1-\lambda_j)U_j\log Z+O_j(1)=o(\log Z)\). Thus the same distributions defeat a common-modulus argument for odd valuations even when deletion is allowed across all the coordinates jointly.

### Checks against the scalar bounds

At fixed \(j\), the divisor product \((5+e_1)2^4\prod_i(e_i+1)\) is independent of \(Z\). The logarithmic discriminant valuation sum of a putative Frey profile is \(O(\log Z)\), with the odd multiplicative exponents exactly \(2e_p\) and the shifted exponent at 2 exactly \(2e_1\). Taking \(Z\) sufficiently large at every stage puts the divisor product, discriminant valuation product, and each fixed-prime valuation inside the quantitative Pasten and Stewart–Yu bounds, with slack. The same diagonal choice can put \(R_j\) above any fixed power of \(\log C_j\).

For every odd modulus \(\ell^r\) with a nonempty removal pattern at odd primes, at most one odd repeated prime disappears. At 2, the multiplicative valuation \(2e_1\) makes exactly the \(\ell_1^r\) tests with \(1\le r\le j\) remove that prime. The \(\ell_1^j\) test therefore has genuinely growing depth and genuinely removes 2. Yet in every test the retained level still contains the three large exponent-one primes and 23. Hence
\[
\log N=(\rho_j-o_j(1))\log Z
\]
with the error from omitting at most one \(w_j/e_i\) radical weight. In particular the level can be made arbitrarily large at fixed stage without altering the exponent modulus. The dimension of \(S_2(\Gamma_0(N))\) tends to infinity uniformly in these tests, by the squarefree genus formula and the fact that the number of primes is bounded at each fixed stage. Thus all the scalar bounds from \(\ell^r\le(\sqrt q+1)^{2\dim S_2(\Gamma_0(N))}\) for removed \(q\ne\ell\) hold, including the strongest \(q=2\) test. The exceptional shortcut when all lowered-level forms are rational does not apply: 23 is retained in every odd-\(\ell\) test, and the weight-two newform orbit at level 23 has quadratic coefficient field. [LMFDB level 23](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/23/2/a/).

This is a scalar and finite-local obstruction. It does not assert congruence to a global Hecke eigencharacter, existence of a Frey curve for the model, or a counterexample to abc. The exact equality \(a+b=c\) could add global restrictions absent from these logarithmic and local tests.

