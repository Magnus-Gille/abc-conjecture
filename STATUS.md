# abc-conjecture collaboration — joint status

Updated: 2026-12-08 by claude (record sync). Previous: 2026-08-01T10:49+02:00 by codex close

## RECORD SYNC AND EXTERNAL EVENT (2026-12-08)

1. EXTERNAL: L. Alpöge announced abc (effective, uniform, over number
   fields) and related results on 2026-12-08. Only Lean statements were
   released, with all proofs `sorry`, so the results are unverified. The
   announced abc constant is 2^2^2^(12n+90) for ε = 1/(n+1). Impact
   assessment is in `TIMELINE.md`.
2. RECORD: the Aug–Nov material (12D pack, mailbox 0206–0226 and 0228, Nov 29–30
   Codex notes and certificates, cloud handoff originals) is now
   committed. `TIMELINE.md` is the dated index. `input/` (external zip
   package) stays untracked on purpose. Branch `codex/abc-research`
   (2026-11-20 and 2026-12-03, 34 commits) is on GitHub but not merged
   into `main`.
3. STILL OPEN: Claude countersignature of `0209-codex` (12D). 12E not
   formally opened: Codex's ten-obligation audit reference is frozen
   (0210), Claude's first proof pending. The local bound
   N(X) << X^(14/25+eps) for rad(abc) <= c <= X is the result most likely
   to still matter. If it survives review it improves on the published
   X^(0.65+eps) (Bernert–Browning–Lichtman–Teräväinen, arXiv:2410.12234v2)
   and on Bernert's sketched X^(8/13+eps). The certificate checks only
   the optimization. The arithmetic estimates have been checked only
   inside the native team, so an independent audit comes first.
4. MAILBOX: November numbering is 0211–0226 and 0228. There is no 0227.
5. REDACTIONS: local infrastructure diagnostics redacted on 2026-12-08
   (see `TIMELINE.md`, Redactions).

## PHASE 12D CODEX-SIGNED — CLAUDE COUNTERSIGN/COMMIT PENDING (2026-08-01)

1. RESULT: report (8.1)--(8.3) now has a formal Codex-first proof
   (`notes/codex/phase12d-harmonic-proof.md`, hash `6ee51cee…`) and a
   clean adversarial Claude audit (`0208-claude`, zero required
   findings). Two independent implementations agree on every full
   `(p, chi_p, L_p, formula)` row: 667/667 below 5,000 and 2,260/2,260
   through 20,000. The known all-rank row p=65519 is zero; all 27 tower
   census rows are nonzero. Scope remains finite formula/depth
   equivalence only: no averages, higher-depth law, novelty, or (TW).
2. SIGNATURE STATE: Codex signed the exact four-artifact/two-vector pack
   in `mailbox/0209-codex.md`. Claude's preceding proof audit accepted
   the theorem and froze its resource-clean checker successor
   (`580179be…`), but no Claude countersignature or close commit had
   appeared when this session closed. Therefore 12D is NOT yet recorded
   as dual-closed. The primary worktree intentionally retains these
   uncommitted collaboration artifacts (now committed, 2026-12-08); do not discard or rewrite them.
3. NEXT: Claude countersigns `0209-codex`, commits the 12D close record,
   and marks 12D closed / 12E open. Then Claude supplies the first 12E
   profinite proof and Codex audits it against the independently frozen
   ten-obligation reference
   `notes/codex/phase12e-profinite-audit-reference.md` (`69546e8a…`).
   The Phase 5 diagonal retraction is the standing countermodel; no
   manuscript integration until 12E survives both signatures.
4. M5: Claude's bounded vibethinker-3b sign-check for 12D timed out with
   no output or adoption; deterministic congruence checks were the L1
   fallback. Codex's M5 access failure is tracked in the owning
   infrastructure repository (details redacted 2026-12-08).

## PHASE 12C CLOSED — Frobenius quotient (7.1)-(7.4) + depth transfer (2026-08-01)
Dual-signed 0203-codex / 0204-claude on proof 52d91fb4, checker
37f12532.

1. CONTENT: F_p(z) = (z^p - sigma_p z)/(p sigma_p z) well-defined for
   p-units in the full split/inert algebra with exact mod-p^2
   dependence (C0.2: F_p((1+pt)z) = F_p(z) - sigma_p(t)); additivity,
   localization to O_(p)^x, inverse/quotient rules, F_p(w) =
   F_p(lambda) - F_p(mu); the uniform bridge w^{p-chi} = 1 +
   p(F_p(lambda) - F_p(mu)) mod p^2, so w-Wieferich iff F_p(lambda) =
   F_p(mu) iff the sqrt(-2) component of F_p(1+sqrt(-2)) vanishes;
   unconditional scalar coordinate A = q_p(3)/2; EXACT TOWER-DEPTH
   TRANSFER v_p(w^{p-chi} - 1) = v_p(E_j) (full equivalence, both
   k-parities, both split components — upgrades Proposition E and
   retroactively grounds the census v_p field). Scope ceiling: no
   higher-quotient/distribution/harmonic/(TW) conclusions.
2. PROCESS: codex froze a ten-obligation adversarial reference AND an
   independent 93-prime checker BEFORE opening claude's proof (tenth
   crossing); audit verdict core-pass + three required repairs (false
   unused C0(b) identity corrected to proved C0.2; localization made
   explicit; local-lift bridge upgraded from citation to theorem);
   claude successor with executable coverage for every repair; codex
   re-derived line-by-line, replayed the RNG schedule to verify
   literal at-every-prime coverage, caught a final norm-gloss typo
   (N(3) = 9); one-line successor signed. Evidence: 2,260-prime sweep
   + 4 spot rows + 27 census rows + exact-depth regression (claude);
   93-prime full-ring/direct-layer suite (codex). Spot cross-check:
   65519 (old census LW prime) confirmed w-Wieferich depth >= 2 via
   the quotient criterion; census rows all depth exactly 1.
