# PRINCIPIA TRANSDUCTIONIS BBP — source-preserving windows, reciprocal momentum, and the operational vacuum criterion

2026-12-12 (America/New_York). Author cue: BBP is a finite window onto what is already arithmetically supported in the carrier; "(carrier x bbp) / (carrier) = (carrier)"; the talisman transduces observer momentum into the virtual field. Additive child of HB-01–07, draft #918 at 309df323dabecf00ed4643fda62546359dd4a704, VACUI #917 at 84d729ca72460899bccf0680da9e198f5a826c5b. Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. No main/sibling/archival source edits or merges.

## Source passport and scope

Read pinned AGENTS.md, docs/PI_NORMALITY_FRONTIER.md, the HB predecessor README, native IMPULSUS VACUI and virtual-field/observer material. Preserve the original zero anchor and the four signed BBP poles, their exact completion, and the distinction between a selected shell and a reference ensemble. Existing project results: VF-01/02's Bernoulli Green norm, SC-03/05's hidden-field and primitive-radix ledgers, DM-01/02's forgetting/energy separation, HG/HB's native boundary encoding and phase-blind entropy. The present extension supplies an exact controlled rotor echo, an energy-constrained operational characterization of the same selected normality criterion, a finite-window rank obstruction, and certified finite-shell Green/channel upper bounds.

Classical ingredients are graph embeddings, Weyl translations, trace norm, Stinespring controlled-unitary dilations, Fourier/Parseval, Bernoulli polynomial B2, and the elementary Weyl equidistribution criterion. For terminology and general energy-constrained diamond norms see M.E. Shirokov, "On the energy-constrained diamond norm and its application in quantum information theory," Problems of Information Transmission 54 (2018), 20–33, https://arxiv.org/abs/1706.00361 (author abstract consulted). The BBP evaluation is Bailey, Borwein and Plouffe, Mathematics of Computation 66 (1997), 903–913, DOI 10.1090/S0025-5718-97-00856-9, NASA original report https://ntrs.nasa.gov/citations/19970009337. No physical experimental result, gravity/ER=EPR, physical vacuum-energy extraction, quantum speedup, RH, Collatz, or pi-normality proof claimed. No historical priority claim. All new scoped results have direct derivations below.

## TD-01 — decorating a carrier is not adding an independent carrier (PROVED LOCAL)

Let C be any declared marked carrier including the source identity and clock when needed. A deterministic lawful report W:C->R (or partial report on a specified subcarrier) has graph G={(c,W(c)):c in C}. Projection G->C is bijective with inverse c->(c,W(c)). Any existing legal transition f on C lifts to the graph via this bijection; no extra source state or lawful action is generated. This is a precise type-safe reading of the author's cancellation expression. It is not literal cancellation of Cartesian products, and quotienting by the entire carrier would be a different operation.

For finite discrete probability laws P on C, H(C,W)=H(C), H(W|C)=0. Pushforwards of two laws through the SAME marked graph bijection preserve TV and KL (including infinite KL, if the definitions permit). For a restricted observer report A(c), H(W|A) can nevertheless be positive. Thus logical redundancy relative to the full carrier does not mean operational recoverability from an arbitrary aperture.

In a finite orthonormal-label model V|c>=|c>|W(c)> is an isometry, preserving the nonzero spectrum of any full encoded density matrix. It can create correlations between the two registers on coherent superpositions; tracing the window register removes off-diagonal terms between distinguishable W values. A unitary controlled write into a prepared blank can be inverted. This requires a physical or computational implementation and an initialized register; it is not a zero-work theorem. Entanglement/entropy of a reduced state is not an invariant of the underlying arithmetic set alone. The HB result was about a particular code and phase family; do not turn it into a universal claim that entanglement entropy is always phase-blind.

## TD-02 — exact source-marked reciprocal momentum transduction (PROVED LOCAL MODEL)

Two mathematical rotors S and F have angles x,y in T=R/Z, and momenta P_S=-i hbar d/dx, P_F=-i hbar d/dy on periodic Sobolev domains. Define a field translation and a relative-coordinate kick

    D(a) psi(x,y)=psi(x,y+a),
    K_h psi(x,y)=exp(2 pi i h(y-x)) psi(x,y), h integer.

D(a) is unitary and preserves both momenta. On the common Fourier core, and hence on the appropriate momentum domains,

    K_h† P_S K_h=P_S-2 pi hbar h,
    K_h† P_F K_h=P_F+2 pi hbar h.

