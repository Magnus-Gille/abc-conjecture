# Size partition and independent numerical audit for all power-free cores

3 December 2026. This is a refinement of the [nine-dimensional determinant calculation](abc_octic_all_power_cores.md). It retains that note's Hilbert estimates, ideal argument and dependence on the external affine theorem. The change is to put the maximal power base and its complementary core in boxes reflecting their product. A complete independent implementation brackets all real roots by integer inequalities. The stronger previously claimed square-core cutoff $1.69$ needs additional geometric arguments. The improvement here applies to the simpler proof common to all fixed exponents.

Let $h(c)=c^8-32c^6+160c^4-256c^2+128$ on odd $X<c\le2X$, and write $|h(c)|=Q_e(c)^e r_e(c)$ using the entire maximal $e$-power divisor for a fixed integer $e\ge2$. Assume the affine theorem and the Hilbert specialization in the source note. For every fixed $C>0$ the exceptional set
$$
 \{c:r_e(c)\le C X^{2237/2000}\}
$$
has size $O_{e,C}(X^{0.99994})$. At the earlier cutoff $21/20$, the same argument gives $O_{e,C}(X^{0.94921})$. These exponents include slack for the external theorem's arbitrary positive epsilon. They are statements about each exponent fixed before the limit, including composite exponents.

## Refined weights and the small initial interval

In a cell $a\le (\log r_e)/(8\log X)\le b$ the balanced coordinates can use
$$
 U=(1-a)/e,\qquad V=b,\qquad T=eU+V=1+b-a .
$$
Indeed $|h(c)|\asymp X^8$ gives $|a_i|\ll X^{(1-a)/e}$ and $|b_i|\ll X^b$ in the notation of the earlier proof. Fixed multiplicative constants in the final bound for $r_e$ can be absorbed in the integral box constants by selecting the final cell with upper cap $CX^{8b}$; equivalently enlarge that cap by an arbitrarily small fixed exponent inside the strict numerical margin. The finite partition size is independent of $X$.

For $1\le j\le9$, use the earlier thresholds $d_1=V$, $d_j=\min(V,((UV)^{j-1}/T^{j-2})^{1/j})$ for $2\le j\le8$, and $d_9=((UV)^8/T^7)^{1/9}$. The determinant exponent is $S=\sum_{j=1}^9\max_{i\ge j}d_i$. Its Kummer dimension bound needs $T\le e^8 V$; letting the first cell shrink to zero would fail this condition. Instead put every core below $X^{8/128}$ into one box $U=1/e,V=1/128,T=1+1/128$. It meets the condition even at $e=2$. Above it partition with cell width at most $\eta=10^{-6}$ up to $v_*=2237/16000$. All these cells meet $e^8 V\ge1+\eta$.

On those cells $T\ge1$ and $UV\le v_*(1-v_*+\eta)/e$, since $v(1-v+\eta)$ increases up to $1/2$. Consequently it suffices to bound the monotone envelope once at $U=(1-v_*+\eta)/e,V=v_*,T=1$, as well as in the initial box with its true $T$. This comparison keeps an upper bound on the actual thresholds; the artificial endpoint triple need not itself describe an integral box. The maximum over all $e\ge2$ of these upper bounds is at $e=2$.

| $e$ | Old one-box $S$ at $\beta=1.05$ | Partition upper at $1.05$ | Partition upper at $1.1185$ | Limiting endpoint $\beta$ as mesh tends to zero |
|---:|---:|---:|---:|---:|
| 2 | $[0.969374733144,0.969374733150]$ | 0.949200875924 | 0.999930884199 | $(1.118594,1.118595)$ |
| 3 | $[0.793353051723,0.793353051730]$ | 0.772767095627 | 0.811867791108 | $(1.467124,1.467125)$ |
| 5 | $[0.617308056618,0.617308056625]$ | 0.603431680776 | 0.635178251603 | $(2.182786,2.182787)$ |
| 7 | $[0.534853584797,0.534853584804]$ | 0.520520576130 | 0.543719299957 | $(2.896455,2.896456)$ |

Each last interval brackets the crossing $S=1$ for $U=(1-v)/e,V=v,T=1$, $v=\beta/8$. Monotonicity there holds since both $v$ and $v(1-v)$ increase for $v<1/2$. This crossing describes the first two Hilbert bounds only. In particular it is not an obstruction for stronger geometric methods. At $\beta=1.69$ the partition bounds for $e=5,7$ are $0.853684486579$ and $0.718175221782$. Independently recomputing the original unpartitioned bounds puts them respectively between $0.913169365869$ and $0.913169365877$, and between $0.765709492981$ and $0.765709492989$.

Applying the original small-prime log mean and the union over $e=2,3,5,7$ now gives the fraction at least $1-2000/2237=237/2237$ of seeds whose prime valuations above $4X$ have common gcd one, up to $o(1)$. The column-multiplicity argument then gives a rank coefficient $237/8948$ and simultaneous radical degree at least $m^{(237/8948-o(1))N}$ for each fixed $m$ and $N$ odd shell inputs. These constants use only the simpler all-core specialization. The stronger previously reported rate $0.1094657$ uses the other geometric cutoffs and the covariance bound.

## Independent finite ledger checks

The replay re-proved every listed prime with FLINT, reconstructed every octic value, checked input coverage and compared the two factorizations of each core for $e=2,3,4,5,6,7$. The third row is the 32-stripe sample, with 64 odd inputs per stripe.

| $\log_2 X$ | Inputs | Seeds with a valuation-one prime $q>4X$ | Largest number of listed seeds sharing a large prime | Minimum observed $\log r_2/\log X$ | Mean small-prime exponent mass |
|---:|---:|---:|---:|---:|---:|
| 17 | 65,536 | 65,536 | 4 | 6.74517187 | 0.82104886 |
| 18 | 131,072 | 131,072 | 4 | 6.32694675 | 0.83213913 |
| 20 | 2,048 | 2,048 | 1 | 7.36914213 | 0.84798537 |

Every core tested exceeded $X^{1.69}$. These finite tests are far from the asymptotic threshold and do not validate the external counting theorem or its specialization.

Run `python3 -B abc_octic_core_weight_partition.py` for the integer root enclosures. With Python-FLINT installed, add `--ledgers` for the archived complete $2^{18}$ shell and the dispersed $2^{20}$ sample, and `--shell17 /path/to/17-factors.rows` for the complete $2^{17}$ shell regenerated by the earlier instructions. [Checker](abc_octic_core_weight_partition.py) · [Factor-row generation and hashes](abc_central_trace_fingerprint.md) · [External affine theorem and prior hypotheses](abc_octic_all_power_cores.md)
