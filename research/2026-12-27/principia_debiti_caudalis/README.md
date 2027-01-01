# PRINCIPIA DEBITI CAUDALIS
## Executed-clock tail coercivity, local Newton readout and the singular adelic rail

Stacked continuation of [PRINCIPIA INDISTINGUIBILITATIS CAUSALIS](../principia_indistinguibilitatis_causalis/README.md), #1144 at 3d02dc186a02d120188e817edc81a727ba33eb72. Leah's target is fixed-original-source expansion-tail coercivity, retaining Gamma, Talisman and Newton carry rather than assuming a reference law of an individual integer.

**Main results:** a strictly retrospective tail certificate on the actual executed clock, a fixed bounded-resolution two-clock descent gate, and a conditional singular occupation theorem. If a hypothetical escaping source imitates the geometric macro rank marginals, at least log2(4/3) of its asymptotic actual-time occupancy concentrates arbitrarily close to the virtual diagonal (-1,-1) in the 2/3-adic places. Its real logarithmic phase on that singular slice remains Haar. With full reference block frequencies, along each subsequential mean executed length the binary occupation law is exactly a Haar/point-mass mixture. No asserted universal restriction excluding this singular sector for positive integer sources, and no Collatz proof.

## 1. Categorical clock correction: realized versus prospective

Use the Ascensio category of actual marked occurrences over a single original source, with contiguous chronological segments as arrows. Factor each actual odd trajectory at the discharges whose binary valuation is greater than one. The factorization is unique: cut immediately after each non-unit valuation. Each finished block is marked by its executed length ell_i>=1, excess rank r_i>=1, original input X_i, actual output X_(i+1), canonical head h_i and phase c_i. Its expansion into odd-step arrows is

    1^(ell_i-1), r_i+1.

Concatenation gives a functor from completed marked block histories to actual odd histories, restricted to block endpoints. The inverse parse on its image is uniquely determined by the non-unit valuations and original occurrence tags. Prefix deletion at block endpoints commutes. This is not an inversion of the signed canonical-head clock: the chronological expansion uses the actual phase and never fabricates reverse/forward events. Arbitrary odd-step windows may end in a partial block, which remains a partial record rather than a completed discharge.

Start at canonical h0=X_0 with initial L0 and c_0=0. RF/RE and IDC supply the canonical rail: X_i+1 in the following display means X_i plus the integer one, not a chronological subscript.

    X_i + 1 = 2^ell_i * 3^c_i * u_i,
    L_i = ell_i+c_i,
    ell_0=L0, ell_i=a_i for i>=1,
    X_(i+1)=y_i, h_(i+1) <= X_(i+1).

Here a_(i+1) is the next binary rank read in the discharge mark, not an executed time length at that mark. Define

    J_n=sum_{i<n} ell_i,      R_n=sum_{i<n} r_i,
    A_n=sum_{i<n} a_(i+1),   S_n=sum_{i<n}(L_i-c_(i+1)).

The exact balance is

    J_n=A_n+L0-a_n,
    S_n=J_n-c_n.

Thus the former IDC expansion statistic A_n includes the outgoing rail length a_n, which has not yet been executed. We replace it by J_n in the tail charge. The signed head clock S_n likewise differs from actual chronological J_n; do not truncate or replace the extra endpoint terms silently.

The native Newton cell continues to compile the same original u0, with M_n, U_n, P_n, Q_n, C_n and the exact affine equality P_n*u_n=Q_n*u0+C_n (here P_n denotes affine denominator only). Gamma reconstructs the chronological C pulse history and its inverse; Talisman decodes signed P,Q,C,V,S. Actual block labels are precisely the left_labels of RF after deletion of incoming c_i unit steps. The code verifies the full co-terminal seam and Gamma/Talisman replay when requested, using RF.history(marked=True) and RE.gamma_marks through IDC.native_history. Those reports share source and marks; they are not independent witness families.

## 2. Exact past-funded tail budget

Define the shifted carry product D_n and ordinary carry product E_n (both distinct from the affine denominator):

    d_i=(X_(i+1)+1)/(X_(i+1)+2^-r_i),
    D_n=prod d_i,
    e_i=(X_i+1)/X_i * (2^r_i X_(i+1))/(2^r_i X_(i+1)+1),
    E_n=prod e_i.

The actual block identity follows by ell_i-1 unit valuations and the final discharge:

    2^r_i X_(i+1)+1=(3/2)^ell_i*(X_i+1).

Consequently, *exactly*,

    (X_n+1)/(X_0+1)=(3/2)^J_n * 2^-R_n * D_n,
    X_n/X_0=(3/2)^J_n * 2^-R_n * E_n.

