# PRINCIPIA DEBITI — trivial-cycle normalization, binary loans and ternary repayment clocks

2026-12-12. Author cue: the trivial Collatz cycle has a computational-information signature; normalize the arithmetic process against it; large defective runs borrow from future support via binary/Frobenius/ternary coupling, with repayment. Steelman: an exact signed arithmetic ledger, transfer of valuations between places, a future endpoint congruence and a necessary repayment price. This is not a physical energy-time uncertainty law, retrocausality or a proof that real vacuum enforces repayment.

Base Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. Read AGENTS.md. Additive draft only; no existing core, canonical ledger or archive modifications. Read-only donor context:
- CONVOLUTIONIS #879 c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe, README CN-01/03/04: parity convolution, fixed-point rails, variance/odometer, finite odd runs. We retain its distinction between actual positive integer orbit and formal parity chart.
- FIDELITATIS #890 83b0656bae5f7a9359c884f1961b6e3fc34cbd5d, CONCURRENT.md FD-12: any finite word admits terminating rescue lifts; ternary odometer isometry. DE-04's general rescue existence repeats this inherited mechanism with an explicit modular clock; new focus is the all-one block's exact minimum direct-return cost, arbitrary terminal target, and debt-delay countercontrol.
- OILY-MACARONI #883 1f6c9f327553d59579becea9829306b622662e0a, #884 fb75242d61acc23b854f8d8608e26af7c50325af, DIAGONALIS #900 07c973e89e522e4475d088ac87d98c31f7f8e0df (PR descriptions): selected escape, finite lifts, hostile sign/height controls; no independent complete proof audit. SUPERSTITUM #881 and SOCIETATIS #888 metadata: distinguish reference and selected pressure.
- Accessible author chat context: binary bare successor, Frobenius as a proposed intermediate form, ternary realization, positive trivial-cycle journal (10)^n and matched variance rail V_n=(4^n-1)/3. These are motivations, not an imported identity between characteristic-two Frobenius and characteristic-three arithmetic. The concrete Frobenius/lifting operation below is the unit-group cubing map in Z_3; it is explicitly typed.
- Classical background: Bernstein–Lagarias, The 3x+1 conjugacy map, DOI 10.4153/CJM-1996-060-x; Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), DOI 10.1017/fmp.2022.8, https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/almost-all-orbits-of-the-collatz-map-attain-almost-bounded-values/1008CC2DF91AF87F66D190C5E01C907F. Tao's almost-all logarithmic-density result is not universal. Elementary LTE/unit group and geometric-cylinder counts are derived as needed; no priority claim.

## DE-01. Exact normalized debt and a selected descent gate (PROVED LOCAL)

On positive odd integers let C(x)=(3x+1)/2^a, a=v2(3x+1)>=1. The positive trivial cycle is C(1)=1, a=2. Let x_j=C^j(x_0), a_j=a(x_j), K_m=sum_(j<m) a_j, D_m=2m-K_m, and gamma(x)=log_2(4x/(3x+1)). Then

    log_2(x_m/x_0)=D_m-sum_(j<m) gamma(x_j).

Proof: telescope the exact ratio at each step. gamma(1)=0, gamma(x)>0 for x>1, gamma increasing, gamma(x)->gamma_inf=log_2(4/3). This is a dimensionless information/action ledger, not physical energy. The debt increments are +1 when a=1, zero when a=2, and negative when a>=3; the drag gamma(x) remains positive even on a=2 away from 1.

If x_j>=x_0>1 for every j<=m, then D_m>=m gamma(x_0). In particular for x_0>=5 the bound is m log_2(5/4). Thus for every odd x>1, existence of a finite m with D_m<m gamma(x) forces some strict descent below x. Collatz is EQUIVALENT to the assertion that every odd x>1 has such an m: sufficiency by strong induction (even integers reduce to odds), necessity because reaching 1 makes all subsequent a=2 and D_m eventually constant. Even the weaker universal condition liminf D_m/m<gamma(x) would suffice and is equivalent. A nontrivial positive periodic orbit of period m has D_m/m exactly its strictly positive average gamma. A nonrepeating positive trajectory goes to infinity (only finitely many integers in any bounded set), so its Cesaro average gamma tends to gamma_inf and

    D_m/m=gamma_inf+log_2(x_m/x_0)/m+o(1),
    liminf D_m/m>=gamma_inf.

The probability model where a_j are independent geometric with P(a=k)=2^-k has mean debt zero, but its laws do not apply without proof to the selected integer trajectory. Tao's result does not pay this debt.

A second exact normalized affine ledger retains the additive carry. Let A_m=2^K_m, B_m=3^m, C_m=sum_(j<m)3^(m-1-j)2^K_j with K_0=0. Then A_m x_m=B_m x_0+C_m and

    Delta_m=A_m-B_m-C_m
           =sum_(j<m)3^(m-1-j)2^K_j(2^a_j-4),
    A_m(x_m-1)=B_m(x_0-1)-Delta_m.

