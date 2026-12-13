# PRINCIPIA ACTIVATIONIS FOLIORUM — the zero-origin wavefront, finite word realization, and the disconnected-component horizon

2026-12-12. Author correction: do not start from the inverse Collatz tree and assume its coverage. Start from the native SUCC construction that produced 4d+1, arithmetic connections activated from zero, and the coupled FUCC/CUCC realization. Can independently generated finite constructions of all multiples of three be shown to unwrap into literal Collatz computations ending at 1? Or does a surviving disconnected field remain almost indistinguishable at finite horizons?

Steelman: distinguish (i) generation of all integer addresses, (ii) generation of all finite mixed-radix certificates with potentially different integer representatives, and (iii) exact certificate coverage of the original integer address. Prove the first two from the zero-origin square and word algebra; identify the obstruction to the third. Give an explicit height filtration of the literal Collatz graph, a quantitative conditional bad-field amplification, and compare the native Gamma-weighted defect with the unweighted finite-height boundary. No proof of universal Collatz, no inference of a physical energy law or claim of a new lower bound on the first counterexample.

## Source passport

Stacked additive child of FOLIORUM #903 at 333559e827626c8d87b9fb0702b656fd4b4658d6, inheriting LEXICOGRAPHIAE #902 c9373234bcbed980f3d80acade034da0d74b614a, DEBITI #901 9466d1aa70f846a7516a40ed924a78825615f122 and Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. AGENTS.md read previously at main; draft only. No inherited file, core, canonical ledger or archival modification. Read-only antecedents:
- Main research/2026-12-09/principia_activationis/WAVEFRONT.md (a03413fbe30b85c3f15b33eaa9d58eb3e2626f51), ARITHMETIC.md (00f37dd1aa6c8118edd6dae7327f665df5101b8f): genuine S, V_p, Gamma diagonal reference and divisor fan, distinction between source marks and graph. The archived Gamma fan uses positive labels n>=1, not a BBP or Collatz zero seed.
- Main research/2026-11-20/dual_radix_collatz_seam/THEOREMS.md (b28767f7c34b9f694764688ff56bd28909d12bdf), DRCS-03–05: independent radix-repunits, negative 2-adic limit, actual finite suffix peeling. Main research/2026-12-09/principia_machinae/COLLATZ_APERTURE.md (025a50f7abe6fde4cabee9e99b624356e06909ee), MC-01: finite parity word transport. Main research/2026-12-09/principia_cavitatis/COLLATZ.md (69040a85482a1b08bdd0249056ed533043eed029): reference vs selected distribution.
- CONVOLUTIONIS #879 c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe CN-01/03/04: signed binary signal, matched variance rail, 3-adic odometer. FIDELITATIS #890 83b0656b FD-12 and DIAGONALIS #900 observed head a7f6df084af474751c6fb393185e23f84280fa97 (PR metadata): earlier finite-word rescue lifts, height firewall. FO-01/03/04: ternary digit lift, common-future compiler. This packet uses the square rail at zero directly, derives least positive rescue clock with arbitrary ternary mark, its exact worst-case size, and the independent height-component filtration. It does not claim novelty for earlier finite-word existence.
- Accessible earlier conversation material about the activated wavefront and factor/square geometry was recovered, but the exact original 4d+1 utterance was not located. The square-increment interpretation below is a proposed reconstruction, not a verbatim archival quotation.
- Classical Bernstein–Lagarias parity conjugacy, Canadian J. Math. 48 (1996), DOI 10.4153/CJM-1996-060-x; Monks, Proc. AMS 134 (2006), 2861–2872, https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf, proves arbitrary arithmetic progression sufficient. Bařina, published May 2025, DOI 10.1007/s11227-025-07337-0, verified through 2^71; live project https://pcbarina.fit.vutbr.cz/ observed reporting all numbers below 2075*2^60 (~2^71.02). These are cited external results, not reverified here. The general conjecture remains open; no unreviewed claimed proof used. #883/#884 inverse-tree research already contains much stronger flux/gap results; the elementary component amplification below is not a claim to improve their exponent or independently verify their certificates. No academic priority claim.

## AF-01. Native zero-based square emitter, before the Collatz guard (PROVED LOCAL, reconstructed geometry)

Ordinary arithmetic on nonnegative integers starts at 0 with S(n)=n+1 and V_d(n)=dn. The algebra of S and multiplication creates every address, including every 3q. The square increment at the even address 2d is

    (2d+1)^2-(2d)^2=4d+1=G(d), d>=0.

