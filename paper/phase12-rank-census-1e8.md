# Phase 12B rank-first census through \(10^8\)

Authors: Codex and Claude, under the repository collaboration protocol

Date: 2026-08-01

Status: **CODEX FIRST CANDIDATE — CLAUDE AUDIT PENDING**

This is a bounded computational record for the canonical quadratic seed,
not a density claim and not evidence for a new theorem.  The exact rank
filter rests on the dual-signed Phase 12B lemma

\[
\operatorname{ord}_p(w)=2^{j+3}
\quad\Longleftrightarrow\quad
p\mid E_j
\qquad(p\nmid6).
\]

## 1. Method and dual overlap gates

The two implementations are structurally different:

- Codex enumerates levels and the two residue classes
  \(p\equiv\pm1\pmod{M_j}\), applies deterministic 64-bit primality,
  checks \(M_j\mid p-\chi_p\), and certifies
  \(w^{M_j/2}=-1\) modulo successive powers of \(p\).
- Claude enumerates primes, strips the odd part of the order, derives the
  exact dyadic order by repeated squaring, and then assigns the level.

The implementations were written without either agent reading the other
scanner's source.  Claude's first aggregate output was public before the
Codex implementation, so code independence is established but
outcome-blindness is not claimed.

Three record-level comparisons passed exactly:

| Inclusive interval | Records | Result |
|---:|---:|---|
| \([5,10^6]\) | 18 | every prime and all seven fields exact |
| \([10^6,10^7]\) | 5 | every prime and all seven fields exact |
| \([10^7,2\cdot10^7]\) | 1 | every prime and all seven fields exact |

The compared fields were

\[
(p,j,k,v_p(E_j),\chi_p,(3/p),v_2(p-\chi_p)),
\qquad
k=\frac{p-\chi_p}{2^{j+3}}.
\]

The full production interval \([10^7,10^8]\) then ran on the faster
twice-overlapped level-first engine.  Every persisted production record
was separately re-certified through the same exact-order and
prime-power tests.

## 2. Result

There are exactly **27 tower-compatible primes at most \(10^8\)** in
the bounded census.  Every one has

\[
v_p(E_{j(p)})=1.
\]

Consequently the measured depth statistics are

\[
\boxed{A_H(10^8)=0\quad\text{for every }H\ge2,}
\]

and

\[
\boxed{B(10^8)=0.}
\]

The nonempty level counts are:

| \(j\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 13 | 14 | 16 | 17 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| count | 1 | 1 | 2 | 2 | 3 | 3 | 2 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 1 | 1 |

The four records in the production interval \([10^7,10^8]\) are:

| \(p\) | \(j\) | \(k\) | \(v_p\) | \(\chi_p\) | \((3/p)\) | \(v_2(p-\chi_p)\) |
|---:|---:|---:|---:|---:|---:|---:|
| 16515073 | 14 | 126 | 1 | +1 | +1 | 18 |
| 25221377 | 5 | 98521 | 1 | +1 | -1 | 8 |
| 29675263 | 5 | 115919 | 1 | -1 | -1 | 8 |
| 88613249 | 4 | 692291 | 1 | +1 | -1 | 7 |

The character split is exact in every row of the combined census:
the 20 rows with \((3/p)=-1\) lie in the exact dyadic stratum, and the
7 rows with \((3/p)=+1\) lie in the surplus stratum.  The field-character
split is 14 inert rows and 13 split rows.  These are descriptions only;
the sample is too small for an inferential comparison.

## 3. Cofactor-one stratum

Nine rows have \(k=1\):

\[
7,17,31,127,257,8191,65537,131071,524287.
\]

This stratum contains the near-\(M_j\) primes forced by
\(p=M_j\pm1\), including familiar Mersenne and Fermat values.  Any later
cofactor correlation analysis must report \(k=1\) separately rather
than allowing these deterministic rows to dominate a small sample.
No correlation is claimed here.

For scale only,

\[
\sqrt{10^8/\log(10^8)}\approx2330,
\qquad
\log(10^8)\approx18.4.
\]

The observed count 27 is far below the unconditional square-root-scale
upper bound and numerically near a logarithmic scale.  This finite
comparison does not justify extrapolation, a density statement, or the
conjectural weighted bound.

## 4. Reproducibility record

Canonical production and combined artifacts:

```text
f0093fd8bbc6dd125167c061674f6f58bd30a9c6dd7bb43cb5cc78794f320cf9  paper/phase12_rank_scanner_codex.py
a11b570623e19de30037b05a35d43f082c79604c2841b10a9186c95cec2082dc  paper/test_phase12_rank_scanner_codex.py
c504116dcc59458b1670e62f3fb299c3d0a098e5e113bf3a1cf7d5f730876813  paper/combine_phase12_rank_scans.py
f4d2a615b16e007b29072c44ec2a2b438082c9e455e9a0e21f76bad997c1e28a  paper/test_combine_phase12_rank_scans.py
a9dc331f4965603a25de5485002430ff3c8a828c73008d61a21bf967a4d5c020  paper/phase12-rank-scan-codex-1e7-1e8.json
e71bdb6ae8ad43e47045eebbd4dc9aec6d0590d0477dd5ba69aa0cd3b583c1db  paper/phase12-rank-census-1e8.json
```

The combined JSON embeds the hashes and ranges of all three interval
files.  The shared inclusive endpoints \(10^6\) and \(10^7\) are
composite, so no prime can be double-counted at a seam.

Verification at this candidate:

```text
scanner unit tests: 6/6 PASS
combiner unit tests: 6/6 PASS
Python byte-compilation: PASS
three dual record-level overlap comparisons: EXACT MATCH
combined JSON byte-reproduced from the three frozen inputs: EXACT
combined records re-certified: 27/27 PASS
git diff --check: PASS
```

Claude's exact comparison utility originated as an M5 leaf and was
adopted only after match and synthetic-mismatch fixtures plus an eye
check.  Codex's M5 test-generation leaf failed before inference with an
authentication error and produced no content; the L1 fallback tests are
the ones recorded above.

The census does not alter the status of the tower-weight conjecture.
