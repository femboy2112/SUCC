# PRINCIPIA ACTIVATIONIS VIRTUALIS — reciprocal channels, Gamma incidence and authenticated reconnection (RN-38–45)

2026-12-14 local date. Continuation of [GAMMATIS RN-30–37](GAMMA_SEAM_ACTION.md) on draft PR #930, prior head a37f008adbaace7f4be0b4f546b759925b5a05ab, base Main XXX 4830c1eecf1cbe99955fafebd6b47a60b9930053.

Author cue: "Gamma plus the actual arithmetic anchor coupling" is precisely the role of our activating wavefronts and virtual field. Steelman: put the exact arithmetic seam responses on a source-marked, two-aperture activation field; derive a faithful Gamma reciprocal incidence, positive Green action and hidden-field budget; distinguish true common-future connectivity from a projection that merely makes histories look connected. The target is a usable certificate or obstruction, not an identification of an abstract positive operator with physical gravity or a proof of Collatz.

## Passport

Read AGENTS.md, [ACTIVATIONIS wavefront](../../2026-12-09/principia_activationis/WAVEFRONT.md) and [arithmetic warning](../../2026-12-09/principia_activationis/ARITHMETIC.md), [VIRTUALIS](../../2026-12-08/principia_virtualis/VIRTUAL_FIELD.md), [VIRTUALIS II](../../2026-12-08/principia_virtualis_ii/AFFINE_FIELD.md), [DIAGONALIS three fronts](../../2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md), [UNITATIS UC-03](../principia_unitatis_cucc/CUCC_FOUNDATIONS.md) and [UA-01–06](../principia_unitatis_cucc/OBJECTIVE_ALGEBRA.md), [ACTIONIS AC-05](../../2026-12-12/principia_actionis/README.md), and RN-24–37. ACT supplies the Gamma diagonal reference/mirror and the crucial late-clock bias warning; VF supplies the observation/hidden-space split; DG supplies the independent activation clocks; UC/UA supply exact inverse-action and connectivity discipline. The new results here use the actual whole-block Collatz law, not the union of all arithmetic successor and divisor edges. No previous theorem or archive modified. No academic priority claim for Gamma multiplication, graph Laplacians, Schur complements or electrical resistance. The new local synthesis is the declared reciprocal seam field with exact residue refinement and a sharp source-aperture connectivity discriminator.

## RN-38 — a genuine arithmetic reference field and three commuting apertures [PROVED LOCAL]

Fix a positive lane seed n, n=3 mod12, and a legal marked whole-block word W of total shortened length K and odd growth R. RN-32 gives the legal integer ray n(t)=n+S t, S=3*2^(K+1), t>=0. At a recorded seam x(t)=x(0)+S_i t between two rational periodic references c,d let alpha=(x(0)-c)/S_i, beta=(x(0)-d)/S_i. Require alpha,beta>0 for the full ray formulas. As in RN-32, a finite pole/sign prefix cannot be erased: use a flagged separate prefix or an explicitly translated tail. A positive source at t=0 is the actual mark; other t are legal alternatives, not executions of that particular seed.

Take the real or complex counting Hilbert space ell²(N_0), u_alpha(t)=1/(t+alpha), and the signed seam response

    eta(t)=u_beta(t)-u_alpha(t).
    E(alpha,beta)=||eta||².

The sign convention is RN-33's beta minus alpha. This is the derivative difference of the oriented log seam function, not a physical charge. For any integer L>=1 partition t=j+Lk, 0<=j<L, k>=0. Define the exact unitary channel-relabeling map

    U_L f = ( f(j+Lk) )_(j,k),
    alpha_j=(alpha+j)/L, beta_j=(beta+j)/L.

Then

    U_L u_alpha = direct_sum_(j=0..L-1) L^(-1) u_alpha_j,
    U_L eta = direct_sum_j L^(-1)(u_beta_j-u_alpha_j),

and consequently

    G(alpha,beta)=L^(-2) sum_j G(alpha_j,beta_j),
    E(alpha,beta)=L^(-2) sum_j E(alpha_j,beta_j).

These are exact by rearrangement of absolutely convergent inner products, including diagonal trigamma terms. For any finite number of k coordinates in each channel the corresponding finite equalities hold exactly. Refining a channel first by L then M labels j+Lh, 0<=h<M, so U_M after U_L equals U_(LM) up to the explicit permutation of marks and tensor ordering. The amplitude factors multiply to 1/(LM). This is a coherent field of the actual integer ray rather than an independent random draw from each residue.