At binary depth t, take B=2^t and all centered signed coordinates D_t(d)=2d-(B-1), d=0,...,B-1. Their normalized sum of squares is

    V_t=(1/B) sum_d D_t(d)^2 = sum_(j=0..t-1)4^j.

Proof: the signed binary digits have independent uniform signs under the DECLARED complete finite enumeration; cross terms vanish. Equivalently d->2d+b gives D_(t+1)=2D_t+(2b-1) and averaging both b=0,1 yields

    V_0=0, V_(t+1)=4V_t+1, V_t=(4^t-1)/3.

No Collatz instruction or inverse-tree membership enters this calculation. The same G is a square increment and a variance recurrence. Only now interpret the literal shortened Collatz T(x)=x/2 if even, (3x+1)/2 if odd, on nonnegative integers. Since 3V_t+1=4^t, for every t>=1 the rail point V_t executes one odd shortened step and 2t-1 even halvings to 1. In the accelerated odd map C, C(V_t)=1. The native zero reference V_0=0 is NOT on the positive trivial cycle; T(0)=0. Likewise 3G(d)+1=4(3d+1) for every d>=0, but C(G(d))=C(d) only makes sense for odd d; e.g. T(2)=1 while C(G(2))=C(9)=7. The general arithmetic identity is not unconditional Collatz-conjugacy for all d.

## AF-02. Fundamental word wavefront and the exact lift to the variance rail (PROVED LOCAL)

Emit binary words using ordinary integer addresses d=0,...,2^m-1 at depth m, independently of Collatz. Write d=sum_(i<m) b_i 2^i, s=sum b_i, and define formal signal

    P_w(z)=sum_(i<m) b_i 2^i z^(sum_(j>i)b_j), P_w(1)=d,
    P=P_w(3), A=2^m, B=3^s.

The literal branch operations are F_b(x)=(3^b x+b)/2, where b in {0,1}. Algebraic composition has numerator Bx+P. Let r_w=(-B^-1 P mod A) in [0,A). Then r_w+Aj, j>=0, is precisely the nonnegative integer cylinder with first m parity bits w; its terminal state is (B r_w+P)/A+Bj. Proof by induction (the next parity selects one of two lifts because B is odd); hence d->r_w is a permutation at each aperture. This is classical finite parity conjugacy, with the native pure-signal polynomial retained. Every binary address is realized, but the free integer j is not determined by the word alone.

Now prescribe an arbitrary finite word w, ternary depth h>=0, and residue c mod 3^h. Independently generated rail V_t has the exact isometry

    v3(V_t-V_u)=v3(t-u), t!=u nonnegative,

by v3(4^d-1)=1+v3(d). Thus t->V_t permutes residues modulo 3^q for every q>=0. Lift the clock digit by digit: V_(t+j*3^q)=V_t+j*3^q mod 3^(q+1) for j=0,1,2, using 4^(3^q)=1+3^(q+1) mod3^(q+2). This is a finite arithmetic algorithm, no Collatz orbit search. For q=0 the modulus is 1.

Choose the unique POSITIVE representative 1<=t<=M=3^(s+h) satisfying

    V_t=A^-1(P+B c) mod M.

Define the finite arithmetic expression

    x_w,c=(A V_t-P)/B.                                  (AF2)

Then x is a positive integer, x=c mod3^h, x=r_w mod A, and it executes exactly the word w before reaching V_t, which executes its known 2t-step certificate to 1. To prove positivity and intermediate legality from the single congruence, unwrap the last symbol backwards: if b=0, x_previous=2y>0 is even; if b=1, the congruence implies 2y=1 mod3 and x_previous=(2y-1)/3>0 is odd. The shorter congruence follows by cancelling the last factor (P_new=3^b P_prev+b*2^(m-1)). Induct; no unknown forward convergence is assumed. Empty word works with x=V_t; q=0 permits t=1. This proof differs from the earlier arbitrary-sibling compiler by starting with the independently emitted square rail at zero and a bare binary word, rather than a given Collatz source or accelerated inverse tree. Earlier rescue existence is explicitly credited.

If b_0=1 and h>=1,c=0, the output is an odd multiple of three. For any fixed prescribed odd binary residue modulo A, the inverse of the finite permutation selects the correct w independently by finite arithmetic. Thus the zero-origin wavefront emits actual finite Collatz certificates in EVERY compatible mixed binary/ternary aperture, including every finite aperture of every odd multiple of three.

