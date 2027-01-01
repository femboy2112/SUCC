# PRINCIPIA OCCUPATIONIS SINGULARIS
## Fixed-source precision exhaustion, reserve-charge exclusion, and dual-pole flux

Stacked additive continuation of [PRINCIPIA DEBITI CAUDALIS](../principia_debiti_caudalis/README.md), #1145 at f2b31bbd9aa3cd6e47c3347cc0c49605655596ce. Direct mathematical antecedent: [RC, PRINCIPIA RESERVAE CAUSALIS](../principia_reservae_causalis/README.md), especially RC-01, RC-05, RC-07b and the refuted finite-payload conjectures. Leah's objective is to exclude the singular adele occupation sector using the original arithmetic reserve, not to assume independence, reset the source, or discard carry.

**Verdict.** We obtain actual exclusion of the virtual poles for the normalized, native reserve-charge observer on every fixed positive source; an explicit uniform modulus-decay estimate on the injective branch; a sharp distinction between finite original-address expenditure and potentially unlimited carry expenditure; a height-priced adaptive raw-time descent discriminator; and the exact necessary dual-pole flux law on a hypothetical reference-like escape. The reserve-charge measure is NOT ordinary time occupation. Exclusion in the latter measure is still open. We give a genuine positive-source family refuting source-uniform equivalence of the two measures, and a constructive zero-quotient arbitrary-recharge family. Neither a Collatz proof nor an assumption of an actual escaping integer is claimed.

## 1. Categorical source, occurrence, and observation measure

Use the native lawful marked occurrence category (Ascensio AG-1/AO-1). Its objects retain original source, actual chronological position and signed carry, with contiguous segments as arrows and no resetting the original source when a residual quotient vanishes. At block endpoints the uniquely parsed completed discharge history maps to the actual odd-step history, by DC01. The coordinate and quotient readouts factor through their actual kernel pairs. Gamma/Talisman are derived reads of the same marks, not independent evidence.

There are two probability measures on the first J actual odd positions of one original source:

    time_J({j}) = 1/J,
    charge_J({j}) = gamma_j / sum_{k<J} gamma_k.

The second is the normalized increment of a native Gamma carry lane, derived below. For a fixed finite history they are equivalent as measures on occurrences, but their Radon-Nikodym ratio is not uniformly bounded as J grows. Pushing either through the same adelic residue report does not identify their laws. The proof target separates them instead of inferring one from the other.

Domain for the native Newton implementation: positive canonical odd source h0 (c0=0). The analytical actual-odd reserve-charge exclusion applies to any positive odd starting source, by the accelerated map itself. No real growth cap is assumed.

## 2. Exact original-address expenditure

### OS01. Source-payload versus retained-carry precision (PROVED LOCAL)

As in NR/IDC, fix the initial canonical unit u0 and its initial sign sigma in {1,5}. The normalized initial quotient is q=(u0-sigma)/6>=0. Complete word w_i cuts a source cell

    q = v_i + m_i q_i,
    m_i=2^V_i * 3^(H_i-1), 0<=v_i<m_i,
    q_i=floor(q/m_i).

In the actual Newton child, K_i=m_(i+1)/m_i is an integer multiple of 2^(r_i+a_(i+1)). Exact nested congruences give a unique digit d_i=(v_(i+1)-v_i)/m_i in [0,K_i-1], and

    q_i = d_i+K_i q_(i+1), q_(i+1)=floor(q_i/K_i).

All ternary records are included in K_i. Write b_i=bit_length(q_i), with b=0 for q_i=0. Then the arithmetic precision used by the next binary pair obeys the budget

    min(r_i+a_(i+1), b_i) <= b_i-b_(i+1).

Proof: division by at least 2^s, s=r_i+a_(i+1), reduces positive bit length by at least s, or gives quotient zero if s>=b_i. The nonnegative sum telescopes, bounded by b_0. As an explicit accounting convention allocate this finite precision first to r_i and then to a_(i+1); the combined inequality does not depend on that allocation. This is not a claim that independent stochastic bits were produced. The residual precision (r_i+a_(i+1))-min(r_i+a_(i+1),b_i) is carried precision rather than expenditure of additional initial quotient digits. Every subsequent precision increment after exhaustion is of this latter type. Ternary records may exhaust payload earlier, not later.

The executed expansion length at block i>=1 is a_i, not the prospective a_(i+1). Including initial L0 and deleting the unperformed outgoing length by DC01 gives an exact source-relative bound on the total executed lengths allocated to original-address funding:

    executed_funded_length <= L0+bit_length(q).

