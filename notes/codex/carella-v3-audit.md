# Carella v3: count in Corollary 4.1

Checked 2026-11-29 against N. A. Carella, *Note on the Exceptional Set
in the ABC Conjecture*, [arXiv:2608.16764v3](https://arxiv.org/abs/2608.16764v3).
The local 16-page PDF had SHA-256
`5c261c37b2e3945389c0804107f15f0cb35f1dd3c74de192da1a218625517735`.
The cloud Codex chat **Set up abc-conjecture** reported the contradiction.
The argument below was checked independently against the PDF. It records
the result delivered in the chat's text handoff. GitHub reported that
[`codex/abc-research`](https://github.com/Magnus-Gille/abc-conjecture/tree/codex/abc-research)
still points to `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`, the baseline
identified by the cloud session. Its separate eleven-file package was
recovered intact from the chat and verified byte for byte against the
[original handoff](../handoff-2026-11-29/README.md).

## Equation (4.42) is false

Corollary 4.1 (p. 12) sets \(L=\log\log x\),
\(y=\exp(\log x/(7L))\), \(h=x^{3/5}\), \(u=7L\), and
\(z_0=L+3\sqrt L\). Its equation (4.42) claims a lower bound of order
\(x^{3/5}\rho(7L)\) for integers \(n\in(x,x+h]\) with \(P(n)\le y\)
and \(\omega(n)\le z_0\), where \(P\) is the largest prime divisor
and \(\omega\) counts distinct prime divisors.

1. Each qualifying \(n\le 2x\) has
   \(\operatorname{rad}(n)\le y^{z_0}=x^{1/7+3/(7\sqrt L)}\).
   The radical is an integer and determines the prime support, so its
   upper bound also bounds the number of supports.
2. For a fixed support of size \(k\), write \(n=\prod_{i=1}^kq_i^{e_i}\)
   with each \(e_i\ge1\). Since \(q_i\ge2\), the exponents sum to at
   most \(M=\lfloor\log(2x)/\log 2\rfloor\). There are
   \(\binom Mk\le M^{z_0}=\exp(O(L^2))=x^{o(1)}\) positive exponent
   vectors under that relaxed constraint, including one empty vector
   for \(k=0\).
3. The resulting bound over all of \([1,2x]\) is \(x^{1/7+o(1)}\).
   The Dickman asymptotic in (3.12) gives
   \(\log\rho(7L)=-O(L\log L)=o(\log x)\). Thus (4.42) would give
   \(\gg x^{3/5-o(1)}\) already in \((x,x+h]\), contradicting the
   global bound since \(1/7<3/5\).

The range issue can also be seen directly. With these parameters,
\(\log\log y=L-\log(7L)\), so \(u/\log\log y\to7\).
The hypotheses \(u=o(\log\log y)\) stated in Theorems 4.1 and 4.2
therefore cannot be invoked for these parameters. The counting
contradiction is independent of how the distribution argument is read.

## Consequence for the fifth-power construction

The proof of Theorem 5.1 (p. 14) uses Corollary 4.1 in (5.5) to find a
low-radical \(c\) with \(p^5<c\le p^5+p^3\). The radical estimate is
conditional on finding such a \(c\) with the stated smoothness and
prime-count bounds. For sufficiently large \(p\), the smoothness cutoff
is smaller than \(p\), so \(p\nmid c\). Then \(a=c-p^5\), \(b=p^5\)
give a primitive triple, and \(\operatorname{rad}(a)\le a\le p^3\).
With \(x=p^5\), this yields
\(\operatorname{rad}(abc)\le x^{3/5+1/5+1/7+o(1)}=x^{33/35+o(1)}\).
Infinitely many such primes would make
\(c/\operatorname{rad}(abc)^{1+\varepsilon}\) unbounded for each fixed
\(0<\varepsilon<2/33\), as follows by taking the exponent
\(1-(33/35)(1+\varepsilon)>0\). The abstract states the smaller range
\(\varepsilon<2/35\).

For a dyadic prime range \([P,2P]\), use the smoothness and prime-count
cutoffs at \(X=(2P)^5\) to bound all candidate \(c\) at once. Both
cutoffs are increasing for sufficiently large \(X\), and all the
candidates are at most \(2X\). The global count above gives at most
\(X^{1/7+o(1)}=P^{5/7+o(1)}\) candidates. The windows are disjoint
because \((p+1)^5>p^5+p^3\). There are consequently at most
\(P^{5/7+o(1)}\) successful primes in \([P,2P]\), a vanishing
proportion of its \(\sim P/\log P\) primes by the prime number theorem.
Summing over dyadic ranges gives the same density-zero conclusion
among all primes. Infinitude of these successful primes remains open
in this audit, and the argument does not decide the abc conjecture.

A [follow-up estimate](carella-v3-fifth-power-count.md) improves the
dyadic upper bound by a fixed power using the locations of the windows.
