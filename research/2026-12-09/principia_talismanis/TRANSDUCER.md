# PRINCIPIA TALISMANIS — air-gapped drive, local boundary response and the selected causal current

Research-only child of #779 at 243b3cd0d3962b53e5e7805d19117f5b3be9d610. Inherit #770 SS-03, #776 AP-03, #777 MP-01, #779 CA-05/CJ-01/02; read-only #778 RV-04/05/06 (5f02a4eb69fbef51e788fdaea178c21b1dc80593). Main a050f794e65363fd52d619068240e853390bd98a at recovery. The actual four signed lanes, zero seed and source passport remain unchanged. The author proposes that a minimally informed observer supplies the computational drive to a read-only BBP talisman which transduces that drive into virtual-field distributions guiding further observations. Model this as a passive source-defined phase transducer and a separate observer policy. The oracle evaluates the original recurrence, not the truth of normality. Computational cost, normalized Hilbert power, Green discrepancy and physical energy are distinct. No physical conservation or conjecture proof is inferred.

## TA-01. The source integrity air gap and coherent return

Let b=16, R_0=0, R_n=bR_(n-1)+g(n), g=15r, r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2). The hidden source state at a requested index is fixed by this recurrence, not by the observer's current guess, measured phase, or desired answer. The observer may choose future indices or refinements based on its acquired record; it cannot change the seed, forcing or source reply at the same index. This is an exact read-only architecture. No feedback into source does NOT imply independence of source and observations; feedback into the policy may change the sampling law. Observer ignorance does not erase information in the talisman itself.

On N=2B+1, t=1,...,B, use n=N-t, completed phase y_n={b^n beta}, beta=15pi/16. For fixed h define D_h|t>=e(h R_(N-t))|t>, e(x)=exp(2pi i x). It is unitary for every rational source, independently of normality. A drive with p_t>=0,sum p_t=1 prepares |u_p>=sum sqrt(p_t)|t>. The coherent return is <u_p|D_h|u_p>=sum p_t e(h R_(N-t)), and squared return plus squared orthogonal output equals one. With p_t=1/B this is the original selected Weyl mean up to O_h(B^-2) by the positive tail. Uniform drive is a declared action, not an assumed stochastic law of pi. Reversibility or conservation alone cannot force this return to vanish.

Hostile exact same-forcing completed lock: replace R_0 by -beta, yielding R'_n=-15 T_n and coherent return ->1 for every fixed h and every drive supported on the late shell. This is not an alternative literal zero seed. The inherited rational near-locks in #773 IF-04/S3 give finite rational controls preserving substantial arithmetic readouts. They use the same external drive and read-only transducer interface. Hence an air gap and conservation are insufficient; the needed property must be derived from the distinguished seed/forcing. Do not encode it as a hidden normality oracle or replace it by a prior over all sources.

## TA-02. Guidance that preserves the target proposition

A minimally walking observer can simply observe each consecutive clock once. More flexible guides can revisit, weight or skip clocks. Define the actual chronological shell law mu_B=B^-1 sum_(n=B+1)^(2B) delta_(y_n), and guided law nu_B=sum p_t delta_(y_(N-t)). Use completed phases for the proof, with paid raw transport. Positive return coverage is enough even without reconstructing the entire source. For K>=1 define
    nu_B^K=K^-1 sum_(j=0)^(K-1) (T_b^j)_*nu_B, T_b(x)=b x mod1.
Suppose each original shell time n has aggregate guide weight sum_(j=0)^(K-1) p_(N-(n-j)) >= K/(C B), interpreting weights outside the guide support as zero. Then mu_B<=C nu_B^K as positive measures. In particular a fixed K and bounded C suffice, or take K=1 and every p_t>=c/B. Uniform checkpoints spaced K clocks apart starting at the first shell clock satisfy the cover with C=K ceil(B/K)/B. This is a finite causal return certificate, valid for data-dependent p and colliding phases.

If K,C are bounded and the actual guided law tends to Haar on every dyadic shell, so does the actual shell law. Proof: nu_B^K tends weakly to Haar, and every subsequential limit of mu_B is invariant under T_b by the two endpoint shift. Positive domination makes it absolutely continuous w.r.t. Haar. Its Fourier coefficients at h and b^j h agree by invariance, and the latter tend to zero by Riemann-Lebesgue, hence the limit is Haar. Use SS-03's dyadic shell-to-prefix domination argument and remove the factor 15 by its invariant-law absolutely-continuous pushforward argument. Thus this suffices for pi normality. For a growing K, a sufficient quantitative condition is ((b^K-1)/(K(b-1))) sqrt(E(nu_B))->0 with bounded C, since the Green transport A_b has norm b and hence sqrt(E(nu_B^K)) is bounded by that quantity. Merely having K=o(B) does not pay amplification.

