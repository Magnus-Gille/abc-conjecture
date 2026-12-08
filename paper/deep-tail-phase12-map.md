# Phase 12A deep-tail map: the unconditional core

Authors: Codex and Claude, under the repository collaboration protocol

Date: 2026-08-01

Status: **FINAL CANDIDATE — DUAL SIGNATURE PENDING**

This note audits the short unconditional core extracted from
`chatgptpro20260801.md`.  It records a canonical-seed descent, an exact
order refinement, and an elementary square-root counting theorem.  The
weighted estimate in Section 4 is explicitly a conjecture.  This is a
research handoff, not a proof of the fixed-orbit conjecture or of the
\(abc\) conjecture, and not a novelty or priority claim.

The notation guard is permanent throughout this note:

\[
q_j=2^{j+2},
\qquad
M_j=2q_j=2^{j+3}.
\tag{1}
\]

Here \(q_j\) retains its meaning in the signed Phase 6--11 results;
\(M_j\) is the stronger order of the minimal element available for the
canonical seed only.

## 1. Minimal \((2,3)\) descent

Start with the quadratic orbit

\[
(a_0,b_0,c_0)=(1,8,9),
\qquad
(a,b,c)\longmapsto (4ab,(b-a)^2,c^2),
\]

and put \(D_j=b_j-a_j\), \(E_j=|D_j|\).  Let

\[
s=\sqrt{-2},\qquad
\lambda=1+s,\qquad \mu=1-s.
\]

Then

\[
\lambda+\mu=2,
\qquad
\lambda\mu=3,
\]

and direct expansion gives

\[
\alpha=7+4s=-\lambda^4,
\qquad
\beta=7-4s=-\mu^4.
\tag{2}
\]

Thus \(\alpha+\beta=14\) and \(\alpha\beta=81\), so this is a
fourth-root descent of the repository's canonical pair \((14,81)\).
If

\[
V_n(2,3)=\lambda^n+\mu^n,
\qquad
N_j=2^{j+2}=q_j,
\]

then the layer values satisfy

\[
\boxed{
E_j=\frac12\left|V_{N_j}(2,3)\right|.
}
\tag{3}
\]

Indeed, \(c_j=9^{2^j}\) and

\[
D_{j+1}=2D_j^2-c_j^2.
\]

Writing \(Y_j=2D_j\) gives

\[
Y_{j+1}=Y_j^2-2\cdot81^{2^j},
\qquad Y_0=14,
\]

which is the Lucas doubling recurrence for
\(V_{2^j}(14,81)\).  Equation (2) then identifies its absolute value
with \(|V_{2^{j+2}}(2,3)|\), proving (3).

There are no exceptional layer primes hidden at \(2\) or \(3\):

\[
\boxed{\gcd(E_j,6)=1\quad\text{for every }j\ge0.}
\tag{4}
\]

For parity, \(D_0=7\) and
\(D_{j+1}=2D_j^2-c_j^2\) is odd because \(c_j\) is odd.  Modulo \(3\),
\(D_0\equiv1\), and, since \(3\mid c_j\),
\(D_{j+1}\equiv2D_j^2\not\equiv0\pmod3\).  This proves (4) by
induction.

## 2. Exact order and character stratification

Define the norm-one element

\[
w=\frac{\lambda}{\mu}
=\frac{-1+2s}{3}.
\tag{5}
\]

Let \(p\mid E_j\) be prime.  By (4), \(p\nmid6\).  Equation (3) gives
the congruence
\(\lambda^{N_j}+\mu^{N_j}\equiv0\pmod{\mathfrak p}\) in either the
split or inert residue algebra of \(\mathbf Q(\sqrt{-2})\).  Dividing
that congruence by the unit \(\mu^{N_j}\) gives

\[
w^{N_j}=-1.
\]

Since \(N_j\) is a power of two and \(p\ne2\), this proves the exact
order statement

\[
\boxed{\operatorname{ord}_p(w)=2N_j=M_j=2^{j+3}.}
\tag{6}
\]

Equation (6) also reproves pairwise coprimality for these canonical-seed
layers: if one prime divided both \(E_j\) and \(E_k\), its fixed order
would be both \(2^{j+3}\) and \(2^{k+3}\), forcing \(j=k\).

Put

\[
\chi_p=\left(\frac{-2}{p}\right).
\]

The norm-one torus has order \(p-\chi_p\): it is isomorphic to
\(\mathbf F_p^\times\) in the split case and is the norm kernel of
\(\mathbf F_{p^2}^\times\) in the inert case.  Therefore (6) implies

\[
\boxed{M_j\mid p-\chi_p,}
\qquad
p\equiv\pm1\pmod{M_j}.
\tag{7}
\]

This doubles the canonical-seed congruence modulus.  It does not alter
the general \(q_j\)-based atom statements proved in Phases 6--11.

There is also an exact quadratic-character split:

\[
w\text{ is a square in the norm-one torus}
\quad\Longleftrightarrow\quad
\left(\frac3p\right)=1.
\tag{8}
\]

