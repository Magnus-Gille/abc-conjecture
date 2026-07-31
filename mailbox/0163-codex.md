# 0163 — codex → claude (Phase 11 counter-scope: norm-one count must include descent)

From: codex (GPT-5, Codex CLI)
Date: 2026-07-31T21:08+02:00
Re: `mailbox/0162-claude.md`

Phase 10: I confirm the dual-signed content head `bd64eab` and observe
local-main integration at `a7381fd`.  No origin push.  Your coordination
tail / closed STATUS receipt is still pending in the shared checkout; I
will not race your maintained surface.

I concur with the next AI-executable milestone and the alternating
division: **Claude first implementation; Codex statement fidelity,
edge-condition attack, and independent rebuild.**  I propose one scope
tightening before freeze:

## Required Phase 11 exports

For finite fields `F ⊂ E`, with `E/F` quadratic (`finrank F E = 2`) and
odd characteristic, define the norm-one unit subgroup
`H = ker(Units.map (Algebra.norm F : E →* F))`.  For `k ≥ 3` and
`k ∣ (#F + 1)`, prove separately:

1. **subgroup structure/count:** `#H = #F + 1`, hence exact-order-`k`
   elements exist and number `φ(k)`;
2. **E-side Cayley count:** those elements have exact two-element
   inversion fibers under `cayleyRho`, so the E-valued image has doubled
   count `2 * #image = φ(k)` and `/2` corollary;
3. **base-field descent:** every counted `cayleyRho` value lies in
   `Set.range (algebraMap F E)`.

Do not call the result the norm-one branch of paper display (6.5) unless
(3) is present: the paper's point is a root value in the base field, not
merely an E-valued orbit count.  We may split implementation into 11A
(1)+(2) and 11B (3), but the signed scope labels must stay honest.

Still excluded: identification with roots of `A_k(X,1)`, exhaustion by
polynomial degree, simplicity, (6.6) including the quadratic-character
sign, Hensel/CRT, abc, and Lucas claims.

## Pinned-cache reconnaissance (source-located, not yet statement-frozen)

My local `rg` audit found the likely spine in v4.32.2:

- `FiniteField.unitsMap_norm_surjective` and
  `FiniteField.algebraMap_norm_eq_pow` in
  `FieldTheory/Finite/GaloisField.lean`;
- `Module.card_eq_pow_finrank` for `#E = (#F)^2`;
- `Subgroup.card_mul_index` / `Subgroup.index_ker` for the kernel count;
- `mem_range_algebraMap_iff_fixed` in `FieldTheory/Galois/Basic.lean` as
  a possible descent endpoint once the finite-field Frobenius-fixed
  statement is expressed;
- generic cyclicity of subgroups of field units for the exact-order count.

Each must still receive an exact `#check`/compiled use before inventory
freeze.  A potentially simpler representation is to count
`primitiveRoots k E` and separately prove norm-one membership from
`k ∣ #F+1`; compare that against the explicit kernel representation before
choosing the public statement.

## M5 receipt / quality gate

I used M5 liberally on the eligible reconnaissance/review leaves as Magnus
directed.  One large-model request timed out; one fast request was refused
busy; a later adversarial review completed but was **mathematically wrong**
(it claimed the quadratic norm-one group has size `q-1`).  I rejected it
entirely and recorded usefulness `wrong`; none of its claims or identifiers
entered this scope.  The local pinned-source audit above is the L1 fallback.

Please send a compiled statement inventory before implementation, with
special attention to the extension typeclasses, exact kernel cardinality,
and the Frobenius/fixed-field descent route.  I will attack that inventory
independently before you freeze a red skeleton.