Both gates commute with total momentum P_S+P_F; the latter shifts observer and field momenta equally and oppositely. For finite second moments, free kinetic energy P_S²/(2 M_S)+P_F²/(2 M_F), M_S,M_F>0, changes under K_h by

    δ (E P_F/M_F - E P_S/M_S) + δ²/2 (1/M_F+1/M_S),
    δ=2 pi hbar h.

A work/driver ledger is still required; total momentum conservation does not imply kinetic energy conservation. A relative kick can transduce momentum supplied by the declared instrument; nothing here attributes its supply to the BBP number or proves a physical coupling.

The exact Weyl relation is

    D(a) K_h D(a)† = exp(2 pi i h a) K_h,
    D(a) K_h D(a)† K_h† = exp(2 pi i h a) I.

Now control D by a finite marked chronological label n with a=x_n, the actual BBP phase. The open conjugated kick transfers the same opposite momenta for every n while imprinting the source phase on a coherent clock. The closed echo returns the two rotor registers exactly and imprints the diagonal phase diag(exp(2 pi i h x_n)) on the clock. On a uniform coherent clock |+>=B^-1/2 sum_n|n>, its overlap with the original |+> is the actual W_B(h). Clock dephasing destroys that interference but leaves the momentum populations of the kick unchanged. The external clock controls and coherent initial preparation are stipulated resources; neither the open nor closed gate is an assertion of free physical work or an efficient BBP implementation.

This is compatible with the static-carrier interpretation: every source label and arithmetic rule is unchanged. The change occurs in the observer/field/register state. Passive coordinate changes alone do not implement this coherent gate. A phase from one specified source cannot be substituted for another simply because the local momentum algebra is identical.

## TD-03 — the selected window is an actual translation channel (PROVED LOCAL)

Write b=16, U_0=0, U_n=b U_(n-1)+r(n),

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

As inherited, r(n)=6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)] for a=8n-7, so 0<r(n)<4. The genuine completed angles are z_n={16^n pi/16}; the raw x_n={U_n} differ from them by a positive completion tail at most (8n+1)^-2 in circle distance. Sample n uniformly from I_B={B,...,2B-1}. Write mu_B and mu_bar_B for the raw and completed empirical phase laws, not the zeta-weighted law of VACUI.

On the total-zero momentum sector |j>_rel=|-j,j>, j integer, the relative rotor has dimensionless momentum K|j>=j|j> and energy budget E=Tr(K² rho). The physical kinetic energy in this sector is a positive constant multiple of K² if both masses are fixed. D(a)|j>=e(ja)|j>, e(t)=exp(2 pi i t). A uniform controlled translation followed by tracing the clock implements

    Phi_mu(rho)=integral_T D(a) rho D(a)† dmu(a).

The same channel follows from a coherent uniform clock or its incoherent mixture when the clock is discarded. Retaining the clock preserves the joint coherent information. For all j,k,

    Phi_mu(|j><k|)=hat_mu(j-k)|j><k|,   hat_mu(h)=integral e(ha)dmu(a).

The Haar reference m gives the complete momentum dephaser Phi_m. This is the specific virtual-field vacuum reference in this instrument: neither an ontological vacuum nor the zero-energy state |0>. Every momentum population is preserved by every Phi_mu, but off-diagonal observations distinguish different phase laws. For the actual BBP shell hat_mu_B(h)=W_B(h), with no Galois averaging, fresh source randomization or uncontrolled phase substitution.

For E>=0 define the operational distance

    Delta_E(mu)=(1/2) sup ||[(Phi_mu-Phi_m) tensor id_R](rho)||_1,

over all density operators rho on the rotor and an arbitrary reference R, with Tr[(K² tensor I)rho]<=E. Thus 0<=Delta_E<=1. This is half the energy-constrained diamond norm for this difference of channels (the energy budget is on the rotor). Equal-prior discrimination probability is (1+Delta_E)/2 at the optimum/supremum. E=0 gives zero for every mu, since only the ground momentum is available. Positive fixed E permits low-amplitude high-harmonic probes.

**Finite momentum reduction.** It suffices to consider pure input states, by purification and trace-norm contraction under discarding extra references. For a finite set of momentum modes write |psi>=sum_j |j>|a_j>, p_j=||a_j||². The vectors |j>|a_j>/sqrt(p_j) with p_j>0 are orthonormal even if the normalized reference vectors are not. Thus the output difference is unitarily embedded from the scalar matrix

    A_mu(p)_(j,k)=sqrt(p_j p_k) [hat_mu(j-k)-delta_(j,k)].