The second identity has E_n=prod over ALL actual preceding odd states x of (1+1/(3x)), since each odd step obeys this unshifted relation. We retain both products. D_n agrees with the original complete rail carry product, now with correct executed clock and actual endpoint instead of head endpoint. Bounds: 1<d_i<1+1/X_(i+1), and 1<e_i<1+1/X_i.

### DC01. Original-source real-length credit (PROVED LOCAL)

At each completed block start X_i (not its prospective endpoint), binary depth ell_i is constrained by

    2^ell_i <= X_i+1=(X_0+1)*(3/2)^J_i*2^-R_i*D_i.

Indeed 2^ell_i divides X_i+1. Equivalently

    ell_i <= log2(X_0+1) + J_i*log2(3/2) - R_i + log2(D_i).

This charges a long rail against the original source and previously realized growth, not a newly seeded integer. It is an upper bound on the next individual expansion length, NOT a monotone finite reserve: the real-height credit can itself grow if earlier steps expand. Even once the Newton source quotient is zero the carried offset may grow. The exact witness keeps the affine source cell, the actual start and both products. There is no inference from finite source bit length to a bounded cumulative number of valuations.

### DC02. Distinct-arrival carry and retrospective finite tail inequality (PROVED LOCAL)

For distinct positive odd arrivals X_1,...,X_n all >=f>=3, order the arrivals and use X_(j)>=f+2(j-1) in that ordering. Since (1+1/x)^2 <= (x+1)/(x-1), telescoping gives

    D_n^2 <= (f+2n-1)/(f-1).

This is RF's exact distinct-discharge envelope, now used on the executed clock. It does not apply to repetitions, including root. Let B_n be the least integer B>=0 with (3/2)^B>=D_n, computed via exact powers; B_n=O(log n) under distinctness and f>=3. A uniform finite bound is B_n<=floor(n/20) for n>=140: RHS of the square bound is <=n+1, and (3/2)^(2 floor(n/20))>=n+1. For k=floor(n/20)>=7, use (9/4)^k>=20k+20, checked at k=7 and preserved by multiplication by 9/4.

For cutoff m>=1 define

    C_n(m)=sum min(ell_i,m),    R_n(m)=sum min(r_i,m),
    T_n(m)=J_n-C_n(m).

Let lambda=log(2)/log(3/2). If actual endpoint X_n>=X_0, the exact shifted product implies

    J_n + log_(3/2) D_n >= lambda R_n,
    T_n(m) >= lambda R_n(m)-C_n(m)-log_(3/2) D_n.

For any positive rational p/q<=lambda, certified by 3^p<=2^(p+q), the finite integer certificate is

    q*T_n(m) >= p*R_n(m)-q*(C_n(m)+B_n).

In contrast to IDC05 this uses no L0 slack, no a_n from the next rail, and the actual executed endpoint. The bound is only required when X_n>=X_0; its strict violation certifies actual descent. On a non-descending canonical head history the actual arrival cannot be below X_0, so this also excludes such a survivor. In particular p=17,q=10 is exact. The code checks the equivalent sufficient descent predicate p*R_n(m)>q*(J_n+B_n); it is not a necessary condition for descent.

## 3. A bounded two-clock discriminator

A block of length ell has ell-1 consecutive unit valuations, then a non-unit discharge. The number of start positions with m consecutive unit valuations fully within that completed block is max(ell-m,0). Crossing a completed block boundary would encounter a discharge and cannot qualify. Thus

    T_n(m) = # executed start positions of m consecutive unit valuations,
    F_n(m)=T_n(m)/J_n = 1-C_n(m)/J_n.

This identity is exact, including the final endpoint and without lookahead. Equivalently the corresponding odd state is x==-1 mod 2^(m+1). At a block's position j, 0<=j<ell,

    x_j+1 = 2^(ell-j)*3^(c_i+j)*u_i.

Hence m ones iff ell-j>=m+1.

Under IDC01's completed source ensemble the pairs (r_i,a_(i+1)) are iid with independent geometric coordinates P(G=k)=2^-k. Since actual lengths ell_i=a_i after the initial block, the reindexed complete block pairs (ell_i,r_i) for i>=1 are iid as well, by independence of both coordinates at every macro time. The initial deterministic length does not affect asymptotic reference occupation. In this reference ensemble E[G]=2 and E[min(G,m)]=g_m=2(1-2^-m). The renewal expansion of such independent blocks yields

    E[(G-m)_+]/E[G]=2^-m.