In particular the binary and ternary reference-index apertures L=2^a and M=3^b commute as partitions; CRT labels give the same channel bank as L*M, up to permutation. On the original ell² space, let P_L project onto t=0 modL (the channel containing the actual marked seed t=0). Then P_L P_M=P_lcm(L,M); on the powers of two and three it is P_(2^a*3^b). The other channels are the orthogonal complement. If m,n are coprime, the four projections P_m P_n, P_m(I-P_n), (I-P_m)P_n, (I-P_m)(I-P_n) are mutually orthogonal and sum to I. Their energies sum exactly to ||eta||²; the mixed visible intersection is not the product of marginal probabilities. This is a concrete SUCC/FUCC/CUCC observer refinement on one source ray. It is distinct from the native state parity and ternary valuation of x, and does not supply new source contact.

For multiple seams or root histories use separate orthogonal chronological/source mark spaces, with each ray retaining n,W,i,S_i,c,d. Thus a shared numerical offset does not silently identify two sources. No probability on the source-marked dictionary or coherent cross-source addition is required. Finite truncations are dense in each ell² channel, but inverse-limit compatibility of marks is not a proof of positive integer capture.

## RN-39 — Gamma multiplication and the missing Oily scale debt [PROVED LOCAL]

Write C(alpha,beta)=log Gamma(alpha)-log Gamma(beta) for the logarithmic finite part of RN-32's positive seam product. Exact finite factorization gives

    P_(LN)(alpha,beta)=prod_(j=0..L-1) P_N(alpha_j,beta_j).

Taking the RN-32 Gamma ratio limit on both sides, with exponent beta-alpha on the unpartitioned ray, yields

    sum_j C(alpha_j,beta_j)=C(alpha,beta)+(beta-alpha)log L.

This is the classical Gamma multiplication identity specialized to the legal source-ray channels; the proof uses the finite product and its asymptotic, not a separately chosen Gamma factor. Ignoring the scale debt on the right is false for alpha!=beta and L>1.

The discrete-minus-continuum defect O in RN-32 has a different exact scale correction. Set f(u)=log((u+beta)/(u+alpha)), u>=0. Then f(j+Lk) is the j-th channel summand. At equal channel length N,

    sum_j O_N(alpha_j,beta_j)-O_(LN)(alpha,beta)
      = (1/L) sum_(j=0..L-1) [integral_0^j f(u)du - integral_(LN)^(LN+j) f(u)du].

This follows by the substitution u=j+Lk in each continuum integral and by exact partition of the finite sums. Since f(u)->0, at fixed L the terminal integrals vanish as N->infinity, giving

    sum_j O(alpha_j,beta_j)
      = O(alpha,beta)+(1/L) sum_j integral_0^j f(u)du.

The correction is explicit using elementary logarithms. It can be positive or negative depending on orientation and is zero for equal offsets. Thus the signed analytic finite parts are not additive under channel refinement unless their scale/continuum debt is transported. Contrast RN-38's strictly additive transported Green squares. The left-cell quadrature is declared; other conventions need their own correction. This is a concrete Oily accounting identity, not a physical dissipation theorem.

## RN-40 — isolate the actual source without fictitious action amplification [PROVED LOCAL]

Along increasing nested moduli (e.g. L=6^m), P_L converges strongly to P_{t=0} on ell² by dominated convergence of the squared coordinates. For the seam response an explicit uniform estimate is

    0 <= L^(-2) E(alpha/L,beta/L) - (1/beta-1/alpha)^2
       <= (alpha-beta)^2 zeta(4)/L^4
       <= 4(alpha-beta)^2/(3 L^4).

Indeed the left side is the sum over k>=1 of |eta(Lk)|², and each denominator is at least L^4 k^4. Compare the sum of k^-4 to 1+integral_1^infinity u^-4 du. Thus the coherent field along the increasingly precise arithmetic channel containing t=0 tends to its actual source-coordinate response, with a sharp stated order bound, while the omitted action is exactly the complement. The remaining field has not been destroyed or assigned to the actual orbit. This is a limit of the declared refinement, not a finite certificate of arbitrary global integer identity.

