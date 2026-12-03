# Perfect powers at every depth on rows with total a power of three

Fix $s\ge2$ and let $c_0=3^s$. Choose $1\le a<c_0$ with $3\nmid a$
uniformly and put $b=c_0-a$. These are precisely the ordered primitive
positive starts in this row. Every such pair has opposite parity. Write
$d_0=a-b$, $c_{j+1}=c_j^2$ and $d_{j+1}=c_j^2-2d_j^2$ as in v5.
A proper power here is an integer $y^m$, $y\ge2$, $m\ge2$.

**Row theorem.** As $s\to\infty$ the proportion of these starts for which
*no* $|d_j|$ is a proper power, simultaneously for all $j\ge0$, tends
to one. The exceptional set is a union over all exponents and all
depths before taking the limit in $s$. This is a result about whole
layers being powers. Repeated primes inside individual layers can
still occur. The modular argument below gives no effective speed of convergence. A separate application of published superelliptic bounds gives the exceptional proportion asymptotic to $3^{-s/2}$ and uniform exclusion at positive depths for large rows. [Effective proof for arbitrary fixed prime support](abc_transfer_smooth_support_powers.md)

**Explicit family.** For every $s\ge2$ the start
$((3^s-7)/2,(3^s+7)/2,3^s)$ also has this property. This includes
$(1,8,9)$. The proof of this family uses the congruence arguments in
the companion research note; it does not follow by selecting a single
point from a density-one set. [Fixed-orbit and fixed-gap proofs](abc_fixed_seed_audit.md)

## A finite bound on the possible exponents on most starts

Let $j\ge1$. Put $H=c_{j-1}$, $D=d_{j-1}$, $d=d_j$. Then $d=H^2-2D^2$.
The support lemma in v5 gives coprimality with $3$ and with the preceding
layer. One also sees by induction that $d\equiv7\bmod8$ and
$d\equiv1\bmod3$. This excludes $|d|=1$ and either sign of a square.
For an odd prime exponent $q$, a power $|d|=|y|^q$ gives $d=y^q$ with
a signed integer $y$ and $|y|>1$. [v5, §2](../../../paper/main-v5.tex)

