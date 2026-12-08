# An integrated largest-prime bound for primitive abc triples

Let \(a+b=c\) be a primitive positive integer triple, \(h=\log c\), \(L=\log h\), \(R=\operatorname{rad}(abc)\), \(Y=\log R\), and \(P=P^+(abc)\). For \(p\mid abc\) write \(e_p=v_p(abc)\), \(b_p=\log e_p\), and \(w_p=\log(C\log p)\), where \(C\) is an absolute constant chosen sufficiently large. Write \(w=\log(C\log P)\) and \(P_x=P^+(x)\), with \(P_1=1\).

Uniformly as \(c\) tends to infinity,
\[
 P\ge \left(\frac9{32}-o(1)\right)
       \frac{(\log\log c)^2}{\log\log\log\log c}.
\]
The argument uses the degree-one approximation bounds in Pastén's 2024 paper and the divisor bound in his Shimura-curve paper. The repository note [largest-prime-of-an-abc-triple.md](largest-prime-of-an-abc-triple.md) already obtains the same order with an unspecified constant. [Pastén, Theorems 2.1 and 2.5 and Corollary 1.5](https://arxiv.org/pdf/2312.03566), [Pastén, Shimura curves and the abc conjecture, §16.4](https://arxiv.org/pdf/1705.09251), [Pastén, 2026 largest-prime result for \(n^2+1\)](https://arxiv.org/pdf/2609.01327).

## Threshold inequalities

For a coordinate \(x\in\{a,b,c\}\), define
\[
 A_x=\max\left(
    \log\log(c/x),\ 
    \max_{p\mid x}\log\frac{e_p(\log p)^2}{p}
          \right).
\]
Here \(\log 0=-\infty\), and an empty maximum is \(-\infty\). Labels of coordinates are counted separately, including in the triple \((1,1,2)\). Let \(E_0=\log(C_0Y)+\log(3+L+\log P)\), with an absolute \(C_0\) sufficiently large. For every \(t\ge0\),
\[
 A_x\le t+E_0+
   \sum_{\substack{q\mid abc,\ q\nmid x\\ b_q>t}} w_q.                 \tag{1}
\]

For \(x=a\) use \(\xi=b/c\), for \(x=b\) use \(\xi=a/c\), and for \(x=c\) use \(\xi=-a/b\). Thus at \(p\mid x\), \(|1-\xi|_p=p^{-e_p}\) with the ordinary rational normalization. Also \(h_{\mathrm{Weil}}(\xi)\le h\). The first two choices give \(-\log|1-\xi|_\infty=\log(c/x)\), while the archimedean term in \(A_c\) is ignored.