The UNTRANSPORTED quantity E(alpha/L,beta/L) contains first-coordinate square L²(1/beta-1/alpha)^2 and is therefore unbounded under this passive reindexing when alpha!=beta. A purported intrinsic action budget using that raw quantity is refuted: the underlying source coordinate has not changed. The factor 1/L in the coherent lift is indispensable. For a physical displacement normalization, divide the original response by S_i as well, since 1/(x(t)-c)=S_i^(-1)u_alpha(t); then the normalized action is S_i^(-2)E. Do not compare different ray scales without this explicit transport or a separately calibrated metric.

For the native 27->31->121 cylinder RN-32 gives alpha=1/96, beta=5/537. The source atom is exactly

    (537/5-96)^2 = 3249/25 = 129.96.

All other t>=1 contribute at most 361/221467392 (less than 0.000002) in the declared counting metric. This is an exact rational bound, not a fitted numerical dominance. The first coordinate alone almost exhausts the normalized Green response on this particular source ray. The raw first-coordinate action on the L=64 subray is 4096 times larger, but the transported value is unchanged. Large untransported trigamma action can therefore be a coordinate effect, not evidence of greater causal growth. No source-independent bound across actual phase seams is inferred.

## RN-41 — a source-marked Gamma reciprocal incidence [PROVED LOCAL, declared field]

Use the positive odd carrier X, whole-block map B from RN-03 with B(1)=1, and one directed edge e_x=(x,B(x)) per actual source x. Retain the full block word, actual source and endpoint, rational periodic anchor, and where acquired the next frame and seam mark. A marked multiword history gives a path in this graph. It is NOT lawful to insert an arbitrary divisor edge or ordinary successor edge from ACTIVATIONIS into this Collatz connectivity problem. Such extra operations can be useful observational probes but are a different graph.

At finite vertex aperture V containing the source and target of every admitted edge, set g_x=Gamma(x+1)=x!, G=diag(g_x), and

    |Omega_G> = Z_V^(-1/2) sum_(x in V) g_x^(-1)|x,x>,
    Z_V=sum_(x in V) g_x^(-2).

Choose the DEPARTURE mark x for the amplitude (a specified adaptation of the ACTIVATIONIS arrival fan), and the matrix unit A_e=|y><x|. Its Gamma opposite is

    M_G(A_e)=(G A_e G^(-1))^T=(g_y/g_x)|x><y|.

Then exactly

    (A_e tensor I)|Omega_G>=(I tensor M_G(A_e))|Omega_G>
       = Z_V^(-1/2) g_x^(-1)|y,x>.

Attach orthogonal edge/word flags, not unmarked copies of an unknown quantum state. This is the finite algebraic mirror identity of ACTIVATIONIS specialized to actual Collatz branches, not a physical signal sent backward. On the infinite carrier the diagonal reference is normalizable, but the aggregate opposite operator need not be bounded on bare counting space. No claim of such boundedness.

For a seam at this edge with the next actual frame acquired and with positive ray offsets, use RN-38's eta on a declared source ray. More generally a pole is a marked flag and the response can be absent, without deleting the edge. To make a bounded positive field feature, choose

    h_e = eta/sqrt(1+||eta||²),   theta_e=||h_e||² in [0,1).

Alternatively for an exact finite instrument, use the single source coordinate in physical displacement units with the same normalization: h_e scalar = d_e/sqrt(1+d_e²), d_e=1/(y-c_next)-1/(y-c_prev), excluding zero poles. These are specified bounded response choices, not an intrinsic physical metric. Take h_e=0 for unavailable or flagged responses and always retain the scalar baseline. Once an instrument is fixed, retain the same h_e when comparing projections. All vertices and edges still belong to the original arithmetic graph.

With an unnormalized Gamma conductance w_x=1/(x!)², define a marked incidence into the direct sum of edge spaces by

    (partial f)_e = sqrt(w_x)(f(y)-f(x))*(1,h_e).
    E_full(f)=||partial f||²
             = sum_e a_e |f(y)-f(x)|²,
    a_e=w_x(1+theta_e), w_x<=a_e<=2w_x.

The scalar baseline is essential: equal anchors or missing features must not erase a legal edge. If P_e is an orthogonal projection in the response space, keep the baseline and replace h_e by P_e h_e. The exact split is

    E_full(f)=E_visible(f)+E_hidden(f),
    E_hidden(f)=sum_e w_x |f(y)-f(x)|² ||(I-P_e)h_e||².