If $q\ge11$ and $q\mid s$, $H^2$ is a $q$-th power. The equation
$H^2+(-y)^q=2D^2$ violates Bennett–Skinner Theorem 1.1 at $(n,C)=(q,2)$.
The bases are nonzero and coprime to one another and to $D$. They
cannot be equal since their absolute values are coprime and $|y|>1$.
If $q\nmid s$, write $s2^j=kq+r,\ 0<r<q$. The same equation is
$3^r(3^k)^q+(-y)^q=2D^2$. The pairwise coprimality of $3^{r+k},-y,2D$,
odd bases, squarefree coefficient 2, and $|3^ky|>1$ give case (ii)
of Bennett–Skinner. The residual representation of
\[
 E_{H,D}:Y^2=X^3+4DX^2-2dX
\]
must arise from a newform of weight two, exact level 768 and trivial
character. Indeed the factor at two in their formula is $2^6\cdot2^2$
and the odd coefficient support contributes 3. Here $q\nmid 2\cdot3$.
No choice of $j,s$ changes this level. At each prime of good reduction
$\ell\nmid768q$ one has the Frobenius trace congruence with that form
at a prime of its coefficient field above $q$. [Bennett–Skinner, Theorem 1.1 and §§2–3](https://personal.math.ubc.ca/~bennett/BS.pdf)

Let $P_\ell(X)\in\mathbb Z[X]$ be the characteristic polynomial of $T_\ell$
on this 16-dimensional newspace. Its roots are the eigenvalues with all
their field embeddings. Define the two comparison curves over $\mathbb Q$:
\[
 E_0:Y^2=X^3-2X,\qquad E_*:Y^2=X^3-4X^2+2X.
\]
Both have good reduction away from 2. At 7, both traces are zero by
counting points. The finite computation, reproduced using modular
forms and independently modular symbols of signs $+1,-1$, gives
\[
 P_7(X)=(X^2-4)^2(X^2-16)^2(X^2-8)^2(X^2-12)^2,\quad
 P_7(0)=2^{22}3^2.
\]
In particular $P_7(0)\ne0\bmod11$. [Hecke verifier](abc_fixed_seed_powers.py) ·
[PARI modular-symbol operations](https://pari.math.u-bordeaux.fr/dochtml/html/Modular_symbols.html#msnew)

There is a positive-density set $\mathcal L$ of primes $\ell\nmid 66$ at
which the two curve traces vanish modulo 11 and $P_\ell(0)$ is a unit
modulo 11. To see this, take the finite Galois extension cut out jointly
by the two elliptic mod-11 representations and by all the level-768
newform residual representations at all coefficient primes over 11,
including the conjugate systems. These representations have finite
image, and 7 is unramified in all of them. Chebotarev gives a
positive-density set with the conjugacy class of $\mathrm{Frob}_7$.
For the newforms each residual trace at 7 is nonzero since their product
is $P_7(0)$; these traces are preserved at the selected primes.
This argument needs no independence between the representations.
[Residual representations and their traces, Bennett–Skinner §3](https://personal.math.ubc.ca/~bennett/BS.pdf#page=9) ·
[Chebotarev density theorem, Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

For each $\ell\in\mathcal L$ the following is a nonzero integer:
\[
 N_\ell=\ell\prod_{E\in\{E_0,E_*\}}\ \prod_{\sigma=\pm1}
                         P_\ell(\sigma a_\ell(E)).
\]
Indeed every factor except $\ell$ is congruent to $P_\ell(0)\bmod11$.
Suppose now that $\ell\mid d_0$. The normalized starting difference
$d_0/c_0$ is zero modulo $\ell$. Its iteration is $t\mapsto1-2t^2$,
so the only ensuing values are $1,-1,-1,\ldots$. Thus at every $j\ge1$:
if $D/H=0\bmod\ell$, the Frey curve reduces to a quadratic twist of
$E_0$ by $H$; for $D/H=-1$ it is a twist of $E_*$ by $H$; for
$D/H=+1$ it is a twist of $E_*$ by $-H$. The unit factors give good
reduction. Its trace is one of the four integers tested in $N_\ell$.
A possible $q\ge11$ with $q\nmid s$ must divide $N_\ell$: for $q=\ell$
this holds by definition, for $q\ne\ell$ it follows by evaluating the
monic Hecke polynomial at the integer trace and reducing modulo a
coefficient prime over $q$. This produces one finite exponent list
per auxiliary prime, valid for *all* layers after the start.

For any $\epsilon>0$, take a finite set $B\subset\mathcal L$ such that
$\prod_{\ell\in B}(1-1/\ell)<\epsilon$. It exists since the reciprocal
sum over a positive-density set of primes diverges. As $s\to\infty$,
the fraction of starts missing $\ell\mid d_0$ for every $\ell\in B$
tends to precisely that product. For fixed $\ell$, $2a-c_0=0$ picks out
one class modulo $\ell$ and $3\nmid a$ is independent by CRT. The actual
class can vary with $s$: the counting error for fixed moduli is uniform
in the choice of classes. For the other starts, the possible prime
exponents at any depth $j\ge1$ lie in the **fixed finite** union of
$\{2,3,5,7\}$ and the prime divisors of $\prod_{\ell\in B}N_\ell$.

## Removing each fixed exponent uniformly in depth

For every fixed odd prime $q$ there is a positive-density set of primes
$\ell$ such that $\ell\equiv1\bmod q$, 3 is a $q$-th power modulo $\ell$
and 2 is not. Indeed $K=\mathbb Q(\zeta_q,\sqrt[q]{3})$ is the splitting
field of $T^q-3$ and is unramified at 2, since its polynomial
discriminant is odd. Hence 2 has valuation one in $K$ at primes above
2 and cannot be a $q$-th power there. The extension $K(\sqrt[q]{2})/K$
is cyclic of order $q$, and the extension over $\mathbb Q$ is Galois.
Take a conjugacy class of a nonidentity element fixing $K$. Its primes
split completely in $K$ and do not split in the larger field. Outside
the finite ramified set the three residue assertions follow, since
$\ell$ contains all $q$-th roots of unity in its residue field.

At such an $\ell$ prescribe $2d_0\equiv c_0\bmod\ell$. The normalized
slope $1/2$ is a fixed point of $t\mapsto1-2t^2$. Thus
$d_j\equiv c_j/2\bmod\ell$ for every $j\ge0$. This unit is not a
$q$-th power: $c_j$ is a power of 3, and 2 is a nonpower. A single
congruence excludes this exponent simultaneously at every depth.
It is one class of $a\bmod\ell$, since $4a\equiv3c_0\bmod\ell$.
The same CRT and divergent reciprocal-sum argument gives limiting
fraction zero for starts without any such witness. This step holds
for every $s$-sequence tending to infinity. Square layers were already
excluded for $j\ge1$.

Apply this argument to the **finite** list for $B$. Each exceptional
fraction has limit zero, so for $j\ge1$ the overall upper exceptional
fraction is at most $\epsilon$. The order of these choices avoids a
union bound over an infinite set of exponents. At $j=0$ the additional
exceptional fraction is $O(c_0^{-1/2}\log(2c_0))$ by counting the absolute
values of proper powers up to $c_0$; each such difference occurs at most
twice. The unit differences cost at most two further starts if one also
excludes them. Let $\epsilon\downarrow0$ to finish.

The proof uses the classical modular method and Chebotarev together
with one finite-dimensional Hecke computation. Its row statement does
not rely on either of the 2026 preprints discussed in the previous note.
No priority claim or bound on the accumulated radical defect is made.
