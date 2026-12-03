# Quadratic windows for large central square factors

Research note, 3 December 2026. Take the consecutive-seed octic $h(c)=c^8-32c^6+160c^4-256c^2+128$, odd $X<c\le2X$, integers $p>0$ with $p^2\mid h(c)$, and a fixed positive rational slope $A/B$ in lowest terms, $A,B>0$. The letter $p$ can be a composite square base throughout. The following bounds count inputs and also incidences up to $X^{o(1)}$, since a nonzero polynomial value of polynomial size has $X^{o(1)}$ divisors. Fixed multiplicative constants in the windows are allowed.

* At the central scale $p\asymp c^2$, the chart $|Bp-Ac^2|\le Cc$ contributes $O_{A,B,C,\epsilon}(X^\epsilon)$ inputs for every $\epsilon>0$.
* For $0\le a<1/4$, the wider chart $|Bp-Ac^2|\le C X^{1+a}$ costs $O(X^{2\sqrt a+\epsilon})$. At width $X^{1.24}$ this exponent is $0.9797959\ldots+\epsilon$. A growing collection of slopes also admits a joint saving as specified below.
* For any fixed real algebraic $\lambda$, fixed $\epsilon>0$ and fixed $C>0$, only finitely many inputs satisfy $|Bp-Ac^2-\lambda c|\le Cc^{1-\epsilon}$. The proof below uses integral functions on a surface and a curve argument. A companion quantifies the gap. [Effective lower bound](abc_middle_effective_linear_gap.md)

* For an arbitrary real slope $\alpha$ in a fixed positive compact interval, the bounded-width strip $|c^2-\alpha p|\ll1$ costs $O(X^{1/3+\epsilon})$, uniformly even when $\alpha$ varies with $X$. The section on moving slopes gives power savings through every width $X^{1-\epsilon}$ and proves a necessary spread criterion for a positive-density central population.