For the residue projections RN-38 this is the actual orthogonal hidden Green response with chronology kept. This is an exact Oily-Macaroni-type retention law; a positive hidden feature is not an extra arithmetic adjacency. Gamma weights are an instrument, not the distribution of actual chronological visits (ACT AC-08). On finite graphs the Laplacian H=partial^*partial is positive and its Green inverse is the pseudoinverse on the orthogonal complement of its kernel. On counting ell²(X) the full operator is bounded positive trace class since each rank-one edge form has trace <=2a_e and sum_e a_e<infinity. Use bounded cut potentials for infinite-graph connectivity; constants on an infinite component need not be vectors of counting ell².

## RN-42 — Gandalf's exact Schur/Oily boundary split [PROVED LOCAL]

On a finite graph of RN-41, let A be the boundary vertices (nonempty on each component whose boundary response is needed), I the eliminated interior. Fix real boundary potential f|_A=b. Define Q_vis(b)=min E_vis(f) and Q_full(b)=min E_full(f). The minima exist (finite-dimensional graph; each relevant interior component is grounded by its boundary; components without boundary may be set constant). In a grounded block the effective matrix is the Schur complement H_AA-H_AI H_II^(-1) H_IA; more generally restrict to range or use the pseudoinverse. It is an actual Green boundary response, not an added source of motion. Write f_v,f_f for the respective minimizing extensions. Then exactly

    Q_full(b)-Q_vis(b)
      = E_hidden(f_f) + E_vis(f_f-f_v) >=0.

Proof: f_f-f_v vanishes on the boundary. Since f_v minimizes the visible quadratic, its polarized visible cross term with this difference vanishes. Expand E_full(f_f). The first term on the right is hidden response evaluated on the full optimum; the second is the reorganization cost of the observable field. Neither is generally recoverable from the boundary alone. This is a stronger statement than monotonicity of the Schur complement, and specializes the earlier UC-03/AC-05 least-action projection to the native incidence field.

Schur elimination does not create connectivity across genuinely disconnected components: each original component has independent variables and the effective form splits over their boundary subsets. Within a connected component containing two boundary vertices, any legal path between them forces positive energy for unequal values by weighted Cauchy-Schwarz. The zero-mode criterion on boundary potentials is exactly constancy on each actual boundary component. Apparent fill-in edges within a component are valid coarse responses; they are not direct chronological Collatz steps. In particular adding a field edge purely because two anchors match is NOT Schur elimination. RN-44 supplies a decisive countercontrol.

For finite two-point boundary a,b in the same component, Q(1,0)=C_eff and the inverse dipole cost is R_eff=1/C_eff, equivalently the usual pseudoinverse quadratic. If disconnected set C_eff=0 and R_eff=infinity; a bare pseudoinverse applied outside its range would give a false finite cost. On the component containing 1 in the finite B graph, all edges except the self-loop form a tree (deterministic outdegree at most one, and a component containing a terminal loop cannot contain another cycle). For connected x, the unit flow follows the unique path, so R_eff=sum_(edges on path)1/a_e. It is a certificate of witnessed connectivity, not an arithmetic upper bound on unobserved future.

## RN-43 — a sharp Gamma wavefront connectivity discriminator [PROVED LOCAL]

This gives a source-aperture variant of UA-05 with the actual whole-block graph, and an explicit gap against all bounded omitted-field contributions. For N>=1 reveal edges whose source x<=N, including their actual target even if above N. Let E_N be this finite edge set; retain their source, target and legal block witnesses. An observer quotient may identify unknown states, but must distinguish the known vertices (all endpoints of E_N and the queried x,1) or at least must not identify distinct known components. For the quantitative proof use the injective condition, e.g. residue modulus strictly exceeding every known vertex. Do not assume successive projected edges lift to a common actual source.

Set

    S_N=sum_(j=1..N) (j!)²,
    eps_N=2/[(N+1)!²*(1-(N+2)^(-2))].

For any omitted actual edge law satisfying w_x<=a_x<=2w_x, the total omitted conductance is at most eps_N, by comparing successive factorial ratios with (N+2)^(-2). This bound also applies to the pushforward quotient (merge parallel weights, discard self-loops). The same upper bound holds for an arbitrary finite subset of that tail. Let C_N be the exact known-graph effective conductance between x and 1. Let C_obs be the conductance after adding all or part of the omitted edges in the declared quotient. Then

    C_N <= C_obs <= C_N+eps_N.

