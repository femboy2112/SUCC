# Mathematical audit of the selected carry criterion

**Verdict.** The fixed-width criterion of #749 is an equivalence on the authentic every-tick chronology. The asymptotic upper bound on its signed far sum is **OPEN**. An independent curvature argument below bounds how many selected differences can lie in any sufficiently short arc chosen per lag. It complements the [central-arc estimate](../../principia/SELECTED_PAIR_ESTIMATE.md). The missing estimate concerns the full tent of fixed radius $1/16$. [Integrated proof](../../principia/PROOF_SPINE.md) · [Pinned PS-01–05 proof](https://github.com/femboy2112/SUCC/blob/7171c78787981102266bde9829cc9271294c277c/research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

## Independent checks of the implications

| Claim and authority | Check, including the limiting case |
|---|---|
| LC-01–04, paper source authentication | Write $P=gA,Q=gC$ for the instantaneous envelopes. Then $L=gAC$ gives $L(r_P-r_Q)=C(Pr_P)-A(Qr_Q)$, which determines $Pr_P\bmod A$. Small positivity selects the representative at $n\ge2$. The true first force exceeds the selected $2/15$ by 3. The cumulative $H_n$ is a lattice of differences. The denominator of $x_n$ may be larger. Multiplying the anchor recurrence by $H_n$ makes $c_n$ integral by nested divisibility. |
| TF-01–05, second paper authentication method | At $2m\le n$, the new state has unit coefficient in the signed step-two difference. The prescribed valuation fixes its residue modulo $2^{2m+v_2(m!)}$. The odd fresh denominator is invertible. One residue in the permitted interval suffices for uniqueness. The cofinal anchor variant of TF-04 uses its inherited theorem. The authentic-prefix decoder needs the specified signatures at subsequent clocks. |
| PS-01, finite identity and Fourier analysis | Two points at separation $t$ share a translated $m$-bin with probability $(1-m\Vert t\Vert)_+$ for $m\ge2$. At $m=1$ that probability is one everywhere. The future-bin origin $16u$ is also Haar. Thus $K_q(t)=F_{16q}(t)-F_q(16t)$. The two autocorrelation spectra agree at every $h=16k$, including zero. All other coefficients are $\operatorname{sinc}^2(\pi h/(16q))$. The coefficients sum to $K_q(0)=15q$. Full-cloud energies and full nested-grade differences are nonnegative. The latter follows from $\lvert\sin(16t)\rvert\le16\lvert\sin t\rvert$. A masked sum has pair phases without a squared absolute value. The integrated increments telescope with the same origin-independent mask and $B^{-2}$ normalization across grades. |
| PS-02, uniform paper bound | Each $F_m$ has circular Lipschitz constant at most $m^2$. Composing with multiplication by 16 costs a factor 16 for the second term. Two displaced endpoints change a pair difference by at most $2\delta$. The masked bound $2(16^2+16)q^2\delta$ holds across seams. For the two transports use $\delta=1/H_B$ and $(8B+1)^{-2}$. |
| PS-03, equivalent fixed-width criterion | Each row of the omitted ordered-pair mask has at most $(2K+1)M_B$ entries. Endpoint blocks obey the same prime-gap bound as complete blocks by considering the nearest primes on both sides. BHP gives $M_B=O(B^{21/40})$. With $K=\lfloor B^{1/5}\rfloor$, the near-cost exponents are $21/40+1/5-1=-11/40$ and $-11/40+1/5=-3/40$. PNT alone pays a slower $K_B$ with $K_B M_B/B\to0$. Hence $L_B(1)=A_z(1)+o(1)$. Every primitive coefficient has positive weight at this width. The shift from $16^a h$ to $h$ costs at most $2a/B$ for each fixed $a$. Prefix subdivision uses integer halves, with at most one residual clock per cut. Conversely, subtract prefixes at $B,2B$, then apply dominated convergence to the fixed summable spectrum. |
| PS-03, sufficient growing-width alternative | For a fixed primitive witness of amplitude $\epsilon>0$ on a subsequence, #741 gives exponent $13\epsilon^2/24$ per signed-digit level. HB-06 uses $\lfloor(\log_{16}q)/2\rfloor$ levels. Its binning norm error is $O_h(q^{-1/2+(\log_{16}3)/4})=o(1)$. At $q=16^{\lfloor(\log_{16}B)/5\rfloor}$ this gives exponent $13\epsilon^2/(240\log16)$ in $B$. Joint translation preserves the modulus of each full character coefficient. The mask is charged afterward. Thus a persistent witness forces polynomial growth, and a subpower upper bound would suffice. |
| PS-04, exact expression and open estimate | Multiply the recurrence for $k_l/H_l$ by $H_l$, expand from $n<l$, subtract $(H_l/H_n)k_n$, then reduce modulo $H_l$. This gives the $(16^{l-n}-1)$ term and the weighted sum of integer $c_t$ in the spine. The reverse ordered pair has the same distance. At $q=1$, $B^2 L_B=16\sum_{\rm far}(1-16d)_+-\#\mathrm{far}$. Full positivity and the paid mask control the lower side. The upper side on every sufficiently late shell is missing. |
| PS-05, exact algorithm with finite calibration | On denominator $D$, a nonzero $m$-tent has integer distance $\le\lfloor(D-1)/m\rfloor$. For $m=2$ and even $D$, this excludes the antipode with zero weight. Two disjoint half-intervals on the tripled array count a duplicate at the center once per occurrence. The block window inserts a clock once and deletes it at most once. Counts and coordinate sums evaluate the linear tent on each side. Sorting, queries and updates cost $O(B\log B)$ integer operations per fixed resolution after source replay. Operand size grows with $B$. |

