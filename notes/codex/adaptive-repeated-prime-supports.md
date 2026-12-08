# Adaptive repeated-prime supports in abc exceptions

For a primitive positive triple $T=(a,b,c)$ with $a+b=c$, set $h(T)=\log c$. For a finite prime set $S$, write $P(T;S)$ for the part of $abc$ outside $S$, counted with full multiplicities. Write
\[
 w_T(p)=\frac{(v_p(abc)-1)\log p}{h(T)}\quad(p\mid abc),
\]
and set $w_T(p)=0$ otherwise. The primes of positive weight are the repeated prime factors. Their total weight is at most 3.

Use the uniform all-height estimate
\[
 \#\{T:P(T;S)<c^{1-\delta}\}\le C_\delta^{|S|+1}\qquad(0<\delta<1).
 \tag{1}
\]
Here $C_\delta$ is independent of the primes in $S$. To obtain (1) from Evertse, order $a\le b$ and use the primitive vector $(a,c)$. Its real depth is $\log(c/a)/h(T)$, and its $p$-adic depth at $p\in S$ is $v_p(abc)\log p/h(T)$. The sum is $\log(bc^2/P(T;S))/h(T)>2+\delta-(\log 2)/h(T)$. Round the depths down in steps of $1/m$, with $m=\lceil4(|S|+1)/\delta\rceil$. At any finite place at most one of the forms $X,Z-X,Z$ has positive depth. Use that form with the rounded bound and one independent form with bound 1. At infinity use $X,Z$. For sufficiently large height the exponent sum is at most $-\delta/2$. The total depth is at most 4, so there are at most $3^{|S|}\binom{4m+|S|+1}{|S|+1}$ systems. Evertse's theorem bounds their exceptional lines in terms of $\delta$ alone, and each line contains at most one positive primitive vector. Bounded heights and the other ordering cost a constant. [Evertse, Theorem 2.1](https://arxiv.org/pdf/1008.2268)

## Extracting disjoint large repeated-prime supports

Fix $0<\delta<1$, integers $b\ge0,r\ge1$, and a common prime set $B$ of size $b$. Let $\mathcal T$ consist of $N$ distinct primitive triples, with arbitrary heights. Suppose each $T\in\mathcal T$ has an assigned witness $E_T$ of at most $r$ repeated primes outside $B$, with
\[
 P(T;B\cup E_T)<c^{1-\delta}.
 \tag{2}
\]
Put $C=\max(2,C_{\delta/2})$. For any integer $q\ge1$ with $N>4C^{b+r+1}q^r$, there is a common core $S\supseteq B$, $|S|<b+r$, and a subfamily of at least $\lceil q/(2r)\rceil$ triples whose sets $E_T\setminus S$ are pairwise disjoint. Every such set avoids any prescribed pool of at most $q/4$ primes and satisfies
\[
 \sum_{p\in E_T\setminus S} w_T(p)>\frac\delta4.
 \tag{3}
\]
The statement holds even when the prescribed pool contains primes in $B$ or primes outside the union of the witnesses.

**Proof.** Start with the full family and $S=B$. While some prime $p\notin S$ belongs to more than a $1/q$ fraction of the current witnesses, add it to $S$ and retain only witnesses containing $p$. After $j$ steps, every retained witness contains $S\setminus B$ and the current size $L$ is at least $N/q^j$. The process cannot reach $j=r$, since then $E_T\subseteq S$ for all retained triples and (1), (2) give at most $C^{b+r+1}$ triples. At termination, every prime outside $S$ belongs to at most $L/q$ of the witnesses.

At most $C^{|S|+1}<L/4$ retained triples have $\sum_{p\in E_T\setminus S}v_p(abc)\log p\le (\delta/2)h(T)$. Otherwise (2) would imply too many triples with $P(T;S)<c^{1-\delta/2}$. Every remaining selected prime is repeated, so $v_p-1\ge v_p/2$, giving (3). Delete witnesses whose residual sets meet the prescribed pool. This removes at most $L/4$ more triples. Greedily choose disjoint residual sets. Each selected set can remove at most $rL/q$ of the current triples, including itself. More than $L/2$ triples were available, so at least $\lceil q/(2r)\rceil$ can be chosen. $\square$

For fixed $b,r,\delta$, this yields $\gg_{b,r,\delta}N^{1/r}$ triples. Each selected residual set contains a prime $p$ with $(v_p(abc)-1)\log p>(\delta/4r)\log c$. Prescribing all primes up to $\lfloor q/4\rfloor$ forces every selected residual prime above that threshold. In particular, if $c\le X$ throughout and $N\ge X^\alpha$ for fixed $\alpha>0$, the extracted primes can all satisfy $p\gg_{b,r,\delta}X^{\alpha/r}$ and $v_p(abc)\le r/\alpha+o(1)$. A moving common pair of primes reduces $r$ by two when it lies in every witness of a given subfamily. The constants are independent of the pair's magnitudes.

## Choosing the number of primes needed

Suppose $\operatorname{rad}(abc)<c^{1-\epsilon}$ for fixed $0<\epsilon<1$. A set of repeated primes $E$ with $\sum_{p\notin B\cup E}w_T(p)\le\epsilon/2$ is a witness for (2) with $\delta=\epsilon/2$. Thus the theorem uses the number of primes needed to capture the repeated excess to within $\epsilon/2$, while allowing arbitrarily many further repeated primes. One can use (2) directly when including full valuations yields an even smaller witness.