The lower bound is Rayleigh monotonicity / restriction of test potentials. For the upper bound take a minimizing known-graph potential clipped to [0,1] and extend to other quotient labels arbitrarily in [0,1]; every omitted edge contributes at most its conductance. This works even when the full quotient is connected while the true known graph is not. If additional unverified phase-only connections have total conductance V, their allowance must be added explicitly; they cannot count as authenticated edges. In that case the upper bound uses eps_N+V.

If x is disconnected from 1 in E_N, C_N=0. If connected, a simple witnessed path uses each actual edge at most once. Weighted Cauchy-Schwarz on that path and a_e>=w_x yield C_N>=1/S_N. And

    eps_N < 1/S_N    for EVERY N>=1.

Indeed S_N<=2(N!)² by elementary induction, so for N>=2 eps_N*S_N <=4/[(N+1)²*(1-(N+2)^(-2))]<1; N=1 directly. Therefore for the declared quotient

    C_obs>eps_N  iff  x is connected to 1 in the known graph E_N.

Equivalently R_obs<1/eps_N, with infinite resistance convention. This is an exact finite discriminator with an open gap between the two alternatives, not just an asymptotic equivalence. When there is an extra phase-edge budget V, C_obs>eps_N+V still certifies known connection, but the converse need not hold unless the gap survives. A clipped indicator of the known component is the explicit adversarial witness in the disconnected case. Rational finite response features can be evaluated exactly; for the infinite Green response one may bound its tails by RN-33 and certify strict intervals. A measured or approximate conductance must have an error interval strictly beyond the threshold before giving a certificate.

For a terminating positive odd x>1, put H_B(x)=max{x,B(x),...,B^(tau_B(x)-1)(x)}. Because the graph is functional and 1 fixed, E_N joins x to 1 iff H_B(x)<=N. One direction includes every forward path edge; the other follows by orienting a finite simple undirected path toward the terminal fixed point: for any edge u->v, membership in the known directed basin of 1 is equivalent for u and v, and reverse traversal cannot pass an absent edge. Thus the exact first source aperture at which the discriminator certifies capture is H_B(x), not the maximum ordinary Collatz state or the number of shortened ticks. For a nonterminator no finite aperture succeeds. This is a quantitative observation of actual connectivity, equivalent to witnessed finite capture in the full cofinal limit, not a way to prove H_B finite for all x. Finite evaluation may cost at least the original graph enumeration and factorial precision; no algorithmic acceleration asserted.

Computed literal examples (see both probes): x=27 requires H_B=911, tau_B=17; x=31 requires H_B=911, tau_B=16. The ordinary maximum 9232 lies within a whole block whose source is 911 and whose marked path is retained. For the earlier lane survivors 1407 and 2151 direct replay gives H_B=37111 and 44185, tau_B=24 and 20 respectively. These are finite certificates for those seeds and not evidence about the next survivor.

## RN-44 — phase alias and finite-field budget obstructions [PROVED LOCAL]

A common rational anchor is not a common causal future. An explicit hostile control uses the changed multiplier 5, shortened T_5(n)=(5n+1)/2 on odd states and n/2 on even. The legal shortened cycles

    1,3,8,4,2,1
    13,33,83,208,104,52,26,13

are disjoint; their basins cannot intersect for a deterministic map. The positive odd sources 19 and 83 both execute the whole block (r,s)=(1,4) with affine map (5x+1)/32 and periodic rational anchor 1/27. Yet their actual endpoints are 3 and 13, in distinct basins. Identifying vertices by the shared local anchor or adding a phase-only edge between these two sources gives a false connection to the root. This mutation is not a counterexample to multiplier 3, and its anchor denominator need not be a 3-adic unit. It refutes the proposed source-blind phase-only inference. Even on the genuine multiplier-3 graph a finite aperture can have disconnected known components sharing local phase; the unverified edge may never be counted as a legal certificate. RN-25's injective endpoint-plus-anchor address, with its root hypotheses, is a different, stronger mark and is not contradicted.

No unconditional uniform coercive spectral gap arises from the Gamma field on counting ell². In fact the actual 1-basin contains infinitely many distinct ternary roots x_j=(4^(3j)-1)/3, j>=1, with B(x_j)=1 and no odd block predecessors. These are leaf vertices. Each unit test delta_(x_j) has energy a_(x_j)<=2/(x_j!)² ->0. They are orthogonal to the kernel on counting ell² because the component of 1 is infinite and any square-summable edge-constant function vanishes on it. Thus the positive spectrum has infimum zero, even on the known terminating basin. Gamma summability is not a coercive action budget; it can make very late events cheap. A separately chosen weighted vertex space would have different norms and needs its own proof. A claim that trace-class incidence or hidden positive cost alone forces descent is not valid. Likewise RN-40's source-atom concentration is refinement of a fixed ray, not a theorem of global selected-source tightness.