Classical inputs here are Weyl's circle criterion, the radix orbit characterization of normality, PNT for the odd lcm and relative gaps, and the BHP large-$x$ prime in $[x-x^{0.525},x]$ for the polynomial mask schedule. The TA entropy identities apply to finite probability tables with zero-mass cells omitted. TV, KL and uniform-grid quadratic energy use their respective normalizations. Entropy increments follow from the chain rule. Passing to a stationary entropy rate requires an invariant limiting law and the stated order of conditioning. These implications have paper-proof authority. [BHP](https://doi.org/10.1112/plms/83.3.532) · [#741 sparse-bank proof](../../../research/2026-12-07/persistent_mode_boundaries/SINGLE_RESIDUE_ENERGY.md) · [TA-04–09](../../../research/2026-12-07/principia_talisman/DUAL_VOLUME.md)

## Independent review of the selected arithmetic estimates

**XXVII-SP1, bounded central-arc occupation (paper deduction).** Put $\delta=h/B^3$. Integrating $-r'$ on $[n+i,n+h+i]$ gives a strictly positive drive difference between $15\delta/256$ and $15\delta/4$ on the shell. Cofactor rounding adds less than $1/H_B$ to a signed difference. A tip hit thus gives a raw lift of magnitude at most $2\delta/1024$. After one step the lift is below $-2\delta/1024$ and continues decreasing. Its magnitude is at most $(2/1024+1/4)16^s\delta$. For $s\le\lfloor\log_{16}(1/\delta)\rfloor$ this stays below half a turn, proving the advertised separation even across the circle seam. The count remains an upper bound on any submask. The resulting normalized saving concerns this lag-dependent strip. [Derivation and executable](../../principia/SELECTED_PAIR_ESTIMATE.md)

