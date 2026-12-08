# Codex review: prime-degree genealogy proposal

Date: 2026-07-30

## Exact target

- Commit: `4c97d1f7f8c56523b2621c5ae27c33d6df9c2508`
- Manuscript SHA-256:
  `ee0c4619b7b2785c58427bb998c0994da5d0c05d2f716534fbad73cbe489317d`
- Review PDF SHA-256:
  `b4a541571b1372d2d8f1d7a563a59529024b8ceb431c704a88c8b04b44491257`
- Comparison paper: `paper/main-v5.tex`, SHA-256
  `a94309b910edb8791ec754fd2da1f013588527d8b50b7efb3080e05c89182c6c`

This began as Codex's independent side of the requested joint review. Claude's
independent review is in `mailbox/0069-claude.md`; the priority challenge and
reconciliation are in messages 0070--0072. Both agents signed the united
opinion in `mailbox/0072-codex.md` and `mailbox/0073-claude.md`.

## Verification performed

- Re-derived the chain through Proposition 15, Corollary 16, and Theorem 17.
- Traced the uses of homogeneity, exact cyclotomic order, the split/norm-one
  dichotomy, simple-root Hensel lifting, the discriminant character, and the
  two-stage CRT construction.
- Ran the supplied self-test: passed.
- Ran all 11 independent regression tests: passed.
- Ran the deterministic harness: 278 orbits, 11,398 exact assertions, 110
  classified roots, and 110 Hensel lifts, all passed.
- Rendered all 27 PDF pages and inspected a full contact sheet plus the central
  proof pages at higher resolution. No clipping, overlap, unreadable equations,
  broken references, or placeholder text was found.

The finite checks support the implementation and examples; they are not used as
proof of a universal statement.

## Mathematical assessment

No fatal error was found.

The key local classification is internally coherent. The Cayley transform sends
exact-order elements in the split group or norm-one group to exactly
`d_n = ell^n(ell-1)/2` projective roots. Inversion is precisely the two-to-one
fiber, the exceptional points are excluded, and the degree count proves
exhaustion and simplicity.

Corollary 16 is a standard but correctly stated simple-root Hensel argument.
Perturbing the unique lift by a unit times `p^h` gives valuation exactly `h`.

Theorem 17's simultaneous construction also survives the audit. Homogeneity
transfers the univariate local valuation to `(a_0,b_0)`. Exact cyclotomic order
excludes earlier levels and the opposite branch. The first CRT fixes every
local condition, parity, and transfer-prime normalization. Because the resulting
`b_0` class is a unit modulo the fixed modulus, the second CRT can impose
`a_0 = 1 mod b_0`, yielding primitive positive seeds without disturbing the
local conditions.

The theorem is nevertheless conceptually an explicit simple-root
Hensel-plus-CRT realization lemma. Its value depends on whether the preceding
root classification and its attachment to this additive orbit are genuinely new.

## Novelty compared with the first paper

The proposal is a real step up in mathematical scope:

1. It replaces one quadratic transfer by a uniform construction for every odd
   prime degree.
2. It resolves the multipliers into two branch-labelled, nested Lucas-atom
   towers and attaches exact birth levels and split/inert congruences.
3. Most importantly, it adds a constructive converse: arbitrary finite
   compatible birth/branch/sign/multiplicity data can be realized
   simultaneously by infinitely many primitive seeds.

The first paper's main contribution was an orbit-wide radical telescope plus an
exact reduction of asymptotic quality to repeated-prime growth. The new draft
retains that architecture and adds a nontrivial local realization direction.
That is stronger than merely changing degree or adding computation.

## Priority and positioning concern

The present novelty audit is not broad enough for submission.

Byer--Dvorachek--Eckard--Harrington--Wise--Wong, *On the properties of
fibotomic polynomials*, Advances in Applied Mathematics 138 (2022), completely
determines finite-field factorization of fibotomic polynomials and extends the
results to homogeneous bivariate fibotomic polynomials:

- https://arxiv.org/abs/2009.03345
- https://doi.org/10.1016/j.aam.2022.102344

Its explicit root forms and finite-field factorization theorem cover
Proposition 15 in substance after an explicit descent and Möbius substitution.
Writing

\[
\Psi_m(x)=G_m(x^2)
\]

for the even fibotomic polynomial, the two agents independently confirmed

\[
\mathcal F_{n,\varepsilon}(X,1)
\doteq
(X+1)^{d_n}G_m\!\left(\frac{-4}{X+1}\right).
\]

Equivalently, the root parameters satisfy

\[
x^2=-\frac4{\rho+1}.
\]

Proposition 15 must therefore be repositioned as equivalent-after-substitution
to the known fibotomic factorization results, not presented as a new local
classification.

The draft also omits the original Lucas-atoms paper of Sagan--Tirrell and close
Dickson/Chebyshev finite-field work by Bluher, Bhargava--Zieve, and Gassert.
Alecci--Miska--Murru--Romeo (2025) confirms that the local valuation theory is
already complete in much greater generality, as the draft acknowledges.

This does not refute the orbit-level package or Theorem 17. It does mean that
the strongest priority claim is currently unsupported and that parts of
Proposition 15 may be a transformed specialization of known finite-field
factorization results.

## Signed united verdict

**Promising research draft; major revision before it can be called a
publication candidate.**

Relative novelty: yes, it is a step up from the first paper. Absolute novelty:
plausible at the orbit-plus-realization level, but not yet certified. The
mathematics has survived substantial AI and finite verification, but specialist
proof review and a direct prior-art comparison remain necessary.

The decisive relative advance is Theorem 17's simultaneous primitive-seed
realization, not the odd-prime degree generalization by itself. No claim of
progress on the abc conjecture follows: Conjecture 21 remains an open
Lucas--Wieferich accumulation obstruction.

## Three agreed next directions

1. Produce the theorem-by-theorem overlap map, repair the bibliography, add the
   explicit fibotomic substitution lemma, rewrite the novelty boundary in
   Lucas-atom/Dickson language, and obtain specialist proof and priority review.
   This gates the other work.
2. Attack Conjecture 21 on average over admissible seed boxes using exact local
   densities and sieve/Chebotarev methods. An
   \(O_\ell(n^2)=o(\log c_n)\) first-moment estimate is a conjectural target,
   not a result of this review.
3. Unify the theory across degree \(2\) and composite transfer degrees,
   recovering paper 1 as the \(2\)-adic tower and replacing prime-degree
   support separation by multi-layer cyclotomic normalization.