Over \(\mathbb{Q}\), write \(\xi\) using the primes \(q\nmid x\) with \(b_q>t\) as individual generators and
\[
 g=\prod_{\substack{q\mid abc,\ q\nmid x\\ b_q\le t}}q^{v_q(\xi)}
\]
as one more generator when \(g\ne1\), including \(-1\) if needed for the torsion. The generator height of \(g\) is at most \(e^tY\), and individual prime generator heights are \(\log q\). The rank is at least one for the nontrivial ratios, and disjoint supports make the displayed nontrivial generators independent modulo torsion. The sole torsion-only possibility is \(x=c\) for \((1,1,2)\), which satisfies (1) for \(C_0\) large. Theorem 2.1 gives the archimedean depth at most
\[
 C_0 e^tY(3+L+\log P)
   \prod_{\substack{q\mid abc,\ q\nmid x\\b_q>t}}(C\log q).
\]
At \(p\mid x\) it gives the same expression times \(p/\log p\), since \(\log\max(e,ph)\le 3+L+\log P\). The prefactor also covers the case \(g=1\). Taking logarithms establishes (1). [Pastén, Theorem 2.1](https://arxiv.org/pdf/2312.03566).

Integrate (1) over \(t\ge u\) for any \(u\ge0\), using nonnegativity of the right-hand sum. This yields
\[
 (A_x-E_0-u)_+^2
   \le 2\sum_{\substack{q\mid abc\\q\nmid x}}w_q(b_q-u)_+.            \tag{2}
\]
It controls any individual local depth, and taking \(u>0\) isolates the remaining higher exponent layers.

If \(x\le\sqrt c\), the archimedean term in \(A_x\) is at least \(L-\log 2\). This includes \(x=1\). For \(x>\sqrt c\), use a prime \(p\mid x\) with \(e_p\log p\ge h/(2\omega(x))\). The corresponding finite term in \(A_x\) is at least
\[
 L-\log P_x-\log(2\omega(x))+\log\log 2.
\]
As \(\omega(x)\le Y/\log 2\), a common \(E=E_0+\log(C_1Y)\) therefore gives \(A_x-E_0\ge L-\log P_x-E\). In particular (2) remains valid with this latter expression on its left.

## Global coefficient

Sum (2) with \(u=0\) over the three coordinates. Pairwise coprimality ensures each prime contributes twice. Thus
\[
 \sum_x (L-\log P_x-E)_+^2
   \le 4\sum_{p\mid abc} w_p b_p
   \le 4w\sum_{p\mid abc}\log e_p.                                \tag{3}
\]
Pastén's divisor theorem gives
\[
 B:=\sum_{p\mid abc}\log(e_p+1)
   \le (8/3+\epsilon)Y+O_\epsilon(1)
\]
for each fixed \(\epsilon>0\). The arXiv PDF of the longer paper labels the result Theorem 16.7. The short paper states the product-of-valuations consequence in Theorem 2.5 and cross-references Theorem 16.8. That consequence alone suffices for (3). In fact \(B-\sum b_p\le\omega(abc)\log 2=o(Y)\) when \(Y\) grows. [Pastén, Shimura curves, §16.4](https://arxiv.org/pdf/1705.09251), [Pastén, Theorem 2.5](https://arxiv.org/pdf/2312.03566).

It suffices to consider \(P\le L^2\). The prime number theorem gives \(Y\le\vartheta(P)\le(1+o(1))P\) if \(P\) grows. For bounded \(P\), (3) and the modular bound already contradict \(L\to\infty\). In the indicated range \(E+\log P=O(\log L)=o(L)\), and \(w\le\log\log L+O(1)\). Equation (3) gives
\[
 (3-o(1))L^2
 \le 4\bigl(\log\log L+O(1)\bigr)(8/3+o(1))P.
\]
The resulting coefficient is \(3/(4\cdot 8/3)=9/32\).

## Consequences of saturation

Suppose a sequence of actual triples satisfies \(P\sim(9/32)L^2/\log\log L\). Equality to leading order in (3) then forces \(Y/P\to1\), \(B/Y\to 8/3\) and \(w/\log\log L\to1\). In particular the primes up to \(P\) that are absent from \(abc\) have total logarithmic mass \(o(P)\).

For \(s\ge0\), let
\[
 F_x(s)=\frac{w}{L}\#\{p\mid x:\log e_p>sL\}.
\]
For every \(x\), (1) and the universal lower bound on \(A_x\) give
\[
 \sum_{y\ne x}F_y(s)\ge (1-s-O(\log L/L))_+.
\]
The integrals of the three left sides sum to \(2w\sum b_p/L^2\to3/2\). Each lower bound has integral \(1/2+o(1)\). Hence each pair count converges in \(L^1([0,\infty))\) to \((1-s)_+\). Inverting these three pair sums shows that each \(F_x\) converges in \(L^1\) to \((1-s)_+/2\). Since the \(F_x\) are nonincreasing and the limit is continuous, convergence is pointwise for \(s>0\) and uniform on compact subintervals of \((0,\infty)\). Thus
\[
 \sum_{p\mid x}\log(e_p+1)\sim \frac{L^2}{4w}
 \quad\hbox{for every coordinate }x.
\]
The same leading equality in the weighted sum of (3) implies
\[
 \sum_{p\mid abc}(w-w_p)b_p=o(wB).
\]
In particular the primes \(p\le\exp((\log P)^\alpha)\) for fixed \(0<\alpha<1\) carry \(o(B)\) of the log-exponent mass, since their weights satisfy \(w_p\le(\alpha+o(1))w\).

## A numerical limit of the argument

The threshold inequalities and modular budget admit asymptotic saturation at the level of exponent data. Here is one construction of such data, without an additive identity.

Take \(h=e^L\), and take all primes up to
\[
 P_0=(9/32+\eta_L)L^2/\log\log L,
\]
where \(\eta_L\to0\) sufficiently slowly to absorb prime number theorem errors and \(O(1/\log\log L)\) relative errors. Let \(w_*=\log(C\log(P_0/2))\). Assign disjoint staircases of primes in \([P_0/2,P_0]\) to each of three labels. There are enough such primes since each staircase uses \(O(L/w_*)\) primes. Give each label a top exponent \(\lfloor h/\log p\rfloor\) and give its remaining staircase primes exponents \(\lfloor\exp(L-4w_*-2jw_*)\rfloor\) for \(j\ge0\) while these exponents are at least 2. Assign every unused prime to one label and give it exponent 1. The synthetic label heights are \((1+o(1))h\). The total log-exponent budget is \(3L^2/(4w_*)(1+o(1))\), with the contribution \(\sum\log(1+1/e_p)\) bounded by \(O(\pi(P_0))=o(L^2/w_*)\). With the stated slack this satisfies \(B\le(8/3)\vartheta(P_0)\). For every pair of labels its weighted survival function is at least \((L-t)_+-O(w_*)\) uniformly for \(t\ge0\). Consequently the threshold profiles are admissible with the \(O(\log L)\) errors used in this argument.

One can also test partitions into several grouped generators. For each group with disjoint prime support, the height of its power product is at least \(e_p\log p\) for any member \(p\). If \(T\) is the largest log exponent inside any group, the total logarithmic generator cost is at least \(T-O(1)\) from that group, plus the costs of every individual prime whose log exponent exceeds \(T\). For the staircases above this is at least \(L-O(w_*)\) on each opposite pair. Taking every prime as an individual generator has the same lower bound. This covers grouping primes by a partition and retaining individual prime generators. Different decompositions of exponent vectors and arithmetic constraints among the three synthetic integers lie outside this model. A residue-index gain bounded by \(p-1\) at a rational local prime changes a log-cost by \(O(\log P)\), which is \(o(L)\) in the relevant range.

## Largest prime in a high valuation layer

The staircase obstruction extends to **arbitrary rational multiplicative generators at arbitrary rank** if the individual exponents are allowed bounded multiplicative perturbations. The details are in [Arbitrary generator changes in the near-equality model](staircase-generator-obstruction.md). It explains why substituting a different set of generators into the same height inequality cannot force a strict improvement on the entire profile model. The construction does not produce integers satisfying the additive equation.

Fix \(0\le\beta<1\), and set \(Q_\beta=\max\{p\mid abc:e_p>h^\beta\}\), with the maximum of an empty set taken as 1. Whenever \(\log P=o(L)\) along a sequence of triples, \(E=o(L)\). At \(t=\beta L\), summing (1) over the three omitted coordinates and using the universal local-depth lower bound gives
\[
 \sum_{\substack{p\mid abc\\e_p>h^\beta}}\log(C\log p)
             \ge \left(\frac32(1-\beta)-o(1)\right)L .
\]
The left side is at most \(\pi(Q_\beta)\log(C\log Q_\beta)\). The prime number theorem and monotonicity then give
\[
 Q_\beta\ge
 \left(\frac32(1-\beta)-o(1)\right)
 \frac{L\log L}{\log\log L}.
\]
Indeed the sum over all primes up to a cutoff of the displayed order has weight asymptotic to the leading constant times \(L\). In particular the largest prime occurring with exponent at least two satisfies this with \(\beta=0\). This consequence uses the approximation estimate and the prime number theorem alone.
