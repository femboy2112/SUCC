# BF-01–04 — Conditional continuation defects, exponential branch energy, and statistical boundaries

Pinned parent #737 a43bfa0a0cbfa4f59dd09ba7737ace36e800978a. The author's direction: the nonzero mode is not an infinite independent information injection; the observer that keeps using an out-of-phase representation repeatedly reaches the boundaries of that model, unless it retains the appropriate defect form. This packet types the defect as a signed correction to a statistical inverse-branch law, not an alteration of the literal BBP recurrence. Read #737 GO-04/05/09, #565 RHY-01–05 (especially its Markov hostile control), #646 BC-0–4/DC-0, #736 SW-03, and parallel #738 at 98c1b1fca7a2feb0ba2dba4e49330ba8fe9f09df (OBSERVER_LEDGER/GLOBAL_COMMUTATOR) read-only. No merger of the parallel work. The information identities below use classical conditional entropy, Pinsker, finite Fourier/Parseval, and Jensen; no scholarly-priority claim.

## BF-01. One common stationary two-sided observation system

Let b=16, beta=b^4, d=16, x=pi/16, and let R_n^lift=(b^d-1)b^n x, s_n=frac R_n^lift, for the authentic original zero-seeded P program. Sample the physical clock n on I_B={B<=n<2B,4|n}. Keep the macro clock u=n/B and 2-adic clock c=n/4. Use the two-sided digit record at the cut n: the digit immediately to the left is the final digit of floor(R_n^lift) in radix beta; the digits to the right are those of s_n, using half-open cells. Every fixed finite neighborhood of this cut is available for all sufficiently large B, since n->infinity. Pad unavailable earlier history by zeros only to form a compact two-sided symbolic space; padding never affects any fixed window in the limit.

Extract a subsequential limit of these records in [1,2] x Z_2 x {0,...,beta-1}^Z, retaining any fixed nested source-atom bank if desired. The macro/clock law is du x Haar_2, and the digit/clock marginal nu is invariant under (u,c,digits)->(u,c+1,shift digits) by exactly the GO-04 endpoint and macro-shift argument. To use the delayed cut from #736/#737, replace n by n+ell_B in the digit and binary clock records; ell_B divisible by 4 and O(log B). This does not change the unconditional source marginal. After extracting a further subsequence ell_B/4 converging in Z_2, the original GO clock is a fixed translate of the physical cut clock. The macro difference vanishes. The conditional entropy rate and signed frame magnitudes are unchanged by this clock relabelling.

Write G=sigma(u,c), W_r=(D_-r,...,D_-1), and F^+=sigma(D_0,D_1,...), where D_i are the radix-beta digits relative to the cut. Let C=G join F^+. The symbolic record avoids a continuity assumption about digit labels at limiting seam atoms; real circle evaluation is a continuous map from the symbolic future (the all-maximal representation also maps to zero). All entropy statements in this file concern the symbolic law with actual recorded labels.

Let h0 be the stationary digit entropy rate in bits per beta tick. GO-05 proves h(digits|G)=h0, by approximating the full G with nested invariant finite clock partitions and commuting the infima of conditional word entropies divided by word length. To see the exact reverse-boundary identity, define c_j=H(D_0|D_1,...,D_j,G). These numbers decrease by conditioning and converge to H(D_0|D_1,D_2,...,G) by convergence of conditional expectations of finite-alphabet indicators. By reverse chain rule and stationarity, H(D_0,...,D_(r-1)|G)=sum_(j=0)^(r-1)c_j. Dividing by r and taking the limit gives c_infty=h0. The clock field is invariant as a sigma-field under the invertible shift of the two-sided joining. Expand H(W_r|C) backward from D_-1 to D_-r; each term conditions on that digit's ENTIRE subsequent future and G and has mean h0 by stationarity. Thus
    H(W_r|C)=r h0.                                    (BF-1)
No claim that the exact full physical index at finite B is a low-information record; revealing it would make the finite sample deterministic. The order is stationary shell limit FIRST, then past word depth/infinite future conditioning.

