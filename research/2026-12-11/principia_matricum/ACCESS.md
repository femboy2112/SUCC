# ML-05,08 — A native arithmetic access horizon and reversible radiation records

The author emphasizes that inverse arithmetic remains valid but its enabling information can become causally inaccessible. The following separates the algebraic inverse, the record required to execute it, and the receiver's allowed algebra. This is a finite tensor-factor model, not a claim that a spacetime horizon factorizes local QFT in this way.

## ML-05. Exact Gamma hidden-record mechanism

Use actual EX-01 and TP-02 suffix between n<k<m. Put L=D_k/D_n, H=D_m/D_k, R=LH. Little-endian b=a+L h, 0<=a<L, 0<=h<H. For any Fourier label l,

    |chi_l> = |A_l> tensor |B_l>,
    |A_l>=L^-1/2 sum_a exp(2pi i l a/(LH))|a>,
    |B_l>=H^-1/2 sum_h exp(2pi i l h/H)|h>.

This follows exactly from the mixed-radix factorization, with no random states. The first factor is the prefix accessible at k; the second is the later Gamma record. For l=l0,...,l0+q-1 within 0..R-1, q<=H, the B_l are mutually orthogonal by Fourier orthogonality. Full receiver can decode the label with certainty (hidden factor Fourier measurement; coherent inverse of the full orthogonal-code isometry if quantum phases are needed). Exterior prefix has pure states A_l which obey trace distance

    D(rho_l,rho_l0) <= ||A_l-A_l0|| <= 2pi (l-l0)/H.

Proof: pure-state trace distance sqrt(1-|overlap|²) <= norm difference; |exp(it)-1|<=|t|, a<L. For a uniformly sampled label from this chosen family, every prefix POVM M_l with sum M_l=I has

    P_guess <= 1/q + pi(q-1)/H.

Indeed sum tr(M_l rho_l0)=1 and each expectation difference <=D; average the linear bound. Minimum error >=1 minus this bound, or zero if bound >1. If H grows and q=floor(sqrt(H)) then P_guess->0 while global decoding succeeds exactly. Thus the inaccessible inverse-label capacity can grow unboundedly within this declared ensemble. The bound is not a truth probability. Even a two-label coherent code loses its relative phase EXACTLY on the prefix: Tr_hidden |chi_l><chi_l'|=0 for l!=l' because the B labels are orthogonal. The global code is isometric; no loss of carrier norm. For uniform classical label X, hidden H register alone has mutual information log q with X; the quantum phase requires joint calibrated access.

The actual TP-02 binary/odd CRT clock permutes R labels, so all chosen labels occur exactly in a full finite reference scan. This is coverage of a reference instrument, NOT the distribution of actual selected real BBP winding over physical causal paths. Adjacent labels need not be adjacent chronological ticks. The hiding proof is an existence statement with accessible factor choice and controlled preparations; it does not assert the observer naturally samples this family or loses precisely this factor at a physical horizon. It models loss of access, not an algebraic impossibility of inverse.

Relate to arithmetic braid: the endpoint maps agree, yet arrival marks in ML-02 can differ; one can always implement a fully reversible route-labelled map |alpha>|psi> -> |alpha>_journal T_st|psi> (or with actual marked suffix), keeping the route record. Forgetting journal loses path identity. Unlabelled algebraic endpoint inverse on the range still exists; the actual sequence of intermediate contacts is not reconstructible from endpoint alone. Full inverse reachability is a separate causal question, not merely whether a numerical inverse formula can be written. A future receiver with causal access to the journal can reverse the registered circuit. A receiver confined to the prefix cannot generally recover relative phases. In a DAG model label accessible records by the causal past of the receiving event; accessibility is not determined by linear algebraic invertibility. No backward signaling.

## ML-08. Radiation can encode the key in correlations, without local bias

For a d-dimensional register on each of R (early radiation) and I (interior or later record), define for classical labels a,b in Z/d

    |B_ab>=d^-1/2 sum_j exp(2pi i b j/d)|j>_R|j+a mod d>_I.

These d² vectors form an orthonormal basis: different shifts have disjoint supports, for equal shift phase characters are orthogonal. Each single marginal is I/d for EVERY label. Thus for uniform label X=(a,b), I(X:R)=I(X:I)=0 while I(X:RI)=2 log d. A joint controlled subtraction followed by inverse Fourier transform recovers both labels exactly. An arbitrary input superposition of label states is preserved by this full basis-change unitary, but its individual marginals need not remain constant (do not assert universal quantum masking). Releasing the later interior register into the causal future of the receiver makes the joint decoder possible without changing any earlier marginal. This is a kinematic circuit; its timing, couplings and energy must be independently supplied. Entanglement alone does not communicate a label, nor does a single thermal-looking marginal imply information recovery.

This is a constructive illustration of the author's proposed Hawking-like accounting: information can reside in correlations, and later accessible records can unlock it. It does not show actual gravitational evaporation is unitary, derive an island, or solve a semiclassical singularity. A permanently inaccessible register is a distinct case from eventual release. The same circuit can hide a nonnormal digit tape exactly as well as a normal one. Thus full-rank local statistics or marginal radiation entropy are not authenticated BBP cancellation. The actual chronology and decoder of RC-01/CH-01 must be retained. ML-07 gives an independent physical flux constraint on certain returning-access models, not an equality between this Bell circuit entropy and geometric entropy.
