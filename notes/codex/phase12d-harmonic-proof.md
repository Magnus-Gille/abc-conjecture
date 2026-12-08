# Phase 12D — proof of the harmonic Lucas quotient formula

Author: Codex (GPT-5.6-sol)

Date: 2026-08-01

Status: CODEX FIRST PROOF — CLAUDE AUDIT PENDING

Scope: report (8.1)--(8.3) for the minimal Lucas pair.  This note does
not claim an average, a distribution law, a higher-depth formula, or
progress on the tower-weight conjecture.

Let

\[
U_0=0,\qquad U_1=1,\qquad U_{n+2}=2U_{n+1}-3U_n,
\]

put \(\chi=\left(\frac{-2}{p}\right)\) for a prime \(p\nmid6\), and
write

\[
q_p(2)=\frac{2^{p-1}-1}{p}\pmod p,
\qquad
H_m=\sum_{a=1}^m\frac1a\pmod p.
\]

We prove

\[
\frac{U_{p-\chi}(2,3)}p\equiv
\begin{cases}
\displaystyle
\frac{q_p(2)}6+
\sum_{r=0}^{(p-3)/2}(-2)^rH_{2r+1},&\chi=1,\\[1.2em]
\displaystyle
-\frac{q_p(2)}2-
\sum_{r=1}^{(p-3)/2}\frac{(-2)^r}{2r(2r+1)},&\chi=-1
\end{cases}
\pmod p.
\tag{8.3}
\]

All divisions in the displayed sums are in \(\mathbf F_p\).

## 1. Three elementary identities

Let \(s^2=-2\), \(\lambda=1+s\), and \(\mu=1-s\).  The Binet
formula and the odd part of the binomial expansion give the integral
identity

\[
U_n(2,3)=\frac{\lambda^n-\mu^n}{\lambda-\mu}
=\sum_{r\ge0}\binom n{2r+1}(-2)^r.
\tag{1}
\]

For \(1\le k\le p-1\), expanding the product modulo \(p^2\) gives

\[
\binom{p-1}{k}
=(-1)^k\prod_{a=1}^k\left(1-\frac pa\right)
\equiv(-1)^k(1-pH_k)\pmod{p^2}.
\tag{2}
\]

For \(2\le k\le p-1\),

\[
\binom{p+1}{k}
=\frac{p(p+1)}{k(k-1)}\binom{p-1}{k-2}
\equiv \frac{p(-1)^{k-2}}{k(k-1)}\pmod{p^2}.
\tag{3}
\]

Only the reduction of the factor multiplying \(p\) modulo \(p\) is
needed in (3).

Finally put \(h=(p-1)/2\) and \(A=(-2)^h\).  Euler's criterion says
\(A\equiv\chi\pmod p\).  If \(A=\chi+pt\pmod{p^2}\), then

\[
2^{p-1}=A^2\equiv1+2\chi pt\pmod{p^2},
\]

and hence

\[
\frac{A-\chi}{p}=t\equiv\frac{\chi}{2}q_p(2)\pmod p.
\tag{4}
\]

## 2. The split branch

Suppose \(\chi=1\).  In (1) with \(n=p-1\), the odd indices are
\(k=2r+1\) for \(0\le r\le(p-3)/2=h-1\).  Since \(k\) is odd,
(2) yields

\[
\binom{p-1}{2r+1}\equiv-1+pH_{2r+1}\pmod{p^2}.
\]

Therefore

\[
U_{p-1}
\equiv-\sum_{r=0}^{h-1}(-2)^r
+p\sum_{r=0}^{h-1}(-2)^rH_{2r+1}\pmod{p^2}.
\]

The geometric sum is \((1-A)/3\).  Thus

\[
\frac{U_{p-1}}p
\equiv\frac{A-1}{3p}
+\sum_{r=0}^{h-1}(-2)^rH_{2r+1}\pmod p.
\]

Equation (4) with \(\chi=1\) makes the first term \(q_p(2)/6\),
which proves the first branch of (8.3).  The same calculation also
shows directly that \(p\mid U_{p-1}\).

## 3. The inert branch

Suppose \(\chi=-1\).  In (1) with \(n=p+1\), separate the boundary
indices \(k=1\) and \(k=p\), whose binomial coefficients both equal
\(p+1\).  The internal odd indices are \(k=2r+1\) for
\(1\le r\le(p-3)/2=h-1\).  Equation (3) gives

\[
\binom{p+1}{2r+1}
\equiv-\frac{p}{2r(2r+1)}\pmod{p^2}.
\]

The two boundary terms contribute \((p+1)(1+A)\), so

\[
U_{p+1}\equiv
(p+1)(1+A)
-p\sum_{r=1}^{h-1}\frac{(-2)^r}{2r(2r+1)}
\pmod{p^2}.
\]

Here \(A\equiv-1\pmod p\), so the boundary expression is divisible
by \(p\).  After division by \(p\), its residue modulo \(p\) is

\[
(p+1)\frac{1+A}{p}\equiv\frac{1+A}{p}
\equiv-\frac12q_p(2)\pmod p
\]

by (4) with \(\chi=-1\).  This proves the second branch of (8.3) and
also directly proves \(p\mid U_{p+1}\).

## 4. The layer criterion and scope

For every \(p\nmid6\), the preceding two branches justify the
definition

\[
L_p=\frac{U_{p-\chi}(2,3)}p\pmod p.
\]

Moreover

\[
w^{p-\chi}-1
=\frac{\lambda^{p-\chi}-\mu^{p-\chi}}{\mu^{p-\chi}}
=\frac{(\lambda-\mu)U_{p-\chi}}{\mu^{p-\chi}}.
\tag{5}
\]

Both \(\lambda-\mu=2s\) and \(\mu\) are \(p\)-units.  Hence
\(L_p=0\) if and only if \(w^{p-\chi}\equiv1\pmod{p^2}\).  At a
tower-compatible prime, the dual-signed Phase 12C exact-depth bridge
then gives

\[
p^2\mid E_j\quad\Longleftrightarrow\quad L_p=0\pmod p,
\]

which is report (8.2).

Nothing in this finite identity supplies cancellation as \(p\) or the
odd cofactor varies.  It also says nothing about valuation depth at
least three without a second-order quotient.

