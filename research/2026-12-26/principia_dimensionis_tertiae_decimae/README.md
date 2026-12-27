# PRINCIPIA DIMENSIONIS TERTIAE DECIMAE
## The thirteen-channel marked loop, complementary unfolding, Virasoro cocycle and protected arithmetic vacuum

2026-12-26. **Research-only.** Direct additive child of CA #1123 at d51c8f513f4f6af1f0089200123dc7ab972b5f82 (hence FR and GT). Read-only sister GF #1122 at 60868c626782de89023a93e02cce9f6e084178a8: chronological CAR, signed deck and protected formal debt vacuum. No sister merge, no archival/core changes, no physical identification. Author's conjecture: 13 corresponds to a closed loop; 26 corresponds to the fully unwrapped, endpoint-to-endpoint object. We reconstruct the strongest specific version: an orientation-sensitive fold/unfold, and a paired chiral oscillator extension of the actual CUCC mark, with its explicit gauge anomaly. The constructions must not confuse a change of spatial domain, a representation rank, a winding count, and physical spacetime dimension.

Native source: docs/CUCC.md, the marked forward/adjoint relations in GANDALF, the circle operator/trace in UC-04, FR's exact signed Fibonacci debt, GT's faithful ordered word/ramified clocks, and CA's phase pair/CRT/actual Gamma/Talisman. CA left the Virasoro and ghost/physical intertwiner as OPEN. Here we construct actual algebraic Virasoro operators on a **declared Fock extension** of the pinned carrier. We do not pretend a single deterministic SUCC report and its reciprocal become two statistically independent physical fields.

## DT-01 — A signed loop has a protected thirteen-unit primitive rank

Let w be a nonempty positive valuation word, n its length, V=sum a_i, M=(V,n,C) the GT mark, P=2^V, H=3^n. CA's integer phase pair and FR/GF debt are

    L=3V+2n, L1=5V+3n, E=55n-34V.
    E=377L-233L1; E+L1=29(2n-V).

No phase reduction or scalar carry recurrence is taken. CA's positive source report uses canonical addresses U,W and q>=0. Extend that same exact inverse to all q in Z, retaining the signed payload. For q=0 the canonical replay is x_i(0), with positive endpoint x_0(0)=2U+1 in (0,2P), x_n(0)=2W+1 in (0,2H). In any prefix let P_i=2^(prefix valuation sum), H_i=3^i. Every substituted signed source has

    x_i(q)=x_i(0)+2H_i(P/P_i)q.

Inductively the new 3x_i+1 differs by 6H_i(P/P_i)q, divisible by 2^(a_i+1); hence its exact v2 is unchanged. This proves the entire signed word is realized, not merely the endpoint. The signed odd map preserves sign, and q<0 gives negative source. The inverse first reconstructs the canonical q=0 word via actual CA reports/CRT/decoder, then recovers both signed addresses and literally replays through the independent signed integer implementation. The extension is compatible with GF-01; no sister implementation is imported.

An integer loop w at x is equivalent to (P-H) dividing C and x=C/(P-H), because P-H is nonzero and odd, C odd, and the unique odd source congruence then gives true replay. The code verifies the full word. For any such actual signed loop,

    2^V = product_i (3+1/x_i).

Proof: multiply 2^a_i x_(i+1)=3x_i+1 and use the periodic cancellation of the signed nonzero x_i. Every factor is positive and at most 4; equality iff x_i=1. Consequently V<=2n, with equality iff every state is 1, w=(2)^n. For negative sign every factor is below 3, so no equality there. The following is therefore an exact, all-period theorem (not a finite cycle-exclusion conjecture):

    V=2n  iff E+L1=0 iff L1/n=13 iff -E/n=13 iff the actual loop is (2)^n.
    L1/n<=13 and -E/n<=13 on every actual signed integer loop.

In particular L1 and -E attain the **same protected extremal value 13 on the unique primitive root return**, independently of any oscillator counting. GF-06 additionally proves nonroot signed periodic E>0 and protected formal coefficient at degree -13n, much stronger than just this extremal inequality; that sister proof is a separate attributed result and is not a claim of analytic zeta continuation.

