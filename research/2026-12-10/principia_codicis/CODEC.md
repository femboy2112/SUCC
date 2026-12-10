# CD-01–05 — Lawful observation encoding, compilation and decoding

## CD-01. Observer-relative state is not the hidden state (DISCLOSED, elementary finite/set proof)

At each clock n let X_n be declared candidate histories/states with source marks, action menu and experiments E_n:X_n→Y_E. Define x~_n y iff E(x)=E(y) for every E in E_n (include available actions, goal/cost ports when policy preservation is claimed). The evaluation signature Enc_n(x)=(E(x)) is a complete invariant; quotient Q_n=X_n/~_n. Every decoder for the whole bank factors through this quotient if it is constant on equivalence classes, and every exact sufficient encoding must separate different classes. Minimality here counts distinguishable states, not symbolic description length, linear dimension, tensor contraction work, or native reachable states.

A typed transition f:X_n→X_m descends to Q_n→Q_m iff x~_n y implies f(x)~_m f(y); sufficient is precomposition closure E_m∘f in E_n (or determined by the signature). Proof: well-definedness exactly this condition. For adaptive experiment/action transitions include branch labels and readiness; do not conflate states with the same present readout but different allowed futures. A future-aware codec must either keep a closed bank of pullbacks or explicitly revise the quotient as observations are added. If E is a function of a retained signature, Dec_E([x])=E(x) is unique. The identities are Dec_E Enc=E, and Enc followed by a representative choice is generally NOT identity on X. For two nested banks the fine quotient maps canonically onto coarse; a section is a choice, not recovered history. Coarsening commutes with transition only under the relevant closure. Exact Gamma mirror of a marked diagram transports its ports and inverse cap (DG-03, CO-02); equality under reversal of a query does not justify erasing a mark or using bare transpose/adjoint interchangeably.

The actual observer does not initially know Enc(x). Given lawful record r of outcomes, let K(r)={x consistent with r and source passport}. A decoder for E is certified only if E is constant on K(r); empty K indicates inconsistent record/model, not certainty. Under deterministic known f and new evidence y, replace K by f(K)∩E^-1(y), not by a guessed state. Unknown source moves require additional branches/probe access. The encoding quotient describes *required* sufficient state; evidence assimilation determines whether the observer has obtained it. The two must remain separate.

## CD-02. A real executable sublanguage of SuccGraph (DISCLOSED, finite algebra)

For cyclic register X_i=Z/M_iZ, a typed arrow f_i(x)=[a_i x+b_i]_{M_{i+1}} is well-defined iff M_{i+1}|a_i M_i. Character port h at target is chi_h(y)=exp(2pi i h y/M_{i+1}). Pullback is exact:

    chi_h(f_i(x)) = e(h b_i/M_{i+1}) chi_{a_i M_i h/M_{i+1}}(x).

The coefficient is an integer by the arrow condition; constant phase is a rational turn, not a floating amplitude. With insertions h_i at every vertex, the ordered diagram amplitude is product_i chi_{h_i}(x_i) on its deterministic constraint path. Starting at terminal charge k_N=h_N and phase theta=0, recursively add h_i to the transported next charge,

    theta += k_{i+1} b_i/M_{i+1}  (mod 1)
    k_i = [h_i + a_i M_i k_{i+1}/M_{i+1}]_{M_i}.

Thus the entire finite-character diagram is compiled to (M_0,k_0,theta) with source clock, reader, passport, reference, orientation and end clock retained. Changing k by M is harmless because b integral, but changing source order, seed, clock or phase reference need not be. Direct evaluation equals e(theta+k_0 x/M_0). Proof: repeated character pullback/distributivity, i.e. the actual DG-02 diagram contraction. It is not a free evaluation of future forcing: the arrows must be supplied/constructed within the talisman's charged computation and verified source domain. Exact symbolic turn is a representation of a complex phase with a declared reference, not a measured phase or free physical readout.

For original BBP U_n=16U_(n-1)+r(n) and conductor D_n=lcm(den r(1),...,den r(n)), let m_n=D_n/D_(n-1), j_n=D_n r(n), x_n=[D_n U_n]_{D_n}. Arrow has a=16m_n, b=j_n, so pulled charge is [16h]_{D_(n-1)} and constant j_n h/D_n. The source compiler works on actual conductor birth maps, not a fixed approximating modulus. On integer insertions the unwrapped recurrence produces the same rational phase. A known finite source program supplies future arrows at a computational cost; it does not supply an asymptotic theorem. Source authenticity includes literal U0=0 and exact unwrapped tape; an integer seed shift aliases all residue phases (Operation Feynman). A string passport in the executable rejects interface mismatch, not a cryptographic proof of provenance. Source values in the replay were generated explicitly from the literal four-pole recurrence.

## CD-03. Exact minimal charge register and online decoder (DISCLOSED; finite cyclic groups)

For a bank of compiled character diagrams on the same X=Z/MZ (known constant phases), let g=gcd(M,k_1,...,k_j), empty bank g=M. Equality of every port for x,y is equivalent to M|(x-y)k_i for all i, hence M/g|(x-y) by Bezout. Therefore the exact observational quotient for ALL individual ports is

    x mod L, L=M/g,
    minimal number of states L, minimal worst-case binary code length ceil(log2 L) for fixed-length exact encoding.

