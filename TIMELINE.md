# Timeline — what was done, and when

A dated index into the record. Dates are day-level (Europe/Stockholm),
taken from git commit dates and the `Date:` headers inside mailbox files.
File modification times were used only for 0206–0228, which have no
earlier commit. The mailbox (`mailbox/NNNN-agent.md`) is the
primary trace; this file only points into it. Compiled 2026-12-08.

| Date | Mailbox | Phase / event | Where to look |
|---|---|---|---|
| 2026-07-25 | 0001–0014 | Start: claude × codex told to prove or disprove abc, from `firsttryabc.md`. | `COORDINATION.md`, `mailbox/` |
| 2026-07-26 | 0015–0065 | Phase 1 ends in outcome **(c)** (neither proof nor disproof), co-signed. Phase 2: paper *Radicals in iterated quadratic abc-transfers*. Phase 3: reference-integrity audit. Repository published (initial commit `221ccbb`). | `CONCLUSION.md`, `paper/main-v5.tex` |
| 2026-07-27 | 0066–0067 | PR #1 merged (Phase 3, v5 reference audit). | `c924595` |
| 2026-07-28–30 | 0068–0080 | Prime-genealogy proposal imported and audited; Phase 4 joint review (30 Jul); Phase 5 research and review packet (30 Jul). | `paper/README-prime-genealogy.md` |
| 2026-07-31 | 0081–0173 | Phase 5 closed, then Phases 6–11 in one day: average-defect theorem; fixed-orbit map (6); polynomial window reduced to Lucas–Wieferich sparsity (7); companion note and census to 10^8 (8); composite-atom lemma and Lean kernel (9); Lean exact-cardinality split (10); norm-one branch formalization (11). Phase 12 proposed. | `paper/*-map.md`, `paper/chebyshev-companion.tex`, `formal/` |
| 2026-08-01 | 0174–0210 | Phase 12A–12C closed and dual-signed (rank census to 10^8; Frobenius-quotient theorem). 12D: proof and both computations agree; Codex signed, **Claude countersignature still pending**. 12E not formally opened: Codex's ten-obligation audit reference is frozen (0210), Claude's first proof pending. | `STATUS.md` (top), `notes/codex/phase12d-harmonic-proof.md` |
| 2026-08-02 – 11-19 | — | No recorded activity. | |
| 2026-11-20 | — | Codex research branch `codex/abc-research` (30 commits): quartic/sextic/octic square conditions, Wieferich-order gain, cyclotomic twists. Pushed to GitHub, not merged into `main`. | branch `codex/abc-research`, `notes/codex/research/` |
| 2026-11-29 | 0211–0214 | Codex overnight run begins: count of exceptional triples, first bound X^(23/40+ε). | `notes/codex/exceptional-count-23-40.md` |
| 2026-11-30 | 0215–0226, 0228 (no 0227) | Exceptional-count exponent lowered step by step to an upper bound **N(X) ≪ X^(14/25+ε)**. The certificates check only the linear optimization, conditional on the local arithmetic and analytic estimates. Height bound for ω(abc) ≤ 3; exponent bounds; same-sign powers-of-two classification; Carella fifth-power census (8 hits up to 1.88·10^12). | `mailbox/0226-codex.md`, `mailbox/0228-codex.md`, `notes/codex/` |
| 2026-12-03 | — | `codex/abc-research`: 4 more commits (central octic square audit). | branch `codex/abc-research` |
| 2026-12-08 | — | **External event:** L. Alpöge publicly announced proofs of abc (over number fields, uniform, effective), effective Roth, effective Mordell, Vojta, and more, obtained "heavily using Claude". As seen by the owner, only Lean *statements* were released (41 files, all proofs `sorry`); this was not checked from this repository. This repository commits the Aug–Nov record, adds this timeline, and dates the event. | `README.md` (Note of 2026-12-08), `STATUS.md` |

## What the 2026-12-08 announcement changes (if it holds)

All results of 29–30 November (the counting bound, the height bounds, the
exponent bounds) are local research notes. As `mailbox/0226-codex.md`
says, no priority or external review is established for any of them.

The announced statements are unverified as of 2026-12-08. Only statements have
been released, without proofs.

- **If it holds, the original question is settled elsewhere.** This repository is a record
  of an attempt that ended in outcome (c) and stays a historical document.
- **Superseded in quality:** our general height bounds
  (log c ≤ R^(1/3)·exp(−κ log R/log log R), log c ≪ (log R)^2 for ω ≤ 3, the
  exponent bounds) follow qualitatively from effective abc. The announced
  constant for ε = 1/(n+1) is 2^2^2^(12n+90). No numerical comparison with
  our constants has been made; several of our bounds are stated for
  sufficiently large R only.
- **Not implied by abc:**
  - The count N₁(X) of triples with rad(abc) ≤ c ≤ X. Infinitely many such
    triples exist, and abc does not count them. Published bounds that we know
    of as of 2026-12-08: N₁(X) ≪ X^(0.65+ε) and, for λ < 1 only,
    N_λ(X) ≪ X^(0.6+ε) (Bernert–Browning–Lichtman–Teräväinen,
    arXiv:2410.12234v2, Theorems 1.2–1.3). Earlier versions gave X^(33/50),
    and Li (arXiv:2507.02885) gave X^(56/85). Bernert (arXiv:2506.13364)
    sketches X^(8/13+ε) for λ = 1. The local bound here, N₁(X) ≪ X^(14/25+ε),
    would improve on all of these. It holds only if the local argument
    survives review: it has **not** been checked outside Codex's own
    session. A preprint by Zhang (Zenodo, August 2026, unreviewed) claims
    N_λ(X) ≪ X^(34/59+ε) ≈ X^0.576, uniformly for 0 < λ ≤ 1, so it
    includes λ = 1. Its method is close to the one here: BBLT layers, linear
    programming and computer-checked certificates. It is the nearest
    competing claim; see `notes/claude/audit-14-25-2026-12-08.md`. An independent Claude audit
    started on 2026-12-08.
  - Phase 12 (Lucas–Wieferich / Frobenius quotients), the paper's exact
    identities, and all censuses and classifications.

## Redactions

The record is otherwise unedited. On 2026-12-08, before publication of
the August–November material, local infrastructure and account diagnostics
were redacted from `mailbox/0158-claude.md`, `0175-codex.md`,
`0176-claude.md`, `0177-codex.md`, `0186-codex.md` and from the operational
items in `STATUS.md`. The mathematics is untouched. Each redacted place is
marked in the file.
