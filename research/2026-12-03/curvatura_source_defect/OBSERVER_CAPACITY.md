# Quantitative compulsory observer refinement

Research parent: SUCC PR #697 `0ba55f26145d92fcfae17cb6d9d9470210a1b11e`.
Read PC-01–14, UD frontier, Oct13 Cambrian stochastic/positive realization,
Nov15 observer-Haar translation, and Tenacious D arithmetic radius work.
This is an additive source-fiber interface dossier, not a claim of worldwide
novelty, formal verification, physical measurement, or pi normality.

## What is already proved, and the genuinely additional interface

PC-04 gives the exact new row rank `rank(F|N)` needed to separate a finite-dimensional
old invisible space N. PC-06 gives minimal linear hidden realization via Hankel
rank. PC-12 proves mixed-tool feedback closure. Cambrian already handles labelled
strong lumpability; Nov15 already gives reversible compression defects and their
Haar decomposition. Repeating those would add little.

The useful extension is quantitative: **how small can prediction error possibly
be if every further recursive model passes through only r continuous real-valued
reports, or M total distinguishable transcripts?** The answer gives a calibrated
boundary-change certificate, including nonlinear encoders, and a precise place
where unrestricted adaptive observer recursion changes the mathematics.

## Common typed setup

V, Y are finite-dimensional real Hilbert spaces with declared norms and units.
P:V→W and F:N→Y below are linear maps.
The old observer knows its report P x. Fix one actual possible report fiber and
write its admitted uncertainty as x=x0+h with h in N=ker P, ||h||<=R, R>0.
This entire radius-R ball must genuinely be admitted by the source class; a finite
carrier or thin nonlinear fiber cannot silently be replaced by its convex hull.

Let F:N→Y be an authenticated finite linear target bank. Examples are finitely many
future word reports, signed loop contrasts with common orientation, or a finite
input/output Hankel block. The known contribution at x0 is subtracted. Restricting
the target bank to N avoids charging already-known coordinates twice.

Write singular values s1>=...>=sk>0, with sj=0 for j>k=rank F. The singular values
use the declared Hilbert metrics. An arbitrary coordinate rescaling changes them;
an isometric source/basis transport preserves them, and a nonisometric transport
must carry its conditioning.

## QR-01. Exact width of a jointly continuous report boundary

For integer r>=0, let E:B_R(N)→R^r be any continuous encoder and D:R^r→Y any
function. Define its uniform error as sup_{||h||<=R}||Fh-D(E(h))||.
Then

    inf_(continuous E, arbitrary D) uniform_error = R s_(r+1).

**Proof.** If r>=k, retain the k right-singular coordinates and reconstruct Fh
exactly, padding the report with zeros. Suppose r<k. Let W be the span of the
first r+1 right singular vectors. Restrict E to the radius-R sphere in W,
which is S^r. Classical Borsuk–Ulam gives h on this sphere with E(h)=E(-h).
The decoder therefore returns the same y for both. Triangle inequality gives
max(||Fh-y||,||-Fh-y||)>=||Fh||>=R s_(r+1). For r=0 use a pair of opposite
maximal right singular vectors directly. Conversely encode the first r right
singular coordinates and decode their exact F contribution. The omitted
orthogonal tail has norm at most R s_(r+1), attained at R times the next
right singular vector. This proves equality. QED.

Equivalently, the least number of jointly continuous real coordinates needed
for uniform error at most epsilon>=0 is #{j: R sj > epsilon}. This counts
source-sensitive directions at the declared resolution, not abstract operators.

This is classical nonlinear-width/optimal-recovery mathematics specialized to
SUCC's old source fiber. It extends PC-04 from zero-error linear rank to a sharp
nonzero-error law for **all jointly continuous nonlinear compression**. It does
not prove a new theorem about pi.

**Boundary consequence.** A uniform tolerance epsilon<R s_(r+1) is impossible
through r such report coordinates. To preserve that guarantee the observer
must add source-sensitive reports, restrict the justified uncertainty set,
relax epsilon, or change to another explicitly authorized measurement class.
Internal recursion after E is merely a more elaborate D and cannot evade it.
The mathematical theorem does not supply an executable sensor for the optimal
singular coordinates.

## QR-02. Finite-transcript capacity, with no continuity assumption

If the entire new record, including adaptive choices that carry information,
has at most M possible values, with integer M>=1, arbitrary encoder/decoder
pairs with uniform error at most epsilon>=0 satisfy

    epsilon >= R max_(1<=j<=k) [(s1 ... sj)/M]^(1/j)

