# Phase 12E independent audit reference — profinite almost-sure corollary

Author: Codex (GPT-5.6-sol)

Date: 2026-08-01

Status: frozen before opening any Claude Phase 12E proof

Sources inspected: report §11; the dual-signed all-degree local root
count and bounded iterated local mean; the Phase 5 diagonal retraction.
This is an adversarial checklist, not a proof verdict.

## Target statement

For fixed degree \(d\ge2\), sample an admissible primitive profinite
seed.  The intended random variable is

\[
D_\infty=
\sum_{j\ge0}\sum_{p\nmid2d}\sum_{h\ge2}
\log p\,\mathbf 1_{p^h\mid E_{d,j}}.
\]

The target is

\[
\mathbf E D_\infty=\lim_{n\to\infty}L_d(n)\le C_d<\infty,
\]

and hence, almost surely, only finitely many pairs \((j,p)\) satisfy
\(p^2\mid E_{d,j}\).  After the fixed-prime support is handled, this
should imply that sufficiently high normalized layers are squarefree
and that the cumulative powerful part \(W_{d,n}\) stabilizes.

## Required proof obligations

1. **Probability space.** Define the admissible profinite seed space
   explicitly as the product of primitive local seed spaces, with the
   opposite-parity and \(d\)-admissibility conditions at primes
   dividing \(2d\).  “Haar probability” must mean normalized
   conditional Haar/product measure; the admissible set is not itself
   a group.  State why it has positive measure and why the normalized
   measure factorizes over primes.

2. **Measurability.** For every \((j,p,h)\), prove that
   \(\{p^h\mid E_{d,j}\}\) is a measurable cylinder event.  Define
   \(D_n\) and \(D_\infty\) as nonnegative extended measurable random
   variables; do not assume a priori that their sums are finite.

3. **Direct local probability.** Derive the event probability in the
   profinite model directly from the signed simple-root count and
   Hensel lifting.  Do not infer it merely from an iterated integer-box
   limit.  If

   \[
   N_{d,j}(p)=
   \sum_{\substack{k\in\Lambda_{d,j}\\
   k\mid p-1\ \mathrm{or}\ k\mid p+1}}
   \frac{\varphi(k)}2,
   \]

   the required density is

   \[
   \Pr(p^h\mid E_{d,j})
   =\frac{N_{d,j}(p)}{p^{h-1}(p+1)}.
   \]

   Explain why different atom-root sets form a disjoint union rather
   than invoking independence.

4. **Tonelli at fixed layer cutoff.** Apply Tonelli to the nonnegative
   \((p,h)\)-sum and compute

   \[
   \mathbf E D_n
   =\sum_{j<n}\sum_{p\nmid2d}
   \frac{N_{d,j}(p)\log p}{p^2-1}
   =L_d(n).
   \]

   All index rearrangements and the geometric \(h\)-sum must be
   explicit.  No cross-prime or cross-level independence is needed.

5. **Monotone limit.** Verify \(D_n\uparrow D_\infty\) pointwise and
   use monotone convergence:

   \[
   \mathbf E D_\infty
   =\lim_nL_d(n)\le C_d.
   \]

   The existing uniform bound is sufficient; no unproved uniform
   integer-box tail may enter.

6. **Finite almost surely.** Supply the elementary implication that a
   nonnegative extended random variable with finite expectation is
   finite almost surely.  This must also rule out a local polynomial
   value that is zero in \(\mathbf Z_p\), which would contribute at
   every \(h\).

7. **From mass to finitely many events.** Since each squared-prime
   pair contributes at least \(\log3\), prove that finite \(D_\infty\)
   gives only finitely many \((j,p)\) with \(p^2\mid E_{d,j}\).  Also
   note that finite total mass forces every occurring valuation to be
   finite.

8. **Excluded-prime support.** The random variable omits
   \(p\mid2d\).  To conclude literal squarefreeness of the normalized
   layer, cite or prove that the admissibility/normalization makes
   every \(E_{d,j}\) a unit at those fixed primes.  Otherwise weaken
   the conclusion to squarefree away from \(2d\).

9. **Consequences.** Define \(W_{d,n}\) on the profinite sample from
   the finite prime-power data.  Show that finitely many exceptional
   levels and finite valuations make \(W_{d,n}\) eventually constant.
   If “normalized defect tends to zero” means
   \(\log W_{d,n}/d^n\to0\), state that deterministic normalization;
   do not invoke an undefined archimedean height of a profinite seed.

10. **Diagonal firewall.** State expressly that this is an internal
    theorem on a product of local probability spaces.  It neither
    identifies the full integer-box mean nor permits a moving prime
    cutoff.  It gives no almost-all integer-seed theorem and no result
    for the fixed rational seed \((1,8)\).  The Phase 5 large-square
    tail remains open.

## Blocking countermodels / failure modes

- Replacing direct product-space probabilities by fixed-modulus box
  limits and then allowing \(P=P(H)\) recreates the retracted Phase 5
  diagonal argument.
- Treating the globally primitive condition as though it were a finite
  cylinder can conceal the normalization by \(\prod_p(1-p^{-2})\).
- Calling atom events independent at a fixed prime loses the signed
  exact-order disjointness structure.
- Finite expectation of the number of events is not interchangeable
  with the weighted defect until the layer-cake \(h\)-sum is written.
- “Squarefree” without resolving the excluded primes overstates the
  actual random variable.