The primitive based root loop has (L,L1,E)=(8,13,-13) and M=(2,1,1). Its k-fold forward traversal retains the complete carry

    P=4^k, H=3^k, C=4^k-3^k, L=8k, L1=13k, E=-13k.

The auxiliary based-loop cover has points k in Z over the base x=1, with one winding step k->k+1. Extend the mark using rational powers for negative k (inverse groupoid arrows, NOT negative integer Collatz time). Then chronological composition is exact for every k,ell in Z:

    C_(k+ell)=3^ell C_k+4^k C_ell.

The deck, orientation and all affine data survive. One primitive root return gives the carrier charge 13; two return traversals give 26. This is an honest arithmetic loop and its winding lift, not a proof that cutting one circle doubles the physical dimension. In particular k=2 is two traversals, not one traversal described in a different chart.

**Hostile:** w=(1,3) and root-repeat (2,2) both have V=4,n=2,L1=26,E=-26. The first has C=5 and no integer loop (P-H=7); the root has C=7 and x=1. Rank equality without actual closure cannot establish loop rigidity. Equal full lift + rank aliases (8,16)/(16,8) remain distinct on the full signed deck.

## DT-02 — Literal loop folding: two oriented branches, not two independent loops

Take f in H^2(R/Z; R^p) (periodic value and derivative), with the native Hhat=-1/2 d²/dx². Fold at 0 and 1/2, onto I=[0,1/2], via

    e(t)=f(t)+f(1-t), o(t)=f(t)-f(1-t).

The inverse reconstructs both oriented branches: f(t)=(e+o)/2, f(1-t)=(e-o)/2. The transported real L² metric is half the sum of the e and o metrics (or normalize both by sqrt2), since |e|²+|o|²=2(|f(t)|²+|f(1-t)|²). The boundary conditions are e'(0)=e'(1/2)=0, o(0)=o(1/2)=0, by periodicity and reflection. Conversely these conditions give a well-defined H² periodic reconstruction, including the derivative seam. The reflection commutes with the second derivative, so Hhat becomes Neumann direct-sum Dirichlet Hamiltonians on half-interval components. Mean-zero restriction removes the Neumann constant.

Consequently one p-component real circle configuration field is equivalent to 2p real fields on a half interval WITH complementary boundary conditions and transported metric. It is not equivalent to 2p unrestricted periodic fields on the entire circle. For p=13 this gives a literal 13-loop/26-half-interval-branch interpretation of the author's intuition. Each positive frequency h has one even and one odd component per loop. It has not doubled the Hilbert space; it decomposes the two Fourier orientations. Cutting once at a point instead gives one interval with boundary identification, not a rank doubling. We distinguish this geometric fold from the independent chiral oscillator pairing below. No spacetime signature or number of time directions follows.

## DT-03 — Exact matter Virasoro generated by the SUCC circle frequencies

CA-07 recovers the native normalized positive frequencies h>=1 from Nhat=sqrt(Hhat)/(sqrt2*pi). Construct the algebraic symmetric Fock module, finite polynomials in x_(i,h) for d positive real oscillator colors i. Zero momentum sector a_0^i=0. Let

    a_(-h)^i=x_(i,h) multiplication,   a_h^i=h partial_(i,h), h>0.
    [a_m^i,a_n^j]=m delta_ij delta_(m+n,0).
    L_m^mat=(1/2) sum_i sum_{h in Z} :a_(m-h)^i a_h^i:.

Normal order puts negative modes on the left. Every action on a finite polynomial is a finite sum: two creation indices lie in m<h<0, while an annihilator must encounter an occupied input mode. The exact executable uses rational unnormalized occupation monomials; squared norm of a monomial with occupations k_(i,h) is product h^k k!, hence adjoint a_h*=a_-h and L_m*=L_-m. No high-mode truncation or floating commutator is used. One independent implementation splits positive/negative modes; another directly evaluates the normal-ordered sum.