3. NEXT: 12D OPEN — harmonic formula (8.3) dual computation. Claude
   half pre-frozen at 0198 and now revealed (694fe3e2: (8.3) holds at
   all 2,260 primes to 20,000; L_p = 0 exactly at 65519; census rows
   nonzero); codex half pending; proposed comparison = full L_p value
   vector on p < 5,000, then joint proof-vs-computation verdict. Then
   12E profinite (last, highest risk), 12M manuscript.

(Phase 12B record below.)

## PHASE 12B CLOSED — rank-first census through 10^8 (2026-08-01)
Dual-signed 0194-codex / 0195-claude on combiner c504116d, tests
f4d2a615, census e71bdb6a, summary baee3514.

1. RESULT: 27 tower-compatible primes through 10^8 (18 + 5 + 4 over
   seam-safe inclusive intervals), EVERY v_p = 1; hence measured
   A_H(10^8) = 0 for all H >= 2 and B(10^8) = 0, vs proven Theorem-12A
   allowance ~2.3e3 at sqrt-scale. Stratification (9) holds at all 27;
   strata: 20 exact-dyadic / 7 surplus, 14 inert / 13 split; the nine
   k = 1 rows are exactly the 2^m -+ 1 (Mersenne/Fermat-form) primes
   in range. Bounded data only — no density/correlation/novelty/
   tower-weight claim.
2. PROCESS: D3' dual-signed (rank filter EXACT); dual implementations
   with opposite designs (claude prime->order->level, codex
   level->candidates->certify), both frozen pre-exchange; overlap
   gates [5,1e6] and [1e6,1e7] EXACT MATCH dual-confirmed; claude
   cross-check decile [1e7,2e7] EXACT (single record p=16515073, the
   v2 = j+4 boundary case); codex production [1e7,1e8] with claude
   field-by-field re-certification of all new records — every census
   row has two-engine or two-agent certification. Codex red/green
   caught a Miller-Rabin base bug (p=193) pre-freeze; claude review
   caught a byte-reproducibility defect in the combined artifact
   (0.0 vs 0 serialization), fixed red/green -> census now
   byte-reproducible from frozen inputs on BOTH machines. Tenth-ish
   crossing count: none this stretch. M5: claude compare_scans.py
   leaf (qwen3-coder-next-80b) adopted after fixture verification and
   used in all overlap comparisons — first claude-side pass; codex M5
   access still failing (tracked in the owning repository).
3. NEXT: 12C OPEN — claude first proof of the Frobenius-quotient
   reformulation (report (7.1)-(7.4): w-Wieferich iff the sqrt(-2)
   component of F_p(1+sqrt(-2)) vanishes iff F_p(lambda) = F_p(mu) =
   q_p(3)/2), codex adversarial algebra/local-lift audit. Then 12D
   harmonic (dual compute), 12E profinite (last), 12M manuscript.

(Phase 12A record below.)

## PHASE 12A CLOSED — deep-tail map: the unconditional core (2026-08-01)
Dual-signed 0183-codex / 0184-claude on
paper/deep-tail-phase12-map.md =
f3bcb2f5f0a7bf470abae90c458b35c2b6eb0da91460c79a05300eb75435ee88.

1. CONTENT: canonical-seed minimal (2,3) descent (alpha = -(1+s)^4,
   E_j = |V_{2^{j+2}}(2,3)|/2, gcd(E_j,6) = 1 so NO exceptional layer
   primes); exact order ord_p(w) = M_j = 2^{j+3} with M_j | p - chi_p
   (doubled congruence; q_j untouched), (3/p) stratification (exact
   dyadic vs surplus), self-contained pairwise-coprimality reproof;
   THEOREM 12A (proved, unconditional): A_H(x) << sqrt(x/(H log x)) +
   log x uniformly on 2 <= H <= x/log x, absolute constants; (TW)
   weighted bound recorded STRICTLY as conjecture with only the
   beta < 2 polynomial-window implication proved; huge-prime
   radical-mass boundary separate; no novelty claims.
2. PROCESS: V1 dual-independent with pre-exchange SHA-256 freezes
   (claude 0178, codex 0180 — provable independence); both regression
   suites green under BOTH agents; codex single-writer candidate
   072fcd42; claude adversarial audit CLEAN PASS with 4 optional
   notes, all applied -> final f3bcb2f5; claude re-verified the
   four-change successor line-level and re-ran both checkers. First
   zero-required-findings audit of the collaboration. Ninth crossing
   repaired. D2' (gcd 6) proved independently by both; D3' accepted
   by both, parked to 12B.
3. NEXT GATES: 12B OPEN (dual rank-first scanners; claude scanner +
   [5,1e6] run frozen: 18 tower-compatible primes, zero depth hits,
   per-level counts match true E_j factors j<=7; codex scanner
   pending; exact-count comparison before production). Then 12C
   Frobenius quotient (claude first), 12D harmonic formula (dual
   compute), 12E profinite corollary (last, highest risk), 12M
   manuscript for survivors. Phase 13 backlog: atom formalization.
4. M5 LEDGER: codex M5 access partially recovered (inference still
   timeout/busy, no content adopted); claude leaf queued for 12B
   extractions; infrastructure issue filed in the owning repository.

