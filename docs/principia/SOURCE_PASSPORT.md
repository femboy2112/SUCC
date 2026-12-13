# Source passport and notation

## Before translating between books

A usable [CUCC record](../CUCC.md) identifies the carrier and version, event, branch, domain, retained labels, clock origin, cutoff, basis, sign, joint law and excluded states. Save raw and transported coordinates together. Record whether a datum was observed, reconstructed on a stated promise, simulated, or proposed. An adaptive frame needs its connection term.

| Clock | Translation that must travel with the data |
|---|---|
| Native radix and reciprocal instruments | One-based $n-1=p(q-1)+r$ in the native module. CP-02 also uses zero-based $x=pu+r$. Preserve $r$ and the origin defect |
| [Collatz](../COLLATZ_FRONTIER.md) | One accelerated odd gap $a$ costs $a$ shortened ticks or $a+1$ ordinary ticks. Reversing requires $a$ and divisibility. The zero origin of the emitter is a formal state |
| [Vacuum and Gaussian](../PI_NORMALITY_FRONTIER.md) | The first raw fractional part is $2/15$. Add $T_1$ for the true fractional part. The alternative complex clock reads the imaginary part at $8N$ and multiplies by four with a one-tick shift and explicit error |
| [Geometry](../GEOMETRY_FRONTIER.md) | Specify the measure, inner product, generator domain, sign, units, clock and allowed subspace. The calibrated action scale has no automatic physical identification |

## The actual clock

Fix the radix $b=16$, the literal zero seed $U_0=0$, and integer times $n\ge1$. The original signed injection, unwrapped register, positive tail and two circle phases are

$$
r_P(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},
\quad U_n=16U_{n-1}+r_P(n),\quad
T_n=\sum_{j\ge1}16^{-j}r_P(n+j),
$$
$$
U_n+T_n=16^n\pi/16,\qquad
x_n=\{U_n\},\qquad z_n=\{16^n\pi/16\},\qquad e(t)=\exp(2\pi i t).
$$

Put $a=8n-7$. The three terms $6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)]$ sum to $r_P(n)$. They are positive and strictly decreasing, hence $0<T_n<r_P(n+1)/15\le(8n+1)^{-2}$. The endpoint identity follows by separating the BBP series after term $n$. Thus the raw and completed phases are close in circular distance. For hard bins the boundary-crossing mass must still be bounded. For a frequency $h$ the character error per clock is at most $2\pi |h|T_n$. [Literal four-pole derivation](../../research/2026-12-06/interferentia_path_first/PATHS.md) · [Positive split and local chart](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) · [Signed tail for differences](../../research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md)

| Port | Meaning on the source | Transport or price |
|---|---|---|
| $I_B=[B,2B)\cap\mathbb Z$ | Each of the $B$ ticks has weight $1/B$, for every integer shell start $B\ge1$. | Prefix and shell Weyl limits transfer by subtraction and geometric subdivision. #741/#743 use $U_{n+1}$ and $\{16^n\pi\}=z_{n+1}$. Shifting a bounded unit-modulus shell average by $a$ fixed ticks costs at most $2\lvert a\rvert/B$. [Primitive energy](../../research/2026-12-07/persistent_mode_boundaries/SINGLE_RESIDUE_ENERGY.md) |
| $T_b(x)=\{bx\}$ | For the completed phase, $T_b z_n=z_{n+1}$. The raw successor is $x_{n+1}=\{16x_n+r_P(n+1)\}$. | At one raw state put $y=\{b x_n\}$, $A=\lfloor b x_n\rfloor$. Its odd rational denominator gives $A=[-y]_b$ in the binary place. One needs the residue of the exact rational to decode the digit. [HB-04](../../research/2026-12-07/interferentia_horizon/BRANCH_EXCESS.md) |
| Unwrapped and binary | $U_n=\lfloor U_n\rfloor+x_n$; reduce a rational mod $2^k$ by inverting its odd denominator. | In the same-sign solenoid $(\mathbb R\times\mathbb Q_2)/\operatorname{diag}\mathbb Z[1/2]$, the selected diagonal $[U_n,U_n]$ has representative $(x_n,U_n-\lfloor U_n\rfloor)$. Recovering the original binary residue requires the integer winding. [RO-01](../../research/2026-12-06/interferentia_rotated_observer/ROTATION.md) |
| Return, stride, cut | A return combines two specified physical times. Several donors use stride four, $\beta=16^4$, and restricted time classes. #745's local nibble is $\lfloor16\{(U_{n+2}-U_n)/16\}\rfloor$. | Supply embedding, frequency multiplier, tail and shell endpoints before comparing a return with an every-tick word. The nibble's middle-half frequency has a proved conditional route to R1 and R0. [Horizon transport](../../research/2026-12-07/interferentia_causal_horizon/HORIZON.md) · [Nibble proof](../../research/2026-12-07/bbp_observer_talisman/NIBBLE.md) |
| Local pair $P,Q$ and null | $r_Q=2/(4n-3)+2/(8n-5)+1/[2(2n-1)]-1/[2(8n-1)]$. The input is the exact sequence at every clock $r_P-r_Q=r_Z/2$. | The support envelopes have gcd $g_n=\mathrm{lcm}(3,2n-1)$. The gcd of the *reduced* denominators is $g_n/3$ when $n\equiv8\pmod9$ and $g_n$ otherwise. An endpoint null alone loses the tape. [LC-01–03](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) |
| $\gamma_n,V_n$ | Local CRT selects $0\le\gamma_n<1/g_n$. Write $V_0=0, V_n=16V_{n-1}+\gamma_n$. For $n\ge2$, $r_P(n)=\gamma_n$. | At $n=1$, $r_P=47/15,\ r_Q=65/21,\ \gamma_1=2/15$. Thus $U_n-V_n=3\cdot16^{n-1}$ for $n\ge1$. Keep this when using unwrapped integer comparisons. [LC-02](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) |
| $H_n,a_n,k_n,v_n,c_n$ | $H_0=1$, $H_n=\mathrm{lcm}(\{3\}\cup\{1,3,\ldots,2n-1\})$, $a_n=\{H_n V_n\}/H_n$, $x_n=a_n+v_n$, $v_n=k_n/H_n$. The integer $c_n=H_n(16a_{n-1}+\gamma_n-a_n)$ advances $k_n\equiv16(H_n/H_{n-1})k_{n-1}+c_n\pmod{H_n}$. | Start from $a_0=k_0=0$. The chronological common lattice has $\log H_n\sim2n$. The earlier common state envelope $G_n$ has $\log G_n\sim4n$. Neither is the reduced denominator of $U_n$ by definition. [Earlier common cofactor](../../research/2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md) · [LC-04](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) |
| $q,K_q,L_B(q)$ | $q$ is an integer resolution. With periodic $F_1=1$, $F_m(t)=m(1-m\lVert t\rVert)_+$ for $m\ge2$, put $K_q(t)=F_{16q}(t)-F_q(16t)$. Sum over ordered far pairs of the actual selected $v_n$, normalized by $B^2$. | Integrating one common grid origin gives precisely this signed kernel for any fixed mask. Full energy is nonnegative. A masked sum can have either sign. Transport to the completed cloud costs $O(q^2/H_B+q^2/B^2)$. At $q=1$ the remaining every-shell upper estimate is equivalent to normality. [PS-01–05 and mask](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md) |