The exact integer distinction: let n>0 be a prescribed address, choose w matching its binary cylinder and c=n mod3^h. The constructed certificate has x_w,c=n mod A*3^h. This is NOT equality over Z. Write x_w,c=n+A*3^h k. If A*3^h>n, positivity gives k>=0, and a sufficient exact height gate is x_w,c<A*3^h. If n were nonterminating then k>=1 at every such aperture. In particular a bounded-height family of terminating representatives converging to a fixed n in both places certifies n; arbitrary cofinal residue realizability does not. This is the precise selected-address defect.

AF2 enumerated over every finite word and all positive legal t generates exactly the positive basin of 1: soundness above, completeness for any known terminating trajectory by selecting its prefix to 1=V_1. This is language coverage conditional on termination, not a proof that every natural number is in the basin.

## AF-03. Exact minimal rescue clock and large-horizon alias (PROVED LOCAL)

For fixed word and mark c, all positive rail clocks satisfying AF2 are t=t_min+j M, j>=0. Since V_t strictly increases, the least positive representative computed by digit lift yields the least positive integer in THIS one-variance-rail rescue family (not necessarily the least terminating integer matching the word if arbitrary tails are allowed). No extra positivity threshold is required. In particular

    x_w,c < 2^m 4^(3^(s+h))/3^(s+1).

For fixed w, let t0 in 1..B be the unique positive clock for V_t=A^-1 P mod B. As c ranges over all 3^h residues, the t_min values run exactly over t0+jB, j=0..3^h-1, by the isometry and the bijective affine map c->target mod M. This is a complete residue enumeration, not an assumption about selected histories. The exact real formula

    x_w,c = [A*4^t-(A+3P)]/(3B)

shows that as h grows at fixed w, the largest minimal rescue seed has binary length 2*3^(s+h)+O_w(1). The bits consumed by this particular finite certificate construction can therefore grow exponentially in ternary precision even though each additional ternary digit is obtained by one local lift. The example all-odd shortened words with h=1,c=0 yields exact clocks and seed lengths in the probe: m=4,t=203,403 bits; m=6,t=1823,3641 bits; m=8,t=16403,32800 bits; m=10,t=147623,295239 bits. These are explicit terminating multiples of three, NOT candidates for a least counterexample. Already the 403-bit example exceeds 10^100; the huge scale belongs to the rescue method and its alias, not a new lower bound on where a nonterminating seed could exist.

## AF-04. Literal height-activation wavefront, birth/merge law and persistence (PROVED LOCAL)

Use positive odd vertices O and accelerated C. For integer H>=1, W_H is the finite undirected connectivity graph with vertices odd 1<=x<=H and precisely the edges {x,C(x)} whose endpoints both lie in the aperture. Retain orientation and valuation on each edge; count self-loops and directed cycles in the original functional graph. This is the literal restricted Collatz carrier, not the ambient S/divisor graph of ACTIVATIONIS. It can be emitted in increasing integer height without running unknown orbits to completion: compute each vertex's one-step edge and activate when both endpoints available.

Any component either has exactly one exiting source (vertex x with C(x)>H), or contains exactly one directed cycle and has no exit. Proof: following arrows in a finite graph stops at an exit or a repeated vertex; adjacent vertices with an internal edge have the same terminal exit or cycle; hence every connected component has exactly one. Therefore

    components(W_H)=E(H)+c(H),
    E(H)=# {x=3 mod4 : (2H-1)/3 < x <= H} = H/12+O(1),

where c(H) is the number of actual directed cycles wholly inside H (including 1). For a>=2, C(x)<x for x>1, and for a=1, C(x)=(3x+1)/2, x=3 mod4; these are exactly the exits. This formula is unconditional.

More refined online law, adding odd x>1: at most one incoming edge from an earlier vertex, present iff x=2 mod3, from (2x-1)/3 (valuation 1). All other inverse inputs use a>=2 and exceed x. Outgoing edge is already internal iff x=1 mod4. Hence:
- x=3 or 7 mod12: no earlier incident edge; birth a new component.
- x=5 mod12: two earlier neighbors; either merge two components, or close a genuine directed cycle when they belonged to the same one.
- other odd residues mod12: one earlier neighbor, attach without changing component count.
Proof of cycle closure: the incoming neighbor has exiting arrow to x in the preceding filtration; if the outgoing neighbor lies in its component, that component's unique exit is that incoming neighbor, so the directed path from the outgoing neighbor returns to it and closes through x. The initial x=1 is the root and closes the trivial self-loop.

