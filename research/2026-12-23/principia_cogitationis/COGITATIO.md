# PRINCIPIA COGITATIONIS — causal geometry of epistemic completion

2026-12-23. Additive research-only child of PRINCIPIA ORDINIS CAUSALIS
#995, exact head f798b7491124ac5eb588fd7c55299d755a465e18,
tree 6b43cbe370ca9847ed078085b6226a655c52738a.
No edits to main, canonical claims, consolidation or archived donors.

## 0. Steelman, hole contract, source passport

The cogito is the philosophical starting point: the actual occurrence of
observation cannot be denied by that same act of observation without
presupposing observation. Treat it here as a condition of the inquiry,
not a mathematical deduction that reality is a probability space, that
all axioms are equally certain, or that a simulated observer has a
Cartesian self. Necessity conditional on axioms, their applicability
to a source, observed contact, and epistemic probability are different
types. Probability is an observer's law, not a truth value of the world.

The intended advance is a geometry that distinguishes learning inside
an existing form space from discovering a form missing from that space.
Keep the complete unresolved carry, in particular distinguish the
observer's constructive toolkit from the possibly larger reference
carrier used in a theorem. No privileged access to genuinely unknown
unknowns is licensed. A mismatch may be missing source marks, wrong
prior/model, wrong source-map, form mismatch or observation error.

Pinned source dependencies:
- [CUCC](../../../docs/CUCC.md), exact parent blob
  152601bdcdb4c2b75b40e8178c467f138cda2dc8: common-mark realized images;
  CP-03 objective completion relative to a supplied lawful report family,
  inverse-limit formal boundary vs jointly realized histories; UNITATIS
  and GANDALF marked adjoints, not arbitrary observable constructions.
- [ORDO](../principia_ordinis_causalis/ORDO.md), OR-01--04: report
  quotient, observation fibers, weighted adjoints, target-specific risk.
- [RECUPERATIO](../principia_recuperationis/RECUPERATIO.md), fixed-target
  projection under loss; [RELATIO](../../2026-12-22/principia_relationis/RELATIO.md),
  RL-01--02, exact circle Green metric and KL >= 4J (nats).
- [CAMPUS](../../2026-12-22/principia_campi_latentis/CAMPUS.md), CL-01--02,
  full conditional virtual field and nested clock carry; distinction
  between Haar defect and residual uncertainty.
- [INDUCTIO](../../2026-12-22/principia_inductionis/INDUCTIO.md), IND,
  source-marked Bayesian acquisition, evidence dilation, noncommuting
  native reported projections and Fisher metric; no identification of
  Fisher and Green geometry.
- [UMBRA](../../2026-12-22/principia_umbrae/UMBRA.md), UM-01--05,
  native chronological real-lifted Green shadow, complete marked CRT
  atoms and tail bound, signed remaining history. Import its exact
  atom generator unchanged in this probe; no digit oracle.
- [SUSCEPTIBILITAS](../../2026-12-22/principia_susceptibilitatis/SUSCEPTIBILITAS.md),
  SS-04--05b, source-exact old history and new-prime debit; not a
  statistical probability of prime appearance.
- [HORIZON](../../2026-12-22/principia_horizontis/HORIZON.md), HZ-04,
  native finite-prefix/analytic counterfeit boundary. No claim that
  arbitrary extensions are alternative authentic BBP histories.

Rivals: (A) normalized confidence in a fixed model equals completeness;
(B) unknown mass is a universally observable scalar; (C) observing
more and finding more representable forms are the same operation;
(D) gains from lawful report refinements are always additive without
interaction; (E) signed native complement can be replaced with
independent noise. CO-01--06 supply discriminators and limits.
Methods: exact finite common source proofs and rational synthetic tests,
plus a separate deterministic native-source sewing theorem and finite
receipt. No live systems, packet or covert communication mechanism.

## CO-01. Model aperture and the unresolved measure [PROVED LOCAL]

Fix a finite marked carrier R, probability mu of full support (otherwise
restrict for probabilistic statements), lawful chronological report
q:R->Q and a represented subset K of the reference carrier. On a
nonempty observed fiber F_y, write mu_y=mu(.|q=y) and

    eta_K = 1_K mu_y, eta_U = 1_(R\K) mu_y,
    alpha = eta_U(R), mu_y = eta_K + eta_U.

These are subprobabilities on the SAME marked carrier. The set-theoretic
complete receipt is the entire fiber F_y, partitioned by K, independent
of any probability. Retaining the conditional subprobability eta_U and
its compatibility marks loses no information about the unresolved part
relative to this supplied source/law. A scalar alpha alone does lose
information: different residual distributions with the same mass can
induce different future reports. If 0<alpha<1, set p=eta_K/(1-alpha),
u=eta_U/alpha. Then

    mu_y = (1-alpha)p + alpha u.

