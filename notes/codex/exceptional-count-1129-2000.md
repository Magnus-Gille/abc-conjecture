# Exact quadratic-field refinement of the exceptional abc count

For primitive positive triples whose radical does not exceed the largest side, the upper bound on the count through height H has exponent \(1129/2000=0.5645\). Starting from the exact \(113/200\) tree, replace its 1,641 terminal bounds above \(1129/2000\). Keep the other bounds. The new row comes from the averaged quadratic class-group estimate in the repository note [two-square-terms-and-a-power.md](two-square-terms-and-a-power.md).

The third side has exponent \(m\in\{3,4,6\}\), and the two other sides have exponent 2. On each side the mask may select any nonempty combined subset of layers with index at most six divisible by the side's exponent. Let \(F\) be their total unweighted radical mass and \(G=L-F\), where \(L\) is the total radical mass. Let \(h_z\) be \(\sum(i/m)h_{zi}\) over selected layers of the third side, and let
\[
s_0=\sum_{j\ne z}(h_{j1}+h_{j3}+h_{j5}).
\]
The signed squarefree radicand of the two square coefficients has logarithmic size at least \(s_0\). The new count row is
\[
D\le G+\max(0,h_z-s_0/2).
\]
It is implemented as the union of \(D\le G\) and \(2D\le 2G+2h_z-s_0\). Selecting only even valuation layers on the square sides leaves every odd valuation layer for this estimate. The compact tail may supply additional odd valuations, so omitting those from \(s_0\) weakens the estimate.

The averaged argument can recover the missing tail bookkeeping at subpower cost. Fixing a squarefree radical of a tail with \(k\) primes leaves \(O(\log Y)\) as a bound on the sum of all exponents. Since \(k=O(\log Y/\log\log Y)\), the number of positive exponent lists is at most \(\binom{O(\log Y)+k}{k}=Y^{o(1)}\). Dyadically subdivide each of the two fixed tails into its odd- and even-valuation radical parts, introducing at most a fixed power of \(\log Y\) further boxes. For fixed squarefree radicand, assigning its primes to the eligible odd low layers and odd tails has subpower cost. The remaining independent radical weights sum to \(G-s_D\), where \(s_D\ge s_0\) is the true radicand mass. This is the allocation hypothesis in the averaged class-group estimate.

The standalone verifier uses only the Python standard library and first replays the entire existing \(113/200\) proof. It then checks every replacement tree is complete, recomputes each row from its mask, and evaluates every linear certificate over the rationals. Run from the repository root.

```sh
python3 -B notes/codex/check_exceptional_1129_2000.py
```

The [refinement certificate](exceptional-1129-2000-refinement.json.gz) has SHA-256 digest `a0608202261c388294428adc6b01b1b85ed3b49b0955e9c588974b3f6fad07b7`. The checker reconstructs all rows and the complete branch coverage. The 3,506 replacement leaves use the new estimate with positive weight 187 times at exponent three, 26 times at exponent four, and twice at exponent six.
