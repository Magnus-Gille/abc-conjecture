# A finite-height lower bound for the first moment in a box

Write `κ` for the number of atoms at a fixed `d,n` and `r_i` for
their degrees. The weighted Euler calculation and one-prime padding in
[the large-defect note](abc_transfer_defect_large_values.md)
give the local model. The finite-height first-moment lower bound can be strengthened
in the box by retaining the atom label in each lift. Let
`M_H=E_{S_d(H)} W`. For `κ≥2` the strengthened bound is

\[
 \liminf_{H\to\infty}\frac{\log M_H}{\sqrt{\log H/\log\log H}}
 \ \ge\
 \begin{cases}
  \sqrt{8\bigl(\kappa+1/(r_{\min}-1)\bigr)},&r_{\min}>1,\\
  \sqrt8\bigl(1+\sqrt{\kappa-1}\bigr),&r_{\min}=1.
 \end{cases}
\]

For `d=2,n=3` this is `4+√8`, whereas the simple CRT argument gives
`√24`. This lower bound does not require the global limiting law, so it
applies at every fixed depth. The one-dimensional line method is a
separate lower bound. The original argument still covers `κ=1`.

### Counting primitive points per marked projective class

Let `v≥1` be a proposed divisor of `W`, `m=v rad(v)`, and choose for
each `p|v` one simple atom root modulo `p^(v_p(v)+1)`. Marks record
which atom provided the root. The CRT gives `ρ mod m`, and let `m_i`
be the coprime product of prime powers whose marks are `i`. Every
vector of the determinant-`m` lattice
`L={ (a,b)∈Z² : a≡ρ b mod m }` satisfies `m_i|A_i(a,b)` by
homogeneity, even before imposing primitivity. A nonzero vector away
from a rational root line thus has norm at least a constant times
`max_i m_i^(1/r_i)`. The only rational root lines arise from linear
atoms. On the root line of a linear atom `i`, write the vector as
`g` times the primitive integer vector for that line. At each prime
marked to another atom the primitive vector fails the imposed
congruence already modulo `p`, by disjointness. Thus `g` contains the
full prime power of `m` there, and its norm is at least `m/m_i`.
It follows that the shortest vector is bounded below by a constant
times the minimum of `max_i m_i^(1/r_i)` and all `m/m_i` at linear
atoms. If there are no linears use only the first term.

Take a Euclidean reduced basis `u_1,u_2` obtained by taking a
shortest nonzero vector and subtracting an integer multiple of it
from a completing vector. The orthogonal component of the second
has norm `m/|u_1|` and the parallel component has norm at most
`|u_1|/2`. By shortestness their angle has sine at least `√3/2`, and
`|u_1|≤|u_2|≪m/|u_1|`. Fix targets `y_i>0`, put `Y=Σ_i y_i`, and
keep only marks for which `log m_i=(y_i+o_δ(1))log H` within fixed
small relative `δ`. Sufficient conditions for `|u_2|≤H^(1-ε)` are

\[
 Y-\max_i(y_i/r_i)<1,
 \qquad \max_{i\,\mathrm{linear}}y_i<1.
\]

The inequalities are strict, so a sufficiently small fixed `δ`
absorbs the windows and constants. In particular `m≤H^{O(1)}`.

In coordinates on this basis, a rectangle centered at the real
preimage of `(H/2,H/2)`, with side lengths constant multiples of
`R_j=H/|u_j|`, maps inside `[H/4,3H/4]²`. Both `R_j≫H^ε`. The
bounded angle ensures the second coordinate of the center is
`O(R_2)`. The second interval can be shrunk to one sign with its
absolute value bounded between positive constants times `R_2`. Fix `L_0` and a
pair of local classes `(a_*,b_*)` imposing admissibility at `2d`,
with `b_*` a unit. Since `(m,L_0)=1`, the basis is invertible mod
`L_0` and prescribes a pair `(x_*,y_*)` of coefficient classes. For
the second coefficient take `y=σ g p`, where `σ` is the interval
sign and `g=gcd(y_*,L_0)`. The condition on prime `p` is a reduced
class mod `L_0/g`, with the usual trivial congruence when `g=L_0`.
The prime number theorem for this fixed set of possible progressions
gives `≫_d R_2/log H` choices. Omit primes dividing `mL_0`, which
costs only `O(log H)` choices.