All remaining executed length is carried length by this convention. Since the total actual chronology J_n tends to infinity, the original-address-funded fraction vanishes on any infinite positive-source history, including root. In particular any raw singular time sector of positive limiting mass must be accounted for entirely by the retained carry, up to a finite initial budget. This does NOT bound the latter.

The exact source-relative cancellation is also retained rather than just its degree. For the affine deck

    P_i*u_i=Q_i*u0+C_i,
    Q_i=3^(sum earlier L), P_i=2^V_i*3^B_i,
    C_(i+1)=3^L_i*C_i+P_i*(2^r_i-1).

The numerator N_i=Q_i*u0+C_i has v2(N_i)=V_i, precisely because the realized unit u_i is odd. Thus v2(u0+C_i/Q_i)=V_i as an exact cancellation depth. The real height and 3-adic valuation of this number are not replaced by the 2-adic valuation. Gamma reconstructs the original ordered C tape (and inverse), Talisman checks actual signed carry ports, and Newton checks the child modulus and digit. The carried precision accounting is tested on these same exact numerators. Once q_i=0, u_i is the carried unit offset, with no remaining lift choice.

### OS02. Arbitrary next-rank recharge at zero quotient (PROVED LOCAL, hostile control)

The tempting source-uniform inference q_i=0 => bounded carried expansion is false, stronger than RC-R2's finite example. For every specified a>=2 construct an odd positive L such that

    v2(5*3^L+1)=a+1.

Start L=1, since 5*3+1=16 is divisible by 8. At depth j>=3, a lift L -> L+2^(j-2) toggles the next congruence bit, since v2(3^(2^(j-2))-1)=j (induction by squaring after the first square 9). Preserve divisibility through j=a+1, then choose the lift for exact valuation. Add the full period 2^a modulo 2^(a+2) to make L>=3 without changing the prescribed rank. All this uses exact modular powers.

Take the canonical head h=5*2^L-1, with u0=5 and q=0. Odd L gives r=v2(5*3^L-1)=1. The actual discharge is y=(5*3^L-1)/2>h, c_next=0, and v2(y+1)=a. Newton's binary digit is zero; no residual original quotient is consumed. The entire next length a is carried in the convention of OS01. A next block of length a is genuinely available; its initial unit valuations expand from y. There is no asserted bound on the later discharge or on the total excursion.

Source height increases with a; the initial exponent L contains source information, and is already charged separately in OS01. Hence this family refutes a uniform bound from *residual* quotient zero, not a bound depending on the original fixed source. The exact original-source cap on carried cancellations remains the obstruction.

## 3. The native Gamma charge excludes singular occupation

### OS03. Exact actual-odd reserve charge (PROVED LOCAL)

Recover RC's signed reserve, not a newly invented energy. For the accelerated positive odd sequence x_j and k_j=v2(3x_j+1), put

    V_j=sum_{i<j} k_i,
    s_j=2j-V_j,
    delta=log2(4/3),
    z_j=s_j-delta*j=j*log2(3)-V_j,
    gamma_j=2^(-z_j)=2^V_j/3^j.

The actual ordered affine Gamma numerator satisfies

    2^V_j*x_j=3^j*x_0+C'_j,
    C'_(j+1)=3*C'_j+2^V_j.

Therefore with the exact ordinary carry product A_j of DC01 / RC-01,

    A_j=1+C'_j/(3^j*x_0)=gamma_j*x_j/x_0,
    A_(j+1)-A_j=gamma_j/(3*x_0),
    sum_{j<J} gamma_j=3*x_0*(A_J-1).

All values are rational exactly. The positive measure charge_J is thus normalized native Gamma carry increment, not a physical energy or an arbitrary smoothing of time. In an actual discharge block of length ell, gamma at position j from the block start is gamma_start*(2/3)^j. The next block's initial gamma is gamma_start*(2/3)^ell*2^r. These are genuine executed clocks, no borrowed a_next. The joint (-1,-1) cell occurs at block positions max(0,c-c_i)<=j<=ell-b for a port of depths b,c. Summing the finite geometric weights gives the exact charge measure of this entire cell without materializing unused tail positions. Literal independent accelerated replay checks the weights, charge sum and all deep counts.

### OS04. Uniform fixed-source deep-cell charge bound (PROVED LOCAL / uses RC-07b)