The correct use of the virtual field is to retain and price authenticated information, while keeping the arithmetic graph and its phase-only observation quotient distinct. A graph's reference labels may connect analytically without connecting its positive sources. None of these identities proves a uniformly bounded asynchronous block horizon or Collatz.

## RN-45 — verdict, three-wavefront protocol and next discriminating lamp [OPEN global]

The combined apparatus now has exact source-indexed Gamma mirror support (SUCC), reciprocal arithmetic ray/anchor channels and Green responses (FUCC), and the actual marked connectivity and retained action after joint projection (CUCC). The Gamma scale correction, projection split, Schur split and sharp tail separation are exact within their declared charts. The arithmetic incidence is not the unrestricted divisor fan, and a suppressed Gamma tail cannot itself certify the missing arithmetic edge.

A practical next step is a joint certificate compiler that grows two apertures independently: source-activation height N and reciprocal word/phase depth D, emits candidate smaller-source or terminal paths via RN-18–27, and charges each proposed connection against the actual word guard, height, reference and observed Green residual. The RN-43 test is a rigorous acceptance gate for known-edge activation, not a global potential. An actual new theorem must bound the required source-specific activation height or prove a well-founded rule generating an authenticated smaller lane source without presupposing capture. A candidate global phase budget must survive the unbounded fixed-source raw reindexing cost, the phase-only 5x+1 alias, the cheap Gamma leaf tests and the earlier long signed-shadow families. A finite successful test or positive Hamiltonian cannot discharge these universal obligations.

Frodo follows actual B edges; Sam retains all chronological and residue-channel marks; Smeagol proposes inverse histories or a hidden-seam reconstruction; Gandalf prices exact known connectivity using the Schur/Green certificate and verifies the original integer; Gollum replaces a source by an analytically coherent alias or silently changes normalization. CUCC retains the full source and chronology. No physical entanglement dynamics, heat, RH, pi normality or universal Collatz inference.

## Executed validation

- virtual_ray_probe.mjs: exact BigInt rational function executed in JS isolate; 90 finite Green splits, 90 finite seam product splits, 1980 coordinate identities, 2700 nested-channel index checks, 90 exact atom inequalities; raw virtual_ray_receipt.json. Remote source byte-verified blob db42d61f83b2d841f6380bc353023fd908937186. Finite product checks support the Gamma identity by the analytic limit proof, not direct numerical special-function evaluation.
- virtual_incidence_probe.mjs: exact BigInt rational function executed in JS isolate; literal shortened B and affine anchor extraction, exact star-mesh elimination and harmonic extension, 98 finite Gamma mirror comparisons, 174 Kron energy identities, 87 full/visible Schur decompositions, 87 tail-threshold cases (76 connected, 11 disconnected), 128 factorial separation checks, eight block activation-height fixtures with direct graph reachability at N=H_B-1,H_B, explicit 5x+1 alias. The conductance probe uses the single physical source-coordinate feature with bounded theta, not an interval evaluation of the entire infinite response. Raw virtual_incidence_receipt.json, remote source byte-matched blob 131e0b94a5f91e3824bc5d9847298a275204ec5c. Some finite graph cases include a deliberately artificial direct edge of half the tail budget as a hostile control, not a real Collatz edge.
- virtual_independent.py: actually executed in local Python with Fraction and dense rational Gaussian elimination instead of star-mesh, literal shortened B, different (even) source apertures and additional ray factors. 36 finite Green splits, 36 finite product splits, 72 capacity cases (67 connected, 5 disconnected) and four exact block path fixtures; baseline conductance only. Executed Git blob d71c7fc9a3bb322257c903519e61040a521ae4b6 matched remote bytes, raw virtual_independent_receipt.json. The two implementations share the same author and mathematical hypotheses; not blind independent referee review.
- Full authenticated repository checkout, mandatory root/provenance/foundations/ordinal suite, Lean and hosted CI have not been verified by this continuation. No changes to main, archived imports or sibling branches. Draft PR only. All exact infinite claims above have algebraic proofs; finite receipts do not certify universal Collatz.
