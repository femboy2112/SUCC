# PRINCIPIA CONNEXUS — signed arithmetic Wilson comparisons, accessible bridges, thermal purification

2026-12-09. Additive child of #798 TRANSITUS NULLI at 8cd6fffb72cd38e930684ecd7587bf239929484b. Read-only #799 ORIENTATIONIS at 63c60e25323190799a8c66b75da906e0c4f11c8c, #796 TRANSITUS at 2df7178a857336c7b2db37b54d50045b1ad94bcf, #793 VINCULI at 5a60e01c793c40a9b7b6d70f740dd6730157a290, #797 LUMINIS at 707fb828ef8626b4b4789aa2ff0633adac3ea3d9, and inherited NU-01/02, VI-03 and QU-05. The user's ER=EPR inspiration motivates a comparison of causal accessibility and coherent information. Classical reference: Maldacena & Susskind, Cool horizons for entangled black holes (2013), https://arxiv.org/abs/1306.0533; Gao, Jafferis & Wall, Traversable Wormholes via a Double Trace Deformation (2016), https://arxiv.org/abs/1608.05687. These are physical gravitational constructions/conjectures, NOT the finite graph theorem below. All arithmetic source, seed and main unchanged. No physical ER=EPR or selected cancellation proof.

## CX-01. A signed connection from actual arrows, not the positive envelope (paper proof)

b=16, R_0=0, R_(n+1)=bR_n+g(n+1), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2). alpha_n=R_n/b^n mod1. D_n=lcm of reduced denominators of g(1)..g(n), K_n=b^n D_n, G_n=(1/K_n)Z/Z. At a fixed terminal M use the common finite carrier H=ell^2(G_M). U_n translates position a to a+g(n+1)/b^(n+1) for n<M. All selected positions lie in their respective native G_n. This is NU-02's ambient permutation; restricting from G_n to G_(n+1) is an isometry, not onto. Let e(t)=exp(2pi i t) and define the authenticated coordinate probe P_(n,h)|a>=e(h b^n a)|a>, h integer. The integer harmonic is necessary for Q/Z well-definedness. The probe is a declared phase insertion, not an additional source force.

The two parallel paths U_n P_(n,h) and P_(n+1,h) U_n have the same endpoints on every basis position. Their relative unitary is
    H_(n,h)=P_(n,h)^* U_n^* P_(n+1,h) U_n.
It is diagonal with eigenvalue e(h[(b-1)b^n a+g(n+1)]) on |a>. At the literal selected position a=alpha_n,
    w_(n,h)=e(h(R_(n+1)-R_n))=e(h[15R_n+g(n+1)]).
This is a genuine relative path amplitude: it is measurable in a controlled two-route interference experiment on the declared carrier, not a closed future causal path. Changing local vertex bases and transporting all arrows/insertion operators conjugates the relative loop at its base, so its expectation on the correspondingly transported state is invariant. Pure translations U commute on the ambient carrier and on a single history line can be gauged away. Nontrivial loop is due to the specified phase port; neither spacetime curvature nor Einstein tensor derived. Reversing comparison order conjugates w. Neutral probe h=0 has value 1; integer character h=1 retains orientation via complex phase. A differentiable h interpolation on the circle is not intrinsic (real lift would be extra data).

For order k>=1 form w^(k)_(n,h)=e(h Delta^k R_n), Delta f_n=f_(n+1)-f_n. This is product of first loops at n+j with signed coefficients (-1)^(k-1-j) binom(k-1,j). Transport the corresponding diagonal operators back to clock n along actual U paths before multiplying; they commute in that common base. Thus all signed differences use original arrows. A trace over all a can vanish independently of the selected seed, so use actual basis expectation, never substitute a closed trace for it.

## CX-02. Exact connection rigidity and finite precision (paper proof)

For another initial lift R'_0=s and identical forcing, R'_n-R_n=b^n s. The fundamental relative loop ratio is e(15 b^n s). Two histories with all fundamental loops equal from clock n0 onward have precisely 15 b^n0 s integral (one exact observation at n0 suffices to fix subsequent equality); their phase difference from then on is a constant 15-torsion rotation, since 16=1 mod15. From clock zero this kernel is s in (1/15)Z modulo one. Fixing the absolute initial value removes it. This is a completeness statement inside the SAME-FORCING class, not general tomography of arbitrary sources. On the prepared native zero-start domain the wrong seed is not automatically admissible at clock zero; compare in larger ambient rational carrier or declare real torus separately.