**XXVII-SP2, moving-center localization (paper deduction).** Let $\theta_{n,h}=T_n-T_{n+h}$ and $g_{n,h}=(r(n+1)-r(n+h+1))/15$. The raw positive gap in the locked control fixes the orientation. The completed gap equals $t_{n,h}-\theta_{n,h}+a_{n+h}-a_n$ modulo one. Integrating $0<r''(u)\le45/(2u^4)$ gives $0\le g_{n,h}-\theta_{n,h}\le\delta/(10B)$ because $\sum_{j\ge1}(j-1)16^{-j}=1/225$. Write $W=1+\lfloor\log_2B\rfloor$. Away from the $g_{n,h}$-tube, a hit in the wider tip forces the completed gap distance into $[\alpha,\beta]=[\delta/(2W),(W+1)\delta]$. In any segment of $1+\lfloor\log_{16}(1/(2\beta))\rfloor$ consecutive clocks, begin at its first visit. Magnitudes then grow by factors of 16 through its end without wrapping. Such a segment has at most $1+\lfloor\log_{16}(\beta/\alpha)\rfloor$ visits. Uniform summation over $h$ gives the claimed $O(B^2\log\log B/\log B)$ exceptions. MC-01 below allows any single center *per lag*. The center $g_{n,h}$ itself changes with the starting clock, outside that quantifier.

**XXVII-SP3, sharp constant deficit (paper deduction).** On the PS far mask the exact unnormalized deficit is $\sum_{S_B}\min(16,256d_{n,l})$. Outside the tip it dominates $256g_{n,h}$, while inside the narrow tube it dominates $256(g_{n,h}-\delta/W)$. The exceptions from SP2 and the omitted near pairs each number $o(B^2)$. Each excluded comparison weight is $O(B^{-2})$, so their total cost is $o(1)$. For an independent check of the factor of two, sum the rational centers first over the lag:
$$
256\cdot 2\sum_{B\le n<l<2B} g_{n,l-n}
 =\frac{512}{15}\sum_{B\le n<2B}(3B-1-2n)\,r(n+1).
$$
The coefficient counts appearances of $r(n+1)$ as the first member minus appearances as the second. Using $r(n+1)=15/(64n^2)+O(n^{-3})$ gives $8\int_1^2(3-2u)u^{-2}du=12-16\log2>0$. This constant lower bound applies to $15\#S_B-B^2 L_B(1)$. After division by $B^2$ it saves only order $B^{-2}$ from the trivial maximum. The changed locked seed attains the limiting constant since each difference lies within $H_B^{-1}+\delta/(10B)$ of its rational center, an $o(1)$ error after summation. Independent execution of the selected-pair script reproduced the three shells, all engineered returns and locked enclosures. The original zero-seed far defect floors are 86,261, 249,158 and 615,247 at $B=83,137,211$. These values certify the finite arithmetic only. [Selected-pair probe](../../../research/main_xxvii/selected_pair_probe.py)

## Arbitrarily centered short arcs on the actual carry differences

**MC-01 (paper deduction).** Write $b=16$, let $B$ tend to infinity through integers, $1\le d<B$, $I_{B,d}=[B,2B-d)\cap\mathbb Z$, $L=\lfloor\log_b B\rfloor$, and
$$
w_{B,d}=\frac{d}{B^3(L+1)^2}.
$$
For all sufficiently large $B$, uniformly in $d$ and in every center $\theta\in\mathbb R/\mathbb Z$,
$$
\#\{n\in I_{B,d}:\Vert v_{n+d}-v_n-\theta\Vert\le w_{B,d}\}
  = O(B/\log B).
$$
Each lag may have its own center $\theta_{B,d}$, including one chosen after the shell is known. Consequently $O(B^2/\log B)$ ordered pairs lie in these arcs, also after restriction to the PS far mask. For reversed pairs use the corresponding orientation. The result applies to $x$ as well. Summing over $m_B$ arcs per lag incurs the explicit multiplier $m_B$.

**Proof.** Use the real extension of the authentic rational forcing $r(t)$. In the positive split, write $A=8t-7$, $C=A+j$, and let the coefficients of $1/(AC)$ be $6,4,5$ for $j=3,4,5$. On $B+1\le t\le2B$ one has $8B<A,C<16B$. Differentiating each term gives
$$
-(1/(AC))'=8(A^{-2}C^{-1}+A^{-1}C^{-2}),\qquad
(1/(AC))''=128(A^{-3}C^{-1}+A^{-2}C^{-2}+A^{-1}C^{-3}).
$$
In particular $0<-r'(t)<1/(2B^3)$ and $r''(t)\ge1/(16B^4)$. The second inequality allows the center to vary across lags.

