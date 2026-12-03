# Private witnesses at and beyond the first window threshold

Fix $m\ge2$ and $\epsilon>0$. Write $L=\log X$, $l=\log L$ and take
\[
 H=\left\lfloor\exp\sqrt{\tfrac12 L\big(l+\log l-2-\log2-\epsilon\big)}\right\rfloor.
\]
For all but $o(X)$ integer starting points $s\in[X,2X]$, and every odd $c\in(s,s+H]$, for each prime $e\mid m$ there is a prime $q$ such that $e\nmid v_q(h(c))$ and $q$ divides no other octic value at an integer of distance at most $H$ from $c$. The $q$ may depend on $e$. In particular the field generated over $\mathbb Q$ by one chosen $m$-th root of each of the $N$ odd-input values in the window has degree exactly $m^N$. This includes the previously open critical leading-window constant $1/\sqrt2$ and a growing factor beyond it in the [earlier private-window argument](abc_octic_private_windows.md). It concerns consecutive inputs, with no restriction on central squares.

Let $S$ contain the primes in the nonzero shift resultants up to $H$. As in that argument, each prime in $S$ is $\ll H^{64}$ and $|S|\ll H$. One way to see the cardinality bound is to count primes up to $H$ trivially and observe that each of $H$ polynomial-size resultants has only boundedly many prime factors exceeding $H$. An $e$-bad input, meaning one without the stated private witness, has every prime of its $e$-free core $r_e$ in $S$. We count in $[X,3X]$ using boundedly many dyadic shells. Put $T=X/H^2$. The [bounded count for each oriented ideal](abc_octic_oriented_core_fibers.md) shows that $r_e<T$ costs $O_e(T)$ inputs. Their contribution after multiplying by $H$ is $o(X)$.

For every other bad input, $r_e$ has a divisor $d$ with $T/(C H^{64})\le d\le T$. Accumulate its prime factors, including multiplicity if needed, until the next factor would take the partial product above $T$. Every prime of $d$ lies in $S$ and $v_q(d)<e$. The modulus is at most $X$, so CRT on $d\mid h(c)$ costs $O(X\nu(d)/d)$ integers, where $\nu$ counts roots of the octic and is multiplicative. The factor 2 can be omitted for odd inputs. All odd dividing primes split and lift simply, so $\nu(q^a)=8$ for $q\equiv\pm1\bmod32$ and zero otherwise. Counting by all these divisors (with overlap allowed) gives the upper bound below. In particular no independence or error estimate for products of moduli above $X$ is needed.

Set $t=\log H$, $y=H(\log H)^3$, $Y=\log y$, $u=L/Y$, $\xi=\log u+\log\log u$ and $z=\xi/Y$, so $0<z<1/4$ eventually. Rankin's inequality bounds the relevant divisor sum by
\[
 \sum_d\frac{\nu(d)}d
 \le \left(\frac{T}{CH^{64}}\right)^{-z}
 \prod_{q\in S,\ q>2}\left(1+\sum_{a=1}^{e-1}\frac{\nu(q^a)}{q^{a(1-z)}}\right).
\]
The sum of terms with $a\ge2$ in the logarithm is $O_e(1)$. For $q>y$, all first-power terms together cost $O(H y^{z-1})=o(1)$ in the range chosen, since $e^\xi=u\log u\asymp\log H$. For smaller primes the prime number theorem in the two fixed residue classes gives
\[
 \sum_{2<q\le y}\nu(q)q^{z-1}\le (1+o(1))u.
\]
Indeed the average root count over primes is $8\cdot2/16=1$. The part up to $\sqrt y$ is $O(\log Y+e^{\xi/2})=o(u)$ by partial summation and the ordinary prime upper bound. On $[\sqrt y,y]$ the main integral is $\int_{1/2}^1 e^{\xi v}\,dv/v\sim e^\xi/\xi\sim u$. Partial summation with the fixed-modulus prime theorem has $o(u)$ error, since the relative prime-count error is uniformly $o(1)$ throughout this interval. Finally $z\log(T/(CH^{64}))=u\xi-O(\xi)$, and $\xi=o(u)$. We obtain the uniform bad-input bound
\[
 O_e(X/H^2)+X\exp\{-u(\log u+\log\log u-1+o(1))\}.
\]
The loss in $u$ from replacing $\log H$ by $Y$ changes $u(\log u+\log\log u-1)$ by $o(u)$ in this regime. One has $\log u+\log\log u-1=(l+\log l-\log2-2)/2+o(1)$, whereas $(\log H)/u=(l+\log l-\log2-2-\epsilon)/2+o(1)$. Multiplying the bound by $H$ therefore still gives $o(X)$, with an exponential margin $\exp(-(\epsilon/2+o(1))u)$ on the second term. Each bad input spoils at most $H$ starting points. Taking a finite union for the prime factors of fixed $m$ proves the private-witness statement.