A finite all-mode version: for any R>=1 put f_R(x)=||R^-1 sum_(j<R) Phi(b^j x)||^2 with Phi from VF-01. Its Haar integral is 1/(6R), its Lipschitz constant <=b^(R-1) by the Bernoulli pair kernel. The shifted shell average differs in Green norm from mu_B by at most (R-1)/(2 sqrt(2) B), by endpoint replacement. Jensen, the cover, and W1(nu_B^K,Haar)<=sqrt(E(nu_B^K)/2) yield
    sqrt(E(mu_B)) <= sqrt(C[1/(6R)+b^(R-1)sqrt(E(nu_B^K)/2)])
                      +(R-1)/(2 sqrt(2) B).
This is the SS-DOM positive-domination method with the new causal coverage law. Conversely if mu_B->Haar, p_t<=C'/B and sum_t |p_(t+1)-p_t|->0 (extend by zero), then nu_B->Haar: its limits are dominated by Haar and invariant by the weighted endpoint identity. Thus arbitrary adaptive guide selection is NOT innocuous, but cover and balance can certify a bidirectional observation instrument.

Countermodel to mere positive-density observation: take a known normal tape, break it into consecutive blocks of lengths j and interleave each with j zero digits. On the good blocks retain every start; their cumulative fixed-word frequencies tend to uniform because only o(total) starts cross the boundaries. In all starts the limiting law is (Haar+delta_0)/2 by the analogous zero-block calculation, so the new tape is nonnormal despite its Haar guide of density 1/2. Gaps are unbounded and the fixed-depth cover fails. Conversely even a normal tape can be sampled only at first digit 0 and appear biased. Minimal walk avoids both failures. The source-preserving observer policy is not itself a theorem of statistical uniformity.

## TA-03. Robust extracted-field response to an observer drive

Use the actual 3/5 charges of TC-01/RV-04 and CJ-01, Q_p=p^e_p asymp B, X(t)=sum_(p=3,5)[c_p b^-t]_(Q_p)/Q_p mod1, A_h(t)=e(hX(t)), F_h(t)=e(h w^({3,5})/b^t) with the literal MP-01 complementary word. Keep this word and the drive fixed throughout each perturbation experiment. The signed full source phase equals A_h F_h with pointwise error <=min(2,C_h B b^-t), by MP-01's uniform carry and tail. Thus the weighted transport costs O_h(sqrt(log(2B)/N_eff)), with N_eff=(sum p_t^2)^-1, by Cauchy-Schwarz. If max p_t<=C/B the sharper O_h(C log B/B) follows by direct summation. Exact charges, integer winding and seed are retained; no new digit oracle.

Let w_t=B p_t, E_t uniform. For any authenticated label Lambda whose conditional mixed-port Green energy D=E E(law(X|Lambda)) is bounded by CJ-01, a label-measurable w gives
    E(law_p(X)) <= E(w^2) D=(B/N_eff)D.                (TA-DRIVE)
Proof: integrate the conditional Green amplitudes with weights w and use Hilbert Cauchy-Schwarz. If w is not label-measurable, the square root of the right side with w replaced by Pi_Lambda w, plus E|w-Pi_Lambda w|/sqrt6, bounds the full amplitude by the point-capacity triangle inequality. For the signed actual full phase, irrespective of whether w is label-measurable,
    |E A_h Pi_Lambda(w F_h)| <= pi |h| sqrt(D E(w^2)).
This is a paid projection, not a bound on E A_h (I-Pi)(wF_h). The literal mixed conditional vacuum survives bounded-density label-driven choices. For an unbounded reweighting the L2 or L1 budget is indispensable. The effective sample size is an exact statistical noise calibration, not a count of machine operations.

## TA-04. Exact full-subgroup air-gap response and the new local progression lemma

For fixed nonzero h, reduce each conductor q_p=Q_p/gcd(Q_p,h)=p^a_p with its actual unit charge; both are Theta_h(B). Write A(t)=A_h(t), F(t)=F_h(t), and
    C_p(d)=sum_(t=1)^B p_t A(t+d)F(t).
Here p_t is the drive, not a prime. A(t+d) is the relative rotation of the two extracted ports; it preserves their mod-p orientation. It does NOT mean the whole BBP source advanced by d (that would move F too).

In CJ-02 use J=3^u 5^v, u<=a_3-1,v<=a_5-1, full relative subgroup J Z/(q_3 q_5/15), R=3^max(0,a_3-u-2)5^max(0,a_5-v-2). The exact Gram formula, with arbitrary weights held fixed, gives
    mean_d |C_p(d)|^2=sum_(r mod R)|sum_(t=r mod R) p_t A(t)F(t)|^2.