From the oscillator commutator [L_m,a_n^i]=-n a_(m+n)^i. Jacobi shows R_mn=[L_m,L_n]-(m-n)L_(m+n) commutes with all oscillators. It therefore acts as a scalar on the irreducible cyclic algebraic Fock space (an operator commuting with annihilation sends vacuum to vacuum, then commutation with creation determines the whole space). L0 is grade, so R_mn=0 unless m+n=0. For m>=1 L_m kills the vacuum, and

    L_-m |0>=(1/2) sum_i sum_{h=1}^{m-1} a_-h^i a_-(m-h)^i |0>.
    ||L_-m |0>||²=(d/2) sum_{h=1}^{m-1} h(m-h)=d(m³-m)/12.

Thus on the whole algebraic domain

    [L_m,L_n]=(m-n)L_(m+n)+(d/12)(m³-m)delta_(m+n,0) I.

This is the actual classical free-boson Virasoro construction on the inherited spectrum. The new implementation and compatibility theorem below are not a discovery of free-boson CFT. Central charge is d, not the number of data reports.

### Complementary paired algebra (one chiral module)

For p independent canonical pairs of real oscillator colors (d=2p), use polar coordinates a_n^+=(a_n^1+i a_n^2)/sqrt2, a_n^-=(a_n^1-i a_n^2)/sqrt2 in every pair. Only cross commutators survive, [a_m^+,a_n^-]=m delta; the adjoint is (a_h^+)*=a_-h^-. The polar Fock creation coordinates are independent; the corresponding annihilator differentiates the opposite color. The normal-ordered stress tensor is the sum of cross pair terms. The positive-frequency module has c_mat=2p. Its mode-(2,-2) vacuum cocycle is p, equivalently ||L_-2|0>||²=p. Real and polar implementations recover the same c, by explicit algebra. The paired matter central charge 2 is paid by two canonical oscillator colors, not awarded merely for having two reciprocal arithmetic reports.

## DT-04 — A genuine bc ghost extension, and exactly thirteen paired colors per gauge system

GF-01 provides a finite oriented cut CAR, with a documented compression defect in GF-03. That is motivation, not automatic identification with CFT ghosts. We attach an independent algebraic bc module with the classical infinitude of Fourier modes and reparametrization weights lambda,1-lambda. For integer lambda>=1 declare

    {b_m,c_n}=delta_(m+n,0), {b_m,b_n}={c_m,c_n}=0.
    b_j annihilates vacuum for j>=1-lambda;
    c_j annihilates vacuum for j>=lambda.

All other b,c modes are creation modes, giving an exterior algebra with the declared increasing label order. Each annihilator removes its uniquely paired opposite creation label, with the exterior sign. This gives exact CAR. It is a separate formal ghost module, not a positive physical inner product or the selected arithmetic cycle cube. In particular GF's projection of cut CAR onto selected cycles does not yield uncompressed ghost modes.

Use the plane SL2-invariant normal-ordering convention

    L_m^gh=sum_{n in Z} ((lambda-1)m-n) :b_(m+n)c_(-n):.

If b is an annihilator and c a creator, move c left with a minus sign. All operators are locally finite (both creation requires 1-lambda<=n<=-lambda-m; other terms require an occupied dual). The ghost commutators are

    [L_m,b_n]=((lambda-1)m-n)b_(m+n),
    [L_m,c_n]=(-lambda*m-n)c_(m+n).

As with the matter module, Jacobi shows the Virasoro residual commutes with the entire irreducible CAR, hence is scalar and has grade zero. For m>=1 the vacuum is killed by L_m. The scalar central part of L_m L_-m on vacuum is the finite, exact sum

    sum_{n=1-lambda}^{m-lambda}
       (-(lambda-1)m-n)(lambda*m-n)
      = -(6lambda²-6lambda+1)(m³-m)/6.

The product accounts for the actual normal ordering and both Grassmann contractions; direct summation of n,n² gives the equality. This establishes c_gh=-2(6lambda²-6lambda+1). The test uses the independent scalar sum and the signed exterior operator implementation for multiple weights. With standard worldsheet reparametrization ghosts b a quadratic differential, c a vector field (weights 2,-1), lambda=2 and c_gh=-26. Reparametrization weights are a declared geometric comparison, not derived from a native Collatz action.

