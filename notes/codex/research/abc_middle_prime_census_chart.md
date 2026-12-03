# Exact thin-chart census and effective gaps at the unit ratio

3 December 2026. Let $h(c)=g(c^2)$ with $g(u)=u^4-32u^3+160u^2-256u+128$. This note treats **thin** regions around $p=(A/B)c^2$ for fixed positive coprime integers $A,B$. The [full-cell census](abc_middle_prime_census.md) uses a separate algorithm.

## A factorization in the displacement coordinate

Put $x=Bp-Ac^2+8A$ and

$$
 C_A(x)= A^4 g(8-x/A)=x^4-224A^2x^2+1792A^3x-3968A^4.
$$

Taylor expansion of $g$ gives the exact polynomial congruence

$$
 A^4 h(c)\equiv C_A(x)-Bp C_A'(x)\pmod {p^2}.
$$

In particular $p$ must divide $C_A(x)$ even to divide $h(c)$. For a finite displacement strip $|x|\le R$, enumerate these $2R+1$ integers, factor $|C_A(x)|$, and retain only prime factors $p$ for which $(Bp+8A-x)/A$ is a perfect square in the given odd input interval. Then evaluate $h(c)\bmod p^2$ exactly. The work is governed by displacement width rather than by the prime heights. The method is complete for the specified $A,B,R$ and input interval, including when a prime divides $A$, since the last test uses $h(c)$ itself. The implementation first restricts $x\bmod 32$ using $p\equiv\pm1\pmod {32}$ and odd $c$, then skips an $x$ if $|C_A(x)|$ is smaller than the minimum positive prime permitted by the lower input endpoint. For $A=B=1$ the residue restriction is $x\equiv0,6\pmod8$. There are no integer zeros of $C_A$: its scaled argument would give a rational root of the quartic $g$, which has four conjugate roots in the conductor-16 subfield.

With $A=B=1$, $|x|\le100000$ and $1000<c\le10^7$, the exact scan factored 49,984 quartics after both checks and found five mod-$p$ incidences, all of valuation one. The complete result is below. This strip reaches prime heights up to $10^{14}+10^5$, with rapidly decreasing relative width as $c$ grows. As a positive control, the chart $A=1,B=383$, $|x|\le5$, $100<c\le120$ recovered $(p,c,x)=(31,109,0)$ with $p^2\mid h(c)$.

| $c$ | $p$ | $x$ | $h(c)/p\bmod p$ |
|---:|---:|---:|---:|
| 1845 | 3350527 | −53490 | 2919648 |
| 1555 | 2409983 | −8034 | 894819 |
| 3841 | 14763487 | 10214 | 5697086 |
| 1525 | 2354591 | 28974 | 214484 |
| 1177 | 1481153 | 95832 | 1280308 |

The mod-$p$ candidate list on the overlapping interval $1000<c\le8192$ also matched a complete seed-driven factorization of all octics in that finite interval.

## Explicit excluded windows for the unit chart

Take $A=B=1$, $x=p-c^2+8$ and $C=C_1$. For any positive integer $p$ with $p^2\mid h(c)$, not necessarily prime, the integers

$$
 d=C/p,\qquad s=C/p^2-C'/p
$$

are well defined by the preceding congruence. For odd $c$ this also forces odd $p$. We use polynomial expressions in $x,d,s$ to certify the following regions as empty:

| Odd input height | Displacement restriction |
|---|---|
| $c\ge2^{10}$ | $|x|\le c^{4/5}/16$ |
| $c\ge2^{20}$ | $|x|\le c^{4/5}/4$ |
| $c\ge2^{28}$ | $|x|\le c^{6/7}/64$ |
| $c\ge2^{40}$ | $|x|\le c^{9/10}/256$ |
| $2^{20}\le c\le2^{120}$ | $|x|\le c/4096$ |