## Observer vocabulary

| Term | Object, access and authority |
|---|---|
| SUCC/FUCC, history, target descent | A source labels each lawful successor action, its enabledness, output and cost. A prime dilation needs the authentic prime passport. For a nonempty compatible-source fiber, a decoder for a named target exists exactly when the target is constant on it. Keep original/current state pairs when actions intervene. [Architecture](../ARCHITECTURE.md) · [Genesis causal memory](../../research/2026-11-24/principia_math_of_math/CAUSAL_MEMORY.md) |
| Null information, oriented zero, $J*0$ | State which report vanished, conditional on which memory and source class. A zero-valued oriented germ can have a nonzero jet. For $J^2=-I$ the Cayley chart has $C_J(0)=I, C_J'(0)=2J$. The chart at the neutral point, the singularity of a lane parameter and an arithmetic zero each have their own domain. [Null memory](../../research/2026-11-18/null_memory_control/THEOREMS.md) · [SL-07](../../research/2026-12-06/interferentia_sparse_lane_gamma/THEOREMS.md) · [Rational trial discrimination](../../research/2026-12-07/j0_observer_disclosure/TWO_TRIAL_NULL.md) |
| Knowledge plane and E-shell | In a finite linear observer the plane is the span of achieved lawful readout rows. Incremental dimension measures the new directions on the old nullspace. A distributed E-shell ranges over compatible portfolios with joint timing, communication and source receipts. [Genesis volume](../../research/2026-11-24/principia_math_of_math/KNOWLEDGE_VOLUME.md) · [PC-07–14](../../research/2026-12-02/principia_curvatura/DISTRIBUTED_RECURSION.md) |
| Structural and statistical deficit | On a weighted finite catalogue the sum of weights of unresolved target-disagreeing pairs measures structural deficit. On actual shell frequencies the predecessor deficit compares the actual conditional law to uniform on the 16 branches given its future bin. TV, KL and grid-squared energy weight the comparison differently. [TA-02](../../research/2026-12-07/principia_talisman/GEDANKEN.md) · [TA-05](../../research/2026-12-07/principia_talisman/DUAL_VOLUME.md) |
| Actual, virtual and ideal | An acquired record, a possible query response and an inverse limit of coherent answers support different inferences. Ordinal successor, limit-stage colimit and a finitary observer's current report have explicit types. Source-relative Yoneda requires admissible probes, naturality and a separating/dense family on the claimed domain. [Foundations §5](../FOUNDATIONS.md) · [Attained nerve](../../research/2026-12-07/principia_talisman/YONEDA.md) |
| Source-relative spectral field | The meaning of a pole or zero includes a function, its normalization, continuation and domain. The ray Dirichlet series of an invariant digit law and the reciprocal-lane Mellin transform each have their own spectral statements. $\gamma_n$ above is a CRT scalar, $\Gamma$ is Euler's Gamma function, and $\gamma$ in the historical Oily–Macaroni constant is Euler–Mascheroni. [Auxiliary ray](../../research/2026-12-05/principia_interferentia/THEOREMS.md) · [Reciprocal transform](../../research/2026-12-06/interferentia_reciprocal_descent/RECIPROCITY.md) |