## BF-02. A typed defect form, primitive Fourier modes and exact relative entropy

For q=beta^r identify W_r with its integer radix-beta word in Z/q. Let
    p_r(a|C)=Pr_nu(W_r=a|C),    u_q(a)=1/q,
    defect_r(a|C)=p_r(a|C)-1/q.
The latter is a signed, zero-total-mass correction to the Haar preimage/continuation kernel of the observer, with the actual future and clock retained. This is the higher-word version of #565's branch-fiber condition and #737's objective entropy correction. It is not a new additive forcing term in BBP, and not a literal phase or physical energy without a declared character/reference.

Put Delta=log2 beta-h0=16-h0. The exact expected KL defect from replacing the actual inverse law with uniform branches is
    E D_bits(p_r(.|C)||u_q)=r log2 beta-H(W_r|C)=r Delta. (BF-2)
In particular every boundary step has the same mean predictive log-loss Delta under that reference. The conditional distribution itself can be represented coherently by a fixed biased kernel. Repeated nonzero defects do not imply failure of the authentic forward recurrence or mathematical inconsistency.

Now let f_h(G)=E[e(hs)|G], where s is real evaluation of the future at a cut. If beta does not divide the integer h, write s=(D_0+y)/beta modulo one with y the real evaluation of the subsequent future, retaining symbolic D_0. Conditional on G and that entire subsequent future, the uniform first-digit contribution to e(hs) vanishes by the root-of-unity sum. The actual conditional phasor is e(h y/beta) times sum_a (p_1(a|G,future after D_0)-1/beta)e(h a/beta). Its modulus is at most the L1 distance of the actual branch law from uniform. Conditional Jensen and Pinsker in nats give
    ||f_h||_L2(G)^2 <= 2 ln(2) Delta.                  (BF-3)
For arbitrary nonzero h divide out all factors beta; GO-09 covariance gives the same L2 norm along the resulting radix-frequency ladder. This extends the bound to all nonzero h. A persistent unconditional Weyl witness z_* therefore forces
    Delta >= |z_*|^2/(2 ln(2)).
For the signed GO-09 coefficient C_(h,j,chi) with weight w(u)=e(xi(u))-1, Cauchy-Schwarz also gives Delta>=|C_(h,j,chi)|^2/(2 ln(2) ||w||_infty^2). These are lower bounds on the intrinsic rate conditional on an actual surviving mode, not evidence that such a mode exists for pi. The zero Fourier coefficient is normalization, not a statement that every type of SUCC null information is equivalent to Haar. The meaningful neutrality condition is that ALL nonzero branch characters vanish.

## BF-03. Exponential normalized branch-energy runaway and rare reference regions

Define the finite conditional Fourier coefficients
    b_r(k|C)=sum_a p_r(a|C)e(k a/q),   k mod q.
Then b_r(0)=1, and the conditional energy of all nonzero characters is
    E_r=E sum_(k=1)^(q-1)|b_r(k|C)|^2
       = q E sum_a p_r(a|C)^2 -1.
This is exact finite Parseval on each branch fiber. On p-positive entries, Jensen for log under p gives D_bits(p||u_q)<=log2(q sum p^2). Applying Jensen again over C and using BF-2 proves
    E_r >= 2^(r Delta)-1.                              (BF-4)
In particular a single persistent signed witness of magnitude epsilon>0 forces at least 2^(r epsilon^2/(2 ln2))-1 total normalized conditional branch energy at EVERY r. This is stronger than the linear accumulation along one GO-09 repeated radix ladder. But the norm is relative to an exponentially growing reference alphabet; its maximum is q-1. No contradiction with probability, or conservation of a fixed physical energy, follows. Normality makes every p_r uniform and all these energies zero. Subexponential 1+E_r in EVERY selected stationary limit would imply normality. That is an unproved source-selected upper bound.