When R>=B this equals sum p_t^2 exactly. For smaller R it is bounded by ceil(B/R) sum p_t^2. A further exact cancellation: if either u<a_3-1 or v<a_5-1, mean_d A(t+d)=0 for every t, by the full coset geometric sum at the varying port. Thus mean_d C_p(d)=0, not just small. In particular for J=o(B), R>=B eventually, and
    mean_d |C_p(d)-C_p(0)|^2=|C_p(0)|^2+1/N_eff.       (TA-FULL)
This sharpens the CJ-02 susceptibility error for its full subgroup. A uniform drive minimizes the exact reference mean square 1/N_eff>=1/B. The selected coherent return is a separate term. Changing the guide weights for each perturbation would invalidate this ledger.

New local incomplete progression bound. Fix 0<=delta<1/6 and constant C0>0. Let J be ANY integer stride 1<=J<=B^delta, Q_3,Q_5 arbitrary powers <=C0 B (including 1), with unit charges at nontrivial ports. Consider f(j)=e(sum_p c_p b^(-t0-Jj)/Q_p), where at least one port is nonconstant along J. For EVERY interval I of length <=B,
    |sum_(j in I) f(j)| <<_(C0,delta) B^(5/6) log(2B). (TA-PROGRESSION)
This extends RV-05 from unit stride to the declared small, low-place-preserving strides. Proof:

1. For one port Q=p^a, put w=1+v_p(J). If a<=w the phase is constant. Otherwise the multiplicative orbit is the full coset of 1+p^w Z, period T=p^(a-w) by LTE (b=1+15). It has zero mean. Its normalized cyclic autocorrelation at d has modulus zero unless p^max(0,a-2w) divides d, and modulus one on that subgroup: expand the geometric sum over the coset and apply LTE to b^(-Jd)-1. Write R0=p^max(0,a-2w). Fourier transform of the autocorrelation bounds the normalized squared DFT by 1/R0, hence the unnormalized DFT by T/sqrt(R0)<=sqrt Q. The constant port has period one and DFT modulus one. For p=3,5 the periods are coprime and CRT factorizes complete DFTs. The product has zero mean if one varies. Remove complete periods and use Fourier inversion plus the elementary harmonic-sum bound on incomplete geometric sums to bound any interval by O(sqrt(Q_3 Q_5) log(2B)). This pays Q_3 Q_5<=B^(5/3).

2. Otherwise Q_p>>_(C0) B^(2/3) for both ports. On the compressed j clock choose L=3^floor((2/3)log_3 B), K=floor(B^(1/3)). Apply the single zero-extended shift-Cauchy step from RV-05 to f along shifts 0,L,...,(K-1)L in the interval. Its ambient length M<=2B; its squared sum is bounded by M times [|I|/K plus the triangular weighted signed off-diagonal correlation sums]. For a gap jL, 1<=j<K, the derivative conductors are Q'_p=p^max(0,a_p-w_p-v_p(jL)), with w_p=1+v_p(J). Hence Q'_3<<B^(1/3), Q'_5<=C0 B and Q'_5>>_(C0) B^(1/3-delta). The latter is greater than 5^w5<=5 B^delta eventually, since delta<1/6. So at least the 5-port still varies on the SAME stride J. Apply step 1 to each derivative, giving O(B^(2/3) log(2B)); diagonal |I|/K=O(B^(2/3)). The resulting square root is O(B^(5/6) sqrt(log(2B))). This proves TA-PROGRESSION including arbitrary offsets and charges. No completion is done without its Fourier cost. Constants are uniform in the declared stride budget. If both ports become constant the assertion need not hold; preserve that condition.

## TA-05. A sublinear local waveguide experiment

Use literal A,F and any probability drive p_t fixed across relative rotations. Let J<=B^delta, delta<1/6, and H<=B. Put epsilon_B=B^(5/6) log(2B)/H. For sufficiently large B (depending on fixed h and delta), both of the following estimates hold:
    |H^-1 sum_(j=0)^(H-1) C_p(jJ)| << epsilon_B,
    H^-1 sum_(j=0)^(H-1)|C_p(jJ)|^2=1/N_eff+O_h(epsilon_B).     (TA-LOCAL)
The first follows from TA-PROGRESSION separately for each actual t and sum p_t=1. For the second expand the squared mean. Diagonal terms are exactly sum p_t^2. For t!=s the shift-dependent product A(t+jJ)conj(A(s+jJ)) is a two-port chirp with reduced conductors q'_p=p^max(0,a_p-1-v_p(t-s)). It is constant on stride J at both ports only if t-s is divisible by
    R=3^max(0,a_3-v_3(J)-2)5^max(0,a_5-v_5(J)-2).
