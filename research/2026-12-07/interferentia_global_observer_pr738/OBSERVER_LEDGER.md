# GO-07–09 — Subjective conditioning, objective resonance entropy and selection transport

## GO-07. The conditioning tax is not an objective distribution defect

On the literal uniform chronological law P_B, let C be any finite target and Lambda an observer's retained label. Use logs base two. For the uniform law u on the target alphabet the finite chain rule gives

    E_Lambda D(P(C|Lambda)||u)
         = D(P(C)||u)+I(C;Lambda).                     (GO-10)

This follows by multiplying the two conditional likelihood ratios and averaging, or by writing both divergences as log |C|-entropy. The second term is a nonnegative information charge for retained side information, not evidence of nonnormality. This is the finite common-source observer distinction in #29 and the fixed-law conservation ledger in #723/#724. A subjective predictor using its correct conditional law is not faulty merely because its report is far from the unconditional uniform law.

Example: in the NORMAL global model (s,u) independently Haar on T^2, H_0=s+u, H_1=beta s+u. The unconditional pair is independent Haar. Given u, however,

    H_1=beta H_0+(1-beta)u mod1.

At word resolution q, let B_t=floor(q H_t). Then H(B_1|u)=log q, whereas H(B_1|B_0,u)<=log(beta+2) because the possible H_0 interval has length 1/q. Thus

    I(B_0;B_1)=0,
    I(B_0;B_1|u)>=log q-log(beta+2).

This is a large subjective conditional dependence under perfect objective normality. Here u denotes the full marker phase (a continuous conditioning record); the finite conditional entropy is well-defined under the product reference. An observer using the marker bin rather than its exact phase pays another fixed carry constant. No assumption that the canonical arithmetic sequence is Haar has been made: this is the correct normal null model for testing it.

The global observation is a joint, source-labelled record, not sequential averaging over incomparable observers. As #29 DB3 shows, combining actual reports can preserve information that neither marginal prediction can recover. An objective view in this packet means using every actual chronological clock with its stated sampling weight, keeping the source, epoch and relative chart; not freely averaging over alternate seeds or untracked interventions.

## GO-08. Moving-word entropy: remove the universal geometric redundancy

Use fixed m in SW-06, q its original word resolution and j_B its single chosen trial. Let

    q_*=beta^floor(log_beta(log_2 B))

for sufficiently large B. This grows to infinity slowly, is <=log_2 B, and eventually divides q (both are powers of beta and q grows at a fixed positive polynomial rate). Write S=frac(D^P_(n+ell)), A=floor(q_* S), M=floor(q_* M_n), B_t=floor(q_* H_(n,t)). Coarsen the original SW-10 bins; TV cannot increase, and the marker entropy continuity cost t_B log q_* tends to zero. In particular

    H(M|A)=log q_*-o(1).

For each fixed t, replace S^* by S in GO-5 at cost beta^t d/B^3. The resulting real error times q_* tends to zero: Q<=B^2, j_B/B=O(log^-2 B) and q_*<=log_2 B. For sufficiently large B, exact bin arithmetic therefore gives

    B_t=[beta^t A+M+c_t]_(q_*),
    c_t in {-1,0,...,beta^t+1}.                         (GO-11)

The bound follows by writing S=(A+v)/q_*, M_n=(M+u)/q_* with v,u in [0,1) and taking floor(beta^t v+u+q_* error). All seams are allowed. Each t costs at most log(beta^t+3) carry bits. Crucially gcd(beta-1,q_*)=1. Given B_0,B_1,c_0,c_1,

    A=[(beta-1)^(-1)(B_1-B_0-c_1+c_0)]_(q_*),
    M=[B_0-A-c_0]_(q_*).

Thus A,M are decoded from the first two output bins up to a bounded number of possible carries. For every FIXED R>=1,

    H(B_0,...,B_R)=log q_*+H(A)+O_(beta,R)(1)+o(1),
    log q_*-log(beta^t+3)-o(1)<=H(B_t)<=log q_*.

The first upper bound uses the carry list for all outputs given A,M, and its lower bound uses the inverse pair list; the marginal lower bound uses H(M|A) and the bounded number of possibilities for M given A,B_t. Subtracting joint entropy from the sum of marginal entropies gives the exact bounded-error ledger

    TC(B_0,...,B_R)
       =(R-1)log q_* + [log q_*-H(A)] + O_(beta,R)(1)+o(1).  (GO-12)