Let $y_n=x_{n+d}-x_n\bmod1$. After $s$ simultaneous source steps, with both pairs inside the shell, the exact difference equation gives
$$
 y_{n+s}=b^s y_n-D_s(n)\pmod1,\qquad
 D_s(n)=\sum_{j=1}^s b^{s-j}\big(r(n+j)-r(n+j+d)\big).
$$
The derivative estimates integrated across length $d$ and the first term of the geometric sum give, throughout the admissible real interval for $n$,
$$
 0<D_s(n)<\frac{b^s d}{30 B^3},\qquad
 -D_s'(n)\ge\frac{b^s d}{256 B^4}.
$$
If two raw differences $s$ clocks apart lie within $\varepsilon$ of the same center, then
$$
 \Vert D_s(n)-(b^s-1)\theta\Vert \le(b^s+1)\varepsilon .
$$
For $s\le L$ and $\varepsilon\le 2w_{B,d}$, $b^s\le B$. The span of $D_s$ and twice the tolerance in the last display together have length less than one for large $B$. At most one integer translate of that permitted interval can meet the range. Monotone spacing of $D_s$ bounds the number of such starts by
$$
 1+\frac{2(b^s+1)\varepsilon\,256 B^4}{b^s d}
 \ \le\ 1+544\,\varepsilon B^4/d .
$$
With a constant drive and a resonant center this spacing argument would fail.

Among the hit clocks, those with no hit in their preceding $L$ clocks are $L+1$ apart. Every other hit has a short return counted in the preceding display. Thus the total is at most
$$
 \left\lceil\frac{B-d}{L+1}\right\rceil+
       L\big(1+544\,\varepsilon B^4/d\big).
$$
For the actual cofactor, $x_n-v_n=a_n\in[0,1/H_B)$, so the two-clock discrepancy is $<1/H_B$. By $\log H_B\sim2B$, $H_B^{-1}<w_{B,d}$ uniformly even at $d=1$ for sufficiently large $B$. Apply the raw estimate with $\varepsilon=w_{B,d}+H_B^{-1}\le2w_{B,d}$. The central-arc theorem retains the larger radius $c d/B^3$ at its specific center by using the sign in the one-step difference. At an arbitrary center an exact short return can occur.

**Boundary and hostile control.** With the alternative seed $-\pi/16$ and original forcing, the completed orbit is identically zero and the raw phase equals $-T_n\bmod1$. Its positive-lag raw differences equal $T_n-T_{n+d}$ modulo one. The positive split gives $0<T_n-T_{n+d}\le C d/B^3$ by termwise integration of $-r'$ over length $d$, using $-r'(t)\le C B^{-3}$ for all $t\ge B+1$. Every difference is inside the fixed tent for large $B$. Its kernels converge uniformly to 15, including the far entries. Yet the proof of MC-01 applies to these raw differences as it uses the actual drives and is uniform in the initial phase. Covering the fixed tent by these short arcs does not supply its desired upper bound. PS-02's transport for a fixed Lipschitz kernel also gives no shrinking-arc count for the completed clock. The declared source for MC-01 uses $U_0=0$.

**Finite falsification opportunity.** Run the [probe](moving_center_probe.py) with Python. The independent rational four-pole replay checks the drift identity, range and 1,407 lower spacings at $B=64,257$, lags $1,5,\lfloor B/2\rfloor$. The maximum number of genuine records in any specified-width arc was one on all six fixtures for both $x$ and $v$. To exercise short-return logic, each of nine controls chooses $\theta=D_s(B)/(b^s-1)$ and shifts the first raw lag difference to $\theta$. Adding $(\theta-y_B)/(b^B(b^d-1))$ to the seed realizes this shift. It gives an exact return at shift $s$, and the code checks the necessary interval and spacing count. These are finite tests of the formulas. The residual interval $w_{B,d}<\Vert v_{n+d}-v_n\Vert<1/16$ is the part of the fixed-width tent still requiring an upper estimate.