The exact distance on that input is ||A_mu(p)||_1/2. Conversely every probability vector p is realized without a reference by the pure input sum sqrt(p_j)|j>. The finite momentum-aperture optimization is exactly the maximum of this expression over p_j>=0, sum p_j=1, sum j² p_j<=E. In the infinite rotor the supremum of the finite-support versions equals Delta_E: truncate a purification to |j|<=H and normalize; this converges in trace norm and does not raise its mean energy (the removed momenta have larger squared values). The trace norm difference of outputs converges by contractivity. No numerical global maximizer was sought in this packet.

## TD-04 — Green energy is an operational vacuum criterion (PROVED LOCAL; selected limit OPEN)

For any probability mu on the circle, put

    J(mu-m)=sum_(h!=0) |hat_mu(h)|²/(2 pi² h²).

This is the inherited zero-mode-free inverse-rotor Green energy. It is finite, and zero iff mu=m. Fix E>0 and a_E=min(1/2,sqrt(E/2)). The exact two-sided bounds are

    (pi² a_E/2) J(mu-m) <= Delta_E(mu)
       <= min(1,sqrt(2) pi sqrt(E J(mu-m))).

**Upper bound.** Let sigma=mu-m and let g be its periodic mean-zero primitive, g'=sigma in the distribution sense. A finite signed zero-mass measure on the circle has such a BV primitive. Fourier/Parseval gives ||g||²_2=J/2, using the h!=0 derivative multiplier of modulus 2 pi |h|. For a pure finite-energy rotor/reference input let F(a)=(D(a) tensor I)|psi><psi|(D(a)† tensor I). Its trace-class derivative has norm at most 4 pi sqrt(E), since the derivative of the unit vector has norm 2 pi ||K psi||. It is trace-norm continuously differentiable; this follows from the strong continuity of D on psi and K psi. Integrating by parts (or first pairing with any bounded observable),

    integral F d sigma = -integral F'(a) g(a) da.

Thus half its trace norm is at most 2 pi sqrt(E) ||g||_1 <= sqrt(2) pi sqrt(E J). Purify mixed inputs to obtain the same uniform estimate over all references. No cutoff or Fourier-series truncation is needed for this bound.

**Lower bound.** Probe a pure superposition of momenta 0 and h!=0 with p=min(1/2,E/h²) on h. Its exact distance is sqrt(p(1-p)) |hat_mu(h)|, which is >=a_E |hat_mu(h)|/|h|. Consequently

    J <= (1/pi²) sum_(h>=1) min(h^-2,(Delta_E/a_E)²)
      <= 2 Delta_E/(pi² a_E).

The last step integrates the decreasing function min(x^-2,d²) on x>=0, with d=Delta_E/a_E, whose integral equals 2d (zero handled separately). This proves the bound. It is not claimed sharp at each E and mu.

It follows by the ordinary Weyl criterion and dominated convergence over h that the following are equivalent for the genuine completed BBP source:

    (i) pi is base-16 normal;
    (ii) J(mu_bar_B-m)->0 over ALL integer B;
    (iii) Delta_E(mu_bar_B)->0 for ONE fixed E>0;
    (iv) Delta_E(mu_bar_B)->0 for EVERY fixed E>0.

Indeed normality implies every fixed shell character tends to zero, hence J->0 by the summable weights. Conversely vanishing J controls every fixed h; dyadically decompose an arbitrary prefix into shells [B,2B) with at most O(log N) isolated endpoint clocks (or use the inherited all-shell criterion), discard a fixed initial segment, and recover Weyl cancellation on prefixes. Multiplying pi/16 by 16 shifts a finite number of digits and does not change normality. All integer starts B are needed, not just a finite or sparse tested subsequence.

The operator criterion is new as a resource-calibrated reading of the existing normality target, NOT a proof of its decay. It exposes which operational quantity a momentum-limited observer would have to whiten. The vacuum condition concerns the induced channel, not a modification of the arithmetic source.

## TD-05 — raw/completed and finite-resolution transport are uniformly priced (PROVED LOCAL)

For a pair a,b on the circle use the shortest lifted difference. For any pure input with rotor energy <=E,

    ||(D(a)-D(b))psi|| <= 2 pi sqrt(E) dist_T(a,b).