These estimates concern single incidences and require no other prime square on the same input. A finite set of prescribed charts can be treated by summing the estimates. A single chart, or a small collection of them, covers only part of the central shell. The earlier central matching theorem gives a different reduction for unrestricted ratios. These are handwritten deductions, with no claimed Lean verification or literature priority. [Central matching theorem](abc_octic_middle_matching.md) · [OpenAI's affine counting and weighted Hilbert theorems, §§3 and 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

## Integral functions and their bounds

Set $x=Bp-Ac^2+8A$, $t=1/p$, and
$$
 C(x)=x^4-224 A^2 x^2+1792 A^3 x-3968 A^4 .
$$
Thus $C(x-Bp)=A^4 h(c)$. Taylor expansion at $x$ gives two integers
$$
 d=C(x)t,\qquad s=C(x)t^2-BC'(x)t .
$$
Indeed $p\mid C(x)$ and $p^2\mid C(x)-Bp C'(x)$. Also $A^4h(c)/p^2=s+P(c,x,p)$ for a fixed polynomial $P$ with rational coefficients, regular whenever $c,x,p$ are finite. The quartic $C$ is monic and separable.

The simplest case uses $x,c,s$, all $O(X)$ in the linear chart. Their affine relation $p^2s+BC'p-C=0$, with $Bp=Ac^2+x-8A$, has degree five and is irreducible since $p$ and $C(x)$ are relatively prime as polynomials in $c,x$. An affine line on this surface with $c$ nonconstant would make $p$ a quadratic polynomial in the line parameter and would force $p^2\mid h(c)$ in the polynomial ring, impossible for an affine linear $c$ and separable $h$. Thus every relevant curve has degree at least two, apart from constant-$c$ fibres which cost $X^{o(1)}$. The affine counting theorem already gives $O(X^{1/2+1/\sqrt5+\epsilon})$. The sequence below improves this exponent.

For even $m=2j\ge2$ construct a polynomial $F_m(x,t)=\sum_{l=1}^m f_{m,l}(x)t^l$ with integer values on the arithmetic points. Begin with $s^j$. For $l=m-1,m-2,\ldots,1$, divide its current $t^l$ coefficient by $C^{\lceil l/2\rceil}$ using monic polynomial division in $x$. Subtract the quotient times
$$
 g_l=\begin{cases}s^{l/2}&l\ {\rm even},\\ d\,s^{(l-1)/2}&l\ {\rm odd}.\end{cases}
$$
This has precisely $t$-degree $l$ and the stated divisor as its leading coefficient. All operations are over the integers and preserve evaluation integrality. The resulting coefficients have
$$
 f_{m,m}=C^{m/2},\qquad f_{m,m-1}=-(m/2)B C' C^{m/2-1},\qquad
 \deg f_{m,l}<4\lceil l/2\rceil\quad(1\le l<m).
$$
The second coefficient has degree $2m-1$, below the reduction threshold $2m$, so its original value survives. In particular every lower odd coefficient has degree at most $2l+1$, and every lower even coefficient degree at most $2l-1$.

Write $|x|\ll X^\kappa$ with $1\le\kappa<2$, equivalent here up to fixed additive constants to the chart condition. The relation for $p$ gives $p\asymp X^2$. For each fixed $m$,
$$
 |F_m(x,1/p)|\ll X^{W_m},\qquad W_m=\kappa+2(\kappa-1)(m-1).
$$
For lower terms use $(2l+1)\kappa-2l$, largest at $l=m-1$. The top term costs $2m(\kappa-1)\le W_m$.

## The surface estimate

Project to the integral coordinates $c,x,F_m$, of weights $1,\kappa,W_m$. Their graph away from $p=0$ has irreducible affine equation
$$
 p^m F_m=\sum_{l=1}^m f_{m,l}(x)p^{m-l}.
$$
Indeed $p=(Ac^2+x-8A)/B$ is an irreducible polynomial and does not divide $f_{m,m}=C(x)^{m/2}$. The equation is primitive and linear in the graph coordinate. Its weighted degree is at least $2m+W_m$ from $p^mF_m$, since $\kappa<2$. The filtered Hilbert series of a single defining equation, or its weighted homogenization, gives the dimension-two parameter in the affine counting theorem
$$
 \delta_2\ \le\sqrt{\frac{\kappa W_m}{2m+W_m}}.
$$
This projection remains available when the extra coordinate $F_{m+2}$ is included in the integer box. The fixed graph over $p\ne0$ is birational to the $(c,x)$-plane. Its closure has bounded degree for each choice of $m,A,B$.

For a curve on the graph closure containing points with $p\ne0$, write $f(c,x)=0$ for its irreducible plane image, of degree $e$. Constant $c$ costs $X^{o(1)}$ selected incidences. Otherwise its field is the function field of the plane image. Ordinary coordinate monomials in $c,x$ supply $\delta_1\le\kappa/e$, from the Hilbert function of a plane curve of degree $e$. We also use the following elementary field-degree estimate. If an integral polynomial coordinate of box weight $w$ has pole degree $D$ on the normalized projective curve, it gives $\delta_1\le w/D$. In fact the extension over the field of that coordinate has degree $D$; choose $D$ independent monomials over this field of total ordinary degree at most $D-1$. The spans through successive total degrees increase until they are the entire extension, since a stabilized span contains 1 and is stable under every generator. Products with powers of the chosen coordinate give the Hilbert lower bound with uniform lower-order term. For fixed source degree bound all such $D$ are bounded by Bézout. A guaranteed smaller integer lower bound on $D$ also suffices.

For the wider-window claim it is enough to use $e\le3$. All components needed by the affine theorem are defined over $\mathbb Q$. Put $q(c)=f(c,8A-Ac^2)$; its degree is at most $2e<8$. If it is nonconstant, every root gives a finite base point with $p=0$ and $C(x)=A^4 h(c)\ne0$, since the octic is irreducible over the rationals. Some normalized branch above this point therefore gives $F_m$ pole order at least $m$, by its leading coefficient, and $\delta_1\le W_m/m$. The case $q\equiv0$ makes $f$ the excluded line in coordinates $(c,p)$ with $p=0$. If $q$ is a nonzero constant, the curve costs $X^{o(1)}$ inputs. To see the required uniformity, first discard the case of at most $e^2$ points. Otherwise linear interpolation on the bounded integer $(c,x)$ gives a primitive equation $f$ with coefficients $X^{O_e(1)}$: an independent second polynomial of degree at most $e$ through those points would contradict Bézout. Take minors of the evaluation matrix for the coefficient bound. At each point $Bp=x-(8A-Ac^2)$ divides the fixed nonzero integer $q$, whose size is polynomial in $X$. There are $X^{o(1)}$ possible positive $p$. For each $p$, $h(c)\equiv0\bmod p^2$ gives at most $8^{\omega(p)}=X^{o(1)}$ shell inputs: the odd prime roots are simple and $p^2>X$. Even bases cannot divide an odd octic value.

For all curves this gives $\delta_1\le\max(\kappa/4,W_m/m)$, apart from the stated uniform arithmetic exceptions. The exponent in the theorem is $\delta_2+\max(\delta_2,\delta_1)+\epsilon$. As fixed even $m$ grows, its bound before the free epsilon tends to
$$
 \sqrt{\kappa-1}+
 \max\bigl\{\sqrt{\kappa-1},\,\kappa/4,\,2(\kappa-1)\bigr\}.
$$
It is strictly below one on $1<\kappa<5/4$. For fixed $\kappa$ choose a single sufficient even $m$ before taking $X$ to infinity. For $\kappa=31/25$, $m=50$ gives exponent below $0.992153$ before the free epsilon.

## Every curve has poles of increasing order

At the critical width $\kappa=1$, all the $F_m$ have weight one. We prove that on every irreducible complex plane curve with nonconstant $c$, other than the curve $p=0$, there are arbitrarily large pole orders among the $F_m$. The proof also gives a uniform lower bound for each consecutive pair $F_m,F_{m+2}$.

At a normalized branch where $c,x$ are finite and $s$ has a pole, $p=0$. If $d$ has a pole, $s=(d-BC')/p$ has strictly larger pole order. If $d$ is regular the same strict inequality of nonnegative pole orders holds. In the construction $F_m=s^{m/2}$ plus polynomial-in-$x$ multiples of $g_l$ of smaller indices, so its pole order there is precisely $m/2$ times the pole order of $s$.

At an infinite branch with $x$ of pole order $R>0$, let $P$ be the signed pole order of $p$, so zeros give negative values. Suppose $P<2R$, and set $D=2R-P\ge1$. The two highest terms of $F_m(x,1/p)$ have pole orders $mD$ and $(m-1)D+R$, respectively. Lower even terms have strictly smaller order than the first, and lower odd terms have strictly smaller order than the second. If $P\ne R$ there is no cancellation between the highest terms. If $P=R$, cancellation requires the nonzero leading limit of $p/x$ to equal $1/(2mB)$, from $f_{m,m-1}\sim-2mB x^{2m-1}$. This cannot occur simultaneously at $m$ and $m+2$. Thus one of these two functions has pole order at least $m$.

It remains to show that some branch of one of these two types always exists. If at every pole of $x$ we had $P\ge2R$, then from $Bp=Ac^2+x-8A$ the pole order of $c$ there is at least $R$. This rules out the point $[c:x:H]=[0:1:0]$ at infinity on the projective closure. Consequently the coefficient of $x^e$ in $f$ is a nonzero constant. The same conclusion holds when $x$ is constant. The polynomial
$$
 Q(c,p)=f(c,8A-Ac^2+Bp)
$$
has degree $2e$ in $c$; its leading coefficient is constant and independent of $p$ because no other monomial attains this degree. All its algebraic branches above $p=0$ have finite $c,x$. If $s$ were regular there at every branch, then $h(c)/p^2$ would also be regular by the Taylor identity. Therefore each Puiseux root $c(p)$ at zero equals some root $\vartheta$ of $h$ up to $O(p^2)$. Here the roots of $h$ are simple. This assertion follows on each normalized branch using any local uniformizer, even if $p$ is ramified. The product of all Puiseux factors, with its constant leading coefficient, shows $Q(c,p)=Q(c,0)+O(p^2)$ coefficient by coefficient. This would give $\partial Q/\partial p(c,0)=0$ identically as a polynomial in $c$. But that derivative is $B f_x(c,8A-Ac^2)$ and its $c^{2e-2}$ coefficient from $x^e$ is nonzero. This contradiction proves the assertion. If $p$ is constant on the curve, nonconstant $c$ gives a pole of $x$ and $P=0$, so the second case already applies.

In particular, on every nonconstant-$c$ curve at least one of the integral coordinates $F_m,F_{m+2}$ has pole degree at least $m/2$, uniformly and independently of the curve's equations. With $\kappa=1$ this supplies $\delta_1\le2/m$ and the surface estimate supplies $\delta_2\le1/\sqrt{2m+1}$. Choosing $m$ sufficiently large for the prescribed exponent proves the $O(X^\epsilon)$ critical chart bound. The global curve argument uses no genus or rank estimate and does not incur curve-dependent arithmetic exceptions.

For rationally defined curves, the finite-place argument improves the **pole degree** lower bound from $m/2$ to $m$. If $C(x)$ is nonzero at the finite point then $s$ has a pole of order exactly twice that of $p$'s zero. Otherwise $C(x)=A^4 h(c)$ at $p=0$, so $c$ is one of the eight conjugate octic roots. The rational curve of definition here means a curve defined over $\mathbb Q$, with arbitrary geometric genus. All eight Galois conjugates of the branch are on its normalization, at distinct $c$-values. The rational function $F_m$ has poles of the same order at their conjugates, giving total pole degree at least $8(m/2)$. The infinite-place argument already gives a single pole of order at least $m$ for one of each consecutive pair. Therefore
$$
 \delta_1\le W_{m+2}/m,\qquad
 \delta_2\le\sqrt{\kappa W_m/(2m+W_m)}
$$
uniformly on the rationally defined components required by the affine theorem. For $a=\kappa-1$ these tend to $2a$ and $\sqrt a$. The running-maxima exponent is at most $2\sqrt a+\epsilon$ for $0\le a\le1/4$, after fixing sufficiently large even $m$ and reserving part of the free epsilon. The elementary low-degree argument above remains an independent way to see the threshold without the full curve lemma.

## Uniformity for growing rational slopes

Fix a compact subinterval of $(0,\infty)$ and restrict $A/B$ to it. Now allow $A,B\le X^\eta$, $\eta\ge0$. In each step of the construction $f_{m,l}(x)$ is homogeneous of total ordinary degree $2m$ in $A,B,x$, since $C$ and $BC'$ are homogeneous of degree four and monic division in $x$ preserves the homogeneous grading. Specifically $g_l$ has total degree $4\lceil l/2\rceil$ in these three variables. Hence for $|x|\ll X^\kappa$ and $\eta\le\kappa$ a lower coefficient of $x$-degree at most $2l+1$ contributes at most
$$
 X^{2m\eta+(\kappa-\eta)(2l+1)-2l}
 \ \le\ X^{2m\tau+\kappa},\qquad \tau=\max(\eta,\kappa-1).
$$
The top term contributes $O(X^{2m(\kappa-1)})$ and obeys the same bound. All constants are uniform in $A,B$ for fixed $m,\eta,\kappa$ and the specified ratio and chart interval bounds. The plane curve pole proof, graph degree, weighted Hilbert errors, and the affine counting theorem are coefficient-uniform. The constant-$c$ alternative costs at most the ordinary divisor bound of $h(c)$, uniformly in the chosen slope. With $W_m=2m\tau+\kappa$ we get $\limsup\delta_2\le\sqrt{\kappa\tau/(1+\tau)}\le\sqrt\tau$ and $\limsup\delta_1\le2\tau$. For $\tau\le1/4$ the bound per slope is $O(X^{2\sqrt\tau+\epsilon})$. All the $O(X^{2\eta})$ slopes in this growing set therefore contribute at most
$$
 O(X^{2\eta+2\sqrt\tau+\epsilon}).
$$
For example $\eta=0.13,\ \kappa=1.13$ gives exponent $0.98111026\ldots+\epsilon$, hence $O(X^{0.982})$ across all such slopes. The total normalized width in $p/c^2$ still shrinks, even after this growing union. The numerical checker illustrates several finite choices of $m$ and verifies the small-order polynomial construction. [Reproduction script](abc_middle_quadratic_charts.py)


## Finiteness after an algebraic linear correction

For bounded $u=x/c$, substituting $p=(Ac^2+x-8A)/B$ into the finite polynomial $F_m$ gives, uniformly,
$$
 F_m(x,1/p)=c L_m(u)+O_{m,A,B,C}(1).
$$
The polynomial $L_m$ is rational of degree exactly $2m-1$. Only the odd indices $l<m$ can contribute to order $c$, from their $x^{2l+1}$ terms, and the coefficient at $l=m-1$ is nonzero. Distinct even $m$ therefore give linearly independent $L_m$. Let $V$ be the rational span of all these integral functions. To each function associate its leading polynomial by linearity. Requiring the first $J$ Taylor coefficients at $\lambda$ to vanish defines a subspace $V'$ of finite codimension: $\mathbb Q(\lambda)$ has finite rational dimension. Choose $J\epsilon>1$. On the input chart in question $u=\lambda+O(c^{-\epsilon}+c^{-1})$; if necessary replace $\epsilon$ by $\min(\epsilon,1)$. Each fixed function in $V'$ is then bounded and takes rational values with bounded denominator. Thus it takes finitely many values on the entire chart.

Choose any nonzero member of $V'$. Its nonzero leading polynomial guarantees a nonconstant rational function of the $(c,x)$-plane. Clearing powers of $p$, its finitely many levels lie on finitely many fixed plane curves away from $p=0$. If infinitely many inputs occurred, some irreducible component with nonconstant $c$ would contain infinitely many of them. Every member of $V'$ would then be constant on that component, because each takes finitely many values at those infinitely many points. Two rational functions on a curve that agree on an infinite set agree identically. Since $V/V'$ has finite dimension, the restrictions of all $F_m$ would lie in a fixed finite-dimensional space of rational functions on that curve. Such a space has a fixed divisor bounding all its pole orders. The preceding curve lemma gives a contradiction. This finiteness proof uses only algebraic curves and integrality. It makes no uniform bound on the exceptions as $A,B,\lambda$ vary.

The source-level input in the counting statements is the affine determinant theorem. The integral polynomials, chart inequalities, curve pole argument, and sublinear-chart finiteness argument are separate from its Lean endpoint. The general upper bound for a single isolated prime $p\asymp c^2$ remains open outside the controlled ratio windows.

**A metric consequence.** Fix the rational quadratic coefficient $A/B$ and a positive $\gamma$. The set of real linear corrections $\lambda$ in any bounded interval for which $|Bp-Ac^2-\lambda c|\le c^{1-\gamma}$ occurs infinitely often has Hausdorff dimension zero. Indeed, the critical chart contains $O_\epsilon(X^\epsilon)$ centres $(Bp-Ac^2)/c$ on a dyadic shell. Cover each by an interval of radius $O(X^{-\gamma})$. For any Hausdorff exponent $s>0$, take $\epsilon<\gamma s$ and sum over dyadic shells. The finiteness for every individual real algebraic $\lambda$ is stronger in a different respect.

## A quadratic irrational coefficient

Here the quadratic irrational is the **leading ratio**. Write $Y=c^2$, $H=X^2$, $g(Y)=Y^4-32Y^3+160Y^2-256Y+128$, and $M=g(Y)/p^2\in\mathbb Z$. Let $\alpha>0$ be a fixed real quadratic irrational with nonzero trace. If $0\le\beta<1/4$, the number of inputs with $|Y-\alpha p|\le C H^\beta$ is
$$
 O_{\alpha,C,\beta,\epsilon}(X^{2\sqrt\beta+\epsilon}).
$$
Thus fixed width costs $O(X^\epsilon)$, and a positive power saving holds up to every fixed width smaller in exponent than $X^{1/2}$. Equivalently the centre for $p$ is $\alpha^{-1}c^2$. The proof below also gives the weaker $O(X^{\sqrt\beta+\max(\sqrt\beta,1/4)+\epsilon})$ for any quadratic irrational, including trace zero, by an elementary curve resultant. A separate Pell argument applies in the pure-square-root case.

Write the binary minimal polynomial of $\alpha$ as
$$
 K(Y,p)=Y^2+uYp+v p^2,\qquad u,v\in\mathbb Q,\quad v\ne0 .
$$
For each even $m\ge2$ and each $b=0,1$ construct a rational polynomial $N=N_{m,b}(Y,p)$ of total degree $2m$. The quantity $N/p^m$ takes rational values with a fixed common denominator on the input set. Scaling it by this denominator gives an integral coordinate. Require three properties:
$$
 N(Y,0)=g(Y)^{m/2},\qquad
 N_{2m}=K^{m-1}(Y^2-(m-1)uYp+b p^2),\qquad
 K^{(n-m-1)_+}\mid N_n ,
$$
where $N_n$ is the homogeneous component of total degree $n$, and the last condition holds at every $n$.

For the construction, put $j_i=\max(0,\lceil(m-i)/2\rceil)$. The elementary numerator
$$
 E_{n,i}=p^i g(Y)^{j_i}Y^{n-i-4j_i}
$$
is available whenever $0\le i\le n$ and the displayed power of $Y$ is nonnegative. It has leading homogeneous monomial $p^iY^{n-i}$, and $E_{n,i}/p^m$ is integral by substitution of $M$. At $n=2m$ all $i$ are available except $i=1$. The prescribed top form has zero $Y^{2m-1}p$ coefficient, so lift each of its monomials using these elementary numerators. Its $i=0$ term is $g(Y)^{m/2}$. For $n=2m-1,\ldots,m+2$, set $j=n-m\ge2$. Divide the current $N_n(Y,1)$ by $K(Y,1)^{j-1}$, and cancel the remainder using the leading monomials of $E_{n,n-a}$ for $0\le a\le2j-3$. All are available: $i=n-a\ge2m-n+3$, which implies $n-i\ge4j_i$ even after parity rounding when $i<m$. Homogenizing back with $p$ gives the desired divisibility. Smaller degrees require no adjustment. No new term with $i=0$ or $i=1$ occurs. Thus
$$
 N/p^m=M^{m/2}+\sum_{a<m/2} B_a(Y,p)M^a,\qquad B_a\in\mathbb Q[Y,p].
$$

For $|Y-\alpha p|\ll H^\beta$ and $Y,p\asymp H$, one has $|K(Y,p)|\ll H^{1+\beta}$. The homogeneous component of degree $n=m+j$, after division by $p^m$, costs $H^{j-(1-\beta)(j-1)_+}$ for $j\ge0$, and at most a constant for $j<0$. Hence each graph coordinate $F_{m,b}=N_{m,b}/p^m$ has weight $W=1+\beta(m-1)$ in scale $H$. On the projection $c,p,F_{m,0}$ the primitive graph equation has weighted degree at least $2m$, since $N(c^2,0)=h(c)^{m/2}$ contains $c^{4m}$, and the weight of $c$ is $1/2$. Coprimality with $p$ gives irreducibility. The hypersurface Hilbert estimate gives
$$
 \delta_{2,H}\le\sqrt{W/(4m)} .
$$

On an irreducible rationally defined projection curve with $c$ nonconstant, consider its normalization. At a finite $p$-zero where $M$ has a pole, the leading monic $M^{m/2}$ gives the precise pole order of $F_{m,b}$ as before. If $h(c)\ne0$ the pole order is at least $m$; if $h(c)=0$, all eight different conjugates of $c$ contribute to the pole degree. At an infinite branch at least one of $Y,p$ has a pole. If its projective direction $[Y:p]$ differs from both roots of $K$, at least one of the two prescribed top forms is nonzero there. Indeed the last quadratic factors for $b=0,1$ differ by $p^2$, and neither vanishes at $[1:0]$. Let $r$ be the maximum of the two signed pole orders. Then $N$ has pole order $2mr$ on this branch for one $b$, since every term of lower total degree has smaller order. Dividing by $p^m$ leaves pole order at least $mr$.

Suppose all infinity branches instead have direction $[\alpha:1]$ or its conjugate and $M$ is regular above $p=0$. Then $c$ has no pole above finite $p$, so is integral over $\mathbb C[p]$. The irreducible equation of the curve can be taken to be a monic polynomial $f(c,p)$ in $c$, with coefficients in $\mathbb Q[p]$ by rational definition. At every root above $p=0$ we have $c(p)=\vartheta+O(p^2)$ for one simple octic root. The Puiseux product therefore gives $f_p(c,0)=0$ identically. On the other hand, at infinity $c$ has half the pole order of $p$ on every branch. In the Puiseux product for $f$, the coefficient of $c^{n-i}$, $n=\deg_c f$, thus has $p$-degree at most $\lfloor i/2\rfloor$. Its top part for weights $(1/2,1)$ is a polynomial in $c^2,p$: $n$ is even as the sum of the even pole orders of $p$, and $i$ must be even to attain the top weight. Its leading coefficient in $c$ is 1. Its specialization at $p=1$, as a polynomial of $c^2$, has only the two conjugate roots of $K(Y,1)$, by the directions of the branches. Rational coefficients force equal multiplicities, so the top form is $K(c^2,p)^k$ with $n=4k$. The coefficient of $c^{n-2}$ in $f_p(c,0)$ is consequently $ku$, nonzero under the trace hypothesis. This contradiction proves that one integral coordinate has pole degree at least $m$ on every relevant curve. For constant $p$ the curve, if nonconstant in $c$, already has direction $[1:0]$ at a pole of $c$.

We obtain $\delta_{1,H}\le W/m$, tending to $\beta$, and $\delta_{2,H}\le\sqrt{W/(4m)}$, tending to $\sqrt\beta/2$. Since $\beta\le\sqrt\beta/2$ for $0\le\beta\le1/4$, the affine theorem in scale $H=X^2$ gives the claimed exponent. For completeness, without the trace hypothesis and for all curves of projected ordinary degree $e<8$ in $(c,p)$, the constant coefficient $f(c,0)$ and $h(c)$ are coprime or the curve is $p=0$. Every observed $p$ divides their fixed resultant. The interpolation and divisor argument above makes this $H^{o(1)}$ uniformly for moving equations. On curves of degree at least eight, both coordinates have weight at most one, giving $\delta_{1,H}\le1/8$. The resulting weaker all-quadratic bound is the one stated above.

**Fixed algebraic additive corrections.** If the trace is nonzero, for each fixed real algebraic $\lambda$ and each $\gamma>0$, only finitely many central hits satisfy $|Y-\alpha p-\lambda|\le p^{-\gamma}$. Write $z=Y-\alpha p$ bounded. The construction gives $F_{m,b}=p L_{m,b}(z)+O(1)$, uniformly on bounded $z$, with polynomial $L_{m,b}$ over $\mathbb Q(\alpha)$. This follows by expanding each $K^{(n-m-1)_+}$ at $\alpha p+z$; the $(n-m-1)$-st order supplies the possible term linear in $p$. For one of the two top forms its last factor is nonzero at $[\alpha:1]$, so $L_{m,b}$ has degree exactly $m-1$. All other homogeneous degrees contribute lower $z$-degree. The functions therefore have leading polynomials of unbounded degree. Impose $J\gamma>1$ vanishing Taylor coefficients at $\lambda$ on the rational span of all the $F_{m,b}$. This again has finite rational codimension and gives functions taking only finitely many values on the putative sequence. On any fixed curve containing infinitely many of its rational points each would be constant, contradicting the preceding unbounded pole degrees. Non-rational components cannot contain infinitely many rational points since intersecting a distinct conjugate is finite.

**A growing set of quadratic irrational coefficients.** Let $aY^2+bYp+ep^2$ run over primitive irreducible integral forms with $0<|a|\le H^\eta$, $|b|,|e|\le H^\eta$, $b\ne0$, and a root $\alpha$ of the specialization at $p=1$ in a fixed positive compact interval. The constants for the graphs and their arithmetic coordinates can be bounded uniformly. Assign formal weights $1,2,1,0$ to $u=b/a,v=e/a,Y,p$ in the construction of $N$. The top form has weight at most $2m$, including either rational constant $0,1$ for its final $p^2$ coefficient. Lifting a leading monomial using $g(Y)$ of degree four does not increase this weight. Remainder computation modulo the monic $K(Y,1)^r$ also preserves the upper weight. Therefore $N_n=K^r S_n$, $r=(n-m-1)_+$, where all coefficients of $S_n$ are integer polynomials in $u,v$ of ordinary degree at most $2m-2r$. This follows by homogeneous division in $Y$ and homogenization with the weight-zero $p$. Consequently $a^{2m}N_n=(aK)^r(a^{2m-r}S_n)$, where the second factor has integer coefficients of size $O_m(H^{\eta(2m-r)})$. The first quadratic factor satisfies $|aK|\ll H^{1+\beta+\eta}$ since $|a\alpha'|\le |b|+|a\alpha|$ for the conjugate root. Multiplication by $a^{2m}$ clears all denominators and supplies integer coordinates of weight at most $1+m(\beta+2\eta)$ at each admissible slope. The geometric pole bound holds uniformly, including when $|b/a|$ is small but nonzero. Put $\rho=\beta+2\eta\le1/4$. The per-slope exponent in $X$ is at most $2\sqrt\rho+\epsilon$, by the same surface and curve proof; the finite degree of the varieties depends only on the chosen $m$. There are $O(H^{3\eta})$ forms and at most two eligible roots each. The combined count is
$$
 O(X^{6\eta+2\sqrt{\beta+2\eta}+\epsilon}).
$$
For instance, $\eta=1/50,\beta=1/10$ gives $O(X^{0.869})$ across the entire indicated set of quadratic slopes. As in the rational case, this remains a statement about a collection of narrow windows, and it does not count all isolated square primes in the central dyad.

## A simultaneous real and prime-adic cut for arbitrary moving slopes

The next bound is uniform even when the real number $\alpha$ varies with $X$ in a fixed positive compact interval. Write $H=X^2$, $Y=c^2$, $P=p\asymp H$, and fix $-1/8\le\beta<1/2$. Let
$$
 D_2=\tfrac34-\sqrt{(1-\beta)/2}.
$$
The number of incidences satisfying $|Y-\alpha P|\le C H^\beta$ is
$$
 O_{\epsilon,C,\beta}(X^{2(D_2+\max(D_2,1/8))+\epsilon}),
$$
with dependence also on the fixed compact intervals. At width $X^{-1/4}$ the exponent is $1/4+\epsilon$. At bounded width it is $0.33578644\ldots+\epsilon$, at width $X^{1/2}$ it is $0.55051026\ldots+\epsilon$, and at width $X^{0.98}$ it is $0.98009902\ldots+\epsilon$. A single estimate holds for every real centre, including transcendental centres, without approximating the centre by a rational. Adding the bounds over enough centres to cover the full central shell gives no density saving.

**Integral evaluation space.** Put $g(Y)=h(c)$, $M=g(Y)/P^2$. The fixed surface $MP^2=h(c)$ is irreducible, with function field $\mathbb Q(c,P)$. Fix a large even $m$. For $m\le n\le2m$, include the numerators
$$
 E_{n,i}=P^i g(Y)^{r_i}Y^{n-i-4r_i},\qquad
 r_i=\max(0,\lceil(m-i)/2\rceil),
$$
for $0\le i\le n$ with $i+4r_i\le n$. Each $P^{-m}E_{n,i}$ equals the integral coordinate polynomial $P^{i+2r_i-m}M^{r_i}Y^{n-i-4r_i}$. Their top binary monomials $P^iY^{n-i}$ are distinct, proving linear independence by descending degree. At $n=m$ there is one, and at $n=m+j$ for $1\le j\le m$ there are $2j$: there are $j+1$ indices $i\ge m$, then one for each positive even $m-i\le j$ and one for each positive odd $m-i\le j-2$. Thus the real numerator space $V_m$ has dimension $L=m^2+m+1$. Take both these columns and their products by $c$; the two spaces are independent by parity in $c$.

**An archimedean bound for the full determinant.** Let $a=1-\beta$ and $-m\le w\le m$. In $V_m$ impose on the degree-$n$ homogeneous part of the numerator, for every $0\le n\le2m$, vanishing at $[\alpha:1]$ to order
$$
 s_n=\max(0,\lceil(n-m-w)/a\rceil).
$$
These are real linear conditions, with total number bounded above by
$$
 C(w)\le (m-w)^2/(2a)+O(m+1)
$$
uniformly in $w$. This follows by summing the arithmetic progression and bounding each ceiling by one extra. Superfluous conditions, including any from a zero homogeneous part, can be kept for this upper bound. The subspaces form an increasing filtration in $w$. For unit coefficient vectors in the original $E$ basis, all homogeneous polynomials and their derivatives on the prescribed compact interval have bounded size in terms of $m$ and the fixed data. Since $|Y/P-\alpha|\ll H^{-a}$, the divided numerator on the observed strip has absolute value $O_m(H^w)$. This also holds for negative $w$: only the real columns used in the absolute-value bound have been changed.

Take an orthonormal basis adapted to the filtration relative to the original coefficient vectors. Its $k$-th weight in increasing order may be taken at most
$$
 m-\sqrt{2a(L-k)}+O(\sqrt m),\qquad 1\le k\le L .
$$
Indeed, once $C(w)\le L-k$ the corresponding space has dimension at least $k$. Taking $w$ a sufficiently large constant times $\sqrt m$ above the displayed main term absorbs the $O(m)$ error even near the endpoints, with $w=m$ always allowed. The least needed weight lies above $-m$ for large $m$. Summing yields mean weight at most $m-(2/3)m\sqrt{2a}+o(m)$. Duplicating the basis with the factor $c$ adds only $1/2$ to each duplicated weight in scale $H$. This real orthogonal change has determinant of modulus one, including when $\alpha$ depends on $H$. The determinant of the evaluations of all $2L$ original integral functions therefore has the same absolute value bound. The integer determinant and its prime-adic estimates are always taken in the original basis.

The same bound permits the strip $|P-Ac^2-Bc-E|\le C H^\beta$ with all three real coefficients varying in fixed compact sets. A direct coefficient argument proves this generalization and gives a second derivation of the real filtration. In the doubled numerator space of dimension $2L$, substitute $P=Z+Ac^2+Bc+E$. Its weighted degree in $(c,Z)$ with weights $(1/2,1)$ is at most $2m+1/2$. Impose vanishing of every coefficient of $c^iZ^k$ for which $i/2+\beta k-m>w$. For a given $k$, the number of such indices is at most $\max(0,2(m-w+1/2-(1-\beta)k)+1)$ using the total degree upper bound. Summing over $k$ gives at most $(m-w)^2/(1-\beta)+O(m)$ linear conditions. The denominator remains the original $P^m\asymp H^m$. On the strip, every surviving term is $O_m(H^w)$ uniformly for unit coefficient vectors. The adapted orthonormal basis of this doubled space now has mean weight at most $m-(2/3)m\sqrt{2(1-\beta)}+o(m)$ by the same quantile calculation. An $O(1)$ adjustment at the upper endpoint handles the extra $1/2$ in total degree. This proof includes the original ratio statement by taking $A=1/\alpha$, $B=E=0$.

**The local cut and the count.** In a simultaneous residue class of smooth patches, any integer polynomial in the coordinates has an integral power-series expansion in the local parameters at each good prime. Section 3 of the cited affine theorem therefore gives the lower valuation $s_2(2L)$ for the integer determinant at each such prime, where $s_2(K)$ is the sum of the first $K$ monomial degrees in two variables, with multiplicity. Since $s_2(2L)=(8/3)m^3+O(m^2)$, the sum of all the real evaluation weights divided by this valuation is at most
$$
 \frac{2L(m-(2/3)m\sqrt{2a}+o(m))}{(8/3)m^3+O(m^2)}
   = D_2+o(1).
$$
Given any slack, first choose the even $m$ sufficiently large. A product of good primes exceeding $H^{D_2+\text{slack}}$ then forces the integral determinant to vanish for all sufficiently large $H$. Rank deficiency in the original integral evaluation basis gives a rational polynomial vanishing on the entire residue class and nonzero on the surface, of bounded degree independent of $\alpha,H$. This proves the top-dimensional residue-cut lemma with that threshold, directly replacing only its archimedean estimate. All three original coordinates have polynomial size in $H$. The source's adaptive patch, deletion and counting-tree proof uses this lemma only through the existence of a bounded-degree cut; its full-class evaluation kernels are still rational and unchanged in definition. [Section 3, especially the simultaneous residue-class cut and adaptive tree](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

At dimension one the ordinary bound in the $(c,P)$ projection gives $D_1=1/8$ for curves of projected degree at least eight: both coordinates have weight at most one, and a plane curve of degree $e$ has $eT+O_e(1)$ independent coordinate polynomials of degree at most $T$. Projection is injective on the open $P\ne0$ of the surface. If a rationally defined projection curve has degree $e\le7$, then its primitive irreducible equation $f$ has $f(c,0)$ nonzero and coprime to $h$, apart from the excluded curve $P=0$. Each observed $P$ divides the fixed nonzero integer $\operatorname{Res}_c(f(c,0),h(c))$. Once the curve has more than $e^2$ projected observations, the interpolation-by-minors argument above bounds that integer by a fixed power of $H$, uniformly over the curve. It has $H^{o(1)}$ divisors. Each central $P$ costs $H^{o(1)}$ possibilities for $c$ by the preceding Hensel argument. Constant projected coordinates and the absent $P=0$ fibres are covered by the same stopping rule. Thus the tree exponents are $D_2$ and $\max(D_2,D_1)$ in scale $H$, giving the stated result in scale $X$. This uses the published-in-repository proof's determinant and adaptive-tree argument with a new top-dimensional archimedean input. The mixed cut is not itself a quoted theorem from that source.


**A necessary spread of unstructured hits.** If the central shell contains $\gg X$ incidences along an unbounded sequence of $X$, divide the ratio axis for $(c^2-8)/P$ into bins of length $X^{-2}$. Incidences in one bin lie in a bounded-width strip because $P\asymp X^2$ and the shift by eight is bounded. The $\beta=0$ estimate implies that the number of occupied bins is
$$
 \gg_\epsilon X^{\sqrt{2}-3/4-\epsilon}.
$$
More generally, suppose all ratios in a prescribed compact set $K$ are counted. The upper box dimension of $K$ is $\limsup_{\rho\downarrow0}\log N_K(\rho)/\log(1/\rho)$, using the least number of intervals of length $\rho$ that cover it. If this dimension is strictly smaller than $\sqrt2/2-3/8=0.33210678\ldots$, choosing $\rho=X^{-2}$ and applying the uniform bound to each interval gives $O(X^{1-\delta_K})$ incidences for some $\delta_K>0$. No distribution or limiting law for these ratios is assumed or established.


At the finer resolution $X^{-9/4}$ use the full parabola estimate with $A=1/\alpha$, $B=0$ and $E=-8/\alpha$ at the bin centre. This is necessary because the unscaled width is now smaller than the shift by eight. The $\beta=-1/8$ bound charges $O(X^{1/4+\epsilon})$ incidences per occupied bin. Thus $\gg X$ incidences require $\gg_\epsilon X^{3/4-\epsilon}$ occupied bins at this resolution and **every compact ratio set of upper box dimension strictly smaller than $1/3$ contributes $O(X^{1-\delta_K})$**. For $-1\le\beta<-1/8$ the archimedean determinant exponent becomes strictly negative. The quantile estimate still applies (its lower endpoint is at least $-m-O(1)$), and the determinant is an integer of absolute value below one for sufficiently large fixed $m$ and then large $X$. All hits in a single such real strip lie on a rational polynomial cut of bounded degree even before taking simultaneous residue classes. The curve bound alone then gives $O(X^{1/4+\epsilon})$.

## A sharper bounded-width real cut

For arbitrary moving $\alpha$ in a fixed positive compact interval and a bounded real translation $E$, write $Z=Y-\alpha P-E$. In $|Z|\ll H^\beta$ with $-1/8\le\beta\le0$, the preceding exponent in $X$ improves to
$$
 \frac{1+2\beta}{3}+\epsilon .
$$
In particular, each bounded-width interval costs $O(X^{1/3+\epsilon})$. A shell with $\gg X$ hits needs $\gg_\epsilon X^{2/3-\epsilon}$ occupied ratio bins of length $X^{-2}$. These improved rates for translations and ratio slopes do not require the coefficient $\alpha$ to be algebraic. The same upper-box-dimension cutoff $1/3$ applies directly to the ratios $p/c^2$: on a compact positive interval inversion is bi-Lipschitz, and the unshifted strip counts $c^2/p$.

Replace $g(Z)$ below by $g(Z+E)$ when taking the translation, and form the real polynomial numerator
$$
 S=g(Z+E)+\alpha P g'(Z+E).
$$
Taylor's formula at $Y$ gives $S=g(Y)+P^2 B(Y,P)$ with polynomial $B$ of bounded coefficients. On the given strip $S/P^2=O(H^{-1})$. For every $0\le t\le m/2$ multiplication by $S^t$ injects $V_{m-2t}$ into $V_m$. To see this, the numerator cutoff remains $4t+2(m-2t)=2m$ and $S$ belongs to the ideal $(P^2,g(Y))$. The space $V_m$ consists of *all* elements of the power $(P^2,g(Y))^{m/2}$ having degree at most $2m$: the coefficient of $P^i$ must be divisible by $g(Y)^{r_i}$, which gives exactly the displayed basis. Division by $P^m$ shifts the archimedean weight by at most $-t$. Multiplication is used only to exhibit subspaces of the real filtration; the full integer evaluation basis continues to control divisibility. Concretely, the filtration is defined by the required vanishings of the homogeneous components, or equivalently by the absence of the monomials above the prescribed bound after putting $Y=Z+\alpha P+E$. Each term in $S/P^2$ has weight at most $-1$ when $\beta\le0$. Bounded translation may be incorporated by using the latter monomial filtration directly.

With $a=1-\beta$, $v=w/m$, $x=t/m$, this gives a lower bound for the fraction of $V_m$ of weight at most $w$,
$$
 (1-2x)^2-\frac{(1-v-3x)^2}{2a}-o(1).
$$
This is the earlier rank bound applied at order $m-2t$ and cutoff $w+t$, clipping the positive-part codimension at zero if necessary. Integral rounding of $t$ costs $O(m)$ conditions, uniformly. For $1\le a<9/8$ put $v_*=1-4a/3$. For $-1/2\le v\le v_*$ take $x=(3(1-v)-4a)/(9-8a)$, which decreases from $1/2$ to zero. This yields $4(v+1/2)^2/(9-8a)$. For $v_*\le v\le1$ take $x=0$ to obtain $1-(1-v)^2/(2a)$. These exponents give a rank bound even if further special linear dependencies occur. Integrating the two resulting lower distribution functions over $[-1/2,1]$ and subtracting from $1$ gives the normalized mean weight bound $(9-8a)/18+o(1)$. We may take the lower integration endpoint to be $-1/2$ even if there are additional smaller weights, since ignoring them only increases the mean bound. The Riemann sum errors are $o(1)$ for fixed $a$. The surface cut parameter is consequently at most $(9-8a)/24=(1+8\beta)/24$; the curve parameter remains $1/8$. The endpoint $a=9/8$ follows from the preceding section. At all these ratio resolutions the occupied-bin count for $\gg X$ incidences is at least the inverse bin width to the power $1/3-o(1)$.

For $0\le\beta\le1/9$ the same argument gives the slight improvement $D_2\le(1+9\beta)/24$ in the slope-and-translation strip. Indeed the monomials of $S/P^2$ have weight at most $b=3\beta-1$. The preceding rank expression has $1-v-(2-b)x$ in place of $1-v-3x$. The improved lower tail starts at $v=b/2=1-3a/2$ and ends at $v_*=-1/3$; its rank fraction is $4(v-b/2)^2/(9a^2-8a)$, obtained by maximizing the same quadratic in $x$. Integration gives mean $(10-9a)/18$. At $\beta=1/9$ the original bound supplies the endpoint.

**Moving parabolas with growing lower coefficients.** A separate consequence of the full-space archimedean cut allows $|B|\ll H^\gamma$, $|E|\ll H^{2\gamma}$ in $|P-Ac^2-Bc-E|\ll H^\beta$, with $A$ in a fixed compact set. Take $0\le\gamma<1/2$ and $-1\le\beta'=(\beta-2\gamma)/(1-2\gamma)\le1/2$. After the substitution $P=Z+Ac^2+Bc+E$, the coefficient of $c^i Z^k$ in a doubled numerator is at most $O_m(H^{\gamma(4m+1-i-2k)})$ for unit vectors in the original coefficient basis. Indeed the formal weights of $B,E,c,Z$ are $1,2,1,2$, and their total is at most $4m+1$. Thus each term divided by $P^m$ costs at most
$$
 H^{2\gamma m+(1-2\gamma)(i/2+\beta' k-m)+O(1)}.
$$
Applying the same real linear vanishings at parameter $\beta'$ and averaging gives
$$
 D_2\le\max\big(0,\tfrac34-\sqrt{(1-2\gamma)(1-\beta)/2}\big)
$$
in scale $H$, including the regime where the weighted mean at $\beta'$ before rescaling is negative. The curve bound and running maxima are unchanged. For example $\beta=0$ and $\gamma=1/5$ permit a coefficient of $c$ of size $O(X^{2/5})$ and a constant coefficient of size $O(X^{4/5})$ around a prescribed moving parabola, with at most $O(X^{0.810})$ hits within bounded additive distance of that parabola.
