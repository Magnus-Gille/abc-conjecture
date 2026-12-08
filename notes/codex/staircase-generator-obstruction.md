# Arbitrary generator changes in the near-equality model

The [largest-prime argument](exponent-distribution-and-the-largest-prime.md) uses the cost \(\sum_j\log(C\max(1,h_{\rm W}(\gamma_j)))\) for rational multiplicative generators \(\gamma_j\), with fixed \(C\ge2\) and logarithmic Weil height \(h_{\rm W}\). In the model near the constant \(9/32\), there are synthetic exponent data for which **every** representation of each opposite ratio costs at least \((1-o(1))L\), including representations using extra primes, shared supports, arbitrary signs or a growing number of generators. A representation here means an exact product of integer powers up to sign. The result concerns the input to the logarithmic bound. No additive relation among the three synthetic integers is asserted.

Use the three disjoint prime staircases of the linked construction. The top primes have their prescribed exponents of size \(e^L/\log p\). On the remaining staircase rows independently replace each nominal integer exponent \(E\) by a uniformly chosen integer in \([E,2E]\). This changes each log exponent by at most \(\log 2\), preserving the asymptotic heights, budget, and threshold inequalities. Write \(w=\log(C\log(P_0/2))\), so \(w\sim\log\log L\) and \(k=L/w\). On either of two labels the nominal log exponents are \(L-4w-2jw+O(1)\); interleave the two labels and ignore the deterministic top rows. On the resulting opposite pair, the \(j\)-th coordinate has at least \(\exp(L-jw-O(w))\) equiprobable values over a fixed sign, and the coordinates are independent. There are \(k+O(1)\) such coordinates. Only indices bounded away from the last by a fixed fraction of \(k\) will be used.

Fix \(0<\delta<1\) and suppose some representation costs at most \((1-\delta)L\). Record each generator by the column of its integer valuations on the full set of these rows. Columns zero there can be dropped. If its height is \(H\), the column has 1-norm at most \(2H/\log(P_0/2)\), by applying the height formula to the reduced numerator and denominator. Every nonzero column therefore costs at least \(w-O(1)\). Call a column short when \(H\le k^{1/3}\). If \(s\) columns are short and \(b\) are long, then \(s\le(1-\delta+o(1))k\) and \(b=O(L/\log k)=o(k)\).

There are \(\exp(o(kL))\) possible ordered short matrices. Each column is specified by \(O(k^{1/3})\) signed row indices, and \(s=O(k)\). For the long columns round \(\log H\) upwards to the next integer \(u_j\). Choosing their bounds and both column counts costs a further \(\exp(o(kL))\). Their sum satisfies
\[
 \sum_{j=1}^{b}u_j\le (1-\delta)L-s(w-O(1))+O(b).
\]
Take the first \(m=s+\lfloor\delta k/4\rfloor\) random rows. Fix the short matrix on them. Write \(t\le s\) for its rank and use any \(t\) independent columns. Among the resulting row minors choose a \(t\)-by-\(t\) pivot matrix \(B\) of maximum absolute determinant. With these rows first and other rows \(D\), elimination modulo the short column span sends a column \(v\) to \(\pi(v)=v_{\rm rest}-DB^{-1}v_{\rm piv}\). At \(t=0\) use the identity and determinant one.

By Cramer's rule every entry of \(DB^{-1}\) has absolute value at most one, giving \(\|\pi(v)\|_\infty\le\|v\|_1\). For an integer \(v\) its image modulo the integer lattice takes at most \(|\det B|\) values, since the fractional part factors through \(B^{-1}\mathbb Z^t/\mathbb Z^t\). Hadamard's inequality and the original column-height budget give \(\log|\det B|\le O(L)\). For a long column with bound \(u_j\), its projection therefore has at most
\[
 |\det B|\,(C_1e^{u_j})^{m-t}
\]
possible values. Summing logarithms over the \(b=o(k)\) long columns gives total log count at most \((m-t)\sum_j u_j+o(kL)\).

Condition on the random exponents in the pivot rows. For each fixed list of long projections, the remaining random exponents must lie in one affine subspace of dimension at most \(b\), since the short columns have been eliminated. A projection onto at most \(b\) of its coordinates is injective on this subspace. There are at most \(\exp(b(L+O(1)))\) integer possibilities on those selected coordinates. The \(m-t\) random coordinates retain their independent widths of at least \(\exp(L-mw-O(w))\). The probability bound after all the choices is thus
\[
 \exp\!\left(-(m-t)\bigl(L-mw-\sum_j u_j-O(w)\bigr)+o(kL)\right).
\]
Here \(m-t\ge\delta k/4-O(1)\), and the parenthesis is at least \((3\delta/4-o(1))L\). The probability of any such representation tends to zero. This estimate is uniform in the pivot values, and the union over the three pairs still tends to zero. Taking fixed \(\delta\) through a sequence tending to zero gives the claimed data by diagonal selection. The elementary threshold representation in the original construction costs at most \(L+o(L)\), so the leading cost is attained in this model.