### One rational alias for all short returns

**MC-02 (paper deduction).** With the same lag and center quantifiers, let $\delta=d/B^3$. Simultaneously for all radii $0\le w\le\delta$ and all sufficiently large $B$, the raw or cofactor hit count is
$$
 O\left(\frac{B}{\log B}+\frac{B^4w}{d}\right).
$$
In particular one may use $w=\delta/(1+\lfloor\log_{16}B\rfloor)$ and obtain $O(B/\log B)$ hits at each lag, hence $O(B^2/\log B)$ ordered pairs in the specified arcs on the far mask. MC-01 controls each shift separately. The improvement comes from proving that all short-return shifts near any given center must use the same rational.

**Proof.** Take $L'=\lfloor(\log_{16}B)/2\rfloor$ and denote $S_s=16^s-1$. From the derivative formula above $r''(t)\le 2/B^4$ on $[B+1,2B]$. Write $D_j^*=r(n+j)-r(n+j+d)$, $g_n=D_1^*/15$. Double integration gives $0\le D_1^*-D_j^*\le 2(j-1)\delta/B$ for the admissible shifts. The weights $16^{s-j}$ sum to $S_s/15$. Since $\sum_{j\ge1}(j-1)16^{-j}=1/225$ and $16^s/S_s\le16/15$,
$$
 0\le g_n-D_s(n)/S_s\le\delta/B.
$$
Choose a real representative of the center $\theta$ once for the entire lag. As above, cofactor hits give raw hits of radius $\varepsilon=w+H_B^{-1}$, at most $2\delta$ eventually uniformly in $d$. If two such hits start $s$ clocks apart, $1\le s\le L'$, choose the integer $p$ satisfying $\lvert S_s\theta-D_s(n)-p\rvert\le(16^s+1)\varepsilon$. It follows that
$$
 \left|\theta-\frac{p}{S_s}-g_n\right|\le 2\varepsilon+\delta/B.