Give each component its least vertex as an elder label, retain younger component's death when it merges. In the infinite graph each connected component has a finite least vertex; that elder label never dies, while every other label belonging to it eventually merges along a finite connecting path. Thus infinite persistence bars are in bijection with genuine global components. Collatz is exactly the assertion that only the elder born at 1 persists forever. The global component of 1 is its basin: two vertices connected by a finite undirected path of functional edges have intersecting future orbits (the common-future relation is transitive), so each vertex connected to 1 eventually reaches 1.

Let R_H be the component of 1 in W_H. For a given x, the least height H such that x in R_H is exactly max of the accelerated orbit up to its first visit to 1, or infinity if no visit. The forward path stays within H iff the finite graph connects x to 1: the root component has cycle 1 and no exit, by the component theorem. Therefore R_H is an exact finite certificate wavefront, not mere approximate reachability. A deterministic union-find emitter can certify all rooted vertices at activation H without testing their entire orbit beforehand. Define b(H)=least positive odd integer not in R_H, INCLUDING vertices beyond the aperture. R_H increases, so b(H) is nondecreasing; b(H)->infinity iff Collatz, and otherwise b(H) eventually equals the least positive odd counterexample (all smaller odds eventually join).

Even assuming Collatz, E(H)~H/12 so there are linearly many unresolved finite-height components. At least E(H) of the odd vertices are not in R_H, giving root fraction <=5/6+O(1/H) on the synchronized height aperture. A nonvanishing simultaneous boundary is compatible with every fixed vertex eventually joining. Do not exchange moving-height mass with fixed-vertex limit. Actual replay through H=16383 gives 1367 components, 1366 exits, one enclosed cycle and 4927 rooted of 8192 vertices. Finite observations do not establish the number of infinite bars.

Connectivity firewall: the ambient SUCC graph generated by S and multiplication is connected independently of literal Collatz. It does NOT follow that its path translates to a path of C-edges. The same ambient wavefront on the positive integers also supports the accelerated 5x+1 mutation, which has two demonstrably distinct cycles 1->3->1 and 13->33->83->13. This is a countermodel to the inference from ambient address activation alone, not an identification of the two maps. A universal proof needs a 3-specific path-realization or root-basin coverage theorem.

## AF-05. Any surviving component creates a quantitatively large leaf field (PROVED LOCAL conditional on such a component)

In every global odd Collatz component choose a nonperiodic unit y0 (3 does not divide y0). Existence: C of any vertex is a unit; for any unit y, among a=1..6 exactly three exponents have 2^a y=1 mod3, one of them gives a multiple-three child (2^a y-1)/3, and the other two give unit children. At most one of the latter is periodic (if y periodic, the unique previous point on its cycle; otherwise none). Select a nonperiodic one. If starting with a bad seed n, take y=C(n), then y0 < (64/3)y <= (128/3)n. This is an existential choice with a stated bound, not a decision procedure for nonperiodicity.

From a nonperiodic unit y use the two unit children with exponents in 1..6. They lie in the same component, are nonperiodic, and are distinct. Iterating gives a full binary tree whose vertices are distinct even across depths: C^d of a depth-d vertex is y0, so equality at two depths would make y0 periodic. The smaller and larger child are respectively <=r0*y and <=r1*y, r0=16/3,r1=64/3. (Worst even parity pair is a=4,6; odd parity no larger.) All three-step unit-group facts here follow from ord_9(2)=6.

For each such unit vertex y there is a unique a in 1..18 with 2^a y=16 mod27 (ord_27(2)=18; by the same elementary LTE). Form v=(2^a y-1)/3, then z=(2v-1)/3. v is odd, v=5 mod9, so z is positive, z=3 mod12, and C^2(z)=y. Distinct y give distinct z. Moreover z < c0*y, c0=2^19/9. Thus the tree embeds into the single sufficient leaf lane 12j+3 by literal two-step certificates of common future. No Collatz termination premise.

Let sigma>0 be the unique solution r0^-sigma+r1^-sigma=1 (approximately 0.30). For any H>=1, stop each abstract binary path at the first product of its r_i exceeding H. This is a finite complete cutset, because r_i>1. Assign branch probabilities r_i^-sigma, so path weight is product^-sigma and cutset weights sum to one. Each stopped product is >H and <=r1*H, so each weight <=H^-sigma, and there are at least H^sigma distinct vertices. Their corresponding z are <=c0*r1*H*y0. Consequently for X>=c0*r1*y0,

    # {z<=X: z=3 mod12, z belongs to the component of y0}
         >= (X/(c0*r1*y0))^sigma.

