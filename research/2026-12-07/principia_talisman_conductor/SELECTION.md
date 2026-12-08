# LC-09–10 — a sharper CRT comparison and its exact source-selection barrier

This extends #700 BC-04/06 and #704 HA-07 to the actual history-conductor cofactor and growing TA resolution. It is deliberately a comparison calculation, not a declaration of independence of the selected source.

## LC-09. Exact common-null, local-support comparison family and growing-resolution cancellation

At each noninitial H birth t_i in the shell with prime p_i=2t_i-1 choose an independent uniform residue a_i in Z/p_i Z (including zero). Define the comparison offset
    z_n(a)=sum_(i:t_i<=n) 16^(n-t_i) a_i/p_i
and add it to BOTH full P and Q rational states. For a prescribed binary integral precision K0 one may instead choose numerator 2^K0 [a_i 2^(-K0)]_(p_i); it has the same circle phase, and the unwrapped offset is divisible by 2^K0 in Z_2 at every clock. The corresponding integer lift is charged; do not conflate the shifted fractional part and unwrapped binary register. All offsets are zero before the first birth. The original difference at all clocks is unchanged, state differences have denominator dividing H_n, all common state anchors in LC-04 are unchanged, and the instantaneous shared force change is supported on the selected birth and has denominator dividing p_i|g_(t_i). Thus both instantaneous denominator ENVELOPES remain valid. The original selected trajectory corresponds exactly to all a_i=0. Other members have changed source forces; the family is not a set of alternate solutions of the literal four poles, and it need not preserve the exact original period or tiny forcing. The G-birth construction in the finite calibration analogously preserves accumulated state tacks but fails local supports, as LC-08 states.

For a fixed origin u independent of these comparison choices and future-bin q, use
    Phi_q(x)=sqrt(bq)(e_A-1/b*1) tensor e_V,
    ||Phi_q(x)||²=(b-1)q.
Its normalized summed squared norm is E(q). For the whole bank of dual grades use the isometric block decomposition in LC-06 together with base grade sqrt(b)(e_A-1/b*1); its squared total norm is also (b-1)q. The direct-sum decomposition is the orthogonal conditional-expectation refinement of the centered bq-bin vector. The following estimates apply in either representation.

For any fixed previous residues and any n in the i-th block, varying a_i produces a complete translated p_i grid of the phase, because 16 is a unit modp_i; future residues have not arrived. A translated grid's bq cell probabilities differ from uniform by at most 1/p_i per cell. Uniform a-centering is an orthogonal projection, so the conditional mean vector at that clock has norm <= bq/p_i. For block sum X_i and its conditional mean m_i, ||m_i||<=L_i bq/p_i. Define M_i=X_i-m_i. Conditional martingale orthogonality gives
    E ||sum_i M_i||² = sum_i E ||M_i||²
                     <= (b-1)q sum_i L_i².
The initial prefix has norm <=sqrt((b-1)q)L_0. By the triangle inequality in L2 of the declared product ensemble,
    (E_a E(q;a,u))^1/2
     <= sqrt((b-1)q) L_0/B
        + sqrt((b-1)q sum_(i>=1)L_i²)/B
        + bq/p_min.                                   (LC-8)
This is uniform over fixed u. At q=b^floor(0.2 log_b B) and M=O(B^0.525), p_min>2B, the expectation is O_b(B^-11/40). The comparison average of ALL paid grades, not merely a single fixed Fourier mode, tends to zero at a power rate.

A concentration estimate is also available: for fixed epsilon>0 the prefix/drift norm tends to zero, so E(q;a,u)>=epsilon forces a coordinate of the sum of centered vectors with magnitude >=B sqrt(epsilon)/(2 sqrt(bq)). Each real coordinate martingale difference has absolute bound 2 sqrt((b-1)q)L_i. The conditional Hoeffding inequality (proved by the elementary cosh exponential bound as in #700 BC-05) and union bound over bq coordinates give
    Pr(E(q;a,u)>=epsilon)
        <= 2 bq exp[-c_b epsilon B/(q² M)]              (LC-9)
for sufficiently large B, a fixed positive c_b. Thus a power-growing exponent B^3/40 is available at this schedule. The proof does not require any independent physical clocks or actual digit model. For the earlier G birth comparisons the same estimate works in their broader inadmissible family, but that does not repair the local support violation.

## LC-10. Actual selected comparison residual and why the expectation cannot settle it

At the selected all-zero residue vector let M_i(0)=X_i(0)-m_i(0), with the conditional average evaluated on the actual preceding zero choices. The normalized difference between the true full vector and B^-1 sum_(i>=1) M_i(0) has norm <=sqrt((b-1)q)M/B+bq/p_min. The full normalized vector has norm <=sqrt((b-1)q); therefore the squared-norm difference is O_b(q M/B+q^(3/2)/B+q²/B²). Also the diagonal sum of centered block norms divided by B² is O_b(q M/B+q²/B²), directly from the individual norm bounds. At the polynomial schedule this proves the actual identity with a vanishing error:
    E(q;0,u)=2 B^-2 sum_(1<=i<j) <M_i(0),M_j(0)>
                                  +O_b(B^-11/40).     (LC-10)
This holds for every fixed or selected origin u evaluated in the conditional means with that same u frozen. The ensemble cancellation in LC-8 was for fixed u and does not justify adaptive ensemble-specific origins. Identity LC-10 pays the true deterministic drift and diagonal; the selected cross interaction is still open. Its projection to the dual innovation grades gives the same localization, with the bounded base grade handled separately as in LC-6.

**The new source selection guard:** at a true H birth, any nonzero common offset preserving instantaneous denominator support has size at least 1/g_t; the actual P force satisfies 0<rP<1/g_t. If the comparison forces must also lie in the genuine small interval [0,1/g_t), every nonzero residue choice is forbidden. The only permitted phase choice in this declared family is the actual zero vector. Even allowing arbitrary integer lifts cannot repair a nonzero residue's denominator obstruction to that interval. At a G birth, the older common-tack perturbation fails local supports already. Thus a uniform prime-lift typicality argument does not just have a missing probability-of-truth interpretation: its randomness ranges over explicitly disallowed source modifications when the local BBP contract is enforced.

For the H bank the probability of the all-zero point is product 1/p_i. The PNT gives log of the prime product (2+o(1))B, since p_i covers primes in (2B-1,4B-3]. Hence the selected point has mass exp(-(2+o(1))B), much smaller than LC-9's exceptional-set upper bound. No conclusion about its membership follows. Positivity plus actual endpoints and the local supports also excludes late nonzero corrections by LC-03, but that is an authentication theorem, not a proof of the inequality at the sole selected point.

**Next discriminating arithmetic probe.** Use the exact null-derived gamma_t and a_t, c_t of LC-2/4 to analyze LC-6's remaining long-range signed pair sum or the actual centered block products LC-10. The local conductor gives a stricter shadow control than accumulated tacks: any argument attempting to turn an apparent statistical defect into a shared admissible small rational forcing must explicitly construct that lift; it is forbidden in this class by LC-03. Therefore attack the original integer carry products rather than averaging across that class or identifying a stationary law with a counterfactual source. A useful intermediate estimate would constrain the signed distant products under the joint low-height force congruences; neither those congruences' mere uniqueness nor the ensemble mean supplies it.

Ledger: LC-09/10 proved as conditional-family and selected remainder estimates with different quantifiers. Actual selected signed long-range upper bound UNVERIFIED. No normality/RH proof.

