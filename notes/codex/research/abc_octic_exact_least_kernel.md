# The exact least squarefree kernel of the positive consecutive-seed octic

Research result, 3 December 2026, baseline `cc5a89c3caaa79d634b7097625a6764c3d2f25e2`. For every odd integer \(c\ge7\),
\[
 \operatorname{sf}(h(c))\ge d_*=2\,371\,777=193\cdot12\,289,
 \qquad h(c)=c^8-32c^6+160c^4-256c^2+128.
\]
Here \(\operatorname{sf}\) retains precisely the primes of odd valuation. Equality occurs at \(c=7\), where \(h(7)=d_*\). This is a finite oriented descent certificate plus a square-gap argument for kernel one.

It follows that there cannot be **two** primes \(p,q\ge c^2/d_*^{1/4}\) whose squares divide \(h(c)\), allowing a repeated prime when its fourth power divides. Indeed \(h(c)=d_c y^2<c^8\), and \(pq\mid y\) would give \(h(c)\ge d_*(pq)^2\ge c^8\). The denominator \(d_*^{1/4}\) is approximately 39.24357. The isolated occurrence of just one such prime square remains possible.

## Finite proof

Use the previously established octic descent in \(K=\mathbf Q(\zeta_{32})^+\), \(a=2\cos(\pi/16)\), \(\theta=2/a\), \(\sigma(a)=a^3-3a\). Its integral basis is \(1,a,\ldots,a^7\). The field has class number one and every totally positive unit is a square. Thus for odd \(c\ge7\), \(c-\theta=\beta\gamma^2\), where \(\beta\) is the product of one selected totally positive prime generator over each prime dividing \(d_c\). Each odd prime dividing \(h(c)\) is \(\pm1\bmod32\); it occurs in exactly one of the eight prime ideals over it. Consequently \(y\equiv\pm1\bmod32\) and \(d_c\equiv h(c)\equiv1\bmod32\). The cited proof includes the integral basis, field class-number and unit-signature arguments. [Original cofactor descent](abc_octic_cofactor_descent.md)

For \(q\mid d\) the eight roots \(r_i\) of the minimal polynomial \(a^8-8a^6+20a^4-16a^2+2\bmod q\) are cycled by \(r\mapsto r^3-3r\). For a proposed product of oriented generators, at one root \(r_j\) precisely its \(q\)-factor vanishes. Thus \(c\equiv2/r_j\bmod q\), and the quadratic character of \(\beta(r_i)\) for each \(i\ne j\) must equal that of \(2/r_j-2/r_i\). Checking every orientation rather than any fixed distinguished root is essential. For an auxiliary split prime \(l\nmid d\), the characters of \(\beta(r_i)\) must simultaneously match those of \(c-2/r_i\) for a single \(c\bmod l\); allow either sign at a zero. The first failing place below is computed after retaining the same orientation across all prior tests.

For the remaining dyadic test, \(\mathcal O_K/2=\mathbf F_2[a]/(a^8)\). Its squares have only even powers of \(a\). Division of the minimal polynomial by \(a\) gives \(\theta\equiv a^7\pmod2\), so \(c-\theta\equiv1+a^7\) is nonsquare. An oriented \(\beta\) that itself is a square modulo two is therefore impossible.

| Stage | Number of kernels eliminated through \(d_*\) |
|---|---:|
| Ramified cofactor places | 11,262 |
| Auxiliary 31, 97, 127, 191, 193 | 671, 250, 96, 38, 16 |
| Auxiliary 223, 257, 353, 383, 449 | 9, 4, 5, 1, 1 |
| Auxiliary 577, 991, 1439 | 1, 1, 1 |
| Dyadic | 1 |
| Survives | 1 |

