# Padded local bounds over a fixed number field

Fix a number field \(K\) of degree \(d\). For nonzero \(a,b,c\in K\) with \(a+b=c\), let \(H=h(a:b:c)\) be the absolute logarithmic projective height. Define
\[
R=\prod_{\mathfrak p:\ (v_{\mathfrak p}(a),v_{\mathfrak p}(b),v_{\mathfrak p}(c))\text{ not all equal}}N\mathfrak p.
\]
Then, for every \(\kappa<1/(21e^2)\), effectively for all sufficiently large \(R\),
\[
H\le R^{1/3}\exp(-\kappa\log R/\log\log R).
\]
The threshold depends on \(K\) and \(\kappa\). The same assertion holds with the relative logarithmic height \(dH\), since changing by fixed factor \(d\) only affects the strict asymptotic coefficient margin. A radical weighted by ramification indices differs by a bounded factor for fixed \(K\). If using the absolute radical \(R^{1/d}\), the leading power becomes \(d/3\).

## Height and basic local estimates

Normalize \(|\cdot|_v\) as in Pastén, with complex modulus squared and \(|z|_{\mathfrak p}=(N\mathfrak p)^{-v_{\mathfrak p}(z)}\). For each coordinate \(x\) define
\[
\lambda_{x,v}=\log\frac{\max(|a|_v,|b|_v,|c|_v)}{|x|_v}.
\]
The product formula gives \(dH=\sum_v\lambda_{x,v}\) for each \(x\). At finite places the ultrametric equality implies at most one coordinate gives positive \(\lambda_{x,\mathfrak p}\), and this occurs exactly at the support of \(R\). In particular no principal common ideal is required.

When \(\lambda_{x,v}>0\), take the signed ratio \(\xi\) of the other two terms with denominator of maximal local modulus. The sign is fixed so \(|1-\xi|_v=\exp(-\lambda_{x,v})\). For example for \(x=c\) use \(\xi=-a/b\) if \(b\) is maximal. We always have \(h(\xi)\le H\) and \(|\xi|_v\le1\) at the chosen place. If any such ratio is a root of unity, the projective point (with a denominator coordinate set to 1) has other coordinates of modulus 1 and at most 2 at infinity, and at most 1 at finite places. Thus \(H\le\log 2\) and the conclusion holds for large \(R\). Assume these ratios are nontorsion.

Fix \(k\) annihilating the ideal class group, and for every prime ideal choose \(\pi_{\mathfrak q}\) generating \(\mathfrak q^k\). Balance this generator by units to have \(h(\pi_{\mathfrak q})\ll_K\log N\mathfrak q\). This follows by translating the vector of logs of its archimedean absolute values, less the constant vector \((k/d)\log N\mathfrak q\), to a bounded fundamental parallelepiped of the unit lattice in the hyperplane with sum weighted by archimedean degrees zero. Include a fixed basis of fundamental units \(\varepsilon_i\). Then
\[
\xi^k=\zeta\prod_i\varepsilon_i^{b_i}\prod_{\mathfrak q}\pi_{\mathfrak q}^{v_{\mathfrak q}(\xi)}.
\]
The latter support contains only prime ideals labelled by one of the other two coordinates. These generators are multiplicatively independent by their finite valuations and then independence of the fundamental units. The unit part has height \(O_K(H)\), since \(\sum_{\mathfrak q}|v_{\mathfrak q}(\xi)|\log N\mathfrak q\le 2dH\), and the logarithm matrix of the fixed fundamental units then gives \(|b_i|\ll_K H\). All prime-ideal exponents are likewise \(O_K(H)\). Take the further fixed power \(|\mu_K|\) if needed to remove \(\zeta\), and denote the combined exponent by \(m\). At finite places \(|\xi|_v\le1\) gives \(-\log|1-\xi|_v\le-\log|1-\xi^m|_v\) by the factorization of \(1-\xi^m\). At infinity the same comparison holds up to \(2\log m=O_K(1)\).

