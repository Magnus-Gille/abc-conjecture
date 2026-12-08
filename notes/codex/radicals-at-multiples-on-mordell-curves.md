# Radical lower bounds at every multiple of a fixed Mordell-curve index

Let \(B\in\mathbb Z\setminus\{0\}\), let \(P\) be a non-torsion rational point on \(E_B:y^2=x^3+B\), and write
\[
x(rP)=A_r/D_r^2,\qquad y(rP)=C_r/D_r^3,\qquad D_r>0,
\]
with each fraction in lowest terms. Set \(R_r=\operatorname{rad}(|A_rC_rD_r|)\). Put
\[
i_2=\mathbf 1_{-B\text{ is a rational cube}},\qquad
i_3=\mathbf 1_{B\text{ is a rational square}},\qquad
J_B(m)=\tau(m)\left(1+\frac{1+i_2}{1+v_2(m)}+\frac{1+i_3}{1+v_3(m)}\right).
\]
For every fixed integer \(m\ge1\) and every \(\epsilon>0\), all sufficiently large positive integers \(n\) satisfy
\[
R_{mn}\ge n^{2J_B(m)-\epsilon}.
\]
The threshold may depend on \(E_B,P,m,\epsilon\). The same exponent applies to the radical of the primitive positive abc triple obtained from \(A_{mn}^3+BD_{mn}^6=C_{mn}^2\) by rearranging signs and dividing the three terms by their common gcd. Taking \(m=1\) gives exponent \(6-o(1)\) generally and \(8-o(1)\) with either indicated torsion splitting. If \((m,6)=1\), the exponent is \((6+2i_2+2i_3)\tau(m)-o(1)\).

## Heights, normalization and exact-order masses

