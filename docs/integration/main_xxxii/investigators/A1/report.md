# A1 — Mathematical archaeology of PR #934 (base + side tail), stack #935–#943/#945, and #944

Auditor: A1. Snapshot: main 58fc90ef, #934 head 40399ba0, stack tip c5085e61, #944 677b123a.
Machine records: `claims.jsonl` (259), `edges.jsonl` (126), `coverage.json`. Rechecks: `/home/claude/scratch/A1/rechecks/*.py` (97 claims marked independently_rechecked; most rechecks are exact Fraction arithmetic. CV-06, AM-05, RM-05 and FS-10 were rebuilt in float or 60-digit Decimal, so they corroborate but do not certify).

Scope covered: 30 packets.
- 11 on the #934 base: the 10 `research/2026-12-16/*` packets plus `2026-12-17/principia_rigiditatis_adjunctae`.
- 8 on the #934 side tail 320a0b24..40399ba0: triadis_adjoint TF, filorum_causalium CRST, numerorum_causalium NC, periodi_causalis PC, campi_virtualis CVF, automatorum_causalium HA, memoriae_causalis HM, metricae_causalis CM.
- 10 stack packets at tip973: TA, TEX, GCF, WBT, HNR, TR, AS, AQ, RS, TD.
- 1 grammatica packet (GRAT, #944).

I read every MANUSCRIPT.md in full. I did not execute any probes or certificates, and I read README/VALIDATION files only in part (see coverage.json).

Audited-status totals: ORIGINAL_PROVED 139, CLASSICAL 57, REFUTED 21 (all agree with the repo's own refutations), PROPOSED_ROUTE 17, CONDITIONAL 12, REDISCOVERY 5, EXACT_FINITE_CERTIFICATE 3, PHYSICAL_INTERPRETATION 2, NEW_COMBINATION 1, IMPORTED 1, CONJECTURE 1. **No INVALID_PROOF was found, and no load-bearing identity that I rechecked failed.**

## 1. Principal results (strongest genuine content)

1. **Computer-assisted Weil positivity across the first prime contacts**:
   - CV-06: lengths (65/128)log2, with a parity refinement to (35/64)log2, and gap 1/20000. Source: causalis_variationalis/MANUSCRIPT.md:361 @14deaad0.
   - AM-05: length 1.11, which is longer than log 3, with gap 1e-9. Source: activationis_multiclock:279 @9d13057b.
   - RM-05: length 1.39, which includes log 4, with gap 1e-14. Source: renormalisationis_multiclock:303 @99697087.
   - My float rebuilds reproduce λ_min(CV-06 Galerkin)≈4.98e-4>4.46e-4 and λ_min(S_e)≈7.86e-9>1e-9 for AM-05.
   - For RM-05, λ_min≈1.2e-13 is at the level of float noise, so it is **not independently certified**: the margin is thin and the result rests on the packet's own interval certificate.
   - RM-01 (:40) is an exact Schur-flow law, dS/dL=−A⁻¹h_Lh_L*. It makes the loss of positivity monotone in L and is the conceptual core.
2. **RR-04** (routing_rigidity:210 @4f62ae9a): a T(x)=bx mod 1 invariant measure with a rank-frozen stationary quantile joining is Haar or atomic. This is a clean measure-rigidity dichotomy. It is original as formulated, but close in spirit to Furstenberg ×2×3 rigidity arguments.
3. **HNR-02** (fibri_nullius:101 @5a134c01): universal shell saturation of BBP denominators, D_B=lcm(odd ≤ 16B−1)-type. I verified it exactly for B=1..64 and verified the K_B debt for B=4..64.
4. **GCF-03** (campi_gaussiani:157 @18f3c33b): exact factorisation C(z)=(1−z)(4z+4z²+4z³+2z⁴+z⁵), which gives the π BBP tail as a positive mixture T(x)=∫(x+a)⁻²dν(a). I verified the tails for N=0..5.
5. **HP-04** (hodge_paritatis:313 @eb7ace9e): two Collatz periodic words share a root iff they commute; the commutator translation has v₂ equal to the first mismatch. I verified this on 3,844 word pairs with 0 failures.
6. **CM-08L** (metricae_causalis:470 @40399ba0): only finitely many consecutive prime-power births use a fixed finite prime set. It is correct, but it is a special case of Tijdeman/Størmer, which the packet does not cite.
7. **TD-02** (tenacitatis:86 @c27505d9): exact second-difference law ‖I_k‖²=E_{k+1}−2E_k+E_{k−1}, convexity, and the amplification sum. I checked it exactly on 40 random cyclic words. It is the collision-entropy analogue of block-entropy convexity.

## 2. Status disagreements (42 records with status_agrees_with_repo=false)

**Correctness downgrade: 1 claim.**
- TD-04 (tenacitatis:186) is labelled PROVED LOCAL, but it holds only relative to AS-08 and TR-01. I therefore record it as CONDITIONAL, and TD-05 inherits the condition.

**Originality relabels: 41 claims.** The repo's "PROVED LOCAL" is correct as a statement of validity, but the content is textbook:
- VO-08a, CV-02, HP-05, PA-04, PA-05, AR-01, AR-02
- TF-05, TA-01, TA-06
- CRST-01/02/03/04/06/07: the classical bosonic string, as in Tong ch. 1–2
- NC-03 (Bost–Connes), PC-02, PC-04, CVF-04, CVF-06
- CM-01 and TD-01: both are the ANOVA/Hoeffding decomposition
- CM-05 (Erdős 1946)
- TEX-02/05/07, GCF-05, HNR-08, AQ-01, RS-02
- GRAT-01/02/03/04/06/07/08/09/12/13. These are respectively Witsenhausen, XOR side-information, Donoho–Huo, Pareto scalarisation, Bates–Granger, qubit joint numerical range, Mori–Zwanzig and Friedland–Torokhti.

**Rediscoveries that the repo does not flag:**
- AF-03 is the Hermite/Schur–Cohn inertia theorem.
- CV-05 and AR-06F are small-support Weil positivity. The Connes–Consani archimedean positivity for supports ≤ log 2 is uncited. AR-06F (length 1/200) is a strictly weaker duplicate of CV-05.
- TF-03 is Hamburger's theorem, uncited.
- WBT-01 is a Landau/Mellin-type RH criterion.

## 3. Gaps, unpaid assumptions, circularities

- **No logical cycles were found** in the requires/proves/supplies/transports graph.
- **Seven equivalent reformulations of a single open problem**, base-16 normality of π:
  - IT-06T (stress_transport:330, CONJECTURE)
  - TR-04 (:56)
  - AS-08 (:171)
  - WBT-04 (:286)
  - RS-03 matched mode (:163)
  - TARGET TD (tenacitatis:243)
  - the AQ/PC exposure targets

  Each one is proved equivalent to the previous target. None of them shrinks the gap, so they should not be counted as progress toward normality.
- **Unpaid premises:**
  - IT (#934) depends on OB-45/58 from **unmerged #933**.
  - WBT-05 (:358) is missing its cost-transport premise.
  - RR-05 (:274) assumes M_B→0.
  - VO-01S assumes structural selection.
  - AF-07 and FS-04C are contracts, not proofs.
- **Hostile controls already in the packets block the over-reads**: RS-03X (literal-prefix lock), AS-07, TD-06 terminal edit, FS-10 (finite-mesh sign mismatch), and AM-01, whose no-go shows the CV-06 exact-cell method cannot pass log2+log3.

## 4. (a) #934 side tail vs the stack

- None of the 8 side-tail packets exists in tip973. They were forked at 3e93efce, and the stack descends from #934(part), not from 40399ba0.
- Several stack packets depend on the side tail **through pinned GitHub blob URLs** rather than in-tree paths:

| Stack packet | Side-tail targets it cites | Pinned at |
|---|---|---|
| campi_gaussiani #937 | TF-02/03, CRST | 3157ae35 |
| quanti_causalis #942 | PC-01, CM-02/03, CRST | 40399ba0 |
| rigiditatis_reciprocae #943 | PC, CM | 40399ba0 |
| tenacitatis #945 | CM-01/03 and GRAT | 40399ba0 and 677b123a (#944) |

- **Merge hazard:** if the stack merges without the side tail and #944, these citations point outside main.
- **No stack packet contradicts the side tail.** Re-derivations and specialisations:
  - AQ-06 ≡ PC-05b birth law (up to a factor of 2 in normalisation)
  - RS-04 specialises PC-05b
  - RS-06 uses an affine 1/d compression, while PC uses a chronological 1/d². These are different maps, not a conflict.
  - AS-03 kernel ≈ HM-01
  - TEX-04 chart ≈ TF-01
  - NC-03 ≈ TA-04
  - TD-03 is explicitly "CM-shaped" but not identified with CM.
- **TF (triadis_adjoint, tail) vs TA (triadis_adjunctae, #935):** these are two independent forks of the same "three involutions R, C, J" refinement, under the same title. TF-01≈TA-01/05. TF-02/03/04/06 have no counterpart in TA, and TA-02/03/04/06 have no counterpart in TF. One canonical packet should absorb both; the TF-02 Gram lens and TA-04 dilation unitarity are the unique parts.

## 5. (b) Claim-ID prefix collisions

**Within the audited set:**
- AR: rigiditatis_adjunctae AR-01..08 is continued as AR-09+ by triadis packets.
- PA: pisot_adelici PA-* vs main principia_acuum PA-04. **AF and FS on the same branch cite main PA-04**, which makes this collision live.
- OB: #933 objectivitatis vs main leah_gamma_twist.

**Against main research packets:** TF, TA, PC, HM, AS, CM, CV, HP, IT, NC, HA, TR, AQ, AF, RS (main RS-* in principia_restitutionis and others) and **TD**.
- The TD collision is the newest and most dangerous. Main `research/2026-12-12/principia_transductionis_bbp` already defines TD-01..TD-08, TD-07B and TD-07C, **in the same BBP domain**. Main TD-07 is a "source-selection firewall", cited in main principia_reditus/bbp/MANUSCRIPT.md:55. Tenacitatis reuses TD-01..07.

**Against registry bare prefixes:** CH, OR, TF, AR, PC, HM, AS.

**Collision-free:** GRAT, CRST, CVF, TEX, GCF, WBT, HNR, AQ (in my scan of main).

## 6. (d) Terminology translation table

| Concept | Names across packets |
|---|---|
| Uniform-reference ANOVA / Hoeffding | CM-01 "perpendicular cell response" = TD-01 "Wonderboy/Nastyman interaction" = classical two-factor ANOVA |
| Common/differential split | RS "matched/differential" (RS-SEW) = TD "M/D" (TD-D) = AS "common-null" |
| Bernoulli kernel | RS "Green trace 1/12 per side" = B₂({y−x}) = AQ/PC compliance C_K |
| Base-16 normality of π | TARGET PS ≡ IT (17) ≡ TR ≡ AS ≡ WBT-04 ≡ RS matched ≡ TARGET TD |
| Three involutions | TF "R,C,J on M(z)" = TA "Klein four on s" |
| Bost–Connes dilations | NC-03 S_n = TA-04 D_p |
| Birth flow | PC-05b = AQ-06 = RS-04 (one-sided) |
| History kernel | HM-01 e^{−t} = AS-03 backward kernel |
| Small-support Weil positivity | CV-05 ⊃ AR-06F (Connes–Consani) |

## 7. (e) Candidate bridges to the downstream frontier, with exact hypotheses

**Mixed-curvature obstruction M(r,q)=U(2r,q)−U(r,q)−U(2r,q+1)+U(r,q+1).** This is the bridge with the best payoff. The algebra below is elementary and I checked it; it is not taken from any packet.
- *Hypothesis:* U(r,q)=⟨f,Π_rΣ_q f⟩, where {Π_r} are orthogonal projections increasing in r (Π_r≤Π_{2r}), {Σ_q} are decreasing in q, and **every Π_r commutes with every Σ_q** (the product-reference structure of TD-01/CM-01).
- *Conclusion:* M(r,q)=‖(Π_{2r}−Π_r)(Σ_q−Σ_{q+1})f‖²≥0. This is exactly the TD "interaction" coordinate, and TD-02 shows it is the second difference of the energy.
- *Implication:* an obstruction M<0 can come only from **non-commutation** of the scale and index projections. That locates where a selected-coherent-work bound must fail.
- *Sources to transport:* TD-01/02, CM-01/03 (A=TD=DT commuting characteristic operators), and HP-04 (a commutator measures exactly the failure of a shared root).
- *Unproved:* that the frontier's U has this projection form.

**RH.**
- CV-06/AM-05/RM-05 supply Weil positivity on intervals of length ≤1.39 only.
- RM-01's monotone Schur flow gives: RH ⇔ S_L≥0 for all L, under fixed-bank hypotheses (RM-01 :40).
- CV-07 (:487) proves min-max convergence of the finite signed compilers to the continuum form at fixed R.
- *Hypothesis needed:* uniform-in-L control of h_L. No packet supplies it.

**Collatz.** HP-04 (commutation ⇔ shared root, with v₂ commutator) and GRAT-11 (parity word plus endpoint inverts uniquely; equal spectra do not imply equal source) are exact finite tools. Neither bounds trajectories.

**EHHS.** No packet supplies a theorem. The CRST and TA-07 physical readings are interpretation only.

## 8. Recommended canonical destinations

1. Merge TF and TA into a single triad packet that keeps TF-02 and TA-04.
2. Rename the tenacitatis TD-* before any merge (suggested prefix TEN-), and rename pisot_adelici PA-* (suggested PAD-).
3. Move the side tail into the stack, or replace its pinned-URL citations with in-tree copies.
4. Mark the seven normality targets as one equivalence class in the frontier documentation, not as separate results.
5. Relabel the 41 textbook items as CLASSICAL / SUPPORTING_LEMMA, with citations.
6. Make CV-06/AM-05/RM-05 the RH-side certificates, with RM-05 flagged for an independent interval re-certification.

## 9. Open questions

- Can RM-05's 1e-14 gap be re-certified with interval arithmetic independently of the packet's own certificate?
- Does the frontier's U(r,q) admit the commuting-projection form? If it does, M(r,q)≥0 is free; if it does not, the commutator is the object to bound.
- Does some unconditional bound on fixed I_k for the actual BBP winding word exist (TD-07)?
- Hamburger and Connes–Consani attributions need to be added to TF-03 and CV-05.