On a tensor product of one chiral p-pair matter module and one such ghost module, both Virasoro summands are even, commute across factors, and

    c_tot=2p-26.
    c_tot=0 iff p=13.

In the exact model, this is a unique positive integer rank. The mode-(2,-2) vacuum cocycles at that rank are +13 and -13. The compiled operators realize the center-free Witt algebra on the common algebraic domain. This is NOT a BRST construction/cohomology calculation, a no-ghost positivity theorem, an intercept calculation, or derivation of the actual worldsheet dynamics. Nor do we have a native choice of independent canonical fields directly dictated by SUCC data. We have a controlled Virasoro extension and a precise conditional rank-selection theorem. If one changes the ghost system, adds an internal CFT, changes weights, or counts two opposite chiralities rather than one chiral matter sector, different conditions result.

The paired oscillator determinant has eta^(-2p) and vacuum -p/12 (CA-07), with scalar chiral eta character neutral for p multiple of 12 on all native words. For p=13 this condition is *not* satisfied by matter alone. Removing one pair as in standard light-cone counting produces 12 pairs and vacuum -1, but the removal is not proved by this packet's arithmetic model. No scalar modular multiplier alone cancels the full anomaly or determines physical dimension.

## DT-05 — A word-graded anomaly/debt coupling with a rigorous closure discriminator

The arithmetic and oscillator results so far are separate. Here is an explicit, testable coupling choice that does not put 13 into the word rule: **give each valuation letter a a chiral matter sector with p(a)=5a+3 pairs (its shifted eta longitude from CA), and one bc(2,-1) ghost module per turn.** Retain the original word and full mark as the sector tag. Tensor the sectors under chronological word concatenation, with the actual native carry law governing their tags. The resulting chiral diagonal sum acts on L1 pairs and n ghost modules. The explicit Event tag stores the word, signed q, rank, carry, both longitudes, debt and the entire signed state tape. Before any marked Virasoro action, canonical replay verifies the tag; outputs retain it unchanged. A mutation replacing the carry by the other equal-lift/rank alias is rejected. Its central charge is additive, hence exactly

    c(w)=2 L1-26n=10(V-2n)
        =-10/29 (E+L1).

This is the main anomaly/debt identity. It uses the native unimodular chart and explicit oscillator assignment, not a fitted coefficient or an unsupported physical dimension. A single native root loop produces L1=13 independent paired oscillator channels and one ghost system, c(w)=0. For k repeated root turns this additive representation has k such modules, not k times the number of physical dimensions of an original loop. Exact arithmetic loop rigidity DT-01 now implies:

    Among actual signed integer periodic words, c(w)=0 iff w is a root repeat.
    c(w)<0 for every other actual signed integer periodic word.

The protected primitive charge matches the normal-ordering matter/ghost half central charges: at the root L1/n=-E/n=13=c_mat/2=-c_gh/2 in this specified module. This is an exact compatibility and rigidity theorem **conditional on the explicit sector assignment**. It does not impose ghost selection as a new physical law on the original integer map. A nonroot cycle would have nonzero assigned central charge, which cannot merely be declared impossible in arithmetic. Finite nonperiodic words can also have c(w)=0: (1,3) is the canonical hostile carry example. Additional compensating matter or ghosts could change the result. No proof of Collatz is claimed.

An alternative compatibility probe, not needed for this theorem: if the integer valuation a is additionally assigned to ghost weight lambda=a, the half ghost charge is 6a²-6a+1; equating it to the native shifted longitude 5a+3 yields (a-2)(6a+1)=0. The unique positive integer solution is a=2. This is a conditional polynomial identity, not an independent derivation of conformal weight from valuation.