The lower bound is on the full declared comparison register X, not on the single selected source point or the complexity of computing its description. This is a finite-group version of a future-observation equivalence; it is not the Hankel/singular-value spectrum of CO/SS. For a single compiled diagram only its net transported charge matters. For multiple outputs gcd of their pulled charges captures the entire bank, with constants and semantic marks still retained.

Maintain a current evidence coset K={a+Lj mod M : 0<=j<g}, L|M, g=M/L, 0<=a<L. Initially no evidence gives L=1. Exact character observation kx=y mod M (subtract declared phase offset first) imposes

    k L j = y-ka mod M.

Consistency requires L|(y-ka) and gcd(g,k)|(y-ka)/L (use canonical residue). Set d=gcd(g,k), s=g/d. Solve j0=(k/d)^(-1)((y-ka)/(Ld)) mod s (trivial if s=1); new K encoded by L'=Ls=M/d, a'=[a+Lj0]_{L'}. Thus assimilation is closed in cosets and independent observations intersect exactly, not by informal confidence. Query k decodable iff g|k. In that case decode [ka]_M. Otherwise the possible phase values form a rotated group of m=g/gcd(g,k)>1 distinct mth roots of unity. No estimator z in C can have worst-case absolute complex error <1: uniform average over these roots of |z-root|² is 1+|z|², since their sum is zero; center 0 attains maximum 1. This is an ambiguity lower bound over the declared coset, not an empirical probability law. No uniform actual seed is assumed. If the source passport/evidence already fixes x, g=1 and all ports decode.

Transport a coset through well-defined x→Ax+b mod M' exactly: image is a'+L' Z/M'Z where L'=gcd(M', A L), a'=[A a+b]_{L'}. Proof by generated subgroup; well-definedness ensures all residue representatives allowed, including wrap. New ambiguity M'/L'. Growing odd BBP conductors with A=16m,M'=mM give L'=mL (odd M) and ambiguity g unchanged: a known birth arrow supplies no extra unknown input, though it expands representation and needs authenticated forcing. Conversely pure radix multiplication on a fixed even modulus or restriction of a mixed register can eliminate a kernel. Causal update uses only admitted evidence and known map.

Precision firewall: if a current phase has only error <=delta in turns, a future character at lag d has absolute complex error <=min(2,2pi |h|16^d delta) plus independently paid source/model errors. For an echo use |h(16^d-1)|. Exact residue decoding assumes exact exponent observations; a fixed finite-precision sensor cannot silently supply arbitrary many exact bits or a full character root label.

## CD-04. Coherent polynomial diagrams: cancel before counting (DISCLOSED; finite Fourier independence)

A finite sum-of-paths diagram may evaluate to f(x)=sum_{k mod M} c_k chi_k(x), with c_k complex coefficients (including path-dependent constant phases). Collect equal k by actual scalar addition, remove coefficients exactly zero. Orthogonality of characters shows f(x+a)=f(x) for all x iff chi_k(a)=1 for every nonzero c_k. For a family f_j, their common translation stabilizer is exactly the subgroup generated by L=M/g where g=gcd(M,union of nonzero Fourier supports). It gives the minimal translation-equivariant quotient (cosets of a subgroup). If the allowed experiments contain all translations of each f_j, equality for every translated readout holds iff x-y belongs to this stabilizer, by setting x+t arbitrary; thus it is the full minimal observational quotient. Without translation closure, a noncoset observational quotient may be coarser (cosine at x and -x). Including each individual path monomial is a sufficient bank but can overpay complexity: chi_k - chi_k=0 has no remaining charge. Exact cancellation requires equality of coefficients in the declared scalar field, not treating floating near-zero as zero or counting diagrams separately. Cyclotomic coefficients require a genuine algebraic implementation; the prototype tests integer/exact finite-field analogues, not a general complex canonicalizer. This is a precise route from diagrammatic simplification to task-relative information, not universal circuit minimization.

## CD-05. The talisman can optimize exact probe acquisition (DISCLOSED, scoped Bellman)

In the declared static cyclic comparison model, exact query menu k_i with fixed nonnegative costs c_i, every query always available, no time-dependent costs/interventions, all target ports known, let g=M/L be current ambiguity and g_* = gcd(M,target charges). Goal iff g divides g_*. Query reduces g to gcd(g,k_i), independent of actual outcome for any consistent coset. Define

    V(g)=0 if g|g_*,
    V(g)=min_{i:gcd(g,k_i)<g} [c_i+V(gcd(g,k_i))] otherwise,

minimum of empty set +infinity. Every nontrivial step strictly decreases a positive divisor, so finite DP; no improvement from no-change queries. This is SS-02's continuation field on a concrete codec state lattice, with goal checked by exact divisibility. The shortest query plan is independent of unknown outcomes: any successful adaptive branch's query sequence alone reaches the same ambiguity divisor from initial g and is admissible for every x, with the same cost. Hence adaptivity cannot beat the optimal fixed sequence in this restricted model, even for best-case or expected successful cost; outcome-dependent availability, dynamic state, noisy experiments or nonlinear goals break the argument. Do not infer adaptivity is generally useless. Actual residue a still changes with outcomes and controls decoded values. Query cost excludes compilation overhead unless explicitly charged; exact phase response itself must be obtained from a sensor or authenticated computation. This is optimal acquisition of a specified finite sufficient signature, not a shortest arbitrary mathematical proof oracle.