For clarity, recover the RC-07b equal-time-separated origin estimate. Let S consist of positive integer states on an injective shortcut orbit (equivalently, its images at any common later shortcut time are distinct); any subset also has this property. Use U(x)=x/2 for even x, (3x+1)/2 for odd x. For X=2^N, N>=256, U^N(x)=(3^s x+c)/X with c<=3^N-X and parity words bijective with residues modulo X. If X^(13/20)<=x<=X and s<=3N/5,

    U^N(x)/x <= X^(-1+(3/5)log2 3)+X^(log2(3/2)-13/20)
               < X^(-1/25).

The exact exponent gaps follow from 3^17<2^27 and 4/85-1/25>1/256, 21/340-1/25>1/256. Heavy parity words number at most X^(39/40) from the binomial weight (3/2)^s and rational test (5/4)^40/(3/2)^24<1/2. Smaller sources number at most X^(13/20); distinct images of the other states fit below X^(24/25). Thus #S intersect [1,X]<=3 X^(39/40). For N<256 use trivial count and 2^256<128^40 to obtain the uniform 128 X^(39/40) bound at dyadic origins. This is the inherited RC proof, reproduced here to specify its domain. It is not a density assertion about arbitrary translated windows or a finite distinct prefix that may later merge.

Each shell [2^j,2^(j+1)) consequently contributes at most 256*2^(-j/40) to sum 1/x. Since (64/63)^40<2, the sum over shells above j>=L is <=16384*2^(-L/40). In particular an injective odd orbit (whose shortcut expansion is injective) has finite reciprocal occupation sum. Thus A_J increases to finite A_inf, gamma_j=x0*A_j/x_j, and sum gamma_j is finite. This is the fixed-source signed excess summability of RC-07.

New quantitative refinement on the virtual point: let D=2^b*3^c>=2. In S intersect {x=-1 mod D}, positive x have x=kD-1 and 1/x<=2/(kD). Put d=ceil(log2 D), X=2^(40d). Up to X, summing over these possible lattice points yields <=2(40d+1)/D (use H_K<=1+log2 K and K<=X). Above X, the RC dyadic bound is <=16384*2^-d<=16384/D. Thus

    sum_{x in S, x=-1 mod D} 1/x <= (16386+80d)/D = B(D).

This is a source-native restricted reciprocal occupation estimate, of order log(D)/D, sharper here than simply using the unrestricted RC floor tail D^-1/40.

Since gamma_j<=x0*A_J/x_j and sum gamma_j=3x0*(A_J-1), for every finite prefix of an injective source,

    charge_J(x=-1 mod D)
        <= A_J/[3(A_J-1)] * B(D)
        <= (x0+1/3) * B(D).

The second inequality uses A_J>=A_1=1+1/(3x0). Use min with 1. The condition of equal-time separation refers to the underlying orbit, not just the observed finite distinctness. The first bound is sharper with the actual carry product. Both are uniform in J at fixed x0 and tend to zero with either depth growing. No statistical limit is required to calculate the finite charge.

For an eventually periodic orbit, there are only finitely many odd states along the entire history, including any preperiod. None is -1; their joint depths are bounded, so all sufficiently deep cells have zero occupation, for either measure. An injective orbit is the alternative for a deterministic positive map. Thus for EVERY fixed positive odd source, charge occupation has no singular mass at binary or diagonal adelic -1 in any weak limit, without assuming Collatz. For an injective source the normalized charge measure actually converges in total variation on occurrence indices to the finite total charge law (sum gamma finite); its pushforward is atomic on actual positive states, not on virtual poles. This conclusion is genuinely global in the specified measure, not a theorem in ordinary time.

### OS05. Reserve-weighted discharge pole exclusion (PROVED LOCAL)

At actual discharge x=t_i before the non-unit valuation k=r+1, r>=1, the signed negative contribution is localized by 3x+1 divisible by 2^k, hence at 2-adic pole -1/3 for high k. This is not the diagonal -1 rail. Define the unnormalized impulse weight at the odd position j as r_j*gamma_j, where r_j=k_j-1 (zero on unit steps). Normalize by sum gamma_j (finite measure, not necessarily probability).

For D=2^b, the pole cell has 3x+1=mD and x=(mD-1)/3>=mD/6. Also r<=log2(3x+1). For x<=X=2^L, L=40b, m<=4X and r<=L+2. Sum r/x over this cell below X bounded by 6(L+2)(L+3)/D. Above X the shell weight is <=256(j+3)2^(-j/40); summing with geometric factor <=63/64 bounds the high tail by 256[64(L+3)+4096]/D. Therefore with

    I(D)=[6(L+2)(L+3)+256(64(L+3)+4096)]/D,