Let \(h=\widehat h_{E_B}(P)>0\), with \(h_x(P)=2\widehat h(P)+O_{E_B}(1)\). For a fixed non-torsion \(Q\) on either \(E_B\) or \(E_{-27B}\), write \(D_r(Q)\) for its denominator sequence. Canonical height and the archimedean elliptic-logarithm bound give
\[
\log D_r(Q)=\widehat h(Q)r^2+o(r^2).
\]
Indeed \(h_x(rQ)=2\log D_r(Q)+\log^+|x(rQ)|\), and the fixed-curve archimedean bound for the last term is \(O_Q(\log(2r)(\log\log(3r))^4)\). See [Streng, Corollary 3.14](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

Use the cyclic 3-isogeny \(\phi:E_B\to E_{-27B}\) with kernel \(O,(0,\pm\sqrt B)\), and let \(P'=\phi P\). Its \(x\)-coordinate is \((x^3+4B)/x^2\), and \(\widehat h(P')=3h\). For doubling on \(E_B\), the \(x\)-coordinate is \(x(x^3-8B)/(4y^2)\). Fix \(S\) containing the prime divisors of \(6BmD_{6m}(P)\). Outside \(S\) the equations have good reduction and both maps are étale. The two displayed formulas give
\[
v_qD_r(P')=v_q D_r(P)+v_q(A_r),\qquad
v_qD_{2r}(P)=v_q D_r(P)+v_q(C_r)
\quad(q\notin S).
\]
When \(q\mid D_r(P)\), the leading terms in each formula give the original denominator depth. If \(q\mid A_r\), then \(D_r,C_r\) are units and the numerator of the isogeny formula is a unit. The doubling formula works the same way if \(q\mid C_r\). The identities and the zero loci also follow from étaleness and the simple vanishing of the corresponding parameters in the kernel.

At each fixed prime \(q\), \(v_q D_r(Q)=O_{E,Q,q}(1+v_q(r))\). To see this, take a sufficiently deep formal subgroup on which the \(q\)-adic formal logarithm is an isometry, and let \(a>0\) be the order of the image of \(Q\) in its finite quotient. For indices outside \(a\mathbb Z\) the depth is bounded. For \(r=au\), multiplication by \(u\) adds \(v_q(u)\) to the depth of \(aQ\). A fixed nonminimal model changes the depth estimate by a bounded amount. The same \(O(1+v_q(r))\) bound holds for \(v_q(A_r)\) and \(v_q(C_r)\) at fixed \(q\). For \(A_r\), large positive valuation forces \(v_q(A_r^3+4BD_r^6)=v_q(4B)\) in the isogeny formula. For \(C_r\), large positive valuation forces \(3v_q(A_r)=v_q(B)\) and \(v_q(A_r^3-8BD_r^6)=v_q(9B)\) in the doubling formula, by \(A_r^3+BD_r^6=C_r^2\) and the fact that \(D_r\) is a unit. Thus the two numerator depths are bounded by the corresponding image denominator depths plus constants. Summing the good-prime identities now gives
\[
\log|A_r|=2hr^2+o(r^2),\qquad \log|C_r|=3hr^2+o(r^2).
\]

For \(q\notin S\) let \(k_q(Q)=\operatorname{ord}(\bar Q)\) and \(e_q(Q)=v_qD_{k_q(Q)}(Q)\). Set
\[
L_d(Q)=\sum_{\substack{q\notin S\\k_q(Q)=d}} e_q(Q)\log q .
\]
At odd good primes over \(\mathbb Q\), the formal-group valuation formula gives
\[
v_q D_r(Q)=
\begin{cases}e_q(Q)+v_q(r/k_q(Q)),&k_q(Q)\mid r,\\0,&k_q(Q)\nmid r.\end{cases}
\]
See [Streng, Lemma 3.4 and the discussion following Example 3.5](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf). Summing the lifting terms gives at most \(\log r\). The fixed omitted primes contribute \(O(\log(2r))\). Thus
\[
\log D_r(Q)=\sum_{d\mid r} L_d(Q)+O(\log(2r)),\qquad
L_d(Q)=\widehat h(Q)J_2(d)+o(d^2),
\]
where \(J_2(d)=d^2\prod_{\ell\mid d}(1-\ell^{-2})\). The second estimate holds along all integers: Möbius inversion of the \(o(r^2)\) error is \(o(d^2)\) by separating finitely many small divisors and using \(\sum_{r\mid d} r^2\le \zeta(2)d^2\). In particular, the lower bound \(J_2(d)\ge d^2/\zeta(2)\) supplies a good prime of exact order \(d\) for every sufficiently large \(d\).

The numbers \(A_r,C_r,D_r\) are all nonzero. A point with \(x=0\) lies in the 3-isogeny kernel, and a point with \(y=0\) is 2-torsion. The signed abc identity has no common prime outside the prime divisors of \(B\), since \(D_r\) is coprime to both numerators and any prime dividing both numerators then divides \(B\). More precisely its common gcd divides \(|B|\). Dividing by the gcd and rearranging signs therefore changes the radical by fixed factors only. At \(q\notin S\) the three supports of \(A_r,C_r,D_r\) are disjoint, and each positive valuation survives in the normalized triple, multiplied by \(3,2,6\) respectively.

## Disjoint sets with large valuation mass

Suppose \(t\to\infty\) consists of integers prime to \(6m\). At \(r=mt\), each of the following sets contributes \(\gg_{E,P,m}t^2\) to the corresponding sum of \(v_q\log q\), and the sets are pairwise disjoint.

- For every \(d\mid m\), the denominator set consists of \(q\notin S\) with \(k_q(P)=dt\). Its mass is at least \(L_{dt}(P)\).
- For every \(d\mid m\) with \(2d\nmid m\), the second-numerator set consists of \(q\notin S\) with \(k_q(P)=2dt\). Then \(mtP\) reduces to nonidentity 2-torsion. At these primes \(v_q(C_{mt})=v_qD_{2mt}(P)\), so the mass is at least \(L_{2dt}(P)\).
- For every \(d\mid m\) with \(3d\nmid m\), the first-numerator set consists of \(q\notin S\) with \((k_q(P),k_q(P'))=(3dt,dt)\). Then \(mtP\) reduces to a nonidentity element in the kernel of \(\phi\), so \(v_q(A_{mt})=v_qD_{mt}(P')\). Its mass is at least \(L_{dt}(P')-L_{dt}(P)\). In fact \(k_q(P')\) is either \(k_q(P)\) or \(k_q(P)/3\), and if both equal \(dt\), their first-hitting depths are equal by étaleness on the formal groups. The mass from those equal-order primes is at most \(L_{dt}(P)\), since that last sum can also include primes with projected order \(dt/3\). The displayed lower bound is \(2hJ_2(dt)+o(t^2)\).

For \(B=b^2\) with \(b\in\mathbb Z_{>0}\), the first-numerator set for each eligible \(d\) splits into two disjoint sets of mass \(\gg t^2\). To prove this for any fixed \(a=v_3(m)\), write a general index of that valuation as \(u=3^a s\), with \(3\nmid s\), and let \(\chi(s)\in\{1,-1\}\) be its sign modulo 3. At a prime contributing to \(A_u\), write \(k_q(P')=3^a v\) with \(v\mid s\). Then \(k_q(P)=3^{a+1}v\). If \(3^avP\) reduces to \(\delta(0,b)\), the sign of \(uP\) at \(q\) is \(\chi(s/v)\delta\), so its sign multiplied by \(\chi(s)\) is the invariant \(\chi(v)\delta\). Define \(M_\sigma(3^av)\), for \(\sigma=\pm1\), as the sum of \(e_q(P')\log q\) over primes with this exact order pair and invariant sign \(\sigma\). At a good prime the two factors in \(A_u^3=(C_u-bD_u^3)(C_u+bD_u^3)\) have disjoint supports. Therefore
\[
\frac13\log|C_u-\sigma\chi(s)bD_u^3|=\sum_{v\mid s} M_\sigma(3^av)+O(\log(2u)).
\]
The error is from fixed primes and the lifting terms \(v_q(s/v)\), which sum to at most \(\log s\). Both factors have logarithm \(3hu^2+o(u^2)\), by the upper bound from \(C_u,D_u\) and their product \(A_u^3\). Inverting for fixed \(a\) gives \(M_\sigma(3^av)=h\,3^{2a}J_2(v)+o(v^2)\). The same divisor-sum bound as above controls the errors. Apply this with \(3^av=dt\) to get the two claimed sets.

For \(B=-b^3\) with \(b\in\mathbb Z\setminus\{0\}\), the second-numerator set for each eligible \(d\) also splits into two sets of mass \(\gg t^2\). Use
\[
C_u^2=(A_u-bD_u^2)(A_u^2+bA_uD_u^2+b^2D_u^4).
\]
The factors have disjoint good-prime supports, corresponding to reduction of \(uP\) to the rational point \((b,0)\) or to one of the other two nonidentity points in \(E[2]\). They have logarithms \(2hu^2+o(u^2)\) and \(4hu^2+o(u^2)\), respectively, by the coordinate upper bounds and their product. For \(a=v_2(m)\), write \(u=2^a s\) with \(s\) odd. At a prime contributing to \(C_u\), \(k_q(P)=2^{a+1}v\) for some \(v\mid s\). Odd multiplication preserves the point of order 2, so the distinction between the two branches stays fixed from \(2^a vP\) to \(uP\). Half the logarithm of each factor is the corresponding sum over \(v\mid s\) of exact-order first-hitting denominator depths, with \(O(\log(2u))\) from lifts and fixed primes. Inversion gives the first branch mass \(h\,2^{2a}J_2(v)+o(v^2)\) and the second \(2h\,2^{2a}J_2(v)+o(v^2)\) at exact order \(2^{a+1}v\). Apply this with \(2^av=dt\).

The counts of eligible \(d\mid m\) in the last two rows are \(\tau(m)/(1+v_2(m))\) and \(\tau(m)/(1+v_3(m))\), because \(d\) must have the full valuation at that prime. This accounts for \(J_B(m)\) disjoint sets.

## Passage to every index

First, at a good prime of exact order \(d\) on \(E_B\), Hasse gives \(q\ge(\sqrt d-1)^2\). The exact-order mass above provides such a prime \(q_d\) for every sufficiently large \(d\). For \(d\mid n\) we have \(q_d\mid D_{mn}(P)\), with the \(q_d\) distinct. The sum of the logarithms of all divisors \(d\mid n\) is \(\tfrac12\tau(n)\log n\), and for the large \(d\) one has \(q_d\ge d/4\). Thus
\[
\log R_{mn}\ge \tfrac12\tau(n)\log n-\tau(n)\log4-O_{E,P,m}(1).
\]
In particular, \(R_{mn}\le n^K\) on a sequence forces bounded \(\tau(n)\) and bounded \(\Omega(n)\) there, for each fixed \(K\).

Assume the claimed bound fails along infinitely many \(n\), with \(K=2J_B(m)-\epsilon>0\). After passing to a subsequence, write each \(n\) as a product of the same number of ordered primes with multiplicity, with each \(\log p/\log n\) convergent. Take \(t\mid n\) to be the product of those prime factors whose limit is positive. The sum of the limits is 1. Hence \(\log t/\log n\to 1\) and \(P^{-}(t)\ge t^\eta\) for some fixed \(\eta>0\). In particular \((t,6m)=1\) eventually.

Every good \(q\notin S\) dividing \(A_{mt}C_{mt}D_{mt}\) also divides \(A_{mn}C_{mn}D_{mn}\). The three reduction loci are contained in \(E[2]\cup\ker\phi\), which is stable under multiplication by \(n/t\). Its order \(k_q(P)\) divides \(6mt\), and if \(k_q(P)\mid 6m\) then \(q\mid D_{6m}(P)\), already excluded. So \(k_q(P)\ge P^-(t)\ge t^\eta\), giving \(q\ge t^\eta/4\) for all sufficiently large \(t\) by Hasse. Since \(R_{mn}\le n^K\) and \(\log t\sim\log n\), only a bounded number of these moving primes can occur. Fixed primes are finite. The radical of the primitive triple at \(mt\) is at most a fixed multiple of \(R_{mn}\).

Each of the \(J_B(m)\) disjoint sets of primes at \(mt\) has mass \(\gg t^2\). Since the number of primes is bounded and \(\log q\le K\log n\), each set contains a prime with \(v_q\gg t^2/\log n\) in the normalized triple. Consequently its product of \((v_q+1)\) is at least \(n^{2J_B(m)-o(1)}\). For a primitive positive triple with bounded number of distinct prime factors, Pasten's Proposition 15.1 bounds the product of \((v_q+1)\) by \(O_{\varepsilon,\omega}(\operatorname{rad}^{1+\varepsilon})\) for any fixed \(\varepsilon>0\). Taking \(\varepsilon\) so that \(K(1+\varepsilon)<2J_B(m)\) gives a contradiction. If \(K\le0\), the claim is immediate. [Pasten, *Shimura curves and the abc conjecture*, Proposition 15.1](https://arxiv.org/pdf/1705.09251v4#page=62).

## Examples and scope

- On \(y^2=x^3+9\), \(P=(3,6)\) has \(x(2P)=-15/16\). On \(y^2=x^3+8\), \(P=(1,3)\) has \(x(2P)=-7/4\). In each case \(2P\) is nonintegral, so Lutz–Nagell implies that \(P\) is non-torsion. The first uses the rational 3-torsion splitting, and the second the rational 2-torsion root \(b=-2\).
- With either of these points, \(m=1\) gives \(R_n\ge n^{8-o(1)}\), \(m=5\) gives \(R_{5n}\ge n^{16-o(1)}\), and \(m=6\) gives \(R_{6n}\ge n^{20-o(1)}\), throughout the positive integers \(n\).
- The logarithmic height of the associated triple is asymptotic to \(6hm^2n^2\). For fixed \(m\), the bound supplies a power of this logarithmic height. An abc-quality radical lower bound would require an exponential-in-\(n^2\) estimate. No uniformity in a growing \(m\) is asserted.