Here TC is total correlation, not a sum of independent causal information charges. For R=1 this is the ordinary mutual information of the first two delayed readings. For R=2 the term log q_* is the unavoidable structural third-order redundancy from GO-9; it must not be mistaken for pi's digit deficit.

Normality-sufficient moving-depth test: I(B_0;B_1)=o(log q_*) on all integer shells implies D_*=log q_*-H(A)=o(log q_*). The raw-to-completed transport costs at most log 3 bits (the paired half-open bin labels differ by at most one circular bin). Write J_*=log_beta q_* -> infinity. By the original AC-07 / OS-06 chronological block amplification, a fixed k-word deficit delta_0>0 on a nonnormal witnessing subsequence forces D_*/J_*>=delta_0/k-o(1). Indeed the shift ell=O(log B) and every shift by up to J_* sampled positions change fixed k-word shell distributions by o(1), and entropy subadditivity applies to the completed radix word. Thus the source-specific small pair-information condition would establish normality. It is not claimed necessary for normality at this prescribed growing empirical word depth; slow convergence of normal sequences can defeat moving-resolution statements. No upper bound on the selected pair information is established here.

In the stationary limiting law (GO-8), the same calculation works at q=beta^J for all J, without moving transport error. Taking J->infinity AFTER the shell law limit gives per-beta-digit rate

    lim I(B_0;B_1)/J=log beta-h_beta(mu),
    lim TC(B_0,...,B_R)/J=(R-1)log beta+log beta-h_beta(mu).

The canonical beta partition entropy rate exists for a beta-invariant mu by subadditivity; maximal rate iff Haar. This is the counterpart to #732/#735's two-port entropy theorem for the different slow common-mask history. It proves that under normality the extra redundancy rate in triple and higher observer records is exactly the reference geometry, while nonnormality would add a positive genuine arithmetic deficit. Fixed normality does not imply the stated uniform moving-word upper bound.

## GO-09. Actual policy transport versus merely conditioned observations

A subjective observer may select a branch or change its observation clock. This is distinct from physically changing the forcing, which would require a different source contract and intervention experiment. On a finite uniform chronological sample I with target f, partition into actual records Lambda. The joint ledger restores the global mean as sum_lambda P(lambda)E(f|lambda); equal weighting of labels is generally wrong. If instead a deterministic observation policy maps source clocks to tau(n) with multiplicity m(t)=#tau^-1(t), the reported average is multiplicity-weighted on the reached clocks. Inverse multiplicity reweighting recovers the uniform mean on the REACHED support only. Missing clocks cannot be inferred by that reweighting. If the report retains the full invertible history and physical source clock, decode then evaluate the authentic clock law. This is #29's source-attested gluing rather than free sampling or repeated projection.

For a concrete synthetic Haar control take s uniform on [0,1), an integer radix b>=2, and first digit a=floor(b s). Let the subjective policy read s if a=0, and read frac(b s) otherwise. It is a bounded one-step policy, and already knows the current digit before choosing. The returned first-cell probability is

    P(Y in [0,1/b)) = 1/b+(b-1)/b^2=(2b-1)/b^2,

larger than the global Haar probability 1/b. On the full retained record (a,Y), recover s=Y if a=0 and s=(a+Y)/b otherwise. A normal carrier can therefore exhibit a biased selected observation even with a single lawful finite shift. This is not a claim that all finite-state selectors destroy normality: the classical preservation results for oblivious finite-state selection have different hypotheses (Becher–Heiber, Normal numbers and finite automata, Theor. Comput. Sci. 477 (2013) 109–116, DOI 10.1016/j.tcs.2013.01.019). The policy here uses the present output in choosing the reported state, and the sample may duplicate or omit clocks. Nor is this example the actual selected pi orbit proof.

Steelman–crucible–verdict: the user's global observer is meaningful as an actual joint-history / reference-law instrument. The source-derived delayed gauge has a proved structural resonance and an observable conditioning tax; comparing against independent ticks would falsely flag normal dynamics. The objective commutator test in GO-03 retains the physical uniform clock and strips this artifact. But merely switching to a global frame does not prove the remaining signed upper bound. The actual zero seed is still selected, not Haar-typical by assumption. A possible next source-specific attack is the positive signed lag sum in GO-4 at frequencies (beta-1)k, exploiting the four original denominator lanes and exact arithmetic carry/tack ledger; do not bound only its unsigned marker or synthetic reference. TARGET GO, the actual balanced K-mode estimate, normality, R0 and RH remain OPEN.
