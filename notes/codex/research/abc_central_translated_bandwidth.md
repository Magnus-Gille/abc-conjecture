# The square-root translation scale on all central first roots

Research pass, 3 December 2026. Fix the octic $h(c)=c^8-32c^6+160c^4-256c^2+128$ and consider every odd $X<c\le2X$ and prime $p\mid h(c)$ in a fixed band $aX^2\le p\le bX^2$. Put $P=X^2$ and let $N$ be the number of these pairs. The elementary per-input factor bound gives $N=O(X)$. Write $r=h(c)/p\bmod p$ and $k=-r/h'(c)\bmod p$. The question of a central square is whether $k=0$ at the original seed.

The previous [trace note](abc_central_trace_fingerprint.md) showed arithmetic equidistribution on a moving seven-dimensional coset when one such seed is replaced by $c_m=c+2mp$, $0\le m<M$, with $p^{7/8}=o(M)$ and $M=o(p)$. Here we shorten that scale to $P^{1/2}=X$ after summing over the actual central first roots, with normalization by $X$. An explicit low-frequency character prevents the uniform saving from being extended to shorter translations. This character exists at every individual first pair; it requires no distribution assumption about the Hensel digits.

## Bounded multiplicities and a mean-square estimate

The field $K=\mathbf Q(\zeta_{32})^+$ has generator $\alpha=2\cos(\pi/16)$ and another integral generator $\theta=2/\alpha$, with $h(\theta)=0$. Every first pair gives the degree-one reduction at which $\theta\mapsto c$ and $\alpha\mapsto a=2/c\bmod p$. Write $b_0=1$, $b_j=B_j$, where $B_0=2$, $B_1(T)=T$, $B_{j+1}=TB_j-B_{j-1}$. These eight field elements are an integral lattice basis of $\mathbf Z[\alpha]$.

For any fixed nonrational $\eta\in\mathbf Z[\alpha]$, let $d_{c,p}$ be its least absolute residue at this prime. **Each fixed signed integer $d$ occurs $O_{\eta,a,b}(1)$ times** as $d_{c,p}$ in the entire dyadic sample. Indeed $p\mid\mathrm N_{K/\mathbf Q}(\eta-d)$. The norm is a nonzero integer of size $O_\eta((1+P)^8)$ for every permissible $d$, so it has boundedly many prime factors exceeding $aP$. At each such prime there are at most eight possible positive seeds since $2X<p$ for large $X$. Also $d=0$ occurs at no sufficiently large prime by the same norm argument. No distribution or prime-number-theorem estimate is needed.

For $1\le M\le P$ set $A_M(t)=M^{-1}\sum_{m=0}^{M-1}\exp(2\pi i mt)$. The geometric bound gives
$$
 \sum_{(c,p)} |A_M(d_{c,p}/p)|^2
 \ll_\eta \sum_{1\le u\ll P}\min(1,P^2/(M^2u^2))
 \ll_\eta P/M.
$$
This bounds the signed mode sum by $O_\eta(\sqrt{NP/M})$, even with arbitrary unit-modulus phases multiplying the individual row averages. The distinction between normalizations matters: this is $o(X)$ when $M/X\to\infty$, and is $o(N)$ when $MN/P\to\infty$. No asymptotic lower bound for $N$ is assumed.