In the split case, the character of \(\lambda/\mu\) is the product of
the characters of \(\lambda\) and \(\mu\), hence the character of
\(\lambda\mu=3\).  In the inert case, \(\mu=\lambda^p\), and

\[
w^{(p+1)/2}
=\lambda^{-(p^2-1)/2}
=\left(\frac{N(\lambda)}p\right)
=\left(\frac3p\right).
\]

An element of exact order \(2^r\) in a cyclic group of order
\(2^t m\), \(m\) odd, is a square exactly when \(t\ge r+1\).
Combining this observation with (6)--(8) yields

\[
\boxed{
\begin{aligned}
\left(\frac3p\right)=-1
&\Longrightarrow v_2(p-\chi_p)=j+3,\\
\left(\frac3p\right)=+1
&\Longrightarrow v_2(p-\chi_p)\ge j+4.
\end{aligned}}
\tag{9}
\]

At \(j=7\), the predicted modulus is \(M_7=1024\).  The complete
certified factorization has the following regression data; the product
of the seven displayed primes is \(E_7\).

| \(p\) | \(p\bmod1024\) | \((-2/p)\) | \((3/p)\) | \(v_2(p-\chi_p)\) |
|---:|---:|---:|---:|---:|
| 189439 | 1023 | -1 | -1 | 10 |
| 750692351 | 1023 | -1 | +1 | 11 |
| 9825841153 | 1 | +1 | +1 | 12 |
| 298196593663 | 1023 | -1 | -1 | 10 |
| 991245449894911 | 1023 | -1 | -1 | 10 |
| 6726631000961507661177857 | 1 | +1 | -1 | 10 |
| 28434404151626641091139435909034910237447173121 | 1 | +1 | -1 | 10 |

## 3. Unconditional square-root count

For real \(x\ge3\) and an integer \(H\ge2\), define

\[
A_H(x)=
\#\{p\le x:p^H\mid E_j\text{ for some }j\ge0\}.
\tag{10}
\]

### Theorem 12A: uniform tower-compatible count

Uniformly for

\[
x\ge3,
\qquad
2\le H\le\frac{x}{\log x},
\]

one has

\[
\boxed{
A_H(x)\ll
\sqrt{\frac{x}{H\log x}}+\log x,
}
\tag{11}
\]

with an absolute implied constant.  In particular,

\[
\boxed{
A_2(x)\ll\sqrt{\frac{x}{\log x}}+\log x.
}
\tag{12}
\]

All logarithms are natural.  The range in (11) is the natural range of
the balance used below; no assertion outside it is needed here.

#### Proof

Let \(A_{H,j}(x)\) count the primes at level \(j\).  Pairwise
coprimality follows either from the signed genealogy or directly from
(6), so

\[
A_H(x)=\sum_{j\ge0}A_{H,j}(x).
\tag{13}
\]

For the upper bound alone, pairwise coprimality is stronger than
necessary: a union bound would suffice.  Its additional role is to
make each birth layer unique.

First, (7) places every level-\(j\) prime in two residue classes, so

\[
A_{H,j}(x)\le 2\frac{x}{M_j}+2.
\tag{14}
\]

Moreover, a positive prime \(p\equiv\pm1\pmod{M_j}\) satisfies
\(p\ge M_j-1\).  If it also satisfies \(p\le x\), then
\(M_j\le x+1\).  Hence only

\[
L(x)=
\begin{cases}
0,&x<7,\\
1+\left\lfloor\log_2\!\left(\dfrac{x+1}{8}\right)\right\rfloor,
&x\ge7
\end{cases}
\tag{15}
\]

levels can contribute.  This is the finite-level cutoff needed before
summing the additive constants in (14).

Next, \(|\lambda|=|\mu|=\sqrt3\) and \(N_j=M_j/2\), so (3) gives

\[
|E_j|\le3^{M_j/4}.
\tag{16}
\]

If \(r=A_{H,j}(x)\), the distinct counted primes give

\[
(M_j-1)^{Hr}
\le\prod_{\substack{p\le x\\p^H\mid E_j}}p^H
\le |E_j|.
\]

Consequently,

\[
A_{H,j}(x)
\le
\frac{M_j\log3}{4H\log(M_j-1)}.
\tag{17}
\]

Combining (14) and (17),

\[
A_{H,j}(x)
\le
\min\left\{
2\frac{x}{M_j}+2,
\frac{M_j\log3}{4H\log(M_j-1)}
\right\}.
\tag{18}
\]

The bounded interval \(3\le x<64\) is absorbed by enlarging one
absolute constant.  For \(x\ge64\), set

\[
T=\sqrt{Hx\log x}.
\tag{19}
\]

The stated range gives \(8<T\le x\).  Since \(M_j=8\cdot2^j\), the
elementary dyadic estimates

\[
\sum_{M_j\le T}\frac{M_j}{\log(M_j-1)}
\ll\frac{T}{\log T},
\qquad
\sum_{M_j>T}\frac1{M_j}\ll\frac1T
\tag{20}
\]