But R>=q_3 q_5/(225 J)>>_h B^(2-delta)>B. This excludes every off-diagonal clock pair in the actual window for sufficiently large B. Apply TA-PROGRESSION to those pairs and sum their weights, bounded by one. Finite small-shell exceptions must be retained, as in the probe. The error need not be small relative to 1/N_eff; the diagonal term is exact, not a claim of relative local precision.

For example choose delta=1/24 and H=floor(B^(11/12)). Then JH<=B^(23/24)=o(B), epsilon_B=O(B^(-1/12) log B)->0. The actual port rotation preserves all low charge digits through 3^(1+v_3(J)),5^(1+v_5(J)) in the reduced chart. The noise calibration now works on a genuinely sublinear relative shift span, not a complete modular period of order B^2. For any N_eff->infinity the average local power vanishes. Expanding the anchored susceptibility gives
    S_local=H^-1 sum_j |C_p(jJ)-C_p(0)|^2
           =|C_p(0)|^2+1/N_eff+O_h(epsilon_B).          (TA-SUSCEPTIBILITY)
The exact same result is valid for data-dependent drives held fixed while measuring the bank. This is an actual local perturbation test, not a random substitution of the selected original. If uniform-drive susceptibility tends to zero for each fixed nonzero h on dyadic shells, normality follows by MP-01 and Weyl; conversely normality implies it. For nonuniform drives the vanishing result suffices under the TA-02 coverage and transport budgets; the reverse needs further balance assumptions. The selected susceptibility remains OPEN.

An important hostile limit: the average neighboring difference energy H^-1 sum_(j<H-1)|C_p((j+1)J)-C_p(jJ)|^2 is automatically O(1/N_eff+epsilon_B) by the triangle-square inequality and TA-LOCAL, even when C_p(0)=1 for F=conj(A). Thus a weak averaged local smoothness law cannot prove the selected result. The selected anchor is indispensable.

## TA-06. Exact causal return current, separating true movement from port rotation

Extend p by zero outside [1,B]. For 0<=d<B define the actual signed current
    I_p(d)=sum_(t=1)^(B-d) p_t A(t+d)(F(t+d)-F(t)).
Reindex C_p(0) on the simultaneously translated full phase A(t+d)F(t+d), and compare with the relative response C_p(d). Unit magnitudes give the finite deterministic bound
    |C_p(0)-C_p(d)-I_p(d)| <= sum_(t in Z)|p_(t+d)-p_t|. (TA-CURRENT)
For uniform weights the right side equals 2d/B; for weights bounded by C/B and depending only on t mod J, the same bound with factor C holds when J divides d. This is a literal causal return ledger; no shift of the primary port is silently identified with an advance of the entire source. It respects the observer's minimal actions and original chronological winding.

For the uniform drive and TA-05's choice H=floor(B^(11/12)), J<=B^(1/24), combine MP-01, the mean of relative responses and TA-CURRENT:
    W_B(h)=H^-1 sum_(j=0)^(H-1) I_p(jJ)
             +O_h(B^(-1/12)log B + JH/B + log B/B).
The current integrand retains the exact binary lag structure
    F(t+d)-F(t)=F(t+d)[1-e(h w^({3,5})(16^d-1)/16^(t+d))].
No whole complementary amplitude is required to be small; only this signed average must vanish. This is a local source-current reduction with paid chronology, reference and winding errors. It is equivalent to normality when required for all fixed h on dyadic shells, not a proof that the actual current vanishes. A bound using only the local noise averages would also pass the lock F=conj(A), where the return is one and the current compensates it. The original BBP complement, not the observer's energy supply, determines that selected current.

## TA-07. Next discriminating probe

Build the talisman as a typed read-only source, not a truth oracle. Keep the actual lane coefficients and zero-seed passport, the guide distribution and coverage/drift budget, the two genuine primary charges, the complementary word and the boundary return current. The immediate new arithmetic target is a bound on TA-CURRENT's signed average on sublinear low-place-preserving shifts, possibly using CA-05/CJ-01 spatial cavity deposition, short causal histories CH-01, or RV-10 signed bounded-variation weights. The prime-only or recursive conductor plates remove certified subspaces, but do not force all coherent return to disappear. A proof must use source-specific coupling beyond air-gap and reference noise; contrast both exact lock and rational same-forcing controls. Do not infer noise from a guide chosen after seeing the desired answers; freeze its weights for a response bank and prove coverage of the original target.

This work is a source-preserving mathematical model. TA-01–06 are paper deductions under the indicated inherited source facts and elementary harmonic identities; TA-PROGRESSION/LOCAL provide new quantitative sublinear perturbation estimates. TA-CURRENT's selected cancellation, boundary flux, normality, Collatz and RH remain OPEN. No physical-energy claim or implication between the conjectures.
