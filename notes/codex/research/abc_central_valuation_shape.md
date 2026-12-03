# The residual cube when a central square has no large simple prime

3 December 2026. Put $h(c)=c^8-32c^6+160c^4-256c^2+128$ on odd $X<c\le2X$, and let $p\asymp X^2$ be a prime divisor. Define the entire small-prime part $A=\prod_{q\le4X}q^{v_q(h(c))}$, its squarefree representative $S=\operatorname{sf}(A)$ and $L=\log_X A$. A large simple prime means a prime $q>4X$ with $v_q(h(c))=1$. The conditions in this note apply to a possible *isolated* central square and do not require a second central hit.

## Necessary conditions for the no-witness subfamily

Assume the project's square-core bound $\operatorname{sf}(h(c))\ge X^{1.69}$, the central cube-divisor exclusion and the lower cube-divisor band exclusion on their respective complements of $o(X)$ seeds. These are geometric inputs from the cited research notes. Suppose $p^2\mid h(c)$ and $S<X^{1.69}$. If there is no large simple prime, then necessarily
$$
          h(c)=p^2 q^3 A,\qquad q>4X,\quad q\ne p\text{ prime}.
$$
Indeed the central cube exclusion makes $v_p(h)=2$. If every large valuation were even, the full squarefree representative would be $S$. Thus a different large prime must have odd valuation at least three. Since $h(c)/p^2\asymp X^4$, such a prime has valuation exactly three and a second prime of valuation at least two above $4X$ is impossible for large $X$. All leftover factors are exactly $A$. Since $q\nmid A$, the full squarefree representative is $qS$. [Square-core lower bound](abc_octic_square_cubic_surface.md) · [Central cube exclusion and lower cube band](abc_octic_cube_ranges.md)

The lower cube-divisor band rules out $q\le X^{1.02}$ here, outside $O(X^{0.9992})$ inputs. Conversely $qS\ge X^{1.69}$ and $S\le A\ll X^4/q^3$ give $q\ll X^{1.155}$. Thus the remaining exponents satisfy
$$
  1.02\le \log_X q\le1.155+O(1/\log X),\qquad
  0.535-O(1/\log X)\le L\le0.94+O(1/\log X).
$$
Writing $A=t^2 S$ further gives $t\ll X^{1.155}/q$. This restricts the square part of the small factor most near the upper endpoint. In particular with any fixed positive margin, a central square with $L<0.535$ or with $0.94<L<1.69$ must have a large simple prime outside the geometric exceptions. The stronger pointwise trigger is $S<X^{1.69}$, which can hold even if $A\ge X^{1.69}$. If $S$ exceeds the cutoff, a configuration with no odd large valuation remains possible.

In a putative positive-density residual family, $A=h(c)/(p^2q^3)$ is a selected divisor of the central cofactor in the compact exponent interval $[0.535-o(1),0.94+o(1)]\subset(0,1)$ for large $X$. Its log exponent is $4-3\log_X q+O(1/\log X)$. The project's Ford–Qian consequence therefore prohibits concentration of these $q$ exponents on any compact set of finite Hausdorff $E$-measure, $E=1-(1+\log\log2)/\log2$. A still-open interval of possible exponents remains. The [uncut Hilbert coefficient calculation](abc_central_ambient_hilbert_limit.md) explains why simply splitting $p^2,q^3,A$ into three field blocks does not supply the desired count on most of it. [Divisor-window result and original references](abc_central_cofactor_divisor_windows.md)

All these implications leave open central squares with another large simple prime. The existing all-core result gives many large witnesses on the *whole* shell and allows one of them to occur at a central hit.

## Complete small-prime diagnostic at all 41,061 first pairs

For every archived pair we computed $A,S$ exactly using a squarefree product of every split prime through $4X$. Repeated gcd divisions extract pairs of successive valuation layers. Their products reconstruct $A$, and the primes present in just the first of each pair of layers give $S$. The two products also agreed with full factor data in all 7,113 first-pair incidences on the complete $2^{18}$ shell and all 41 incidences in the independently factored $2^{20}$ stripes.

| $\log_2 X$ | First pairs | $L<.535$ | $.535\le L\le.94$ | $.94<L<1.69$ | $L\ge1.69$ | $S<X^{1.69}$ | Pass three exact comparisons below |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 14 | 592 | 252 | 118 | 130 | 92 | 501 | 90 |
| 15 | 1007 | 452 | 188 | 248 | 119 | 891 | 190 |
| 16 | 1973 | 826 | 403 | 494 | 250 | 1727 | 312 |
| 17 | 3866 | 1653 | 738 | 953 | 522 | 3353 | 594 |
| 18 | 7113 | 2976 | 1415 | 1767 | 955 | 6174 | 1207 |
| 19 | 13386 | 5489 | 2717 | 3376 | 1804 | 11610 | 2245 |
| 20 | 13124 | 5311 | 2693 | 3304 | 1816 | 11333 | 2762 |
| all | 41061 | 16959 | 8272 | 10272 | 5558 | 35589 | 7400 |

For the comparison set $q_*^3=h(c)/(p^2 A)$ as a positive real number, even at false pairs. On the 35,589 rows with $S<X^{1.69}$, exactly 22,968 have $q_*>4X$. In the recorded range $4X>X^{1.02}$, so these rows also pass the cube cutoff. Of those, 7,400 satisfy $q_*S\ge X^{1.69}$. The checker performs all three comparisons using integer powers, never testing whether $q_*$ is a prime or an integer. It preserves the exact seed and prime height in each row, so a scaled exponent comparison near a bin boundary need not give the same answer. These finite counts quantify how much this structural alternative filters first pairs, conditionally on the absence of a *different* large simple prime and on the stated geometric cutoffs. The recorded first pairs themselves all have $v_p(h)=1$.

We independently factored $h(c)$ after stripping the already proved central primes at all **40,160 distinct seeds**, proved every factor with FLINT, and reconstructed each integer. Of the 41,061 incidences, **41,058** have a different large prime of exact valuation one. The other three have no different prime above $4X$ at all. The exceptions are $(c,p)=(804037,653023546177),(991947,774302392319),(1208717,2118613141889)$. No row has a *different* large prime of valuation at least two. This gives concrete controls showing both possibilities for the remaining large support of an actual first-power incidence. None of these pairs is a true central square.

The [shared factor certificate](abc_central_factor_candidates.rows.gz) has uncompressed SHA-256 `76e1c05d23311d877e0b61f66f66220d7a6063ed7a0d252d1ea52e1d54cef720`. The independently computed row products, primality checks and cofactor counts agree with the canonical ledger. Run `python3 -B abc_central_valuation_shape.py` from this directory. With Python-FLINT, `--check-ledger abc_central_factor_candidates.rows.gz` re-proves the archive, and `--factor` recomputes all complete factorizations after stripping the central primes. [Exact integer diagnostic](abc_central_valuation_shape.py) · [Coverage of the input ledgers](abc_central_trace_fingerprint.md)