Apply Theorem 2.1 of Pastén to \(\xi^m\) and the indicated basis. Set \(\mathcal S_x\) to be the finite primes labelled by the other two sides. With an absolute-value normalization factor absorbed into field constants, one obtains for finite \(\mathfrak p\) with \(\lambda_{x,\mathfrak p}>0\)
\[
\lambda_{x,\mathfrak p}\ll_K \frac{N\mathfrak p}{\log N\mathfrak p}\log(3HN\mathfrak p)\prod_{\mathfrak q\in\mathcal S_x}(C_K\log N\mathfrak q),
\]
and for infinite \(v\) the estimate \(O_K(\log(3H)\prod_{\mathfrak q\in\mathcal S_x}(C_K\log N\mathfrak q))\) when \(H\ge1\). Every fixed prime ideal factor can be made at least 1. For any \(\delta>0\), the product over any subset of the support costs \(O_{K,\delta}(R^\delta)\), since there are finitely many ideals with \(C_K\log N\mathfrak q>(N\mathfrak q)^\delta\). Summing over places first gives \(H\ll_K R^2\log(3RH)\) for \(H\ge1\), hence \(\log H=O_K(\log(3R))\) (for instance \(\log H\ll\sqrt H\) gives a coarse polynomial bound).

Write \(L=\log R\), \(\ell=\log L\), \(U=L/\ell\), and assume towards contradiction \(H\ge R^{1/3}\exp(-\kappa U)\). All archimedean and all finite local contributions at \(N\mathfrak p\le R^{1/4}\) are then \(o(H)\): the sum is at most \(O_{K,\delta}(R^{1/4+\delta}L^2)\) with any fixed \(\delta<1/12\). Thus there is one large prime ideal labelled by each coordinate, and only three in total because four norms exceeding \(R^{1/4}\) cannot divide the product \(R\). Denote them \(\mathfrak p_x\), and their norms \(P_x\). Their local depths are at least \(dH/2\) when \(R\) is large. With \(T=R/(P_aP_bP_c)\), the preceding local bound then gives
\[
H^3\ll_K R L^6 T^{-1}\prod_{\mathfrak q\text{ remaining}}(C_K\log N\mathfrak q)^2\ll_K R L^6 T^{-1/2}.
\]
Each remaining prime appears in exactly two generator lists. Consequently \(\log T=O_{K,\kappa}(U)\). Uniformly in this range the remaining number of primes and the sum of their \(\log\log N\mathfrak q\) are \(o(U)\). This follows by fixing a cutoff and using that \(1/\log N\mathfrak q\) and \(\log\log N\mathfrak q/\log N\mathfrak q\) tend to zero.

## Padding with elements of height \((\log N\mathfrak q)/d+O_K(1)\)

Fix a dominant prime ideal \(\mathfrak p\), write \(P=N\mathfrak p=p^f\), and let \(n=\lfloor\lambda\log P/\log\log P\rfloor\) with \(\lambda=1/(7e^2)\). The actual rank is \(o(U)\), including the fixed unit basis, so there is room to pad. Pick enough distinct auxiliary degree-one prime ideals \(\mathfrak q\) of norm \(\ll_K n\log n\) off the original support, \(\mathfrak p\), and a fixed finite set. Their effective supply follows by taking one ideal per rational prime splitting completely in the normal closure of \(K\) and applying effective Chebotarev. For each select a nonzero \(\gamma_{\mathfrak q}\in\mathfrak q\) using a Minkowski box with ordinary complex and real absolute values at most \(C_K(N\mathfrak q)^{1/d}\). The covolume of the embedded ideal is a fixed field constant times \(N\mathfrak q\). Hence
\[
h(\gamma_{\mathfrak q})\le\frac1d\log N\mathfrak q+O_K(1),\qquad (\gamma_{\mathfrak q})=\mathfrak q\mathfrak r_{\mathfrak q},\quad N\mathfrak r_{\mathfrak q}\ll_K1.
\]
Choose the fixed excluded primes to encompass all possible residual prime divisors. Each \(\gamma_{\mathfrak q}\) is a local unit at \(\mathfrak p\), whose norm tends to infinity; valuations at the auxiliary primes prove their independence from each other and the original generators. Divide one original generator by the product of the auxiliary elements and give each newly included element the same coefficient as that original generator. This is an invertible monomial change of the extended basis and preserves the local form and independence. The changed original generator has height \(O_K(L)\) by the triangle inequality and \(n\log\log P=O(L)\). All original heights after this change have product \(\exp(o(U))\). Each dummy height is \(\le d^{-1}(\log\log P+O_K(1))\), with the leading \(d^{-1}\) important.