There is also a rigorous reference-compartment statement. On (C,W_r) let P_r be the true joint law and Q_r the same conditioning marginal times independent uniform W_r. Their likelihood ratio L_r=q p_r(W_r|C) is in [0,q], defined P_r-almost surely as positive. E_P log2 L_r=r Delta. For Delta>0 put E={L_r>=2^(r Delta/2)}. The upper bound log2 L_r<=r log2 beta, together with the bound on the complement, gives
    P_r(E) >= Delta/(2 log2 beta-Delta),
    Q_r(E) <= 2^(-r Delta/2).                           (BF-5)
The second inequality follows by integrating L_r on E. A positive proportion of the true observation law is thus supported in regions exponentially rare under the incorrect Haar continuation model, even after the macro/binary clock and future are kept. This gives precise statistical meaning to a recurring model boundary. On the projective family with C fixed and increasingly long predecessor words, L_r is a nonnegative mean-one martingale under the uniform-reference joint law, since the true p_r are consistent under marginalization. BF-5 excludes uniform integrability of that likelihood family when Delta>0: sup_r E_Q[L_r 1_(L_r>K)] stays positive for arbitrarily large K. No assertion that mathematical information arrived from outside the carrier.

These are boundaries relative to a measure/reference, not necessarily topological compartments, discontinuities in the literal map, or physical singularities. A fixed finite set of non-Haar corrections to an otherwise uniform reverse branch process could not pay r Delta forever: if the remaining branches really are uniform conditional on the same future/clock, reverse chain KL costs are zero at those branches. Likewise a depth-uniform likelihood-ratio bound or uniformly bounded relative entropy would force Delta=0. Those restrictions would be sufficient, but neither follows from the finite four-pole grammar.

## BF-04. Hostile coherent controls: repeated defect need not break local gluing

Use a stationary iid radix-beta digit law with p(0)=(beta+1)/(2 beta), p(a)=1/(2 beta) for a!=0. All finite digit cylinders have positive probability. Its entropy rate is H(p)<log2 beta, its correction to the uniform inverse kernel is the SAME fixed row at every cut, and the past and future are independent. In particular I(W_r;F^+)=0 despite BF-2/4 runaway. Its real-circle coefficient at h=1 is
    product_(j>=1) [sum_a p(a)e(a/beta^j)].
The first factor is 1/2. Each later factor is nonzero: it is half plus half the average of points on an arc of length <=2pi/beta (in fact the real part is positive for beta>=2). The sum of the deviations of the factors from one is finite by the geometric series. Hence this coefficient is nonzero. Stationarity then repeats it along the whole radix ladder. The full conditional branch collision energy is exactly
    1+E_r=((beta+3)/4)^r
by the independent product formula. The finite synthetic test checks the factor and entropy identity at alphabets 2,4,16, not the selected pi law.

A second, stronger local-marginal control (already present in #565 RHY-05) is the stationary uniform digit Markov chain with transition p(a,b)=1/2 1_(a=b)+1/(2 beta). It has uniform one-digit marginals, full support, one fixed coherent transition row rule, and nonmaximal entropy rate. Given the next digit, the reverse law uses the same transition kernel by symmetry. Its conditional branch energy has the same exact product factor, while I(W_r;F^+)=I(D_-1;D_0)=Delta at every r by the Markov property. No accumulating cross-cut mutual information is required. Both controls can be coupled independently to the stationary macro/adic clock and to arbitrary fixed banks of independent uniform atom streams. They pass those reference-marginal constraints, not the full literal selected BBP source.

Thus the proposed logical implication "a persistent nonzero mode must make all finite arithmetic interactions inconsistent" is false without an additional source constraint. The correct conclusion is that a Haar-reference observer repeatedly meets nonuniform branch weights; a coherent non-Haar statistical model can retain that defect form. BF-02/04 prove a load-bearing necessary property of any such model. The open arithmetic question is whether the exact original four poles and literal zero seed exclude it, not whether the recurrence is unique or the observer has enough symbolic states.