Finite stability: let theta_j be the principal signed lift of 15 b^(n0+j)s mod1, and suppose |theta_j|<=eps for j=0..L with eps<1/17. Then theta_(j+1)-16 theta_j is an integer of absolute value <=17eps<1, hence zero. Thus |theta_0|<=eps b^-L. Write 15 b^n0 s=a+theta_0 for integer a. Since b^j a=a mod15, all phase differences in this window are within eps/15 turns of the SAME a/15 rotation (after aligning it). Conversely this specific small initial theta_0 suffices for loop agreement to eps for L clocks. At larger eps wrap aliases can occur; one coarse loop alone cannot guarantee future closeness. This rigidity is an exact exponential precision budget, not a claim that bounded real data determine the literal seed universally.

Hostile moving rational control: for each finite shell B choose M>=2B+1 and s_M=-alpha_M using the unwrapped rational lift. Then for n<=M,
    R'_n=-sum_(j=n+1)^M b^(n-j)g(j),
so |R'_n|<=Ttilde_n=O(n^-2). All first loops on B<n<=2B tend uniformly to 1; actual forcing, conductor schedule and positive geometry are unchanged. The control has a different initial boundary and is not native-admitted at clock zero. Distinguish finite moving controls from #795 fixed rational shift normality equivalence. The loop instrument separates this lock when actual phases are diverse; finite comparison is not proof that actual diversity persists asymptotically.

## CX-03. Source tail of every higher signed loop (paper proof)

beta=15pi/16, R_n=b^n beta-Ttilde_n. LU-05 gives
    Ttilde_n=15 int_0^1 t^(8n) P(t)/(16-t^8) dt,
    P(t)=4-2t^3-t^4-t^5=(1-t)(4+4t+4t^2+2t^3+t^4).
Then exactly
    Delta^k R_n=15^k b^n beta-Delta^k Ttilde_n,
    (-1)^k Delta^k Ttilde_n=15 int_0^1 t^(8n)(1-t^8)^k P(t)/(16-t^8) dt>0.
For n>=1, substitute z=t^8, use P(t)<=15(1-t)<=15(1-z), 16-z>=15:
    0<(-1)^k Delta^k Ttilde_n <= (15/8) Beta(n+1/8,k+2)
                              <= (15/8)(k+1)!/n^(k+2) = eps_(n,k).
Here the beta integral for integer second parameter equals (k+1)!/prod_(j=0)^(k+1)(n+1/8+j). At fixed k the asymptotic constant is sharper:
    n^(k+2)(-1)^k Delta^k Ttilde_n -> (15/64)(k+1)!.
Indeed P(z^(1/8))/(1-z)->15/8; the remaining prefactor 15/(16-z) times dt/dz tends to 1/8. Substitute z=1-u/n and use dominated convergence (for n>=2, z^(n-7/8)<=exp(-u/2), other factors after factoring 1-z uniformly bounded near z=1; alternatively split a fixed interval away from 1, exponentially small with integrable z^-7/8). The strict sign comes from positive integrand on interior. These are exact Hausdorff moment/complete monotonicity statements about the genuine future-tail correction, not a sign bound on the oscillatory selected loop phases.

On I_B={B+1,...,2B} define C_B^(k)(ell)=mean e(ell Delta^k R_n), W_B(h)=mean e(h b^n beta). Then
    |C_B^(k)(ell)-W_B(15^k ell)| <= 2pi |ell| eps_(B,k).
All indices of difference require k future raw states but no completed digit oracle; pay that delay. Fixed k improves tail by k powers but raises harmonic by 15^k. No uniform growing-k normality implication follows just from the error.

## CX-04. Finite harmonic lifting: signed loops are a complete normality gate (paper proof)

For fixed k>=1 let L=15^(k-1), J>=2. b=16, 15^k divides b^(d L)-1 for every positive integer d, by LTE at p=3,5 (or induction using b=1+15 and integer binomial expansion). Set ell_d=h(b^(d L)-1)/15^k for 1<=d<J, h a fixed nonzero integer. Let a_j(n)=e(h b^(n+j L) beta), j=0..J-1. Mean a_j differs from W_B(h) by <=2jL/B, paying discarded and added shell endpoints. Cauchy-Schwarz on the average a_j gives
    |W_B(h)| <= (J-1)L/B + sqrt(1/J
        +(2/J^2) sum_(d=1)^(J-1)(J-d) Re C_B^(k)(ell_d)
        + 2(J-1)L/B + 2pi max_d|ell_d| eps_(B,k)).        (CX-LIFT)
Proof: expand mean squared modulus of J^-1 sum a_j. For each i<j its cross term is W_B(h b^(iL)(b^((j-i)L)-1)), which differs from W_B(h(b^((j-i)L)-1)) by <=2iL/B by shifting the shell again. Then CX-03 replaces it by loop moment at ell_(j-i). The total offdiagonal weight is <=1, giving the displayed safe common error. The radicand is nonnegative by its derivation as an upper bound of a norm. This is a source-preserving quantitative criterion with finite bank and explicit harmonic/clock costs.

