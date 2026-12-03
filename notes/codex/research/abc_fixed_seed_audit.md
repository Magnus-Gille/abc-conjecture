# No proper powers in any layer of the fixed (1,8,9) orbit

Research note, 2 December 2026. Baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2` on `origin/codex/abc-research`. In v5 write
\[
 c_0=9,\quad d_0=-7,\quad c_j=3^{2^{j+1}},\quad d_{j+1}=c_j^2-2d_j^2,\quad E_j=|d_j|.
\]
All indices here refer to this single seed. The new conclusions concern multiplicities within the individual integers \(E_j\).

## A pointwise theorem

**For every \(j\ge0\), the gcd of the positive prime valuations of \(E_j\) is one.** Equivalently, no \(E_j\) is a proper power. In particular a prime-power layer is prime. A powerful layer would require at least two primes with different exponents whose collective gcd is one. This leaves mixed valuations possible and supplies no asymptotic upper bound for \(W_n\).

The first five layers have respective prime factors \(7,17,31,2753,127\) of exact valuation one, directly from the recurrence. For all \(j\ge1\), \(d_j\equiv7\pmod8\) and \(d_j\equiv1\pmod3\): both entries are odd and all \(d_j\) are prime to three. Thus \(d_j\) can be neither a positive square (modulo 8) nor a negative square (modulo 3). This also excludes \(E_j=1\).

For an odd prime exponent \(q\), \(E_j\) is a \(q\)-th power precisely when the signed value \(d_j\) is one. If \(p\mid d_h\), v5's recurrence gives \(d_{h+1}\equiv c_{h+1}\pmod p\) and \(d_i\equiv-c_i\pmod p\) at every \(i\ge h+2\). For \(q=3,5,7\) use the following witnesses.

| \(q\) | \(p\) | \(h\) with \(p\mid d_h\) | \(3^{(p-1)/q}\bmod p\) |
|---:|---:|---:|---:|
| 3 | 7 | 0 | 2 |
| 5 | 31 | 2 | 16 |
| 7 | 127 | 4 | 4 |

For \(j>h\), the sign in \(d_j\equiv\pm3^{2^{j+1}}\pmod p\) is a \(q\)-th power and the exponent \(2^{j+1}\) is prime to \(q\). Each witness therefore excludes the corresponding power at every such \(j\).

Suppose now that \(q\ge11\) is prime, \(j\ge5\), and \(d_j=y^q\). Put \(H=c_{j-1}\), \(D=d_{j-1}\). Write \(2^{j+1}=kq+r\) with \(0<r<q\), so \(H^2=3^r(3^k)^q\). The primitive signature-\((q,q,2)\) equation is
\[
       3^r(3^k)^q+(-y)^q=2D^2 .
\]
In the notation of Bennett–Skinner take \((A,B,C)=(3^r,1,2)\) and \((a,b,c)=(3^k,-y,D)\). The products \(aA,bB,cC\) are nonzero and pairwise coprime by the orbit's coprimality lemma, oddness, and \(3\nmid d_i\). We have \(|ab|>1\), \(A,B\) are \(q\)-th-power-free, \(C\) is squarefree, and \(q\nmid ABC\). Their §2 case (ii) applies since \(ab\) is odd and \(v_2(C)=1\). Their curve is
\[
       \mathcal E:\quad v^2=u^3+4D u^2-2d_j u,\qquad
       \Delta=2^9H^2d_j^2.
\]
Lemma 2.1 gives the two-adic factor \(2^6C^2=2^8\). Lemmas 3.2 and 3.3 give an eigenform of weight 2, trivial character and **exact** level \(2^8\cdot3=768\), whose mod-\(q\) representation is that of \(\mathcal E\). Here \(q\nmid v_3(H^2)=2^{j+1}\) keeps 3 in the level. Primes dividing \(y\) have discriminant valuations divisible by \(q\). The weight, irreducibility, and the case where \(q\mid y\) are covered by Lemma 3.3. [Bennett and Skinner, Canadian Journal of Mathematics 56 (2004), §§2–3](https://personal.math.ubc.ca/~bennett/BS.pdf#page=5)

Since \(7\mid d_0\) and \(j\ge5\), modulo 7 we have \(D=-H\) and \(d_j=-H^2\). Hence \(\mathcal E\) is the quadratic twist by the unit \(H\) of
\[
       E_*:\quad v^2=u^3-4u^2+2u .
\]
This curve has eight points over \(\mathbb F_7\), including infinity. Its Frobenius trace and all its quadratic-twist traces at 7 are zero. Since \(7\nmid768q\), the eigenvalue \(a_7(f)\) vanishes modulo a prime above \(q\). The integral characteristic polynomial of \(T_7\) on \(S_2^{\mathrm{new}}(\Gamma_0(768))\) must then have constant term divisible by \(q\). Two exact PARI procedures, modular symbols and modular forms, give the same polynomial in dimension 16:
\[
 (X^2-16)^2(X^2-4)^2(X^2-12)^2(X^2-8)^2.
\]
The determinant is \(37,748,736=2^{22}3^2\), giving the contradiction. The separate witness for \(q=7\) avoids taking a Frobenius trace at the residual characteristic. The accompanying Python verifier repeats both Hecke calculations and the elementary checks. This proof specializes a published modular-method theorem. The branch's earlier perfect-power exclusions concern different elliptic factors. [Related branch method](abc_dyadic_fourth_factor.md)

Pairwise coprimality gives a further consequence. For a finite set of indices, arbitrary integer exponents \(e_j\), and fixed \(m\ge2\), the positive rational number \(\prod_j E_j^{e_j}\) is an \(m\)-th power in \(\mathbb Q\) if and only if \(m\mid e_j\) for each \(j\). On the support of \(E_j\) the valuations are \(e_j v_p(E_j)\), whose gcd is \(|e_j|\).

## A sharper order constraint for the odd-valuation primes

Put \(s^2=-2\), \(\lambda=1-s\), \(w=\lambda/\bar\lambda\). Then \(N\lambda=3\), \(\lambda^2=-(1+2s)\), and \(w^2=u=(1+2s)/(1-2s)\) in v5 (4.3). If \(p\mid E_j\) put \(\chi=(-2/p)\). The norm-one group mod \(p\) is cyclic of order \(p-\chi\), split or inert. Since \(u\) has exact order \(2^{j+2}\), \(w\) has exact order \(2^{j+3}\). Consequently
\[
 2^{j+3}\mid p-\chi,\qquad v_2(p-\chi)=j+3\quad\Longleftrightarrow\quad (3/p)=-1.
\]
Indeed, in the split case use a factor \(\mathbb F_p\) and \(w=\lambda^2/3\) to get \(w^{(p-1)/2}=(3/p)\). In the inert case \(w=\lambda^{1-p}\), giving \(w^{(p+1)/2}=\lambda^{-(p^2-1)/2}=3^{-(p-1)/2}=(3/p)\). An element of pure two-power order has half-group-power \(-1\) exactly when its order contains the group's entire two-part.

Always \((3/E_j)=-1\) as a Jacobi symbol. For \(j\ge1\), \(d_j\equiv7\pmod8\) and \(d_j\equiv1\pmod3\); its positive absolute value is \(5\) or \(7\pmod{12}\), depending on its sign. Also \(E_0=7\). Multiplicativity forces a prime divisor of **odd valuation** with \((3/p)=-1\) in every layer. This prime meets the sharper order modulus with equality in its two-part. In particular the product of the primes of odd valuation in \(E_j\) is at least \(2^{j+3}-1\). A prime of odd valuation can still have valuation three or higher.

For a quantitative consequence let \(m\ge2\) be any integer. Doubling in the Lucas sequence gives \(|U_{2^{n+1}}(2,9)|=2^{n+1}\prod_{j<n}E_j\). Each layer has a prime \(p\) with \(m\nmid v_p(E_j)\), since otherwise the layer would be an \(m\)-th power. All the selected primes are odd, distinct between layers, and at least \(2^{j+3}-1\) in layer \(j\). Thus
\[
  \log\prod_{\substack{p>2\\m\nmid v_p(U_{2^{n+1}})}}p
  \ \ge\ \sum_{j<n}\log(2^{j+3}-1)
  = \tfrac12(n^2+5n)\log2+O(1).
\]
The constant is uniform in \(m\). For \(m=2\) this is a bound for the product of odd primes occurring to odd exponent, which differs from the ordinary radical bounded by Stewart.

## Finite square-divisor census

Earlier repository certificates give \(W_8=1\) via complete factorizations through layer 7, and the branch's three-pair first-rank census reached \(10^8\). The accompanying C++ program sieves the two arithmetic progressions \(p=2^{11}k\pm1\), then tests all layers from 8 through \(8+v_2(k)\) modulo \(p\). At a hit, it recomputes from \((9,-7)\) modulo \(p^2\) using arbitrary precision. The bound just proved exhausts every possible layer. The prime sieve strikes the appropriate residue of \(k\) for each odd prime up to the square root of the segment endpoint, explicitly retaining that prime itself. The two progressions are disjoint. The code only uses the doubled modulus; the character test is independent of the enumeration.

At \(10^{12}\) there were 73,449,680 prime candidates, 146,906,768 layer tests, 24 hits, and zero repeats. A direct scan of the exact Chebyshev values with a different candidate wheel independently matched the 24 pairs. The new census controls repeated primes in actual dyadic layers, a smaller question than enumerating all Lucas–Wieferich primes. Together with the early certificates its bound applies to every depth. It does not impose a bound on the contribution of any larger primes.

The completed scan through \(10^{14}\) tested **6,259,675,742** primes in the two allowed classes and **12,519,380,158** candidate prime/layer pairs. Exactly 30 had \(p\mid d_j\). None had \(p^2\mid d_j\). The six hits above \(10^{12}\) were \((p,j)=(1109827518463,18),(1563403550719,13),(2580503592959,21),(10421539176449,15),(60003377479679,25),(79164837199871,37)\). Therefore the first prime that could divide any layer *twice* exceeds \(10^{14}\), with no index cutoff. This bound uses only the finite census and the certificates through level 7.

## Extension to all seeds of gap seven and sum a power of three

Take \(c_0=3^s,d_0=-7,s\ge2\), giving the positive primitive seed \(((3^s-7)/2,(3^s+7)/2,3^s)\). The gcd divides 7, which is coprime to \(3^s\). The summands have opposite parity. **Every \(|d_j|\) is greater than one and is not a proper power, for every \(s\ge2\) and every \(j\ge0\).** The following additional checks give the uniform quantifiers.

* For \(j=0\) the layer is prime, and the same mod-8/mod-3 argument excludes squares, zero and units at every \(j\ge1\).
* At \(q\ge11\) and \(q\nmid s\), write \(H^2=3^{s2^j}=3^r(3^k)^q\) with \(0<r<q\). The same primitive equation gives exact level 768. For \(j=1\), \(D=0\bmod7\) and the Frey curve is a twist of \(v^2=u^3-2u\). This curve has trace zero at 7, since the nonzero \(u\) terms cancel in pairs \(u,-u\) in the Legendre sum. For \(j=2\) one has \(D=H\bmod7\), for \(j\ge3\) one has \(D=-H\bmod7\), and for all \(j\ge2\) one has \(d_j=-H^2\bmod7\). The Frey curve is then a quadratic twist by \(-H\) or \(H\) of \(E_*\). The same trace and determinant give the contradiction regardless of \((H/7)\).
* If an odd prime \(q\ge7\) divides \(s\), then \(H^2=x^q\) with \(x>1\). A putative signed power would give \(x^q+(-y)^q=2D^2\) in nonzero pairwise coprime integers. The bases have different absolute values because \(3\mid x\) and \(3\nmid y\). Theorem 1.1 of Bennett–Skinner excludes this for \(q\ge7\), after ordering the two bases. Its exceptional solution at exponent five has no bearing here.
* For \(q=7\) with \(7\nmid s\), use the prime 7 at precision 49. From \(d_0^2=49\) obtain \(d_1=c_1\bmod49\), then \(d_j=-c_j\bmod49\) for \(j\ge2\). Any unit seventh power modulo 49 has sixth power one. But \(3^6\equiv43\bmod49\) has order seven, and \(7\nmid s2^j\). Thus \(\pm3^{s2^j}\) cannot be a seventh power modulo 49.
* For \(q=3\) with \(3\nmid s\), the stable residues \(\pm3^{s2^j}\bmod7\) are noncubes for \(j\ge1\), as the class of 3 has order three modulo cubes. If \(3\mid s\), then \(c_j=1\bmod13\). Here \(d_0=6\bmod13\) and \(d_j=7\bmod13\) for every \(j\ge1\). Neither value is a cube.
* For \(q=5\) the modulus for the seed exponent is only 15. Since \(9^{15}=1\) modulo each of 11, 31 and 61, the state from \(j=1\) is determined by \(s\bmod15\). For each of these 15 classes the state mod \(11\cdot31\) at index 9 equals its state at index 5. Determinism reduces the calculation to indices 1 through 8. Testing for fifth powers, with zero included, modulo 11 and 31 leaves just \((s\bmod15,j)=(2,2),(8,2)\), both before the periodic part. At 61, the two \(d_2\) are 5 and 42, whose twelfth powers are 20 and 9 respectively. Neither is a fifth power. The standard-library checker enumerates all 120 states and compares the endpoints directly.

The proof for the other sums uses neither the torus order calculation nor a large-prime census for those other seeds. For each fixed seed it excludes a common prime divisor of all valuations in any one layer. It does not exclude powerful layers with mixed multiplicities.

## Digit changes force inert primes of odd valuation

Write \(x=\theta/\pi=0.b_1b_2\ldots\) in base two. It is irrational. From v5 one has \(d_j=-c_j\cos(2^j\theta)\). For \(j\ge1\), positivity of \(d_j\) is equivalent to \(\{2^{j-1}x\}\in(1/4,3/4)\), hence to \(b_j\ne b_{j+1}\). Endpoints would be dyadic rationals and are excluded. At each change, \(E_j=d_j\equiv7\bmod8\), so \((-2/E_j)=-1\) as a Jacobi symbol. Thus a prime inert in \(\mathbb Q(\sqrt{-2})\) occurs to odd valuation in this layer. All these witnesses are distinct by disjoint support, yielding infinitely many without any quantitative approximation theorem.

If \(\mu(x)\le M\), consecutive change indices \(j_i,j_{i+1}\) satisfy \(j_{i+1}\le (M+o(1))j_i\). Indeed after digit \(j_i\) there are \(j_{i+1}-j_i\) equal digits, giving a dyadic rational with denominator \(2^{j_i}\) within \(2^{-j_{i+1}}\) of \(x\); this rational may be on either side, with the upper endpoint used for a run of ones. For every \(R>M\) and all large indices the ratio is at most \(R\). If \(j_t<N\le j_{t+1}\), backwards iteration gives \(j_{t-h}\ge N/R^{h+1}\) for all \(h\) within that range. Since each selected prime is at least \(2^{j+3}-1>2^j\), summing and then sending \(R\downarrow M\) proves
\[
 \liminf_{N\to\infty}\frac1N\log\!\prod_{\substack{p\ \mathrm{inert}\\
  v_p(E_j)\ \mathrm{odd}\ \mathrm{for\ some}\ j<N}}p
 \ \ge\ \frac{\log2}{M-1}.
\]
Here \(M=3\) uses the external Chudnovsky bound inspected in the earlier audit. The finite irrationality measure from v5 also suffices with its larger exponent. An odd valuation can exceed one.

## Large least prime factors along some progressions of depths

Fix a positive integer \(B\), and set \(L=\operatorname{lcm}(1,2,\ldots,4B+1)\). For every \(m>2\) with \(m\equiv2\bmod L\), each of the integers \(k2^m\pm1\), \(1\le k\le B\), is composite. The odd number \(4k\pm1\ge3\) divides it, since the multiplicative order of 2 modulo \(4k\pm1\) is at most \(4B+1\) and hence divides \(L\). The divisor is strictly smaller than the candidate. At layer \(j=m-3\) every prime has the shape \(k2^m\pm1\) by the sharpened order bound. Consequently every prime factor of \(E_j\) exceeds \(B2^{j+3}-1\) on this positive-density progression of depths. Choosing \(m=2+L\) as \(B\to\infty\) and using \(\log\operatorname{lcm}(1,\ldots,X)\sim X\) (the prime number theorem) gives, along an unbounded sequence of depths,
\[
  P^{-}(E_j)\ge (1/4-o(1))\,2^{j+3}\log j,
\]
where \(P^{-}\) denotes the least prime factor. This is a divisibility argument about individual primes. It gives no matching estimate for their exponents or total defect.

An independent progression sieve with a modular torus order test reproduced the same 27 prime/layer/multiplicity flags through $10^{13}$.

## Reproduction

The prime sieve uses C++17 and GMP. The initial certificates and the two independent implementations of the Hecke computation use Python with `cypari` or `cypari2`. The finite fifth-power certificate uses only Python's standard library.

```sh
python3 abc_fixed_seed_powers.py
python3 abc_gap_seven_fifth_powers.py
g++ -O3 -std=c++17 abc_fixed_seed_sieve.cpp -lgmpxx -lgmp -o /tmp/fixed-seed-sieve
/tmp/fixed-seed-sieve 100000000000000 8
```
