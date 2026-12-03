# Stopping the adaptive determinant tree at a fixed-coordinate fibre

Work note, 3 December 2026. A change to the stopping rule in the proof of OpenAI's affine counting theorem improves the error in the known local law for fourth and higher valuations in the consecutive-seed octic. This result can be used independently of the square and cube refinements. The proof modification is outside the cited Lean endpoint.

## The stopping rule

Consider the source's Theorem 3.1 with the same integral set, coordinate weights and exception alternatives. Suppose a block of integer coordinates has every coordinate bounded by $C X^L$, and each fixed value of the block occurs in $O_\epsilon(X^\epsilon)$ points of the set. Define $E_h=\max_{h\le s\le r}\delta_s$, as in that theorem. Its bound improves to
$$
 |S|\ll_\epsilon X^{\epsilon+\sum_{h=1}^r\min(E_h,L)} .
$$
If either of two coordinate blocks individually enjoys the stated fibre property, we may use the smaller of their two weights. [Source, §3, “Good cumulative products and the counting tree”](https://github.com/openai/math/blob/main/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

Put $E'_h=\min(L,E_h)$, $E'_{r+1}=0$. Use $a_i=E'_{h_i}-E'_{h_i+1}$ in the source's full-path construction and deletion bound. These nonnegative exponents give precisely the same lower and upper sizes $a_i+\gamma\le\zeta t_i\le a_i+2\gamma$ for the corresponding prime blocks. The construction of full paths to test minors uses kernels of all polynomials vanishing on congruence classes. It makes sense without any assumed dimension drop at those preliminary passing stages. The source proves the dimension drop only later in the tree of regular points. The uniform patch degrees, heights and deletion result continue to apply unchanged to all full paths.

Follow that tree while $E_{h_i}<L$. At each such stage the cumulative exponent and all required good-prime estimates are the original ones, so the determinant cuts and drop in scheduled dimension proceed. At the first stage with $E_{h_i}\ge L$, perform its ordinary residue branching, including the trivial ambient upper bound on reductions at the small fraction of bad primes, then stop in each resulting simultaneous residue class. All its points are congruent in every integral coordinate at all primes used so far. The entire product of those distinct primes is at least $X^{E'_{h_i}+i\gamma}>2CX^L$ for sufficiently large $X$, so the small block is fixed on the whole class. Good reduction at these primes is unnecessary for this last inference. Each leaf now costs $O_\epsilon(X^\epsilon)$. If no threshold reaches $L$, the tree is the source's original one. Its branch accounting and prefix accounting telescope with $E'$ instead of $E$. In fact subsequent increments are zero once $L$ is reached. The small block margins and exceptional costs are absorbed into the prescribed outer epsilon as in the original proof.

## Fibres in the octic application

For a fixed ideal-class representative $J$, the left block is an algebraic integer $\alpha$ with $(\alpha)=J\mathfrak a$, where $N\mathfrak a=q$ and $\mathfrak a^k\mid(c-\vartheta)$. For two inputs giving the same block, $q^k\mid(c-c')$ since all odd primes dividing the primitive norm split and occur at a single unramified place in each input. When $q^k>X$, this leaves one input in a shell $(X,2X]$. Select one representation per input. The box exponent $U$ of the integral left block therefore supplies a cap without further arithmetic.

For clarity, the right block also supplies such a cap $V$ in this field, though the numerical improvement below needs only the left cap. With $\alpha^k\beta=\mu(c-\vartheta)$ and a nonidentity $\sigma\in\operatorname{Gal}(K/\mathbb Q)$, fix $\beta$ and put $D=\beta^{k-1}\sigma\beta\ne0$. Then
$$
 (\beta\alpha)^k-D(\sigma\alpha)^k
 =\mu\beta^{k-1}(\sigma\vartheta-\vartheta)\ne0.
$$
In the splitting field $K(\sqrt[k]D,\zeta_k)$, of bounded degree for fixed $k$, all the factors $\beta\alpha-\zeta_k^j\sqrt[k]D\,\sigma\alpha$ are algebraic integers with polynomially bounded archimedean heights. The product is fixed and its absolute norm is a nonzero integer of polynomial size, so there are $X^{o(1)}$ choices for each factor ideal, uniformly in the splitting field. In bounded degree a non-torsion unit has logarithmic height bounded below uniformly by Northcott. A packing argument in logarithmic embeddings therefore gives only polylogarithmically many generators of a given ideal in polynomial height, since the ratios of two candidate generators have logarithmic height $O(\log X)$. Summing the $k$ factors gives $k\beta\alpha$, thereby determining the left block. This proves the $X^{o(1)}$ fibre bound also for a fixed integral right block. The check uses integer coordinates before taking residue classes, irrespective of how those blocks are expressed in conjugate coordinates for the Hilbert estimates.

## Fourth-power law

Use $k=4,d=8$ in the generic §7 selected-pair estimate
$$
 \delta_j^j=(UV)^j/[(4U+V)^{j-1}\min(U,V)],\quad
 \delta_9^9=(UV)^8/(4U+V)^7.
$$
Here $2\le j\le8$. For curves, take $\delta_1=U$: a nonconstant left coordinate supplies independent powers, while a constant left block gives a single input. On the 1,200 intervals of width $0.001$ partitioning $0.8\le\log_X q\le2$, use $U=\eta_+/8,\ V=1-\eta_-/2$. The left-capped running sum is at most $0.92850877$, attained in the interval starting at $1.130$. The polynomial size bound covers larger fixed multiples of $X^2$ by adjusting the endpoint constants. Run `python3 -B abc_octic_fourth_stopping_check.py` with `abc_octic_square_cubic_surface_check.py` alongside. The certificate uses upper-rounded rational roots. This includes all composite fourth divisors $q\ge X^{0.8}$ and gives $O(X^{0.929})$ exceptional inputs on each shell.

For $F=h$ or $F=fgh$ put $K_F=\prod_p p^{(v_p(|F|)-3)_+}$ and $L_3=\log K_F$, with $f=c^2-2,\ g=c^4-8c^2+8$. For $F=fgh$ the odd roots of the three factors are disjoint modulo every prime. At $Q=X^{0.8}$, $p^4\mid f$ is impossible for $p>Q$ for large $X$. If $p^4\mid g$, the residual $g/p^4$ has at most $O(X^{0.8})$ possible positive values. For each of these $k'=da^2$ with $d$ squarefree, the norm-8 Pell equation $(c^2-4)^2-d(ap^2)^2=8$ gives $O(1)$ possibilities in this shell, uniformly by the norm-8 ideal count and the uniform gap of totally positive quadratic units. This is the quartic argument in the earlier mean note at the smaller cutoff.

In the divisor inversion of that note take this $Q$. For every fixed progression the count error from supports $\operatorname{rad}(n)\le Q$ is $O_{M,\epsilon}(X^{0.8+\epsilon})$. When the support exceeds $Q$, either it has a large prime above $Q$, covered by the new $O(X^{0.929})$ estimate, or it has a squarefree divisor in $[X^{1/4},Q]$, costing $O(X^{1/4+\epsilon}+X^{0.8+\epsilon})$ by congruence counting. The absolute Möbius weights for each exceptional input sum to $X^{o(1)}$. The infinite product law has omitted support tail $O_{M,\epsilon}(Q^{-3+\epsilon})$ and the upper truncation at $H\asymp X^{\deg F}$ has cost $O_M(H^{-1/2})$. Thus the earlier independent local law on $t=(c-1)/2$ in any fixed progression now holds in total variation with error $O_M(X^{-0.07})$. All fixed positive integral log moments have the same exponent by absorbing logarithmic truncation costs into the strict margin between $0.929$ and $0.930$. The law and all its local factors are as in the earlier mean note. This only describes the contribution from valuations beyond three.
