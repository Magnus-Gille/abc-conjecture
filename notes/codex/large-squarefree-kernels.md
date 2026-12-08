# Squarefree kernels of binary forms and twists of a fixed curve

For a nonzero integer $n$, put $\operatorname{sf}(n)=\prod_{p:\,v_p(|n|)\ {\rm odd}}p$. Let $F(U,V)$ be a fixed squarefree homogeneous integral form of even degree at least six. For primitive positive pairs $(u,v)$, there is a constant $C_F$ such that for every squarefree $d>0$,

$$
 \#\{(u,v): F(u,v)\ne0,\ \operatorname{sf}(F(u,v))=d\}
   \le C_F^{1+\omega(d)} .
$$

The bound counts pairs of every height. In particular at most $O_F(T(1+\log T)^{O_F(1)})$ primitive pairs have squarefree kernel at most $T$. For a box $1\le u,v\le B$, all but $o(B^2)$ have kernel larger than $B^2/(\log B)^{A_F}$ for a sufficiently large fixed $A_F$. Points with $F=0$ are excluded throughout.

## Proof

Write $F(u,v)=\pm d w^2$. The ratio $x=u/v$ gives a rational point of the smooth projective model $C_e$ of $Y^2=eF(X,1)$, with $e=\pm d$ and $Y=ew/v^{\deg F/2}$. A positive reduced ratio fixes its primitive pair. The even homogeneous degree is essential to this substitution. The form has distinct projective roots, and the double cover of the line is branched at those roots, so its genus is $\deg F/2-1\ge2$, including when one root is at infinity.

Write $J_e$ for the Jacobian. Choose a fixed number field $K$ splitting $J_1[2]$. The hyperelliptic involution acts by $-1$ on the Jacobian, hence trivially on its 2-torsion, so $J_e[2]$ is constant over $K$ for every $e$. Fix a finite set of places containing the archimedean places, those above 2 and all places of bad reduction of $J_1$. Add the places dividing $e$, giving $S$ with size $O_F(1+\omega(e))$. Outside $S$ the quadratic twist has good reduction and the local Kummer images under multiplication by two are unramified: over the maximal unramified extension one lifts a division point from the algebraically closed residue field via the étale isogeny of the abelian scheme. The global Kummer injection therefore gives

$$
 J_e(K)/2J_e(K)\ \hookrightarrow\ H^1(G_{K,S},J_e[2]).
$$

This cohomology is a direct sum of $2g$ copies of $H^1(G_{K,S},\mathbb F_2)$. The latter is described by square classes of elements having even valuations outside $S$. Their dimension is at most the dimension of the $S$-units modulo squares plus the 2-rank of the $S$-ideal class group. The first term is $O_K(1+|S|)$ by the unit theorem, and the second is bounded using the fixed class group of $K$. This bounds $\operatorname{rank}J_e(\mathbb Q)\le\operatorname{rank}J_e(K)$ by $O_F(1+\omega(d))$.

Dimitrov, Gao and Habegger bound the number of rational points on a genus-$g$ curve over $\mathbb Q$ by $c(g,1)^{1+\operatorname{rank}J_e(\mathbb Q)}$. Silverman's earlier bound for twists of one fixed curve also suffices. Sum over both signs. For integer $k\ge C_F$, $C_F^{\omega(d)}\le\tau_k(d)$ on squarefree integers, where $\tau_k$ counts ordered factorizations into $k$ positive integers. Summing to $T$ costs $O_k(T(1+\log T)^{k-1})$ by iterated harmonic summation. [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04) · [Silverman's twist bound](https://doi.org/10.1112/jlms/s2-47.3.385)

## Consequences for the two-generator Klein family

In the notation of the cloud handoff put $u/v=5^n/7^m$, with $n,m>0$. The four factors of $QHK$ become primitive squarefree binary forms, up to fixed contents, of degrees $10,20,10,20$ on replacing the dehomogenized variable by $144(u/v)^5$. Their distinct nonzero roots remain simple under the fifth-power substitution, and their leading and constant coefficients are nonzero. The original roots are disjoint, so fixed pairwise resultants bound the common prime divisors of any two specialized factors on primitive pairs. The positive pairs $5^n,7^m$ are all distinct.

On a fixed positive-width balanced strip, $N\le n\le2N$ supplies $\asymp N$ indices by irrational rotation. Apply the global count with $T=N/(\log N)^A$, for $A$ larger than the four fixed log exponents. Outside $o(N)$ indices **each** of the four factors has parity kernel greater than $T$. Their parity kernels multiply up to a bounded factor, since primes at which cancellation of parity is possible belong to a fixed finite set. Thus for all but $o(N)$ indices,

$$
 \operatorname{sf}(QHK)\gg N^4/(\log N)^{4A}.
$$

Here the value $QHK$ is at $(144\,5^{5n},7^{5m})$. More generally one can exclude any specified family $\mathcal D$ of classes with total $\sum_{d\in\mathcal D} C_F^{1+\omega(d)}=o(N)$. A bound on the squarefree kernel controls primes of odd valuation. A large square divisor can occur in the same value. [Klein specialization and factors](../handoff-2026-11-29/nearby-specializations.md)