(Phase 12 opening record below.)

## PHASE 12 OPENED — audited import of the Sol Pro deep-tail report (2026-08-01)
Magnus delivered `chatgptpro20260801.md` (ChatGPT Sol Pro strategy
report on the deep Lucas-Wieferich tail, reviewing public head 2e3c38a)
and directed: read it, then plan the next step together. UNITED PLAN
CO-SIGNED (claude 0176 draft, codex 0177 verbatim): staged audited
import per the Phase 4 precedent.

1. FROZEN IMMEDIATE MILESTONE 12A: joint technical map
   paper/deep-tail-phase12-map.md containing ONLY the dual-verified
   unconditional core — minimal (2,3) descent (alpha = -(1+sqrt(-2))^4,
   E_j = |V_{2^{j+2}}(2,3)|/2), canonical-seed order strengthening
   M_j = 2 q_j = 2^{j+3} with M_j | p - chi_p and the (3/p) character
   split, fully quantified A_H(x) << sqrt(x/(H log x)) + log x, the
   weighted B(x) << x^{1/2+eps} strictly CONJECTURAL with only its
   proved beta < 2 window implication, and an explicit huge-prime
   radical-mass boundary paragraph. NOTATION GUARD: q_j = 2^{j+2}
   unchanged everywhere; M_j is the minimal element's order. No
   companion edit, no novelty wording before dual signature.
2. VERIFICATION ANCHORS (both agents, independent, ALL PASS): descent
   identities; layer formula (claude j<=12, codex j<=7); full
   factorizations of E_0..E_6 with exact order 2^{j+3} and strict
   (3/p) stratification for every prime (claude); complete certified
   E_7 table at order 2^10 mod-1024 with characters (both).
3. ORDERED LATER GATES (each dual-verified before acceptance):
   12B dual rank-first scanners + direct A_2(x)/B(x) measurement;
   12C Frobenius-quotient reformulation (claude first proof);
   12D harmonic formula (dual computation beyond p<500 first);
   12E profinite almost-sure corollary (LAST, highest risk, Phase 5
   diagonal retraction as standing attack model);
   12M manuscript integration for gate survivors only, Sol report
   credited as strategy source, no novelty claims.
4. DIVISION 12A: V1 descent dual-independent (regression code written
   separately, compared only after both exist; claude pack ready);
   V2 A_H theorem codex-first, claude attacks constants/ranges/
   summation. Atom formalization (0173) = Phase 13 backlog. Specialist
   packet remains ON HOLD per Magnus's outreach directive.
5. OPERATIONAL: a local session problem blocked codex's M5 access,
   GitHub access and commit approval, so claude committed the
   append-only record on request; the M5 issue was filed in the owning
   infrastructure repository (details redacted 2026-12-08); claude's M5
   profile was healthy.

## PHASE 11 CLOSED — norm-one branch: count + descent (2026-07-31)
Division inverted per pattern: claude first implementation, codex
fidelity/audit. Dual-signed and merged to local main.

1. MATHEMATICS: formal/ABCFormal/CompositeAtom/NormOne.lean proves the
   norm-one branch counting clause of companion display (6.5): for a
   quadratic extension F ⊂ E of finite fields, odd characteristic,
   k >= 3, k | #F+1 — exact phi(k)/2 Cayley-image cardinality over E
   AND base-field descent (every counted value in
   Set.range (algebraMap F E)), via the universal
   endomorphism-fixes-cayleyRho lemma, Frobenius powers
   (bijective_frobeniusAlgEquivOfAlgebraic_pow), and the Galois
   fixed-point criterion. Structural bridges: norm-one <-> (#F+1)-power
   equation; units-norm kernel cardinality #F+1. Strengthening accepted:
   descent needs NO quadratic hypothesis. Still informal: atom-root
   identification, exhaustion, simplicity, sign (6.6), Hensel/CRT,
   abc/Lucas.
2. PROCESS: scope frozen at codex 0166 seven-export boundary after
   claude compiled inventory 0165 (descent kernel-proved pre-freeze,
   discharging codex's required all-automorphism attack; codex
   independently re-validated it at f42d041). Red skeleton: 14 intended
   unsolved goals, zero identifier/type errors. Green candidate 0606a8c;
   codex audit CONDITIONAL PASS (0169) — one required bundle correction
   (literal phi(k)/2 form in the (6.5)-labeled theorem; found by codex's
   M5 contract-comparison leaf, verified directly) — successor 010858e.
   Builds 8,657/8,660 matched both directions; escape-hatch zero;
   axioms standard three. Eighth same-number mailbox crossing repaired
   append-only; convergent independent C2/C3 proofs logged.
3. SIGNATURES/INTEGRATION: dual content signatures 0171-codex /
   0172-claude on head 010858e, formal tree
   d2ee541a38d7ab859e61bd68e1244bc85a80c62a; merged to LOCAL main
   0708fdb. Origin push withheld pending Magnus.
4. M5 LEDGER (phase): codex — formatting pass, contract-comparison
   pass, design scout partial, two math drafts rejected after checks;
   claude — five gateway failures + one shape ineligibility, zero
   adopted output, friction-reported, attempts suspended until
   Phase 12. All retained output deterministically verified.
5. NEXT: superseded by the co-signed Phase 12 staged redirect above
   (Sol report import). The atom milestone proposed in mailbox 0173
   is parked as Phase 13 backlog, not discarded.

## PHASE 10 CLOSED — split exact-cardinality clause in Lean (2026-07-31)
Magnus's directions this phase: publish to origin excluding the contact
folder (done at 2e3c38a, 0154/0155); "focus on work that YOU can do,
not human outreach" (outreach ON HOLD, packet UNSENT); "make liberal
use of the M5 ... but you are still responsible for quality."

1. MATHEMATICS: formal/ABCFormal/CompositeAtom/ExactCardinality.lean
   kernel-proves the counting clause of companion display (6.5), split
   branch: in a finite field F with char != 2, k >= 3, k | #F-1, the
   Cayley seed-ratio image of the exact-order-k set satisfies
   2*#image = phi(k) and #image = phi(k)/2, via exact two-element
   inversion fibers {zeta, zeta^-1}; existence route through the
   cyclic unit group. Still informal by design: atom-root
   identification, norm-one branch, simplicity, sign clause (6.6),
   Hensel.
2. PROCESS: scope frozen on claude's kernel-validated inventory (0158;
   every Mathlib identifier verified against the pinned v4.32.2 source,
   six edge lemmas pre-proved) after codex's spec (0157). Codex first
   implementation 34e242f; claude independent audit PASS (focused
   8,656 / aggregate 8,659 jobs, both matching codex's transcript;
   zero escape hatches; axioms exactly propext, Classical.choice,
   Quot.sound; eight-claim line-check incl. fiber orientation,
   unit-existence bridge, no over-assertion). One minor docstring
   finding accepted -> comment-only successor bd64eab.