Proof by induction using 2^a_j(x_(j+1)-1)=3(x_j-1)+4-2^a_j. Thus the true signed relative action is weighted by the previous 2-adic clock and the later ternary multipliers; bare counts do not determine it. Capture at time m iff Delta_m=B_m(x_0-1); positivity gives Delta_m<=B_m(x_0-1). The inequalities are identities/necessary conditions, not an independently derived coercive estimate.

## DE-02. Exact two-place information transfer along the +/-1 rails (PROVED LOCAL)

For a=1, C(x)+1=(3/2)(x+1); for a=2, C(x)-1=(3/4)(x-1). Thus on the first rail v2(x+1) decreases by 1, v3(x+1) increases by 1; on the second (x!=1), v2(x-1) decreases by 2, v3(x-1) increases by 1. The first expands the positive real displacement from -1, the second contracts the positive displacement from +1. They are different fixed-point charts, not a physical rotation.

For any odd positive x write x=2^(m+1)u-1 with u positive odd; m=v2(x+1)-1>=0. Its maximal initial run of a=1 has length exactly m, and

    x_j+1=2^(m+1-j)3^j u  (0<=j<=m),
    x_m=2*3^m u-1, v3(x_m+1)=m+v3(u).

Proof: a=1 iff x=3 mod4, so induction and the final v2(x_m+1)=1 show exactness. If x>1, x_m>1. Its subsequent maximal run of a=2 has length

    r=floor((v2(x_m-1)-1)/2)=floor(v2(3^m u-1)/2).

Indeed a=2 iff x=1 mod8, and the valuation decreases by two each such step. Final valuation of x_(m+r)-1 is 1 or 2; next a is respectively 1 or >=3. The r neutral steps preserve D=m while spending real displacement through gamma. In particular 4^r divides 3^m u-1, giving a size-dependent bound r<=log_4(3^m u-1). If the entire prefix of length m+r never descends below x_0>1, DE-01 gives

    r <= m(1/gamma(x_0)-1).

This is a genuine uniform constraint on the length of a neutral delay RELATIVE TO NO DESCENT, not an unconditional deadline for debt clearance. On positive trajectories real drag can pay for a descent without making D zero.

## DE-03. Transported future tags and exact single-step repayment spectrum (PROVED LOCAL)

After an a=1 block of length m, take ANY actual subsequent suffix w of r>=1 accelerated steps with A=2^K, B=3^r, C as in DE-01 for that suffix, ending at y. Exact forward affine composition gives

    A y+B-C=B(x_m+1)=2*3^(m+r)u.

Hence v2(Ay+B-C)=1 and v3(Ay+B-C)=m+r+v3(u). If 3 does not divide u, the original loan length is read exactly from the future endpoint AND authenticated suffix word: m=v3(Ay+B-C)-r. This is an arithmetic record, not a backward causal signal. If only y is retained, the suffix cannot be silently dropped.

In the special case r=1, let a>=2 be the first non-borrowing valuation, and let y be its positive odd output, necessarily prime to 3. Then

    2^(a-1)y+1=3^(m+1)u.                          (1)

For fixed m and odd positive y with 3 not dividing y, the complete set of possible a is one residue class modulo 2*3^m:

    a-1 = discrete_log_2(-y^(-1) mod 3^(m+1))
              mod 2*3^m,   a>=2.

Proof of primitive-root order: v3(4^k-1)=1+v3(k) (for 3∤k use geometric sum mod3, then cubing 1+3^t v raises valuation exactly one). Since 2 has order 2 modulo 3, ord_(3^r)(2)=2*3^(r-1)=phi(3^r). This is the explicit binary/ternary unit-group lift. All units are powers of 2. It is not an identification with a separate abstract Frobenius operator.

Conversely each positive exponent e=a-1 in the congruence class yields the odd positive integer u=(2^e y+1)/3^(m+1), hence x_0=2^(m+1)u-1; DE-02 gives exactly m initial a=1 steps and (1) gives next valuation a and endpoint y (y odd). Thus the classification is necessary AND sufficient, with strictly increasing seed in e. The simple real lower bound is e>=log_2((3^(m+1)-1)/y). Across all possible y, for 2<=a<=A there are exactly min(A-1,2*3^m) residue classes in the ternary unit group that permit that next step after m loans. This finite cardinality is not a probability law of selected endpoints.

For y=1, the unique exponent class is e=3^m mod 2*3^m: the element -1 is the unique nontrivial element of order 2. Consequently the minimum direct-rescue valuation and corresponding minimal seed are exactly

    a_min=1+3^m,
    x_min=2^(m+1)(2^(3^m)+1)/3^(m+1)-1.

