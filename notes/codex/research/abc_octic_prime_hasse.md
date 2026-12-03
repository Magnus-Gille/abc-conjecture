# Explicit Hasse failures among prime twists of the consecutive-seed octic

For primes $q\equiv1\pmod {32}$, every twist $q y^2=h(x)$ of $h=x^8-32x^6+160x^4-256x^2+128$ has points over all completions of $\mathbf Q$. Among these primes the relative upper natural density of rationally soluble twists is at most
\[
        \frac{1279454027605287821993071725}{158456325028528675187087900672}
          =0.008074490099243014\ldots .
\]
For example $193y^2=h(x)$ is everywhere locally soluble and has no rational point. These are projective rational-point statements. The stronger numerical prime bound in the cofactor descent note concerns odd integral abscissae instead. The asymptotic Hasse result for arbitrary squarefree parameters in the height-sieve note orders all admissible twists and does not imply a bound in the prime subfamily by itself.

## Global choices

Use the cyclic degree-eight field $K$, the trace generator $\alpha$, the root $\theta=2/\alpha$, and $\sigma(\alpha)=\alpha^3-3\alpha$ as in the two accompanying notes. Given a prime twist with a finite rational point, choose a primitive numerator and denominator $a,b$ with $b>0$. By evenness we may take $a\ge0$. There is an oriented ideal above $q$, with totally positive generator $\pi$, and a global unit $\epsilon$ such that $a-b\theta=\epsilon\pi\gamma^2$. The eight conjugates of $1+\alpha$ form a basis modulo unit squares, and their signatures give an isomorphism with the eight-dimensional sign space. Thus the signature of $a-b\theta$ determines $\epsilon$ modulo squares. In cyclic embedding order take $e_i=\min(3^i\bmod32,32-(3^i\bmod32))$, yielding $(1,3,9,5,15,13,7,11)$. The positive roots $2/(2\cos(\pi e_i/16))$ increase as $e_i$ runs through $1,3,5,7$. A point with positive $q$ must have an even number of negative conjugates of $a-b\theta$. On $a/b\ge0$ this gives signature masks 0, 72 and 75 in little-endian embedding coordinates. The unit $1+2\cos(\pi e_i/16)$ is negative exactly at $e_i=11,13,15$. Solving the resulting invertible binary system gives three subset indices $u=0,77,195$ on the ordered conjugates $\sigma^j(1+\alpha)$. For one chosen base generator over $q$ there are therefore 24 pairs $(k,u)$ of a possible orientation $\sigma^k$ and a possible global unit. A point at infinity would require $q$ to be square.

## Residue tests for primitive numerator and denominator

At 2 the numerator $a$ must be odd. Otherwise $b$ is odd and $v_2(b^8h(a/b))=7$. Enumerating odd $a\bmod8$ and arbitrary $b\bmod8$ gives the eight dyadic classes of $a-b\theta$, in the basis used in the cofactor descent note:
\[
 0,8,128,136,256,264,384,392.
\]
For an odd auxiliary prime $\ell\ne q$, retain the notation $f,g,R_\ell$ of that note. On the finite $a/b$ chart the Legendre mask equals that for $a/b-\theta$ shifted by the mask of a rational scalar $b$. Such a scalar has trivial character in even residue degree; in residue degree one its two possibilities are all zero and all one. Write $w_\ell$ for the all-one mask in degree one and zero otherwise. The $b\equiv0\bmod\ell$ chart gives scalar masks as well. Hence the projective allowed set is
\[
 \widetilde R_\ell=R_\ell\ \cup\ (R_\ell\mathbin{\mathrm{xor}}w_\ell)\ \cup\ \{0,w_\ell\}.
\]
There are precisely 16 proper sets, all among the earlier 32. For $\ell$ in increasing order their sizes and ambient sizes are
\[
 (3/4,9/16,68/256,15/16,150/256,172/256,210/256,214/256,
 200/256,236/256,232/256,250/256,250/256,246/256,254/256,252/256),
\]
with places $7,17,31,47,97,127,191,193,223,257,353,383,449,479,577,607$. Multiplying these fractions by $24(8/256)$ gives the simple union bound $0.0124261855143$.

For exact overlaps, regard the base generator's dyadic class as uniform on $B$ of size 256, and its odd masks as independent uniform vectors, by the narrow ray argument in the cofactor descent note. For each dyadic class keep the subset of the 24 pairs passing at 2. At each odd auxiliary place and for each candidate pair, form its allowed subset of the possible *base* prime masks by undoing its cyclic shift and unit multiplier. Inclusion--exclusion on candidate pairs gives the top displayed fraction exactly; only products of intersection sizes in finite binary spaces are used. The result is a density for the listed tests and an upper bound for global solubility. At the place $q$ itself more conditions may apply. This density calculation never assumes independence between different orientations of the same ideal.

Component ordering for this calculation matters. At a fully split prime generate the $\alpha$ residues in $\sigma$ order and evaluate the global units directly. At residue degree two generate the four roots $u_i$ for $\theta^2$ by $u\mapsto u/(4/u-3)^2$; the relative norm of $1+\alpha$ is $1-4/u$. At residue degree four take $t=\sqrt2,-\sqrt2$; the two quartics are $a(x)-t b(x)$ with $a(x)=x^4-16x^2+16$, $b(x)=8(x^2-1)$, and the relative norm of $1+\alpha$ is $-1-t$ from $\alpha^4-4\alpha^2+2=t$. These conventions make $\sigma$ a one-position cyclic shift at each place.

## An individual certificate

The element $g=\alpha^4+\alpha^3-\alpha^2-3\alpha-1$ has norm $-193$. Its eight conjugate ideals are all prime ideals over 193. No sign constraint is necessary for the following certificate: test all 256 unit multipliers on all eight conjugates. The dyadic set above leaves exactly 32 of 2048 pairs. At 31 the set $\widetilde R_{31}$ has size 68 and eliminates all 32. This proves the claimed Hasse failure. Run `python3 abc_octic_prime_hasse.py` with `abc_octic_cofactor_descent_check.py` alongside. The script certifies the norm by rational elimination and recomputes both the example and the exact density. It uses standard-library integer and rational arithmetic.