Each witness is greater than $H$ (it divides both its own value and the value a distance $q$ away). For sufficiently large $X$ it is unramified in $\mathbb Q(\zeta_m)$. For $e^a\Vert m$ the valuation matrix of the $N$ values has a diagonal $N$-minor of units modulo $e^a$, using the private prime for that $e$ at every input and choosing a place above it in the cyclotomic field. This gives the full $e^{aN}$ primary subgroup of Kummer classes. Multiplying over all $e\mid m$ and applying Kummer theory gives degree $m^N$ over $\mathbb Q(\zeta_m)$. Before adjoining these roots of unity the degree is bounded above by $m^N$ and below by the degree after base change, so it too is exactly $m^N$.

## The next term in the explicit window

Keeping the first saddle-point correction gives a slightly larger admissible window. Put $b=\log l-\log 2-2$. For any fixed $\epsilon>0$ the conclusions above also hold with
\[
 H=\left\lfloor\exp\sqrt{\tfrac12 L\left(l+b+\frac{b-\epsilon}{l}\right)}\right\rfloor .
\]
In particular the original expression inside the square root may use $l+\log l-2-\log 2$ with no fixed subtraction.

Keep $T,y,Y,u$ as above but choose $A=\log u$, $B=\log A$, $\xi=A+B+B/A$. The fixed-modulus quantitative prime number theorem gives the sum of first-power terms up to $y$ at most
\[
 \int_{1/2}^1 e^{\xi v}\,\frac{dv}{v}+O(u/A^2).
\]
Indeed below $\sqrt y$ the earlier upper bound is $o(u/A^2)$. Above it partial summation using an arbitrarily large fixed logarithmic saving in the PNT error gives this precision since $\log y$ is exponentially large in $l$. The contribution from dictionary primes above $y$ is still $o(1)$ and the higher-power terms remain bounded. By expanding $1/v$ near $v=1$ the integral is $(e^\xi/\xi)(1+1/\xi+O(1/\xi^2))$. Using $e^\xi/\xi=u(1+O(B^2/A^2))$, the exponent saving divided by $u$ in Rankin's bound is at least
\[
 A+B-1+\frac{B-1}{A}+O(B^2/A^2).
\]
The lower-cutoff loss $O(\xi)$ in the exponent is $o(u/l^2)$. The use of $Y=\log H+3\log\log H$ also changes the normalized exponent by $o(1/l^2)$. Writing $a=l+b+(b-\epsilon)/l$ gives $A=(l-\log a+\log 2)/2+o(1/l^2)$ and
\[
 A+B-1+\frac{B-1}{A}-\frac a2
   =\frac{\epsilon}{2l}+O((\log l)^2/l^2).
\]
Since $(\log H)/u=a/2+o(1/l^2)$, the bound for spoiled windows has an exponential margin $\exp(-(\epsilon/2+o(1))u/l)$, which tends to zero. This uses the fixed-modulus prime theorem at greater precision than the leading argument. [Fixed-modulus PNT with logarithmic savings](https://kskedlaya.org/ant/chapter-11.html)

For a witness of **exact valuation one**, the same refined formula holds with $L'=0.105\log X$ in place of $L$, and $l'=\log L'$. This uses the project's [simple-prime-product estimate](abc_octic_cube_one_tenth.md) as an additional input: outside a power-saving exceptional set the product of primes of valuation one is $\gg X^{0.105}$. If all such primes were in the shift dictionary, apply the divisor argument to that product using $T=c_0 X^{0.105}$ with a suitable fixed $c_0>0$. All selected divisors are still below the CRT level $X$. The external power-saving exception costs $o(X)$ after multiplication by the subpower window length. This extends the earlier strict leading constant $\sqrt{0.105/2}$ at the shorter exact-one scale.

For odd-valuation and other prime-exponent witnesses a further, determinant-dependent increase follows from the [full-cofactor divisor multiplicity argument](abc_central_full_cofactor_mass.md). The [separate core-plane audit](abc_octic_core_plane_audit.md) supplies $r_e\gg X^{1.69}$ for each fixed $e$ away from a power-saving exceptional population. At an $e$-bad seed its complete core is supported in the shift-prime dictionary. For $\beta=1.69$, delete the bounded number of atoms above $H^{1+\eta}$ on the good seeds of that argument, losing only $O_\eta(\log H)$. Retain atoms of total weight $(\beta+o(1))\log X$ by stopping if necessary. Sampling subsets and filling from the reserved atoms, with the normalized pool mass now $\beta s+o(s)$ and selection fraction $1/\beta+o(1)$, gives multiplicity at least $\exp((G(\beta)/(1+\eta)-o(1))u)$, where $G(\beta)=\beta\log\beta-(\beta-1)\log(\beta-1)$. The new admissible radicand in $H=\exp\sqrt{La/2}$ is $a=l+\log l-2-\log2+2G(1.69)-\epsilon$ for any fixed $\epsilon>0$. Choose $\eta>0$ sufficiently small for the stated margin. The elementary private-window estimate above remains independent of this external determinant input.

This determinant-dependent conclusion has a simultaneous version. The cited core-plane audit places the failures of $r_e\gg X^{1.69}$ for **any** integer $e\ge2$ in a single power-saving exceptional set. If a surviving seed lacks a private witness for any prime exponent $e$, choose just one such exponent and apply the preceding multiplicity argument to its core. The upper Rankin count sums all divisor exponents of $h(c)$, independently of the chosen $e$, so it still bounds the union without any uniform constant from the elementary fixed-$e$ ideal estimate. Consequently the same good windows have private valuations coprime to every prime exponent simultaneously.

On each of these windows the degree **over $\mathbb Q$** of the field generated by one chosen $m$-th root per seed is exactly $m^N$, simultaneously for every $m\ge2$ with no growth restriction. Use the [local pivot argument of the core-plane audit](abc_octic_core_plane_audit.md). For $e^a\Vert m$ choose the private column for each row whose valuation is a unit modulo $e$. The diagonal valuation matrix is invertible modulo $e^a$. Taking products of the chosen roots and multiplying by rational factors, make that pivot valuation matrix the exact identity for a corresponding set of $e^a$-th roots present in the field. Adjoin the row with pivot prime $e$ first if it occurs. At every later pivot, all the other previously adjoined roots are roots of unit-valued equations with invertible degree $e^a$ at that prime; hence the previous extension is unramified there. The next radical polynomial is Eisenstein at that pivot. This yields $e^{aN}$ dividing the field degree for each $e$, and the matching upper bound follows from the radical tower. The original, fixed-$m$ statement over the cyclotomic base uses eventually unramified private primes; that argument does not provide the moving-$m$ assertion over the enlarged base.

The shorter elementary window also gives this simultaneous full degree over $\mathbb Q$ for all orders, without the determinant theorem. Discard any seed at which some prime $q>H$ has $q^9\mid h(c)$. Necessarily $q\ll X^{8/9}$; the at-most-eight root count modulo each $q^9$ bounds the number discarded by $O(X/H^8+X^{8/9})=o(X/H)$. Thus on the remaining seeds every private prime, which exceeds $H$, has valuation between one and eight. Apply the elementary window theorem at just $e=2,3,5,7$. The private witness for $e=2$ also works for every prime $e\ge11$, and the local pivot argument just given applies to each radical order. The larger additive term $2G(1.69)$ continues to use the stronger core bound.
