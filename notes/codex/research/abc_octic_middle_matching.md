# The central large squares form a matching up to a power-saving error

Work note, 3 December 2026. Sample odd $X<c\le2X$ and form the bipartite graph whose other vertices are primes $p\ge a X^{631/400}$, for any fixed $a>0$. Join $c$ to $p$ when $p^2\mid h(c)$. From this graph one can remove $O_a(X^{0.9999})$ edges and obtain a matching. Thus counting distinct input seeds, distinct primes, or incidences in **any subrange** above this threshold gives the same answer up to this error. No estimate here forces the matching to have $o(X)$ edges.

If an input has at least two incident primes, their product is a square base at least $a^2 X^{631/200}$. The [upper square-base proof](abc_octic_square_cubic_surface.md) gives $O_a(X^{0.9999})$ such inputs. Each contributes only boundedly many edges since $|h(c)|\ll X^8$ and every incident prime appears at least twice. For a prime with two or more incident inputs, its degree is at most twice the number of unordered pairs of incident inputs. The [collision theorem](abc_octic_collision_literature.md) bounds all such pairs with the prime specified by $X^{4-2(631/400)+o(1)}=X^{169/200+o(1)}$. Fixed multiplicative constants are harmless since its quartic-value bound depends on $p^{-2}$; alternatively decrease the exponent slightly while retaining a saving larger than $0.0001$. Remove every edge touching a vertex of degree greater than one. This proves the assertion. The two constituent results have different proofs, one using the composite square base and the other the degree-four field of a ratio of octic roots.

## A concrete middle-range target

For $P\asymp X^2$ it now suffices, up to $o(X)$, to count primes $P<p\le2P$ for which a root lifted modulo $p^2$ lies in the input interval. The result above controls multiple occurrences but does not estimate this first occurrence. Here is one explicit sufficient analytic test. Put
$$
 A_m(P)=\sum_{P<p\le2P}\ \sum_{0\le r<p^2,\ h(r)=0\bmod p^2}
                      \exp(2\pi i m r/p^2).
$$
For $H=\lfloor P/X\rfloor$ and such a dyadic $P$, the Fejér kernel of order $H$ is $\gg H$ at $r/p^2$ whenever $0<r\le2X$: indeed $Hr/p^2=O(1/P)$. Its finite Fourier expansion and nonnegativity give an upper bound for the number of incidences (even and odd inputs allowed here) of
$$
 \ll H^{-1}\left(A_0(P)+2\left|\sum_{1\le m<H}
                  (1-m/H)\operatorname{Re} A_m(P)\right|\right).
$$
The diagonal term contributes $O(X/\log P)$, since each prime has at most eight roots. Thus an $o(P)$ bound for the signed weighted frequency sum would control this **one** central dyadic band. To cover logarithmically many bands one needs summable savings, or a suitably averaged argument and a choice of $H$ that also makes the diagonal summable. This is a sufficient target on quadratic prime-power moduli; no such cancellation is established here.
