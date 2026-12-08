# A limit on Pell constructions with a moving fifth-power-free core

Write \(c=m t^5\) with \(m\) fifth-power-free, and suppose \(0<c-p^5\le p^3\). An approach to producing hits is to take \(p/t\) near a quadratic irrational \(\sqrt D\) by iterating a Pell solution, letting \(m,D\) vary. Suppose
\[
 p^2-Dt^2=\kappa,\qquad D\ge2\text{ nonsquare},\quad 0<|\kappa|\le K .
\]
Then \(t\ll_K D^2\) and \(p\ll_K m\). Indeed, write \(\beta=p/t\). The window gives \(|m-\beta^5|\le\beta^3/t^2\). Comparing \(\beta^2=D+\kappa/t^2\) with \(D\) yields \(|m-D^{5/2}|\ll_K D^{3/2}/t^2\). The nonzero integer \(m^2-D^5\) has absolute value at least one, so \(|m-D^{5/2}|\gg_K D^{-5/2}\). This bounds \(t\); for large \(D\), \(m\asymp_K D^{5/2}\), and the bounded remaining discriminants cause no difficulty.

There is a uniform index bound even when \(D\) varies. Let \(u+v\sqrt D=\varepsilon>1\) be its fundamental positive integral norm-one unit. Represent \(p+t\sqrt D=\alpha_0\varepsilon^j\) with \(\sqrt{|\kappa|}\le\alpha_0<\varepsilon\sqrt{|\kappa|}\) by dividing by a suitable power of \(\varepsilon\). For \(j\ge1\), \(t\gg_K\varepsilon^j/\sqrt D\) from conjugation. Scaling the previous approximation by \(v^5\) now gives
\[
 |m v^5-(u^2-1)^{5/2}|\ll_K u^{5-2j}.
\]
But
\[
 (u^2-1)^{5/2}=u^5-\tfrac52u^3+\tfrac{15}{8}u-\tfrac5{16u}+O(u^{-3}).
\]
The cubic correction and leading terms belong to \(\tfrac18\mathbb Z\). The distance to any integer is therefore at least a constant times \(1/u\) for all sufficiently large \(u\), whether that polynomial is integral or not. Thus \(j\ge4\) is impossible for sufficiently large \(u\). The finitely many smaller \(u\) give bounded \(D\), already handled by the first inequality.

For the norm-one sequence the seed is one. At its third iterate the numerator is \(4u^3-3u\), which is composite. Hence only its first two iterates can yield unbounded prime-numerator hits. At the second iterate one has \(p=2u^2-1\), \(t=2uv\), and the window requires
\[
 m v^5=u^5-\tfrac52u^3+\tfrac52u+j,\qquad 0\le j<u/4 .
\]
The polynomial here is an integer because \(u^3-u\) is even. For \(u\ge2\), the lower endpoint \((p/(2u))^5\) is below it by an amount strictly between zero and one. Adding the window width \(p^3/(2u)^5\) gives the displayed upper bound. Reducing the doubled identity modulo \(v^2\), using \(u^2\equiv1\pmod{v^2}\), gives \(v^2\mid2(u+j)\). In particular \(j=0\) forces \(v=1\). All implications here concern bounded Pell norm. Neither of the two surviving iterates currently gives an infinite qualifying family.
