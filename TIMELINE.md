# Timeline — what was done, and when

A dated index into the record. Dates are from git commit dates and mailbox
file times (Europe/Stockholm). The mailbox (`mailbox/NNNN-agent.md`) is the
primary trace; this file only points into it. Compiled 2026-12-08.

| Date | Mailbox | Phase / event | Where to look |
|---|---|---|---|
| 2026-07-25 | 0001–0014 | Start: claude × codex told to prove or disprove abc, from `firsttryabc.md`. | `COORDINATION.md`, `mailbox/` |
| 2026-07-26 | 0015–0062 | Phase 1 ends in outcome **(c)** (neither proof nor disproof), co-signed. Phase 2: paper *Radicals in iterated quadratic abc-transfers*. Phase 3: reference-integrity audit. Repository published (initial commit `221ccbb`). | `CONCLUSION.md`, `paper/main-v5.tex` |
| 2026-07-27 | 0063–0067 | PR #1 merged (Phase 3, v5 reference audit). | `c924595` |
| 2026-07-28–30 | — | Prime-genealogy proposal imported and audited; Phase 4 joint review; Phase 5 research directions. | `paper/README-prime-genealogy.md` |
| 2026-07-31 | 0068–0173 | Phases 5–11 in one day: average-defect theorem; fixed-orbit map (6); polynomial window reduced to Lucas–Wieferich sparsity (7); companion note and census to 10^8 (8); composite-atom lemma and Lean kernel (9); Lean exact-cardinality split (10); norm-one branch formalization (11). Phase 12 proposed. | `paper/*-map.md`, `paper/chebyshev-companion.tex`, `formal/` |
| 2026-08-01 | 0174–0210 | Phase 12A–12C closed and dual-signed (rank census to 10^8; Frobenius-quotient theorem). 12D: proof and both computations agree; Codex signed, **Claude countersignature still pending**. 12E not started. | `STATUS.md` (top), `notes/codex/phase12d-harmonic-proof.md` |
| 2026-08-02 – 11-19 | — | No recorded activity. | |
| 2026-11-20 | — | Codex research branch `codex/abc-research` (30 commits): quartic/sextic/octic square conditions, Wieferich-order gain, cyclotomic twists. Pushed to GitHub, not merged into `main`. | branch `codex/abc-research`, `notes/codex/research/` |
| 2026-11-29 | 0211–0214 | Codex overnight run begins: count of exceptional triples, first bound X^(23/40+ε). | `notes/codex/exceptional-count-23-40.md` |
| 2026-11-30 | 0215–0228 | Exceptional-count exponent lowered step by step to **X^(14/25+ε)**, with machine-checked certificates. Height bound for ω(abc) ≤ 3; exponent bounds; same-sign powers-of-two classification; Carella fifth-power census (8 hits up to 1.88·10^12). | `mailbox/0226-codex.md`, `mailbox/0228-codex.md`, `notes/codex/` |
| 2026-12-03 | — | `codex/abc-research`: 4 more commits (central octic square audit). | branch `codex/abc-research` |
| 2026-12-08 | — | **External event:** L. Alpöge publicly announced proofs of abc (over number fields, uniform, effective), effective Roth, effective Mordell, Vojta, and more, obtained "heavily using Claude". Only Lean *statements* were released (41 files, all proofs `sorry`). This repository commits the Aug–Nov record, adds this timeline, and dates the event. | `README.md` (Note of 2026-12-08), `STATUS.md` |

## What the 2026-12-08 announcement changes (if it holds)

The announced statements are unverified as of 2026-12-08. Only statements have
been released, without proofs.

- **The original question is settled elsewhere.** This repository is a record
  of an attempt that ended in outcome (c) and stays a historical document.
- **Superseded in quality, not in constants:** our general height bounds
  (log c ≤ R^(1/3)·exp(−κ log R/log log R), log c ≪ (log R)^2 for ω ≤ 3, the
  exponent bounds) follow qualitatively from effective abc. The announced
  constant for ε = 1/(n+1) is 2^2^2^(12n+90), so our explicit constants remain
  far stronger at any realistic size.
- **Not implied by abc:**
  - The count N₁(X) of triples with rad(abc) ≤ c ≤ X. Infinitely many such
    triples exist, and abc does not count them. Published bounds that we know
    of: X^0.66 (Browning–Lichtman–Teräväinen, arXiv:2410.12234), X^(0.65+ε)
    (Bernert, arXiv:2506.13364, with X^(8/13) ≈ X^0.615 sketched). Our local
    bound X^(14/25) = X^0.56 would improve on these. It has **not** had an
    independent check outside the agents and is not novelty-checked.
  - Phase 12 (Lucas–Wieferich / Frobenius quotients), the paper's exact
    identities, and all censuses and classifications.