CA's faithful substitution sigma acts on ranks (V,n)->(V+n,V). Hence c(sigma(w))=10(n-V), and substitution-index central charges obey the Fibonacci recurrence. A central-charge-preserving nonzero Virasoro intertwiner at fixed index cannot generally implement sigma: if T L_m(w)=L_m(sigma(w)) T for all m, apply the commutator at m=2,n=-2 and subtract 4L0; (c(w)-c(sigma(w)))T=0. For root w=(2) we obtain c(w)=0 and c(sigma(w))=-10. This rigorously excludes the naive intertwiner. An expanded functor might compensate missing sectors but must account for the central discrepancy and actual new cylinder. A finite-dimensional exact realization of nonzero central charge also cannot exist: trace the m=1 commutator to force tr L0=0, then m=2 to force c dim=0. Finite cut-cube or finite oscillator compression has boundary terms; finite code checks locally finite actions, not a global finite-dimensional representation.

## DT-06 — Orientation-reversing seam: a literal closed-string-shaped loop constraint

Geometric fold and the single chiral paired model are not the same operation. For two independent chiral matter modules with charges c_L,c_R, let

    A_m=L_m+Lbar_m,     B_m=L_m-Lbar_-m.

By commuting the two factors, A has central charge c_L+c_R; the reversed-index boundary combination satisfies

    [B_m,B_n]=(m-n)B_(m+n)+(c_L-c_R)/12*(m³-m)*delta_(m+n,0).

This is an exact orientation-sensitive gluing algebra (the classical Virasoro boundary condition). In particular two equal rank-13 modules have c_L=c_R=13, sum charge 26 and gluing charge 0. The latter is **not the physical chiral anomaly-cancellation condition**, which is evaluated in each chirality with its own ghost/constraint content. Opposite orientations can cancel a seam central term at any equal rank. We must not use this as a second independent proof selecting 13.

For equal real matter modules take the orthogonal unnormalized monomial basis |a> with squared norms N_a and the formal coevaluation

    |I>=sum_a |a> tensor |a>/N_a.

It lives in the graded formal product, not a Hilbert vector. By L_m*=L_-m, its coefficients satisfy every B_m|I>=0, as can be seen by identifying the coevaluation with the formal identity operator. Each projected finite coefficient is well-defined. In the exact finite sections I_N (all left/right matched occupation levels <=N), every nonzero term of B_m I_N has at least one level >N; all interior coefficients cancel and the residual is explicit boundary flux. Norm squared of I_N is number of included monomials, unbounded as N grows. Thus no normalized all-level trace or normalizable seam state is claimed. Only B_0 is level matching; equal energy does not certify the same arithmetic source.

Adjoin the **same-world** CUCC diagonal support rather than unrestricted independent SUCC/FUCC marks. E.g. the colliding words (8,16),(16,8) have equal modular lift and equal oscillator vacuum level, but different carries. A shared oscillator constraint cannot distinguish them. The complete marked coordinate and q are retained on both sides, the diagonal is restricted by actual replay, and no such label is dropped by folding. The executable marked_seam selects equal orientation rank L1 on both sides of the same signed event, validates and retains both complete tags, and applies the oriented B_m operator. It rejects cross-world equal-lift aliases before applying the seam. This produces a mathematically precise, auxiliary same-source loop sewing. A physical identification needs a source-derived worldsheet dynamics and a proper treatment of constraints and gauge.

## DT-07 — Gaussian–Eisenstein phase transport actually intertwines the paired Virasoro extension

In the polar paired oscillator model define charge Q=#plus creations-#minus creations. Every normally ordered term in L_m has net zero charge; [Q,L_m]=0. This follows directly from the cross commutators and cross-color stress tensor, and is checked on heldout monomials. For an arithmetic mark with unwrapped longitude L and declared zeta=exp(2pi i/24), twist the oscillator by U_L=zeta^(L Q). U_L is the normalized Gaussian–Eisenstein cross-phase in the charge representation (CA-01 fixes the character sign). The phase is an observable transport, not a new rank or physical time. L_m commutes with U_L exactly. Under substitution use the transported L_j bank of CA-04; modulus alone misses unwrapped growth and C, so retain both integer longitudes and GT word.

At each actual chronological prefix i use the actual raw arithmetic mark and its GT covariant Gamma frame B_i. For a finite charge-h tape let the new auxiliary oscillator gauge be zeta^(L_i h). Its common-clock Gamma is

    G_s^phase = U G_s U^-1,
    (G_s^phase f)_i=sum_(j<=i) c_(s,i-j) rho^(i-j)
                                 zeta^((L_i-L_j)h) f_j.

