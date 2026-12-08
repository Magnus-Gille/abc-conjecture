# An upper count with exponent 14/25

Let \(N(X)\) count coprime positive triples \(a+b=c\le X\) with \(\operatorname{rad}(abc)\le c\). The counting argument in this repository gives
\[
 N(X)\ll_\epsilon X^{14/25+\epsilon}
\]
for every fixed \(\epsilon>0\). The preceding exponent was \(1129/2000=0.5645\). Even when the radical condition is strengthened to \(\operatorname{rad}(abc)\le c^{1-\delta}\) for fixed \(\delta>0\), finiteness as \(X\) grows remains open here. The certificate verifies the linear optimization conditional on the analytic and arithmetic estimates in the linked proofs.

In an exact valuation box, choose one entire coordinate to fix. On a second coordinate leave the even layers of indices \(2,4,6\) free. On the third leave the layers of indices \(3,6\) free. For this choice the count exponent is at most the total radical mass of the fixed labels. Indeed the equation becomes a square term with fixed root plus a moving square term, up to signs, equaling a fixed coefficient times a cube. The trace in a quadratic field is fixed. A uniform binary Thue estimate counts its solutions for each ideal class, and the mean of quadratic class-group 3-torsion bounds the sum over fields. The argument allows every assignment of the sides, both real and imaginary fields, split squares, and a common prime between a coefficient and the free root on the same side. [Arithmetic argument](two-square-terms-and-a-power.md) · [Earlier box estimates and compact tails](exceptional-count-1129-2000.md)

Starting at the \(113/200\) tree, 13,241 previously certified bounds exceed the new target. The refinement replaces precisely these regions, using 28,612 terminal regions, and retains 29,725 other finite bounds. The six directed square–cube estimates receive positive rational weight 18,049 times. The analogous estimates at exponents 4 and 6 receive zero weight. Two executions, one with the independent scratch verifier and one with the repository checker, gave the same maximum \(14/25\). The arithmetic arguments remain local research notes. [Certificate](exceptional-14-25-refinement.json.gz) · [Checker](check_exceptional_1129_2000.py)

The certificate has SHA-256 digest 543264d18bbc4e0b0f47495d45f1e95bbea67915bc607f6e37072bd7fefd0ed7. Reproduce the rational check from the repository root.

    python3 -B notes/codex/check_exceptional_1129_2000.py --trace
