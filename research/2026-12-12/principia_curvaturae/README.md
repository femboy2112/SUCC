# PRINCIPIA CURVATURAE — affine curvature, quantized residual action, and the retrieval-cost frontier

2026-12-12. Additive continuation of ACTIONIS (#912), DAEMONIS (#911), SEMICONDUCTORUM (#910), DIODORUM (#909), and the integrated Main XXIX line. Scope: exact finite arithmetic and variational models. No physical Einstein equation, actual ER=EPR geometry, universal Collatz capture, pi normality, or new fundamental physical least-action law is claimed. The weighted least-squares, graph elimination, and binary coding ingredients are classical; priority of the specific synthesis is unverified.

## CV-01 — circuit extension of the anchored affine action (PROVED LOCAL)

For a finite directed multigraph with edge maps x_v = a_e x_u + c_e, a_e nonzero, fix boundary vertex values. Assign strictly positive weights w_e. Minimize

    S(x) = (1/2) sum_e w_e (x_v - a_e x_u - c_e)^2.

Write the residual vector as e=M z+b, with z the free vertex variables and b including the declared boundary anchor and offsets. If every undirected component meets a fixed boundary, M has trivial kernel: a homogeneous zero residual propagates the boundary zero across each nonzero-slope edge in either direction. Consequently H=M^T W M is positive definite on free variables. The unique minimizer solves H z=-M^T W b. Every variation u has exact action increment (1/2) u^T H u. In the absence of the anchor condition a minimizer still exists in finite dimension, but need not be unique.

The dual is

    S_min = max_{M^T j=0} [j^T b - (1/2) j^T W^-1 j].

Indeed completion of squares gives the lower bound for every feasible j; at the minimizing e, j=W e saturates it by the stationarity equation. At a free vertex this equation is the incoming residual current minus the sum of outgoing currents multiplied by their slopes. The dual variables are sensitivities to forcing/boundary constraints, not automatically physical currents.

For one path with anchored start, inherit AC-05: its endpoint prediction f and variance coefficient G=sum K_j^2/w_j give boundary cost (y-f)^2/(2G). Serial composition of two paths updates f by affine composition and G by a_2^2 G_1+G_2, where a_2 is the second path's total slope. For internally disjoint paths meeting at a free endpoint, put h_i=1/G_i. The common endpoint is y*=sum h_i f_i/sum h_i; the junction action is (1/2)sum h_i(f_i-y*)^2. With two paths this is (f_1-f_2)^2/[2(G_1+G_2)]. This is Schur elimination of the same positive quadratic problem, not a second independent physical law. It provides an exact compositional least-action certificate and exposes conflicts between genuinely different path predictions.

Coordinate change x'_v=u_v x_v+v_v, u_v nonzero: transport slopes, offsets, anchors, and w'_e=w_e/u_head^2. Then e'_e=u_head e_e, j'_e=j_e/u_head, and the action and dual pairing are invariant. Dropping offsets or retaining weights under an uncalibrated rescaling changes the problem.

## CV-02 — affine square curvature and the native one-unit obstruction (PROVED LOCAL)

Horizontal map f(x)=p x+b, vertical g(x)=q x+c, with p,q positive integers greater than one and integer offsets. Distinguish paths fg and gf by their actual order of application. The prediction of f after g minus g after f is

    kappa=(p-1)c-(q-1)b.

Their linear slopes commute, but their affine maps need not. With bottom/top horizontal residuals r_0,r_1 and left/right vertical residuals s_0,s_1, cancellation of the four vertices gives

    q r_0+s_1-p s_0-r_1=kappa.

For an anchored square every residual vector satisfying this equation reconstructs a unique set of the other three vertices. If W is diagonal with positive entries and l=(q,1,-p,-1) in the ordering (r_0,s_1,s_0,r_1), then G=l^T W^-1 l,

    e*=kappa W^-1 l/G,     S_R=kappa^2/(2G).

This is both the local dual certificate and the two-path formula of CV-01.

Native arithmetic square: f=2x and g=3x+1, so kappa=1. With unit weights S_R=1/30. Integer vertex assignments have integer residuals, and the unit obstruction requires at least one nonzero residual: S_Z>=1/2. Equality is achieved at any positive integer root x by choosing x_10=2x, x_01=3x+1, x_11=6x+1, giving a single top-edge residual -1. All vertices are positive. Thus the exact one-square lattice/relaxed action ratio is 15. It is an integrality gap under a stipulated norm, not a measured quantum of energy. The two maps are arithmetic gates, not two simultaneously legal forward parity steps of deterministic Collatz; a legal parity guard is still required for an actual chronology.

Flat control: if b=p-1 and c=q-1, the maps share fixed point -1 and kappa=0. The whole anchored grid can be propagated with zero residual. A nonzero commutator is not a consequence of merely having unequal slopes.

## CV-03 — face Green operator, exact reduction and local screening (PROVED LOCAL)

Take an open rectangular grid of m by n elementary faces (m,n>=1), horizontal slope p and vertical q, with declared edge offsets (possibly nonconstant). Anchor the southwest vertex. Define the face operator C by

    (C e)_(i,j)=q r_(i,j)+s_(i+1,j)-p s_(i,j)-r_(i,j+1).

The required face charge k is the corresponding signed combination of actual offsets; for constant b,c it is kappa at every face. Residual feasibility is exactly C e=k. Necessity is CV-02; sufficiency follows by propagating from the anchor along monotone lattice paths with the corrected affine maps, using the face relation to interchange adjacent horizontal and vertical steps. All monotone paths are connected by such swaps; thus the vertex assignment is unique. For integral residuals and integral anchor/offsets, reconstruction stays integral. Positivity, if imposed, is an additional inequality; the real formula below is for unconstrained real vertices.

C has full row rank: in C^T phi=0, the bottom horizontal edges first imply the bottom row of phi is zero (coefficient q); proceeding upward implies every row vanishes. Hence K=C W^-1 C^T is positive definite. Elimination gives the exact face action and residual

    S_R=(1/2) k^T K^-1 k,      e*=W^-1 C^T K^-1 k.

The scalar potential phi=K^-1 k is the optimal face dual. These are a finite anchored Green operator and its source-response law, not spacetime curvature or an Einstein field equation.

For unit weights, K=(p^2+q^2+2)I-p A_x-q A_y, where A_x,A_y are nearest-neighbor adjacency matrices on the open face grid. It has the sine-product eigenbasis with eigenvalues

    p^2+q^2+2 - 2p cos(pi u/(m+1)) - 2q cos(pi v/(n+1)),
    1<=u<=m, 1<=v<=n.

This follows by the elementary sine recurrence with zero exterior boundary. In particular the eigenvalues exceed (p-1)^2+(q-1)^2 for p,q>1. The face Green kernel is positive-entry (expand the inverse as a convergent geometric series of the nonnegative adjacency contribution). Therefore cross terms for like-signed charges are positive, whereas opposite signs can lower the quadratic energy relative to the separated terms. No screening law for arbitrary physical matter follows.

Concrete lattice screening control: on two adjacent faces begin with x_(i,j)=p^i q^j x_0 and zero offsets, then change the offset of only their shared vertical edge to -1. Its residual is +1, every other residual vanishes, and the charges are (1,-p). The integer action is exactly 1/2 because nonzero integer charge excludes zero residual. This example also explains why a sign-definite charge hypothesis is load-bearing for the extensive lower bound below.

## CV-04 — extensive lattice obstruction and the fivefold bulk gap (PROVED LOCAL)

Use f(x)=p x, g(x)=q x+1 on every edge, p,q integers >1. Fix a positive integer root. Write F=mn, D=(p-1)^2+(q-1)^2. Every face has charge p-1>0.

Integer lower bound: every face needs at least one strictly positive term in its face equation. A shared edge has opposite coefficient signs on its two adjacent faces, so the same nonzero residual cannot supply a positive contribution to both. Select a positive contributing edge for each face. All selected edges are distinct; there are at least F nonzero integer residuals. Thus S_Z>=F/2. Upper bound: propagate the unforced multiplicative assignment x_(i,j)=p^i q^j x_0. Every horizontal residual is zero, every vertical residual is -1, and every vertex is positive. Therefore

    F/2 <= S_Z <= (m+1)n/2.

Real lower bound: sum all face equations. The resulting edge coefficients are q or -1 on horizontal boundaries, q-1 on interior horizontal edges, -p or 1 on vertical boundaries, and 1-p on interior vertical edges. Their squared Euclidean norm is D F+2q m+2p n. Cauchy-Schwarz yields

    S_R >= (p-1)^2 F^2/[2(D F+2q m+2p n)].

For the upper bound set r=(p-1)(q-1)/D, s=-(p-1)^2/D, t=r/(p-1). The assignment

    x_(i,j)=p^i q^j(x_0+t)-t

has constant horizontal residual r and vertical residual s, since (q-1)t-1=s. It is positive. Its action is [m(n+1)r^2+(m+1)n s^2]/2.

Consequently as BOTH m and n tend to infinity,

    S_Z/F -> 1/2,
    S_R/F -> (p-1)^2/(2D),
    S_Z/S_R -> D/(p-1)^2.

The real and integer conclusions are unchanged if positivity is imposed, by the same positive upper witnesses and unrestricted lower bounds. Native p=2,q=3: real density 1/10, integer density 1/2, ratio 5. This is exact asymptotic separation with explicit boundary error bounds, not an extrapolation from simulations. It is a nonvanishing arithmetic charge density in this forced square model, not a selected Collatz survivor estimate. Nonconstant-sign control CV-03 and flat control CV-02 prevent an unjustified universal density claim.

## CV-05 — storage/retrieval action frontier (PROVED LOCAL)

Extend AC-02's one-fiber optimality to arbitrary classical storage allocation. Uniform D labels, storage report with at most C distinct values, exact binary adaptive retrieval, unit query cost, no additional side channel, 1<=C<=D. Report generation and memory costs must be accounted for separately; optimize only retrieval queries. Without loss use exactly C nonempty classes (additional memory may split a class and not worsen retrieval). Each class carries a full binary decision tree after suppression of unary nodes. Across the forest, the sum of 2^-depth over all leaves equals C. In a minimizing forest any deepest sibling pair can be collapsed and a shallow leaf split while preserving total leaves and roots. If the depths differ by at least two, this strictly decreases total depth. Thus optimal depths differ by at most one. A complete forest with the required counts exists by starting with C equal-depth full trees and expanding an appropriate subset of leaves. At D=C all depths are zero.

Set m=ceil(log_2(D/C)). For m>=1 there are C 2^m-D leaves at depth m-1 and 2D-C 2^m at depth m. It follows that

    A_avg(D,C)=m+1-C 2^m/D,
    A_worst(D,C)=m.

The latter is also a counting lower bound D<=C 2^m. For C>=D both costs are zero. The average formula gives zero at D=C. No independence assumption about a selected orbit is used.

For the actual marked cross-radix family in AC-01, C divides D, the ternary snapshot produces C equal classes of size d=D/C, and the subsequent chronological parity reads split each residue fiber as evenly as possible. They attain this global forest optimum for the declared uniform family, not merely the optimum for a preassigned storage partition. The optimal decoder stops at depth m-1 whenever its residue class becomes a singleton, and otherwise at m. This is a genuine finite information-action theorem: the mixed ternary/binary bridge attains the exact uniform optimal storage/retrieval tradeoff. It does NOT establish free waiting, entanglement generation, superluminal access, or physical action. Acquisition/storage/clock costs need their own calibrated terms. Nonuniform priors require a different optimal code.

## CV-06 — next discriminator and claim boundaries

The common mathematical mechanism is a constrained source/response problem: arithmetic closure constraints induce a nonzero face charge; conjugate dual variables price the mismatch; integer legality can force residual action beyond the continuous Green minimum. A finite observed label budget similarly imposes a retrieval action. Do not equate the two numerical actions without a calibrated common metric.

Frodo authenticates the actual edge word, Sam retains the anchor, forcing and lattice guard, Smeagol proposes the relaxed Green solution, Gandalf verifies the dual certificate and integer feasibility; CUCC couples the marked boundary reports. Gollum is the substitution of unguarded square gates for an actual deterministic Collatz orbit, or a fitted metric presented as intrinsic.

The most important open probe is to derive charge and edge weights from source-selected, parity-legal Coupled SUCC/FUCC histories, then show a uniform quantitative distinction between authentic Collatz and the known T_5 nontrivial positive cycle. CV-04 applies equally at q=5 (ratio 17 for p=2); this hostile control explicitly refutes the inference that a positive lattice action density alone proves Collatz termination. An analogous BBP application requires a native selected forcing/observation ensemble and a certified normality discrepancy bound, not an arbitrary positive quadratic fit. Physical ER=EPR and physical stationary action remain separate open interpretations.

## Validation and reproducibility

Run from this directory: node probe.mjs; python independent.py; python face_green.py. All are exact integer/rational checks, not statistical or universal proofs. They test the analytic formulas and hostile controls using different constructions (same author, no blind independent witness).

* probe.mjs: 1,512 weighted affine diamonds, 4,536 feasible variations, 12,495 native integer repairs, 1,680 grid configurations, 90,720 face checks, 3,360 integer grid bounds, 1,680 relaxed grid checks, 5,050 storage/retrieval forest cases via independent dynamic programming of tree sizes.
* independent.py: exact anchored vertex normal equations and dual equality on 80 relaxed grid configurations, 36 parallel networks, and 25 flat controls; 7,074 bounded small-grid integer assignments. Restricted enumerated doubled minima for native grids: 1x1=1, 1x2=3, 2x1=2, 2x2=5. These finite-box minima are not asserted as global minima except where the analytic lower bound is attained.
* face_green.py: 24 exact comparisons between face Green minimization and vertex stationarity, 176 faces, 2,200 matrix entries, 147 opposite-charge screening controls.

The scripts were executed during this round. Remote file hashes are checked against locally executed Python files and the exact JavaScript source. Full checkout, full repository tests, Lean, and hosted CI are not certified by this research packet. No main/sibling edits or merges. Additive stacked draft intended for subsequent integration review.
