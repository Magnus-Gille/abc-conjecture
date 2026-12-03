# Two independent prime-valuation witnesses in a single layer

For \((1,8,9)\), every \(E_j=|d_j|\) with \(j\ge2\) has **two distinct** primes of odd valuation. Each of its two explicitly given coprime factors has positive gcd-of-valuations prime to \(2,3,5,7\). In fact after any fixed set of primes is omitted, the gcd for each factor is one at every sufficiently large depth. The last statement is uniform on the two squareclasses of seeds described below when the prime support of the initial total is fixed.

## The fixed seed and a small certificate

Write \(s=\sqrt{-2}\), \(\lambda=1+s\), and \(\lambda^{2^j}=a+b s\). Set \(B=a^2+2b^2=3^{2^j}\), \(A=4ab\), \(M_\pm=B\pm A\). From \(d_0=-7,\ c_0=9\) and \(d_{j+1}=c_j^2-2d_j^2\), or by two squarings,
\[
 E_j=|\operatorname{Re}(\lambda^{4\cdot2^j})|=|M_+ M_-|,
 \qquad c_j=B^2 .
\]
For \(j\ge1\) the signed difference is \(d_j=A^2-B^2\). The coefficients \(a,b\) remain coprime and \(3\nmid ab\): if a prime divided both it would divide \(B\), while \(\lambda\) and its conjugate generate coprime prime ideals above 3. Equivalently the residues of the two coefficients under squaring never vanish modulo 3. The odd factors \(M_+,M_-\) have gcd dividing \(\gcd(2B,2A)\), hence gcd one. Both have magnitude at most \((1+\sqrt2)B\) by \(4|ab|\le\sqrt2(a^2+2b^2)\). Thus every prime power dividing \(E_j\) is at most \((1+\sqrt2)\sqrt{c_j}\), and every prime with valuation at least two is at most \(\sqrt{1+\sqrt2}\,c_j^{1/4}\).

Modulo 97, iterate \((a,b)\mapsto(a^2-2b^2,2ab)\). At \(j=3\) the factor residues are \(87,37\), at \(j=4\) they are \(59,63\), and at \(j=5\) they are \(60,10\). The **state** at \(j=6\) repeats the one at \(j=4\). All six residues are quadratic nonresidues. Since \(-1\) is a square modulo 97, the positive absolute value of each factor has Jacobi symbol \(-1\) modulo 97. It contains a prime of odd valuation which is itself a quadratic nonresidue modulo 97. At \(j=2\) the two absolute factors are \(193,31\), both prime. The unit factors at \(j=0,1\) explain the lower cutoff.

For \(q=3,5,7\) use the previous witnesses \((p,h)=(7,0),(31,2),(127,4)\). For \(j\ge h+2\), \(d_j\equiv-c_j\bmod p\) implies \(p\mid A\). Both factors then reduce to \(3^{2^j}\), a non-\(q\)-th-power because \(3^{(p-1)/q}\ne1\bmod p\). Since \(q\) is odd this is valid for either sign of either factor. The range \(2\le j<6\) has elementary prime witnesses of valuation one, recorded in the accompanying script. [Finite certificate](abc_transfer_two_factors.py) · [Earlier witness and prime order calculations](abc_fixed_seed_audit.md)

In particular for \(q\in\{2,3,5,7\}\) every \(j\ge2\) supplies two distinct primes whose valuations are not divisible by \(q\). If the layer is powerful, it has at least two distinct prime cubes dividing it. The two odd-valuation primes are each at least \(2^{j+3}-1\), so the squarefree kernel of \(E_j\) is at least \((2^{j+3}-1)^2\). The projective order estimate and the disjointness of different layers are proved in the companion note. This is compatible with every exponent in a hypothetical powerful layer being at least two.

## Two families of squareclass seeds

Suppose the unordered legs of an odd-total primitive seed are \(u^2,\delta v^2\), where \(\delta=1\) or \(2\). Write \(c=u^2+\delta v^2\), \(s=\sqrt{-\delta}\), \(K=\mathbb Q(s)\), \(\lambda=u+sv\), \(z=\lambda/\bar\lambda\). If \(\lambda^{2^i}=u_i+s v_i\), the unordered legs at depth \(i\) are \(u_i^2,\delta v_i^2\), directly by doubling. This use of unordered legs avoids a sign change in the signed difference. The ideals \((\lambda),(\bar\lambda)\) are coprime: their common primes would lie over 2 or divide both \(u,v\); neither is possible. They have norm \(c\). Both complex conjugates of \(z\) have absolute value one, and its denominator ideal has norm \(c\), whence \(h(z)=\tfrac12\log c\).

For \(\delta=1\) the factors of \(E_j\) are \(|u_j\pm v_j|\), odd and coprime. For \(j\ge2\) put \(x=z^{2^{j-2}}\); then
\[
  2(u_j\pm v_j)=\bar\lambda^{2^j}
              \big((1\mp i)x^4+(1\pm i)\big).
\]
Both fixed quartics have four simple roots. For \(\delta=2\) the factors of \(E_{j+1}\) are \(|B\pm4u_jv_j|\) with \(B=u_j^2+2v_j^2=c^{2^j}\). They are again odd and coprime since each prime dividing \(B\) is coprime to \(u_jv_j\). With \(x=z^{2^{j-1}}\) for \(j\ge1\),
\[
 B\pm4u_jv_j=\frac{\pm B}{s x^2}(x^4\pm s x^2-1).
\]
Here \(4u_jv_j=B(z^{2^j}-z^{-2^j})/s\); the quadratic in \(x^2\) has discriminant \(s^2+4=2\). Thus these two fixed quartics also have four simple roots.

Let \(P\) contain every prime of \(c\), let \(T\) be any additional fixed finite set of rational primes, and take \(S\) in \(K\) above \(P\cup T\cup\{2\}\) and infinity. Both \(x\) and every multiplier displayed above are \(S\)-units. If the valuations of either factor outside those rational primes have a common divisor \(m\ge2\), extract their \(m\)-th power in the rational integers. The resulting equation is \(f(x)=b y^m\) with \(b\in O_S^\times\), \(y\in\mathbb Z\) and \(y\notin O_S^\times\). Theorem 2.2 bounds \(m\), uniformly since \(N_S(b)=1\). Theorem 2.1 then bounds \(h(x)\) for every such exponent using the four simple roots. If the outside support is empty, the same height bound for \(m=2,y=1\) applies directly. Because \(h(x)\) is a fixed power of 2 times \(h(z)\), the bound excludes all such exceptions when \(2^j\log c\) is sufficiently large, uniformly at fixed \(P,T\). Consequently in each of these layers, **for every \(m\ge2\)** there are two primes outside \(T\) with valuations not divisible by \(m\), one in each factor. They can depend on \(m\). [Exact superelliptic hypotheses](https://arxiv.org/html/2310.09704#S2) · [One-factor argument for all odd-total rows](abc_transfer_smooth_support_powers.md)

[OrbitTwoFactors.lean](OrbitTwoFactors.lean) checks the fixed-seed factorization and that each absolute factor is a nonsquare at every depth from two on. It typechecked under the repository's Lean 4.32.2 using the standard axioms printed in the file. The coprimality and the higher-exponent conclusions above use the separate written arguments.