the normalized reserve-charge impulse mass in that pole cell is <= (x0+1/3)*I(D), or the sharper factor A_J/[3(A_J-1)]. It decays as O((log D)^2/D). The unrestricted log-weighted reciprocal sum is finite too by the same dyadic origin estimate, so the weighted impulse has finite total mass on an injective orbit. Periodic sources again have finite coordinate support and bounded r. Thus the virtual discharge pole has no atom in the reserve-charge impulse measure for any fixed positive starting integer. No 3-adic coordinate is assigned to -1/3 (it is not in Z_3).

### OS05b. A convergent arithmetic reserve-transform family (PROVED LOCAL)

The same RC origin estimate gives more than the exponent-one charge. On an injective positive-source orbit A_j is uniformly finite and gamma_j=x0*A_j/x_j. For real s>39/40, the dyadic shell estimate makes sum gamma_j^s finite: each shell contributes at most a source-dependent constant times 2^(-(s-39/40)j). Inserting a single factor r_j costs at most a linear factor in j, so the corresponding impulse sum is finite as well. Hence all normalized charge-power occupation measures at real s>39/40 exclude the two virtual atoms (eventual periodic sources again have finite coordinate support). For injective sources the positive-weight Dirichlet-type sum

    Z_h(s)=sum_j gamma_j^s

is holomorphic for Re(s)>39/40 by absolute locally uniform convergence, taking gamma_j>0 and its ordinary real logarithm. The threshold is sufficient, not asserted sharp. This is a transform of the authentic signed reserve, NOT the order parameter of the native Gamma convolution or a substitution for the Riemann zeta function. The raw time observer at s=0 has weights all one, so the infinite sum diverges on every infinite trajectory; analytic continuation, if available, does not turn the continued function into that probability normalization. Exclusion for this whole positive-weight family therefore still cannot be passed to raw chronology without an additional uniform theorem.

## 4. Why this exclusion cannot simply be transferred to time

### OS06. Occurrence-law separation and lawful finite-source hostile family (PROVED LOCAL / REFUTATION)

The occurrence likelihood ratio is exactly

    d charge_J/d time_J(j) = J*gamma_j / sum gamma_k.

It is not uniformly comparable to 1 on an escaping source. On an injective source the charge sum converges, whereas uniform time escapes every fixed finite occurrence set. Taking first finitely many positions that contain charge at least 1-epsilon (for large J) makes their time mass tend to zero; hence TV(time_J,charge_J) on occurrence indices tends to one. This is a statement about occurrence measures, not a blanket claim about all observable projections.

Even in actual finite positive histories, no source-independent transfer bound on deep residue occupation follows. Take h=2^(4m)-1, initial block length 4m, incoming c0=0. With binary port depth 2m and ternary depth m, the joint cell consists exactly of positions m<=j<=2m. Raw chronological mass is (m+1)/(4m), tending to 1/4. Charge mass is exactly

    (2/3)^m * [1-(2/3)^(m+1)] / [1-(2/3)^(4m)],

tending to zero. These are lawful finite blocks; source height grows with m. This refutes a uniform-in-source implication that small reserve charge forces small raw time mass, but does NOT exhibit one fixed escaping source.

For a reference-like hypothetical escape, DC04 requires raw joint deep occupation of order delta=log2(4/3) near the virtual diagonal (the binary atom is supported on the ternary -1 by DC07). OS04 gives its reserve charge going to zero with cell depth. Any comparison assigning a common upper modulus of continuity from charge to raw mass on this fixed-source family of deep cells would contradict that reference-like escape. More quantitatively the ratio of limiting raw deep mass to upper charge bound must grow at least of order D/log D for fixed x0 as the neighborhood shrinks. Such a transfer estimate on the selected original source would be a new rigidity theorem. It cannot be obtained by globally identifying the measures: that is refuted above. The correct proof obligation is a selective raw-time/charge comparison on virtual cells, or a separately proved restriction on actual carry-generated long rails, plus an exclusion of persistent histories that violate the proposed reference rank law.

## 5. Height-priced raw-tail exclusion at increasing resolution

### OS07. Exact finite adaptive source gate (PROVED LOCAL)

The source-fixed chronological opposition is now explicit. In a prefix of n completed blocks let J,R,D_n,B_n be DC01–02's executed length, discharge excess, shifted carry product and integer carry ceiling B_n. Let L_* be the maximum executed block length (not the unperformed next length). A block of length L_* has terminal input x+1>=2*3^(L_*-1), by exact binary/ternary rail transfer. Thus with H_* the maximum executed odd input,

    2*3^(L_*-1) <= H_*+1 <= (h0+1)*(3/2)^(J-1).

