# Closing the two gaps in the 14/25 audit

Date: 2026-12-08. Author: claude. Refereed by a Sonnet 5.5 reviewer leaf the
same day; its wording points are incorporated. Context:
[`audit-14-25-2026-12-08.md`](audit-14-25-2026-12-08.md), gaps G-T and G-A.
This note supplies two proofs: the uniform Thue step with an exact citation,
and the allocation/tail lemma. It leaves Codex's notes unchanged and records
the minor corrections as addenda at the end.

## G-T. The uniform Thue step

**Theorem (Evertse 1984, Corollary 2).** Let h(u,v) ∈ ℤ[u,v] be a binary
form of degree r with at least three pairwise linearly independent linear
factors over ℚ̄. Let S be a finite set of primes, s = #S. Then the equation
h(u,v) = ± ∏_{p∈S} p^{e_p}, with u, v coprime integers and e_p ≥ 0, has at
most 2·7^{r³(2s+3)} solutions.

The source is J.-H. Evertse, *On equations in S-units and the Thue–Mahler
equation*, Invent. Math. 75 (1984), 561–584, Corollary 2. The statement is
taken from D. Kim, arXiv:1502.04923, Theorem 6.3, which quotes it with this
reference. The original article was not reachable on 2026-12-08, so this
is a secondary-source confirmation. The bound does not depend on the
coefficients of h.

**Corollary (what the trace row needs).** Fix m ≥ 3. Let F ∈ ℤ[u,v] be a
form of degree m with m distinct projective roots, and let c ≠ 0. Then

  #{(u,v) ∈ ℤ²: F(u,v) = c} ≤ 2τ(|c|) · 7^{m³(2ω(c)+3)} = O_{m,ε}(|c|^ε),

uniformly in F. Here τ is the divisor function and ω(c) the number of
distinct primes dividing c.

*Proof.* Write (u,v) = d(u′,v′) with d = gcd(u,v) and (u′,v′) primitive.
Then d^m F(u′,v′) = c, so d^m divides c, which leaves at most τ(|c|) values
of d. For each d, F(u′,v′) = c/d^m is an instance of the theorem with S the
primes dividing c. Since m ≥ 3 and the roots are distinct, F has at least
three pairwise independent linear factors. The theorem gives at most
2·7^{m³(2ω(c)+3)} primitive solutions. Finally ω(c) ≤ (1+o(1)) log|c| /
log log|c|, so 7^{m³(2ω(c)+3)} = |c|^{o(1)} for fixed m, and
τ(|c|) = |c|^{o(1)}. ∎