where the maximum is zero when k=0. For epsilon>0, equivalently, for each j,

    log2 M >= sum_(i=1)^j log2(R si / epsilon).

Use only positive right-hand bounds. This statement permits discontinuity and
arbitrary adaptive computation; only the total distinguishable transcript
count is charged.

**Proof.** Project every decoded target onto the first j left singular vectors.
The attainable true projected outputs fill the j-dimensional ellipsoid with
semiaxes R s1,...,R sj. They must be covered by M Euclidean balls of radius
epsilon, one around each projected decoded value. The ellipsoid volume is
v_j R^j product(si), and the union volume is at most M v_j epsilon^j. Compare
and rearrange. No independence, distribution, Shannon coding, or stochastic
source assumption is needed. QED.

For a general finite admitted source set replace volume by its target packing
number: any set of target outputs pairwise separated by >2epsilon requires at
least that many distinct transcripts. This is the applicable version for a
finite automaton.

For k=1 the bound is attained: M equally spaced reconstruction centers cover
[-R s1,R s1] with radius R s1/M. In larger dimension this volume bound is a
necessary capacity estimate, not an exact optimal quantizer formula.

## QR-03. Error bars and an operational witness

Suppose a calibrated target matrix Fhat obeys ||F-Fhat||_op<=delta. Then QR-01
implies unavoidable error at least

    R max(0, s_(r+1)(Fhat)-delta).

The singular-value inequality follows directly from min-max and
||Fv||>=||Fhat v||-delta||v|| on every candidate singular subspace.
For QR-02 replace each si by max(0,si(Fhat)-delta). These are paper consequences
of an already certified operator error, not a way to infer that error from fit.

For an actual linear report L:N→R^r with r<rank F, find a nonzero h in ker L intersected with
the span of the first r+1 right singular vectors. Then +Rh/||h|| and its negative
are an explicit indistinguishable pair, with target separation at least
2R s_(r+1). An observer can return this pair as the observer's mathematical evidence
of its own incapacity. For a general nonlinear E, Borsuk–Ulam gives existence;
effective search and certified location need an extra algorithm/modulus.

## QR-04. Sharp scope for E-tower recursion

If several compatible towers jointly emit E(h)=(E1(h),...,Et(h)) and the complete
joint map is continuous with r total real coordinates, QR-01 applies. Arbitrary
higher-level processing of that tuple is D. Duplicated sensors need not contribute
independent rank. If each tower is linear, use the rank of the joint report instead
of the raw coordinate count.

Do **not** replace the joint-continuity hypothesis by 'each selected probe is
continuous in the source.' An adaptive dispatcher may choose its next continuous
functional discontinuously from earlier exact real values, and then E need not
be continuous. This is not a pedantic exception: published work permits an
exponential improvement in measurement count in that model.

## QR-05. Attributed adaptive boundary: checked primary theorem, no local Lean claim

Mario Ullrich, *A Borsuk-Ulam theorem for adaptive continuous measurements*,
arXiv:2610.33781v1, 2026-10-24, supplies the following theorem. The author's
current detailed blueprint states the model and proof, not just an abstract:

- Model: each lambda_k^(y):E→R is continuous in the unknown source x; the rule
  choosing it from previous exact output values y is arbitrary.
- If dim E=m, 2^n<=m, and R>0, any n-measurement adaptive scheme has a pair
  x,-x on the radius-R sphere with identical full transcripts.
- Therefore worst-case reconstruction error of a radius-R ball is at least R
  in that regime.
- The upper construction of Krieg–Novak–Ullrich gives recovery to every epsilon>0
  with ceil(log2 m)+1 measurements. For 0<epsilon<R, the minimum count lies
  between ceil(log2(m+1)) and ceil(log2 m)+1, equal at powers of two.

The lower proof uses compact symmetric split covers. A scheme distinguishing
antipodes after n measurements implies a cover by at most 2^n-1 split sets.
One measurement contributes its odd-sign part; on its even-value fibers the
remaining scheme applies, and the halving lemma doubles the cover number.
Such a cover yields a nonvanishing continuous odd map to R^(2^n-1), impossible
on a sphere in an m-dimensional space when 2^n<=m by ordinary Borsuk–Ulam.

**Direct SUCC corollary.** In the common finite-dimensional Hilbert setup,
any n adaptively chosen continuous scalar source probes, arbitrary selection
rules and decoder have uniform F-target error at least

    R s_(2^n)(F),  provided 2^n<=rank F.