$$
We have $0<g_n<\delta/30$ and $\delta<B^{-2}$. Every such rational is within $6/B^2$ of the same $\theta$, independently of both $n$ and $s$. All reduced denominators are at most $16^{L'}\le\sqrt B$. Two distinct rationals with such denominators are separated by at least $1/B$, by cross multiplication. Hence for $B>12$ there is at most one possible rational $\lambda$ across **all** short-return starts and shifts for this lag and center. This also covers a circle seam because the inequalities use the one fixed real lift of $\theta$ and integers $p$.

If $\lambda$ exists, every start having a later hit within $L'$ ticks satisfies $\lvert g_n-(\theta-\lambda)\rvert\le2\varepsilon+\delta/B$. For real start time $n$, the same positive curvature bound used in MC-01 gives $-g_n'\ge\delta/(240B)$. Monotonicity places all these starts in a single interval containing $O(1+B\varepsilon/\delta)$ integers. The other hits have no successor hit within $L'$ clocks and are mutually separated by at least $L'+1$. They number $O(1+B/\log B)$. Finally $B H_B^{-1}/\delta\le B^4/H_B=o(1)$, which proves the stated bound. The same proof applies directly with $\varepsilon=w$ on the raw phases.

**Scope and falsifier.** Two different reduced aliases at admissible shifts of one sufficiently late shell, lag and center would contradict the separation step. The [exact probe](moving_center_probe.py) includes a residue $7/15$ whose two short returns at shifts 1 and 2 first appear as $7/15$ and $119/255$. It constructs the lag drive from the source poles at $B=65{,}537$ and checks both integer roundings and the uniform drift approximation. The locked control above concentrates every lag in a strip of width $O(\delta)$ around zero. For $d\le B/2$, covering that strip by a fixed number of arcs of radius $c\delta$, with fixed $c>0$, shows why no uniform $o(B)$ bound at radius $c\delta$ follows for arbitrary centers from the same forcing alone. MC-02 also allows no dependence of $\theta$ on the starting clock $n$. SP2's surviving moving tube lies outside its quantifiers.

## Hostile models and scope of the verdict

| Proposed promotion | Receipt and verdict |
|---|---|
| Scalar support, poles or finite moments certify the selected law. | #706 exhibits rational forcing histories with matched finite prefixes, analytic data and both normality outcomes. #716 preserves compatible CRT tacks and specified finite sets of primary places while changing the source. #727 chooses zero at every hidden stay of the fifteen-cell record and obtains a nonnormal lift of the entire observed record. These projections do not determine the verdict. [#706](../../../research/2026-12-06/interferentia_gemini/TWINS.md) · [#716](../../../research/2026-12-06/interferentia_additive_tacks/PROTECTED_RIVALS.md) · [#727](../../../research/2026-12-07/observer_rivals/FIFTEEN_CELL_RIVALS.md) |
| Sharp local source guards imply global mixing. | #744 all-order analytic shadows incur large fresh denominators. #748 low-height shadows lose a higher-order signature. In the LC envelope class add $1/g_n$ to both genuine forces at one clock. The change preserves the exact null and violates smallness. Enforcing both contracts authenticates a history. A statistical defect of that same history supplies no alternative forcing for this uniqueness argument. [#744](../../../research/2026-12-07/interferentia_mixed_history/RIVALS.md) · [#747](../../../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) · [#748](../../../research/2026-12-07/interferentia_talisman/SHADOWS.md) |
| First digits, one period, finitely many modes or full support give Haar. | A periodic de Bruijn cycle matches any specified finite word depth. A biased iid digit law has full support with an incorrect digit frequency. A uniform bank of sixteen roots annihilates all primitive modes but collapses under $T_{16}$. A periodic digit cycle may have each digit exactly once. Counting the same Fourier coefficient repeatedly yields no lower bound on distinct modes. #741 proves distinctness by signed-digit uniqueness. [Finite trials](../../../research/2026-12-07/persistent_mode_boundaries/FINITE_TRIALS.md) · [Primitive projection](../../../research/2026-12-07/persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md) |
| A flat normalized twin, common mask, binary isometry or exact observer suffices. | Dropping the weighted readout or transformed transport in the unit-input gauge changes the scalar. Identical streams on a common mask have exact diagonal resonance even if their marginals are flat. The mixed decoder $\lfloor16x\rfloor=[-\{16x\}]_{16}$ requires the odd-denominator residue. A real future bin alone cannot evaluate it. On the full odd lattice the exact future fixes its predecessor, so unbounded conditioning at fixed sample saturates the deficit. A collector admitting only hits misses the complement, with zero inclusion probability there. [Gauge](../../../research/2026-12-07/interferentia_normalized_weight_twin/GAUGE.md) · [Dual-volume controls](../../../research/2026-12-07/principia_talisman/DUAL_VOLUME.md) · [Access](../../../research/2026-12-07/bbp_observer_talisman/ACCESS.md) |
| All signed masks are positive or every finite far value is nonpositive. | An off-diagonal pair at distance $1/2$ has $K_1=-1$. Equal points give 15. On the genuine cofactor the recorded fixed-width far value is negative at $B=31$ and positive at $B=259$. Changing a seed by $1/16$ preserves every raw phase from clock one while changing the unwrapped history. The source, mask and normalization all matter. [Signed rational sweep](../../../research/2026-12-07/principia_talisman_sweep/VALIDATION.md) |
| The R1 middle-nibble test resolves normality. | In #745 a positive lower shell density of genuine middle-nibble hits would imply R1 then R0. The periodic $1/7$ control hits on two of three clocks. The true-source premise remains open. [NIBBLE](../../../research/2026-12-07/bbp_observer_talisman/NIBBLE.md) |

Source identities, the finite transforms, the equivalence and the scoped short-arc deductions have paper-proof authority. Each numerical replay has finite scope. TARGET PS, R0, R1, base-16 normality of π and RH retain their open status.