With a fixed target theta and declared injective circle chart on its
finite values, use target pushforwards of these measures in Green
formulas (denote by the same names). The field is linear:

    psi_mu - psi_p = alpha (psi_u - psi_p),
    J(mu,p) = alpha^2 J(u,p) <= alpha^2/2.               (1)

The last bound follows from RL-01's diameter. By expansion of the
squared norm or total variance, U(p)=E_p||phi-E_p phi||²,

    U(mu) = (1-alpha)U(p)+alpha U(u)
             +alpha(1-alpha)J(p,u).                   (2)

J and U are different quantities. If alpha=0 or 1, use the submeasure
identity; undefined conditional components must not be normalized.
Raw source distributions p,u have disjoint support before the target
pushforward. D_KL(mu_y||p_source)=infinity for alpha>0 with alpha<1,
but target pushforwards can coincide, giving J=0 and target KL=0.
Hence the Green bound does not identify missing source mass. Example
R=fair independent bits (a,b), K={a=0}, theta=a XOR b: alpha=1/2 yet
both target conditionals are fair, so exactly J=0. Another subset
excludes only (1,1): alpha=1/4, J=1/72, cross term 1/24 (receipt).
For an imperfect represented prediction v on the common target,

    psi_mu-psi_v = (1-alpha)(psi_p-psi_v)
                    + alpha(psi_u-psi_v).

The squared defect contains a signed cross term. One scalar cannot
uniquely attribute structural versus model error; target residual can
vanish by cancellation. The perfect-represented-law hypothesis in
(1) is necessary. Next probe: multiple independently justified target
reports and source-map discrimination; neither prior nor source support
is inferred from matching one target.

## CO-02. Epistemic completion and the no-oracle boundary [PROVED LOCAL]

In a supplied common carrier, an increasing represented subset K_i
retains model identity and unresolved submeasure. At fixed observed
fiber and law, new mass is exactly

    eta_U(i)-eta_U(i+1) = 1_(K_(i+1)\K_i) mu_y.

This is monotone support transfer, not necessarily monotone error of
a separately refitted model. Across accumulating observation sigma
fields G_t, for FIXED K, alpha_t=E[1_(R\K)|G_t] is a martingale:
E[alpha_(t+1)|G_t]=alpha_t. This follows immediately by conditioning
and the tower property; the posterior missing mass can INCREASE on an
actual history. For nested adaptive K_t with membership measurable
on (source, report) and K_(t+1) containing K_t along every path,
E[1_(R\K_(t+1))|G_t] <= alpha_t, and tower gives supermartingale
inequality for alpha_(t+1). This depends on a fixed common law and
pathwise inclusion, not on expansion inventing probability mass.
Example fair bits, K excludes (1,1): prior alpha=1/4, after first bit
0 it is 0 and after first bit 1 it is 1/2; mean preserved.

What if R itself is not known? Suppose a class of extensions leaves
a fixed finite report h unchanged but permits two different target
values. Form two marked extensions r0,r1 agreeing on h. Any function
of h has the same output in both. For priors assigning weights
1-lambda and lambda to the two extensions, every lambda in [0,1]
produces identical observed h with certainty but a different posterior
target probability. No estimate of lambda is identified by h.
If the target is not even represented, a target-valued estimator
cannot be defined without supplying its codomain. For a fixed carrier,
Bayes multiplies the prior by likelihood and cannot create positive
mass where the prior assigned zero. A new hypothesis needs a new
source/model specification or warranted evidence, not extrapolation
from the formal normalization of the old one.

Complete unknown-unknown carry has TWO precise interpretations:
(i) exact complement relation and submeasure relative to a declared
reference carrier; (ii) when a reference carrier is itself incomplete,
retain actual receipts, extension constraints and the explicitly
unresolved possibility of new distinctions, not a claimed complete
enumeration/mass of every possible world. No universal probability
of missing ontology. CP-03's completed objective quotient is relative
to its lawful family: a new family can split an old cell. On an enlarged
carrier the old report maps need compatible extensions before one can
compare fibers. The formal inverse-limit boundary need not be realized.
Finite-prefix twins (0,1,0,0) and (0,1,0,1) illustrate this without a
physical or arithmetic counterclaim. Next falsifier: a source-derived
report with unequal predictions under the twins; until supplied,
they are observationally indistinguishable.

## CO-03. Two-axis causal refinement geometry [PROVED LOCAL]

On one fixed marked law, let G0 be a coarse observation field, G1 a
refinement by an additional lawful chronological report, F another
lawful report supplying a new form distinction. Set

    G00=G0, G10=G1, G01=G0 join F, G11=G1 join F.