For m>=1, log_2(x_min+1)=3^m+(m+1)(1-log_2 3)+log_2(1+2^(-3^m)). Thus this one-step direct-rescue price in binary precision is exponential in m and minimal seed is double exponential. Examples m=1: 3 -> 5 -> 1 (a=4); m=2: 151 -> 227 -> 341 -> 1 (a=10); m=3: minimal seed 26512143, a=28. At m=0 the minimal seed is the trivial cycle. This does NOT assert every actual orbit repays in one step, or that such a large repayment is mandatory for arbitrary multi-step return. It specializes the inherited FD-12 rescue mechanism and sharpens it with an explicit price and arbitrary target classification.

## DE-04. Hostile repayment controls and exact delay (PROVED LOCAL)

(A) Choose Mersenne seed x=2^(m+1)-1 (u=1), m>=1. Its first non-borrowing valuation is a=1+v2(3^(m+1)-1), so

    a=2                  if m even,
    a=3+v2(m+1)          if m odd.

For odd t, 3^t-1=2 mod4. For even t, factor 3^t-1=(3^(t/2)-1)(3^(t/2)+1); elementary repeated squaring gives v2(3^t-1)=2+v2(t). Thus the very next step repays at most O(log m) binary divisions, far less than the m owed for large m. There is no mandatory instantaneous full repayment. This is an actual positive integer control, not a hypothetical journal.

(B) A fixed loan length m>=1 can be followed by arbitrarily many neutral a=2 steps, even on trajectories that eventually reach 1. For any r>=0 choose w=1^m 2^r, length l=m+r, with affine A,B,C. Choose a positive a solving

    2^(K+a) = A+3C mod 3^(l+1),

where A=2^K, B=3^l. RHS is a unit; the same primitive-root argument gives one class of a mod2*3^l, necessarily even since reducing mod3 gives 2^a=1. Take a sufficiently large representative (a>m+2) so x=(A(2^a-1)/3-C)/B>0. Then x is odd integer. Affine cylinder legality follows by backward induction: from A y-C divisible by B and C=3 C_previous+A_previous, modulo3 one obtains 2^a_last y=1 mod3, so previous odd integer exists; remove last step and iterate. Forward trajectory from x positive is then legal, ends w at y=(2^a-1)/3 and the next step reaches 1. The a=1 run length exactly m and neutral run exactly r if r>0 (a>2 after w). D remains m throughout the neutral block. Thus any proposed deadline depending only on m for full repayment fails even on terminating trajectories. This does not contradict DE-02's conditional no-descent deadline; these trajectories can descend while still carrying debt. General finite-word rescue is inherited FD-12/DG, not claimed as a new universal lifting theorem.

(C) Under the declared reference of uniformly distributed odd u modulo 2^(m+1), immediate full debt clearance a-2>=m requires 3^(m+1)u=1 mod2^(m+1). It is precisely one of 2^m odd residues, fraction 2^-m. This is also the natural relative density within the corresponding initial loan cylinder; it is not a conditional law along an individual selected trajectory. Positive integer seeds can satisfy or fail this condition, so an ensemble estimate cannot prove eventual repayment.

## DE-05. The actual proof target (OPEN)

Define the source-selected debt on the positive integer orbit, with no rerandomization, no deletion of additive carry or substitution of future endpoint. Prove a universal recurring subcritical debt bound (DE-01), or a strictly weaker direct descent theorem. The minimal nonterminating source would require every prefix to carry linear debt; a divergent source must sustain asymptotic rate >=log_2(4/3), a cycle exact positive mean. The new two-place tag exposes the source-conditioned information that such a survivor must retain. Its exact modular restrictions do not rule out a long sequence of loans and partial repayments. Finite-prefix rescue constructs other seeds and cannot repair a fixed selected trajectory. Need a selected-source estimate involving terminal height, protected chronological word and actual mixed residue law, not just uniform reference 3-adic mixing. No physical uncertainty law or causality beyond the declared arithmetic identities.

Claim ledger: DE-01–04 PROVED LOCAL (elementary exact derivations with inherited identities identified); DE-R1 "fixed loan length forces bounded full-repayment delay" REFUTED by DE-04B; DE-R2 "one-step full repayment always occurs" REFUTED by DE-04A; DE-C1 universal selected debt gate OPEN and equivalent to Collatz; DE-C2 physical energy/future-support identification UNVERIFIED. TLICA: contact exact on finite actual words, source-map adequacy requires retained suffix, reference law not selected-source evidence. Distinguish \(\phi\) discrimination on finite apertures from unresolved global \(\sigma\) identification; no aggregated truth score.

Validation: see probe.js and VALIDATION.md. No core changes or manual CI dispatch. Full local checkout unavailable, repository-wide suite/provenance/observer/ordinal/Lean/hosted CI not certified. Draft only.
