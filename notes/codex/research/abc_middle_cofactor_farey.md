# A fixed raw cofactor has bounded multiplicity in the central prime band

For the odd starts $X<c\le2X$ put $h(c)=c^8-32c^6+160c^4-256c^2+128$ and suppose $h(c)=m y^2$ with $P\le y\le2P$. Here $m$ is a specified positive integer and $X\ge32$. Then there are at most $2+3840P/X^2$ possible pairs $(c,y)$. The estimate works for composite $y$ and for a cofactor $m$ that itself has square divisors. In particular every set of $o(X)$ candidate cofactors accounts for $o(X)$ seeds when $P\asymp X^2$. No ineffectivity enters this statement.

Write $T=c^4-16c^2-48$ and $D=1792c^2+2176$. Then $T^2-h=D$. For $c\ge32$, both $T$ and $\sqrt h$ exceed $(15/16)c^4$ and $D\le1795c^2$, by direct substitution. Thus
$$
0<T-y\sqrt m= D/(T+\sqrt h)<960/X^2.
$$
The fraction $T/y$ is reduced for odd $c$. Indeed a common prime divides $14c^2+17$ and $196T$ reduces modulo it to $-5311=-47\cdot113$, after the prime 7 is excluded. Neither 47 nor 113 divides any value of $h$, checked over the two finite residue fields. The prime 2 is excluded by oddness. The identity $T+112=(c^2-8)^2$ recovers $c$ uniquely. [Earlier continued-fraction observation and coprimality](abc_octic_w4_tail.md)

All these fractions lie within $960/(PX^2)$ of $\sqrt m$ on its upper side. Two distinct reduced fractions of denominator at most $2P$ are at least $1/(2P)^2$ apart. The counting assertion follows, with room in the displayed bound. This is a count by actual cofactors of a single prime or composite square divisor. A small repetition count in the cofactor coordinate permits a large matching of distinct cofactors.

**Exact reconstruction.** Take $Q=2P$, $N=Q^2$, and $L=\lfloor\sqrt{m N^2}\rfloor/N$. Enumerate Farey fractions of order $Q$ in $[L,L+1/N+960/(P X^2)]$. The midpoint's closest fraction with denominator $\le Q$ belongs to the interval whenever a fraction does. Walk up and down by the Farey neighbor rule from it. Test each numerator using the two integer square roots given by $T+112=(c^2-8)^2$, then verify the exact octic equation. This takes $O(1+P/X^2)$ candidates after a continued-fraction calculation. The integer bit sizes depend on $m,X,P$. The tool does not rely on factoring the octic or the cofactor.

From the repo root, run `python3 -B notes/codex/research/abc_middle_cofactor_farey.py --self-test`. The control compares 495 Farey intervals and 442 cofactor cells containing a known solution against enumeration. At $X=10^{40}$, $P=X^2$, $m=X^4+1$, it examines 3,840 reduced fractions and certifies the absence of a match for the entire shell. This is a check for one specified cofactor. For an input triple of positive integers, replace the flag by `m X P`. [Exact verifier](abc_middle_cofactor_farey.py)