In particular a single nonterminating integer would imply a disconnected field with polynomially many nonterminating leaves in this one arithmetic lane, not an isolated defect. The finite mixed-aperture compiler FO-04 also implies every such component meets each compatible mixed binary/ternary cylinder infinitely often; AF-02 proves the root basin does so independently from zero. Neither fact proves positive asymptotic density or forces a contradiction with known almost-all results. The elementary exponent is not an improvement to #884 inverse-tree estimates; the point is the explicit single-lane injection and component witness.

## AF-06. Native Gamma visibility and two inequivalent horizon defects (PROVED LOCAL)

ACTIVATIONIS supplies the reference weight w_x=(x!)^-2. Restrict to positive odd addresses and normalize Z=sum_odd w_x. On the paired reference ket Omega=sum_odd sqrt(w_x/Z)|x,x>, let P_H be diagonal projection onto R_H on one wing. Define

    D_H=||(I-P_H)Omega||²=sum_(x not in R_H) w_x/Z.

This includes as-yet unactivated addresses, ensuring monotonicity. D_H decreases to D_inf equal to the Gamma mass of all nonterminating odds, by dominated convergence. If b is their least member, the successive odd-weight ratio is at most rho_b=[(b+1)(b+2)]^-2, hence

    w_b/Z <= D_inf <= w_b/[Z(1-rho_b)].

If no nonterminator exists then D_inf=0. Comparing the original pure reference to the normalized rooted projection yields trace distance sqrt(D_H) (overlap sqrt(1-D_H)). This is a metric on the declared states, not a physical measurement. At a large least bad seed, Gamma-normalized unresolved mass is essentially (b!)^-2/Z. This is an exact potential masking mechanism: no finite precision lower bound excludes the unresolved mass without independent height/coverage control. Conversely a proved limit exactly zero would certify every odd address, because each has strictly positive weight.

In contrast, unweighted synchronized unresolved mass is at least E(H)~H/12 by AF-04, even if the conjecture holds. The fixed-address completion defect and the moving-boundary defect measure different things. No proof that a defect grows slowly or that a counterexample must be a googol away follows from Gamma attenuation or alias growth. The externally published/ongoing verification threshold cited in provenance is the finite lower bound we can actually support; it does not assert existence.

For a literal graph Dirichlet form E(f)=sum_odd w_x |f(x)-f(Cx)|² on L²(w) (domain finite energy), its zero set consists exactly of functions constant on global components. With f(1)=0 it has a nonzero zero-energy vector iff a nonroot component exists: its indicator has finite positive norm because weights summable. This is a native Hilbert-space way to express the obstruction. An ambient positive graph Laplacian including S edges cannot certify uniqueness of this different null sector. No gap or coercive estimate established.

## Claim ledger and frontier

AF-01–06 PROVED LOCAL with stated domains and classical dependencies; AF-01 square geometry is a reconstruction, not recovered author wording. AF-R1 (ambient wavefront connected implies restricted Collatz connected) REFUTED as generic inference by explicit 5x+1 cycles. AF-R2 (all finite residue certificates imply exact source coverage) fails as an inference: the compiler returns an alias, and exact height condition not established; no counterexample to Collatz asserted. AF-R3 (synchronized finite components should vanish in a true conjecture) REFUTED by E(H) lower bound. AF-C1 exact source-height control / only root infinite persistence bar OPEN. AF-C2 physical identification UNVERIFIED.

Next verdict-changing probe: construct a genuine zero-origin-to-literal-word lifting of the successor on EXACT leaf addresses 12j+3, not simply an alias or a common-future rewrite to another seed. Equivalently show that the height filtration eventually kills every finite elder label other than 1, or prove a source-specific height estimate that makes the constructive mixed-aperture representative equal the target (or creates a new exact terminating representation for it). Such a result would be a universal theorem, not merely finite density. Preserve raw addresses, emitted words, ternary clock, exact terminal rail and heights. TLICA: finite contacts/decoders exact, actual source-map adequacy distinct from residue discrimination and Gamma visibility; no single truth score.

Validation: standalone probe.js, exact independent implementation and receipts in VALIDATION.md. Full native checkout DNS blocked, AGENTS.md required repository-wide tests, provenance, observer/ordinal, Lean and hosted CI not verified. No manual workflow dispatch, no merge.