Restrict the entire scheme to the first 2^n right-singular directions and apply
the cited theorem. The antipodal target pair has norm at least R s_(2^n).
This is an attributed classical/new-literature input plus a short local deduction.
It is not the stronger R s_(n+1) law. An r-coordinate **jointly continuous**
encoder and n **adaptively individually continuous** probes are different classes.

Exact real values, unconstrained probe menus and arbitrary discontinuous branching
are load-bearing. No claim follows about bounded precision, robust execution,
constructible real-number tests, source acquisition costs, or empirical advantage.
QR-02 remains valid whenever the actual full transcript has finite capacity.

**Primary sources checked for this dossier:**

1. https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf
   J. P. May, *A Concise Course in Algebraic Topology*, Chapter18 section4,
   Borsuk–Ulam.
2. https://users.fmi.uni-jena.de/~novak/dns39.pdf
   Dahlke–Novak–Sickel, *Optimal Approximation of Elliptic Problems by Linear
   and Nonlinear Mappings*, Appendix section 'Properties of Widths', proof
   of Lemma1(ii); explicit Borsuk lower-bound argument with arbitrary decoder.
3. https://mario-ullrich.github.io/Lean-ContMeasurements/ch-model.html
   Definitions1.1–1.3.
4. https://mario-ullrich.github.io/Lean-ContMeasurements/ch-halving.html
   Theorem3.2/Proposition3.3.
5. https://mario-ullrich.github.io/Lean-ContMeasurements/ch-lower.html
   Theorem4.1/Corollary4.3.
6. https://mario-ullrich.github.io/Lean-ContMeasurements/ch-upper.html
   Theorem7.1/Corollaries7.4–7.5.
7. https://arxiv.org/abs/2610.33781
   abstract and provenance.

The author's page says its Lean project has no sorry and compiles; this bearing
has not independently cloned, built or audited those declarations. Do not promote
that author report into a local formal-verification claim. The arXiv PDF/HTML
could not be opened through search; the author blueprint above was read directly.

## Controls and quantifier firewalls

1. F=0: no forced repair, whatever the hidden dimension. Incomplete observability
   alone cannot compel a defect.
2. F=diag(5,3,1), R=1: r=0,1,2,3 jointly continuous reports have optimal errors
   5,3,1,0. The top singular-coordinate encoder attains every value.
3. For arbitrary one-row linear reports L, an explicit pair in ker L inside
   span(e1,e2) proves error>=3. A finite exact sweep checks these witnesses.
4. Nonnormal dynamics: A=[[0,M],[0,0]], P=(1,0), old hidden h=(0,t).
   All eigenvalues of A are 0, yet the next visible output is M t. The target
   singular value is |M|. An eigenvalue-only 'no hidden defect' checker fails.
5. Full scalar readout can be discontinuously injective on R^d set-theoretically;
   without continuity or a finite transcript budget, dimension count alone has
   no force. It need not be physically implementable or computable.
6. Worst-case quantifier is forall encoder exists h. It is not forall h. For
   F=identity, decoder zero, the selected h=0 is perfectly predicted although
   the worst-case bound is positive. No theorem here locates the original pi
   source on a bad fiber or gives positive defect density along its chronology.
7. Curl row l[A,B] can be included in F. If it vanishes on N, it adds no forced
   state capacity; if its restriction is nonzero, its singular margin gives a
   robust capacity obstruction. Physical boundary displacement does not follow.
8. Adaptive codebook cells can be chosen discontinuously. Use the attributed
   adaptive law or the finite-transcript packing bound, not QR-01 by assumption.

## Verdict and next lamp

QR-01–03 are PROVED PAPER within explicitly stated Euclidean uncertainty and
report classes; classical width/volume arguments, new-to-this-SUCC interface.
QR-04 is a scope-correct composition consequence. QR-05 is an externally
attributed theorem with a checked short corollary, not a local formal build.
The exact finite probe is implementation calibration, not proof of Borsuk–Ulam.
See observer_probe.py and VALIDATION.md for the replay.

This advances the observer theory: it quantifies what the currently justified
hidden directions force an observer to retain, even through nonlinear recursive
compression. It does not advance the selected BBP asymptotic estimate. The next
arithmetic lamp is a source-authenticated theorem that the actual chronological
BBP defects occupy hard-to-compress target directions with positive density;
normality or its equivalent entropy/collision criterion cannot be smuggled into
that premise.
