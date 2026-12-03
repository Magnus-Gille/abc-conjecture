# The octic squareclass rank and Schinzel's strong diversity conjecture

3 December 2026. Consider the fixed double cover \(Y^2=h(c)\), where \(h(c)=c^8-32c^6+160c^4-256c^2+128\). Write \(I_X=\{X<c\le2X:c\text{ odd}\}\), \(N=|I_X|\), and \(r(c)=\operatorname{sf}(|h(c)|)\), the product of the rational primes occurring to odd valuation. The [project's large-square-base estimate](abc_octic_square_cubic_surface.md) gives \(r(c)\ge X^{1.69}\) outside \(o(N)\) on this shell, by dividing \(|h(c)|\asymp X^8\) by its largest square divisor. This estimate is a handwritten project input; it has a [separate internal audit](abc_octic_upper_surface_peer_review.md). The argument below needs only such a lower bound in probability at an exponent \(\beta>1\). The arithmetic-geometry conclusion is for this specified cover, conditional on correctness of that input. Neither this note nor the external papers cited below establishes a count of the isolated central prime squares.

## A direct check of linear rank

For \(q\le4X\) let \(\nu(q)\) be the number of roots of \(h\bmod q\). Away from 2 this is 8 at \(q\equiv\pm1\pmod {32}\) and zero otherwise. Parity-restricted input classes modulo an odd \(q\) have count \(N\nu(q)/q+O(\nu(q))\). It follows from the fixed-progression prime number theorem and partial summation that
\[
 \frac1N\sum_{c\in I_X}\sum_{q\le4X,\ q\mid h(c)}
       \frac{\log q}{\log X}=1+o(1).
\]
Here the sum of floor errors before dividing by \(N\log X\) is \(O(\sum_{q\le4X}\log q)=O(X)\); the prime 2 is absent on odd inputs. Unless \(r(c)<X^\beta\), every input with all its odd-valuation primes at most \(4X\) spends at least \(\beta\) of this log mass. Hence at most \((1/\beta+o(1))N\) inputs have no odd-valuation prime above \(4X\).

A prime \(q>4X\) can divide at most four different values in the shell. Its eight residue roots are four sign pairs; equal residues would force equal inputs, and opposite residues from two positive inputs in the specified interval would have positive sum at most \(4X<q\). In the binary matrix of the parities of \(v_q(h(c))\), with rows an arbitrary subset \(A\subseteq I_X\) and columns \(q>4X\), each column has support at most four. A basis of the columns meets all nonzero rows, since every column is a linear combination of this basis. Consequently
\[
 \dim_{\mathbf F_2}\langle[h(c)]:c\in A\rangle
          \ge (|A|-(1/\beta+o(1))N)/4.                         \tag{1}
\]
This uses only that the field extensions are quadratic; the squareclass of the cofactor after removing any central square is identical. The estimate can be vacuous for a sparse subset \(A\).

## A stronger constant by centering a small-prime sum

Let \(z\) be a subsequential limit of the proportion of all seeds having no odd-valuation prime above \(4X\). For fixed \(0<\lambda\le1/2\) take the weight \(w(u)=\min(u,\lambda)\), and set
\[
 U(c)=\sum_{q\le X^{1/2},\ q\mid h(c)}
                  w\big(\log(q)/\log(X)\big).
\]
The expectation of \(U\) is \(m+o(1)\) and its variance is \(v+o(1)\), where
\[
 m=\int_0^{1/2}w(u)\,du/u=\lambda(1+\log(1/(2\lambda))),\quad
 v=\int_0^{1/2}w(u)^2\,du/u=\lambda^2(1/2+\log(1/(2\lambda))).
\]
To check this, use root counts for each prime and each product of two distinct primes. The sum of pairwise counting errors after division by \(N\) is \(O(\pi(\sqrt X)^2/N)=o(1)\). The diagonal sum gives \(v\) by partial summation. The subtracted diagonal product terms tend to zero since \(\sum_q q^{-2}<\infty\) and each fixed-prime weight tends to zero. The total small-prime log sum already estimated includes \(U\) pointwise since \(0\le w(u)\le u\).

Write \(Z\) for the indicator of a seed with no large odd-valuation prime. The expectation of the remaining nonnegative mass is \(1-m+o(1)\). Centered Cauchy–Schwarz for \((Z,U)\) gives
\[
       \beta z\le 1-(1-z)m+\sqrt{z(1-z)v}.                     \tag{2}
\]
This adapts the small-prime second-moment split used for *fully smooth* polynomial values in [Mine, Proposition 2.1](https://arxiv.org/html/2410.09558v2#S2); the covariance, capped weights and odd-valuation rank application here are separate.

If \(z\ge1/3\), substitute \(\lambda=\tfrac12\exp(1/2-z/(1-z))\) into (2) to obtain
\[
  \beta z\le 1-\frac{1-z}{4}\exp\big(1/2-z/(1-z)\big).         \tag{3}
\]
For \(\beta=1.69\), the upper root is \(z_*=0.562137001218389\ldots\). The difference of the left side and right side is strictly increasing for \(z\ge1/3\): the absolute value of the exponential correction's derivative is at most \(5/8\) there, as follows by putting \(t=z/(1-z)\) in \((2+t)e^{1/2-t}/4\). Smaller \(z\) already satisfies the desired bound. Thus (1) holds with \(1/\beta\) replaced by \(z_*\): at least \(43.7862\%\) of the shell have a prime above \(4X\) in the squareclass and the squareclass rank on the full shell is at least \((0.1094657-o(1))N\).

By elementary Kummer theory the degree over \(\mathbf Q\) of the field obtained by adjoining all square roots of these values is \(2^{\mathrm{rank}}\). The dyadic shell of odd inputs can be selected inside all integers \(1,\ldots,T\) by taking \(X=T/2\). Thus the compositum on the first \(T\) integer fibers has degree at least \(\exp(cT)\) for some absolute \(c>0\), for all sufficiently large \(T\).

## Where this lies in the literature

* Dvornicich and Zannier's 1994 Theorem 2(a) gives the general compositum-degree lower bound \(\exp(cT/\log T)\). Part (b) gives \(\exp(cT)\) when the discriminant of the function-field splitting extension has an irreducible factor of degree two or three. Their argument already uses new ramified primes to distinguish specializations. The cover here has eight simple finite branch points forming one orbit of degree eight, and two unramified points over infinity. Its geometric Galois group is cyclic of order two. The 1995 nonabelian results do not apply. [1994 original, pp. 423–424 and 427](https://www.numdam.org/item/ASNSP_1994_4_21_3_421_0.pdf#page=4) · [1995 follow-up](https://doi.org/10.4064/aa-72-3-201-210) · [Bilu–Luca's comparison of the cases](https://arxiv.org/html/1607.00904#S1)
* Bilu and Luca distinguish weak diversity, at least a positive proportion of pairwise different fields, from Schinzel's strong diversity, \(\exp(cT)\) degree for the compositum when the cover has an irrational finite branch value or is geometrically nonabelian. Their geometrically abelian theorem for entirely rational finite branch values proves weak diversity in the case excluded from the strong conjecture. Their distinct-field bound in general is \(T/(\log T)^{1-\eta}\), not linear rank in the squareclass group. [Bilu–Luca, conjecture 1.4 and theorem 1.5](https://arxiv.org/html/1606.09164v3#S1) · [General distinct-field theorem](https://arxiv.org/abs/1607.00904)
* Hasson and Obus give the closest conditional criterion. Under the abc conjecture they produce \(\gg T\) primes \(p\ge T\) dividing some value of an irreducible polynomial to **exact valuation one**, then deduce strong diversity whenever a finite branch point is irrational. This includes this octic *conditionally*. Their Lemma 2.1 explicitly invokes a large-square tail for the general higher-degree case. Here any odd valuation works, and no bound is needed for the number of large primes that occur with even valuation on other seeds. The special lower bound for \(r(c)\) supports a narrower argument. [Hasson–Obus, Lemma 2.1 and Theorem 2.2](https://arxiv.org/html/1706.05782#S2)
* The factorization \(h(c)=g(c^2)\) over \(\mathbf Q\) puts degree-four branch points on the quotient parameter \(u=c^2\). The 2026 squarefree quartic theorem gives a tail for general \(u\le X^2\); the integer inputs used here are just the \(X\) square parameters among them. Even after applying a general quartic strong-diversity result to that cover, its conclusion on all inputs does not imply exponential rank on this square subsequence. The original projection to \(c\) retains its degree-eight branch orbit. [OpenAI's quartic theorem and formal scope](https://github.com/openai/math/blob/main/lean/docs/020.md)
* Mine gives estimates for the smoothness of whole polynomial values. Theorem 1.2 and Corollary 1.3 describe primes **of a number field** private to one algebraic integer among \(n+\alpha\), with arbitrary positive valuation. Neither rational-prime uniqueness across its conjugates nor odd valuation is part of the theorem. Mine's university profile lists this work as an arXiv preprint; the version checked is v2, 8 October 2025. Pakovich's August 2025 revision treats the existence of an infinite set of fibers in one fixed field. It does not quantify the rank over growing consecutive sets of inputs. [Mine's statements](https://arxiv.org/html/2410.09558v2#S1.SS2) · [Author's publication record](https://w-rdb.waseda.jp/html/100003876_en.html) · [Pakovich](https://arxiv.org/abs/2412.13384v2)

Kerr and Wongcharoenbhorn's 24 October 2026 preprint improves an average error bound for squarefree polynomial values over a growing coefficient box of fixed degree. Its allowable coefficient height depends on the input length. Such an average allows a fixed octic to be exceptional. [Kerr–Wongcharoenbhorn, October 2026](https://arxiv.org/abs/2610.33628)

The search found no source proving this specific unconditional octic instance directly. That is a literature-search result, not a claim of priority. An independent check of the quoted large-square tail remains the main dependency for the stated numerical proportion. The [single-box cofactor proof](abc_octic_all_power_cores.md) gives qualitative exponential growth using the external affine theorem and elementary Hilbert estimates alone. A central square at an individual seed is fully compatible with a squareclass having a large independent odd-valuation prime.
