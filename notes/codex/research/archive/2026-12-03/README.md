# December 3 research deliveries

Both ZIP deliveries can be checked against their published Git revisions. The archived manifests and Swedish readmes are byte-for-byte copies of the corresponding ZIP entries.

| Delivery (UTC) | Research files | Published contents | Original metadata |
|---|---:|---|---|
| 20.23 | 199 | [4fc9dad](https://github.com/Magnus-Gille/abc-conjecture/tree/4fc9dadf01dceb15b8234501c7cfe23351bf9aaa) | [SHA256SUMS](bundle-2023-UTC/SHA256SUMS) · [Läs mig](bundle-2023-UTC/LÄS-MIG.txt) |
| 21.52 | 247 | [6588a02](https://github.com/Magnus-Gille/abc-conjecture/tree/6588a0271f45b49ffd521cc42916bcf3878adbad) | [SHA256SUMS](bundle-2152-UTC/SHA256SUMS) · [Läs mig](bundle-2152-UTC/LÄS-MIG.txt) |

For each ZIP, each listed path and SHA-256 was checked against its entry and the corresponding file at the linked Git revision. To reproduce the check from a checkout of that revision, run `sha256sum -c /path/to/SHA256SUMS` at its root using the corresponding manifest above.

## Superseded drafts

These four development snapshots survived as unreferenced Git objects. Their archived bytes preserve the original blob IDs. The right column links to the reviewed or expanded research files.

| Historical snapshot | Original Git blob | Successor |
|---|---|---|
| [Candidate factorization script](drafts/abc_central_candidate_factorization.py.txt) | `146ed0072206047dfd110c2a03a1da3e25d6f0d7` | [Script](../../abc_central_candidate_factorization.py) |
| [Fourth research report](drafts/abc_central_fourth_hour_review.md.txt) | `85433a8646e85a18279cf245fad7d59539529ea7` | [Report](../../abc_central_fourth_hour_review.md) |
| [Factor certificates](drafts/abc_central_factor_certificates.md.txt) | `c813dae87a23f3050688f7acd86194ea91070192` | [Certificates](../../abc_central_factor_certificates.md) |
| [Cofactor divisor windows](drafts/abc_central_cofactor_divisor_windows.md.txt) | `f239e08c9e73ae9093c172837db6fb2f8bdd3e32` | [Research note](../../abc_central_cofactor_divisor_windows.md) |