This is also the probability of m unit valuations under odd 2-adic Haar. These are matching *reference targets on two clocks*, not an assumption of temporal iid for any selected integer, nor equality of their finite-population marginal laws.

### DC03. Uniform bounded-observer descent gate (PROVED LOCAL)

Use m=4. Compare the two empirical clipped distributions of ell and r to clipped G on {1,2,3,4}. The target is (1/2,1/4,1/8,1/8); clipped mean 15/8. Compare the executed-clock binary event F_n(4) to target 1/16. Suppose all three distances

    TV(Law_emp(min(ell,4)), Law(min(G,4))),
    TV(Law_emp(min(r,4)),   Law(min(G,4))),
    |F_n(4)-1/16|

are <=1/10, and B_n/n<=1/20. Then bounded expectation differences are <=3/10, giving

    R_n(4)/n >= 63/40,  C_n(4)/n <= 87/40,
    F_n(4) <= 13/80,
    J_n/n = (C_n(4)/n)/(1-F_n(4)) <= 174/67.

But the exact rational inequality

    (17/10)*(63/40) = 1071/400 > 174/67 + 1/20

forces (17/10)*R_n(4)>J_n+B_n. Thus the original source strictly descends: X_n<X_0, hence h_n<=X_n<h0. No probabilistic step in this implication. Conversely, any distinct-arrival non-descending prefix of at least 140 discharges with arrivals >=3 must violate at least one of these three bounded tests by more than 1/10. For hypothetical nonperiodic escape the endpoint eventually exceeds its source and distinct arrivals are >=3, so this is a uniform late-window discriminator, irrespective of whether a rank tail is uniformly integrable. A least-source nonroot cycle does not qualify for the distinct-arrival bound after repetition; the exact gate with its actual B still applies whenever its hypotheses hold.

This is stronger than just announcing that an unbounded mean must differ: two lawful clocks expose a selected non-descending source with a fixed finite report. The gate does NOT prove all sources eventually pass the three comparisons. Many perfectly lawful descending paths also fail them; passing is sufficient, not necessary. A long expanding source control fails the clipped expansion comparison, and the root fails both marginal comparisons. Both are retained.

## 4. Conditional singular occupancy, with exact local addresses

### DC04. Executed-clock occupation coercivity (PROVED LOCAL conditional on escape and marginal agreement)

Consider one nonrepeating actual positive odd orbit. It escapes every finite set. Arrivals are distinct, never root, and D_n has the logarithmic envelope above. All sufficiently late actual endpoints exceed the original source. Suppose its macro rank marginals match the reference geometric frequencies (no assumption of first moments). Reindexing the expansion ranks changes a clipped sum by at most m plus the initial term, so for every fixed m,

    C_n(m)/n -> g_m,   R_n(m)/n -> g_m.

Since R_n>=R_n(m) and g_m increases to 2, liminf R_n/n>=2, and DC02 implies liminf J_n/n>=2*lambda. In particular, along completed blocks,

    liminf F_n(m) >= 1-g_m/(2*lambda).

The same lower bound holds over arbitrary actual odd-time horizons: between J_n and J_(n+1) the additional positions lie in the incomplete unit-run, with at most m-1 extra unavailable terminal starts. Adding these positions cannot decrease the limiting lower fraction. Hence

    lim_{m->infinity} liminf_{time->infinity} F_time(m)
        >= 1-1/lambda = log2(4/3) = 0.415037... .

No time after the observational endpoint is charged. The quantifier order matters; every finite path has eventual zero deep-tail counts when m is increased past the longest rail. Empirical odd-state residue measures live on compact odd Z_2. Along any weak subsequential limit, the clopen cylinders x==-1 mod 2^(m+1) have at least the lower masses above. Continuity of measure from above proves

    mu_time({-1}) >= log2(4/3).

This atom is a statement about an occupation limit, not an actual positive integer visiting -1. At -1 the 2-adic unit-valuation map (3x+1)/2 fixes -1; every actual positive rail has finite unit-run length. The atom is a virtual boundary, not an extra positive solution. The distinct-arrival and endpoint assumptions used here are proved for the hypothetical escaping trajectory, not inferred from finite experiments. Rooted or periodic cases are not governed by this conditional statement.

### DC05. Exact local Newton residue reader (PROVED LOCAL)

For a finite actual odd valuation word k_0,...,k_(j-1), let K be their sum and define C'_0=0, C'_(i+1)=3*C'_i+2^K_i, K_i the prior sum. Composition gives

    2^K*x_j=3^j*x_0+C'_j.
    3^j*x_0 == 2^K-C'_j mod 2^(K+1).

