# Exact-layer bounds for three powerful summands

Fix an integer \(m\ge4\) and a finite set of primes \(S\). Let \(N_{m,S}(X)\) count positive primitive triples \(a+b=c\le X\) such that every nonzero valuation outside \(S\) is at least \(m\). If \(J>m\) is an integer and one has a nonnegative weighted divisibility cover
\[
\sum_{q\mid i}w_q\ge J-i\qquad(m\le i<J),
\qquad q\ge2,quad G=\sum_q w_q\le J/4,
\]
then
\[
N_{m,S}(X)\ll_{m,S,J,\epsilon}X^{2/J+\epsilon}.
\]
In particular, choosing all integers \(q=m,\ldots,J-1\) with \(w_q=J-q\), one may take
\[
J=m+\left\lfloor\frac{\sqrt{1+8m}-1}{4}\right\rfloor.
\]
This beats \(2/m\) for every \(m\ge4\). For every fixed \(c<1/\sqrt8\), sufficiently large \(m\) also allow
\[
J=m+\lfloor c\sqrt{m\log m}\rfloor.
\]
Thus the saving in the exponent is at least \((1/\sqrt2-o(1))\sqrt{\log m}/m^{3/2}\) as \(m\to\infty\). The constants in the height estimate may depend on \(m\). Browning–Verzobio's Theorem 1.1 for three equally powerful summands saves \(m^{-2}+O(m^{-5/2})\) for large \(m\) in the case without exceptional primes. The new estimates address the equal-threshold case and do not replace their unequal-threshold or uniform surface results. [Browning–Verzobio, Theorem 1.1](https://arxiv.org/pdf/2608.24512)

## The counting inequality

