# Forcing near-linear repeated factors along the consecutive-seed line

Fix a layer \(j\ge1\) and its monic polynomial \(f(x)\) with \(|f(c)|=|d_j|\) for \(c=2t+1\). Its degree is \(d=2^j\), it is separable and irreducible, and \(f(1)=\pm1\). For the first open squarefree case take \(j=3\) and \(f(x)=x^8-32x^6+160x^4-256x^2+128\). Fix \(\varepsilon,\eta>0\), \(K\ge1\) and \(Z\ge2\).

There is one fixed polynomial parametrization of infinitely many odd positive \(c\) such that at **every sufficiently large parameter value** at least \(K\) distinct primes \(Z<p<c^\eta\) repeat in the chosen layer and
\[
           \prod_{Z<p<c^\eta}p^{(v_p(f(c))-1)_+}\ \ge\ c^{1-\varepsilon}.
\]
Moreover, given \(\tau>0\), there is a fixed \(\beta>0\) for which at least a \(1-\tau\) lower proportion of the parameters have the same conclusions with \(c^\beta<p<c^\eta\). The selected multiplicities in this moving interval are bounded by a constant depending on the family. For every fixed \(Z\) one may additionally impose that no prime \(p\le Z\) divides any of the earlier variable layers. These are lower bounds on a sparse family. They do not determine the natural density of \(W_4=1\) or ensure that \(W_3=1\) on this family.

The latest branch's rational Padé maps force a near-quadratic repeated part in a binary cyclotomic form on special power triples. Here the output is an **integer** variable on the consecutive-seed line, and the last paragraph below explains the near-linear degree limit in this setting. [Padé argument already on the research branch](abc_dyadic_pade_power_transfer.md) · [Line polynomials and split primes](abc_consecutive_seed_w3_audit.md)

## A single polynomial with exact ramification at each prescribed factor

Choose distinct integers \(h_i\), \(1\le i\le K\), and set \(g_i(u)=f(u+h_i)\). These distinct translates of a monic irreducible polynomial are pairwise coprime. Fix an integer \(e\ge2\). In \(\mathbb Q[u]/(g_i^e)\) there is a lift \(V_i\) of \(u+h_i\) satisfying \(f(V_i)=0\bmod g_i^e\). At each step add \(g_i^l v\); the required correction \(v\bmod g_i\) is determined since \(f'(u+h_i)\) is invertible there. CRT gives \(P_0\) of degree below \(D=Kde\) with all \(K\) congruences. Put \(G=\prod_i g_i^e\) and \(P=P_0+sG\), \(s\in\mathbb Q\). Each \(g_i\) generically divides \(f(P)\) to **exactly** the exponent \(e\): the residue of \(f(P)/g_i^e\bmod g_i\) is affine in \(s\) with nonzero linear coefficient. At most one rational \(s\) per \(i\) is forbidden.

Choose \(u_0\) with \(G(u_0)\ne0\). Prescribe \(P(u_0)=b\) for an odd integer \(b\equiv1\bmod\prod_{p\le Z}p\). This allows infinitely many rational values of \(s\), including positive ones outside the finite forbidden set. The leading coefficient of \(P\) is positive, and \(\deg P=D\). On some fixed arithmetic progression \(u\equiv u_0\bmod M\), \(P(u)\) is integral and has the same residues as \(b\) at the primes up to \(Z\), by clearing the denominator of \(P\). Thus every sufficiently large output \(c=P(u)\) is an allowed positive seed total. Each earlier variable polynomial is a unit at every \(p\le Z\) by evaluation at 1.

Over \(\mathbb Q[u]\) write \(f(P)=GJ\). Each \(g_i\) is coprime to \(J\). Let \(S\) contain all primes \(\le Z\), all coefficient denominator primes, all bad reduction primes of \(f\), and all prime divisors of the nonzero resultants among the \(g_i\) and between \(g_i,J\) after clearing denominators. Enlarge \(M\) so at each \(p\in S\) the valuations \(v_p(g_i(u))=v_p(g_i(u_0))\) are fixed. Outside \(S\) the prime supports of the \(g_i(u)\) are disjoint, and every such prime satisfies
\[
                   v_p(f(P(u)))=e\,v_p(g_i(u)).
\]
Their product with excess exponents is at least a fixed positive multiple of \(\prod_i |g_i(u)|^{e-1}\asymp c^{1-1/e}\). Each \(g_i(u)\asymp c^{1/(Ke)}\) gives a prime outside \(S\) for large \(u\), and none is shared between blocks. Take \(1/e<\varepsilon\) and \(1/(Ke)<\eta\), with strict margins to absorb all fixed constants.

## A moving lower bound on the prime size

Restrict \(u\) in the progression to \(U\le u\le2U\). At any good \(p\nmid M\), \(g_i\) has at most \(d\) simple roots modulo \(p^l\) for all \(l\ge1\). Thus the mean of the sum of prime-power logarithms from \(p\le U^\alpha\) in \(|g_i(u)|\) is at most
\[
 C_d\sum_{p\le U^\alpha}\frac{\log p}{p-1}
       +O_{M,d}\bigl(U^{\alpha-1}\log U\bigr)+O_{M,f}(1)
 \ \ll_d\ \alpha\log U+O_{M,f,d}(1)
\]
for fixed \(0<\alpha<1\). All primes dividing \(M\) can be frozen at \(u_0\) as above. The counting error follows by summing \(O_M(1/U)\) per root per level and \(O_{f,d}(\log U)\) log-weight per prime. Summing over the \(K\) blocks and applying Markov shows that the total omitted mass is at most any chosen \(\delta\log U\) on a proportion at least \(1-\tau\), provided \(\alpha>0\) is small enough. If \(\delta<d/2\), every block still contributes a distinct surviving prime. The retained repeated part has log at least \((e-1)(Kd-\delta)\log U+O(1)\). Choose \(\delta\) to retain the strict \(1-\varepsilon\) inequality above. Since \(c\asymp U^D\), any \(\beta<\alpha/D\) gives the promised lower cutoff. Each retained contribution has \(e\,v_p(g_i(u))\le ed/\alpha+O(1)\). The dyadic statement implies the lower proportion in cumulative parameter intervals too, by summing dyadic intervals with a fixed margin in \(\tau\).

## The degree ceiling and a reproducible example

For every nonconstant polynomial \(P\in\mathbb Q[u]\) and every squarefree polynomial \(f\), the repeated part of \(f(P(u))\) as a **polynomial** divides \(P'(u)\) up to constants. Indeed at any root of multiplicity \(e\), \(f'\) is nonzero at its image and differentiating reduces that multiplicity by one. Thus the degree of the repeated polynomial part is at most \(\deg P-1\). This explains why persistent polynomial multiplicities here naturally yield an exponent approaching one. Integer specializations can have further accidental repeated factors.

The script constructs two disjoint exact double factors for the octic in a degree-32 parametrization and checks the polynomial identities over \(\mathbb Q\). It accepts other layers, contact orders and block counts. A smaller example is given by the familiar identity \(f((u^3-6u)/4)=f(u)^2(u^2-8)/16\) for \(f(x)=x^2-2\). Choosing \(u\equiv2\bmod4\) gives odd integral totals and fixed 2-adic loss. [Exact symbolic checks](abc_consecutive_forced_factors.py)
