# The selected carry criterion for π in base 16

**Main XXIX scope.** This is the π proof spine. [Observer compilation](../CUCC.md), [Collatz certificates](../COLLATZ_FRONTIER.md) and [moving-frame transport](../GEOMETRY_FRONTIER.md) have distinct proof obligations. The [joint digit experiment](../PI_NORMALITY_FRONTIER.md#what-cucc-must-measure) implements the primitive tent in step 3. The obstruction to the PE-07 variation premise eliminates one alternate estimate. It does not change the equivalence in step 6. The [earlier prescribed collision and trimmed entropy gates](../PI_FRONTIER_CONTRACT.md) have different scales and quantifiers.

**OPEN.** On each integer shell, compute the distance between two rational states of the original zero-seeded BBP recurrence. Count close pairs with a triangular weight and subtract the uniform comparison. A one-sided upper bound on the distant pairs, at the single fixed width `1/16`, is necessary and sufficient for π to be base-16 normal. The proof of that equivalence and the arithmetic still owed are given below. [Source passport](SOURCE_PASSPORT.md) · [Canonical frontier](../PI_NORMALITY_FRONTIER.md) · [Proofs and probes by origin](REGISTRY.md)

## Dependencies and authority

| Step | Premises | Conclusion and authority |
|---|---|---|
| 1 | Literal zero seed, four signed BBP poles, classical BBP evaluation | Exact rational path and positive real completion error. |
| 2 | Step 1, the genuine chronological two-chart null and instantaneous supports | LC-01–04 recover the selected cofactor and its affine carry, including the first-clock integer correction. Paper deduction of [#747](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md). |
| 2a | Authentic prefix, bounded fresh numerator and all required even-step valuations | Second authentication method for the same source. TF-01–05 also exhibit rivals which fail a hypothesis. Paper deductions of [#748](../../research/2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md). |
| 3 | Translated branch counts on a finite cloud, integrated over one shared origin | The signed pair kernel has nonnegative Fourier spectrum supported on primitive modes. [#741](../../research/2026-12-07/persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md) proves the one-digit-width criterion. [#743](../../research/2026-12-07/interferentia_horizon/BRANCH_EXCESS.md) and [#746](../../research/2026-12-07/principia_talisman/DUAL_VOLUME.md) give the branch and refinement identities. [#749](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md) joins them on a fixed mask. |
| 4 | Steps 1–3, chronological prime-birth blocks, classical prime-gap input | Uniform cofactor/raw/completed transport and an unconditional upper bound on the omitted near pairs. [LC-05–08](../../research/2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md) · [PS-02–04](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md) |
| 5 | Actual integer carries in step 2 | **TARGET PS, OPEN**. The outstanding inequality concerns every sufficiently large shell. A finite sweep certifies an individual shell. |
| 6 | Steps 3–5, the completed radix shift and classical Weyl criterion | **Conditional paper theorem.** TARGET PS implies normality. Normality implies TARGET PS by summability at fixed width. |
| 7 | Steps 1–4 and a persistent fixed primitive mode | Optional polynomial lower bound at growing resolution by [#741](../../research/2026-12-07/persistent_mode_boundaries/SINGLE_RESIDUE_ENERGY.md), HB-06 and LC-07. Its matching subpolynomial upper estimate is **OPEN**. |

Step 2a checks source admissibility. Step 7 gives a second sufficient route. Neither is a premise of the fixed-width equivalence. The cited analytic implications have paper-proof authority. The accompanying rational receipts certify finite instances. Formal authority for older kernel lemmas is scoped separately in the [frontier contract](../PI_FRONTIER_CONTRACT.md).

## 1. The clock, source and cofactor

Set $b=16$, $e(t)=\exp(2\pi i t)$, $I_B=\{B,\ldots,2B-1\}$ for **every integer** $B\ge1$. The zero-seeded unwrapped rational recurrence and its positive Green tail are

$$
r_P(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},\qquad
U_0=0,\quad U_n=bU_{n-1}+r_P(n),\qquad
T_n=\sum_{j\ge1}b^{-j}r_P(n+j).
$$

The BBP evaluation gives $U_n+T_n=b^n\pi/16$. Writing $s=8n-7$, the positive split $r_P(n)=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)]$ proves strict decrease and $0<T_n<r_P(n+1)/15\le(8n+1)^{-2}$. Use $x_n=\{U_n\}$ for the raw circle reading and $z_n=\{b^n\pi/16\}$ for the completed one. Thus $z_{n+1}=\{bz_n\}$ and $x_{n+1}=\{b x_n+r_P(n+1)\}$. A shift of one clock, including the convention $U_{n+1}$ in #741/#743, costs at most $2/B$ per normalized character average. A literal integer carry $\lfloor U_n\rfloor-b\lfloor U_{n-1}\rfloor$ and a cofactor carry $c_n$ serve different recurrences. [Original source](../../observational_succ/duck_bbp.py) · [Zero-seed recovery and the fractionally invisible alias](../PI_NORMALITY_FRONTIER.md)

For $h_n=2n-1$, the two instantaneous odd envelopes are
$P_n=\operatorname{lcm}(h_n,4n-1,8n-7,8n-3)$ and
$Q_n=\operatorname{lcm}(h_n,4n-3,8n-5,8n-1)$.
Their gcd is $g_n=\operatorname{lcm}(3,h_n)$. The reduced forcing denominators have gcd $g_n/3$ when $n\equiv8\pmod9$ and $g_n$ otherwise. Put $L=\operatorname{lcm}(P_n,Q_n)$, $A=P_n/g_n$, $C=Q_n/g_n$, $s_n=L(r_P(n)-r_Q(n))$. The observed null determines $\gamma_n=[s_n C^{-1}]_A/P_n$, with residue zero for $A=1$. Here $[\cdot]_m$ is the least nonnegative residue. The authentic force lies in $(0,1/g_n)$ for $n\ge2$, selecting $r_P(n)=\gamma_n$ from its coset. At the first clock $r_P(1)=47/15$, $r_Q(1)=65/21$, $\gamma_1=2/15$. The phase agrees while the unwrapped error propagates as $3b^{n-1}$. [Complementary P/Q chart](../../research/2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md) · [LC-01–03 with the 3-adic exception](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md)

Let $H_0=1$, $H_n=\operatorname{lcm}(3,\text{odd integers}\le 2n-1)$ for $n\ge1$, and $V_0=0$, $V_n=bV_{n-1}+\gamma_n$. Define

$$
a_n=\{H_n V_n\}/H_n,\quad v_n=k_n/H_n=x_n-a_n,\quad
c_n=H_n(ba_{n-1}+\gamma_n-a_n),\qquad
k_n=[b(H_n/H_{n-1})k_{n-1}+c_n]_{H_n}.
$$

Here $a_0=k_0=0$, $0\le a_n<1/H_n$, $0\le k_n<H_n$, and $c_n$ is an integer by reduction modulo $1/H_n$. The odd lattices at prior clocks generate the chronological common difference group since $b$ is a unit on each lattice. The PNT gives $\log H_n\sim2n$. The older state-only common envelope has $\log G_n\sim4n$. The actual P state denominator satisfies $\log\operatorname{den}(U_n)\sim6n$ by the separate saturation theorem. [CC-03/04 and the original #497 attribution](../../research/2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md) Substituting a uniformly sampled residue for the resulting integer $k_n$ changes the quantifier over source histories. [LC-04](../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) · [LC-09/10, exact ensemble and selected remainder](../../research/2026-12-07/principia_talisman_conductor/SELECTION.md)

In the other authentication method, prescribe the fresh lattice $J_n^{-1}\mathbb Z$ with $J_n=P_n$, $0<r(n)\le4/n^2$, the common authentic past and the signature $v_2(\Delta_2^m U_t)=2m-1+v_2(m!)$. At $n\ge2m$, that signature specifies the fresh numerator modulo $2^{2m+v_2(m!)}$. A modulus larger than $\lfloor4J_n/n^2\rfloor$ singles out at most one numerator. The resulting uniqueness depth for this instrument is $(2/3)\log_2 n+O(\log\log n)$. With the original prefix through 31 it gives sequential recovery. With all-clock signatures the integer numerator over the four-factor product is quadratic on each parity. Six exact numerator readings (three per parity), or the inherited cofinal dyadic anchor with its hypotheses, select the original law. A finite-depth calibration cannot certify those all-clock premises. [TF-01–04](../../research/2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md) · [TF-05 hostile controls](../../research/2026-12-07/interferentia_talisman/SHADOWS.md)

## 2. Why one translated digit suffices

On a cloud $w=(w_n)_{n\in I_B}$, let $\lambda$ give weight $1/B$ to each record. For a shared origin $u$ uniformly distributed on the circle translate every record by $u$. Let $J_m(\mu)=m\sum_{i<m}\mu([i/m,(i+1)/m))^2$ and $T(w)=bw\bmod1$. The centered predecessor energy is $E(q;u)=J_{bq}(\tau_u\lambda)-J_q(T_*\tau_u\lambda)$, $q\ge1$ an integer. If $p_{a,v}$ is the joint law of the first digit and the $q$-bin of its multiplicative future, set $d_{a,v}=p_{a,v}-p_v/b$. The quadratic field is $bq\sum d_{a,v}^2$, TV is $\frac12\sum|d_{a,v}|$, and KL is $\log b-H(A\mid V)$. These measure different aspects of the same observed law. For the odd-denominator raw register, a cut $y=\{b^L x\}$ supplies $\lfloor b^L x\rfloor=[-y]_{b^L}$ if its binary residue is acquired at that precision. Unbounded conditioning at fixed finite $B$ determines the predecessor even on a uniform odd lattice. For a limiting TV criterion first take $B\to\infty$ at each fixed grade, then increase the grade. Recovering a chronological mean from adaptively sampled clocks requires positive known inclusion probabilities and the corresponding inverse-probability weights. [HB-04/05](../../research/2026-12-07/interferentia_horizon/BRANCH_EXCESS.md) · [TA-04–08](../../research/2026-12-07/principia_talisman/DUAL_VOLUME.md) · [Talisman acquisition](../../research/2026-12-07/principia_talisman/GEDANKEN.md)

For circular distance $\|t\|$, put $F_1=1$, $F_m(t)=m(1-m\|t\|)_+$ for integers $m\ge2$, and $K_q(t)=F_{bq}(t)-F_q(bt)$. Integrating a translated half-open bin collision counts the overlap of two intervals. Since $bu$ is uniform as well, for every **fixed mask** $S\subset I_B^2$ the integrated signed contribution equals

$$
A_w^S(q)=B^{-2}\sum_{(n,l)\in S} K_q(w_n-w_l).
$$

All masks use the same normalization $B^{-2}$. The full sum $A_w(q)$ has the absolutely convergent expansion

$$
 A_w(q)=\sum_{h:\, b\nmid h}\operatorname{sinc}^2\!\left(\frac{\pi h}{bq}\right)
 \left|B^{-1}\sum_{n\in I_B}e(hw_n)\right|^2 .
$$

Indeed the two tent spectra agree exactly on $b$-divisible frequencies, including zero. Here $\operatorname{sinc}(t)=\sin(t)/t$, continued by one at zero. Thus the full energy is positive semidefinite and $|K_q(t)|\le(b-1)q$. A masked sum can have either sign. At depths $q_j=b^j$, TA's doubly centered innovation has the pair kernel $q_j\mathbf1_{V_j=V'_j}(b\mathbf1_{A=A'}-1)(b\mathbf1_{C=C'}-1)$, where $C$ is the new digit. Integrating and summing its masked grades $j<J$ gives $A_w^S(q_J)-A_w^S(1)$. The mask must be the same at both endpoints and all intermediate grades. [Primitive projection](../../research/2026-12-07/persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md) · [PS-01](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

## 3. Transport and the cost of omitting nearby blocks

If two clouds differ by at most $\delta$ per clock in circular distance, their masked energies differ by at most $2(b^2+b)q^2\delta$. Each tent is $m^2$-Lipschitz and the pair distance can change by $2\delta$. Apply this first with $\delta=1/H_B$ to pass from $v$ to $x$, then with $\delta=(8B+1)^{-2}$ to pass from $x$ to $z$. The bound holds at seams, including for a signed masked sum. Both errors vanish for $q=o(B)$.

Start a block at $B$ and at each $t\in(B,2B)$ with $2t-1$ prime. Include both boundary blocks. Write $M_B$ for the largest length and $S_B$ for the ordered pairs whose block indices differ by more than $K=\lfloor B^{1/5}\rfloor$. At most $B(2K+1)M_B$ pairs are removed. The Baker–Harman–Pintz prime-gap theorem, applied on the full range $2B-1$ to $4B-3$ including the ends, gives $M_B=O(B^{21/40})$. Consequently $L_B(q):=A_v^{S_B}(q)$ satisfies

$$
|L_B(q)-A_z(q)|\le
(b-1)q(2K+1)M_B/B+
2(b^2+b)q^2\big(H_B^{-1}+(8B+1)^{-2}\big).
$$

The near-pair cost is $O(B^{-11/40})$ at $q=1$ and $O(B^{-3/40})$ at $q_J=b^{\lfloor(\log_b B)/5\rfloor}$. At fixed width the PNT alone gives $M_B=o(B)$, so an alternative choice is any $K_B\to\infty$ with $K_B M_B/B\to0$, e.g. $\lfloor\sqrt{B/M_B}\rfloor$. These deterministic costs use block cardinalities on the selected source. [LC-06](../../research/2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md) · [Baker, Harman and Pintz, Theorem 1](https://doi.org/10.1112/plms/83.3.532) · [PS-02/03](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

## 4. The missing arithmetic inequality

For $n<l$ the recurrence in §1 gives the integer

$$
R_{n,l}=\left[(b^{l-n}-1)\frac{H_l}{H_n}k_n+
 \sum_{t=n+1}^l b^{l-t}\frac{H_l}{H_t}c_t\right]_{H_l},\qquad
d_{n,l}=\frac{\min(R_{n,l},H_l-R_{n,l})}{H_l}.
$$

Nested divisibility shows by expansion that $R_{n,l}/H_l=(v_l-v_n)\bmod1$. Use the same $d$ for the reversed pair. Define $G_B=\sum_{(n,l)\in S_B}(1-bd_{n,l})_+$. Then $B^2 L_B(1)=bG_B-|S_B|$.

> **TARGET PS (OPEN).** For every $\epsilon>0$ there exists $B_0$ such that for all integers $B\ge B_0$, the actual selected integer carries satisfy $G_B\le |S_B|/16+\epsilon B^2$.

**Proof of equivalence.** The target says $\limsup_B L_B(1)\le0$. By §3, $L_B(1)=A_z(1)+o(1)$, and $A_z(1)\ge0$. Every fixed $b\nmid h$ has strictly positive weight in §2 at $q=1$. Thus its completed shell average tends to zero. Write each other fixed $h\ne0$ as $b^s h_0$, $b\nmid h_0$. Reindexing $z_{n+s}=T^s z_n$ costs at most $2s/B$. For prefixes, split at successive integer halves. Each interval $[B,2B)$ has the vanishing fixed-mode mean just proved, rounding costs $O(\log N/N)$ and the bounded initial segment has vanishing weight. The prefix character averages therefore vanish for every fixed nonzero mode, so Weyl gives normality. Conversely prefix equidistribution implies all doubling-shell character means vanish by subtracting two prefixes. Dominated convergence with the summable **fixed-width** weights gives $A_z(1)\to0$. Section 3 gives TARGET PS. A factor of 16 moves the radix point by one digit, so π and π/16 have the same base-16 normality verdict. [#741 fixed-width argument](../../research/2026-12-07/persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md) · [#749 masked carry formulation](../../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

At fixed width, [the arc discrepancy bound and dyadic-shell theorem of #741](../../research/2026-12-07/persistent_mode_boundaries/ARC_DISCREPANCY.md) also allow the test on all $B=2^j$. Its sufficiency uses invariance of subsequential intermediate-prefix limits and their absolute continuity with respect to Haar. A sparse arbitrary schedule can miss a defect. The displayed TARGET PS uses the every-integer-shell formulation.

**Alternative with a moving resolution.** Nonnormality would give a fixed primitive $h_0$, a fixed $\epsilon>0$ and infinitely many witnessing shells. The same-residue signed-digit bank of #741 and the HB-06 paid binning estimate force $L_B(q_J)\ge B^{13\epsilon^2/(240\log b)-o(1)}$ along such shells, after adjusting $\epsilon$ for endpoint transport. Here $\log$ is natural. Thus $\log(1+\max\{L_B(q_J),0\})/\log B\to0$ on all shells suffices. The proof of the reverse implication above only applies at fixed width. [Single-residue amplification](../../research/2026-12-07/persistent_mode_boundaries/SINGLE_RESIDUE_ENERGY.md) · [HB-06](../../research/2026-12-07/interferentia_horizon/BRANCH_EXCESS.md) · [LC-07](../../research/2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md)

## 5. What falsifies the shortcuts

| Proposed inference | Test and verdict |
|---|---|
| Exact source identity determines the shell law | The locked seed $-\pi/16$ has the same forcing and constant completed phase. The rational shift $1/16$ aliases every later circle phase while changing the unwrapped seed. The zero-seed check distinguishes both. [Source frontier](../PI_NORMALITY_FRONTIER.md) |
| Vanishing primitive energy on an arbitrary cloud implies Haar | The uniform bank of sixteen roots has zero primitive energy and maps to one point under $T$. Temporal transport in §4 is essential. Uniform first-digit occupancy at one origin also occurs on a periodic nonnormal orbit. [#741 controls](../../research/2026-12-07/persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md) |
| A fixed finite trial depth can certify normality | A periodic de Bruijn rival passes every preassigned finite depth. A biased digit model or a repeated mode tests which frequencies, depths and weights a proposed observer actually retains. [Finite trials](../../research/2026-12-07/persistent_mode_boundaries/FINITE_TRIALS.md) · [Primitive resonance](../../research/2026-12-07/interferentia_firewall/PRIMITIVE_RESONANCE.md) |
| Replaying multiple ports supplies independent observations | A shared mask can preserve a relation across ports. Undoing a normalized weight or treating a mixed-place future as an independent next clock changes the law. Adaptive selection requires its inclusion weights. [Paired streams](../../research/2026-12-07/scalar_twins/PAIRED_NORMAL_STREAMS.md) · [TA observer](../../research/2026-12-07/principia_talisman/GEDANKEN.md) |
| A non-Haar limiting law would generate a forbidden alternative forcing | Matched shadows preserve different subsets of the hypotheses. #744 pays fresh denominator height to keep all-order signatures. #748 low-height rivals lose the signature at first departure. #747 smallness excludes nonzero lifts of the null tape. A law of the selected path supplies no such lift. [Older matched-shadow families](REGISTRY.md) · [#744 mixed history](../../research/2026-12-07/interferentia_mixed_history/README.md) · [TF-05](../../research/2026-12-07/interferentia_talisman/SHADOWS.md) |
| The CRT ensemble expectation bounds the selected member | Nonzero fresh offsets leave the genuine force interval. The admissible all-zero choice has ensemble mass $\exp(-(2+o(1))B)$. A typical-member bound leaves its cross-block products undetermined. [LC-09/10](../../research/2026-12-07/principia_talisman_conductor/SELECTION.md) |
| Every selected far sum is nonpositive | At $q=1$ donor receipts have negative values at $B=31,67$ and positive ones at $B=259,1021$. PS-05 evaluates fixed $q$ in $O(B\log B)$ integer operations **after replay**, with operands potentially $O(B)$ bits. Small-shell agreement with brute force and origin integration is a finite calibration. [Sweep validation and signed values](../../research/2026-12-07/principia_talisman_sweep/VALIDATION.md) |

For the weaker rung R1 define $p_B$ as the fraction of raw returns $(U_{n+2}-U_n)/16$ in the middle half modulo one. With $\delta_B=2/[(8B+1)(8B+2)(8B+3)]$, #745 proves $1-|W|^2\ge p_B(1-2\pi\delta_B)/2-4/B$ for its one-tick-shifted unit harmonic. Thus $\liminf_B p_B>0$ gives R1, then R0. A periodic $1/7$ return hits on two of three ticks. The donor's 46,315 finite classifications and the Hausdorff-dimension bounds on bad laws cannot certify the selected all-shell premise. **R1 and R0 remain OPEN.** [#745 NIBBLE](../../research/2026-12-07/bbp_observer_talisman/NIBBLE.md) · [Main XXVI ladder](../PI_NORMALITY_FRONTIER.md)

When $h=l-n$, the new [selected-pair estimate](SELECTED_PAIR_ESTIMATE.md) bounds the $B^{-2}$-normalized count with $d_{n,l}\le h/(1024B^3)$ by $O(1/\log B)$. At the wider radius $Wh/B^3$ with $W=1+\lfloor\log_2B\rfloor$, the second estimate localizes all but $O(B^2\log\log B/\log B)$ ordered pairs in that tip to a tube of radius $h/(WB^3)$ about $(r_P(n+1)-r_P(n+h+1))/15$ in the signed gap, with the earlier clock first. The locked seed can occupy this tube. [MC-01](../integration/main_xxvii/MATHEMATICAL_AUDIT.md) bounds occupation of a separately chosen center per lag at radius $h/[B^3(1+\lfloor\log_{16}B\rfloor)^2]$ by $O(B/\log B)$ starts, uniformly in that center. MC-02 sharpens this to $O(B/\log B+B^4w/h)$ raw or cofactor hits, simultaneously for all $0\le w\le h/B^3$, every lag $1\le h<B$ and every center chosen for that lag. The short returns share a single reduced rational alias. At $w=h/(B^3\log B)$, summing over the lags and both orientations gives $O(B^2/\log B)$ pairs, including after the far-mask restriction. The center in SP2 varies with the start clock even at a fixed lag. [MC-02 proof and sharpness boundary](../integration/main_xxvii/MATHEMATICAL_AUDIT.md)

**SP3, a sharp deficit on the full far mask.** Each pair contributes the deficit $15-K_1(t)=\min(16,256d)$ from the maximum. SP2 bounds the lost comparison weight of exceptional pairs by $o(1)$ in the unnormalized sum. Summing the moving-center lower bound and using $r_P(n+1)=15/(64n^2)+O(n^{-3})$ gives
$$
\liminf_{B\to\infty}\big(15|S_B|-B^2L_B(1)\big)\ \ge\ 12-16\log 2.
$$
The locked seed attains equality. Thus SP3 gives an order-$B^{-2}$ saving from the normalized maximum, while the locked normalized far sum tends to 15. [SP3 proof, Riemann sum and sharpness](SELECTED_PAIR_ESTIMATE.md)

TARGET PS integrates the tent over its whole fixed support $d<1/16$. That wider signed occupation bound remains **OPEN**. The separate RH program requires a source-derived completed Weil form with prime powers, Gamma/pole terms and its admissible test domain. No arrow in this DAG has RH as a hypothesis or a conclusion. [RH handoff](../RH_HANDOFF.md)
