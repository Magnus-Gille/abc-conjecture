# A radical-budget envelope on the full range

Let \(N_\lambda(H)\) count positive primitive ABC triples with \(H/2<c\le H\) and \(\operatorname{rad}(abc)\le H^\lambda\). This includes every smaller-side dyadic size and unrestricted prime factors. Summing dyadic intervals gives the same cumulative exponent for the height-relative condition \(\operatorname{rad}(abc)\le c^\lambda\). For \(0<\lambda\le1\) put
\[
G(K)=\sum_{q\;\mathrm{prime}}(K+1-q)_+,\qquad
B_K(\lambda)=\frac{3+(4G(K)-1)\lambda}{K+6G(K)},\qquad K\ge2.
\]
An exact exponent envelope, with an arbitrarily small additive epsilon in the counting exponent, is
\[
\min\!\left(
\inf_{K\ge2}B_K(\lambda),\max\left(\alpha,\frac{103}{300}+\frac{133}{600}\lambda\right),\frac{23\lambda+3}{40}
\right),
\]
where
\[
\alpha=\frac{14673152949734429057603774129214774189104825758840}
{25972730658576489980109222356775611020215606521107}
=0.564944562149\ldots.
\]
This is **strictly smaller** than \(\min(2\lambda/3,113/200)\) for every \(0<\lambda<1\). At \(\lambda=1\), the displayed bound is \(113/200\). At \(\lambda=0\), the radical cap is one and no triples qualify.

## Untruncated analytic saving

Write \(p_i\) for the total log radical mass over the three coordinates in exact layer \(i\), and \(L=\sum_i p_i\le\lambda\). Write \(D\) for the limiting count exponent and \(s=2L/3-D\ge0\). These are limits over exact-layer dyadic boxes. There are subpower many boxes, and the total mass past index \(J\) is at most \(3/(J+1)\) by the total height budget, so no mass is lost in taking convergent subsequences. One may equivalently use the finite decomposition of BBLT with error tending to zero and fixed \(J\) before the height limit.

BBLT Proposition 3.1 with all three indices equal to a fixed prime \(q\) gives
\[
\sum_{q\mid i}p_i\le 6s.
\]
Their Fourier proof works for exact layers and uses their total radical masses on the right hand side. Finite truncation incurs arbitrarily small error and all removed mass may be charged before passing to the limit. BBLT Proposition 4.1 selecting only layer one gives \(D\le\max(L-p_1,L-1)\). As \(L\le1\), a positive limiting exponent satisfies \(D\le L-p_1\). Also \(\sum i p_i\le3\), by bounding all three coordinates by \(H\). [BBLT, Propositions 3.1 and 4.1](https://arxiv.org/pdf/2410.12234v2)

For \(i\ge2\), assign \(i\) to its least prime factor \(q\). Then \((K+1-i)_+\le(K+1-q)_+\). It follows that
\[
3\ge L+\sum_{i\ge2}(i-1)p_i
\ge L+KD-\sum_{i\ge2}(K+1-i)_+p_i
\ge L+KD-6sG(K).
\]
This gives \(D\le B_K(\lambda)\), since the coefficient of \(L\) in the solved upper bound is positive. For fixed \(K\) these prime cover weights are necessary for this covering argument, since the index \(i=q\) itself requires weight at least \((K+1-q)_+\). Between consecutive breakpoints \(K=q-1\), the ratio defining \(B_K\) is fractional-linear, so one can optimize over \(K=2\) and \(K=q-1\). Its limit at infinity is the trivial bound, and for every positive \(\lambda\) choosing \(K=\lceil9/\lambda\rceil\) yields strict saving, since
\[
\frac{2\lambda}{3}-B_K(\lambda)
=\frac{(2K/3+1)\lambda-3}{K+6G(K)}>0.
\]
The prime number theorem gives \(G(K)\sim K^2/(2\log K)\). With \(K\sim a/\lambda\), the saving is asymptotic to \(\lambda^2\log(1/\lambda)(2a/3-3)/(3a^2)\), maximized at \(a=9\). If \(K\lambda\to\infty\), the normalized gain tends to zero using \(O(\lambda\log K/K)\). A positive gain requires \(K\lambda\ge9/2-o(1)\). Therefore the optimal weighted-cover gain is asymptotic to \(\lambda^2\log(1/\lambda)/81\) as \(\lambda\downarrow0\).

## Parametric rational replay

The 113/200 certificate and its inherited trees use only the primitive exact-layer bounds. Their branch rows do not depend on the radical budget. In each leaf retain its nonnegative dual multipliers and replace the right hand side of the first row \(L\le1\) by \(\lambda\). If the combined coefficient of \(D\) is \(d>0\) and the multiplier of the budget row is \(y_0\), the upper bound on that leaf is affine with slope \(y_0/d\). The usual exact residual bound for variables in \([0,1]\) is unchanged. For a certificate which bounds \(D\) using that interval directly, use its normalization with unit target and slope \(y_0\). Any certified infeasible leaf stays infeasible when the budget decreases.

The exact checker first replays the original certificates. It reconstructs all retained leaves across the three generations and verifies the upper hull of 37,799 distinct lines from 42,966 leaves, testing dominance at both endpoints of each segment. The hull is exactly \(\max(\alpha,103/300+133\lambda/600)\). In particular it is below \(113/200\) at all \(\lambda<1\). Combining this with the analytic saving yields strict improvement over both sides of the piecewise baseline. The remaining entry in the minimum is BBLT Theorem 1.2, which alone strictly beats the baseline on \((9/11,98/115)\). [BBLT, Theorem 1.2](https://arxiv.org/pdf/2410.12234v2)

From the repository root run
```sh
python3 -B notes/codex/check_radical_budget_envelope.py \
  notes/codex /tmp/abc-budget-envelope.json
python3 -B notes/codex/compare_radical_budget_bounds.py \
  /tmp/abc-budget-envelope.json
```

## Comparison and limitation

Li's reported Theorem 1.2(a) bounds at budgets \(.70,.75,.80,.85,.90\) are \(109/250,35/76,59/120,267/520,71/130\). Their monotone grid bound as stated for \(\operatorname{rad}(abc)<c^\lambda\) already beats the baseline on \((327/500,.90]\), and improves on the independently verified numbers at the listed gridpoints. The comparison script labels these rows as reported values. This replay did not audit Li's optimizer certificates. None of the bounds proved here depends on them. [Li, archived manuscript](https://zenodo.org/records/24082226)

There is no finiteness threshold at positive \(\lambda\) from this envelope. In fact the inherited low-layer relaxation has the formal feasible point \(p_1=\cdots=p_6=0\), all three tail heights one and side radical masses \(\lambda/3\), with \(D=2\lambda/3\), for \(0<\lambda\le3/8\). In that range all exact-seventh lower mass bounds vanish, and the tail-only moduli and lattice choices respect this count exponent. This is an obstruction to squeezing a saving from those six-layer constraints alone. The analytic prime cover uses more exact layers as \(\lambda\) decreases and does give a strict saving, while still giving a positive upper exponent for each fixed positive budget.
