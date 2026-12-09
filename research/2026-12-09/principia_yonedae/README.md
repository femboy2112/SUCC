# PRINCIPIA YONEDAE — positive successor rail, ordered zeta aperture and cofinal reconstruction

Date 2026-12-09. Additive research draft. Direct parent #812 at 7ebb7ac7a0b47f37f2bbaa432937c81a09108a4c (inherits #810 RF-01–03). Read-only donors #814 at 24ca0c4309bcf2e735b70e752353c7aa0e832ea5 (CNX-04/05), #815 at 49681cc6c2e25073983b817ad0f806c074809394 (CO-06 and dense/normality boundaries), #813 at a814f3d68566bff75ce7941aa94508acb34d5384. These sibling histories are not ancestors. No changes to original BBP source, seed, archives, canonical claims or main.

## Author's positive-rail hypothesis

After the reflection-fixed completed negative rail gives the observer its birth address, the primal successor wavefront continues independently of that observer. The positive spectral history orders arithmetic support as it becomes available. An infinite coherent walk in that carrier should produce FULL YONEDA in the limit of the observer's internal model.

Steelman: specify chronological activation, an observational filtration, a lawful transport of records to a common target, cofinal access, and a category in which the completed description determines objects AND arrows. The actual visited states need not have a limit. A mathematical inverse limit is not an infinite computation performed in finite physical time. The negative/positive spectral parameters are not assumed to be signed proper time.

Inherited RF-02 gives the LCM birth journal from all normalized negative-even zeta jets. EP-04–06 gives a separate positive multiplicative cone and history partition, plus negative-to-positive tail control. CNX-04/05 defines the distinct semigroup sum_m m^-s P_m / zeta(s), whose multiplier on conductor d is d^-s; CNX already proves cofinal congruence observations in its comparison coupling. The new construction below instead weights the entire *accumulated* native LCM history and recovers its chronological spectral layers; the Yoneda statement is made at the level of natural transformations with explicit access conditions. Classical results are credited, no world-literature priority asserted.

## YD-01 — Native chronology and the positive rail

Define L_N=lcm(1,...,N), L_1=1, G_N=Z/L_N Z, G=lim_N G_N=Zhat. The transition maps are reduction and pi_N:G->G_N. As in RF-02, b_N=L_N/L_(N-1) is p at N=p^k and 1 otherwise. Let q(d)=max_{p^a||d} p^a for d>1, q(1)=1. Then

    d|L_N iff q(d)<=N.

This is the exact earliest activation time of conductor d in this clock. Composite conductors become available when the last required prime-depth event occurs, not necessarily at integer d. For example conductor 6 is available at clock 3. The scalar positive zeta(s)=sum_n n^-s, s>1, contains the whole convergent support at every s; s itself is NOT the arrival index. Chronological partial zeta is sum_(n<=N)n^-s, and the chronological prime-power log sum is sum_(p^k<=N) p^-ks/k. Neither equals the finite-prime Euler product with unlimited depths. The inherited derivative connection is -zeta'/zeta(s)=sum_(n>=2) log b_n n^-s, so the log derivative is the Dirichlet transform of the marked activation tape.

For x_0 in G, define the lawful walk x_t=x_0+t, t>=0. In every block of L_N consecutive clocks, pi_N(x_t) visits every residue exactly once. This follows from the cyclic order, with no equidistribution conjecture. Thus the positive orbit is dense, and its finite-residue empirical laws converge to uniform for every fixed N (remainder length <L_N), hence weakly to Haar on G by uniform approximation with locally constant tests. It does not converge as points: parity alternates. The claim concerns this successor walk, not the BBP radix orbit.

Coherent observations of the evolving state are pulled to its origin by pi_N(x_t)-t. If level N is available at clock t_N>=N, exact access gives pi_N(x_0), independent of t_N. A nested or merely cofinal collection determines x_0 uniquely. For a finite-valued readout known to factor through G_N, a block of L_N observations AFTER its activation fills its entire finite table (provided the input residue label is available). The required acquisition budget per table is finite, although L_N grows faster than any fixed polynomial: choose any k distinct primes p_i and use L_N >= N^k/prod_i p_i eventually. This is not a claim that the actual observer has free access to all probes. Multiple finite tasks can be scheduled in successive finite windows; unlimited parallel reads per tick are not required.

Under a separately declared Haar prior on unknown x_0, observing pi_N gives entropy log L_N and one-step conditional increment log b_N nats. A known selected origin has no such prior entropy. This distinguishes objective available resolution from knowledge or physical energy.

## YD-02 — Ordered positive-zeta aperture (paper proof)