In the raw chart $\mathbf x_m=(r+2mh'(c))\mathbf b(a)/p$, a fixed character $\mathbf v$ uses $\eta=2h'(\theta)\sum_j v_j b_j(\alpha)$. The earlier identity $h'(\theta)U(\alpha)=-1024$ for $U=B_1+5B_3+9B_5+5B_7$ shows that $\eta$ is rational precisely on integer multiples of $\mathbf u=(0,1,0,5,0,9,0,5)$. For these modes the arithmetic progression changes its phase by $O_{\mathbf v}(M/P)$. Consequently, for any fixed trigonometric polynomial, the **sum** of its arithmetic translation averages differs from the sum of its Haar means on the corresponding cosets $\mathbf u\cdot\mathbf x=1024k/p\pmod1$ by
$$
 O_T\left(\sqrt{NP/M}+NM/P\right).
$$
The polynomial chart multiplies $\mathbf x_m$ by $c^7\bmod p$ and has the analogous estimate on the earlier coset with primitive normal $(208,0,247,0,292,0,215,0)$. For the slowly growing multipliers $c^{t(p)}$ one needs an additional multiplicity argument if $t$ varies by prime. Taking $t=t(X)$ **constant on each dyadic shell**, with $t\to\infty$ and $t=o(\log X)$, suffices: for every fixed nonzero mode, $2h'(\theta)\theta^t\sum v_jb_j(\alpha)$ is eventually nonrational and has conjugates $P^{o(1)}$. Its norm after subtracting $d$ is then at most $P^{8+o(1)}$ uniformly. This gives the same mean-square estimate with no resonant term, hence the full eight-dimensional Haar mean up to $o(X)$ when $M/X\to\infty$. If $t(p)$ takes $L$ distinct values on one shell, the same cost is multiplied by $L$ in the squared estimate; dropping that factor would need justification.

## Positive triangular translation weights

For a fixed trigonometric polynomial there is a stronger aggregate estimate if one changes the arithmetic window. Average over $m=u-v$ with $u,v$ independent uniform integers in $[0,M)$. This is an exact deterministic average with triangular weights on signed translates $c+2mp$. Every character with slope $d$ is multiplied by $|A_M(d/p)|^2$. The total absolute contribution of all nonrational-slope rows for any one fixed character is therefore $O(P/M)$, including arbitrary initial phases. If the character has a rational slope $d$ it is a fixed integer; symmetry gives
$$
 0\le1-|A_M(d/p)|^2\le2\pi^2 d^2\,\mathbf E[(u-v)^2]/p^2
       =\pi^2d^2(M^2-1)/(3p^2).
$$
Thus the discrepancy from the sum of the **original** coset means is $O_T(P/M+N(M/P)^2)$. Choosing $M=\lfloor P/\lceil N^{1/3}\rceil\rfloor$ makes it $O_T(N^{1/3})$ for $N\ge1$. This gives a normalized $O_T(N^{-2/3})$ bound whenever $N$ tends to infinity, without a lower estimate relating $N$ to $X$. If only nonnegative translates in a short one-sided window are required, average instead over $u+v$. The nonresonant factors have the same magnitudes, whereas the frozen coset drift is $O_T(NM/P)$, giving $O_T(\sqrt N)$ at $M\asymp P/\sqrt N$. Signed averaging also has a positive-seed representation by reducing $m$ modulo $p$ in each row, at the cost of allowing representatives as high as $p-1$.

The original seed has only $1/M$ of the symmetric triangular weight. These discrepancy estimates concern averages and provide no upper bound for the number of unshifted square hits. Raw rational slopes such as $-2048$ can have large finite drift despite their fixed implied constant. Run `python3 -B abc_central_tangent_bandwidth.py --adaptive` to see the shell-dependent drifts and rigorous energy upper bounds, including a direct check of the triangular character formula at small moduli.

For the largest sampled shell $N=13{,}124$, $M=45{,}812{,}984{,}490$. The largest of seven rigorously bounded nonresonant energy sums in the Hensel coordinates was at most $4.60810\cdot10^{-7}$. In the same window the observed aggregate resonant attenuation $\sum(1-|A_M|^2)$ was $162.0698$ at slope $-2$ and $13{,}123.8045$ at slope $-2048$. The raw slope is almost entirely attenuated at this finite height; the asymptotic fixed-character estimate must retain its slope-dependent constant.

## A low-frequency obstruction on every first root

Set $V_1=B_2+4B_4+5B_6$. The ordinary polynomial identity $T V_1(T)=U(T)$ gives $\theta U(\alpha)/2=V_1(\alpha)$. It follows that
$$
 2h'(\theta)V_1(\alpha)=-1024\theta,\qquad
 r V_1(a)=512 c k\pmod p.
$$
This fixed nonresonant mode, of maximum coordinate frequency five, has translation-step residue $-1024c$. Its average magnitude tends uniformly to one on every actual first pair when $M=o(X)$. Haar measure on the seven-dimensional coset gives it mean zero. Thus shorter arithmetic translations cannot give small per-row or small normalized-by-$N$ mean-square error for every fixed mode. No lower bound for $N/X$ follows. More generally the full lattice of modes for which $2h'(\theta)\sum v_jb_j(\alpha)$ is affine in $\theta$ is generated by $U,V_1$: division by $2h'(\theta)$ gives their rational span, and the two disjoint supports are primitive. Both affine modes are effectively frozen in short windows. At $M\asymp X$ the second one has a nontrivial, explicitly computable geometric factor depending on $Mc/p$.

For numerical resolution we also use the Hensel correction directly via the eight phases $c^jk/p$, $0\le j\le7$. Translation subtracts $2mc^j/p$, so the slope is $-2c^j$ with no large fixed multiplier. Every $j\ge1$ has nonrational field value $-2\theta^j$ since the conjugates of $\theta$ have distinct absolute values except for opposite pairs. Each of these slopes satisfies the same bounded-multiplicity argument. For $j=1$ the centered-progression inequality $\cos t\ge1-t^2/2$ gives
$$
 |A_M(-2c/p)|\ge1-\pi^2(M^2-1)(2c)^2/(6p^2).
$$
With $M=X/64$, $X^2\le p$ and $c\le2X$ this is greater than 0.9934 on the full sample, for every possible original digit $k$.

## What the actual third digit does

Let $a_0+pa_1$ be the canonical residue in $[0,p^2)$ with $p^3\mid h(c+2p(a_0+pa_1))$. Writing $q=h(c)/p$ gives the independent identities
$$
 a_0=-q/(2h'(c))\bmod p,\qquad
 \frac{h(c+2pa_0)}{p^2}\equiv
 \frac{q+2a_0 h'(c)}p+2a_0^2h''(c)\pmod p .
$$
The cleared low-mode derivative identity and the second-order carry divisibility are [checked in Lean 4.34.1](CentralTranslationCarry.lean). This verification uses only commutative-ring algebra and the displayed hypotheses.

The second digit $a_1$ is the negative of that residue divided by $2h'(c)$ modulo $p$. At $c_s=c+2ps$ the entire address becomes $a_0+pa_1-s\bmod p^2$ by uniqueness. For $0\le s<p$ the first digit sweeps all residues once, yet the next digit equals $a_1$ for exactly $a_0+1$ starts and $a_1-1\bmod p$ for the remaining $p-a_0-1$. Its first Fourier coefficient has magnitude at least $\cos(\pi/p)$ even for the full sweep. These are the digits of real polynomial values. Treating the third digits from these translations as independent trials would give the wrong answer.

## Finite replay

[Reproduce the 41,061-pair diagnostics](abc_central_tangent_bandwidth.py) with `python3 -B abc_central_tangent_bandwidth.py --all-cells`. It rechecks the input ledgers and primality, constructs the square and cube roots and verifies both Taylor and direct congruences, including the exact carry from five translation positions at each pair. The table shows sums of squared geometric averages over *all* pairs. For $j=0$ the energy remains almost 41,061 across all these window lengths.

| window $M$ | linear slope $j=1$ | quadratic $j=2$ | cubic $j=3$ |
|---|---:|---:|---:|
| $X/64$ | 40,936.028 | 13.668105 | 9.851268 |
| $X$ | 1,031.2357 | 0.6006560 | 0.0077297 |
| $16X$ | 4.426751 | 0.00241548 | 0.00004217 |
| $256X$ | 0.0172966 | 0.000001986 | 0.000000142 |

For $M=16X$ the independent integer upper bounds for the three displayed energies are 21.8070645, 0.0063450 and 0.0001686. They use the minimum of 1 and $p^2/(4M^2|d|^2)$, adding each row after upward rounding to a fixed $2^{-52}$ grid. At $M=X$ one first pair $(c,p)=(466003,144772455071)$ alone contributes 0.5546696 of the quadratic energy 0.6006560. Thus a fieldwise bound or a single Gaussian variance fit can conceal substantial leverage from individual rows. The program also prints the original phase-weighted complex amplitudes against each row's own predicted variance under independent uniform digits. Their numerical standardization assumes row independence only in that reference model.

Across distinct first pairs, 1,285 first digits $a_0$ and 1,320 subsequent digits $a_1$ were within circular radius $1/64$; 38 passed both cuts, compared with 40.09863 under two independent uniform digits per pair. In the actual $M=X$ translations at every row the chosen first digit never wrapped inside the window, so the subsequent digit was constant throughout each such window. The independent starting-digit model predicts only 0.106206 rows with a carry. These are checks on precisely specified finite windows. The averaged estimate and the observed absence of squares together leave the arithmetic digit at the original unshifted seed undetermined asymptotically.
