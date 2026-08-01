---
title: "Viable Angles of Attack on the Deep Lucas-Wieferich Tail"
subtitle: "Research strategy report for the Chebyshev abc-orbit programme"
date: "2026-08-01"
prepared_for:
  - "Magnus Gille"
  - "Claude Fable Max"
  - "GPT-5.6-sol xhigh"
repository: "https://github.com/Magnus-Gille/abc-conjecture"
reviewed_revision: "2e3c38af48d25046bf8345ba68e968b8df77b313"
status: "Research report; not peer reviewed"
---

# Viable Angles of Attack on the Deep Lucas-Wieferich Tail

## Research strategy report for the Chebyshev `abc`-orbit programme

**Repository reviewed:** [`Magnus-Gille/abc-conjecture`](https://github.com/Magnus-Gille/abc-conjecture)  
**Frozen revision:** [`2e3c38af48d25046bf8345ba68e968b8df77b313`](https://github.com/Magnus-Gille/abc-conjecture/tree/2e3c38af48d25046bf8345ba68e968b8df77b313)  
**Date:** 1 August 2026

> **Scope warning.** This report does not prove the fixed-orbit conjecture, does not prove a new case of the `abc` conjecture, and does not certify novelty. It combines repository-established results, new elementary deductions, finite computational checks, conjectural targets, and speculative research directions.

> **Normalization correction.** The canonical quadratic Lucas pair in the repository census is `(P,Q)=(14,81)`. The minimal `(2,3)` descent developed below comes directly from
> `7 +/- 4 sqrt(-2) = -(1 +/- sqrt(-2))^4`.
> This corrects an imprecise conversational reference to the intermediate `(2,9)` pair.

## Status legend

- **Repository-established:** proved or explicitly recorded in the reviewed repository, subject to specialist review.
- **Elementary deduction in this report:** a short consequence of the repository framework, not yet peer reviewed.
- **Computationally checked:** verified on finite data, but not an asymptotic theorem.
- **Proposed target:** conjectural or strategic.

No new observation below should be presented as a novelty claim without a dedicated prior-art search.

---

# 1. Executive assessment

The project has produced a coherent and useful reduction. The exact radical telescope, normalized prime genealogy, local root classification, bounded iterated local mean, and fixed-orbit reductions are substantive structural results. The present hard frontier is accurately identified as a deep diagonal Lucas-Wieferich tail.

The best next move is **not** to attack ordinary Lucas-Wieferich primes globally. It is to exploit the much narrower conjunction forced by the orbit:

- the prime must be Lucas-Wieferich for one fixed pair;
- its rank of apparition must be a pure power of the orbit degree;
- in the quadratic case, after a minimal descent, the relevant order is an exact power of two;
- only the weighted valuation excess matters.

The central recommendation is therefore:

> **Prove a valuation-weighted square-root counting theorem for the tower-conditioned Lucas-Wieferich set.**

For the quadratic orbit, define

$$
B(x)=
\sum_{\substack{p\le x\\p^2\mid E_{j(p)}}}
\bigl(v_p(E_{j(p)})-1\bigr)\log p,
$$

where `j(p)` is the unique birth layer. The proposed target is

$$
\boxed{B(x)\ll_\varepsilon x^{1/2+\varepsilon}.}
\tag{TW}
$$

This is much narrower than controlling all Lucas-Wieferich primes. It is naturally suggested by an elementary unweighted estimate derived below:

$$
\#\{p\le x:p^2\mid E_j\text{ for some }j\}
\ll
\sqrt{\frac{x}{\log x}}+\log x.
$$

Thus the unweighted tower-compatible set already lies on a square-root scale. The missing content is a weighted upgrade showing that exceptional valuation depths do not destroy that scale.

A second, logically independent obstruction remains: a single enormous prime `p` with only `p^2 | E_j` can contribute logarithmic mass comparable to the entire layer. That is not a deep-valuation problem. It is a large-prime radical-distribution problem and should be pursued separately.

The recommended main line is

$$
\boxed{
\text{minimal }(2,3)\text{ descent}
\longrightarrow
\text{pure-dyadic-rank scanner}
\longrightarrow
\text{explicit Frobenius quotient}
\longrightarrow
B(x)\ll x^{1/2+\varepsilon}.
}
$$

In parallel:

$$
\boxed{
\text{product of distinct large primitive divisors}
\longrightarrow
\text{control of the huge-prime squarefull tail}.}
$$

---

# 2. What the current project has established

The summary below is drawn especially from:

- [`STATUS.md`](https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/STATUS.md)
- [`paper/fixed-orbit-phase6-map.md`](https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/fixed-orbit-phase6-map.md)
- [`paper/polynomial-window-phase7-map.md`](https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/polynomial-window-phase7-map.md)
- [`paper/chebyshev-companion.tex`](https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/chebyshev-companion.tex)

## 2.1 Universal transfer and normalized genealogy

For every degree `d >= 2`, the homogenized Chebyshev map sends an admissible primitive triple `a+b=c` to a new primitive triple. One fixed quadratic Lucas sequence controls the entire orbit. After normalization at primes dividing `d`, the layer values

$$
E_{d,j}=\frac1d\left|\frac{U_{d^{j+1}}}{U_{d^j}}\right|
$$

are integral, avoid the seed support, and are pairwise coprime. Every non-seed prime has a unique birth layer.

## 2.2 Exact radical telescope

Writing

$$
W_{d,n}=\prod_{j<n}\frac{E_{d,j}}{\operatorname{rad}(E_{d,j})},
$$

the project obtains

$$
\frac{\operatorname{rad}(a_nb_nc_n)}{c_n}
=
\frac{\operatorname{rad}(a_0b_0c_0)}{c_0}
\frac{|\sin(d^n\theta)|}
{d^n\sin\theta\,W_{d,n}}.
$$

The archimedean sine factor is controlled at exponential scale by linear forms in logarithms. The fixed-orbit obstruction is therefore the repeated-prime mass in `W_{d,n}`.

## 2.3 Exact fixed-orbit reduction

For the quadratic and prime-degree orbits, define

$$
\delta_j=\log\frac{E_j}{\operatorname{rad}(E_j)}.
$$

The repository proves

$$
\log W_n=o(d^n)
\quad\Longleftrightarrow\quad
\delta_j=o(d^j)
\quad\Longleftrightarrow\quad
\log\operatorname{Sq}(E_j)=o(d^j),
$$

where

$$
\operatorname{Sq}(N)=\prod_p p^{\lfloor v_p(N)/2\rfloor}.
$$

The layer-cake identity

$$
\delta_j=\sum_{h\ge2}\sum_{p^h\mid E_j}\log p
$$

shows why controlling only the number of squared primes is insufficient: unbounded valuation depth must also be controlled.

## 2.4 Rank localization and congruence floor

Every sufficiently large layer prime lies in two thin congruence classes:

$$
p\equiv\pm1\pmod{q_j},
$$

with

$$
q_j=
\begin{cases}
2^{j+2},&d=2,\\
\ell^{j+1},&d=\ell\text{ an odd prime}.
\end{cases}
$$

Every prime contributes all of its rank-Wieferich excess at its unique birth layer.

## 2.5 Unconditional moving window

Using Stewart's valuation lemma, the project proves that for

$$
L_j=\frac{\log q_j}{\log\log q_j}
$$

and every fixed

$$
0<\gamma<\frac1{103.8},
$$

the weighted defect from primes

$$
p\le q_j\exp(\gamma L_j)
$$

is `o(q_j)`. This window is larger than every fixed multiple of `q_j`, but smaller than `q_j^(1+epsilon)` for every fixed positive `epsilon`.

## 2.6 Polynomial window equals its deep tail

For

$$
D_j(Y)=
\sum_{\substack{p\le Y\\p^2\mid E_j}}
(v_p(E_j)-1)\log p,
$$

the project splits

$$
D_j(Y)=T_{j,K}(Y)+R_{j,K}(Y),
$$

where `T` truncates every valuation excess at `K` and `R` is the excess beyond `K`.

If

$$
Y=q_j^\beta,
\qquad 1\le\beta<2,
\qquad
K_j=o\!\left(\frac{q_j^{2-\beta}}{\log q_j}\right),
$$

then

$$
T_{j,K_j}(Y)=o(q_j),
$$

and

$$
D_j(Y)=o(q_j)
\quad\Longleftrightarrow\quad
R_{j,K_j}(Y)=o(q_j).
$$

All bounded and moderately growing lift depths are therefore already harmless.

## 2.7 Lucas-Wieferich bridge

Outside the fixed exceptional primes,

$$
p^2\mid E_j
\quad\Longrightarrow\quad
v_p\bigl(U_{p-\chi(p)}\bigr)=v_p(E_j)\ge2.
$$

A valuation of at least three gives a super-Wieferich prime ideal in the relevant quadratic field.

## 2.8 Finite computation

The repository records:

- a complete squarefree factorization of the 122-digit quadratic layer `E_7`;
- independent Lucas-Wieferich censuses through `10^8`;
- exactly four Lucas-Wieferich primes across the canonical quadratic, cubic, and quintic pairs;
- none with tower-compatible rank;
- none super-Wieferich.

| Pair | Prime | Rank | Tower-compatible? | Depth at least 3? |
|---|---:|---:|---:|---:|
| `(14,81)` | `65519` | `455` | no | no |
| `(-2,25)` | `47` | `24` | no | no |
| `(-2,25)` | `31220573` | `7805143` | no | no |
| `(-6,49)` | `53` | `26` | no | no |

## 2.9 Bounded iterated local mean

The all-degree companion proves an exact local-density formula and a bound

$$
L_d(n)\le C_d<\infty
$$

uniformly in the number of layers `n`, in the stated iterated profinite limit. This concerns seed averages, not the one fixed rational seed.

---

# 3. The blocker is actually two blockers

## 3.1 Deep multiplicity at modest-size primes

Within a polynomial window

$$
p\le q_j^\beta,
\qquad 1<\beta<2,
$$

even the adversarial assumption that every candidate prime is squared costs only

$$
O(q_j^{\beta-1}\log q_j)=o(q_j).
$$

Fixed valuation three, four, or any bounded depth is also harmless. Even depths growing nearly as fast as

$$
\frac{q_j^{2-\beta}}{\log q_j}
$$

are harmless after truncation. The remaining polynomial-window failure mode is an aggregate of primes with extraordinarily large valuation. This is a genuinely deep local-lift problem.

## 3.2 Ordinary squaring at enormous primes

Suppose instead that

$$
p\asymp\exp(cq_j)
$$

and merely `p^2 | E_j`. Then

$$
(v_p(E_j)-1)\log p\ge\log p\asymp q_j.
$$

One such prime can carry full-scale defect without being super-Wieferich or having unusually high valuation.

## 3.3 Consequence for strategy

| Region | Real issue | Appropriate target |
|---|---|---|
| `p <= q_j^(2-eta)` | exceptionally deep valuation | weighted tower-Wieferich theorem |
| `p > q_j^(2-eta)` | logarithmic mass of huge repeated primes | radical mass / many distinct large prime divisors |

A proof about super-Wieferich finiteness could solve the first problem and still leave the second untouched.

---

# 4. A cleaner minimal Lucas normalization for the quadratic orbit

For the seed

$$
(a_0,b_0,c_0)=(1,8,9),
$$

put `s = sqrt(-2)`. The repository's canonical quadratic Lucas pair is generated by

$$
\alpha=7+4s,
\qquad
\beta=7-4s,
$$

so `alpha+beta=14` and `alpha beta=81`.

Define

$$
\lambda=1+s,
\qquad
\mu=1-s.
$$

Then

$$
\lambda+\mu=2,
\qquad
\lambda\mu=3,
\qquad
\alpha=-\lambda^4,
\qquad
\beta=-\mu^4.
$$

Let `V_n(2,3)=lambda^n+mu^n`. The quadratic layer is

$$
E_j=|b_j-a_j|
=
\frac12\left|\alpha^{2^j}+\beta^{2^j}\right|.
$$

Therefore

$$
\boxed{
E_j=
\frac12\left|V_{N_j}(2,3)\right|,
\qquad
N_j=2^{j+2}.
}
\tag{4.1}
$$

Put

$$
w=\frac{\lambda}{\mu}
=
\frac{1+s}{1-s}
=
\frac{-1+2s}{3}.
$$

Let `p` be a prime divisor of `E_j`, with `p` not dividing `6`. Dividing

$$
\lambda^{N_j}+\mu^{N_j}\equiv0\pmod p
$$

by `mu^N_j` gives

$$
w^{N_j}\equiv-1\pmod p.
$$

Since `N_j` is a power of two,

$$
\boxed{\operatorname{ord}_p(w)=2N_j=2^{j+3}.}
\tag{4.2}
$$

Write

$$
\chi_p=\left(\frac{-2}{p}\right).
$$

The norm-one torus over `F_p` has order `p-chi_p`, so

$$
\boxed{2^{j+3}\mid p-\chi_p.}
\tag{4.3}
$$

The repository's existing condition uses modulus `2^(j+2)`. The minimal descent doubles the available modulus in the quadratic case.

## 4.1 Additional quadratic-character refinement

A second elementary refinement is

$$
\boxed{
w\text{ is a square in the norm-one torus modulo }p
\quad\Longleftrightarrow\quad
\left(\frac3p\right)=1.
}
\tag{4.4}
$$

The proof is short.

- In the split case, the quadratic character of `w=lambda/mu` is the product of the characters of `lambda` and `mu`, hence the character of `lambda mu = 3`.
- In the inert case, `mu=lambda^p` in `F_(p^2)`. The quadratic character of `w` inside the norm-one group is again the character of the norm `lambda^(p+1)=3`.

Put `r=j+3`, so that `ord_p(w)=2^r`. In a cyclic group of order `p-chi_p`, an element of order `2^r` is a square exactly when the group order contains at least one additional factor of two. Therefore

$$
\boxed{
\begin{aligned}
\left(\frac3p\right)=-1
&\Longrightarrow
v_2(p-\chi_p)=j+3,\\
\left(\frac3p\right)=1
&\Longrightarrow
v_2(p-\chi_p)\ge j+4.
\end{aligned}
}
\tag{4.5}
$$

This divides the candidate primes into an exact dyadic stratum and a surplus-dyadic stratum.

## 4.2 Check on the completely factored level `E_7`

For `j=7`, equation (4.3) predicts

$$
2^{10}=1024\mid p-\chi_p.
$$

All seven certified factors of `E_7` are in fact `+/-1 mod 1024`, not merely `+/-1 mod 512`.

| `p` | `p mod 1024` | `(-2/p)` | `(3/p)` | `v_2(p-chi_p)` |
|---:|---:|---:|---:|---:|
| 189439 | 1023 | -1 | -1 | 10 |
| 750692351 | 1023 | -1 | +1 | 11 |
| 9825841153 | 1 | +1 | +1 | 12 |
| 298196593663 | 1023 | -1 | -1 | 10 |
| 991245449894911 | 1023 | -1 | -1 | 10 |
| 6726631000961507661177857 | 1 | +1 | -1 | 10 |
| 28434404151626641091139435909034910237447173121 | 1 | +1 | -1 | 10 |

The final column obeys (4.5) exactly.

## 4.3 Why the minimal normalization matters

It provides:

1. the fundamental quadratic field `Q(sqrt(-2))` with discriminant `-8`;
2. the class-number-one ring `Z[sqrt(-2)]`;
3. the simple factorization
   $$
   3=(1+\sqrt{-2})(1-\sqrt{-2});
   $$
4. a doubled congruence modulus for every quadratic layer prime;
5. the additional character `(3/p)` controlling surplus two-adic divisibility;
6. a natural two-power Kummer tower attached to the fixed norm-one `S`-unit `w`, with finite ramification support at the primes over `2` and `3`;
7. a substantially cheaper rank-first computation;
8. a clean Frobenius-quotient formulation of the Wieferich lift.

The minimal normalization should be inserted into the companion manuscript before further large computation.

---

# 5. An unconditional square-root count for tower-compatible deep lifts

The current project controls each level by congruence counting and by the total size of the layer. Combining those bounds across the geometric tower gives an unconditional global count that does not appear to be isolated in the repository.

## 5.1 Definition

For an integer `H >= 2`, let

$$
A_H(x)=
\#\left\{
p\le x:
p^H\mid E_j\text{ for some }j
\right\}.
$$

Because the layers are pairwise coprime, every prime occurs in at most one layer.

## 5.2 Levelwise candidate bound

Set

$$
M_j=2^{j+3}=2N_j.
$$

Every prime divisor of `E_j` lies in one of the two classes

$$
p\equiv\pm1\pmod{M_j}.
$$

Therefore the number of candidates at level `j` below `x` is

$$
O\!\left(\frac{x}{M_j}+1\right).
\tag{5.1}
$$

## 5.3 Levelwise size bound

Since `|lambda|=|mu|=sqrt(3)`, equation (4.1) gives

$$
|E_j|\le 3^{N_j/2}=3^{M_j/4}.
$$

Suppose `r` distinct primes satisfy `p^H | E_j`. Every such prime is at least `M_j-1`, so

$$
(M_j-1)^{Hr}\le |E_j|.
$$

Hence

$$
r\ll\frac{M_j}{H\log M_j}.
\tag{5.2}
$$

Combining (5.1) and (5.2),

$$
A_{H,j}(x)
\ll
\min\left\{
\frac{x}{M_j}+1,
\frac{M_j}{H\log M_j}
\right\}.
\tag{5.3}
$$

## 5.4 Summation over the dyadic tower

The `M_j` form a geometric sequence. Balance the two main terms near

$$
M_0\asymp\sqrt{Hx\log x}.
$$

For `M_j <= M_0`, use the size bound. For `M_j > M_0`, use the candidate bound. Both geometric tails have size

$$
O\!\left(\sqrt{\frac{x}{H\log x}}\right).
$$

The additive `+1` terms contribute `O(log x)`. Thus, through the natural range `2 <= H << x/log x`,

$$
\boxed{
A_H(x)
\ll
\sqrt{\frac{x}{H\log x}}+\log x.
}
\tag{5.4}
$$

In particular,

$$
\boxed{
A_2(x)
\ll
\sqrt{\frac{x}{\log x}}+\log x.
}
\tag{5.5}
$$

## 5.5 Interpretation

Equation (5.5) says that tower-compatible squared primes are already unconditionally sparse on a square-root scale. This is more relevant than counting all Lucas-Wieferich primes, most of which have the wrong rank and can never enter the orbit.

However, (5.4) counts primes without valuation weights. Summing the layer-cake over unbounded `H` can still permit a total weighted mass as large as order `x`. This is exactly where the deep-tail obstruction survives.

The theorem supplies the correct baseline for the next target: the missing result should be a weighted square-root theorem, not merely an unweighted rarity theorem.

---

# 6. The principal proposed target: a weighted square-root theorem

## 6.1 Tower-Wieferich set

Let

$$
\mathcal T=
\left\{p:p^2\mid E_j\text{ for some }j\right\}.
$$

Let `j(p)` be the unique birth layer of `p in T`, and define

$$
B(x)=
\sum_{\substack{p\le x\\p\in\mathcal T}}
\bigl(v_p(E_{j(p)})-1\bigr)\log p.
\tag{6.1}
$$

## 6.2 Proposed principal conjecture

$$
\boxed{
B(x)\ll_\varepsilon x^{1/2+\varepsilon}
\qquad\text{for every }\varepsilon>0.
}
\tag{TW}
$$

A weaker form

$$
B(x)\ll x^\theta
\qquad\text{for one }\theta<1
$$

already gives one polynomial window. The square-root form is proposed because:

- the unweighted set already satisfies a square-root estimate;
- the congruence moduli form a geometric tower;
- heuristic Wieferich probabilities are much smaller than the theorem asks;
- exponent `1/2` closes every fixed polynomial window below exponent two.

## 6.3 Why this is narrower than ordinary Wieferich theory

The function `B(x)` ignores almost all Lucas-Wieferich primes. A prime is counted only if:

1. it is Wieferich for the fixed minimal element `w`;
2. its order modulo `p` is an exact power of two;
3. that order corresponds to an actual orbit level;
4. it is weighted only by the excess valuation relevant to the radical defect.

For example, the quadratic all-rank Lucas-Wieferich prime `65519` has rank `455` and contributes nothing to `B(x)`.

## 6.4 Implication for every polynomial window below two

Let

$$
Y=q_j^\beta,
\qquad 1\le\beta<2.
$$

The layer defect below `Y` satisfies

$$
D_j(Y)\le B(Y).
$$

Assuming (TW),

$$
D_j(q_j^\beta)
\ll_\varepsilon
q_j^{\beta(1/2+\varepsilon)}.
$$

Choose

$$
0<\varepsilon<\frac1\beta-\frac12.
$$

Then

$$
\beta\left(\frac12+\varepsilon\right)<1,
$$

so

$$
\boxed{
D_j(q_j^\beta)=o(q_j)
\qquad\text{for every fixed }\beta<2.
}
\tag{6.2}
$$

Thus (TW) solves the entire polynomial-window side of the fixed-orbit problem in one theorem.

## 6.5 Depth-stratified route

Define

$$
A_H^{\log}(x)=
\sum_{\substack{p\le x\\p^H\mid E_{j(p)}}}\log p.
$$

Then

$$
B(x)=\sum_{H\ge2}A_H^{\log}(x).
$$

A viable route to (TW) would be a depth-sensitive strengthening such as

$$
A_H^{\log}(x)
\ll_\varepsilon
x^{1/2+\varepsilon}H^{-1-\delta}
$$

for some `delta > 0`, uniformly over the relevant range of `H`. Any summable decay in `H` would convert the unweighted square-root geometry into the desired weighted theorem.

This formulation may be better suited to higher Frobenius quotients or finite-logarithm methods than a direct attack on `B(x)`.

---

# 7. Recasting the lift as an explicit Frobenius quotient

The minimal pair turns the abstract Lucas-Wieferich event into the vanishing of one trace-free Frobenius quotient.

## 7.1 Frobenius operator

Let

$$
K=\mathbf Q(\sqrt{-2}),
\qquad
\mathcal O_K=\mathbf Z[\sqrt{-2}].
$$

For `p` not dividing `6`, define

$$
\sigma_p(s)=\chi_p s,
\qquad
\chi_p=\left(\frac{-2}{p}\right).
$$

Thus `sigma_p` is the identity in the split case and conjugation in the inert case.

For a `p`-adic unit `z in O_K`, define

$$
\mathcal F_p(z)=
\frac{z^p-\sigma_p(z)}{p\,\sigma_p(z)}
\pmod p.
\tag{7.1}
$$

This logarithmic Frobenius quotient is additive under multiplication modulo `p`:

$$
\mathcal F_p(xy)=\mathcal F_p(x)+\mathcal F_p(y).
\tag{7.2}
$$

## 7.2 The fixed norm-one element

Recall

$$
w=\frac{\lambda}{\mu},
\qquad
\lambda=1+s,
\qquad
\mu=1-s.
$$

We have

$$
\frac{w^p}{\sigma_p(w)}
\equiv
1+p\bigl(\mathcal F_p(\lambda)-\mathcal F_p(\mu)\bigr)
\pmod{p^2}.
$$

In the split case, `sigma_p(w)=w`, so the left side is `w^(p-1)`. In the inert case, `sigma_p(w)=w^(-1)`, so it is `w^(p+1)`. Uniformly,

$$
\frac{w^p}{\sigma_p(w)}=w^{p-\chi_p}.
$$

Therefore

$$
\boxed{
p\text{ is }w\text{-Wieferich}
\quad\Longleftrightarrow\quad
\mathcal F_p(\lambda)=\mathcal F_p(\mu).
}
\tag{7.3}
$$

## 7.3 Relation to the ordinary Fermat quotient of 3

Because `lambda mu = 3`, additivity gives

$$
\mathcal F_p(\lambda)+\mathcal F_p(\mu)
=
\mathcal F_p(3)
=
q_p(3),
$$

where

$$
q_p(3)=\frac{3^{p-1}-1}{p}\pmod p.
$$

Combining this with (7.3),

$$
\boxed{
p\text{ is }w\text{-Wieferich}
\quad\Longleftrightarrow\quad
\mathcal F_p(\lambda)
=
\mathcal F_p(\mu)
=
\frac12q_p(3).
}
\tag{7.4}
$$

Equivalently, the `sqrt(-2)` component of

$$
\mathcal F_p(1+\sqrt{-2})
$$

vanishes.

## 7.4 Why this formulation is promising

The obstruction becomes:

> Vanishing of the trace-free component of one explicit finite logarithm, restricted to primes for which the fixed norm-one element has exact dyadic order.

This is more structured than a generic Lucas-Wieferich condition. It opens possible connections to:

- finite logarithms and finite polylogarithms;
- Fermat quotient character sums;
- `p`-derivations;
- explicit reciprocity in `Q(sqrt(-2))`;
- averaging over the odd cofactor in
  $$
  p-\chi_p=2^{j+3}k;
  $$
- higher Frobenius quotients for valuations at least three.

The correct averaging variable is likely the cofactor `k` within a fixed dyadic rank layer, not the set of all primes and not a family of varying bases.

---

# 8. An explicit harmonic-sum formula

The minimal Lucas pair also yields an elementary finite-harmonic expression for the first Wieferich quotient.

## 8.1 Lucas quotient

Let `U_n(2,3)` be defined by

$$
U_0=0,
\qquad
U_1=1,
\qquad
U_{n+2}=2U_{n+1}-3U_n.
$$

For `p` not dividing `6`, define

$$
L_p=
\frac{U_{p-\chi_p}(2,3)}p
\pmod p,
\qquad
\chi_p=\left(\frac{-2}{p}\right).
\tag{8.1}
$$

The numerator is divisible by `p`. For a tower-compatible prime of exact order `2^(j+3)`, local lifting gives

$$
\boxed{
p^2\mid E_j
\quad\Longleftrightarrow\quad
L_p=0\pmod p.
}
\tag{8.2}
$$

## 8.2 Harmonic notation

Let

$$
H_m=\sum_{a=1}^m\frac1a\pmod p
$$

and

$$
q_p(2)=\frac{2^{p-1}-1}{p}\pmod p.
$$

All fractions below are interpreted in `F_p`.

## 8.3 Explicit formula

Using

$$
U_n(2,3)=
\sum_{r\ge0}\binom n{2r+1}(-2)^r
$$

and the binomial expansions modulo `p^2`, one obtains

$$
\boxed{
L_p\equiv
\begin{cases}
\displaystyle
\frac{q_p(2)}6
+
\sum_{r=0}^{(p-3)/2}(-2)^rH_{2r+1},
&\chi_p=1,\\[1.4em]
\displaystyle
-\frac{q_p(2)}2
-
\sum_{r=1}^{(p-3)/2}
\frac{(-2)^r}{2r(2r+1)},
&\chi_p=-1
\end{cases}
\pmod p.
}
\tag{8.3}
$$

A direct recurrence check for every prime `5 <= p < 500` found no discrepancy. This is a finite regression check, not a substitute for the short formal proof.

## 8.4 Proposed analytic use

Write

$$
p-\chi_p=2^{j+3}k.
$$

The next programme is:

1. impose the exact dyadic rank condition before studying (8.3);
2. regroup the harmonic sum into blocks modulo `2^(j+3)`;
3. express it by a discrete Fourier transform on the cyclic subgroup generated by `w mod p`;
4. isolate the dependence on the cofactor `k`;
5. seek a mean-square estimate as `k` varies;
6. derive the corresponding formula one level deeper modulo `p^2`, where second-order binomial terms introduce expressions involving
   $$
   H_m^2-H_m^{(2)};
   $$
7. use those higher finite-log conditions to obtain summable decay with valuation depth.

Harmonic-sum congruences for Lucas sequences are an established technique, but no novelty claim is made for the exact specialization (8.3) without a dedicated search.

---

# 9. A rank-first computational programme

The existing census tests the all-rank Lucas-Wieferich condition and filters by rank afterward. That is mathematically valid but computationally misaligned with the orbit: nearly every hit found can never occur in a layer.

The minimal normalization permits the order of operations to be reversed.

## 9.1 Quadratic ring

Represent elements of

$$
R_{p^a}=(\mathbf Z/p^a\mathbf Z)[s]/(s^2+2)
$$

as pairs `(A,B)` corresponding to `A+Bs`.

Use

$$
w=\frac{-1+2s}{3}.
$$

This avoids an explicit inversion of `1-s`.

## 9.2 Rank-first algorithm

For every prime `p` not dividing `6`:

1. Compute
   $$
   \chi=\left(\frac{-2}{p}\right).
   $$
2. Compute
   $$
   t=v_2(p-\chi).
   $$
3. In `R_p`, test
   $$
   w^{2^t}=1.
   $$
   Because `ord_p(w)` divides `p-chi`, this is equivalent to saying that the order of `w` has no odd factor.
4. If the test fails, discard the prime immediately. It cannot occur in any quadratic layer.
5. If it succeeds, determine the exact `r` with
   $$
   \operatorname{ord}_p(w)=2^r
   $$
   by repeated squaring.
6. If `r < 3`, discard it. Otherwise its possible orbit level is
   $$
   j=r-3.
   $$
7. In `R_(p^2)`, test
   $$
   w^{2^{r-1}}\equiv-1\pmod{p^2}.
   $$
   This is equivalent to
   $$
   p^2\mid E_j.
   $$
8. If desired, continue modulo `p^3`, `p^4`, and so on to determine the exact valuation.

## 9.3 Why it is faster

The all-rank test normally exponentiates to an exponent comparable to `p`. The rank-first test usually performs only `v_2(p-chi)` quadratic-ring squarings, whose average is small. The expensive `p^2` test is performed only after the pure-dyadic rank filter succeeds.

## 9.4 Data to record

For every tower-compatible prime candidate, record

$$
\left(
p,
j,
k,
v_p(E_j),
\chi_p,
\left(\frac3p\right),
v_2(p-\chi_p)
\right),
$$

where

$$
k=\frac{p-\chi_p}{2^{j+3}}.
$$

The key empirical questions are:

- Does valuation depth correlate with the cofactor `k`?
- Does it correlate with the surplus dyadic stratum `(3/p)=1`?
- Does it correlate with additional Kummer-residuacity conditions?
- Is the first-order Frobenius quotient equidistributed within each rank layer?
- Does the count by depth resemble a geometric law in `p`?

## 9.5 Better computational objective

Extending the all-rank census mainly finds more irrelevant ranks. The next computation should instead measure directly:

$$
A_H(x)
\quad\text{and}\quad
B(x)
$$

for the tower-conditioned set.

A null result to a much larger bound would still not prove the theorem, but it would calibrate the correct conjecture and provide data for the cofactor-based analysis.

---

# 10. The separate huge-prime tail

Even a proof of the weighted square-root theorem does not automatically control primes above `q_j^(2-o(1))`.

## 10.1 Correct formulation

Fix `0 < eta < 1`. Define the large-prime part

$$
E_j^{>}=
\prod_{\substack{p^{v_p(E_j)}\parallel E_j\\p>q_j^{2-\eta}}}
p^{v_p(E_j)}.
$$

The desired statement is

$$
\boxed{
\log E_j^{>}
-
\log\operatorname{rad}(E_j^{>})
=o(q_j).
}
\tag{10.1}
$$

Equivalently, the enormous-prime part should be almost squarefree in logarithmic mass.

This is not primarily a super-Wieferich statement. A single valuation-two prime can violate it.

## 10.2 Why standard primitive-divisor theory is insufficient

A theorem giving one primitive divisor per layer says almost nothing about the radical. If

$$
\log|E_j|\asymp q_j,
$$

then the required radical mass is also of order `q_j`, not merely `log q_j`.

Likewise, a lower bound for the greatest prime factor does not imply that most of the logarithmic mass lies on distinct primes.

## 10.3 The theorem worth seeking

A useful target would be a product-of-distinct-large-primes estimate such as

$$
\boxed{
\sum_{\substack{p\mid E_j\\p>Y}}
\log p
\ge
(1-\varepsilon)\log|E_j|
}
\tag{10.2}
$$

for a suitable `Y=Y_j`, or a deletion-stable version that remains true after removing a controlled number of exceptional prime powers.

A weaker but still useful statement would bound the logarithmic mass remaining after deleting the `r` largest distinct prime factors.

## 10.4 Revisit Stewart's product argument, not only its largest-factor corollary

Stewart's 2013 theorem is used in the repository through a pointwise valuation lemma and a greatest-prime-factor framework. A possible new direction is to revisit the underlying cyclotomic-product argument and retain information about the **full product of distinct primitive divisors** rather than discarding everything except the largest one.

This is speculative. However, it targets the correct global obstruction. Improving the numerical constant `1/103.8` in the current subpower window does not: any fixed improvement still leaves a qualitative gap between `q_j^(1+o(1))` and the exponential size of `E_j`.

## 10.5 Adjacent square-kernel literature

Ribenboim's paper *The square-free kernel of x^(2^n)-a^(2^n)* is directly adjacent in topic. The earlier review did not identify in it a theorem supplying the exponentially large radical contribution required here. That negative conclusion should nevertheless be checked against the full text before being relied upon in a manuscript.

The relevant question is not merely whether the squarefree kernel tends to infinity, but whether its logarithm captures all but `o(q_j)` of the logarithmic size of the layer.

---

# 11. A stronger almost-sure consequence of the local mean

The all-degree local-mean theorem appears to imply a clean almost-sure statement in the natural admissible profinite seed space.

## 11.1 Infinite defect random variable

Let an admissible profinite seed be sampled with its natural Haar probability measure. Define

$$
D_\infty=
\sum_{j\ge0}
\sum_{p\nmid2d}
\sum_{h\ge2}
\log p\,
\mathbf 1_{p^h\mid E_{d,j}}.
\tag{11.1}
$$

For fixed `n`, the local-mean theorem computes the expectation of the corresponding truncated sum and gives

$$
\mathbf E[D_n]=L_d(n)\le C_d.
$$

Because the summands are nonnegative and `D_n` increases to `D_infinity`, monotone convergence gives

$$
\mathbf E[D_\infty]
=
\lim_{n\to\infty}L_d(n)
\le C_d<\infty.
$$

Hence

$$
D_\infty<\infty
\quad\text{almost surely}.
$$

## 11.2 Consequence

Every squared-prime event contributes at least `log 3`. Therefore finite total defect implies only finitely many pairs `(j,p)` with

$$
p^2\mid E_{d,j}.
$$

Thus

$$
\boxed{
\text{For Haar-almost every admissible profinite seed,
all sufficiently high layers are squarefree.}
}
\tag{11.2}
$$

Consequently, for almost every such profinite seed:

- `W_(d,n)` eventually stabilizes;
- the repeated-prime defect is bounded;
- the normalized defect tends to zero.

## 11.3 Limitation and next step

This does not prove anything pointwise for the rational seed `(1,8)`. A fixed rational seed is a measure-zero point in the profinite space.

It nevertheless identifies a plausible derandomization programme:

1. prove a second-moment bound for the total local defect;
2. exploit exact cross-level root disjointness and rank incompatibility to control covariance;
3. transfer the profinite estimate to integer seed boxes;
4. allow the number of layers to grow slowly with box height;
5. seek an “almost all integer seeds” theorem before returning to the fixed seed.

This route is more plausible than trying to infer a pointwise result directly from a first moment.

---

# 12. What recent Wieferich results do and do not provide

## 12.1 Li and Zhao: eventual behavior at one fixed prime ideal

Ruofan Li and Jiuzhou Zhao prove a higher Wieferich property for a fixed prime ideal. For an unramified prime ideal and a fixed algebraic number, sufficiently high successive congruence levels eventually cease to be Wieferich in their sense.

This is relevant conceptually, but its threshold depends on the prime ideal. It does not provide a uniform bound on the initial valuation

$$
v_p(E_j)
$$

as `p` varies. That varying-prime uniformity is exactly what the deep tail requires.

Their introduction also notes that infinitude of classical Wieferich primes remains open even assuming `abc`.

## 12.2 Fellini and Murty: conditional non-Wieferich primes

Nic Fellini and M. Ram Murty prove lower bounds for non-Wieferich prime ideals under number-field `abc`, and under a weaker package including finiteness of super-Wieferich primes.

This supports the repository's diagnosis that super-Wieferich finiteness is a recognized open hypothesis. It does not supply an unconditional theorem for the fixed `S`-unit `w`, nor does a count of non-Wieferich primes control the weighted, rank-conditioned set `B(x)`.

## 12.3 Stewart: strongest present moving-window input

Stewart's valuation lemma supplies a subpower saving in the pointwise valuation and yields the repository's growing harmless window. Summing it throughout a fixed polynomial window loses a fixed power, so it cannot establish the needed weighted theorem by itself.

The correct question is whether the proof can be reorganized to yield an average or product theorem over the rank-conditioned candidates.

## 12.4 Harmonic Lucas congruences

Zhi-Wei Sun's work confirms that congruences mixing harmonic numbers and Lucas sequences are an established technique. It does not by itself prove the required rank-conditioned average, but it supports the finite-logarithm route represented by equation (8.3).

## 12.5 Primitive divisor results

Voutier and the classical primitive-divisor literature guarantee new prime support in broad settings. Their standard form does not give enough distinct-prime logarithmic mass to settle the huge-prime tail.

---

# 13. Directions to deprioritize

The following may remain useful as supporting tools, but should not be the primary workstream.

## 13.1 Global density of all Lucas-Wieferich primes

The orbit sees only primes with pure degree-power rank. An all-rank theorem spends most of its strength on irrelevant primes.

## 13.2 GRH or fixed-field Chebotarev alone

The mod-`p^2` lift is a diagonal local condition. In the natural exponent-`p` Kummer extension, the tested prime is ramified and has no Frobenius element. Fixed auxiliary fields can encode only finite-level information.

A family Chebotarev or large-sieve argument might still emerge after the dyadic-rank reformulation, but ordinary fixed-field Chebotarev is not the missing theorem.

## 13.3 Further all-rank censuses

The existing `10^8` census already demonstrates that all-rank hits are mostly irrelevant. Computation should be redirected to pure dyadic ranks before testing Wieferich depth.

## 13.4 Generic primitive-divisor theorems

One primitive divisor per layer is far below the radical mass needed for the global tail.

## 13.5 Merely improving the Stewart-window constant

A better constant enlarges the `q_j^(1+o(1))` region but does not cross into any fixed polynomial exponent, much less the exponential scale.

## 13.6 Seed averaging without a transfer theorem

The bounded local mean is strong evidence about the natural ensemble, but a fixed rational seed cannot be recovered from it without uniform integrability, a second moment, or another derandomization mechanism.

## 13.7 `abc`-conditional powerful-part results

These may clarify equivalences but are circular for a programme whose objective is to advance toward `abc`.

---

# 14. Recommended next-work sequence

## Step 1: add the minimal `(2,3)` normalization

Insert a self-contained lemma into the companion manuscript proving:

$$
E_j=\frac12|V_{2^{j+2}}(2,3)|,
$$

$$
\operatorname{ord}_p(w)=2^{j+3},
$$

$$
2^{j+3}\mid p-\left(\frac{-2}{p}\right),
$$

and the `(3/p)` refinement. Add the level-7 mod-1024 table as a regression check.

## Step 2: add the elementary square-root counting theorem

State and prove

$$
A_H(x)
\ll
\sqrt{\frac{x}{H\log x}}+\log x,
$$

particularly

$$
A_2(x)
\ll
\sqrt{\frac{x}{\log x}}+\log x.
$$

This turns the vague statement “the relevant primes are sparse” into an unconditional theorem.

## Step 3: promote the weighted square-root estimate

State

$$
B(x)\ll_\varepsilon x^{1/2+\varepsilon}
$$

as the principal fixed-pair conjecture, with the short proof that it closes every polynomial window below exponent two.

Do not present it as equivalent to the entire fixed-orbit problem; the huge-prime tail remains separate.

## Step 4: implement the rank-first scanner

Use the minimal ring `Z[sqrt(-2)]` and discard non-dyadic ranks before any `p^2` exponentiation. Produce datasets by:

- level `j`;
- cofactor `k`;
- valuation depth;
- split/inert sign;
- `(3/p)`;
- surplus two-adic divisibility.

## Step 5: formalize the Frobenius quotient

Prove equations (7.3) and (7.4) in the paper or a technical note. Then derive explicit higher quotients for valuations at least three. This is the point at which finite polylogarithms, character sums, or reciprocity may become usable.

## Step 6: develop the cofactor average

For

$$
p-\chi_p=2^{j+3}k,
$$

seek cancellation as `k` varies. Possible concrete targets include mean-square bounds for the trace-free Frobenius quotient restricted to the exact dyadic-order primes.

The exact formulation will require care because the residue fields vary with `p`.

## Step 7: run a separate large-radical workstream

Revisit strongest-prime-factor proofs with the explicit objective of retaining the product of distinct primitive divisors. Seek a theorem of the form (10.2), not merely a larger single prime.

## Step 8: extract the profinite almost-sure corollary

Add the monotone-convergence corollary to the local-mean section, after an independent measure-theoretic check. Then investigate a second moment and an almost-all-integer-seeds transfer.

## Step 9: specialist review before stronger claims

The minimal descent, square-root count, harmonic formula, and almost-sure corollary are all short enough for a specialist to check independently. They should be reviewed before being integrated into a public claim of progress.

---

# 15. Recommended specialist packet

The existing draft review request to Professor Nadir Murru is sensible for the Lucas-atom and realization portions. For the deep-tail frontier, a separate packet should be narrower and more technical.

## 15.1 Suggested two-page packet

### Page 1: exact setup

1. Fixed element
   $$
   w=\frac{1+\sqrt{-2}}{1-\sqrt{-2}}.
   $$
2. Layer formula
   $$
   E_j=\frac12|V_{2^{j+2}}(2,3)|.
   $$
3. Exact rank condition
   $$
   \operatorname{ord}_p(w)=2^{j+3}.
   $$
4. Congruence and character refinements.
5. Existing Stewart window.
6. Existing deep-tail reduction.

### Page 2: precise ask

1. Unweighted theorem
   $$
   A_2(x)\ll\sqrt{x/\log x}+\log x.
   $$
2. Weighted target
   $$
   B(x)\ll_\varepsilon x^{1/2+\varepsilon}.
   $$
3. Frobenius quotient: the trace-free component of
   $$
   \mathcal F_p(1+\sqrt{-2})
   $$
   vanishes.
4. Harmonic formula.
5. Rank-first data.
6. One narrowly framed question:

> Is there an existing theorem on finite logarithms, Lucas quotients, or rank-conditioned Fermat quotients that gives any summable decay in valuation depth for this fixed dyadic-rank family?

## 15.2 Relevant expertise

The closest expertise is likely in:

- Lucas and Lehmer valuations;
- `p`-adic logarithmic forms;
- finite logarithms and Fermat quotients;
- primitive-divisor products;
- rank-of-apparition distribution;
- number-field Wieferich primes.

Potentially relevant researchers include specialists in the lines of work associated with Stewart, Yu, Bugeaud, Luca, Sanna, Voutier, Murru, Murty, Fellini, Li, and Zhao. This is not a recommendation to mass-email them; the packet should first be made mathematically compact and independently checked.

## 15.3 How to frame the request

Do not lead with “a proof of `abc`.” Lead with the exact fixed-pair problem:

> For the norm-one element `w=(1+sqrt(-2))/(1-sqrt(-2))`, can one bound the valuation-weighted mass of primes for which `ord_p(w)` is a power of two and `w^(p-chi_p) = 1 mod p^2`?

This is concrete enough for a specialist to recognize applicable or inapplicable tools.

---

# 16. Bottom line

The strongest viable route identified here is

$$
\boxed{
\text{minimal }(2,3)\text{ descent}
\longrightarrow
\text{pure-dyadic-rank scanner}
\longrightarrow
\text{explicit Frobenius quotient}
\longrightarrow
B(x)\ll x^{1/2+\varepsilon}.
}
$$

The key conceptual shift is:

> **Do not try first to prove that Lucas-Wieferich primes are rare. Prove that pure-dyadic-rank Lucas-Wieferich primes have square-root-scale weighted mass.**

The existing genealogy already gives the corresponding unweighted square-root bound. That is the main leverage point.

In parallel, the enormous-prime square tail requires a distinct theorem about radical mass or the product of distinct large primitive divisors. It should not be conflated with the deep local-lift problem.

This division gives the project two sharply formulated fronts rather than one undifferentiated “Wieferich obstruction”:

1. **weighted dyadic-rank finite-logarithm problem below `q_j^(2-o(1))`;**
2. **deletion-stable radical-mass problem above `q_j^(2-o(1))`.**

Both are difficult. The first now has a concrete minimal algebraic model, an unconditional square-root baseline, a fast purpose-built scanner, and an explicit finite-logarithm equation. That is the front to pursue first.

---

# References

## Repository sources

1. Magnus Gille, **abc-conjecture collaboration - joint status**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/STATUS.md>

2. Codex and Claude, **Phase 6 fixed-orbit defect map**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/fixed-orbit-phase6-map.md>

3. Codex and Claude, **Phase 7 polynomial-window map**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/polynomial-window-phase7-map.md>

4. Magnus Gille, **Radical telescopes for Chebyshev transfers of every degree**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/chebyshev-companion.tex>

5. Codex, **Polynomial-window defect: truncation, deep lifts, and the exact missing input**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/notes/codex/polynomial-window-reduction.md>

6. Claude, **The polynomial window reduces to Lucas-Wieferich sparsity**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/notes/claude/window-reduction.md>

7. Magnus Gille, **Prime genealogy in Chebyshev abc-orbits**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/prime-genealogy-draft.md>

8. **Specialist review request - unsent draft**:  
   <https://github.com/Magnus-Gille/abc-conjecture/blob/2e3c38af48d25046bf8345ba68e968b8df77b313/paper/specialist-review-request.md>

## External sources

9. C. L. Stewart, **On divisors of Lucas and Lehmer numbers**, *Acta Mathematica* 211 (2013), 291-314.  
   <https://arxiv.org/abs/1008.1274>  
   <https://doi.org/10.1007/s11511-013-0105-y>

10. Nic Fellini and M. Ram Murty, **Wieferich primes in number fields and the conjectures of Ankeny-Artin-Chowla and Mordell**, revised 11 February 2026.  
    <https://arxiv.org/abs/2508.08472>

11. Ruofan Li and Jiuzhou Zhao, **Non-Wieferich property of prime ideals and a conjecture of Erdos**, submitted 19 January 2026.  
    <https://arxiv.org/abs/2601.12753>

12. Zhi-Wei Sun, **On harmonic numbers and Lucas sequences**.  
    <https://arxiv.org/abs/1001.0348>

13. Paulo Ribenboim, **The square-free kernel of x^(2^n)-a^(2^n)**, *Acta Arithmetica* 101 (2002), 189-197.  
    <https://eudml.org/doc/278799>

14. Paulo Ribenboim and Wayne L. McDaniel, **The square terms in Lucas sequences**, *Journal of Number Theory* 58 (1996), 104-123.  
    <https://doi.org/10.1006/jnth.1996.0068>

15. Paul M. Voutier, **Primitive divisors of Lucas and Lehmer sequences**.  
    <https://arxiv.org/abs/1201.6659>

16. C. L. Stewart, **On divisors of Fermat, Fibonacci, Lucas, and Lehmer numbers**, *Proceedings of the London Mathematical Society* s3-35 (1977), 425-447.  
    <https://doi.org/10.1112/plms/s3-35.3.425>

---

## Final caution

The minimal descent, doubled congruence, character split, square-root count, Frobenius quotient, harmonic formula, and profinite almost-sure corollary are all supported by short derivations. They should nevertheless be independently checked by a number theorist before being represented as established contributions. No novelty claim has been certified for them.