Let H=L2(G,Haar) and P_N be orthogonal conditional projection onto functions of pi_N, of rank L_N. (Here P_N abbreviates the inherited CNX projection P_(L_N), NOT P_modulus N.) The characters chi_(a/d) indexed by reduced a/d in Q/Z form an orthonormal basis. P_N chi_(a/d)=1_(q(d)<=N) chi_(a/d). For real s>1 set

    Q_s = (1/zeta(s)) sum_(N>=1) N^-s P_N.

The sum converges in operator norm; it is a positive self-adjoint Markov contraction and compact as the norm limit of finite-rank partial sums. On conductor d the exact multiplier is

    A_s(q(d)) = sum_(N>=q(d)) N^-s / zeta(s)
              = zeta(s,q(d))/zeta(s),

with Hurwitz zeta on the second line (NIST DLMF 25.11.1, https://dlmf.nist.gov/25.11.E1). The weights are an explicitly declared reference mixture over observation apertures; no probability is assigned to the actual observer's selected trajectory. This differs from CNX's d^-s multiplier: q(6)=3, not 6. It need not be a semigroup; no such law is invoked.

For all positive integer N, A_s(N)>A_s(N+1). Hence the accumulated observation stage is EXACTLY the spectral cutoff

    P_N = 1_[A_s(N),1](Q_s).

On each birth layer N>=2, the eigenvalue A_s(N) has multiplicity L_N-L_(N-1); zero-dimensional nonbirth layers are absent. The constant layer has eigenvalue 1, multiplicity 1. Thus, given the native addresses and zeta weights, the ordered spectral projectors recover every observation stage and all rank increments, including b_N. The unmarked scalar zeta alone is not an observation map. The filtration can be reconstituted from the one operator and specified thresholds, not from its trace.

Compactness does not imply trace class: indeed Q_s is in no finite Schatten class. For any r>0, the first L_N eigenvalues (in descending order) are at least A_s(N)>=N^(1-s)/[(s-1)zeta(s)] by integral comparison. Their r-power sum is at least L_N A_s(N)^r, unbounded using the arbitrary fixed prime bank in YD-01. Consequently a trace equality is the wrong instrument for this chronological operator. Q_s is injective with dense range, but its inverse is unbounded, since arbitrarily late birth layers have eigenvalues tending to zero.

For epsilon=s-1>0 the elementary decreasing-series bounds give, uniformly N>=1,

    N^-epsilon/(1+epsilon) <= A_(1+epsilon)(N)
       <= (1+epsilon/N) N^-epsilon.

It follows that Q_s -> I strongly as s decreases to 1: every fixed character multiplier tends to one and dominated convergence in the Fourier expansion applies. It never converges in norm, since arbitrarily late layers are still arbitrarily small at each fixed s. As s grows to infinity, Q_s -> P_1 in norm (the tail mass goes to zero). Thus naively increasing the positive spectral parameter drives the observation toward the earliest stage, NOT toward full reconstruction. The causal clock and spectral aperture are two different coordinates. For a moving aperture N(epsilon)>=2, let q_*(N) be the last prime-power event <=N (at least the largest power of two <=N, hence >=N/2). The exact restricted norm is

    ||(I-Q_(1+epsilon))P_N|| = 1-A_(1+epsilon)(q_*(N)).

As epsilon decreases to zero this tends to zero iff epsilon log N->0. If epsilon log N->c>0 it tends to 1-exp(-c); if epsilon log N->infinity it tends to 1. This is a quantitative uniform resolution budget, distinct from the earlier singleton critical profile CNX-05. At fixed s, truncating the series above N has norm EXACTLY sum_(j>N)j^-s/zeta(s), by testing the constant. For known finite stage, inversion on P_N has norm 1/A_s(q_*), q_*=1 for N=1. These bounds explicitly pay for late-layer discrimination; an exact spectral theorem does not imply numerical infinite-resolution access.

## YD-03 — What FULL YONEDA can mean (paper proof; restricted category)

Use the category of profinite sets and continuous maps, and finite discrete sets as tests. This is a declared model of the congruence carrier, not the full SUCC/adelic/physical category. For any profinite set X define F_X(A)=Cont(X,A), A finite discrete, with morphisms by postcomposition. Every such map factors through a finite clopen partition: its fibers are clopen, and for a presentation as an inverse limit of finite sets compactness yields a common finite level. For G specifically, every finite continuous probe factors through some G_N. See the classical profinite characterization in Stacks Project, Tag 08ZY, https://stacks.math.columbia.edu/tag/08ZY .

The following is the contravariant restricted Yoneda (co-Yoneda) full-faithfulness statement:

    Cont(X,Y) ~= Nat(F_Y,F_X).

Proof: f:X->Y gives precomposition. Conversely let eta:F_Y->F_X be natural. Take a presentation of Y by its finite quotient maps pi_i:Y->Y_i, with reduction maps. The maps eta_(Y_i)(pi_i):X->Y_i are compatible by naturality, hence define a unique continuous f:X->lim_i Y_i=Y. Every finite probe u:Y->A factors as a_i composed with some pi_i, so naturality gives eta_A(u)=a_i composed with eta_(Y_i)(pi_i)=u composed with f. Uniqueness follows because finite quotient maps separate points. This proves both fullness and faithfulness, including arrow recovery rather than merely equal scalar values.

Operational corollary for the declared walk: an observer retaining the known transport, able to query each finite-valued continuous readout with its certified input conductor and residue labels, can reconstruct each table in a finite interval after its activation. The finite-codomain skeleton and finite tables are countable for G. Enumerate a countable authorized probe family (or finite coordinate tasks of any specified countable family of continuous maps), schedule a complete block for each, and retain all results coherently. If the family is exhaustive, each table and each finite postcomposition relation is eventually resolved. The union of the finite tables, with their declared domains and naturality, recovers F_G; compatible output-coordinate tables determine each specified continuous G->G map. If the observer has operational access to the full separating family, this is the exact sense of FULL YONEDA relative to Pro(FinSet), via the fully faithful test functor. Merely knowing G abstractly, or merely walking, need not provide oracle access to arbitrary unknown maps. For a given map, unknown finite factorization depth prevents universal finite certification: after any finite orbit sample choose an unvisited sufficiently fine cylinder and change a constant binary map only there. The modified map is continuous and agrees on every acquired sample. The limit is identification, not uniform finite stopping.

A walk can also have a limit in a different space: in the negative and positive end compactifications of RF-03, both -L_N and +L_N tend to zero in G and escape in opposite directions in R. The entire backward end fiber is G, with zero selected by pointwise reflection; the forward knowledge limit is the compatible descriptions of G, not the selection of a second distinguished point or convergence of x_t. Thus the birth condition and cofinal reconstruction are complementary uses of the same finite system; neither follows from spectral symmetry alone.

## YD-04 — Hostile controls and next bridge

A parity-only observer follows the same dense +1 walk from anchors 0 and 2 and sees identical parity transcripts forever, despite distinct mod-3 states. A noncofinal toolkit does not give full reconstruction. A product carrier G x T with all sensors blind to the circle admits identical congruence records with a locked circle coordinate or an equidistributed one. Thus even exhaustive reconstruction of G is not full reconstruction of that larger carrier, and does not imply selected pi normality. A map changing an unvisited cylinder has the same finite record but different future readout, so a universal finite termination claim is refuted. Changing P_(L_N) to P_modulus N destroys the ordered spectral law (conductor 6 control). These examples separate source-map adequacy, reachability, cofinal access, and statistical cancellation.

For the original source R_(n+1)=16R_n+g_(n+1), the chronological shift is not +1 on its selected real phase. On a declared relative integral/profinite displacement fiber, R_n(s)-R_n(0)=16^n s; reading this difference mod 16^n L_N determines s mod L_N by exact division of the divisible residue. At fixed modulus L_N, however, late times erase the 2-primary part of the initial displacement under forward projection. This illustrates the need for transported precision or retained history; the difference probe requires source authentication and access to that lifted displacement. It is not a map recovering all real/adelic phase information from the prime journal, nor a physical implementation. The next lamp is an authenticated separating family for the actual selected BBP carrier that retains both real-phase quadratures, reaction/boundary registers and the growing conductor, along with a proven schedule of access and coherent transport. A separate signed all-shell bound is still required for normality, as #808 and #814–815 emphasize. No proof of RH, pi normality, physical holography or GR.

## Claim ledger / validation

YD-01: DISCLOSED in the declared integer walk; inherited birth journal, elementary cyclic coverage. YD-02: DISCLOSED paper theorem (classical conditional projection/Fourier and zeta tails, new application to the chronological LCM filtration); no priority or physical clock claim. YD-03: DISCLOSED mathematical categorical statement in Pro(FinSet), and conditional operational reconstruction under cofinal authorized access; classical restricted Yoneda, not a new general category theorem. Actual BBP full carrier adequacy remains UNVERIFIED. YD-04: REFUTED as unconditional implications: dense walking -> unrestricted Yoneda, finite stopping without a conductor bound, congruence completeness -> real normality. Source-specific coupling and signed estimates remain OPEN.

Standalone probe.js uses exact integer matrix arithmetic for finite truncated zeta weights, nested conditional projections and layer eigenspaces, and exact coverage and transport plus CRT-map gluing and blind-toolkit controls. Finite tests check the instrument, not the universal proofs or continuous limits. No independent referee, local full repository checkout, required provenance/root suite/Lean replay, or hosted CI verdict claimed in this packet. Preserve draft until required gates run. 