This prices long carried rays against actual fixed-source growth. Put r4=(1/n) sum min(r_i,4). If r4>=7/4, B_n/n<=1/20 and X_n>=h0, DC02 with rational slope 17/10 implies

    J/n >= (17/10)*(7/4)-1/20 = 117/40.

Against reference Geom(1/2) with mean 2, clip at L_*. The mean discrepancy is at least 37/40; total variation on that bounded alphabet is at least 37/[40(L_*-1)] (L_*>1 by the non-descent inequality). Full expansion-rank TV is no smaller by data processing. The pinned RC origin bound also makes the carry ceiling uniformly source-relative in the equal-time-separated regime: with floor f and L=floor(log2 f), sum 1/X_i <= K=16384*2^(-floor(L/40)) (or 384 instead of 16384 if L>=255 using the 3 rather than 128 origin constant). Since ln(3/2)>1/3 and ln D_n<=sum 1/X_i, B_n<=ceil(3K). Thus B_n/n<=1/20 at n>=20 ceil(3K) on that regime. This is a source-relative carry bound, not a bound on cumulative signed reserve, and does not assert equal-time separation from a finite observed prefix. DC02's distinct-arrival bound gives a separate finite certificate without that infinite-domain assumption.

If a source is non-descending yet approaches the reference expansion law to TV epsilon under this discharge/carry hypothesis, it must reach

    H_*+1 >= 2*3^(37/(40 epsilon)).

Together with the previous source-specific upper bound this constrains observer resolution versus executed height/time, not a stopping bound. In particular TV=o(1/L_*) is impossible in such a window sequence. This conclusion does not require any prior reference-like raw time assumption.

A local high-rank threshold uses even less than full expansion TV. Set

    m = ceil(log2 L_*)+2,    C=sum min(ell_i,m),
    p_tail=# {ell_i>m}/n.

The executed tail length satisfies J-C<=n L_* p_tail. If C/n<=17/8 and the above discharge/carry hypothesis holds on a non-descending endpoint, then p_tail>= (4/5)/L_*. But reference P(G>m)=2^-m<=1/(4 L_*). Consequently

    p_tail-2^-m >= 11/(20 L_*).

This yields an exact **adaptive descent gate**: under the discharge/carry hypothesis, whenever C/n<=17/8 and the tail excess is strictly smaller than 11/(20 L_*), the original source strictly descends (and its canonical head is smaller). A fixed finite sample does not imply this gate eventually passes. It is a necessary *quantitative* mismatch for selected non-descent: either detectable clipped expansion-mean excess at resolution O(log L_*), or rare-event tail excess at that resolution. The possible L_* grows with the realized history, not merely the initial bit count. The implementation validates the peak inequality, the finite certificate and exact TV using sparse counts. Long expanding controls can evade the discharge hypothesis; they must not be mislabeled as counterexamples.

## 6. Exact time-sector balance between the two virtual poles

### OS08. Dual-pole raw-time flux law (PROVED LOCAL, conditional on escape and reference marginals)

At complete-block horizon n, actual J,J_n and R=R_n, define finite proxies

    beta_n=1-2n/J,   eta_n=(R-2n)/J,
    g_n=log2(X_n/h0)/J,  e_n=log2(A_J)/J.

These proxies may be negative on finite arbitrary histories; they are not assumed to be probability masses at finite horizons. The exact retained ordinary carry identity of DC01 gives

    g_n = log2(3/2) - R/J + e_n,
    beta_n - eta_n - g_n = log2(4/3) - e_n.

Now assume one hypothetical nonrepeating positive odd orbit and both geometric macro rank marginal frequencies. On any subsequence with J/n->tau in [2 lambda,infinity] by DC04 and R/J->rho (bounded by escape and e_n->0), g_n->g>=0. The binary virtual -1 occupancy atom has exact mass beta=1-2/tau: for each fixed b, the fraction there is 1-C_n(b-1)/J -> 1-g_(b-1)/tau, where g_m=2(1-2^-m) is the reference clipped mean. Take b->infinity. This exact atom value needs only marginal agreement, unlike the full Haar-mixture identification of DC06. DC07 forces this slice to ternary -1 and Haar on the real logarithmic phase.