Write `β_1,β_2` for the second coordinates of the basis vectors.
Their gcd is one since the lattice contains `(ρ,1)`. At a prime
`q|m`, both ambient coordinates vanish exactly when
`q|β_1 x+β_2 y`. If `q|β_1`, this never occurs because `y` is a unit
mod `q`. Otherwise it removes a single residue of `x`. At a prime
not dividing `m`, both ambient coordinates vanish exactly when both
coefficients do, because the basis is invertible mod that prime.
For a prime dividing `g` the fixed admissibility class already
precludes this. For the chosen prime `p` just exclude `p|x`. Thus
one counts `x` in its prescribed class mod `L_0` while avoiding at
most one class per prime divisor of `mp`. Inclusion-exclusion
has error `O(2^ω(m)) = m^{o(1)}`. The main term is at least a fixed
multiple of `R_1 φ(m)/m`, and `φ(m)/m≥1/(1+ω(m))` by ordering the
primes. Therefore there are `≫ R_1/log H` allowable choices for each
retained `y`. As `|u_1||u_2|≍m`, the lower bound per marked projective
class is `≫ H²/(m(log H)²)`, uniformly in the retained marks.

### Marked Euler tilt and optimization

For each chosen atom assign coefficient
`b_{p,i}=r_{p,i}(1-1/p)/p`, where `r_{p,i}` is that atom's number of
roots at `p`. Summing the root choices for each mark has exactly this
weight in the divisor identity after multiplying by `φ(v)/m`.
Write `U_i=log m_i`. The multivariate Laplace transform of these
weights is

\[
 F(s_1,\ldots,s_\kappa)=\prod_p\left(
     1+\sum_i\frac{b_{p,i}p^{-s_i}}{p^{s_i}-1}\right).
\]

The same prime splitting as in the one-variable estimate gives
`log F(τ_1 s,…,τ_κ s) ~ (Σ_i τ_i^(-1))/(s log(1/s))` for fixed
positive `τ_i`. Each atom has prime average one by its two compatible
classes, and the sum of the increments over atom labels at each prime in the
main range is uniformly `O(1/log(1/s))`. Set `X=log H` and take
`s_i=√(2/(y_i X log X))`. Giving each marked configuration mass
proportional to its weight times `exp(-Σ s_i U_i)`, the probability
that any `U_i` deviates by more than `δ y_i X` from `y_i X` tends to
zero. For coordinate `i`, tilt just `s_i` by `(1±η)` and apply the
same Chernoff inequalities. The log transform change, divided by
`s_i y_i X`, tends to `(1±η)^(-1)-1` while the exponential factor
contributes `±η(1∓δ)`, with negative sum for small `η`.
Undoing the tilt on the concentrated event gives retained total
weight at least
`exp[(√8 Σ_i √y_i - O(δ) + o(1))√(log H/loglog H)]`.
Use `W=Σ_{v|W} φ(v)`, the lattice lower count, and division by
`|S_d(H)|≤H²`. The lost logarithms in the lattice count are negligible
on this scale. For a fixed `v` the marked choices of roots are
indeed distinct CRT classes. Summing over `v` is precisely the
divisor identity. This proves the lower bound for every strictly
admissible target vector with constant `√8 Σ_i√y_i`.

With no linear atom, pick an atom of smallest degree `r`. Impose
`(1-1/r)y_i+Σ_{j≠i}y_j=1` and then multiply the targets by a factor
arbitrarily close to one below. Cauchy gives maximum squared
`(Σ√y_i)²=κ-1+r/(r-1)=κ+1/(r-1)` at the boundary, with targets
proportional to the inverse squares of their coefficients. With
a linear atom, take its target to one and the other targets to
`1/(κ-1)` from below. Both sufficient inequalities are approached
from the strict interior. This gives `1+√(κ-1)` in the second case.