Stewart's 2013 Lemma 3.1 applies to these multiplicatively independent \(\mathfrak p\)-adic units. For large \(R\), the rational \(p\) below \(\mathfrak p\) is larger than 5 and unramified. The coefficient is bounded by a field-dependent polynomial in \(n,\log P,\log B\), times
\[
\left(7e d\frac{p-1}{p-2}\right)^n
\max\left(P\left(\frac n{\log P}\right)^n,e^n\log P\right)\prod_j h(\alpha_j).
\]
Here we used \(\delta\ge1\) in Stewart's first branch, and included the \(\log P\) converting the valuation to local depth. All polynomial factors are \(\exp(o(U))\) because \(\log B=O_K(L)\). The first branch exceeds the second for these \(n\), since its logarithm is \((1-o(1))\log P\) and the second has logarithm \(o(\log P)\). The dummy heights cancel the \(d^n\) up to \(\exp(o(U))\); replacing their actual count \(n-r\) by \(n\) in the upper bound only increases it for large \(P\). As \(7e\lambda=e^{-1}\), we obtain
\[
\log \lambda_{x,\mathfrak p_x}\le \log P_x-\lambda\frac{\log P_x}{\log\log P_x}+o(U).
\]
Errors are uniform for \(L/4\le\log P_x\le L\). Summing at the three places, \(\sum_x\log P_x=L-\log T\) and \(\log\log P_x=\ell+O(1)\), gives \(\log H\le L/3-(\lambda/3)U+o(U)\), a contradiction. Effectivity follows from the finite field constants above and from an effective fixed-field lower bound for the required Chebotarev class.

## Additional saving for conjugate-symmetric imaginary-quadratic triples

Suppose \(K\) is fixed imaginary quadratic and the triple has the form \(a+\bar a=c\in\mathbb Q^\times\). With the same projective definitions one obtains \(H\le R^{1/4}\exp(-\kappa U)\) for \(\kappa<1/(28e^2)\) effectively for large \(R\). The coefficient improves to \(3/(56e^2)\) if the sole dominant rational prime on \(c\), as identified below, is inert. Complex conjugation permutes the three labels and leaves the common fractional ideal fixed. Away from the finitely many ramified rational primes, each rational prime in the radical contributes \(p^2\) and is of exactly one of two types. A prime on the \(a,\bar a\) type is split, one ideal on each side. A prime of the \(c\) type is either split with both places labelled by \(c\), or inert with its one place labelled by \(c\). This follows because at each place at most one label carries positive projective valuation, and conjugation fixes \(c\). This classification requires no choice of a coprime generator.

At a split place the first local bounds already cost the rational prime \(p\) times polynomial and generator factors. At an inert \(\mathfrak p\) on \(c\), the ratio \(\xi=-a/\bar a\) has norm 1, and its finite valuations are opposed on split pairs and zero at inert or ramified places. After raising to a fixed power, it is a product of unit-norm generators \(\pi_{\mathfrak q}/\bar\pi_{\mathfrak q}\), one per split pair of its support, with no remaining torsion. Their heights are \(O_K(\log N\mathfrak q)\) and the coefficients are \(O_K(H)\). Use Yu's Lemma 9.3, with the saturated residue index of (1.6). The auxiliary saturated elements in (1.6) have powers in the group generated by the original elements and a root of unity, so they also have norm 1: field norms are positive in an imaginary quadratic field. Their reductions, and the reduction of the specified root of unity, lie in the order \(p+1\) norm kernel in \(\mathbb F_{p^2}^*\). Thus \(\delta\ge p-1\), and \(p^2/\delta\ll p\) in its first branch. In the exceptional rank-one case one can append a single norm-one auxiliary with fixed small-prime support norm outside the original split pair and \(\mathfrak p\), taking the first eligible among finitely many choices. Rank zero is the previous torsion case.