There are 12,358 admissible squarefree candidates \(1<d\le d_*\). Only 1,815,361 and \(d_*\) survive the odd auxiliary places, each in one orientation. For the former the sole product reduces to \(1+a^2+a^4\bmod2\), a square, eliminating it. The surviving \(d_*\) is independently represented at \(c=7\). For \(c\ge33\), write \(v=c^4-16c^2-48\), then \(h(c)=v^2-(1792c^2+2176)\) lies strictly between \((v-1)^2\) and \(v^2\). Exact integer square roots rule out kernel one for the thirteen odd \(7\le c\le31\).

The 812-generator prefix through 65,536 gives 443 candidates and none surviving already at odd places. The full compressed certificate includes all 21,803 split primes through \(d_*\). Both use ascending power-basis coefficients. The Python verifier proves total positivity and the stated prime norm by computing the coefficients of \(\prod_i (T+\sigma_i\pi)\) by Newton's identities. Their strict positivity excludes a negative real conjugate, and the constant coefficient is the norm. It independently enumerates the split primes, squarefree products and eight cyclic orientations. Runtime uses the Python standard library. The PARI/GP generator is optional. [Portable checker](abc_octic_positive_kernel_check.py) · [Full generator certificate](abc_octic_positive_generators_2371777.txt.gz) · [65,536 prefix](abc_octic_positive_generators_65536.txt) · [PARI generator](abc_octic_positive_generators.gp)

```sh
python3 -B notes/codex/research/abc_octic_positive_kernel_check.py --bound 2371777 --generators notes/codex/research/abc_octic_positive_generators_2371777.txt.gz
```

## Why rank zero does not explain the initial cutoff

For the standard band \(X<c\le2X,\ p,q\ge X^2\), a double occurrence would give \(m=h(c)/(pq)^2<256\), supported on split primes, with \(m\equiv1\bmod32\). The possibilities are 1, 97 and 193, since the square of the smallest split prime 31 already exceeds 256. The existing quartic-character obstruction directly rules out kernels 97 and 193: each requires symbol \((2/q)_4=1\) but modular exponentiation gives \(2^{24}\equiv-1\pmod{97}\) and \(2^{48}\equiv-1\pmod{193}\). The new finite calculation extends this simpler argument to the larger band above.

For comparison, write \(g(u)=u^4-32u^3+160u^2-256u+128\). The curves \(v^2=m g(u)\) for both \(m=97,193\) have rational points and their Jacobians have rank one and torsion \(C_2\). PARI/GP `ellrank(E,3)` gave lower and upper bounds both equal to one, using the quartic invariants \(I=2560m^2,J=-229376m^3\), Jacobian \(y^2=x^3-27Ix-27J\). Their minimal models have coefficients \([0,1,0,-31363,1882497]\) and \([0,1,0,-124163,14869249]\). Rational quartic points are respectively \((-2,388)\) and \((-14/9,36284/81)\). Neither first coordinate is a square. The octic local conditions hold for both twists. Their integral obstruction is the global oriented descent. [PARI algebra and rank checks](abc_middle_prime_indices.gp)

## What equality forces at a second seed

The sole surviving orientation is realized by $7-\theta$. This element is totally positive and has squarefree norm $d_*$. Thus equality at another odd seed forces the stronger integral identity $c-\theta=(7-\theta)\gamma^2$ in $\mathcal O_K$: divide the two ideal factorizations, use principality for the square ideal and absorb the totally positive unit as a square. At both ramified cofactor primes 193 and 12,289 the zero coordinate is the same as for 7, so any other minimizing seed satisfies $c=7+2d_* k$ with $k$ a positive integer. An explicit search through $c\le10^{16}$ covered all 2,108,123,994 progression entries. Necessary square conditions at small primes left 5,384 exact integer square roots. The only solution was $c=7$. [Repeat-search script](abc_octic_minimum_repeats.py) · [Independent norm and sign verifier](abc_octic_small_kernel_independent.py)

A possible way to study unbounded $k$ is to take the product of any three conjugates of $(c-\theta)/(7-\theta)$. Its square condition gives an elliptic curve over the fixed octic field with the known point $c=7$. Effective integral points or elliptic Chabauty would require additional rank and saturation calculations; uniqueness over all positive heights has not been proved here.