The labels are a square of PARTITIONS, not four independently sampled
places and not a license to access F. Joint images are realized on R.
Declare SUCC as forward chronological observation; FUCC is the
weighted adjoint/pullback correspondence OR-03, or the explicitly
typed form report; CUCC is the realized refinement (q,F). No new
observational information from a computation of q alone. If F=g(q),
then G0 join F=G0 where q was already present. A theoretical discovery
can sharpen predictions or computational access without fresh contact.

For any fixed Hilbert feature f on the common source let P_ij denote
conditional expectation on G_ij, and U_ij=E||f-P_ij f||². On EVERY
oriented refinement edge x<=y,

    E_xy = ||(P_y-P_x)f||² = U_x-U_y >= 0.

Nested projection orthogonality proves this identity. Sum along either
path across the square: both equal U00-U11. The mixed interaction

    Delta = U10+U01-U00-U11
          = E_(01,11)-E_(00,10)
          = E_(10,11)-E_(00,01).                       (3)

Thus total transported knowledge has an exact path-independent
potential while the marginal value of a distinction can depend on
previous contact. This is a discrete conditional-refinement geometry,
not spacetime curvature. For the inherited circle feature, each edge
obeys I(theta;G_y|G_x)>=4 E_xy, as in RL-02/OR-03. The signed mixed
difference of entropy gains need not obey the same inequality (one
cannot subtract lower bounds). Do not identify the two metrics.

Sufficient condition for Delta>=0: P10 P01=P01 P10=P00.
Then P10-P00 and P01-P00 are orthogonal projections with mutually
orthogonal ranges, both contained in range(P11-P00). Their sum is a
subprojection; Delta=||(P11-P10-P01+P00)f||². This is a residual joint
interaction on the declared common carrier. In general Delta has
either sign. Fair independent bits with XOR target: each alone gives
zero Green gain, together 1/8; Delta=1/8. Duplicate report and binary
target: each alone gives 1/8, second gives zero; Delta=-1/8.
Weighted three-row holdout (not a full product): Delta=-1/48, three
joint cells, not four. Neither source independence nor commutativity
is inferred from shared labels.

INDUCTIO's signed native noncommuting projection plane is a different
observable of order dependence: composition P10 P01 need not equal
P11; a positive or negative Delta is NOT a proof of nonzero operator
commutator, as duplicate-report control shows. The square complements
the inherited chronological signed curvature/boost analogy without
identifying these quantities with a Lorentz metric.
Next discriminator: genuinely supplied form reports on native clock
apertures, full factorial cells on the same source, check operator
commutator independently of mixed energy.

## CO-04. Native real-lifted completion transport [PROVED LOCAL]

Use UM-01--02 literally: B=16, literal four-lane BBP drive a_j,
and native marked CRT pieces a_(j,lane,p,s) including signed integer
lane carry (lane,Z,0) and zero events. Denote each form by k and its
atom at tick j by a_(j,k). Its first marked occurrence beta(k), not
its first nonzero value, is birth. Given K_n={k:beta(k)<=n}, define
at finite J>=n

    S_n^J = sum_(j<=J,k in K_n) B^(n-j) a_(j,k),
    R_n^J = sum_(j<=J,k not in K_n) B^(n-j) a_(j,k),
    C_n^J = S_n^J+R_n^J.

Each term retains original signed value, source tick, lane and primary
depth. For J>=n+1 let

    T_(n+1)^J = sum_(j<=J,k in K_(n+1)\K_n) B^(n+1-j) a_(j,k).

Reclassifying the newly activated forms and scaling EVERY old
coefficient gives the exact transfer

    S_(n+1)^J = B S_n^J + T_(n+1)^J,
    R_(n+1)^J = B R_n^J - T_(n+1)^J,
    C_(n+1)^J = B C_n^J.                               (4)

No term appears twice or is discarded. In the fixed-J four-cell table
past/future x represented/unrepresented, the past/unrepresented cell
is empty for this birth-based K_n, since every encountered form is
represented by definition. This need not be true for an actual
observer's incomplete toolkit. The future/represented cell accounts
for recurrence of existing forms, not just novel births. The signed
complement includes all unrepresented atoms in the declared bank,
not independent random innovations. Signed sum alone is not a
lossless representation of the atoms. If K_n is replaced by an
arbitrary nested declared subset, (4) still holds and the empty cell
need not persist.

