# Repeated factors and the mass outside a moving prime cutoff

Let \(a+b=c\) be primitive and positive, \(a\le b\), and let \(h=\log c\). Write \(n_{>Y}\) for the part of \(n\) at primes above \(Y\), with full multiplicities. Put \(M=(abc)_{>Y}\). Our question is how much of a large triple must come from these primes, without specifying the shape of the three integers.

## Effective pointwise estimates

For fixed \(0<\kappa<3/2\) and
\[
 Y=\kappa\frac{(\log h)\log\log h}{\log\log\log h},
\]
every sufficiently large primitive triple satisfies
\[
 \log M\ge h^{1-2\kappa/3-o(1)}. \tag{1}
\]
The log loss here is substantial: abc would follow on the squarefree-outside family from \(\log M\ge (1-o(1))h\). A stronger statement holds if two of the three outside parts have product \(\le\exp(h^\theta)\) for fixed \(\theta\ge0\) with \(\kappa+\theta<1\). The remaining coordinate \(x\) then satisfies
\[
 x_{>Y}\ge c\exp(-h^{\kappa+\theta+o(1)}).
 \tag{2}
\]
Under this second hypothesis, mild repetitions costing \(o(h)\) in the outside part of \(x\) are allowed in the full abc conclusion.

For the proof, omit any coordinate \(x\) and name the other two \(y,z\). When \(x<c\) let \(z=c\). Choose the sign of \(\xi=\pm y/z\) so \(1-\xi=\pm x/z\). The log depth at a prime \(p\le Y\) of \(x\) is exactly \(v_p(x)\log p\). If \(x<c\), add the archimedean depth \(\log(c/x)\). If \(x=c\), count just the finite depths. In both cases their total is exactly \(h-\log x_{>Y}\).

Use \(y_{>Y}/z_{>Y}\) as one generator and each prime at most \(Y\) dividing \(yz\) as another. Their signed exponents are bounded by \(O(h)\). Put \(A_x=\sum_{q\le Y,\ q\mid yz}\log(K\max(1,\log q))\) with \(K\) a sufficiently large absolute constant. Archimedean and nonarchimedean linear forms in logarithms give
\[
 h-\log x_{>Y}\ll
 (1+Y)^2\log(eY(1+h))\,
 \max(1,\log y_{>Y},\log z_{>Y})\,e^{A_x}. \tag{3}
\]
The height of the rational generator is the maximum of the two outside logs by coprimality. The factor \((1+Y)^2\) covers the number of places and the finite-place factor \(p/\log p\). The signed ratio uses a torsion factor. If all free generators are absent or the quotient is torsion the nonzero local depths are bounded directly; equal positive coordinates only occur in the bounded unit triple. [Pastén, Theorem 2.1](https://arxiv.org/pdf/2312.03566) · [Győry, Proposition 5](https://arxiv.org/pdf/1901.11289)

The sum \(W(Y)=\sum_{p\le Y}\log(K\max(1,\log p))=(1+o(1))Y\log\log Y/\log Y\) follows from the prime number theorem by partial summation. Each prime dividing the triple occurs in exactly two of the three \(A_x\). Therefore some \(A_x\le 2W(Y)/3\). If \(\log M\ge h/2\), (1) holds directly. Otherwise the left side of (3) is at least \(h/2\) for every choice of \(x\). The polynomial factors in \(Y,\log h\) cost only \(h^{o(1)}\), and \(W(Y)=(\kappa+o(1))\log h\). This gives (1). For (2) choose the specified pair of small outside parts, estimate \(A_x\le W(Y)\), and apply (3) directly.

The same estimate tests *which* small primes must occur to high powers. More generally suppose \(Y=h^{o(1)}\), \(\log M\le h^\rho\) and fix \(0<\rho,\beta<1\). In the quotient for each omitted coordinate, absorb all primes at most \(Y\) of exponent at most \(h^\beta\) into the moving rational generator. Its height is now \(\le h^\rho+O(h^\beta Y)\). Consequently for **every pair** \(y,z\),
\[
 \sum_{\substack{p\le Y,\ p\mid yz\\v_p(yz)>h^\beta}}
       \log(K\max(1,\log p))
 \ge (1-\max(\rho,\beta)-o(1))\log h.
\]
At the stated cutoff this requires total weight across the three disjoint supports at least \((3/2)(1-\max(\rho,\beta)-o(1))\log h\). It permits arbitrarily large primes beyond \(Y\), subject to the budget on \(\log M\).

## A uniform all-height count

Fix \(0<\epsilon<1\) and any finite set \(S\) of \(s\) primes. The total number of primitive positive triples at *all* heights satisfying
\[
 (abc)_{\mathrm{outside}\ S}<c^{1-\epsilon}
 \tag{4}
\]
is at most \(C_\epsilon^{s+1}\), independently of the sizes of the primes. In particular the number of fixed-deficit abc triples with all repeated prime factors at most \(Y\) is \(\le C_\epsilon^{\pi(Y)+1}\), where neither the height nor the occurring single primes have been bounded.

Indeed, take the primitive vector \((a,c)\) of height \(c\). At infinity let \(l_\infty=\log(c/a)/h\). At \(p\in S\) let \(l_p=v_p(abc)\log p/h\). Primitivity gives at most one positive valuation among the forms \(X, Z-X, Z\). Then
\[
 2+\epsilon-\frac{\log 2}{h}
 <l_\infty+\sum_{p\in S}l_p\le4,
\]
since the exponentiated left-hand sum of depths is \(bc^2/(abc)_{\mathrm{outside}\ S}\) and \(c/2\le b<c\). Choose \(m=\lceil4(s+1)/\epsilon\rceil\), round each depth down to \(k_v/m\), and fix each selected form at finite places. For \(h>4\log(2)/\epsilon\), the rounded sum exceeds \(2+\epsilon/2\). At each finite place take the selected form with exponent \(-k_p/m\) and one independent form with exponent zero. At infinity use \(X,Z\) with exponents \(1-k_\infty/m,1\). These are systems of Evertse's Theorem 2.1 in dimension two with constants one, determinants of absolute value one, at most three distinct forms of height one, local maximum exponents zero and one as required, and total exponent at most \(-\epsilon/2\).

There are at most \(3^s\binom{4m+s+1}{s+1}\le C_\epsilon^{s+1}\) systems. For each, Evertse bounds the number of exceptional lines containing all large solutions solely in terms of \(\epsilon\). A rational line contains at most one primitive point with \(0<a<c\). All heights below the theorem's threshold are bounded in terms of \(\epsilon\) alone. This proves (4). If the repeated part outside \(S\) has log loss at most \(\eta h\), the same result bounds triples with \(\operatorname{rad}(abc)<c^{1-\epsilon-\eta}\). [Evertse, conditions (2.4) and Theorem 2.1](https://arxiv.org/pdf/1008.2268) · [Bugeaud, Evertse and Győry on fixed-set parts of binary forms](https://arxiv.org/abs/1708.08290)

For each fixed deficit, (4) permits a nonconstructive, arbitrarily slowly increasing cutoff along which \((abc)_{>Y}\ge c^{1-\epsilon}\) eventually for all triples. Choose each successive height beyond all exceptions for the next finite prime set. The cardinality bound supplies no explicit last height. Neither (1) nor (4) gives the same near-linear log bound at the explicit growing cutoff in (1).