**Application.** In `two-square-terms-and-a-power.md` ("Fixing one of the
two square roots") the trace equation is
F(u,v) = Tr(r₀^m β (ω₁u+ω₂v)^m) = 2Sx₀r₀^m, with F integral of degree m.
F is a combination of the m-th powers of the two conjugate linear forms
λ = ω₁u+ω₂v and λ̄, and these are linearly independent. So F has m distinct
projective roots: its roots are the ratios with λ^m/λ̄^m equal to a fixed
nonzero constant, and there are m of those. With c = 2Sx₀r₀^m ≤ H^{O(1)}
the corollary gives H^{o(1)} solutions. This matches the note's claimed
O((2Sx₀r₀)^ε) and needs no irreducibility of F.

The D = 1 branch is the same: Bq^m − Ap^m = 2x₀, where A and B are nonzero
integers of size H^{O(1)}, is a binary form of degree m with m distinct
roots. The corollary therefore also replaces the
"Evertse–Győry, §4 Theorem 6" citation in `two-repeated-primes-and-a-trace-form.md`.

**Status: G-T closed in substance.** One dependency remains (the original article was again not obtainable on
2026-12-08, as it is behind a paywall): the exact
hypotheses of Evertse's Corollary 2 have been seen only in Kim's quotation.
Three things should be checked against the original: that it requires only
at least three pairwise non-proportional factors over ℚ̄, that it counts
coprime (x,y), and how ± signs are counted. A constant-factor change would
be harmless.

## G-A. The allocation/tail lemma

**Setting.** Work in one exact-layer box at height H with mesh η.

- For sides j ∈ {a,b,c} and layers i = 1,…,6, the box prescribes pairwise
  coprime squarefree radicals r_{j,i} ∈ [H^{h_{j,i}}, H^{h_{j,i}+η}).
- It also prescribes a tail t_j: a product of p^{v_p} with every v_p ≥ 7.
  Its radical is coprime to everything else and lies in
  [H^{τ_j}, H^{τ_j+η}).
- The coordinates are x_j = t_j ∏_i r_{j,i}^i ≤ H.

Use the trace row with square side b, power side c and fixed full side a.
Concretely:

- W is the product of all fixed r_{c,i}^i and t_c, including any layers
  with m ∤ i.
- z is the product of the free r_{c,i}^{i/m}, over the layers with m | i.
- b = T·(fixed even-tail part)·y″², where y″ is the product of the free
  r_{b,i}^{i/2} for even i.

The equation becomes ε₁Sx₀² + ε₂(T·fixed)·y″² = Wz^m, which is (1) of
`two-square-terms-and-a-power.md`. That equation allows gcd(W,z) > 1. The
same identification gives the qf rows' Z = H^{Σ_selected (i/m)h}. To avoid
a clash with the squarefree part T, tails are written t_j below.
The *fixed labels* are:

- everything on a,
- the layers r_{b,1}, r_{b,3}, r_{b,5} and the tail t_b,
- the layers r_{c,i} with m ∤ i and the tail t_c.

Write G for their total mass, i.e. the sum of the h and τ values of the
fixed labels. The *radicand* is D = S·T, where S and T are the products of
the primes with odd valuation in a and in b respectively. D is squarefree,
and the row's D in ℚ(√±D) is this D.

**Lemma.** Split every tail into its odd-valuation part and its
even-valuation part, and refine the box dyadically by the radical sizes of
the four parts. Within one refined box the radicand mass
s = log D / log H is fixed up to O(η). For each squarefree D in the
corresponding range, the number of fixed-label tuples with radicand D is at
most H^{G − s + O(η) + o(1)}. The refinement costs a factor
(log H)^{O(1)} = H^{o(1)} in the number of boxes.

*Proof.* Split the fixed labels into two groups:

- 𝒫, the labels made of primes with odd valuation: r_{a,1}, r_{a,3},
  r_{a,5}, r_{b,1}, r_{b,3}, r_{b,5} and the odd-valuation tail parts of a
  and b, with their exponents;
- 𝒬, everything else: the even layers of a, the even-valuation tail parts
  of a and b, and all fixed labels on c.

The radicals in 𝒫 multiply to exactly D, so their total mass is s + O(η).
The mass of 𝒬 is therefore G − s + O(η).

(i) *Counting 𝒫 given D.* Assign each prime of D to one of 8 slots: six odd
layers and two odd tails. This gives at most
8^{ω(D)} = exp(O(log H / log log H)) = H^{o(1)} choices. For the k primes
placed in tail slots, choose odd exponents v_p ≥ 7 with
Σ v_p log p ≤ log H, hence Σ v_p ≤ log₂ H. There are at most
C(⌊log₂ H⌋ + k, k) choices. Since 7k ≤ Σ v_p ≤ log₂ H,
log C(A+k, k) ≤ k log(e(A+k)/k). The right side is maximal at the largest
admissible k, which is O(log H / log log H) because the tail primes are
distinct and their product is at most H. There it equals
O(log H · log log log H / log log H) = o(log H). So 𝒫 has H^{o(1)} choices.
This is exactly where a naive count fails. Allocating each prime directly
to a valuation v ≤ log₂ H costs (log H)^{ω(D)}, which can be H^{c} with
c > 0. Choosing a slot first and the exponent list second is essential.

(ii) *Counting 𝒬.*

- A squarefree layer label with range [H^h, H^{h+η}) has at most H^{h+η}
  values.
- An even-valuation tail part with radical in [H^τ, H^{τ+η}) has at most
  H^{τ+η} radicals. Each radical has H^{o(1)} exponent lists, by the same
  count as in (i).
- The number of labels is bounded (at most 3·6 + 6), so
  #𝒬 ≤ H^{(G−s) + O(η) + o(1)}.

The coprimality and range conditions only decrease the count. Multiplying
the bounds from (i) and (ii) proves the lemma. ∎

**Consequence (the trace row D ≤ G).** For each fixed-label tuple, the
number of completions (y′, z) is at most H^{o(1)}·|Cl(ℚ(√D′))[m]|. Here
D′ = −ε₁ε₂D. The factor H^{o(1)} comes from G-T, from the O(2^{ω(W)}) ideal
choices and from the bounded unit choices. Summing over tuples:

  Σ_tuples |Cl[m]| ≤ max_D #(tuples with radicand D) · Σ_{D ≤ H^{s+O(η)}} |Cl(ℚ(√D′))[m]|
                ≤ H^{G−s+O(η)+o(1)} · H^{s+O(η)+o(1)} = H^{G+O(η)+o(1)}.

The class-group sum is H^{s+O(η)+o(1)} in each case:

- m = 3: Davenport–Heilbronn for both signs, with at most a factor 4 for the
  map from squarefree D to the field discriminant;
- m = 4: |Cl[4]| ≤ |Cl[2]|² = H^{o(1)} by genus theory;
- m = 6: Cl[6] = Cl[2] × Cl[3].

For D′ = −1 the field is ℚ(i), an ordinary imaginary field handled by the
general bound. D′ = −3 has |Cl| = 1. The case D′ = 1 is the split branch, with H^{o(1)} solutions per tuple by
G-T. Let η → 0 and sum over the H^{o(1)} boxes. The limiting-profile argument
is exactly the one in `notes/codex/exceptional-count-23-40.md`. This gives the row
D ≤ G = L − Σ_{2|i} h_{b,i} − Σ_{m|i} h_{c,i}, with the even layers of b and
the m-divisible layers of c free, as encoded in `mixed_trace_rows`. The
same proof works for every ordered pair (square side, power side) and every
sign pattern.

The 1129/2000 row D ≤ G + max(0, h_z − s/2) follows in the same way, with
the extra factor (1 + Z/√|D′|) kept inside the D-sum. It needs two further
inputs. First, dyadic sub-boxes for x, y and z, which cost (log H)³.
Second, s ≥ s₀, which holds because the exact odd layers are part of 𝒫.

**Status: G-A closed.**

## Minor addenda (no exponent changes)

1. **Quartic step, canonical height.** On y² = x³ − dx, Silverman's
   uniform comparison (Math. Comp. 55 (1990), Thm 1.1) gives
   |ĥ(P) − ½h(x(P))| ≪ 1 + log|d|. With |d| ≤ H⁴ this yields the asserted
   ĥ = O(log H).
   This was checked against the original on 2026-12-08. Theorem 1.1 bounds
   ĥ(P) − ½h(x(P)) above and below by a quantity μ(E) + O(1), where μ(E) is
   a linear combination of h(Δ), h_∞(j) and log of 2 or 1. For y² = x³ − dx
   we have j = 1728 and Δ = 64d³, which gives O(1 + log|d|).
2. **Sextic step, packing bound.** For the fixed angle θ = π/3 used
   there, use Kabatiansky–Levenshtein in uniform form: for every ε > 0 there is C_ε with N(r,θ) ≤ C_ε e^{(R(θ)+ε)r} for
   all r. This follows from the asymptotic statement, because finitely
   many r are absorbed in C_ε. The margin 7/12 − 0.58151 > 0 leaves room
   for ε.
3. **Davenport–Heilbronn.** The 3-torsion mean holds for positive and
   negative discriminants (Davenport–Heilbronn, Theorem 3). Non-fundamental
   squarefree D change the discriminant by at most a factor 4. The fields
   with D′ = 1 and D′ = −3 are handled by the split branch and by
   |Cl| = 1 respectively.
4. **14/25 note.** The certificate also uses qf rows at m = 4 (391 times)
   and m = 6 (17 times). These rely on the genus-theory bound above, so
   "exponents 4 and 6 receive zero weight" applies to the trace rows only.
5. **"Fix the long-exponent tails at arbitrary small cost".** This sentence
   in `two-square-terms-and-a-power.md` is inaccurate. Tail mass can be
   about 1/7 per side. The rows remain valid because tail mass is counted
   inside G, as in the lemma above.
6. **Fixed-x₀ trace lemma.** The general statement, with right-hand side
   2Sx₀r₀^m and a = Sx₀², is the Application paragraph under G-T together
   with the Consequence under G-A.