On the marked tensor extension, oscillator Virasoro commutes with this gauge and acts independently of the arithmetic lag coefficients; conjugation gives exact intertwining. This is nontrivial phase transport across a chronological tape, not a proof that numerical Gamma itself generates Virasoro evolution. Fibonacci changes the sector rank/anomaly as DT-05, so an intertwiner of fixed-rank oscillator modes is not permission to erase that changing central charge.

The executable computes exact Q(zeta_24) products using Phi_24(x)=x^8-x^4+1, confirms all 24x24 root products, evaluates the actual GC on all eight untwisted coefficient lanes, and inverts the transported tape. Simultaneously call CA.gamma_tape on the full ranks, carry, root defect and cyclotomic mark; extend its signed q and literal signed states with exact unsuppressed Gamma and inverse. The source comparator uses an actual inherited Talisman row, native carry and signed root-defect reconstruction, and separately signed q, endpoints, E, L,L1 with declared adequate aperture. No independently generated unknown-carry oracle or entropy law. The code's phase twist is a transparent compatible module, not an interaction sourced by new physical data.

## DT-08 — Verdict and next discriminator

We have two honest realizations of the 13/26 idea: (i) a 13-component circle to 26 half-interval branches with endpoint conditions and a reversible fold; (ii) the unique anomaly-free rank of the declared single-chiral pair+bc Virasoro extension, plus a protected native primitive root loop of shifted longitude and negative debt exactly 13. The additive word-graded sector provides a precise central anomaly/debt identity and an obstruction to naive Fibonacci intertwiners. These are mathematical matches with explicit definitions, not a physical theory derived without hypotheses. The central charge depends on the specified oscillator and ghost functors, and the arithmetic cyclic equality depends on actual closure, not just phase.

A true source-derived theory now needs:
- A principle that derives the oscillator pair assignment and ghost/gauge sector from native marked causal operations, rather than selecting an auxiliary sector.
- A nontrivial actual-history/graded-operator intertwiner or explicitly compensated rank-changing functor, paying the DT-05 central mismatch, respecting domains and physical inner product; not merely a spectator tensor or a commuting phase.
- BRST or comparable gauge constraints, intercept, physical state and dynamically lawful boundary sewing. A full positive/physical result needs more than the finite Laurent coefficient.
- Independent source controls for selected signed cycles/escapes. The given anomaly formula cannot *exclude* a hypothetical nonzero-anomaly integer cycle without an additional source-derived principle.

No Collatz, pi normality, RH, real/complex physical spacetime dimension, or M-theory conclusion. Full root gates unverified (see validation).

## Source distinction

* Native CA #1123, FR #1121, GT #1118, docs/CUCC.md, GANDALF and the read-only GF #1122 are pinned in SOURCE_BLOBS.txt. GF's finite CAR/selection defect and formal protected debt are explicitly attributed; no sister implementation is copied or used.
* Classical standard free oscillator/Virasoro, bc stress tensor and weight conventions: D. Tong, *Lectures on String Theory*, chapters 2,4,5, https://www.damtp.cam.ac.uk/user/dt281/string.html ; *Introduction to String Theory*, ETH lecture notes, https://edu.itp.phys.ethz.ch/hs13/strings/StringsHS13Notes.pdf (Virasoro algebra and ghost balance).
* Classical boundary gluing condition and formal coevaluation (Ishibashi-type construction): review in *Conformal Boundaries, SPTs, and the Monopole-Fermion Problem*, Cambridge repository, https://api.repository.cam.ac.uk/server/api/core/bitstreams/c8b0e8b0-1e95-4aa0-9dbc-030ff751f8fb/content, §1.1. The exact algebraic boundary coefficient checks here are derived directly.
* Free oscillator, CAR, Fourier folding, modular multiplier, standard anomaly and Virasoro formulas are classical. The new local work is the signed arithmetic rank loop theorem, explicit phase/debt word-sector coupling, and its exact marked extension and no-go controls.