For fixed k, C_B^(k)(ell)->0 for every fixed ell!=0 through ALL integer B implies limsup |W_B(h)|<=1/sqrt J at each fixed J, then J->infinity. Conversely W_B->0 implies all these C moments vanish by CX-03. All integer shells give full prefix equidistribution via recursive halving with bounded initial prefix and O(log N) singleton endpoints (QU-05); the shifted convention B+1..2B differs from B..2B-1 by two endpoints only. beta normal iff pi normal by the fixed rational-multiple theorem (#795); alternatively apply the same Bessel lift to pi/16 and multiplication by 15 to remove the scaling, then a one-clock shift. No rate of actual C_B decay has been proved. Fixed J before B is essential, as ell_d can grow exponentially with J and L. This is a new finite transport bound, not a new claim of Wall's theorem or an arithmetic speedup.

## CX-05. Operational bridge theorem with exact pair concurrence (paper proof)

At fixed M>=2B+k prepare the explicitly coherent state for two distinct shell clocks m,n:
    |Psi_mn^+>=(|m,alpha_m>_C |v_m>_T + |n,alpha_n>_C |v_n>_T)/sqrt2,
    |v_n>=(|0>+w_n |1>)/sqrt2, w_n=w^(k)_(n,1).
Use VI-03 allowed translation algebra A_j on position, all clock and talisman operations. Pinching by cosets of G_j is the conditional expectation onto this accessible algebra. Then:
  (i) if alpha_m-alpha_n notin G_j, cross term is erased, a mixture of two product states; concurrence zero;
  (ii) if difference is in G_j, state retained; in the two-dimensional carrier branch span its squared concurrence =4 det rho_T = |w_m-w_n|^2/4.
The same plus/minus states have equal restrictions before accessibility and are orthogonal after accessibility; trace distance is exactly 0 then 1. Their separate talisman marginals are identical in both cases. This is an exact operational bridge equivalence for a DECLARED coherence gate set and prepared quantum state. Entanglement need not be nonzero for accessible bridge (if w_m=w_n, pure state factorizes, but plus/minus still accessible by carrier coherence); the relevant quantum resource for route discrimination is cross-branch coherence, not necessarily entanglement of every preparation. No ER geometry, Bell violation, superluminal signaling or physical wormhole follows.

If allowed translations at aperture j are restricted to a symmetric generating set S_j, a matrix element between positions differing by d can be accessed by a word with <=L gates (allow arbitrary diagonal gates) iff d lies in their L-fold word ball; sufficiency constructs a matrix unit via projectors and realizing translations, necessity follows by support of matrix products and linear sums. Define gate distance by minimum L; the undirected word metric depends on selected generators, and neither its length nor a gravitational metric is determined by the entanglement alone. Time/precision cost cannot be waived.

Average squared concurrence over uniform ordered pairs, including diagonal zero:
    A_(B,j)=B^-2 sum_(m,n: same G_j coset) |w_m-w_n|^2/4
           = (1/2) sum_C (|C|/B)^2 (1-|mean_C w|^2).
At full aperture j=2B this is (1-|C_B^(k)(1)|^2)/2. TS-01 gives a<=2 max(1,ceil(log_b B))-1 exceptional later clocks for each j, so the early ell=max(0,min(B,j-B)) clocks are one coset and every additional off-diagonal visible pair has its later clock exceptional. Thus
    0<=A_(B,j) - (ell/B)^2(1-|mean_early w|^2)/2 <= 2a/B.
When ell=0, at most 2a clocks participate in nonsingleton cosets, so stronger A<=4a^2/B^2 (trivial cap). This invokes TS-01 only for carrier positions, unchanged by the new phase readout; no statistical independence assumption. If normality holds, for j=floor(mu B), 1<mu<=2, A->(mu-1)^2/2 by difference of proportional prefix sums and CX-03. Conditional prediction, not universal ramp. A near-full A implies aperture and small fundamental loop bias, but one harmonic alone is insufficient for normality. The ensemble is an instrument, not a claim deterministic BBP state is naturally entangled.

## CX-06. Horizon thermal entanglement and discarded-clock separation (paper proof, conditional field preparation)

LU-03 proposes an affine-vacuum chiral KMS model at inverse temperature beta_H=2pi/kappa. For ONE bosonic oscillator mode of positive Killing frequency omega, choose q=exp(-beta_H omega) in (0,1). Prepare the explicit two-mode thermofield purification of the Gibbs oscillator
    |TFD(theta)> = sqrt(1-q) sum_(m>=0) q^(m/2) exp(i m theta)|m,m>.
Every theta has the SAME one-sided thermal density diag((1-q)q^m). Its cross expectation <a_L a_R>=sqrt(q)/(1-q) exp(i theta), by summing the geometric derivative. Thus an oriented inter-mode phase can be invisible on both thermal marginals; its sign is observable only with a joint phase reference. This is a deliberately declared two-mode purification and coupling, not uniquely implied by a chiral Wightman function. There is no new gravitational dynamics or derivation of an arithmetic virtual field.

Insert the actual loop as the twist: exp(i theta_n)=w^(k)_(n,1). Retain coherent clock register
    |Xi_B> = B^-1/2 sum_(n in I_B)|n>_C |TFD(theta_n)>_(L,R).
Across L vs (R,C) its entropy of entanglement is the fixed thermal oscillator entropy because rho_L is independent of n. Discarding clock produces rho_(LR)=B^-1 sum |TFD(theta_n)><TFD(theta_n)|. Explicitly its matrix coefficient at |m,m><l,l| is (1-q)q^((m+l)/2) C_B^(k)(m-l). Partial transposition on R leaves diagonal nonnegative (1-q)q^m; for each unordered m!=l the block on |m,l>,|l,m> has eigenvalues ±(1-q) q^((m+l)/2)|C_B^(k)(m-l)|. Absolute summability for q<1 justifies trace norm and infinite sum. Therefore the entanglement NEGATIVITY, (||rho^T_R||_1-1)/2, satisfies the exact formula
    Neg(rho_LR)= sum_(d>=1) q^(d/2) |C_B^(k)(d)|.          (CX-ER)
For finite oscillator cutoff M0 (levels 0..M0-1), the coefficient is q^(d/2)(1-q^(M0-d))/(1-q^M0) for 1<=d<M0. This is a finite experimentally computable bridge certificate under the stated state preparation, without reliance on an uncontrolled infinite-dimensional computation. In infinite model, separable thermal number mixture diag((1-q)q^m) on |m,m> is reached in trace norm if all loop moments vanish: the difference's trace norm <= sum absolute offdiagonal coefficients =2 Neg. If any C nonzero, negative partial transpose certifies entanglement. For fixed q in (0,1), dominated convergence by sum q^(d/2) plus CX-04 gives:
    Neg(rho_LR)->0 through ALL integer B  iff  pi base-16 normal.
This is an exact reformulation, not a proof of decay. It is not a statement about entropy of the deterministic arithmetic state. It is a new diagnostic using thermal marginals that are IDENTICAL for the actual source and every control while the joint phase responds to selection. One fixed-temperature negativity upper bound simultaneously controls all fixed loop moments; inverse bound |C(d)|<=q^(-d/2) Neg exposes exponential conditioning at high frequency.

If the clock label is retained as a classical register and the calibrated phase rotation exp(-i theta_n N_R) is available conditioned on that label, the same TFD(0) can be restored in every run (no nonlocal signaling). This is ordinary local correction with side information; global coherent purification always retained the L:(RC) entanglement. Without that record, phase mixing changes the accessible LR entanglement. In particular moving near-lock CX-02 has Neg -> sqrt(q)/(1-sqrt(q)) (k fixed, uniform first/higher phase deviation O_k(B^-2)), opposite to normality. Both have the same temperature, marginals, capacity and positive geometry. A constant phase has pure TFD maximal negativity in this fixed-amplitude family; a uniform phase distribution leaves number-correlated separable mixture. Thus a classical thermal spectrum or entanglement entropy of one side is not a discriminator.

Interpretation: CX-05 shows a precise accessible path/coherence equivalence on a finite arithmetic operation graph. CX-06 shows a candidate thermal bridge whose relative phase can be lost to an observer while remaining in a purification. They connect the prior J*0 orientation, actual selected successor, categorical comparison, horizon temperature scale and information separation. They do NOT identify the operational graph with an Einstein-Rosen bridge, prove ER=EPR, or infer a spacetime metric from entanglement. Actual field preparation, allowed joint readout, physical coupling and backreaction are still missing; a density matrix drawn from this construction is not the physical virtual field.

## Verdict / next discriminator

CX-01–06 are scoped paper deductions; CX-05 inherits TS-01's collision estimate, CX-06 explicitly postulates oscillator preparation and clock twist. Finite replay is evidence about code, not a universal proof or independent review. OPEN: derive a vanishing selected loop moment or negativity bound from a source-selected arithmetic law (not from imposing Haar phases or ignoring initial boundary). Next: exploit the high-order loop tail and CX-LIFT with actual 3/5 primary/complementary split, estimate signed distant loop correlations on the literal zero seed and compare matched-envelope aliases. A source-derived estimate of Neg=o(1), or equivalently all fixed moments, would close the gate; merely attaching an entanglement interpretation does not. No main changes.
