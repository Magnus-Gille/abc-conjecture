# Perfect powers and the squarefree kernel on smooth denominator rows

Fix finite sets of primes \(P,T\). Take primitive positive ordered starts with odd total \(c=a+b>1\) supported on \(P\), and put \(d_0=a-b,\ c_i=c^{2^i},\ d_{i+1}=c_i^2-2d_i^2\). There is an **effective** bound, depending only on \(P,T\), such that for every \(j\ge2\) above
\[
  2^{j-2}\log c > B(P,T),
\]
the positive prime valuations of \(|d_j|\) at primes **outside \(T\)** form a nonempty set with gcd one. This is uniform in \(a,c,j\). Taking \(T\) empty gives only finitely many proper-power exceptions across all these rows at depths \(j\ge2\). The bound below is suitable for a finiteness proof. We have not enumerated its finite exceptional set.

## Two iterations give one fixed quartic

Put \(H=c_{j-2}\), \(D=d_{j-2}\), \(x=D/H\), \(f(X)=8X^4-8X^2+1\). Direct expansion gives \(d_j=-H^4 f(x)\). Since \(c\) is odd and \((a,b)=1\), \((d_0,c)=1\), and induction using \(d_{i+1}\equiv-2d_i^2\bmod p\) at \(p\mid c\) preserves coprimality. Also \(|d_i|<c_i\), and none is zero (all are odd). Thus \(h(x)=\log H\), with logarithmic rational height. The derivative \(16X(2X^2-1)\) has no common zero with \(f\).

Use \(S=\{\infty\}\cup P\cup T\). Suppose the valuations outside \(S\) are nonempty with common divisor \(m\ge2\). Then \(|d_j|=u y^m\) with \(u\) a positive \(S\)-unit and \(y\) an integer greater than one supported outside \(S\). We get \(f(x)=b y^m\) with \(b=\pm u H^{-4}\), an \(S\)-unit, so \(N_S(b)=1\). Theorem 2.2 of Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha gives \(m\le 2C\log C\), with \(C\) fixed by \(f,\mathbb Q,S\). The theorem requires a nonzero **nonunit** \(y\), as arranged. All four root multiplicities equal one. The LeVeque parameters are therefore \((m,m,m,m)\); (2.8) applies at \(m=2\), and (2.9) applies for \(m\ge3\). Theorem 2.1 bounds \(h(x)\) for each exponent, uniformly in \(b\) because its \(S\)-norm is one. Take the maximum of these explicitly specified bounds over the finite exponent range. If there are no valuations outside \(S\), write \(f(x)=b\cdot1^2\) with \(b\) an \(S\)-unit and use (2.8) alone. This also covers \(|d_j|=1\). A nonempty subset of valuations with gcd one forces the same conclusion outside \(T\). The earlier repository result of this kind concerns a different Pell orbit. [Theorems 2.1–2.2 and formulas (2.8)–(2.9)](https://arxiv.org/html/2310.09704#S2) · [Published paper, Forum Mathematicum 37](https://doi.org/10.1515/forum-2023-0381) · [Earlier Pell-orbit note](abc_cm_pell_effective_powers.md)

**A quantitative squareclass consequence.** Write \(|d_j|=k z^2\) with \(k\) positive squarefree. With \(b=\pm k/H^4\), \(N_S(b)\) is precisely the product \(k_{\rm out}\) of the primes of \(k\) outside \(P\cup T\). Formula (2.8) has exponent \(16r^3=1024\) for \(r=4\), giving
\[
  k_{\rm out} \ \ge\ \bigl(2^{j-2}\log(c)/C_S\bigr)^{1/1024}.
\]
It permits odd multiplicity three or higher. In particular neither this estimate nor the gcd assertion shows that a layer has a prime of valuation exactly one.

## The first layer and the row asymptotic

For \(j=1\), use \(1-2x^2\) with \(x=d_0/c\) and multiplier \(\pm c^{-2}\). For a proper odd power use \(S=\{\infty\}\cup\{p:p\mid c\}\). Its base has a prime divisor outside \(S\) by coprimality, so Theorem 2.2 bounds the exponent; the two simple roots satisfy (2.9) for every \(m\ge3\). Taking the maximum over subsets of \(P\) bounds \(h(x)=\log c\). Hence for all sufficiently large rows no such odd power occurs at the first layer. Positive squares are excluded by \(d_1\equiv7\bmod8\). If \(3\mid c\), negative squares are excluded by \(d_1\equiv1\bmod3\).

For every other row, a negative square \(d_1=-y^2\), \(y>0\), gives \(\alpha=y+|d_0|\sqrt2\) of norm \(-c^2\) in \(\mathbb Z[\sqrt2]\). The conjugate factors are coprime above every \(p\mid c\), since a common prime would divide \(2\sqrt2\,d_0\). Thus every \(p\mid c\) must split and one of its two prime ideals receives the entire exponent \(2v_p(c)\). There are at most \(2^{|P|}\) choices for \((\alpha)\). Also \(c\le\alpha<(1+\sqrt2)c\), since \(y,|d_0|<c\). Two such generators of the same ideal differ by a totally positive norm-one unit; the smallest such unit greater than one is \(3+2\sqrt2\). Thus each ideal contributes at most one absolute difference and at most two ordered starts.

In each sufficiently large row, any remaining exceptions already at \(j=0\) have \(|a-b|=y^m<c\). Squares contribute \(2\#\{2\le y<\sqrt c:(y,2c)=1\}=(\varphi(c)/c)\sqrt c+O_P(1)\), by inclusion-exclusion. Each sign corresponds to precisely one ordered start. The odd exponents contribute at most \(O(c^{1/3}\log c)\) additional choices. There are \(\varphi(c)\gg_P c\) starts. Consequently the proportion with a proper power at **some** depth \(j\ge0\) is
\[
       c^{-1/2}+O_P(c^{-2/3}\log c).
\]
In ternary rows every sufficiently large row is free of proper powers at **all** positive depths for **every** start. The explicit gap-seven result also handles every small ternary row in its domain. The full fixed-orbit statement and the row counts above do not establish squarefreeness or an upper bound on the transfer defect. [Explicit gap seven](abc_fixed_seed_audit.md) · [Independent ternary-row sieve argument](abc_powers_on_ternary_rows.md)