Fix every valuation at \(S\); their choices cost a power of \(\log X\) for fixed \(S\). Choose a fixed cutoff \(K'\ge J\) and fix the complete product of prime powers of exponent greater than \(K'\) on each side. Their radicals are at most \(X^{1/(K'+1)}\) each. For a fixed radical, there are \(X^{o(1)}\) assignments of exponents with total \(O(\log X)\), by stars and bars and \(\omega(n)\ll\log X/\log\log X\). The cost of fixing all three tails is at most \(X^{3/(K'+1)+o(1)}\), which can be made smaller than any specified exponent allowance. Bin the remaining exact-layer roots dyadically, a polylogarithmic cost for fixed \(K'\).

Let \(p_i\) be the sum of the radical masses in exact layer \(i\) over the three sides in one such box. Then \(p_i=0\) for \(i<m\), \(L=\sum p_i\) and \(\sum i p_i\le3+o(1)\). Let \(D\) be the limiting exponent of the number of solutions in the box. Fixing the variables of any two sides fixes the third side, so \(D\le2L/3\). Define \(s=2L/3-D\).

BBLT Proposition 3.1 gives \(\sum_{q\mid i}p_i\le6s\) for any fixed \(q\ge2\), including composite \(q\). Their proof applies with the fixed \(S\) and tail portions as coefficients. Here is the relevant fourth-moment calculation so the coefficient sizes are explicit. On one side write \(A\) for the product of all root-range lengths and \(P\) for the product at indices divisible by \(q\). The exponential sum over that side has second moment at most \(A X^{o(1)}\) by divisor multiplicity. Apply Cauchy–Schwarz over the other \(A/P\) variables once in its fourth moment. After orthogonality, a nonzero difference of two complete products forces the outside product to divide that difference, and leaves an equation \(u^q-v^q=d\ne0\). There are \(X^{o(1)}\) pairs \(u,v\): \(u-v\) divides \(d\), and each nonzero shift gives at most one positive root pair by monotonicity. The zero difference has the same total bound by divisor multiplicity. Thus the fourth moment is at most \(A^3P^{-1}X^{o(1)}\). A fixed coefficient on the side cancels from both moment equalities, regardless of its size. Cauchy–Schwarz between the second and fourth moments and Hölder over the three sides give the claimed inequality. [BBLT, Proposition 3.1](https://arxiv.org/pdf/2410.12234v2)

The weighted divisibility cover now gives
\[
3\ge\sum_i i p_i
\ge JL-\sum_{m\le i<J}(J-i)p_i
\ge JL-6Gs.
\]
Consequently
\[
D\le\min\left(\frac{2L}{3},\ \frac1{2G}+\left(\frac23-\frac J{6G}\right)L\right).
\]
If \(G\le J/4\), the second affine function is nonincreasing, and the maximum of the minimum is the intersection at \(L=3/J\), \(D=2/J\). Finite-height errors and the tail fixing cost are absorbed into epsilon. In the all-integer cover \(G=(J-m)(J-m+1)/2\), giving the stated explicit choice.

## Prime cover and the large threshold

Put \(\Delta=J-m\). Give every prime \(q\le\sqrt J\) weight \(\Delta\), and every prime \(m\le q<J\) weight \(J-q\). Composite indices below \(J\) have a prime divisor at most \(\sqrt J\). Prime indices are covered by their exact own weight. Thus for large \(m\), when the two prime ranges are disjoint,
\[
G=\Delta\pi(\sqrt J)+\sum_{m\le q<J}(J-q).
\]
The second term is \(\int_m^J(\pi(t)-\pi(m^-))dt\), with consistent endpoint conventions. Montgomery–Vaughan's Brun–Titchmarsh bound gives \((1+o(1))\Delta^2/\log\Delta\) as an upper bound. The prime number theorem bounds the first term by \(O(\Delta\sqrt m/\log m)\). Taking \(\Delta=\lfloor c\sqrt{m\log m}\rfloor\) gives \(G\le(2c^2+o(1))m\), which is below \(J/4\) when \(c<1/\sqrt8\). Expanding \(2/J\) proves the claimed saving. [Montgomery–Vaughan, The large sieve](https://doi.org/10.1112/S0025579300004708)

There is a formal obstruction to improving this saving scale using only the full collection of Fourier rows, trivial count, and weight budget. For infinitely many \(m\), averaging the prime number theorem gives \(k\gg\sqrt{m/\log m}\) distinct prime indices in an interval \([m,m+O(\sqrt{m\log m})]\). For example partition \([M,2M]\) into intervals of length \(\asymp\sqrt{M\log M}\) and use the interval with at least the average prime count. If \(\bar\ell\) is the mean of its prime indices, assign mass \(1/(k\bar\ell)\) to each index on each side. Then each side has height weight one, and each Fourier divisor captures at most one index per side. The formal exponent \(D=2/\bar\ell-1/(2k\bar\ell)\) obeys every Fourier row and is \(2/m-O(\sqrt{\log m}/m^{3/2})\). This is only a relaxation example, with no asserted integer solutions.

## Finiteness distinction

For Darmon exact multiples, more generally suppose the nonzero outside-\(S\) valuations on coordinate \(i\) are divisible by \(d_i\), where the signature \((d_1,d_2,d_3)\) belongs to a fixed finite set of signatures with \(1/d_1+1/d_2+1/d_3<1\). Absorbing the residues of the \(S\)-valuations into finitely many coefficients gives finitely many equations \(Ax^{d_1}+By^{d_2}=Cz^{d_3}\). The primitive solution set of each is finite by Darmon–Granville, hence so is their union. In particular the exact multiplicity condition \((m,m,m)\) is finite even with fixed exceptional primes. A fixed prime support on all three coordinates is also finite by the ordinary \(S\)-unit theorem. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)

The Campana condition permits every exponent at least \(m\), regardless of divisibility, so it does not reduce to those finitely many signatures. The full finiteness assertion is predicted by ABC, since the radical is at most a fixed constant times \(c^{3/m}\). Browning–Verzobio explicitly leave that finiteness problem open. The exponent bounds here also remain positive for every fixed threshold. [Browning–Verzobio, Introduction](https://arxiv.org/pdf/2608.24512)

## When the threshold grows with the height

Suppose every prime in \(abc\), including 2, has valuation at least \(m\). Put \(h=\log c\), \(l=\log h\) and \(w=\log l\). Then, as \(c\to\infty\),
\[
 m\le \left(\frac{20}{3}+o(1)\right)\frac{h\,w}{l^2}.
\]
For \(a=1\) or \(b=1\), the constant improves to \(19/6\). These are bounds uniform in the threshold, whereas the preceding counting estimate fixes the threshold.

Write \(\gamma=ml^2/(hw)\), \(Y_i=\log\operatorname{rad}(i)\), \(Y=\sum_iY_i\), \(z_i=\omega(i)w/l\) and \(Z=z_a+z_b+z_c\). It suffices to work on sequences on which \(\gamma\) is bounded below by a positive constant. Since \(m\le h/\log 2\), we have \(\log m=l+O(w)\), and \(Y_i\le h/m\) on every side. Pastén's product bound gives \(\sum_{p\mid abc}\log v_p(abc)\le(8/3+o(1))Y\), since \(Y\to\infty\) on such a sequence. In fact the same bound with a fixed implied constant already forces \(Y\to\infty\) as \(v_2(abc)\to\infty\). It follows that \(Z\le (8+o(1))/\gamma\). [Pastén, Theorem 2.5](https://arxiv.org/pdf/2312.03566)

For \(p\mid i\), apply Pastén's local logarithm inequality to the signed ratio of the two other coordinates, using their \(k\) distinct primes as generators modulo torsion. For \(c>2\) we have \(1\le k=O(l/w)\). The product of generator heights is at most \((Y/k)^k\) by arithmetic-geometric mean. Since \(Y=O(l^2/w)\), taking logarithms gives
\[
 \log m\le\log v_p(i)
 \le \log p+k\log(CY/k)+O(w)
 \le \log p+kw+O(l/w+w).
\]
Indeed \(k\log((l/w)/k)\le l/(ew)\), uniformly in \(k\). Therefore \(1\le(\log p)/l+Z-z_i+o(1)\), including at \(p=2\). [Pastén, Theorem 2.1(ii)](https://arxiv.org/pdf/2312.03566)

At 2 this gives \(z_{i_1}+z_{i_2}\ge1-o(1)\) for the two odd sides. Select the larger, say \(z_i\ge1/2-o(1)\). Its least prime satisfies \((\log p)/l\le Y_i/(\omega(i)l)\le1/(\gamma z_i)\). Thus
\[
 Z\ge 1+z_i-\frac1{\gamma z_i}-o(1)
   \ge\frac32-\frac2\gamma-o(1).
\]
Combining with the upper bound on \(Z\) first bounds \(\gamma\) and then gives \(\gamma\le20/3+o(1)\). With a unit side the sole other odd side satisfies \(z_i\ge1-o(1)\), while \(Y\le 2h/m\). The bounds become \(Z\ge2-1/\gamma-o(1)\) and \(Z\le(16/3+o(1))/\gamma\), proving the second constant.
