# PRINCIPIA GEOMETRIAE INVARIANTIS
## Gauge-invariant marked holonomy, relational observable algebras and multiscale Green geometry

**Research-only; finite exact theorems under stated hypotheses.** 2026-12-25.
Parent: NEXUS VACUI, #1054, commit `cebf32f69ac753f79f44bbad164e481f3a621eb9`.
No physical gauge principle, continuum spacetime, normality, RH, or vacuum dynamics is established here.

### 0. Steelman and typed source contract

The proposal is that a physical bridge should be constructed *between* the forward and reciprocal carrier descriptions, not by assigning an absolute phase to one. The rigorous finite question is: which observations descend through changes of deck chart; which information is erased if translations become gauge redundancies; and what does a shared reference restore?

The existing marked SUCC/FUCC contract (docs/CUCC.md, GA-40–42; GA-46/UA-01–03) is essential: forward U and reciprocal U* are descriptions of the **same marked operation**. CUCC is their realized, test-separated joint report, not a claim that two arbitrary independently sampled histories couple. The constructions below use the finite permutation representation of these marks. They do not assert a new identity of physical theories. Compare AC-06/10 (CURVATURAE ARITHMETICAE #1052) for native two-hit prime marks; NV-02/03/04 for nested chart carry; NV-10/11/13 for curvature, seed and history geometry.

Fix radix b=16, a certified finite BBP/Gamma window (K,j,t), and exact raw rational states x_r=omega_{j+r}, r=0,...,t, such that x_{r+1}=b x_r-f_r. Retain exact f_r, w_r, Gamma history, source seed, indices and raw rational denominators; no inferred floor from a residue. D=lcm of all raw denominators, hence a_r=D f_r is integral. NV's protected old bank q and fresh-prime set S satisfy: Q=qP, P=prod_{p in S}p, gcd(q,P)=1, all prime factors >5, a_r=0 mod q, and at each fresh p exactly two nonzero entries of a_r, D has valuation one, and the oriented, terminal-weighted primary kicks are -b beta_p and beta_p in increasing source time. Require t>=5, nonempty S. These hypotheses are checked, not assumed for every window. A prime not certified fresh is not silently discarded: it remains in the raw source and complement. The archive records source indices, every raw value, f_r, signs, windings, and oriented comparisons. Distinct copies of a state space, quotient and raw history must not be identified.

On Z/Q, F_r:x -> b x-a_r. All maps are unitary permutations. CRT splits x=(d,y) with d mod q and y mod P. F_r passes d -> b d and y -> b y-a_r. A **comparison graph** has vertices d and a labelled edge F_r at each d for each r; adjoints traverse inverses. This permits counterfactual order comparisons, not a claim that the actual source chronology revisits them. The commutator with the orientation in NV-10 is

$$W_r=(F_r F_{r+1})^{-1}(F_{r+1}F_r)=T_{\delta_r},\qquad
\delta_r=(b-1)b^{-2}(a_{r+1}-a_r)\pmod Q.$$

Multiplication is composition, rightmost first. NV-10 gives gcd(Q,delta_0,...)=q. In CRT, the loops are identity in d and translations in y generating all Z/P. The gauge group depends on the problem: (i) coordinate re-expression of each fibre by a local unitary G_d, replacing U_{e:d->d'} by G_{d'} U_e G_d^{-1}, transforms loops by conjugation; (ii) declaring fresh common translation an operational redundancy means restricting tests to its fixed algebra. The second is an additional choice, not entailed by the first. We prove covariance under chart change and invariance for the declared group. An oriented native CRT marking must be transported too; conjugacy class or trace alone is weaker.

## GI-01 — Complete cyclic section cohomology and sharp defect

**Disclosed.** Let q,m positive, gcd(b,qm)=1; T(d)=bd+w mod q. For lifted x=d+q k, the fine coordinate evolves k -> bk+c(d), c(d)=floor((bd+w)/q) mod m. Chart section k=l+u(d) gives c^u(d)=c(d)+bu(d)-u(Td). More generally consider arbitrary c in (Z/m)^q. For each orbit O=(d_0,...,d_{L-1}) with a fixed marked start, put

$$A_O=\sum_{i=0}^{L-1}b^{L-1-i}c(d_i),\quad G_O=\sum_{i=0}^{L-1}b^i,\quad g_O=\gcd(1-b^L,m).$$

The complete invariant of section-change classes is the tuple (A_O mod g_O)_O in the product of cyclic groups. For a proposed common constant C, the exact minimum across all sections of the number of entries c^u(d) != C is

$$N_C=\#\{O:A_O-G_OC\not\equiv0\pmod {g_O}\}.$$

**Proof.** Telescoping on a cycle changes A by (b^L-1)u(d_0). For two cocycles, solve the recurrence u(d_{i+1})=b u(d_i)+c(d_i)-c'(d_i). Closure is precisely the modular linear equation (1-b^L)u(d_0)=A-A'. Its solvability is equivalent to equality modulo g. Every residue arises by putting it on the last edge, so classification is onto. A disagreeing orbit needs at least one mismatch. Choose u(d_0) solving the equation with A'=G C when possible; otherwise choose arbitrary u(d_0). Propagate the recurrence with c'=C on all but the last edge. This attains the bound. Changing the marked cycle start multiplies its class by a unit (b or its inverse mod g), preserving the zero test. The invariant is of a marked local system, not a preferred numerical origin. QED.

By NV-02 the Choi Schmidt probabilities in a section are carry-value frequencies. Thus the largest achievable modal probability over all these section choices is exactly 1-min_C N_C/q; equivalently the smallest min-entropy is -log(1-min_C N_C/q). This concerns **section-dependent** bipartitions and does not make entropy invariant. It sharpens NV-04 rather than replacing the raw carry by sparse representatives.

## GI-02 — Prime-power tower rigidity is measurable but dilutable

**Disclosed.** For p>5, q=p^a, m=p, let L_1=ord_p(b), v=v_p(b^{L_1}-1). Then for every integer w, every residue C,

$$N_C=\max(0,a-v+1)\frac{(p-1)p^{v-1}}{L_1}.$$

In particular a non-growing lift can be flattened, while every a>=v has a nonzero section obstruction. Yet N_C/p^a tends to zero. Neither value depends on w.

**Proof.** Because b-1 is a unit mod p^{a+1}, translate by its affine fixed point z=-w/(b-1) to multiplication by b at both levels. The base fixed point has a lifted fixed point, so zero flux obstruction. Nonzero points break into shells with valuation a-s, 1<=s<=a. Their orbit length is L_s=L_1 p^{max(0,s-v)}: binomial expansion at each p-th power adds exactly one valuation for odd p, while taking a power prime to p does not change it. The full-lift displacement (b^{L_s}-1)(d-z) has valuation a+max(v-s,0) (independent of the chosen lift to the precision needed). The return map in the fine coordinate has linear coefficient 1 mod p; hence obstruction iff s>=v. Also G=0 mod p since b-1 is invertible. Each obstructed shell has phi(p^s)/L_s=(p-1)p^{v-1}/L_1 cycles. Sum proves formula. QED.

This is a theorem about base-lift monodromy, not authentication of the native source: even a wrong w has the same defect. The p=1093 non-growth control and p=7 growing towers distinguish the regimes. This rules out any fixed entropy floor inferred from nonzero holonomy alone.

## GI-03 — Oriented Wilson comparison determines the fresh forces

**Disclosed, conditional on the certified aperture.** The entire ordered vector (a_r mod Q) is uniquely recoverable from the marked translations delta_r, the old/fresh CRT domain, and the two-hit/zero-old law; no force positions or amplitudes supplied to decoder.

**Proof.** b-1 and b are units. Integrate Delta a_r=b^2(b-1)^(-1) delta_r, obtaining a provisional sequence starting at zero. On each fresh p, actual zero appears t-2>t/2 times, so its unknown additive offset is uniquely determined by the provisional strict majority value. Subtract that value. Old residue zero is known; CRT gives every a_r mod Q. Check the reconstructed deltas to reject incompatible observations. Since v_p(D)=1, multiplying by (D/p)^(-1) obtains [p f_r]_p. Weight by b^{t-1-r}; the two nonzero entries give the chronological nodes and beta_p. QED.

In particular oriented holonomy is stronger than the unlabelled Wilson trace. Nonidentity translations all have trace zero in the regular representation, and conjugating by multiplication by a unit can change residues without changing spectra. With t=4, the two generic residue words [0,0,1,1] and [-1,-1,0,0] have the same successive differences and no unique zero majority; this is a counterexample to the bare sparse-word argument, not a claimed native force-lock at t=4. The decoder does not establish the two-hit law, infer the seed, or recover rational forces on primes outside Q.

If the first-birth certificate also supplies p not dividing the initial raw denominator, the cleared initial residue is zero mod p. Running z_{r+1}=b z_r-a_r mod p from z_0=0 then reconstructs every fresh-primary cleared state; the probe checks all 62 such histories against the raw states. Without this anchor, the family z_r+b^r c, c mod p, remains indistinguishable from forces alone. The birth certificate fixes the finite fresh residue, not the full rational origin.

For chart translations the loop is conjugated by a translation at its base point, hence unchanged in the marked fibre. A general unitary chart changes its matrix and the CRT generator together. The comparison ordering and native additive character label are information, not disposable decoration.

## GI-04 — Exact old-orbit holonomy and parallel observable algebra

**Disclosed.** Let H_P=C^{Z/P}, U_r the fresh permutation on a marked arrow d -> bd. Fix an old orbit O of length L. Root-based holonomy on the fresh fibre is exactly

$$\mathcal H_O=(\mathbb Z/P)\rtimes\langle b^L\rangle.$$

Every parallel observable family (A_d) satisfying A_{bd}=U_r A_d U_r* for all r is parametrized by the commutant of this group at a root. It is commutative, with complex dimension

$$c_L=\sum_{d\mid P}\frac{\varphi(d)}{\operatorname{ord}_d(b^L)},\qquad \operatorname{ord}_1=1.$$

**Proof.** All comparison loops at the root generate translations; any root-return word has net exponent multiple of L, so its slope is a power of b^L. A length-L path of any one label has slope b^L, and the translation subgroup removes its offset. This proves both containments. Choose one root-to-vertex path per d; the extension A_d=U_path A_root U_path* is independent of path exactly when A_root commutes with holonomy. Translation characters form distinct one-dimensional simultaneous eigenspaces indexed by h mod P, hence their commutant is diagonal. Multiplication by b^L permutes h by b^{-L}. Its fixed diagonal values are constants on orbits. A character of additive order d has orbit length ord_d(b^L), and there are phi(d) such characters. QED.

For old orbits of all lengths the parallel algebra is direct sum C^{c_L}, one per orbit. Computation can accumulate phi(d) by lcm of prime orders rather than enumerate any enormous full Hilbert space. Root-choice/covariant charts conjugate the representation, leaving this classification abstractly invariant.

## GI-05 — Marked tests, gauge-fixed tests, and parallel tests are not the same

**Disclosed.** Add all rank-one joint position beacons |d,y><d,y| to the marked permutations on H_q tensor H_P. The generated unital *-algebra is

$$\mathcal A_{mark}=\bigoplus_{O}M_{|O|P}(\mathbb C).$$

Indeed all edges preserve O, and the comparison graph reaches every old vertex and every fresh coordinate within O (GI-04). Beacons cut any path to a matrix unit; adjoints and products give the entire stated block. This is the explicitly marked UA-01 construction, not a beacon granted free by the physical model.

If instead a uniform fresh translation is considered a gauge redundancy, its invariant algebra inside this marked algebra is

$$\mathcal A_{mark}^{T}=\bigoplus_{O,h}M_{|O|}(\mathbb C).$$

At fixed O, diagonalize translations: each character has multiplicity |O|; the commuting operators are exactly the blocks on those multiplicity spaces. In the entire ambient operator algebra the analogous answer is the direct sum over h of M_q. The conditional expectation E(A)=P^{-1} sum_tau T_tau A T_tau* is unital, completely positive, trace preserving and idempotent by unitary averaging. It suppresses unequal-character blocks and maps a single absolute fresh position projector to I_P/P at its old location. Therefore no such invariant test distinguishes absolute fresh positions at fixed old d. This is a precise failure of faithful reduction, not a physical collapse. The stronger edge-parallel requirement further restricts to GI-04. A chart change alone is conjugation, not E.

**Observable debt.** With the Hilbert–Schmidt norm on the finite algebra, E is the orthogonal projection on its fixed algebra. For charge blocks A_{h,h'}, exactly
$$\|A\|_{HS}^2=\|E(A)\|_{HS}^2+\sum_{h\ne h'}\|A_{h,h'}\|_{HS}^2.$$
Indeed all block matrix spaces are pairwise orthogonal. For subgroups H1 contained in H2, their averaging expectations satisfy E2 E1=E1 E2=E2 (count the group products). Thus nested averages have a telescoping orthogonal debt: the squared norms of discarded components add, rather than cancel. The raw operator or its discarded blocks must be retained if recovery is required; an invariant expectation is not injective. This debt concerns a known finite representation, not an upper bound on unknown physical operators.

Optional marked character tests M_{chi_k} at a root shift charge h -> h+k. Together with holonomy, they give blocks indexed by multiplication-by-b^L orbits O' on Z/d, d=gcd(P,k_1,...,k_s), with size |O'|P/d. Proof: translations spectrally generate rank-one charge beacons; shifts generate the single coset h+dZ/P, and dilation joins exactly the indicated cosets; cut paths to matrix units as above. With no k take d=P; with any unit k there is one full matrix block. A nonzero absolute k test is not a fresh-translation-invariant observable. Hence the algebra cannot be enlarged that way while continuing to claim the same gauge restriction.

## GI-06 — Relational CUCC observable algebra: recover noncommutativity without absolute position

**Disclosed, reference-conditional.** Adjoin a marked shared reference fresh deck, with coordinates (x,y) mod P. Under simultaneous gauge translations (x,y)->(x+tau,y+tau), choose the reversible change of coordinates

$$(r,y)=(x-y,y).$$

It transports the common gauge action to identity on r tensor translation on y. Actual oriented loops T_delta on the first deck and paired character tests M_{chi_k} tensor M_{chi_-k} are gauge invariant. For k a unit mod P those marked tests generate exactly B(H_r) tensor I_y, a full P-by-P matrix algebra.

**Proof.** The first-deck translations generate all shifts of r because gcd(P,delta)=1. The paired character becomes multiplication by exp(2 pi i k r/P), with distinct eigenvalues; its spectral projectors isolate each relative position. Shift between projectors gives every matrix unit on r. Both generators act trivially on y so there are no additional operators in this generated algebra. The full fixed algebra in the two-copy ambient space is B(H_r) tensor diagonal charge algebra on y, using the distinct character argument. QED.

All prime factors of P are coprime, so CRT factors the relative Hilbert space into the prime coordinates. Local relative matrix factors for disjoint prime subsets commute, intersections are the common factors (only scalars for disjoint subsets), and inclusion is isotonic. This supplies a finite observable net on **arithmetic scale subsets**, not a net on physically spacelike regions. The common reference and invariant character tests are explicit extra marks; simultaneous gauge does not imply that two actual source histories span all relative states. Full operator algebra here means the presented representation, not a demonstrated ability of the physical observer to prepare every state.

**Same-source cancellation control:** if both factors follow the identical affine map with identical a_r, then r'=br. All Gamma translations cancel from the relative dynamics. If offsets differ, r'=br-(a_r-a'_r); observable dynamics then needs a lawful, physically or arithmetically justified pairing of different marked histories. A reference does not magically authenticate the source, nor does this algebra establish actual paired dynamics. FUCC is the reciprocal of the same marked arrow, not automatically an independent dynamical reference. The user’s CUCC bridge is a precise candidate here: correlated tests preserve phase differences and lose only declared common coordinates. Which reference is preferred and how it is realized remain open.

## GI-07 — Marked loop geometry without an absolute chart

**Disclosed, finite comparison geometry.** On Z/P take the undirected connected weighted multigraph with steps plus/minus delta_r, labels inherited from source comparisons and each labelled undirected conductance 1/2 in the convention giving

$$L_P=\sum_r\tfrac12(I-T_{\delta_r})^*(I-T_{\delta_r}),\quad
\lambda_P(h)=\sum_r(1-\cos(2\pi h\delta_r/P)).$$

A self-loop contributes zero. The composite comparison label is one unit of word length (four primitive edge traversals if counted separately); this is a declared cost, not a measured time. Connectedness follows from their generating property. The eigenvalue formula follows by applying to each character; the only zero mode is uniform. L is positive and translation covariant. In coordinate-free language it is the sum of marked comparison defects; any transported chart conjugates it. The finite Green operator is L_P^+ (inverse on mean-zero space, zero on constants). The resistance metric is

$$R_P(x,y)=\frac1P\sum_{h\ne0}\frac{|1-\exp(2\pi i h(x-y)/P)|^2}{\lambda_P(h)}.$$

**Proof.** Expand the position dipole e_x-e_y in normalized Fourier characters, then invert eigenvalues. Positivity and symmetry are immediate; the triangle inequality follows from the graph maximum principle: for u=L^+(e_x-e_y), u(y) is a minimum (harmonic at other non-source vertices), so
R(x,y)+R(y,z)-R(x,z)=2(u(z)-u(y))>=0. The word metric is shortest labelled path length. Both depend only on relative position, are invariant under common translation, and transform covariantly with the marked position projectors under chart relabeling. GI-06 realizes these quantities relationally. QED.

Do not identify loop components with a causal light cone: edges are comparison orderings, source and adjoint paths, with no externally calibrated velocities. The conductances are a convenient equal-label convention. Reweighting changes geometry; neither Gamma nor gauge covariance uniquely selects the weights as physical dynamics.

## GI-08 — Exact compatible Green operators and nonnegative multiscale debt

**Disclosed.** For any M|P, K=P/M, quotient the *same* labelled steps mod M. Let J:C^{Z/M}->C^{Z/P} send each normalized position vector e_z to the uniform vector on its K-element fibre, J e_z=K^{-1/2} sum_{x mod M=z}e_x. Then

$$L_PJ=JL_M,\qquad L_P^+J=JL_M^+.$$

For fine point dipole v=e_x-e_y, v_perp=(I-JJ*)v,

$$R_P(x,y)=K^{-1}R_M(\bar x,\bar y)+\langle v_{\perp},L_P^+v_{\perp}\rangle.$$

**Proof.** Every step translates fibres to fibres and intertwines J, as does its inverse. Their sum gives L identity. The range of J is reducing since L is self-adjoint; J maps uniform to uniform, so functional calculus at zero and positive spectrum gives the Green identity. J*v=K^{-1/2}(e_bar x-e_bar y); orthogonal splitting of energy gives equality, with nonnegative second term. In particular coarse uniform dipoles have exactly preserved Green energy, whereas ordinary fine point dipoles retain an extra shell contribution. QED.

In Fourier language J covers precisely characters with additive order dividing M. The missing energy can be indexed by each remaining additive order d|P, d not dividing M; every term nonnegative. This is an exact budget of geometric information discarded on passage to the coarse aperture, not an assertion of a known asymptotic debt bound. Nested divisor projection is functorial because uniform isometries compose. Coarse charge expectations similarly compose via finite subgroup averaging. This gives compatible geometries on any nested family sharing the same marks; the selected BBP windows need not themselves form such a cofinal consistent chain. Do not identify distinct windows without a proved intertwiner.

For prime quotients p, quantitative rigorous enclosures without floating point follow from 8||theta||_T^2 <= 1-cos(2 pi theta) <=20||theta||_T^2 (concavity of sin on [0,pi/2], sin u<=u, pi^2<10). For v=x-y and S_h=sum_r||h delta_r/p||_T^2>0,

$$\frac{4}{5p}\sum_{h=1}^{p-1}\frac{\|hv/p\|^2}{S_h}\le R_p(x,y)\le\frac5p\sum_{h=1}^{p-1}\frac{\|hv/p\|^2}{S_h}.$$

The executable enclosure rounds each summand outward to a multiple of 10^{-12} before summation, so the recorded rationals remain rigorous without giant numerators. This finite bound is an enclosure, not a continuum scaling law.

## GI-09 — The missing physical bridge is now an explicit obstruction

**Disclosed negative control; conjectural physical interpretation.** DLG's exact-force lock replaces x_r by x_r+b^{j+r}eta for one rational eta of denominator coprime to all the finite native denominators. It changes selected raw states and winding (lock has all selected floors zero), yet f'_r=f_r identically. All force comparisons at the fixed original rational chart D, their decoded residues, and the ensuing marked loop algebra and geometry are identical. If the enlarged common clearing denominator is used, it differs from D by a factor coprime to Q, and multiplication by that unit transports the original marked geometry isomorphically. Therefore no force-loop observable, even the complete oriented family, can by itself identify the selected Gamma origin/winding. Likewise trace-only observation is less informative, and prime-lift obstruction is independent of w (GI-02).

The complete finite carrier is retained as raw history plus explicit comparison, parallel, reference and coarse views; none of those views alone is declared injective. The source seed, selected floor chronology, complement of Q, higher prime-power levels, omitted even branch bits, and unrecovered analytic limits remain on the ledger. In even radix decks F is noninvertible at fixed dyadic modulus; NV-01's expanding-cover retained branch is an isometry, not a unitary inverse on a fixed quotient. Adelic physical geometry therefore cannot be inferred by applying the odd-deck theorem to all places. The raw source includes information before projection; unknown-unknown carry is represented as unresolved fibres, not presumed reconstructible from any single view.

What would be necessary to advance:

1. **Preferred relative local tests:** construct a shared physically or arithmetically authenticated reference from actual SUCC/FUCC marked histories, and a test-selection rule that is blind to arbitrary chart choices, yet distinguishes the lock and true seed. A source pin is not derivable from force geometry alone. Define local observable assignment and allowed causal compositions before making physical claims.
2. **Chronology-sensitive geometry:** distinguish actual transported marks from synthetic permutations or equal-force wrong seed. Produce a cofinal intertwining family of windows and show compatibility or quantify renormalization defects. The GI-08 theorem alone only covers common labels.
3. **Calibrated geometry/dynamics:** supply an invariant normalization for length and elapsed physical time, a controlled continuum or spectral limit (nondegenerate, finite), dimension/topology, causal or Lorentzian structure and locality. A positive finite Green kernel need not be an inverse wave propagator, a field-theory vacuum two-point function, or an Einstein tensor.
4. **State and stress:** select a physical state/observable algebra, dynamics and constitutive coupling; derive covariant stress and calibrated known limits, not just coherent Choi lifts. No ER=EPR, GR or QFT identification follows.
5. **Selected normality:** show cancellation against actual selected chronology with origin-sensitive tests. The wrong seed falsifies any universal force-only route. No asymptotic bound supplied here.

The finite mathematical result is an explicitly gauge-invariant relational operator system and an exactly refined comparison Green geometry, built from authentic finite arithmetic holonomy and marked tests. The vacuum interpretation is a research hypothesis. This is a pathway opened, not a proof of physical ontology.

## Source and reproducibility

Parent NEXUS VACUI (NV-01–13, same date) and its exact source receipt, AC-06/10 (#1052), HOLONOMIAE ARITHMETICAE (HA common-frame CRT), DUALITATIS GAMMAE (DLG exact force lock), APERTURAE (AP Native) and docs/CUCC.md are the native upstream definitions. The proofs above use elementary finite modular arithmetic, linear algebra and graph harmonicity; no external quantum evidence, chosen zeta zeros or digits supplied as answers. The receipt stores native raw values and every oriented loop, reconstructed state and force residue. The potentially large derived character-order histogram is represented by its exact prime-order inputs, count and SHA-256 of the sorted integer pairs, and can be regenerated losslessly by charge_orbit_count; this is not a discarded source degree of freedom. The probe recomputes the raw history and fresh domain rather than treating an earlier printed summary as data. It decodes without birth positions and compares against the raw rational history and independently computed primary kicks. Reference-algebra and refinement tests enumerate small gold-standard models, separate from the native certificates. See CLAIMS.md, VALIDATION.md and receipt.json.gz.