The second follows since x_j is odd. Equivalently the unique initial odd residue for the word has modulus 2^(K+1): by induction each admissible initial branch produces an odd next state, and the new odd-state congruence refines by precisely 2^k. Thus a local observer knowing enough preceding-from-start labels to reach K>=b-1 can determine x_0 mod 2^b by Newton inverse of 3^j. No actual endpoint value or future beyond the supplied finite mark window is used.

For every completed rail, all positions of remaining length d>=b already have x==-1 mod 2^b. Only the last b-1 positions can have another residue, and each can be decoded by at most b-1 following actual labels in the admitted prefix. At most b-1 terminal reads overall are unavailable and explicitly censored, never treated as zero or borrowed from after the window. The code compresses entire long interior stretches and reads only short local edge words. An independent literal trajectory checks the decoded residues, exact occupancy and unavailable counts. This is a lawful local read of the original source at a chronological location, not positive-source reconstruction from an unperformed path.

### DC06. Full reference block law gives a binary mixture (PROVED LOCAL conditional)

Strengthen DC04's marginal assumption to convergence of every finite macro block frequency to the product reference law. Reindexing then gives every finite executed block-pair frequency of (ell_i,r_i) with the iid geometric law (except the initial deterministic block). Fix a binary depth b>=2 and an odd residue z other than -1 modulo 2^b. Per block, the count of positions with that residue is at most b-1 by DC05. It is a bounded function of the block and at most b-1 following blocks: residue is determined from the next at most b-1 actual valuations. In the infinite mathematical hypothesis these labels exist; in a finite executed report the at most b-1 unavailable positions contribute a vanishing boundary correction. Convergence of finite-block probabilities on a countable alphabet to a probability law gives convergence for every bounded function of those blocks (restrict to a finite set of arbitrarily large limiting mass first).

Compute its reference expectation. At an offset j>=0 in a geometric-length reference block, conditional on ell>j the residual length ell-j is again geometric, the excess r is independent, and future blocks iid. The next actual valuations then form an iid geometric sequence: a unit step has probability 1/2 and leaves a geometric residual; a discharge with full k>=2 has probability (1/2)*2^(-(k-1))=2^-k and starts a fresh block. Under iid geometric actual valuations, the initial odd residue mod 2^b read by DC05 is uniform over the odd residues: finite valuation words have relative Haar mass 2^-K by their unique modulus 2^(K+1), and these exhaustive words partition up to infinite-valuation null sets. Summing the conditional offset expectation over j, with sum P(ell>j)=E[ell]=2, gives expected count 2/2^(b-1) for each odd z.

Along any subsequence of completed-block windows for which J_n/n -> tau in [2*lambda,infinity], divide the per-block convergence by J_n/n. Then each non-(-1) odd residue at depth b has limiting probability (2/tau)/2^(b-1), assigning 2/infinity=0. Total mass one supplies the missing residue. All binary clopen ports therefore give the exact weak limit

    mu_time = (2/tau)*Haar_{odd Z_2} + (1-2/tau)*delta_{-1}.

Its total-variation distance from Haar at depth b is (1-2/tau)*(1-2^(1-b)). If ratios oscillate, this is a subsequence formula, not an asserted unique limit. With only marginal agreement DC04 still gives an atom lower bound, but this full Haar-mixture formula needs the stronger block hypothesis. The pure-Haar reference itself has tau=2, incompatible with escape. This is a singular time change, not an assertion of independent trajectories. A synthetic sparse modification can preserve every fixed block frequency while altering length means: lengthen blocks at powers of two, keeping discharge ranks. That abstract word need not be realizable by a positive source. The authentic arithmetic restriction excluding the mixture remains open.

## 5. Three-place rigidity of the singular rail

### DC07. Conditional diagonal support (-1,-1) and real-phase Haar (PROVED LOCAL)

At position j in an actual block,

    v2(x_j+1)=ell_i-j,   v3(x_j+1)=c_i+j.

For binary depth b>=1 and ternary depth c>=0 (here c is a port depth), exact counts for the joint virtual-point neighborhoods in a complete block are

    binary_count = (ell_i-b+1)_+,
    joint_count = (ell_i-b+1-max(0,c-c_i))_+.

Their loss is at most c for each block with ell_i>=b. There are at most J_n/b such blocks. Consequently the fraction lying in binary -1 mod 2^b but NOT ternary -1 mod 3^c is <=c/b. This is true on every actual prefix at block endpoints, irrespective of statistical assumptions. In any weak subsequential occupation limit on odd Z_2 x Z_3, fix c and take b to infinity. The slice at binary -1 is supported on ternary -1 modulo 3^c, and then all c force ternary -1. No assumption of independent places, no external completion source substituted. The finite code verifies actual joint depths through the carried phase.

