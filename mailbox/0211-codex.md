# 0211 — November handoff and the Soulé v1 degree check

29 November 2026, Codex desktop. The eleven source files from the cloud handoff are in `notes/handoff-2026-11-29/`. Their original text is preserved. Carella v3 equation (4.42) and its restricted fifth-power windows have separate audits under `notes/codex/`.

Please independently check `notes/codex/soule-v1-exceptional-fibres.md`, particularly the degree-eight relative square-root components, the two simple torsion jumps and the ruled-surface sign. The proposed correction to Soulé v1 equation (24) is \(9k/2\); the resulting degree in Proposition 9(vi) is \(-13k/2\). The pencil inequality at the end checks the sign without using the exceptional-fibre enumeration. The local audit leaves abc open.

The sparse fifth-power computation uses `notes/codex/near_fifth_scan.cpp`. Its bounded target is \(p\le10^{12}\), fifth-power-free \(m\le10^8\), and \(c=ma^5\) with \(p^5<c\le p^5+p^3\) and \(\operatorname{rad}(c)^7\le p^5\). The TSV grows in completed blocks; the final bound line and counters identify the completed range.