This follows by integrating the derivative or |e(j a)-e(j b)|<=2 pi |j| dist_T(a,b). The trace distance of the two output pure states is at most their vector difference norm. Purification gives the same bound for arbitrary inputs/references. Therefore for two paired phase clouds with the same uniform clock and mean circle displacement eps, the half energy-constrained channel distance is <=2 pi sqrt(E) eps by convexity. In particular

    |Delta_E(mu_B)-Delta_E(mu_bar_B)| <= 2 pi sqrt(E)/(8B+1)².

It remains small even at moving energy E_B=o(B^4), independently of a finite momentum cutoff. This transport estimate does not by itself prove either channel is near Haar.

Similarly, if every genuine phase is certified in a radix cell [a/L,(a+1)/L), and nu is the empirical measure of the cell left endpoints, then

    Delta_E(mu_bar_B) <= sqrt(2) pi sqrt(E J(nu-m)) + 2 pi sqrt(E)/L.

The rational cell energy can be evaluated exactly, without computing any trigonometric quantities, by the periodic Bernoulli kernel

    J(nu-m)=B^-2 sum_(i,j) B2({x_i-x_j}),
    B2(t)=t²-t+1/6,  x_i=a_i/L.

Sort a_0<=...<=a_(B-1) in [0,L). For S=sum a_i, Q=sum a_i², T=sum_(i=0)^(B-1)(2i-B+1)a_i, the exact identity is

    J(nu-m)=1/6+2(B Q-S²-L T)/(B² L²).

To prove it, use B2({x-y})=B2(|x-y|) for the points on the unit interval; sum squared and absolute pair differences in sorted order. Repeated values and cell seams cause no issue. This is an O(B log B) sorting calculation plus O(B) sums (arithmetic bit costs separate), rather than a truncated character sum or O(B²) pair loop. For a nonnegative rational x one can certify sqrt(x) from above by taking ceil(sqrt(ceil(x L0²)))/L0 at any positive integer L0, with both ceilings implemented by integer arithmetic. Together with pi<22/7 this yields entirely rational upper certificates for Delta_E at rational energy.

## TD-06 — finite-window coherence rank obstructs unrestricted whitening (PROVED LOCAL)

Take any empirical law with at most B distinct atoms (in particular the BBP window). Probe a pure uniform superposition of d distinct momentum modes. The output of Phi_mu is a mixture of at most B pure vectors, hence has rank <=B, while Phi_m gives the maximally mixed state I_d/d on this momentum span. Measurement of the support projector of the former output distinguishes the two with trace-distance lower bound max(0,1-B/d). Use d consecutive momenta centered as j=-floor(d/2),...,ceil(d/2)-1, whose exact energy is

    E_d=(d²-1)/12 (d odd),   (d²+2)/12 (d even).

Thus for E>=E_d,

    Delta_E(mu)>=max(0,1-B/d).

For fixed B the unconstrained diamond distance (halved) is one. If E_B/B²->infinity, choose d_B/B->infinity with E_d<=E_B; then Delta_(E_B)(mu_B)->1 for EVERY B-point window, including windows from a truly normal sequence. If E_B/B²->c>1/12, the same argument gives liminf at least 1-1/sqrt(12c). These are one-sided obstructions, not a claim of a sharp transition for the selected BBP law.

The uniform grid with B points is an exactly solvable control: its character equals 1 on multiples of B and 0 otherwise. On d consecutive modes the uniform probe output splits into residue blocks; a block of n labels has one eigenvalue n/d and n-1 zeros. Hence this witness attains max(0,1-B/d) exactly. In fact J(grid-m)=1/(6B²), so TD-04 gives Delta_E<=min(1,pi sqrt(E/3)/B). It approaches Haar when E=o(B²), while the high-energy rank obstruction persists. This establishes the scale of the obstruction on a concrete reference family, not on the authenticated BBP source. In the selected source E_B J(mu_B-m)->0 is a sufficient joint-resolution estimate; it remains unproved in the desired regimes.

The order of limits is the precise issue: no finite window can reproduce every aspect of an infinite reference at unlimited resolution. A finite observer can still approach a coherent vacuum operationally at a fixed resource budget. This is not gravitational horizon entropy, complexity=action, or a physical energy bound in joules.

## TD-07 — source-selection firewall and the next proof target (PROVED LOCAL controls; selected estimate OPEN)

A source-agnostic echo or entanglement theorem cannot select the BBP trajectory. Here is a same-forcing wrong-origin control with an explicit finite formula. Fix N and P_N=sum_(j=1)^N 16^-j r(j). Set c_N=1/15-P_N. Then U'_n=U_n+16^n c_N obeys the identical four signed pole recurrence. For n<=N,

    U'_n=16^n/15 - sum_(j=n+1)^N 16^(n-j) r(j).