Without padding further, whenever \(p\ge R^{1/10}\) the actual rank is \(O(L/\ell)\). The factor \((C_K n/\log P)^n\) is at most 1 for large \(R\), and the second branch multiplied by its exponential rank prefactor is \(\exp(O_K(L/\ell))\ll p\), so the estimate at an inert prime is
\[
\lambda_{c,\mathfrak p}\ll_K p L^{O(1)}\prod_{\mathfrak q}(C_K\log N\mathfrak q)
\]
with the product over its norm-one basis's original support, allowing constant factors from a rank-one dummy. The same estimate holds at split places by Pastén. At \(p<R^{1/10}\) the general estimate costs \(p^2\le R^{1/5}\) times \(R^\delta L^{O(1)}\). Together, all places over \(p\le R^{1/5}\) and all archimedean places have negligible combined contribution under \(H\ge R^{1/4}\exp(-\kappa U)\). Thus there is a rational prime \(q>R^{1/5}\) labelled by \(a,\bar a\) and another \(p>R^{1/5}\) labelled by \(c\); there are no more since the product of their squares divides \(R\). The single place on \(a\) above \(q\) and at least one place on \(c\) above \(p\) have depths \(\gg H\). The refined local bounds multiplied for these two places give, with \(T=R/(p^2q^2)\),
\[
H^2\ll_K R^{1/2} L^{O(1)}T^{-1/2+1/4}.
\]
This follows by paying the two dominant primes' possible generator heights in powers of \(L\) and bounding the remainder's generator product by \(T^{1/4}\) through the same finite-exception argument. Therefore \(\log T=O(U)\). Also \(\log p,\log q\ge (1/4-o(1))L\), from those local bounds individually, and \(\log p+\log q=(L-\log T)/2\).

At split places pad as in the main proof. At inert \(\mathfrak p\) over \(p\), instead pad with \(\gamma_{\mathfrak q}/\bar\gamma_{\mathfrak q}\) using one orientation from each auxiliary rational split-prime pair. These have absolute value 1 at infinity, finite prime pair valuations \(1,-1\) at the chosen split pair, and bounded extra valuations at fixed prime ideals. Their heights are \(\frac12\log N\mathfrak q+O_K(1)\), and independence follows by taking valuations at the exclusive auxiliary places. Their norms are 1, so the bound \(\delta\ge p-1\) continues to hold after padding. The padded inert bound is then \(\log\lambda_{c,\mathfrak p}\le\log p-2\lambda\log p/\log\log p+o(U)\), since \(\log P=2\log p\) in the optimal choice of rank. At a split place the same assertion holds with \(\lambda\) in place of \(2\lambda\). Combining the two dominant local bounds gives the stated saving \(\lambda/4\) unconditionally in this conjugate-symmetric family, and \(3\lambda/8\) when the dominant \(c\)-prime is inert. The notation \(\lambda=1/(7e^2)\) refers to the rank optimization coefficient, separately from local depths \(\lambda_{x,v}\).

## A direct norm-form application

For fixed squarefree \(D>0\) and coprime integers \(x,y\) with \(xy\ne0\), use \((x+y\sqrt{-D})+(x-y\sqrt{-D})=2x\). Put \(r=\operatorname{rad}(x(x^2+Dy^2))\). Outside the fixed primes over \(2D\), all rational primes dividing \(x^2+Dy^2\) split, and no ideal over such a prime divides both conjugate factors. Primes dividing \(x\) do not divide the norm away from \(2D\), by coprimality. Thus \(R\asymp_D r^2\). The common ideal divides \((2\sqrt{-D})\), as follows by combining \(2x\) and \(2y\sqrt{-D}\) with Bézout for \(x,y\). Hence \(H=\log\max(|x|,|y|)+O_D(1)\). The symmetric bound gives
\[
\log\max(|x|,|y|)\ll_{D,\kappa}r^{1/2}\exp(-\kappa\log r/\log\log r),\qquad \kappa<1/(14e^2).
\]
For example \((3+4i)+(3-4i)=6\) has \(R=2\cdot3^2\cdot5^2=450\). The two ideals over 5 are labelled by the distinct conjugates because \(3+4i=(2+i)^2\), and the inert prime over 3 is labelled by 6. The complex place contributes \(2\log(6/5)\) to the depth of either conjugate and the finite place over 5 contributes \(2\log 5\), verifying the common total depth \(2\log 6\).

The local estimates use the normalized prime-ideal absolute value from Pastén. In the inert norm-one case the residue index in Yu's formula applies to the basis specified in (1.6). The fixed-field supply of split primes follows from effective Chebotarev. [Pastén, Theorem 2.1](https://arxiv.org/html/2312.03566) · [Stewart, Lemma 3.1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf) · [Yu, §1.1 and Lemma 9.3](https://doi.org/10.1007/s11511-013-0106-x) · [Thorner–Zaman](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf) · [Győry's fixed-field bound](https://doi.org/10.5486/PMD.2022.9431)