For each FIXED n and K_n, the UM-02 bound (3) on sum_k |a_(j,k)|
is O(log j), proving absolute convergence with B^(n-j) and
permitting J->infinity in (4) for fixed n. Use UM-02 bound (4),
B^(n-J)[A_J/15+8/225] with A_J=8(7+bitlength(J+1))+1,
for EACH omitted subbank with the correct cutoff and weights.
Both represented and unresolved sectors converge as signed real
sums, not independent marginals. Their sum is precisely UMBRA's
completed B^n pi/256. This is exact structural conservation, not an
assertion of uniform smallness at moving n or that a finite observer
has already computed infinite shadows. At n the birth tells us the
formal activation; the specified source law licenses a mathematical
future sum for that form, not an observed future. Native real-lift
requires the signed integer carry; projecting mod 1 too early loses
future fractional contributions, and deleting integer atoms changes
the finite sum. Exact unit tests exercise that mutation.

This is the concrete bridge to existing causal geometry: CL-02 gives
orthogonal conditional projection budgets on a probability law;
UMBRA gives a signed chronological completion budget on the
authentic deterministic BBP source. They share the form of retained
complement and source-accounted transfer, but their norms, units
and objects differ. In (4), T is a signed real source sum and can
reinforce or cancel. In CO-03, E is a nonnegative squared Hilbert
norm; no equality between them is asserted. Treating deterministic
birth mass as posterior probability is a type error. An actual
source-marked probability law (e.g. a declared finite census over
appropriate causal clock reports) is needed to transport (4) into
the probabilistic square. Neither tail bound nor birth census
proves cancellation of UM-04's resonant character or pi normality.
Next falsifier: use authentic marked common-clock reports with a fixed
target, carry all cross terms and tail constraints; show which new
distinction separates hostile coherent residuals. No freely selected
future phase or counterfeit pi digits.

## CO-05. Exact finite probes [TESTED MODEL]

RESULTS.json preserves entire synthetic split receipts (marks and
unresolved masses), the four-cell model contrasts, and flat native
atoms including zero values and signed Z carries. Synthetic two-bit
histories use declared uniform prior except the explicit weighted
three-row holdout. Targets use a circle chart (binary 0,1/2; holdout
0,1/4,1/2). No universal or empirical prior inferred. Green sums,
mass accounts and transfer identities use Python Fraction; logarithms
only descriptive and checking the already analytically proved bound.

| Fixture | U00 | U10 | U01 | U11 | Delta |
|---|---:|---:|---:|---:|---:|
| XOR | 1/8 | 1/8 | 1/8 | 0 | 1/8 |
| Duplicate report | 1/8 | 0 | 0 | 0 | -1/8 |
| Weighted nonrectangular | 1/8 | 1/24 | 1/16 | 0 | -1/48 |

All edges independently compute posterior-law differences via Bernoulli
kernel distance 2d(1-d) and compare exact rational residual differences.
Fixed K posterior mass checked against conservation across every cell;
K growing at fixed evidence gives 3/4,1/2,1/4,0. All-unknown and empty
fiber controls distinguish undefined conditionals. Hidden-model example
has 1/2 missing mass with zero target J; one excluded row gives 1/4
mass and J=1/72. The complete reference source was declared for the
probe, not discovered from its reports.

Native finite audits:
| n | J | retained full marked atoms | activated forms by n | new forms at n+1 | atoms in unresolved bank |
|---:|---:|---:|---:|---:|---:|
| 2 | 7 | 86 | 14 | 5 | 22 |
| 7 | 17 | 225 | 36 | 3 | 36 |
| 11 | 23 | 310 | 50 | 4 | 40 |

All exact forward/backward signed transport identities agree, direct
lane-weighted census agrees with the atom decomposition, and additional
five-tick absolute tails are below inherited bound. Separate heldout
n=13,J=29 test, omitted-integer mutation, invalid horizon control.
Full marks in receipts; beyond finite J omitted tail remains explicitly
bounded and symbolic via the pinned generating law, not enumerated.
Tests certify these finite instances, not independence of proof
provenance or a new asymptotic bound.

## CO-06. Ledger and frontier

SURVIVES / PROVED LOCAL: CO-01 submeasure/Green mixture, CO-02
support transfer and nonidentifiability, CO-03 exact refinement-square
potential and signed interaction, CO-04 native signed reclassification
with inherited absolute convergence at fixed n. TESTED MODEL CO-05
finite rational computations. REFUTED within stated domains:
confidence implies completeness (excluded source marks with perfect
target-law fit); known report determines unknown-outside mass
(identical-prefix twins); all report gains have same marginal value
(XOR/duplicates); removing integer carry preserves native sum (mutation).
UNKNOWN: any absolute universal ontology completion, real-world
likelihood law, source-faithful separating family beyond the supplied
reports. Philosophical cogito is motivation, not proof of a probability
law or unique axioms. Native normality/Collatz/RH remain open.
The next verdict-changing lamp is a source-derived common-clock
report that exposes a residual invisible to existing projections,
with a complete source-marked comparison and a hostile countermodel.
