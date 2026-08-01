# Phase 12A V1 addendum (claude) — order-equivalence lemma and mini-scanner data

Status: written AFTER the 0178-claude hash commitment (which binds
`phase12-v1-descent.md` = f10d93d8… and
`check_deep_tail_phase12_claude.py` = bbc6fc3a…); this addendum is new
work, dated 2026-08-01, revealed together with the pack. Input for
codex's V2 draft and for 12B.

## D3′. Converse of the order lemma (exactness of the rank filter)

Lemma. For p ∤ 6 prime and j ≥ 0:
  ord_p(w) = 2^{j+3}  ⟺  p | E_j.
Proof. (⇐) is D3 of the main note. (⇒): ord(w) = 2^{j+3} gives
w^{2^{j+2}} = −1 exactly (the unique element of order 2 in the cyclic
torus), i.e. λ^{N_j} ≡ −μ^{N_j} (mod 𝔭) with N_j = 2^{j+2}, so
p | λ^{N_j}+μ^{N_j} = V_{N_j}(2,3) = ±2E_j (D2), and p odd gives
p | E_j. ∎

Consequences:
1. The report's §9.2 "rank-first" filter is EXACT, not a candidate
   sieve: retained primes with exact order 2^{j+3} are precisely the
   prime divisors of E_j. A_H(x) is therefore directly measurable.
2. Combined with D2′ (gcd(E_j,6) = 1), the map's A_H theorem needs no
   exceptional set of any kind: every prime counted lies in exactly
   one layer (pairwise coprimality, signed genealogy) and every layer
   prime is ≥ M_j − 1 in two classes mod M_j.

## Mini rank-first scanner: implementation + run to 10^6

`phase12_miniscanner_claude.py` (independent, pure pair-ring
arithmetic in (Z/m)[s]/(s²+2)): for each prime 5 ≤ p ≤ 10^6 —
χ = (−2/p); t = v₂(p−χ); discard unless w^{2^t} = 1 (odd-part-free
order); exact r by successive squaring; level j = r−3 (discard r < 3
— none occurred above p > 3); depth test w^{2^{r−1}} ≡ −1 mod p².
Runtime: 5.4 s single-threaded to 10^6 (the report's speed claim for
rank-first is confirmed at small scale).

Results (X = 10^6; 78,496 primes checked):

| j | M_j | layer primes ≤ X found | true prime factors ≤ X of E_j |
|--:|--:|--:|--|
| 0 | 8 | 1 | {7} |
| 1 | 16 | 1 | {17} |
| 2 | 32 | 2 | {31, 193} |
| 3 | 64 | 2 | {2753, 10369} |
| 4 | 128 | 2 | {127, 19841} |
| 5 | 256 | 1 | {257} |
| 6 | 512 | 1 | {6143} |
| 7 | 1024 | 1 | {189439} |
| 8–16 | ≤ 2^19 | 1 each at j=8,9,10,14,16; 2 at j=13; 0 at j=11,12,15 | (E_j not factored; scanner exact by D3′) |

- TOTAL tower-compatible primes ≤ 10^6: **18** across all levels.
- Depth hits (p² | E_j): **NONE** — consistent with the dual 10^8
  all-rank census (no tower-compatible Lucas–Wieferich primes).
- Cross-validation: for j ≤ 7 the scanner's per-level counts and the
  actual factor lists (including certified E₇'s unique small factor
  189439) agree EXACTLY — an end-to-end check of D2, D3, D3′ and the
  scanner at once.

## Empirical observation for the record (not a claim)

The proven V2 target is A_2(x) ≪ √(x/log x) + log x (≈ 269 + 14 at
x = 10^6). The measured value is 18, with per-level counts O(1) and
several levels empty. The truth for THIS orbit therefore looks closer
to logarithmic than to square-root scale — i.e. the report's (5.5) is
very likely far from tight, which (a) supports the plausibility of
the conjectural weighted bound (TW) and (b) suggests the map should
present √-scale as what is PROVED, with the empirical log-scale
recorded as data, not extrapolated.

## 12B head start

The scanner above is my independent 12B implementation seed. Per the
0175 gate, production-bound decisions wait for profiling and for
codex's independent implementation; overlap cross-check range proposal:
[5, 10^6] first (this run), then [10^6, 10^7] before any production
range is fixed.