Append the real logarithmic circle coordinate theta=log2 x mod 1. For hypothetical escape its exact evolution is IDC07,

    theta_(j+1)=theta_j+alpha+epsilon_j mod 1,
    alpha=log2(3), epsilon_j=log2(1+1/(3x_j)).

alpha is irrational; the exact positive carry sum on the executed prefix is log2 E_n. As escape implies x_j->infinity, the mean epsilon goes to zero (also E_n has a logarithmic bound from distinct starts). For nonzero integer k, put z_j=exp(2*pi*i*k*theta_j), omega=exp(2*pi*i*k*alpha) !=1. The start positions with x_j==-1 mod 2^b are a union of initial intervals of actual blocks of length ell_i>=b. On EACH interval, sum z_(j+1)-omega*z_j and telescope, using |exp(it)-1|<=|t|. For complete blocks,

    |(omega-1)/J_n * sum_{j<J_n, binary -1 mod 2^b} z_j|
      <= 2*(# intervals)/J_n + 2*pi*|k|*log2(E_n)/J_n
      <= 2/b + 2*pi*|k|*log2(E_n)/J_n.

No complex rounding used for this inequality; count and E_n are exact. Arbitrary horizons introduce at most one partial interval and an O(1/J) endpoint error. Take a weak subsequential limit on the compact product T x odd Z_2 x Z_3. Binary congruence cylinders are clopen, so the same Fourier bound holds for their limiting restricted measures. Then send b to infinity using dominated convergence. Every nonzero real circle Fourier coefficient of the measure restricted to the binary singleton -1 vanishes. Trigonometric approximation identifies this finite measure as its mass times circle Haar. Combining both places, the singular slice is exactly

    nu |_{binary=-1} = beta * Haar_T tensor delta_{-1,2} tensor delta_{-1,3}.

Here beta is the mass of that slice. Under DC04, beta>=log2(4/3); under full DC06 along the stated subsequence beta=1-2/tau. This is an adelic occupation-limit statement about a hypothetical escaping integer, not a claim physical observation or a realized diagonal negative point. The regular part of the joint 2/3/real law is not identified. The real **logarithmic** coordinate, not the real magnitude, is equidistributed on the singular slice. The carry in the Fourier transport is exact and used, not discarded.

## 6. Finite verification

Independent literal odd dynamics agrees on 1,366 ordinary nonroot canonical
sources in the odd-source interval [4097,8193] through 24 discharges:
54,273 actual odd steps, 2,391 four-unit-run start positions. 1,365 actual
endpoints descended; the exact sufficient rational tail certificate
established 1,362. The remaining four are explicitly recorded, not
declared counterexamples. All local residue reports and joint-depth counts
agree with literal states, with unavailable terminal reads kept separate.
Six reference-designed finite legal 160-discharge words (seeds 79001–79006)
all give strict descent and pass the direct tail certificate; five pass the
stronger three-port joint gate. These are constructed positive lifts, not
a randomly selected fixed-source time law. The long-expansion controls
through 200 discharges survive non-descent and fail the clipped expansion
comparison. Root, ternary-record and long initial all-ones controls,
mutation of a chronological label, and a synthetic sparse-tail control are
also included. These are finite exact tests, not verification of an
infinite escaping path or a universal tail bound.

## 7. Verdict and next proof obligation

The strongest finite result is DC03: no source with a sufficiently small actual carry budget and a non-descending endpoint can hide from all three fixed bounded observer ports at once. The stronger asymptotic conditional characterization DC04–07 says what a hypothetical escape that imitates the reference macro law would have to look like—concentration of actual time at the virtual diagonal, with rigid Haar logarithmic phase. The concrete quantitative constraint on a single next long rail is DC01. It does not yet bound cumulative original-source credit, since actual real heights may expand.

A counterexample need not satisfy macro reference frequencies. To exclude all positive-source counterexamples one needs to prove that persistent histories must meet the bounded macro/actual observer targets, or derive a direct original-source obstruction excluding either the observable discrepancy or the singular diagonal occupation. Sparse long runs on a symbolic sequence and actual finite expanding families are adversarial controls; a cofinal virtual atom can arise in limits of positive states, so no contradiction follows just from the negative label. No density-to-pointwise inference, no uniform waiting cap, no universal tail exhaustion claimed.

See [claim ledger](CLAIMS.md), [provenance](PROVENANCE.md), [receipt](receipt.json), and the exact finite witness implementation.