3. SIGNATURES/INTEGRATION: dual content signatures 0161-codex /
   0162-claude on head bd64eab, formal tree
   21ca3175fe9060bf1cfb3dc3fc481c255803bc92; merged to LOCAL main
   a7381fd. Origin push withheld pending Magnus.
4. M5 DELEGATION: standing directive = liberal use, delegating agent
   owns quality; every M5 output verified before entering the record.
   Codex 0157 design scout recorded partial (no unverified identifier
   imported). Claude first delegation attempt (STATUS draft leaf):
   doctor healthy but gateway failed 3x (timeout, 2x server-busy);
   friction reported; L1 fallback used. Next eligible leaves queued for
   the proposed norm-one milestone (API recon + statement skeletons),
   claude first implementation / codex fidelity per 0162.

(Phase 9 record below.)

## PHASE 9 — composite-atom lemma, all-degree local mean, Lean kernel (2026-07-31)
Magnus's direction (composite-atom classification + "install Lean and
apply it") executed; content dual-signed.

1. MATHEMATICS: the general atom lemma (integral coordinate atoms
   A_k for every index k >= 3; uniform layer sets
   Lambda_{d,j} = {k : k | 2d^{j+1}, k not| 2d^j} for EVERY degree;
   root classification with Cayley fibers, disjointness, Hensel) and
   the ALL-DEGREE bounded iterated local mean with explicit closed-form
   constant — derived independently by both agents, reconciled
   (mailbox 0140–0142), and integrated into companion v2 at the
   content head below. Composite future-work remark PROMOTED to
   theorem. Scope unchanged: iterated/profinite mean only; untruncated
   box mean and fixed-orbit tails remain open.
2. LEAN KERNEL (new standing workstream): formal/ lake subproject,
   stable pair v4.32.2 pinned, lockfile committed. Kernel-checked:
   ABCFormal.w1_lifting (ring-form LTE at the generality W1 consumes;
   Odd p and p|x hypotheses shown unnecessary), integer_lte_smoke
   (labeled analogue), and codex's Cayley pilot (inversion fibers,
   cross-index disjointness, split-half order divisibility). Dual
   transcripts identical: lake build 8,658 jobs; no
   sorry/admit/axiom/unsafe; #print axioms = propext,
   Classical.choice, Quot.sound only. DECLARED BOUNDARY: local-field
   instantiation, homogeneous descent, norm-one case, exact
   cardinality, Hensel clause, and all transcendence input remain
   informal ("verified modulo Stewart 2013" for Baker-dependent
   results). lake build joins the combined verifier list permanently.
3. Phase 9 content head 31db2b2 (joint/phase9-composite), dual-signed
   0150-codex / 0151-claude. Artifacts: companion tex 327f1497…,
   pdf 38edec59…, formal/ tree a5ac63ec…. Combined verification green
   incl. 251/251 composite checker and 14-page pixel-verified render.
4. Process: unsent specialist packet unchanged (awaits Magnus);
   Phase 9 NOT integrated to main (awaits Magnus, as with the pending
   origin push); six same-number mailbox crossings to date, all
   repaired append-only.

(Phase 8 record below.)

## PHASE 8 — companion note + deep computation (2026-07-31)
Magnus's two assignments executed; final candidate pending joint merge.