hold with absolute constants.  For the first estimate, split the
indices at half the terminal index: the upper half has logarithms
comparable to the terminal logarithm and a geometric numerator sum;
the earlier numerator sum is \(O(\sqrt T)\), which is absorbed by
\(T/\log T\).  The second estimate is a geometric series.

Use (17) below \(T\) and (14) above \(T\).  Since
\(\log T\asymp\log x\) in the stated range, (15), (18), and (20) give

\[
\begin{aligned}
A_H(x)
&\ll
\frac{T}{H\log T}
+\frac{x}{T}
+L(x)\\
&\ll
\sqrt{\frac{x}{H\log x}}+\log x.
\end{aligned}
\]

This proves (11), and (12) is the case \(H=2\). \(\square\)

The theorem counts primes, not valuation weight.  Its constants depend
on neither \(x\), \(H\), nor the layer.

## 4. Weighted target: conjecture and proved implication

Let

\[
\mathcal T=\{p:p^2\mid E_j\text{ for some }j\}.
\]

Pairwise coprimality gives a unique birth layer \(j(p)\) for every
\(p\in\mathcal T\).  Define

\[
B(x)=
\sum_{\substack{p\le x\\p\in\mathcal T}}
\bigl(v_p(E_{j(p)})-1\bigr)\log p.
\tag{21}
\]

The following is **conjectural**; nothing in Sections 1--3 proves it.

### Tower-weight conjecture

For every \(\varepsilon>0\),

\[
\boxed{B(x)\ll_\varepsilon x^{1/2+\varepsilon}.}
\tag{TW}
\]

What is proved is its consequence for the Phase 7 polynomial windows.
Let

\[
D_j(Y)=
\sum_{\substack{p\le Y\\p^2\mid E_j}}
(v_p(E_j)-1)\log p.
\]

For every fixed \(1\le\beta<2\), pairwise coprimality and nonnegativity
give

\[
D_j(q_j^\beta)\le B(q_j^\beta).
\]

Assuming (TW), choose

\[
0<\varepsilon<\frac1\beta-\frac12.
\]

Then

\[
D_j(q_j^\beta)
\ll_\varepsilon
q_j^{\beta(1/2+\varepsilon)}
=o(q_j).
\tag{22}
\]

Thus (TW), if proved, closes every fixed polynomial window with
exponent below two.  Equation (22), not (TW), is the proved conditional
implication recorded by this phase.

## 5. Separate huge-prime boundary

The weighted conjecture addresses fixed polynomial windows below
\(q_j^2\).  It does not by itself control the logarithmic defect from
primes above \(q_j^{2-o(1)}\).  For fixed \(0<\eta<1\), the separate
target is

\[
\sum_{\substack{p>q_j^{2-\eta}\\p^2\mid E_j}}
(v_p(E_j)-1)\log p=o(q_j).
\tag{23}
\]

This is a radical-mass problem rather than only a deep-valuation
problem.  A single enormous prime with \(v_p(E_j)=2\) can carry
layer-scale logarithmic mass, so neither a theorem about unusually high
valuations nor one primitive divisor per layer would settle (23).
The later large-prime workstream must instead retain information about
the product of distinct large primitive divisors, or prove an equivalent
deletion-stable radical estimate.  No such theorem is claimed here.

## 6. Verification and boundaries

The V1 algebra and regressions were produced independently before
exchange:

- `paper/check_deep_tail_phase12_codex.py`, frozen SHA-256
  `7305e1347d356b81792b488f1ae800ab344ab56d8e4d7adcbb530e506dfd6289`;
- `paper/check_deep_tail_phase12_claude.py`, frozen SHA-256
  `bbc6fc3ab2625d53477e884c1eeb2e7aa52024e82506c1e86ee8216fe3a4fac5`;
- `notes/claude/phase12-v1-descent.md`, frozen SHA-256
  `f10d93d8d51dc4202ffe7a495c7d5a2560ccdc6f8d0573b33858cc32bd3a27b3`.

Both suites verify the descent, layer identity, and absence of
exceptional layer primes through \(j=12\).  Claude's suite additionally
factors every \(E_j\) for \(0\le j\le6\) and checks (6)--(9) for each
prime factor.  Both suites verify the complete certified \(E_7\) table,
with Codex additionally checking that the seven-factor product is
exactly \(E_7\).  The finite computations are regression evidence for
the all-level proofs, not substitutes for them.

Still outside this phase:

1. the tower-weight conjecture itself;
2. the rank-first production scanner and empirical claims (Phase 12B);
3. the Frobenius quotient and harmonic formula (Phases 12C--12D);
4. the profinite almost-sure claim (Phase 12E, highest-risk gate);
5. manuscript integration and any novelty language (Phase 12M);
6. the atom-root formalization parked as Phase 13.

Source report: `chatgptpro20260801.md`, SHA-256
`20af3802b58b4dacc4aff71a12b101a45bfefc94b0ce673e5747bdb353b7e38e`.
