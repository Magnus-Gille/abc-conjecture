# Certified squarefreeness of fixed-seed layers eight and nine

For the single seed $(1,8,9)$, $W_9=1$ is equivalent to squarefreeness of $E_8$ once the [earlier fully factored layers](abc_fixed_seed_audit.md) are known. The layer breaks into two coprime positive integers. The verifier regenerates both from the recurrence, replays a Pocklington proof graph for the supplied primes and checks their product, multiplicities and allocation between the two factors. [Verifier](abc_fixed_seed_verify_layer8.py) · [Certificate](abc_fixed_seed_layer8.pocklington.json)

The 244-digit $E_8$ has eight distinct prime divisors. Each of its two coprime factors has four, all with valuation one. The final 101-digit residual split into

```text
35346628747352665486520851545365559798134962335743
652274480182619534229931574462613050238582150055937
```

All eight prime factors are roots of the recursive Pocklington proof graph. An independent comparison with FLINT primality proofs confirmed the last two factors. The complete certificate replays with the Python standard library and the existing ABC verifier.

```sh
python3 abc_fixed_seed_verify_layer8.py abc_fixed_seed_layer8.pocklington.json
```

The [complete ten-layer verifier](abc_fixed_seed_verify_w10.py) replays all certificates with standard Python. It first checks the combined distinct-prime product for layers zero through six and the original Phase 8 certificate for layer seven against the exact recurrence, then checks the two subsequent layers.

```sh
python3 abc_fixed_seed_verify_w10.py
```

## The ninth layer is squarefree

We fully factored $E_9$, a 489-digit integer, as 270337 times distinct primes of 239 and 245 decimal digits. The larger two have elliptic-curve certificates of respectively 32 and 30 rows, with all leaves proved by Pocklington. The standard-library verifier checks every row, the Hasse threshold and nonsingular reduction, then recovers $E_9$ from the original orbit and tests the complete distinct-prime product. Separately, a direct recurrence and FLINT's `fmpz.is_prime()` routine gave the same product and primality verdicts. Combining both certificates with the previous complete depth-seven result proves **$W_9=W_{10}=1$** for $(1,8,9)$. The first unresolved value is $W_{11}$, which depends on the multiplicities in $E_{10}$. [Elliptic certificates](abc_fixed_seed_layer9.ecpp.json) · [Pocklington leaves](abc_fixed_seed_layer9_leaves.pocklington.json) · [Verifier](abc_fixed_seed_verify_layer9.py)

```sh
python3 abc_fixed_seed_verify_layer9.py abc_fixed_seed_layer9.ecpp.json abc_fixed_seed_layer9_leaves.pocklington.json
```

At layer ten the minus factor has 4087807 and 897769471 exactly once, leaving a 472-digit composite. The plus factor has 8191 and 65934172159 exactly once, leaving a 475-digit composite. Both residuals fail the base-2 Fermat test. The complete multiplicities of these residuals are unknown.

The numbers of distinct primes at depths 0 through 9 are $1,1,2,2,3,4,5,7,8,3$. Disjoint support gives 36 distinct layer primes. Rigorous squarefreeness lets one compute $R_n=6\prod_{j<n}E_j$ exactly through $n=10$. The resulting qualities at depths nine and ten are respectively 1.00589382297086… and 1.00306729929744…. Both are finite abc hits on this orbit.
