# The first octic lift through small auxiliary moduli

Working note, 3 December 2026, baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. Let \(h(x)=x^8-32x^6+160x^4-256x^2+128\). The set \(\mathcal A\) consists of all odd \(X<c\le2X\) and primes \(P<p\le2P\) with \(p\mid h(c)\), where \(P\asymp X^2\). Write \(E\) for the number of these pairs with \(p^2\mid h(c)\). Every set and sum below allows a single hit at the seed and prime. The uniform estimate \(\#\mathcal A\ll X\) follows immediately by bounding the product of the distinct primes in this band dividing each nonzero \(h(c)\).

Equation (8) expresses the unrestricted count \(E\), to an error smaller than any prescribed fixed logarithmic fraction of \(X\), as the sum of an explicitly specified character average. It needs a first-power divisor, the archimedean floor \(\lfloor h(c)/p^2\rfloor\), and residues at polylogarithmic auxiliary primes. Genuine hits contribute exactly one; only a power-saving exceptional set of false pairs has appreciable individual correlation. The still-unknown step is an upper bound on the resulting sum over the actual first-root pairs. Equation (3) gives an unconditional power saving for almost all vertical translations using a 2026 short-interval result, and (7) bounds concentration of genuine cofactors at small primes. [Separate uniform estimate on moving rational curves](abc_unrestricted_moving_curves.md)

## A positive detector with polylogarithmic auxiliary primes

For each first-power pair write
\[
 n=\left\lfloor h(c)/p^2\right\rfloor,\qquad r=h(c)/p-pn,\qquad 0\le r<p.
\]
The desired second power is exactly \(r=0\). For a prime \(\ell<p\) put
\[
 A_\ell=\#\{(c,p)\in\mathcal A:
       n\equiv h(c)\overline p^{\,2}\pmod\ell\},
\]
with inverse taken modulo \(\ell\). For \(2\le Y\), \(2Y<P\), let \(\mathcal L\) be the primes \(Y<\ell\le2Y\). As \(Y\to\infty\) one has the unconditional, one-sided estimate
\[
 0\le \frac1{\#\mathcal L}\sum_{\ell\in\mathcal L}A_\ell-E
     \ll \frac{X\log P}{Y}.                                            \tag{1}
\]
Indeed, since \(h(c)=p^2 n+p r\), the test is equivalent to \(\ell\mid r\). A true hit passes every test. Every nonzero remainder passes at most \(\log(2P)/\log Y\), while \(\#\mathcal L\asymp Y/\log Y\). Multiplying by the bound on first-power pairs proves (1).

In particular \(Y=(\log P)^{1+\epsilon}\) suffices for an \(o(X)\) approximation, or \(Y=C\log P\) gives an \(O(X/C)\) error. The same upper and lower bounds apply to \(\min_{\ell\in\mathcal L}A_\ell\). One may keep only any fixed positive proportion of the auxiliary primes, at the cost of the reciprocal of that proportion. For example, restricting to \(\ell\) where the octic has no roots ensures that the selected residue never vanishes. The prime number theorem in fixed progressions supplies the requisite proportion.

The test can be expressed using fractional parts. For \(b\) the representative of \(h(c)\overline p^2\) in \([0,\ell)\), it asks that
\[
 \{h(c)/(\ell p^2)\}\in[b/\ell,(b+1)/\ell).
\]
Hence it would suffice to control a bin of width \(1/\ell\) for a *real phase*, conditional on the known first divisor and the small residue classes of \(c,p\). The denominator \(p^2\) remains in that real phase. A positive upper bound \(o(X)\) for one suitable auxiliary prime per scale would prove the unrestricted estimate. The reduction itself leaves these counts unevaluated.

A uniform single-pair obstruction explains the lower scale. The positive integer \(r=\prod_{\ell\le (1-\epsilon)\log P}\ell=P^{1-\epsilon+o(1)}<p\) passes all the indicated tests, by the prime number theorem. No assertion that this is a remainder of the particular octic is required for the obstruction.

## A signed criterion using reciprocal exponential sums

For \(e_q(t)=\exp(2\pi i t/q)\) and \(e(t)=\exp(2\pi i t)\), write \(m=h(c)/p\). For any integer \(1\le J<p\) let
\[
 K_p(m)=\frac1J\sum_{j=1}^J e_p(m\overline j).
\]
At a genuine hit \(K_p(m)=1\). Bourgain–Garaev's Theorem 16 gives, for every other first-power pair, uniformly,
\[
 |K_p(m)|\ll \eta(P,J),\quad
 \eta(P,J)=\frac{(\log\log P)^3\log P}{(\log J)^{3/2}}.
\]
The theorem concerns an interval starting at one, as used here. Take, for instance, \(J=\lceil\exp((\log P)^{3/4})\rceil\), so \(\eta=o(1)\). The Chinese remainder identity gives
\[
 e_p(m\overline j)=e\!\left(\frac{h(c)}{jp^2}\right)
                    e_j\!\left(-h(c)\overline p^{\,2}\right).
\]
At \(j=1\) the second factor means 1. Consequently \(E\) equals
\[
 \frac1J\operatorname{Re}\sum_{j\le J}\sum_{(c,p)\in\mathcal A}
    e\!\left(\frac{h(c)}{jp^2}\right)
    e_j\!\left(-h(c)\overline p^{\,2}\right)
 + O(X\eta(P,J)).                                                     \tag{2}
\]
The nonnegative mean \(\sum_{\mathcal A}|K_p(m)|^2\) lies between \(E\) and \(E+O(X\eta^2)\). On expansion, its off-diagonal terms have real phase \((k-j)h(c)/(jkp^2)\) and arithmetic modulus at most \(J^2=P^{o(1)}\). The diagonal is \(\#\mathcal A/J=o(X)\). No estimate is borrowed for character sums restricted to the octic's first roots. [Bourgain–Garaev, *Izvestiya: Mathematics* 78 (2014), Theorem 16](https://arxiv.org/html/1211.4184#S2.SS2)

## Vertical translations and a 2026 short-interval consequence

Let \(E_s\) count \((c,d)\) with the same seed conditions and \(P<d\le2P\), now allowing any positive integer square base, such that \(d^2\mid h(c)+s\). For any fixed
\[
                  75/47<\lambda<8/5,\qquad Y=X^\lambda,
\]
there is a \(\delta(\lambda)>0\) such that
\[
             \frac{1}{2\lfloor Y\rfloor+1}\sum_{|s|\le Y} E_s
                   \ll_\lambda X^{1-\delta}.                        \tag{3}
\]
This concerns all central square divisors for almost all vertical constants. It gives the same upper bound for prime square divisors. Markov's inequality leaves at most \(O(YX^{-\delta/2})\) constants with more than \(X^{1-\delta/2}\) incidences.

For a fixed \(c\) set \(T=h(c)\asymp X^8\), \(D=P\asymp T^{1/4}\), \(H=Y\asymp T^\theta\), with \(\theta=\lambda/8\). Each qualifying \(d\) permits at most one \(s\) since \(2Y<d^2\), and satisfies \(\|T/d^2\|\le H/D^2\). Apply Proposition 2.3 of Mayank Pandey's 7 August 2026 preprint to \(\Delta=D/H\), \(G=T/H^5\), \(U=T^u\) for a sufficiently small fixed \(u>0\). Here \(G\ge1\) eventually. The exponents of \(T\) in the three terms of its second argument to the maximum, ignoring the listed \(U\) powers, are
\[
 71/8-89\theta/2,\qquad 75/4-94\theta,\qquad 23-231\theta/2 .
\]
They are strictly negative for \(\theta>75/376\), since \(75/376\) exceeds \(71/356\) and \(46/231\). At \(u=0\), the upper condition on \(\Delta\) is strict for \(\theta>3/16\), and the stronger lower condition \(\Delta\gg G^4\) is strict for \(\theta>15/76\). Choose \(u>0\) preserving those strict inequalities, the three negative exponents, \(u<1/100\), and \(u<1-5\theta\). This proves \(N(H,D)\ll H T^{-\epsilon(\theta)}\) per seed. Summing and dividing by the number of constants proves (3). Fixed multiplicative constants from the central shell are absorbed by the strict margins. [Pandey, 2026, Proposition 2.3 and definitions (3)–(6)](https://arxiv.org/html/2608.06682v1#S2)

Pandey's stated Lean headline counts all squarefree integers in a short interval. The dyadic proposition used here is an analytic input to that calculation. The external source at commit `f0c7baf2d046503f49c8f220690ba1c91e42fe82` contains the headline theorem and a more parametrized intermediate lemma for witness sets. I inspected the statements. Equation (3) is a handwritten specialization of the displayed dyadic proposition. [Headline Lean statement](https://github.com/mayankpandey9973/squarefree-explicit-formalized/blob/f0c7baf2d046503f49c8f220690ba1c91e42fe82/squarefree_lean/Squarefree/ExplicitBounds.lean#L765) · [Intermediate Lean statement](https://github.com/mayankpandey9973/squarefree-explicit-formalized/blob/f0c7baf2d046503f49c8f220690ba1c91e42fe82/squarefree_lean/Squarefree/Lower/Prop51.lean#L130)

At the power endpoint \(Y=X^{75/47}(\log X)^2\) one obtains mean \(O(X/\log X)\). Take \(U=\log T\). The only critical factor among the three is \(G^{19}/\Delta=T^{19}H^{-94}/D\ll(\log T)^{-188}\), which still saves after the displayed \(U^{96}\); the other two factors and parameter conditions have fixed-power room. This is a logarithmic endpoint deduction.

The same power-saving mean follows for every fixed \(\lambda>75/47\). To see the remaining nontrivial range, choose \(75/47<\lambda_0<\min(\lambda,8/5)\), split the shifts into intervals of length comparable to \(X^{\lambda_0}\), and apply the per-seed estimate at the translated centers \(T+s_0\asymp X^8\). This covers all \(\lambda<8\). For \(\lambda>2\) an elementary bound already suffices: for each \(c,d\) there are \(O(1+Y/P^2)\) admissible shifts, giving mean \(O(XP/Y+X/P)\). In particular the interval \(75/47<\lambda<2\) precedes this elementary threshold.

For the range originally used in (3), \(Y<p\). For a pair with \(p\mid h(c)\), the joint conditions \(|s|\le Y\) and \(p^2\mid h(c)+s\) force \(s=0\). Thus an original hit contributes once to the whole sum, and a single exceptional constant can contain \(\asymp X\) hits consistently with (3).

## Local signatures of the actual cofactors

For a genuine hit let \(n=h(c)/p^2\) be the raw square cofactor. For every odd prime \(q<p\),
\[
             \left(\frac n q\right)=\left(\frac{h(c)}q\right).
\]
The Legendre symbols may be zero. Fix any \(A>1\) and set \(Y=(\log X)^A\). For **any** prescribed signature \((\epsilon_q)\) with \(\epsilon_q\in\{-1,0,1\}\) at all primes \(Y/2<q\le Y\), the number of genuine central incidences with that signature is
\[
                      \ll X^{(1+1/A)/2+o(1)}.                       \tag{4}
\]
Consequently a collection of \(\gg X\) unrestricted first hits would require at least \(X^{(1-1/A)/2-o(1)}\) different local signatures. For example, symbols at primes between \((\log X)^2/2\) and \((\log X)^2\) alone require \(X^{1/4-o(1)}\) different patterns. The cofactor families in this assertion can each contain many distinct integers. There is no assumption about the normalized ratio \(p/c^2\).

For an odd \(q\), \(h\) has only simple roots modulo \(q\) and in particular is not a square over the algebraic closure. The standard Weil character-sum bound gives \(|\sum_{a\bmod q}(h(a)/q)|\le7\sqrt q\). This also follows from the Hasse–Weil bound for \(z^2=h(a)\), a genus-three curve with two rational points at infinity. For either nonzero prescribed symbol, the set of allowable seed residues has size at most \(q/2+O(\sqrt q)\). A zero symbol permits at most eight residues. If there are zero admissible residues, the desired bound is immediate.

Use the large sieve for a sifted set of integers in an interval of length \(X\), level \(Q=\lfloor\sqrt X\rfloor\). If \(\nu_q\) residues are allowed at \(q\), the bound is \((X+Q^2)/L\), up to a constant, where \(L\) sums over squarefree \(d\le Q\) supported on the selected primes, with weight \(\prod_{q\mid d}(q-\nu_q)/\nu_q\). For the primes in our window every factor is at least \(1-O(Y^{-1/2})\), uniformly over all signatures. Let \(t=\lfloor\log Q/\log Y\rfloor\) and retain only products of \(t\) distinct primes from the window. All those products are at most \(Q\). Their number is \(\binom{\pi(Y)-\pi(Y/2)}t\ge Q^{1-1/A+o(1)}\) by the prime number theorem and the elementary inequality \(\binom mt\ge(m/t)^t\). Their individual weights are at least \(\exp(-O(t/\sqrt Y))=Q^{-o(1)}\). This proves (4), since each seed permits boundedly many central divisors. [Green–Harper, *Geometric and Functional Analysis* 24 (2014), large-sieve framework](https://doi.org/10.1007/s00039-014-0288-1)

For signatures at **all** odd primes up to \(X^\eta\), for any fixed \(\eta>0\), the same proof gives \(O_\eta(X^{1/2+o(1)})\) per signature. Choose a fixed integer \(t>1/(2\eta)\), take a prime window bounded above by \(Y=Q^{1/t}\le X^\eta\), and form \(t\)-prime products. There are \(Q/(\log Q)^{O_\eta(1)}\) such products. These estimates restrict how concentrated the surviving cofactor classes can be. They do not bound how many classes actually occur at the first roots.

## First-order dependence of translated Fermat quotients

Use the real cyclotomic field \(K=\mathbb Q(\zeta_{32})^+\). At a first-power pair the chosen root \(\alpha\) is the conjugate of \(\sec(\pi/16)\) reducing to \(c\) in a degree-one completion \(K_\mathfrak p\simeq\mathbb Q_p\). Let \(v=(\alpha-c)/p\bmod p\). For any integer polynomial \(F\) for which \(F(c)\) is a unit at \(p\), the ordinary local Fermat quotient \(Q(x)=(x^{p-1}-1)/p\bmod p\) satisfies
\[
 Q(F(c))-Q(F(\alpha))=v\,F'(c)/F(c)\pmod p.                         \tag{5}
\]
Indeed \(F(\alpha)=F(c)+pvF'(c)\bmod p^2\) and \(Q(1+pt)=-t\bmod p\). In particular all comparisons with the fixed translates \(F(z)=z+j\) are multiples of a **single** unknown digit. Multiplying the \(j\)-th difference by \(c+j\) makes it constant in \(j\), even at a nonlift. Thus an absolute-value estimate for the weighted translate correlation would see a maximal sum at every first root. The [earlier finite logarithm formula](abc_middle_small_roots_literature.md) evaluates the unshifted target. Bounds for ordinary bases and targets counted independently do not establish cancellation in (5).

## Recent source comparisons

* Kitaoka's paper published on 3 September 2026 proposes conjectures on the joint distribution of polynomial functions of the roots of completely split polynomials **modulo primes**. Its numerical evidence and limiting distributions at fixed archimedean boxes impose no quantitative condition on the second Hensel digit. [Kitaoka, *Mathematics* 14 (2026)](https://doi.org/10.3390/math14173175)
* Kerr–Wongcharoenbhorn's 24 October 2026 preprint, Theorem 1.1 and Remark 1, gives a mean squarefree-count error \(O(N^{1-\epsilon/7})\) across the entire primitive coefficient box of degree at most \(k\ge4\), for \(H\ge N^{(3-\sqrt5)/2+\epsilon}\) and \(H\le N^A\). For degree eight a fixed polynomial is one point in a box of order \(H^9\). Its whole orbit of horizontal integer translates of coefficient height at most \(H\) has only \(O(H^{1/8})\) points, since the constant coefficient grows like the eighth power of the translation. By positivity an exceptional set at the allowed scale can therefore contain the entire orbit. Averaging over bounded horizontal translations of the seed independently just convolves the original counting measure with an interval. [Kerr–Wongcharoenbhorn, Theorem 1.1](https://arxiv.org/html/2610.33628#S1)
* Browning–Shparlinski's 2024 Theorem 1.2 permits changing only the constant coefficient of a fixed degree-eight polynomial, at widths \(H\ge N^{7/2+1/56+\epsilon}\). It concerns full squarefree values. Equation (3) concerns only the central large square band and works on a smaller range of vertical shifts. Neither average selects the one constant 128 in the stated octic. [Browning–Shparlinski, Theorem 1.2](https://arxiv.org/html/2305.15493#S1)

## A quadratic-character criterion for unrestricted first occurrences

For each first pair put \(j=\mathbf1_{p\mid n}\), \(N=n+j\), \(H=h(c)+jp^2\), and \(Z=HN\). We always have \(p\nmid N\) and \(\lfloor H/p^2\rfloor=N\). For a real \(Y\), average over the \(M\) primes \(Y/2<q\le Y\) with \(q\equiv1\pmod8\), and write
\[
        B(c,p)=M^{-1}\sum_q\left(\frac Zq\right).
\]
For any fixed \(s>0\), choose \(A>12(1+2s)\) and \(Y=(\log X)^A\). Then
\[
 \left| E-\sum_{(c,p)\in\mathcal A} B(c,p)\right|
   \ll_{s,A}\frac{X}{(\log X)^s}.                                  \tag{6}
\]
The sum may instead use \(B(c,p)^2\). Every true pair contributes \(1+O(\log X/Y)\) to either sum. Apart from \(X^{12(1+2s)/A+o(1)}\) false pairs, every individual false pair has \(|B(c,p)|\le (\log X)^{-s}\). All estimates include genuine prime cubes. The approximation in (6) does not give a bound for the sum on its left.

For the proof let \(T=C X^{12}\) with a large fixed \(C\), so \(0< Z \le T\) throughout for large \(X\). A true hit gives \(Z=p^2 N^2\). Each odd prime in the window sees symbol 1, with the possible exception of the \(O(\log X/\log Y)\) divisors of \(N\). For a false pair \(p\parallel H\), so
\[
             p\mid D,\qquad D=\operatorname{sfker}(Z),
\]
where \(\operatorname{sfker}\) means the positive squarefree element of the squareclass. A fixed \(D\le T\) contains at most \(\log T/\log P=O(1)\) central primes. Each such \(p\) permits at most eight seeds in a length-\(X\) interval, since \(p>X\) and \(p\mid h(c)\). This bounded multiplicity is the use of the octic first-root condition.

Set \(D_0=D/\gcd(2,D)\) and let \(\chi\) be the primitive quadratic character of the fundamental discriminant associated with \(\mathbb Q(\sqrt{D_0})\), with the trivial character if \(D_0=1\). Its conductor is at most \(4T\). For the selected odd \(q\equiv1\pmod 8\) the possible factor of 2 in \(D\) has symbol 1. Thus \((Z/q)=\chi(q)\) away from prime factors of \(Z\), and
\[
       |B(c,p)-M^{-1}\sum_q\chi(q)|\ll \log X/Y.
\]
Each character gives at most two possible \(D\), according to parity.

Here is the size of the exceptional family of characters. Set \(t=\lfloor\log T/\log Y\rfloor\), and write \(a_m\) for the number of ordered \(t\)-tuples of test primes having product \(m\). They are supported on integers at most \(T\), and
\[
             (\sum_q\chi(q))^t=\sum_{m\le T} a_m\chi(m).
\]
Apply Corollary 2 of Heath-Brown's quadratic large sieve for primitive real characters. It allows arbitrary \(m\), and bounds the sum of squares over the characters by
\[
 T^{1+o(1)}\sum_{m_1m_2=\square} a_{m_1}a_{m_2}
          \le T^{1+o(1)}(2t-1)!!\,M^t .
\]
Every counted sequence of \(2t\) primes can have its positions paired with equal values inside each pair, which proves the inequality by overcounting. Write \(\tau=(\log X)^{-s}\), so \(\log X/Y=o(\tau)\). Markov's inequality bounds the number of characters with normalized correlation exceeding \(\tau/2\) in absolute value by
\[
    T^{1+o(1)}\left(\frac{8t}{M\tau^2}\right)^t
       \le T^{(1+2s)/A+o(1)}.
\]
Indeed \(M\asymp Y/\log Y\) by the prime number theorem in a fixed progression and \(t=(1+o(1))\log T/\log Y\). The factor \(T^{o(1)}\) denotes the usual uniform bound with any fixed positive power and a constant depending on it. Lifting characters back to false pairs costs bounded multiplicity as above. Summing \(B\) proves (6). The same proof with \(Y=\exp((\log X)^a)\), \(0<b<a<1\), yields at most \(X^{o(1)}\) false pairs with \(|B|>\exp(-(\log X)^b)\). [Heath-Brown, *Acta Arithmetica* 72 (1995), Theorem 1 and Corollary 2, pp. 237–238](https://doi.org/10.4064/aa-72-3-235-275)

There is an alternative with a uniform formula for every input pair. Let \(B_j\) be the mean of \(((h(c)+jp^2)(n+j)/q)\) for each fixed \(j=0,1\), and sum \(B_0 B_1\), or its square. At a genuine hit both means equal \(1+O(\log X/Y)\). At a false pair one of \(n,n+1\) is a \(p\)-unit and the corresponding mean is bounded as above, outside the stated exception. The other mean has absolute value at most 1. The conclusion (6) holds in this version. All the modulus-\(q\) factors of \(h(c)+jp^2\) depend only on small residue classes, and the remaining factor uses the integer part of the archimedean function \(h(c)/p^2\). A bound for the resulting correlation on the first-root set is still needed.

### A smaller discriminant from the first remainder

There is a single-character version with smaller conductor and no case distinction. For every first pair set
\[
        Z_* = h(c)+(1-n)p^2=p(p+r),\qquad
        B_* = M^{-1}\sum_q \left(\frac{Z_*}{q}\right).
\]
A true pair gives \(Z_*=p^2\), hence \(B_*=1\) exactly. At a false pair \(p\parallel Z_*\) and \(0<Z_*<2p^2\ll X^4\). Repeat the proof with \(T=C X^4\). For any fixed \(s>0\), \(A>4(1+2s)\), it gives
\[
 \begin{split}
 \#\{(c,p)\in\mathcal A:p^2\nmid h(c),\ |B_*|>(\log X)^{-s}\}
     &\le X^{4(1+2s)/A+o(1)},\\
 \left|\sum_{\mathcal A} B_* - E\right|&\ll_{s,A}X/(\log X)^s,\\
 0\le \sum_{\mathcal A} B_*^2-E &\ll_{s,A}X/(\log X)^{2s}.
 \end{split}                                                        \tag{8}
\]
In the last bound absorb the power-saving exceptional count using the strict inequality on \(A\). For \(Y=\exp((\log X)^a)\), \(0<b<a<1\), at most \(X^{o(1)}\) false pairs have \(|B_*|>\exp(-(\log X)^b)\). For each \(q\) the symbol in \(B_*\) may be evaluated as \(((h(c)\overline p^{\,2}+1-n)/q)\), using the floor and small residues alone. The higher-conductor version (6) instead separates the two variables in the character as a product of two Legendre symbols. These one-frequency signed estimates and the direct congruence (1) lead to different sums on the first-root set.

Pointwise, every false pair has many odd prime certificates \(q\le X^{1/\sqrt e+\epsilon}\) of failure with \((Z_*/q)=-1\), where \(e\) in this exponent is the base of natural logarithms. Indeed, the nonprincipal character on units modulo \(m=8Z_*\) induced by the fundamental discriminant of \(\mathbb Q(\sqrt{Z_*})\) equals this symbol at odd primes coprime to \(m\). Pollack's Theorem 1.1 produces \(>m^{\kappa}\) prime nonresidues at most \(m^{1/(4\sqrt e)+\epsilon'}\), for some \(\kappa(\epsilon')>0\). Here \(m\asymp X^4\), and the modulus also eliminates any ambiguity due to square factors. On GRH, a prime certificate exists below \(O((\log X)^2)\) by the least-prime-outside-a-subgroup theorem, applied to the kernel inside the units modulo \(m\). The pointwise claim uses all odd primes up to the indicated cutoff. The dyadic window and fixed progression in (8) concern a different, averaged statement. [Pollack, *Proc. Amer. Math. Soc.* 145 (2017)](https://doi.org/10.1090/proc/13432) · [Bach, *Math. Comp.* 55 (1990)](https://doi.org/10.1090/S0025-5718-1990-1023756-8) · [Lamzouri–Li–Soundararajan, *Math. Comp.* 84 (2015), Theorem 1.1](https://doi.org/10.1090/S0025-5718-2015-02925-1) · [2017 corrigendum](https://doi.org/10.1090/mcom/3261)

### Concentration of true cofactor signatures

The same 1995 theorem improves (4) for larger fixed \(A\). A prescribed ternary signature \((\epsilon_q)\) of \(n=h(c)/p^2\) at the primes \(Y/2<q\le Y\), \(Y=(\log X)^A\), occurs on at most
\[
            X^{\min((1+1/A)/2,\,4/A)+o(1)}                         \tag{7}
\]
true central pairs. With \(Y=\exp((\log X)^a)\), \(0<a<1\), the upper bound is \(X^{o(1)}\). Thus a set of order \(X\) true pairs would need \(X^{1-o(1)}\) distinct signatures even on this subpolynomial window alone.

Indeed, \(T'=C'X^4\) bounds \(n\). A realizable pattern has at most \(O(\log T'/\log Y)\) zero positions. Ignore these and retain primes \(q\equiv1\pmod8\) at which \(\epsilon_q\ne0\). Put \(t'=\lfloor\log T'/\log Y\rfloor\); there are
\[
            L\ge (T')^{1-1/A+o(1)}
\]
products of \(t'\) distinct retained primes. For the subpolynomial window, \(L\ge(T')^{1-o(1)}\). Each product \(m\le T'\) has coefficient \(a_m=\prod_{q\mid m}\epsilon_q\), and all other coefficients vanish. For a possible positive squarefree \(D=\operatorname{sfker}(n)\le T'\) its primitive quadratic character as above satisfies \(\sum_m a_m\chi(m)=L\). The squarefree-supported form, Corollary 1, of Heath-Brown's sieve bounds the sum of its squares over characters by \((T')^{1+o(1)}L\). There are therefore at most \((T')^{1+o(1)}/L\) choices of \(D\), up to a constant.

For each chosen \(D\), write \(h(c)=g(c^2)=D y^2\) with \(g(u)=u^4-32u^3+160u^2-256u+128\). The uniform integral-point bound of Evertse–Silverman applied to \(Dg(u)=(Dy)^2\) gives at most \(C_0 C_1^{\omega(D)}=X^{o(1)}\) such inputs \(c\). Its fixed splitting field is \(\mathbb Q(\zeta_{16})^+\), and its finite bad primes divide \(2D\). The number of central primes attached to each \(c\) is bounded. This proves (7) using (4) as the other alternative. [Evertse–Silverman, *Math. Proc. Cambridge Philos. Soc.* 100 (1986), Theorem 1(b), p. 238](https://ir.cwi.nl/pub/1788/1788D.pdf#page=2) · [Earlier project specialization, integral-fiber estimate](abc_octic_collision_literature.md)

### Rank of the local cofactor data

Let \(Y=\sqrt X\) and let \(M\) be the number of all primes \(Y/2<q\le Y\). A true cofactor gives the vector \(v(n)=((n/q))_q\). In the Euclidean vector space \(\mathbb R^M\), **any** linear subspace \(L\) of dimension \(r\) contains vectors from at most
\[
                    O(r\sqrt X\log X)
\]
true central pairs. The same holds with a constant depending on \(\epsilon>0\) if the squared length of the orthogonal projection to \(L\) is only required to be at least \(\epsilon M\). The subspace may depend on the complete floor-cofactor data. A positive proportion of inputs giving hits would force real rank \(\gg\sqrt X/\log X\) in this measurement.

For a proof put \(U_{c,q}=(h(c)/q)\) for *all* integers \(X<c\le2X\). The centered columns use \(f_q(c)=(h(c)/q)-\mu_q\), where \(|\mu_q|\ll Y^{-1/2}\) by the octic Weil bound. The normalized Fourier coefficients of each \(f_q\) are supported on nonzero frequencies \(a/q\) and have squared sum at most one by Parseval. All these reduced fractions are \(Y^{-2}\)-separated, so the additive large sieve gives squared operator norm \(O(X+Y^2)\) for the matrix of centered columns. Restoring the rank-one means costs squared operator norm \(O(XM/Y)\). Therefore \(\sum_c\|\operatorname{proj}_L U_{c,\cdot}\|^2\ll rX\). On true pairs the indicated row equals \(v(n)\) and its squared length is at least \(M-O(\log X/\log Y)\) since only primes dividing \(n\) can give zeros. Each seed has bounded multiplicity, proving the bound. The unfiltered floor-cofactor matrix has full rank in the finite shell checked below, so the complete matrix there gives no low-dimensional subspace for free. [Montgomery–Vaughan, *Mathematika* 20 (1973), the large sieve](https://doi.org/10.1112/S0025579300004708)

One can eliminate the logarithmic loss by using product statistics, changing the coordinates of the vectors. On primes \(q>q_0\) put \(s_q(x)=1\) if \((x/q)\in\{0,1\}\) and \(-1\) otherwise. Let \(\mu_q\) be its mean on \(x=h(c)\), \(c\bmod q\). It is \(O(q^{-1/2})\), counting at most eight removed zeros. Take one coordinate at each squarefree \(d\le Q=\lfloor\sqrt X\rfloor\) with prime factors above a fixed sufficiently large \(q_0\), and set \(v_d(x)=\prod_{q\mid d}(s_q(x)-\mu_q)\). By CRT the Fourier expansion of \(v_d(h(c))\) uses only reduced fractions of exact denominator \(d\), with total squared coefficients \(\prod_{q\mid d}(1-\mu_q^2)\le1\). The same additive large sieve gives squared operator norm \(O(X+Q^2)\). Uniformly for every \(x\), \(\sum_d|v_d(x)|^2\gg Q\). Indeed each product is at least \(1-2\sum_{q\mid d}|\mu_q|\) after squaring. Summing the error gives \(O(Q\sum_{q>q_0}q^{-3/2})\). The number of allowed squarefree \(d\) is asymptotic to \(Q\prod_{q\le q_0}(1-1/q)\prod_{q>q_0}(1-1/q^2)\), and the absolute error can be made smaller than half this main term by first choosing \(q_0\) large. A fixed \(r\)-dimensional subspace of these product vectors thus captures \(O(r\sqrt X)\) true pairs, uniformly for the subspace.

### Two literature comparisons on the exceptional family

Ford and Qian determine the frequency with which a polynomial value has *any* divisor in a short multiplicative interval. Their range requires the lower boundary of the divisor interval to be at most \(X^{1-\delta}\) for seeds at most \(X\). A direct estimate \(\#\mathcal A=o(X)\) would settle this single band already at the first power, but the divisor window in this problem starts at \(P\asymp X^2\). [Ford–Qian, *Mathematika* 66 (2020), Theorem 1](https://doi.org/10.1112/mtk.12033)

Published 2026 work on small quadratic nonresidues includes results on the distribution of short sums at almost all *prime* moduli. The false-pair character in (8) usually has composite conductor, and the set of octic first pairs has order at most the square root of the prime scale. A prime exceptional set of size \(P/(\log P)^C\) would still be larger than that. The squarefree-supported real-character sieve and the bounded multiplicity of the map from a false pair to its composite squareclass are used explicitly here. The exponent \(1/A\) for exceptional sets of characters at log-power test sizes has precedents; the reductions (6)–(8) are applications to the fixed octic. [Basak–Berndt–Zaharescu, *Canadian Journal of Mathematics*, online 2 June 2026, §1.2 and §4](https://doi.org/10.4153/S0008414X26102296)

## Exact finite replay

Run `python3 -B abc_unrestricted_small_moduli_check.py` beside the [complete compressed factor ledger](abc_middle_prime_shell_18.rows.gz). Its SHA-256 is `e15d2060d6938d75f8fc139df26c6ad53391d749a8398b276787964ff25d1733`. The replay reads the listed primes while ignoring multiplicities, and checks divisibility by the first power. For \(2^{18}<c\le2^{19}\) odd, \(2^{36}\le p<2^{38}\), this returns 7,113 first pairs. Applying the congruence in (1) successively at \(2,3,5,7,11,13\) leaves 3,572, 1,154, 207, 29, 2 and zero pairs. The smallest auxiliary prime eliminating every pair by itself is 1,783; the smallest auxiliary integer at least two doing so is 822. Thus the original finite zero count can also be certified using the floor cofactor and first-power factors.

For the 31 primes \(1000<q\le2000\), \(q\equiv1\pmod8\), the exact finite mean of \(B\) over the shell is \(-180/73501\), with individual range \([-19/31,21/31]\). No first pair has all test symbols nonnegative. At \(p=31\) the script separately includes a false pair with \(p\mid n\) at \(c=45\), an exact-square positive control at \(c=109\), and a cube control with \(p\mid n\) at \(c=23173\). It also checks the reciprocity phase and translated Fermat quotient identities at these controls. At the 43 primes between 256 and 512 the 7,113-row floor-cofactor signature matrix has column rank 43 already modulo 3, hence also over the reals. The finite counts do not estimate the asymptotic frequency of the original hits. [Replay script](abc_unrestricted_small_moduli_check.py)

The [separate moving-curve note](abc_unrestricted_moving_curves.md) gives uniform bounds for actual incidences on moving algebraic curves and isolates the difference from a bound on the number of curves in a cover.