If witnesses outside $B$ all draw at most $r$ primes from one pool of size $s$, then (1) gives the all-height bound
\[
 \#\mathcal T \le C_\delta^{b+1}\sum_{j=0}^{\min(r,s)}\binom{s}{j}C_\delta^j.
 \tag{4}
\]
For $1\le r\le s$, the logarithm of this bound is $O_\delta(b+1+r\log(e s/r))$. More generally, a list of pools $S_i$ covering all witnesses costs at most $\sum_i C_\delta^{|B\cup S_i|+1}$. Formula (4) is useful even for moving supports inside a height-dependent pool. For example, certificates of a fixed rank $r$ at primes at most $(\log X)^A$ contribute only $(\log X)^{Ar+o(1)}$ triples through height $X$ when $B$ is fixed.

For an entropy formulation, normalize the repeated-excess weights to a probability distribution $\mu_T$ and let $\mathsf H(\mu_T)=-\sum_p\mu_T(p)\log\mu_T(p)$. Primes with $-\log\mu_T(p)\le6\mathsf H(\mu_T)/\epsilon$ form a witness for (2), after removing those already in $B$. The complementary probability mass is at most $\epsilon/6$ by Markov, and the original weight sums to at most 3. This uses at most $\exp(6\mathsf H(\mu_T)/\epsilon)$ primes. Equal weights on $k$ primes have entropy $\log k$ and can require a positive fraction of all $k$ primes. A bound using entropy alone therefore cannot generally replace the witness rank by a polynomial in the entropy. Likewise, the abstract family of all $r$-subsets of an $s$-element pool has size $\binom sr$ but at most $s/r$ disjoint sets. The extraction exponent $1/r$ cannot be improved for arbitrary support data by a disjointness argument alone.

## Support-frequency bound

Fixed-pool counting also gives a logarithmic entropy bound for a prescribed family of possibly nonnested witnesses. Let $f_p=N^{-1}\#\{T:p\in E_T\}$ and take $C=\max(2,C_\delta)$. Then
\[
 \log N\le (b+1)\log C +\sum_{p:f_p>0} G_C(f_p),
\]
where $G_C(f)=-f\log f-(1-f)\log(1-f)+f\log(C-1)$ for $0<f\le1-1/C$ and $G_C(f)=\log C$ for $1-1/C<f\le1$.

Indeed, sample a pool $U$ by including each prime $p$ independently with probability $\theta_p\in(0,1]$. By (1) and (2), at most $C^{b+1+|U|}$ witnesses are contained in $U$. Taking expectations gives
\[
 \sum_T\prod_{p\in E_T}\theta_p\le C^{b+1}\prod_p(1+(C-1)\theta_p).
\]
The geometric mean of the terms on the left is $\prod_p\theta_p^{f_p}$. Minimize each resulting logarithmic contribution by taking $\theta_p=\min(1,f_p/((C-1)(1-f_p)))$, with $\theta_p=1$ at $f_p=1$. The sum only charges primes in the union of the witnesses. The argument also works for any probability distribution on pools if the left is written as the sum of the probabilities of covering the witnesses.

## A height gap for overlapping weighted witnesses

Order both triples by $a\le b$, and suppose $h=\log c\le h'=\log c'$. For each triple define its profile to consist of the real depth $\log(c/a)/h$ and the finite depths $v_p(abc)\log p/h$ at witness primes, labeled by the coordinate $a,b,c$ in which the prime occurs. All other profile entries are zero. If two distinct triples have profiles $u,u'$, then
\[
 \sum_i\min(u_i,u'_i)\le 1+h'/h.
\]
Indeed the nonzero integer $ac'-a'c$ is divisible by the common prime powers on every commonly labeled coordinate, including $b$ since it is $c-a$. Its absolute value is at most $cc'\max(a/c,a'/c')$. The common powers and real proximity give the inequality after dividing by $h$.

Witnesses giving deficit $\delta$ have $\ell^1$ mass at least $2+\delta-(\log 2)/h$. Consequently two distinct triples of sufficiently large height in the same interval $h\le h'\le(1+\delta/2)h$ have profile distance $\|u-u'\|_1\ge\delta-O(1/h)$. This gives an effective packing constraint for varying witnesses. A cardinality bound or a gap of this kind alone still leaves the final exceptional height unlocated.

If at least an $\eta$ fraction of pairs of witnesses share at least $j$ primes, there is a subfamily of size at least $\eta(N-1)/\binom rj$ with a common $j$-prime set. Choose one witness with at least $\eta(N-1)$ such neighbors. Among its at most $\binom rj$ different $j$-subsets, one belongs to the stated number of witnesses. Add these $j$ primes to $B$ and remove them from the witnesses. The extraction now has exponent $1/(r-j)$ for $j<r$, and (1) bounds the entire subfamily by $C_\delta^{b+r+1}$ when $j=r$. In particular, a positive density of pairwise shared moving prime pairs lowers the rank by two, even when the common pair is selected separately for each population.
