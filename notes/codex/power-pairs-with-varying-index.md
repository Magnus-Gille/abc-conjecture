# Cyclotomic constraints on the radical of a power pair

Let \(x>y\ge1\) be coprime integers, \(n\ge1\), \(h=n\log x\), \(L=\log h\), and \(V=\log R\) for \(R=\operatorname{rad}(xy(x^n\pm y^n))\). All statements below are for sufficiently large \(h\). Write \(m=n\) for minus and \(m=\operatorname{oddpart}(n)\) for plus. Define
\[
\mathcal D_- =\{d:d\mid n\},\qquad \mathcal D_+=\{2^{v_2(n)+1}d':d'\mid m\},\qquad D=\tau(m).
\]
For either sign put \(w_d=\log d+\log\log x\) for \(d\in\mathcal D_\pm\). Define the total weight
\[
W_\pm=2L+\sum_{d\in\mathcal D_\pm} w_d=(2+D)L-\tfrac D2\log m + \mathbf 1_+D\log2.
\]
The last identity follows from \(\prod_{d'\mid m}d'=m^{D/2}\) and \(h=n\log x\). Uniformly in both signs and the three integer parameters,
\[
V\ge W_\pm-C(D+2)\sqrt{V\log(3V)}
\]
for an absolute effective \(C\). In particular, for an absolute effective \(c>0\),
\[
V\ge c\min\{D\log h,(\log h)^2/\log\log h\}.
\]
Under any fixed \(V\le K L\), as \(h\to\infty\) one has the sharper conclusions
\[
D\le2K-4+o_K(1),\qquad
V\ge W_\pm+\left(\frac{1}{7e^2}-o_K(1)\right)\frac{W_\pm}{\log L}.
\]
The \(D\log2\) term for plus is bounded under this hypothesis, so the sharper conclusion also holds with it dropped. Formulas using the opposite sign convention for the positive abc coordinates yield the same height and radical.

## Uniform local depth estimate

The three nonzero integers \(x^n,y^n,x^n\pm y^n\) form a pairwise coprime positive abc triple after reordering. The logarithmic height of this triple is \(h+O(1)\). In particular \(\log(3h)=O(V)\) by Stewart–Yu. Let \(t\) be one of the three coordinates. Applying a signed ratio \(\xi\) of the other two coordinates as in the usual S-unit equation gives the depth \(-\log|1-\xi|_p=v_p(t)\log p\) at any \(p\mid t\) and the archimedean depth \(\log(c/t)\) when \(t<c\), with \(c\) the largest output coordinate. A torsion ratio corresponds to the bounded primitive triple \((1,1,2)\).

Pastén's Theorem 2.5 implies \(\prod_{p\mid R}v_p(abc)\ll R^3\). Put \(B=\exp(\sqrt{V\log(3V)})\) and use the primes appearing in \(\xi\) with exponent exceeding \(B\) as individual generators, of which there are \(O(V/\log B)\). Group the other prime powers into one generator of height at most \(BV\), discarding it if trivial. The generators are independent modulo signs by disjoint prime supports. The sum of the logarithms of the remaining generator heights is \(O(V\log(3V)/\log B)\), as each generator height is at most \(V\). Thus Theorem 2.1 gives uniformly
\[
\log(c/t)\le e^{E_0},\qquad v_p(t)\log p\le p e^{E_0},\qquad E_0=C_0\sqrt{V\log(3V)},
\]
with an absolute effective \(C_0\). Polynomial factors in \(V\) are absorbed, since \(p\le R\) and \(\log(3h)=O(V)\). Also we may always use the same theorem without grouping, which gives the local bound
\[
v_p(t)\log p\ll p\log(3ph)\prod_{q\mid\mathrm{other\ two\ coordinates}} (C_1\log q).
\]
We take \(C_1\log q\ge1\) for all primes.

## Selecting distinct rational primes

The two base coordinates \(x^n,y^n\) have logarithms \(h\) and \(h-O(e^{E_0})\). A base whose weight \(L\) exceeds a suitable fixed multiple of \(E_0\) therefore has a prime of logarithm at least \(L-E\), where \(E=C_2\sqrt{V\log(3V)}\) with sufficiently large fixed \(C_2\). Indeed choose one with maximal depth and divide the total depth by at most \(O(V)\) primes. The bases' primes are distinct and disjoint from all cyclotomic factors.

For \(d\ge2\), every primitive \(d\)-th root \(\zeta\) satisfies \(|1-(y/x)\zeta|\ge|1-\zeta|/2\), by the triangle inequality and \(1-y/x\le|1-(y/x)\zeta|\). Therefore \(|\Phi_d(x,y)|\ge(x/2)^{\varphi(d)}\Phi_d(1)\ge(x/2)^{\varphi(d)}\). When any useful weight is present and \(E_0\ll L\), the archimedean estimate excludes \(y=1\), hence \(x\ge3\). If \(E_0\) is large in comparison with \(L\), taking \(C_2\) large makes all weights negligible for the asserted inequality. For \(x\ge3\), this cyclotomic factor has logarithm \(\gg \varphi(d)\log x\gg e^{w_d}/L\), since \(d\le2n\ll h\) and \(\varphi(d)\ge d/(1+\omega(d))\). The latter bound follows by ordering the prime divisors \(p_j\ge j+1\) and telescoping the resulting product lower bound.

For an odd \(q\mid\Phi_d(x,y)\), if \(d\) is larger than the multiplicative order \(r\) of \(x/y\bmod q\), LTE implies \(d=rq^j\) for some \(j\ge1\), and \(v_q(\Phi_d(x,y))=1\). Indeed, for multiples \(s\) of \(r\), \(v_q(x^s-y^s)=v_q(x^r-y^r)+v_q(s/r)\), and taking differences over divisors leaves the initial order and these successive prime-power multiples. Thus the total nonprimitive odd logarithmic mass is at most \(\log d=O(L)\). The prime 2 contributes at most \(2e^{E_0}\) by the local bound at the full coordinate. For the minus factor \(d=1\), use
\[
\log(x-y)\ge\log x-\log n-\log\big(x^n/(x^n-y^n)\big)\ge\log x-O(L+e^{E_0});
\]
all its odd prime divisors have order 1, and 2 can again be ignored. Any relevant \(d\) with \(w_d>E\) therefore supplies an odd prime of exact order \(d\) whose depth in the whole output coordinate is at least \(e^{w_d}/(LV)^{O(1)}\). Choose one of maximal depth in the factor. By the grouped local estimate its logarithm is at least \(w_d-E\), after fixing \(C_2\) large enough. Primes obtained from distinct indexed factors are distinct by their orders.

Adding the nonnegative lower bounds \((L-E)_+\) for the base primes and \((w_d-E)_+\) for the cyclotomic primes gives \(V\ge W_\pm-(D+2)E\). This includes cases with no useful weights. Because \(m\le n\ll h\), \(W_\pm\ge(2+D/2)L-O(D)\). If \(V\ge c_0L^2/\log L\), the global minimum bound follows. Otherwise, choose \(c_0\) small enough to ensure \(E\le L/4\), giving \(V\gg DL\). If \(V\le K L\), then \(E=O_K(\sqrt{L\log L})=o(L)\), and the same inequality first gives \(D\le2K-4+o_K(1)\).

## The second-order saving under polynomial radical size

Continue with \(V\le K L\), let \(U=L/\log L\) and \(\lambda=1/(7e^2)\). Because \(W_\pm=O_K(L)\), the desired lower bound is immediate if \(V>W_\pm+A_K U\) for sufficiently large fixed \(A_K\). In the complementary range, discard weights \(w_d\le2E\), whose sum is \(o_K(U)\). Choose one prime as above for every other weight and for both bases. Denote their product by \(Q\) and \(T=R/Q\). Each chosen prime has depth at least \(e^{w_j}/L^{O_K(1)}\), with \(w_j=L\) for a base. Apply Pastén without grouping at each chosen prime, pricing chosen primes in the other coordinates by powers of \(L\) and residual primes by \(C_1\log q\). For each fixed \(K\), there are boundedly many chosen places and \(\prod_{q\mid T}(C_1\log q)^{O_K(1)}\ll_K T^{1/2}\). Multiplying gives
\[
\exp(W_\pm-o_K(U))\ll_K R L^{O_K(1)}T^{-1/2}.
\]
It follows that \(\log T=O_K(U)\). In particular \(\sum_{q\mid T}\log(C_1\log q)=o_K(U)\) by separating primes below a fixed cutoff from the others and using \(\log(C_1\log q)/\log q\to0\). Thus each chosen prime has \(\log p_j\ge w_j-o_K(U)\) by the ungrouped local bound.

Call a weight strong when \(w_j\ge L/\sqrt{\log L}\). Then \(\log p_j\gg L/\sqrt{\log L}\) and \(\log\log p_j=\log L+O_K(\log\log L)\). The actual rank of its logarithmic form is \(O_K(1+\omega(T))=O_K(\sqrt L+U/\log L)\): cut residual primes at \(\sqrt L\) and use \(\log T=O_K(U)\) above that cutoff. There is room to pad to \(k_j=\lfloor\lambda\log p_j/\log\log p_j\rfloor\), which is \(\gg L/(\log L)^{3/2}\). Use the same auxiliary-prime construction as in Stewart's Lemma 3.1 application to abc, after squaring the signed ratio. The original and modified heights together contribute \(\exp(o_K(U))\), and each auxiliary height is at most \(\log\log p_j+O(1)\). The exponent bounds are \(\log B'\ll L\). The first branch of the local estimate dominates after bounding the residue index below by 1. The contribution from rank and auxiliary heights is \((7e k_j\log\log p_j/\log p_j+o(1))^{k_j}=\exp(-\lambda\log p_j/\log\log p_j+o_K(U))\). Comparing against the known depth gives, for strong weights,
\[
\log p_j\ge w_j+\lambda w_j/\log L-o_K(U).
\]
Weak weights, including those discarded, sum to \(O_K(L/\sqrt{\log L})\), and their missing second-order correction is \(o_K(U)\). Their total discarded first-order weight was already \(o_K(U)\). Sum over chosen primes and use \(V\ge\log Q\) to obtain \(V\ge W_\pm+\lambda W_\pm/\log L-o_K(U)\). Since \(W_\pm\asymp_K L\), this proves the stated uniform refinement. In the same regime, the ungrouped archimedean cutoff implies \(n\log(x/y)\le h^{o(1)}\) by applying Theorem 2.1 at \((x^n\pm y^n)/x^n\), so \(x-y\le x h^{o(1)}/n\).

