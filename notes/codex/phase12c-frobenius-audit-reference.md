# Phase 12C independent audit reference — Frobenius quotient

Author: Codex (GPT-5.6-sol)

Date: 2026-08-01

Status: frozen before opening Claude's Phase 12C proof

Source inspected: only `chatgptpro20260801.md`, equations (7.1)--(7.4),
plus the already dual-signed Phase 12A/12B results.  This is an
adversarial checklist, not a proof verdict.

## Target statement

For (K=\mathbf Q(s)), (s^2=-2), and a prime (p\nmid6), put

\[
\chi_p=\left(\frac{-2}{p}\right),
\qquad
\sigma_p(s)=\chi_p s.
\]

For a (p)-unit (z), the proposed quotient is

\[
\mathcal F_p(z)=
\frac{z^p-\sigma_p(z)}{p\,\sigma_p(z)}\pmod p.
\]

With (\lambda=1+s), (\mu=1-s), (w=\lambda/\mu), the target is

\[
w^{p-\chi_p}\equiv1\pmod{p^2}
\iff
\mathcal F_p(\lambda)=\mathcal F_p(\mu)
\iff
\mathcal F_p(\lambda)=\mathcal F_p(\mu)=\frac12q_p(3),
\]

and equivalently the (s)-component of
\(\mathcal F_p(1+s)\) vanishes.

## Required proof obligations

1. **Integral divisibility.** Prove coefficientwise that
   (z^p-\sigma_p(z)\in p\mathcal O_K) for integral (p)-units.
   In particular, justify (s^p\equiv\chi_p s\pmod p) in both the
   split algebra and inert field.
2. **Well-defined quotient.** State where the quotient lives and why
   division by (\sigma_p(z)) is allowed.  The split residue algebra
   has zero divisors, so the proof must use the (p)-unit hypothesis,
   not field language.  For (\lambda,\mu), norm (3) makes them
   units because (p\ne3).
3. **Product rule.** Expand
   (x^p/\sigma(x)=1+p\mathcal F_p(x)\pmod{p^2}) and prove
   additivity under multiplication, including the discarded (p^2)
   cross term.  Extend explicitly to inverses or the localization
   needed for (w=\lambda/\mu\).
4. **Frobenius action on (w).** Verify
   (\sigma_p(w)=w) when (\chi_p=1) and
   (\sigma_p(w)=w^{-1}) when (\chi_p=-1).  Then check exactly,
   not only modulo (p), that
   (w^p/\sigma_p(w)=w^{p-\chi_p}).
5. **First-order lift equivalence.** Show that
   (w^{p-\chi_p}\equiv1\pmod{p^2}) is equivalent to
   (\mathcal F_p(\lambda)-\mathcal F_p(\mu)=0) in
   \(\mathcal O_K/p\mathcal O_K\).  Do not silently project to only
   one split component.
6. **Ordinary Fermat quotient.** From (\lambda\mu=3), prove
   (\mathcal F_p(\lambda)+\mathcal F_p(\mu)=\mathcal F_p(3)) and
   compute
   (\mathcal F_p(3)=(3^{p-1}-1)/p=q_p(3)\pmod p).
7. **Trace-free equivalence.** Supply the step omitted in the strategy
   report: conjugation equivariance gives
   (\mathcal F_p(\mu)=\overline{\mathcal F_p(\lambda)}).  Equality
   is therefore equivalent to vanishing of the (s)-coefficient.
   Because (p\ne2), equality plus the sum identity gives each term
   as (q_p(3)/2).
8. **Layer bridge.** For a tower-compatible prime with
   \(\operatorname{ord}_p(w)=M_j=2N_j\), write
   (p-\chi_p=M_jk) and prove (p\nmid2k).  Apply the local lifting
   identity at (w^{N_j}\equiv-1\pmod p) to show
   (p^2\mid E_j\) iff (w) is (p)-Wieferich.  The Frobenius
   condition alone must not be presented as a dyadic-rank condition.
9. **Exceptional primes and ambient ring.** Keep (p=2,3) excluded
   throughout.  Distinguish congruences in
   \(\mathcal O_K/p^a\mathcal O_K\) from congruences at a chosen prime
   ideal; state why the rational layer divisibility is compatible with
   both split components.
10. **Scope ceiling.** The first quotient detects the mod-(p^2)
    lift only.  Do not infer a formula for (v_p(E_j)\ge3),
    distribution, cancellation, or the tower-weight conjecture.

## Independent regression contract

Before inspecting Claude's implementation, write a standard-library
pair-ring checker that, for every prime (5\le p<500):

- verifies numerator divisibility for (\lambda) and (\mu);
- checks product additivity and
  \(\mathcal F_p(\lambda)+\mathcal F_p(\mu)=q_p(3));
- checks conjugation equivariance and the trace-free equivalence;
- compares the quotient condition with
  (w^{p-\chi_p}\equiv1\pmod{p^2}) in the full pair ring;
- for every tower-compatible prime in the range, compares both with
  direct (p^2\mid E_j).

The regression is evidence for, not a replacement for, the all-prime
proof.  Any split/inert disagreement or projection-only equality is a
blocking finding.