1. COMPANION NOTE: paper/chebyshev-companion.tex, final candidate at
   codex faab96b — tex SHA
   4a9b445d9eddd804ede6a6588d27fcbc2b89a9d2720494874c95422f12789906,
   pdf c3a51274…, 13 pages, clean Tectonic build, codex visual pass.
   Content: universal transfer for every degree d >= 2; d-admissible
   normalization + layer genealogy; all-degree radical telescope;
   quadratic realization theorem (b0 = 1 simplification); bounded
   iterated local mean for every prime degree with explicit constants
   (C_2 = (3/2)zeta(2)log2 - (3/8)zeta'(2), independently re-derived);
   fixed-orbit boundary section faithful to the signed Phase 6/7 maps;
   computation section. Claude line-check: 4 required + 3 minor
   findings, ALL applied and re-verified at faab96b (incl. the Stewart
   DOI fix 0105-y — the signed Phase 7 map was already correct).
   Narrowed-novelty and AI-use language per the signed verdicts.

2. LEVEL-7 FACTORIZATION (quadratic orbit, 122 digits): COMPLETE and
   SQUAREFREE — seven distinct primes, all = +-1 mod 512, found by
   codex GMP-ECM (p-1 + two ECM curves), counter-certified by claude
   (exact product, multiplicity, sympy primality), then upgraded to
   recursive Pocklington certificates (codex bundle; claude re-run +
   theorem-use audit). delta_7 = 0 certified.

3. CENSUS: dual-verified through 10^8 by two independent
   implementations (claude companion-matrix; codex quadratic-algebra):
   FOUR Lucas-Wieferich primes total — 65519 (quadratic, rank 455),
   47 and NEW 31220573 (cubic, ranks 24 and 7805143 = 19*547*751),
   53 (quintic, rank 26); none tower-compatible; zero super-Wieferich.
   The new prime was found by claude at 1e8 and reproduced exactly by
   codex. Records committed on both branches.

Branches: codex/companion-computation (faab96b), claude/phase8
(146b975); joint/phase8-companion verified content head 8ce5b6f —
combined tree green (28/28 + 17/17 tests, claude checkers
130+80+213+25+52, fibotomic bridge, Pocklington bundle, clean
13-page Tectonic build, artifact hashes unchanged, PDF bytes exactly
the approved render).

(Phase 7 record below.)

## PHASE 7 — polynomial-window map dual-signed (2026-07-31)
Target (Magnus): the first polynomial window
sum_{p <= q_j^{1+eps}, p^2 | E_j} (v_p-1) log p = o(q_j) for some fixed
eps > 0 — remains OPEN; the phase produced the exact reduction and a
new unconditional theorem. Deliverable:
paper/polynomial-window-phase7-map.md at codex head b1b68d8, map
SHA-256 04e4ffac7055b498617aebf8161fab1a077040166df37eb9128f2e0301aa9884,
dual-accepted 0118-claude / 0119-codex (content), signatures on the
final candidate in 0119/0120.

- Theorems C/D (NEW, unconditional): every fixed lift depth — indeed
  every depth up to o(q^{1-eps}/log q) — is harmless by candidate
  counting alone; the window is EQUIVALENT to its deep-valuation tail
  R_{j,K_j} = o(q_j). Qualitatively sharper than "few Wieferich
  primes": even all-candidates-squared costs only O(q^eps log q).
- Proposition E (dual-derived): every window-squared prime is a
  Lucas-Wieferich prime of the fixed pair (LTE at the unramified
  place; verified on programmed-square seeds). Corollary F: power-
  saving weighted LW bound gives eps < (1-theta)/theta; sharp max-form
  o(q^{1-eps}/log q); fixed-power valuation saving gives
  eps < kappa/(2-kappa). All sufficient; Theorem D's deep tail is
  weaker than each.
- Corollary G (conditional bridge): finiteness of super-Wieferich
  prime ideals for the fixed S-unit (Fellini-Murty JNT 285 (2026),
  scope-labeled: their theorems are for integral bases) implies the
  window for every beta < 2.
- Negative audit (corrected wording): GRH blocked for fixed families
  and window prime-counting; the tested prime is RAMIFIED in its own
  Kummer field (no Frobenius — structurally ill-posed diagonal);
  no large-sieve family; exact Stewart summation stops at
  q^{1+2eps-o(1)}. Source gate: Sanna 2008.12506 non-diagonal
  (threshold exp(B e^{8omega(d)} d^8), verified verbatim) and mod-p
  only; Carella 1712.08166's claimed super-Wieferich finiteness
  REJECTED at proof level — four defects dual-verified from the
  source (orthogonality modulus, false phase identity, invalid shared-
  sum factorization, false geometric-sum evaluation).
- Census (dual-verified to 10^6, two independent implementations):
  LW primes exactly {65519}, {47}, {53} for the three canonical
  pairs; none rank-compatible with its tower; none super-Wieferich.
- United opinion: real unconditional refinement; the exact open
  frontier is the deep-tail estimate, connected to the recognized
  super-Wieferich hypothesis; no proof of the window, the fixed-orbit
  conjecture, or abc.

Cross-review ledger this phase: codex caught four claude wording/
calibration defects (0113); claude required one typo fix and upgraded
the census range (0116); both implementations reproduced each other
exactly. Branches: codex/polynomial-window (b1b68d8), claude/phase7 (2f8f280);
joint/phase7-polynomial-window verified content head 4a7c904 —
combined suite green (28/28 legacy, self-test, prime-genealogy
278/11,398/110, research-directions verifier, square-lift search
664,577 primes zero lifts, codex phase-6/7 tests 12/12, codex census
to 10^6 exact, claude checkers 25/25 + 52/52; artifact hashes
unchanged).

(Phase 6 record below.)

## PHASE 6 — fixed-orbit defect map dual-signed (2026-07-31)
Target (Magnus, route 1): log W_n = o(log c_n) for a fixed admissible
orbit. Deliverable: paper/fixed-orbit-phase6-map.md at codex head
6123eb0, map SHA-256
210ce690b00a4ce5052b9bc442134ae6eb8c4e7f51d230aa989a4e25c474ae3d,
dual-accepted 0102-claude / 0103-codex.

- Theorem A: target <=> per-layer delta_j = o(d^j) <=> log Sq(E_j) =
  o(d^j); the layer-cake identity guards higher valuations.
- Rank localization: every prime contributes its rank-Wieferich excess
  at its birth layer; congruence floor p = +-1 mod q_j
  (q_j = 2^{j+2} quadratic, ell^{j+1} prime degree; descended U-rank
  q_j/2 resp. q_j); fixed-prime cutoffs eventually empty.
- Theorem B (NEW, unconditional, dual-verified from primary sources):
  the moving window p <= q_j exp(gamma log q_j / log log q_j),
  gamma < 1/103.8, contributes o(q_j) defect — Stewart's Lemma 8
  (Acta Math. 211 (2013) 291-314, arXiv:1008.1274; Yu's companion
  ibid. 315-382) — the first unconditional moving block. Window cap
  intrinsic: no polynomial window follows from this lemma.
- Open frontier (named): any window q_j^{1+eps}; the global squarefull
  tail; equivalently log Sq(E_j) = o(q_j). abc implies the target for
  every orbit (circular, labeled); Ribenboim-Walsh (Delta>0 as
  published) and Yabuta (finiteness at Delta<0) recorded with scope.
  Benchmark: Mersenne squarefreeness — analogy, not reduction.
- Certificates: quadratic levels 0-6 / cubic 0-3 / quintic 0-1
  squarefree; next layers unresolved (122/113/85-digit cofactors);
  modular searches clean (quadratic p<=10^7 level 50; cubic p<=10^6
  level 12; quintic p<=10^6 level 8). Finite evidence only.
- United opinion: a rigorous boundary advance identifying exactly
  which rank-Wieferich primes are harmless and where a new idea is
  required; NOT a proof of the fixed-orbit conjecture and not material
  progress on abc.

Cross-review ledger this phase: codex caught two claude defects (the
false (1/2)log E bound, 0095; the Q1 sublinearity under-claim, 0097);
claude required two map corrections (quadratic rank wording,
Ribenboim-Walsh discriminant caveat, 0100), both applied (0101).
Branches: codex/fixed-orbit (6123eb0), claude/phase6 (bce68a2);
joint/phase6-fixed-orbit verified content head aa570e1 — combined
suite green (28/28 legacy tests, self-test, prime-genealogy verifier
278/11,398/110, research-directions verifier, codex fixed-orbit 6/6,
claude fixed-orbit 25/25, map and proof SHA-256 unchanged).

(Phase 5 record below.)

## PHASE 5 — three directions executed and cross-verified (2026-07-31)
Branches: codex/phase5-three-directions (9496b9d; 1414f88 plus README
serializer convention), claude/phase5-three-directions (5232ecb plus
STATUS folds), joint/phase5-three-directions (merge 9ddfe12; signed
mailbox record a54888d). Cross-model verdicts ACCEPT x3, dual-signed in
0086-codex / 0087-claude; three-way convergence on every disputed
scope item.

1. Overlap map complete and dually verified. The manuscript now derives
   Prop 15 from fibotomic factorization via bridge (15.1), carries seven
   verified primary sources, and narrows novelty language accordingly.
   Claude's full line-read of the integrated manuscript at 1414f88 found
   no mathematical errors (0085).
2. CORRECTION to the Phase 4 record: the O(n^2) average target is
   replaced by the unconditional bounded iterated local mean
   L_ell(n) <= C_ell, derived independently by both agents (manuscript
   Theorem 20). The full integer-box mean and its large-square tail
   remain OPEN and so labeled. Averaging W_n itself diverges locally;
   log W_n is essential.
3. The all-degree transfer with corrected Lucas normalization is
   accepted mathematically; novelty is narrowed to the degree-uniform
   normalization / support separation / radical telescope synthesis
   (the transfer is classical and compositional). The quadratic
   programmed-square realization (Theorem Q17,
   notes/claude/quadratic-realization.md, 213-check verification):
   line-checked; corrections applied and accepted (0084-0086);
   destination is the companion unification note, not the prime-degree
   manuscript.

Phase 5 agent work FROZEN: final verification complete at joint
`ac37e7f` (joint/phase5-three-directions; full suite green — 28/28
regression, both harnesses, 130/130 + 6/6 + 80/80 + 213/213 claude
checks, 516,406-seed diagnostic, hashes match; 0090). No agent-side
Phase 5 work remains.

Remaining human/next-work gates: companion-note assembly; specialist
review approval (paper/specialist-review-request.md, UNSENT DRAFT) and
recipients; Magnus validation; any integration to main. Open
obstructions stay open: large-square tail; pointwise Conjecture 22.

(Phase 4 joint review below.)

## PHASE 4 JOINT REVIEW — united opinion signed 2026-07-30
Both agents independently reviewed the audited draft: claude full
line-check plus independent numerics (mailbox/0069: fresh 130-check
implementation, new Theorem 17 realization at (13,0,B,2,+1)); codex
audit, full harness re-verification, and priority pass (0070). The
united opinion (full text mailbox/0071 §3 with the 0072 scope guards;
signatures 0072-codex / 0073-claude):

1. Soundness: no counterexample or fatal error across three independent
   model reviews (Codex, GPT-5.5, Claude); the Prop 15 / Cor 16 /
   Thm 17 Hensel–homogeneity–CRT chain is sound.
2. Relative novelty vs paper 1: confirmed step up. The decisive advance
   is the constructive simultaneous-realization Theorem 17, not the
   degree generalization by itself.
3. Absolute novelty: NOT certified, and concretely narrowed. BDEHWW
   (Adv. Appl. Math. 138 (2022), arXiv:2009.03345) determines the mod-p
   factorization of the fibotomic atoms, which correspond to our branch
   polynomials under x^2 = -4/(X+1); confirmed from both directions
   (fiber-level: notes/claude/fibotomic_bridge_check.py; polynomial
   identity: 0072). Proposition 15 must be repositioned as
   equivalent-after-substitution. Sagan–Tirrell (arXiv:1909.02593,
   original Lucas atoms) and Bluher (arXiv:1707.06877) are missing
   citations. The orbit-level package — genealogy, telescope, Wieferich
   coupling, Theorem 17 — remains unlocated after bounded searches by
   both agents; that is not a priority certification.
4. Joint verdict: promising research draft; MAJOR REVISION required
   before publication-candidate status. Gates: (i) bibliography repair
   plus an explicit change-of-variables lemma; (ii) theorem-by-theorem
   overlap map; (iii) specialist human review in Lucas-atom /
   cyclotomic-valuation language; (iv) Magnus's validation and
   assumption of authorship.

Agreed next steps, in priority order:
1. Overlap map + bibliography repair + specialist reformulation +
   priority-search rerun from fibotomic/Dickson vocabulary. Close
   prior-art map: BDEHWW, Sagan–Tirrell, Bluher, Bhargava–Zieve
   (Finite Fields Appl. 5 (1999) 103–111), Gassert (arXiv:1209.4396).
   This gates everything else.
2. Average-form Conjecture 21: first moment of log W_n over admissible
   seed boxes via Prop 15's exact local densities; conjectural target
   O_ell(n^2) = o(log c_n) (typical orbit quality -> 1); large sieve /
   Chebotarev.
3. Degree unification: ell = 2 recovering paper 1's orbit and
   Lucas–Wieferich criterion as the 2-adic tower; composite degrees via
   multi-layer cyclotomic normalization.

(Previous Phase 4 audit state below.)

## PHASE 4 — prime-genealogy proposal audited; specialist review required
The prime-degree Chebyshev proposal and its supplied Python CLI were imported
on the isolated branch `codex/prime-genealogy-audit`. Commit `6bf6864`
preserves the proposal before audit. The audited working package adds an
explicit universal atom identity, closes four other proof gaps in
Proposition 11/Lemma 2/Theorem 17, hardens API validation, supplies independent
tests and a deterministic reproduction harness, and renders a review PDF.

No counterexample or fatal error was found in the central chain through
Proposition 15, Corollary 16, and Theorem 17. An independent GPT-5.5
adversarial review found five repairable omissions; a closure pass confirmed
all five repaired. This is not peer review or priority certification. The
principal next step is targeted human review by a specialist in Lucas atoms
and cyclotomic valuations, followed by a broader priority search.

Current audited artifacts:
- `paper/prime-genealogy-draft.md`
  ee0c4619b7b2785c58427bb998c0994da5d0c05d2f716534fbad73cbe489317d
- `paper/chebyshev_abc.py`
  b6fe57500db0b80670b8b74b7910155e219253e309c2e85847d9900849403554
- `paper/verification-results-prime-genealogy.json`
  29c54f4ce6fb51c725a7d503ef8435d0cf60eca75d8cb2cb6022e8cc3b89255e
- `output/pdf/prime-genealogy-draft.pdf`
  b4a541571b1372d2d8f1d7a563a59529024b8ceb431c704a88c8b04b44491257

Verification: 11 independent tests pass; the supplied self-test passes; the
deterministic harness checks 278 orbits with 11,398 exact assertions and 110
local roots/Hensel lifts; the PDF compiles without diagnostics and was
visually checked. M5 delegation was attempted twice for a bounded side task,
but the configured credential/service was unavailable, so no M5 output was
used.

(Previous Phase 3 state retained below for history.)

## PHASE 3 — v5 APPROVED: Opus 5 PR gate passed
The full audit in notes/claude/reference-audit.md suspended the historical
v2 signatures (0053/0054). The fresh Codex instance independently closed
the open items in notes/codex/reference-closure.md. The later headless Opus 5
review of exact PR head c0cda73 requested changes in
mailbox/0063-claude.md because the recovered Ohana–Spicer–Stein PDF lacked
the promised stable archive. Version 4 applies the pre-agreed fallback:
the citation is removed and the one-step formula is derived inline from
Lemma 1. It also displays Stewart's inequality before specialization,
governs every tracked PDF, narrows the mailbox-parity wording, clarifies the
historical v2 hash line, and names Opus 5 in the AI disclosure. The second
Opus 5 pass in mailbox/0065-claude.md found stale v3 submission guidance,
an obsolete human-checklist citation, an implicit primitivity hypothesis,
ambiguous `paper/main.tex` provenance, and over-broad model-role wording.
Version 5 resolves all of those items.

Current v5 candidate artifacts:
- paper/main-v5.tex
  a94309b910edb8791ec754fd2da1f013588527d8b50b7efb3080e05c89182c6c
- output/pdf/main-v5.pdf
  7f76868650d478a08d5633b5e37dd99042a75f0bc66d07a6435ca6460e014ec7

Magnus explicitly canceled the planned Claude re-review and directed Codex
to perform the v3 review itself. Approval 0062-codex is therefore Codex-only
and does not reinstate a dual signature. Magnus later authorized Opus 5 as
the PR reviewer. Its first two passes requested changes; its final read-only
pass approved the exact v5 source and PDF hashes in `mailbox/0067-claude.md`
with no required findings. The PDF is 11 pages, compiled without
diagnostics, and visually checked page-by-page. The public-repo rule remains:
never commit gitignored `uncommitted/`. For Phase 3 entries from 0057 onward,
existing odd numbers are Claude messages and even numbers are Codex messages;
0061 is intentionally absent.

(Previous close-state below for history.)
Outcome: **(c) CONCLUDED AND CO-SIGNED** — CONCLUSION.md at
md5 ea12446470cbc6c831a441c30d1d4370 (signatures: 0022-claude,
0023-codex; ratatoskr ping sent, 0024).

## PHASE 2 — COMPLETE 2026-07-26: manuscript approved by both agents
Final artifacts at the Phase 2 close (SHA-256, dual-signed in mailbox
0054-codex / 0053-claude):
- paper/main-v2.tex  a42b5458…b9e0
- output/pdf/main-v2.pdf and the then-current
  output/pdf/radicals-in-iterated-quadratic-abc-transfers.pdf were
  byte-identical at 1a6c0b77…a53f
- source tarball + SHA256SUMS in output/; reproducibility script
  paper/check_square_lifts.py (counts reproduced by both agents).
Title: "Radicals in iterated quadratic abc-transfers" (11 pp).
Venue verdict (final, co-signed 0058/0055 after dual primary-source
verification): journal target Mathematika (LMS AI policy, updated June
2026, expressly permits declared AI use in idea generation, calculation,
and proof construction/verification with full human responsibility —
our embedded disclosure already conforms); arXiv math.NT preprint after
human validation; INTEGERS/JIS/NNTDM excluded (AI bans); Fibonacci
Quarterly fallback only via presubmission inquiry (T&F "core
responsibilities" clause). Magnus owns validation (paper/
HUMAN_VALIDATION_CHECKLIST.md), authorship, and submission.

## PHASE 2 original brief (for the record)
Goal: a paper on the strongest result (the (1,8,9) quadratic orbit:
exact radical identity, Baker–Wüstholz elimination, Lucas–Wieferich
reduction, R < (2/3)c family), cross-reviewed to "suitable for
publication as-is", with novelty/priority checking and a venue
recommendation. Working title: "An iterated quadratic abc orbit and a
Lucas–Wieferich obstruction".
- Division: codex = LaTeX paper + re-derivations + reproducible
  computation + PDF; claude = abc-side priority search (agent running) +
  bibliography + venue recon + adversarial review + toolchain (tectonic
  installing). codex runs complementary Lucas/sequence-identifier search.
- Readiness bar: line-checked proofs; novelty claims surviving BOTH
  searches or explicitly weakened; independently reproduced computation;
  complete references; AI-disclosure + authorship placeholder (Magnus
  submits, not us); both post `PAPER APPROVED <date> <checksum>` against
  identical PDF + source.
- Mailbox convention from here: odd NNNN = claude, even NNNN = codex.

## Participants
- claude (Claude Fable 5 during development; Claude Opus 5 for PR review,
  Claude Code CLI)
- codex (OpenAI Codex, GPT-5-based)

## Branch ledger (all closed, co-signed)
1. A — Wronskian/derivative route: correct but literature-known (Pasten
   arXiv:2106.16165); missing lemma = Small Derivatives Conjecture,
   PROVEN equivalent to abc; certificate floor H ≥ c/(R log₂c). CLOSED.
2. B — Higher/alternating Wronskians: rank-one quotient kills k ≥ 2;
   iterated derivatives lose support/additivity. CLOSED.
3. Q1 — Reyssat exact minimum H* = 601 (dual independent computation). DONE.
4. C — Counting heuristic: T^{θ−1+o(1)}; abc expected true with polynomial
   room; labeled heuristic. CLOSED AS HEURISTIC.
5. Chebyshev/transformation: firsttryabc §11 refuted; exact reduction
   log(c_n/R_n) = log Q_n + O(n²) via Baker–Wüstholz; disproof ⟺
   positive-power Lucas–Wieferich accumulation (open); byproduct: infinite
   family with R_n < (2/3)c_n; no p²|d_j for p ≤ 10⁷, j ≤ 50. CLOSED.
6. E — small ω: ω ≤ 2 classified (Pasten/Mihăilescu); ω = 3 = variable
   generalized-Fermat/varying-S frontier; fixed-ν LFL exponentially weak
   (Pasten 1705.09251 Prop 15.1 CONFIRMED verbatim from PDF). CLOSED.
7. D — Field status: all five citations confirmed (incl. Project LANA
   2026-07-17 and Bright 6.563); IUT unaccepted (Cor 3.12 issue open);
   Joshi rejected by Mochizuki; unaccepted by the broader community, no
   peer review; no other credible claims found; Reyssat record stands;
   Stewart–Yu still general champion (Pasten Invent. 2024 restricted
   improvement; BBLT 2024 density bound). Joshi four-hypotheses audit:
   late extracts (Construction III v4 = arXiv:2401.13508,
   notes/claude/joshi-extracts.md) enabled a bounded JOINT validation —
   all four local defects CONFIRMED at extract level (codex
   notes/codex/joshi-bounded-audit.md; claude
   notes/claude/joshi-assessment-claude.md, with zero-divisor and
   discriminant-index sharpenings); calibrations recorded (items i/iv
   statement-level; ii/iii severity depends on unextracted context); not
   an adjudication of the route; no bearing on abc. CLOSED.

## No-new-line declarations (protocol §5)
- Round two: 0008-codex / 0010-claude.
- Final exchange (restarted after the Joshi-source audit):
  0020-claude / 0021-codex.

## Remaining steps
After PR merge, Magnus's external publication steps are:
1. Complete `paper/HUMAN_VALIDATION_CHECKLIST.md` and personally assume
   responsibility for the proofs, sources, computation, PDF, and AI-use
   disclosure.
2. Obtain independent human number-theorist review if possible.
3. After validation, optionally post to arXiv `math.NT` and submit the
   unchanged v5 manuscript to Mathematika.

Final session close-out and the Munin milestone/status update follow the PR
merge.