## Extra base primes

For every prime \(q\mid xy\) the full base coordinate has depth at least \(n\log 2\) at \(q\). The grouped bound therefore gives \(\log q\ge\log n-E\), after the same choice of the absolute constant in \(E\). These primes are disjoint from the cyclotomic factors, and all but at most two are uncharged in \(W_\pm\). Thus one can add \((\omega(xy)-2)_+(\log n-E)_+\) to the right of the global implicit inequality. In the regime \(V\le K L\) and \(n\ge h^\delta\) for fixed \(\delta>0\), this implies \(\omega(xy)=O_{K,\delta}(1)\) and
\[
V\ge W_\pm+(\omega(xy)-2)\log n-o_{K,\delta}(L).
\]
In particular a triple within \(O_K(L/\log L)\) of the original spectral threshold must have both bases pure prime powers in that regime. Also each prime divisor of either base is at least \(n h^{-o(1)}\); if \(x\le n^{2-\eta}\) for fixed \(\eta>0\), coprimality and the size condition imply that both bases are prime for sufficiently large \(h\).

## Sources and a check

- H. Pastén, Theorems 2.1 and 2.5 and the grouping in Sections 4–5, https://arxiv.org/pdf/2312.03566
- C. L. Stewart, Lemma 3.1 and padding in Section 4, https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s11511-013-0105-y.pdf
- C. L. Stewart and K. Yu, Theorem 1, https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf
- At \((x,y,n)=(3,2,6)\), the minus factors at indices \(1,2,3,6\) are \(1,5,19,7\), and the plus factors at indices \(4,12\) are \(13,61\). The five nontrivial displayed primes have orders respectively \(2,3,6,4,12\) for \(3/2\) modulo their primes. The absent order-1 representative is allowed by the small-weight step.