Consider separately the raw discharge impulse measure I_n=(1/J) sum_i r_i delta_(t_i), where t_i is actual pre-discharge odd state. It has total mass R/J, not necessarily one. At binary depth b>=2, the pole cell 3t_i+1==0 mod 2^b is precisely r_i>=b-1. Its impulse mass is

    R/J - (1/J) sum_{i:r_i<=b-2} r_i.

Under the reference r marginal assumption each fixed bounded sum per n tends to sum_{k<=b-2} k*2^-k. Weak subsequential limits therefore have exact atom eta=rho-2/tau>=0 at binary -1/3 after b->infinity. No ternary coordinate or real phase distribution for this atom is claimed. The rest of the impulse measure is absolutely identified under the stronger full block hypothesis below.

Since e_n->0 (indeed uniform source-relative raw carry bound under RC), we obtain the exact raw-time balance

    beta = log2(4/3) + g + eta.

In particular beta>=log2(4/3). If no discharge mean escapes (R/n->2) then eta=0; if additionally logarithmic growth per odd step tends to zero then beta is exactly log2(4/3). If the escape grows exponentially in odd time or hides excess discharge impulse, the required virtual -1 occupation is larger. For tau=infinity use 2/tau=0 in all formulas. This is a balance of distinct occupation/impulse measures and a real growth rate, not a conservation assertion about physical energy. In contrast OS04–05 exclude both atoms in the *reserve-weighted* sector. Invoking those exclusions for the raw measures would be an invalid change of measure.

For completeness, under full reference block-frequency agreement (DC06 hypothesis), the raw discharge impulse measure has full binary weak-limit decomposition

    I = (2/tau)*(k(x)-1)*Haar_odd(x) + eta*delta_(-1/3),

where k(x)=v2(3x+1) is finite Haar-a.e. On any clopen cell away from -1/3, the weighted per-block discharge indicator is bounded (r bounded by the cell depth), and determined by finitely many following actual labels via DC05. Its reference expectation is twice the Haar integral of (k-1) on that cell, by the geometric residual-memorylessness argument of DC06: sum reference offsets and use E[ell]=2, noting only the discharge position has nonzero excess rank. Full finite block-law convergence gives those bounded counts per block, divide by J/n. The unrestricted integral of k-1 under odd Haar is 1; the remaining mass at the pole is eta. This does not identify the regular ternary/real joint law, nor can marginal agreement alone justify the full decomposition.

## 7. Verification

Fresh ordinary holdout: 1,365 canonical sources in [8195,12289], all with
original quotient exhausted by discharge 24; 55,252 executed odd steps,
8,090 funded by the declared initial/address convention and 47,162
carried. Independent literal accelerated replay agrees with every exact
charge and joint/pole count at the tested ports. 1,364 actual endpoints
descended and one (10087 -> 13667) did not at that horizon, not a
counterexample claim. No adaptive-gate pass in this short holdout (the
carry/observational hypotheses need not hold); all four independently
seeded 180-discharge reference-designed positive lifts passed the
adaptive descent gate. These are deliberately realized finite words,
not fixed-source time samples. Zero-quotient recharge ranks 2 through
12 verified on selected exact modular lifts. For the lawful family
h=2^(4m)-1 at m=64, raw joint mass is 65/256 while normalized carry
charge is about 5.37e-12, exactly represented as a rational in the
receipt. Root, high ternary record, long expansion, real peak comparison,
local original-source quotient, and dual-pole impulse controls retained.

## 8. Proof frontier

Experiments use independently written actual accelerated replay for the complete odd sequence and every gamma weight. Source reserve accounting and original affine numerator are checked via the parent Newton/Gamma/Talisman interfaces, root, record, long expanding, reference-designed and arbitrary zero-quotient recharge controls. Charge and time at large initial all-ones rails are explicitly distinguished. Equal-time separated infinite occupation is a paper proof with exact RC constants, not a claimed long numerical escape.

The strongest new exclusion is on the carry-charge observer, for every positive source. The strongest raw-time finite result is the height-priced adaptive gate. The raw singular virtual points are still possible as weak/time limits in the current proof closure; their flux is quantified. A global solution needs actual same-source suppression of the raw carried tail or a forced statistical/observer law that makes the adaptive gate unavoidable. It also needs to address persistent histories that do not mimic the reference marginal law (including potential cycles). Original payload exhaustion, quantized virtual pole exclusion in a finite-weight observer, and finite computation cannot be promoted to that result. See [claim ledger](CLAIMS.md), [provenance](PROVENANCE.md), and [receipt](receipt.json).