In these regions $p=c^2+x-8\ge c^2/2$. For the first two, the integer $xs+4d$ equals $xC/p^2+(4C-xC')/p$, with $4C-xC'=-64D_0$ and $D_0=7(x-6)^2-4$. The absolute bounds from the coefficients are below $0.414$ and $0.223$, respectively, so this integer is zero. Then $64pD_0=xC$. An exact Bézout identity is

$$
 (138572-25725x)xC+(3675x^4+24304x^3-661752x^2+2217824x+1984)D_0=2^9 31^2.
$$

Consequently $D_0(x)$ is a signed divisor of the constant on the right. Testing these divisors in $7(x-6)^2-4$ leaves just $x=0,6,12$, none of which gives a positive integer $p=xC/(64D_0)$.

For the third restriction use two integer expressions

$$
 \begin{aligned}
 P&=s^2-(16x^2-1792)s-64xd,\\
 Q&=xs^2+8ds+(16x^3-3584x+21504)s+(64x^2-7168)d.
 \end{aligned}
$$

With $t=1/p$, their coefficient degrees in $t^1,t^2,t^3,t^4$ are $(2,4,7,8)$ and $(2,4,6,9)$. The exact absolute bounds in the stated region are below $0.165$ and $0.485$. Thus both vanish. The resultant in $p$ of $p^4P,p^4Q$ is $-2^{35}C(x)^8(961x^2-12348x+37044)$, nonzero at every integer $x$. The quadratic discriminant $10{,}075{,}968$ lies strictly between consecutive squares. The valuations of $C(x)$ at 2 are 0 for odd $x$, 4 for $x\equiv2\pmod4$ and 7 for $x\equiv0\pmod4$.

The last two restrictions use the two degree-six expressions recorded in `abc_middle_prime_census_chart_verify.py`. Their coefficient degrees after substituting $d=Ct$ and $s=Ct^2-C't$ satisfy $9i<20j$ at every term $x^it^j$. The expressions are divisible by $2^{13}$ because $x$ is even and both $d,s$ are divisible by 16. After this normalization the coefficient bounds are below $0.045,0.651$ for the $9/10$ width, and below $0.047,0.686$ over the finite linear-width range. Again both integers must vanish. Their resultant, after clearing $p^6$, is a nonzero constant times

$$
 C(x)^{18}(3024568512x^4-61452884304x^3+423682657923x^2
          -1084925427544x+642982412864).
$$

The second factor has no root modulo 5. Therefore integer $x$ cannot make the resultant vanish.


The $9/10$ gap can be made effective for any fixed rational center. Use $X_0=x/A$, $P_0=(B/A)p$, $d_0=C_1(X_0)/P_0=d_A/(A^3B)$ and $s_0=C_1(X_0)/P_0^2-C_1'(X_0)/P_0=s_A/(A^2B^2)$, where $d_A=C_A/p$ and $s_A=C_A/p^2-BC_A'/p$ are integers. The two sixth-order readouts take values in $(A^7 B^6)^{-1}\mathbb Z$. Their monomials all satisfy $9i<20j$, so for any fixed $K$ they become smaller than $1/(A^7B^6)$ once $c$ exceeds a computable threshold on $|x|\le Kc^{9/10}$. They then vanish. The resultant factors have no rational roots. For the last quartic factor the leading coefficient is a unit modulo 5, so a rational root in lowest terms could reduce modulo 5 and would contradict the finite check there.

The verifier expands the integer readouts, computes the Sylvester determinants by exact Bareiss elimination, and checks resultant identities by evaluating at sufficiently many integer $x$. The interpolation degree bounds are 51 for the two cubics and 130 for the two quintics. It also checks the divisibility and coefficient bounds with rational arithmetic. The excluded windows are narrow strips within the critical prime region. They do not control the full dyadic cell.


## Optional wider effective chart

The additional script `abc_middle_prime_census_chart_search.py` constructs two integer readouts at degree 12 in $t$ with all monomials $x^it^j$ satisfying $19i<40j$. It forms them by taking a rational nullspace after triangular division of leading $t$ coefficients by $C^{\lceil j/2\rceil}$, using the elementary generators $s^{j/2}$ at even degree and $d s^{(j-1)/2}$ at odd degree. It then verifies the claimed shape by expanding the resulting integer expressions. For the selected pair, Sylvester determinants after clearing $p^{12}$ have residues $1,2,2$ modulo 3 at $x=0,1,2$. Hence no integer $x,p$ is a simultaneous zero. The coefficient bounds in $c\ge2^{780}$, $|x|\le c^{19/20}$ are below $0.406$ and $0.283$, forcing simultaneous vanishing there and proving a further effective gap. The large threshold is separate from the smaller certified windows above. Only this search script needs SymPy. The recorded replay used SymPy 1.14.0.

```sh
python3 -B abc_middle_prime_census_chart_verify.py
python3 -B abc_middle_prime_census_chart_search.py
python3 -B abc_middle_prime_census.py chart 1 1 100000 1000 10000000
python3 -B abc_middle_prime_census.py chart 1 383 5 100 120
```