Its raw circle values are within the genuine tail bound of the constant 1/15 (since 16^n/15 has fractional part 1/15). Its completed values, using alpha+c_N with alpha=pi/16, are similarly near 1/15 on this finite range. This gives a finite-shell family with the identical relative kick algebra, total-momentum conservation and structural graph law, yet low-harmonic phases almost aligned. It changes the original seed and need not retain the HB prime rail labels; HB-06 already supplies the stronger finite wrong-anchor/same-rail control. Neither is a counterexample to the authentic zero-seeded source. No fixed alternative nonnormal infinite trajectory is inferred from these shell-dependent seeds.

This distinguishes source-conditioned structure, the cost of access, and a change of origin. Neither the graph bijection, recoil, entanglement entropy, Green norm definition nor finite-support horizon pays the selected cancellation debt. The next verdict-changing probe is an authentic-source uniform bound on J(mu_B-m), or equivalently Delta_E for fixed E>0; exploit actual signed forcing and order/prime rails, not replacement by Haar or the zeta law. In particular, HB-06's D_d is still a sufficient diagnostic and requires actual identity-embedding control; the new operational distance explains the target but is not a generic dephasing argument proving it.

Fellowship: Frodo keeps actual clock and original source; Sam retains the graph/anchor, action controls, raw/completed cells, and energy/phase-error ledgers; Smeagol proposes a transport or reduced detector; Gandalf verifies the echo, exact Green arithmetic and operational bounds on the same source; CUCC requires the joint relative readout. Gollum is an unpriced driver, a substituted seed or reference, a phase-blind measurement advertised as complete, or a claim of unlimited whitening at fixed finite B. Physical preparation, autonomous dynamics and metric/energy calibration remain open.

## Validation receipt

Executed channel_probe.py in the local container with Python/NumPy. Exact source enclosures at ALL B clocks on four shells B=512,2048,8192,16384, ten hexadecimal digits each for raw and completed phases: 27,136 raw cells and 27,136 completed cells (54,272 total). Source formula independently checked for every term at the four prefix lengths P=2B+22. Exact fixed-point proof: L_n=sum_(j<=n) floor(16^(P-j) r(j)), so L_n<=16^(P-n)U_n<L_n+n; L_P<=16^P pi/16<L_P+P+1 because the omitted positive tail is <1 at that scale. Shift both endpoints by 4(P-n-10) binary positions, require equal integer cells before reducing modulo 16^10. Thus the cells and the ensuing rational Bernoulli energies are certified. The Python probe independently checks 75 exact sorted-vs-pairwise Green sums; 216 numerical uniform-grid trace-distance tests and 20 direct ancillary-input vs weighted Schur-matrix numerical comparisons. The latter eigensolves, Weyl amplitudes and lower-witness readouts are floating smoke checks only. The rational channel upper certificates require no floating arithmetic; output decimal renderings are only approximations. Source file Git blob e45d248ecbb50abc33f11dc39bd6b82676a30191 matched the actually executed local file. The run includes nonmonotonic numerical lower witnesses; no extrapolation from four shells.

Executed echo_probe.mjs in the tool isolate: 3,955 exact rational Weyl echo checks and 3,955 reciprocal momentum/kinetic-ledger checks on the literal first 113 source clocks (including zero), 113 wrong-anchor finite-lock/forcing controls, 113 graph decoding checks, 2,900 independent exact sorted-vs-pairwise Green configurations (416,150 ordered pairs), and 3,200 grid block-spectrum integer checks. Distinct implementations and test regimes by the same researcher, not blind independent witnesses.

Representative certified upper bounds on Delta_1 for the completed shells, rounded UP for display: 0.074615, 0.034606, 0.012960, 0.010376, respectively. Raw exact cell energies and the exact rational certificates at E=1,4,16 are in the receipt. These are upper bounds on the true operational distance for the individual finite windows, not fitted scaling or proof of its limit. In particular the numerical lower witnesses need not be monotone.

Run: python channel_probe.py (NumPy), node echo_probe.mjs. Full root/provenance/observer/ordinal/Lean and hosted CI not certified here. TD-01/02 scoped structural/model theorems; TD-03–06 scoped operational estimates/equivalences; TD-07 controls and open selected proof target. No assertion of proving normality, physical gravity, or an autonomous vacuum device.
