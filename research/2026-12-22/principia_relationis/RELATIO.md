# PRINCIPIA RELATIONIS — conditional Green geometry and Shannon information debt

2026-12-22. Research-only additive child of PRINCIPIA UMBRAE (#991), exact
head `bbff8ffa83c5c92b4d12767b810da9a05a77b4df`, tree
`7324e5c223b945efc47c0eccd8f793a093572f89`. No edits to main, previous
packets, integration/consolidation or canonical ledger. The local claim
ledger below is a candidate for subsequent reviewed integration.

## 0. Hole contract, source and scope

The question is whether the native SUCC conditional Green stress is a
quantitative witness of Shannon information lost by an observer's
projection, and whether a history's second-order summary suffices.
The research object is stochastic inference from declared marked
histories, not data transmission concealed in existing network traffic.
There are no packet models, network interfaces, communication encoders,
covert-channel rates or synchronization procedures in this packet.

Inherited sources (all pinned to the base tree):

- [CAMPI LATENTIS CL-01](../principia_campi_latentis/CAMPUS.md), #987:
  exact circle Green normalization and conditional Hilbert field;
  nested clock projections and the unresolved conditional carry.
- [INDUCTIONIS](../principia_inductionis/INDUCTIO.md), #990:
  conditional expectation, posterior information geometry and the distinction
  between genuine acquisition and passive reconstruction.
- [UMBRAE](../principia_umbrae/UMBRA.md), #991: chronological forward/backward
  ordering and native residual; not evidence of any stochastic mixing law.
- [CUCC](../../../docs/CUCC.md): shared-mark joint reports and objective
  quotient; no independence or free source contact from a common label.
- Classical prerequisites: Fourier--Bernoulli series as in CL-01;
  Pinsker, conditional divergence, entropy chain rule and continuity of
  divergence in [Polyanskiy and Wu, MIT 6.441, chapters 1--3](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/).
  All logarithms here are natural; convert nats to bits by dividing by ln 2.
  The derivations are local applications, not a scholarly-priority claim.

Steelman: a Green norm of a conditional law is a quantitative witness of
information available from the actual common marked source. Rival A:
there is a universal two-sided scalar equivalence even at all resolutions.
Rival B: pairwise/spectral summaries exhaust all chronological information.
Rival C: a Green residual controls arbitrary discarded target information
without separating that target. A direct sharp lower bound survives;
A, B and C have different typed countermodel receipts below. The aim is to
retain all lawful observations, not infer absent source marks.

## RL-01. Universal sharp Green-to-relative-entropy inequality [PROVED LOCAL]

For ANY Borel probabilities mu, nu on T=R/Z, use Haar lambda and inherited
H=-(1/2)d²/dx², zero mode removed. Let e_h(x)=exp(2 pi i h x),
phi(x)_h=e_h(x)/(sqrt(2) pi |h|), h nonzero. Define

    psi_mu = integral phi(x) dmu(x),
    J(mu,nu)=||psi_mu-psi_nu||²
             = sum_(h!=0) |muhat(h)-nuhat(h)|²/(2 pi² h²)
             = integral B2(x-y) d(mu-nu)(x)d(mu-nu)(y),
    B2(t)={t}²-{t}+1/6.

Bounded continuous phi, norm²=1/6, absolute convergence of B2 and Fubini
justify every equality for arbitrary probabilities, including atoms.
We have J=0 iff mu=nu by Fourier uniqueness. J(mu,lambda) is precisely
CL-01, not an independently chosen metric. Distinguish the maximum 1/6
against Haar from the diameter of TWO arbitrary laws.

Write v=TV(mu,nu)=sup_A|mu(A)-nu(A)|=||mu-nu||_variation/2. If v>0, the
Jordan decomposition gives mu-nu=v(alpha-beta) with alpha,beta
probabilities. For any x,y,

    ||phi(x)-phi(y)||²=2[B2(0)-B2(x-y)]
                       =2d(1-d)<=1/2,  d={x-y}.

Jensen on the independent product alpha x beta gives J <= v²/2.
Pinsker in nats gives D_KL(mu||nu)>=2v². Consequently

    D_KL(mu||nu) >= 4 J(mu,nu).                         (1)

The zero-TV case is trivial and infinite KL is allowed. In bits the
constant is 4/ln 2. Sharpness over ALL pairs: take nu=(delta_0+delta_(1/2))/2
and mu=(1/2-epsilon)delta_0+(1/2+epsilon)delta_(1/2), |epsilon|<1/2.
Exactly J=epsilon²/2 while KL=2epsilon²+O(epsilon⁴) by Taylor expansion
of the two Bernoulli terms. Hence KL/J->4. This does not assert sharpness
when the second law is restricted to Haar. For any bounded Hilbert feature
with diameter L>0, the same argument proves KL>=2||difference||²/L²;
identifying the native diameter is necessary for the constant in (1).

No density, absolute continuity, mixing or Gaussian hypothesis for (1).
The norm is mathematical Green energy only, not thermodynamic work.

## RL-02. Conditional common-mark correspondence [PROVED LOCAL]

Take a specified joint probability law of a circle target Y and lawful
common-source reports A,B on standard Borel spaces (regular conditional
laws exist). Let G=sigma(A), F=sigma(A,B), G subset F. The realized CUCC
joint report is (A,B), not independent samples. Conditional laws mu_G,
mu_F are defined a.s. and the field M_F=E[phi(Y)|F] lies in L² because
phi is bounded. Tower gives M_G=E[M_F|G]. For a fixed reference lambda,

    E J(mu_F,lambda)-E J(mu_G,lambda)
        = E ||M_F-M_G||² = E J(mu_F,mu_G) >= 0.          (2)

This is the actual CL-01 projection residual, not a surrogate. In
conditional information notation (including infinity),

    I(Y; B | A) = E D_KL(mu_F || mu_G)
                 >= 4 E J(mu_F,mu_G).                  (3)

Integrate (1); no subtraction of infinite entropies is needed. Equation
(2) is Hilbert Pythagoras, with finite terms. In the binary antipodal
case with equally probable posterior deviations +/-epsilon about a
symmetric prior, the ratio in (3) also tends to 4. This supplies sharpness
for arbitrary conditional laws, not for a fixed BBP law.

The entropy debt for a general target S and history X compressed by V=Pi(X)
is I(S;X|V). For a declared circle-valued report T(X), chain rule says

    I(S;X|V)=I(S;T(X)|V)+I(S;X|V,T(X)).                 (4)

Applying (3) to the first term is legitimate by conditional mutual
information symmetry; the second term remains a nonnegative information
debt. If the circle-valued report is not sufficient for the target, this
term is not paid by Green stress. A recoding of an existing report gives
no new acquisition. Neither more Fourier coefficients of the wrong
coordinate nor a smaller norm proves that the missing coordinate is known.

For a CL-01 clock/endpoint joining (Omega,Y), split the existing absolute
energy against Haar:

    E J(mu_Omega,lambda)=J(mu_Y,lambda)+E J(mu_Omega,mu_Y).

This follows from (2) at the trivial report. Separately, conditional KL
chain rule gives

    D_KL(nu || m x lambda)=D_KL(mu_Y||lambda)+I(Y;Omega).

Apply (1),(3) separately, with extended-real KL. The first terms are
marginal mismatch; the second terms are dependence. This distinction is
load-bearing in the native clock program. For arbitrary weak clusters of
CL-01 the law may be singular and KL infinite. Nothing here establishes
that the literal BBP endpoint is Haar, has finite KL, or is independent
of its clock. No native source, pole, carry or invariant-law assumption
is altered. In particular no entropy convergence is inferred from weak
convergence or a declining Green norm.

### Native finite-aperture warning: exact phase labels are not finite observations

Use CL-01's literal phases y_n={16^(n-2) pi} on any finite set of L
positive integer ticks, with index N uniformly sampled from that set.
The established irrationality of pi and the literal nonzero rational
coefficient difference imply y_n != y_m for n!=m. Thus in this declared
FINITE distribution the *exact real* phase Y=y_N identifies N as a
random variable. For any finite deterministic clock report A=A(N),

    I(Y;A)=H(A),  and  I(Y;N)=ln L.

This is a statement about distinct exact values, NOT an algorithm for
recovering ticks from finite-precision real observations, a new prior,
or permission to introduce a pi-value oracle. The full index report's
conditional law is delta_(y_N). Since ||phi(y)||²=1/6, the exact
conditional Green increment from no report to full index is

    E J(delta_(y_N),mu_Y)=1/6-J(mu_Y,lambda) <= 1/6.

Its relative information is ln L, unbounded as L grows. Therefore no
uniform reverse inequality between Shannon acquisition and this finite
native Green increment can hold across apertures. Also every finite
empirical phase law is atomic, so its KL against Haar is infinite; a
finite Green value against Haar does not contradict that fact. The
finite marked mutual information is different from the KL against Haar.
The finite exact-coordinate argument does not determine any weak-limit
joining or its conditional information, and cannot license exchanging
finite exact access for cofinal lawful finite-precision observations.
This result uses the imported pi irrationality already recorded in the
base README's zero-anchor identity, not a new normality premise.

## RL-03. Reverse bound has an aperture and a tail [PROVED LOCAL; universal converse REFUTED]

For densities p,q w.r.t. normalized Haar with p,q >= m>0 a.e. and
p-q in L² (take both in L² for simplicity), pointwise Taylor with integral
remainder for f(t)=t log t gives

    D_KL(p||q) = integral [f(p)-f(q)-f'(q)(p-q)]
               <= ||p-q||²_L²/(2m).                    (5)

If in addition p,q <= M, the same Taylor identity gives the lower bound
||p-q||²_L²/(2M). No assumption p/q symmetric. Let delta_h be Fourier
coefficients of p-q, and split the exact Green norm J into J_<=K and
J_>K for integer K>=1. Parseval and the native eigenvalues give

    D_KL(p||q) <= (pi² K²/m) J_<=K
                      + (1/(2m)) sum_(|h|>K)|delta_h|². (6)

The right side includes ALL unresolved high-frequency L² mass; it is not
free to replace that term with the small Green tail. If delta is strictly
band-limited, this is a finite aperture two-sided comparison with (1).
Similarly if p,q<=M then KL>=pi² J/M. Both bounds require the stated
density assumptions; (1) is stronger in general scope.

Countermodel to any uniform reverse bound KL<=C J or continuity
KL->0 as J->0, even with fixed upper/lower density bounds: the textbook
circle harmonic family q=1, p_k=1+a cos(2 pi k x), 0<a<1, k positive
integer. All densities obey 1-a<=p_k<=1+a, integral one. The Haar
measure-preserving map x->kx mod1 shows D_KL(p_k||1) is the same strictly
positive number for every k (strict convexity of t log t). The inherited
Green norm is a²/(4 pi² k²), tending to zero. This is a counterexample
to an analytic inequality, not a signal model. This also explains why
finite low-frequency numerical access cannot pay the full information
debt. Even the absolute native bound J(mu,lambda)<=1/6 does not turn the
possibly infinite KL of a singular law into finite entropy.

## RL-04. Nested chronological report tower [PROVED LOCAL]

For a family of lawful chronological reports on the SAME sampled source,
let G_0 subset G_1 subset ... subset G_n, each formed by common refinement
of all reports acquired so far. No arbitrary rearrangement or new
observation is granted. Set M_k=E[phi(Y)|G_k]. Orthogonal martingale
increments give

    E ||M_n-M_0||² = sum_(k=1)^n E ||M_k-M_(k-1)||².

The chain rule, using a finite nested report bank, similarly sums
I(Y;G_k|G_(k-1)). Termwise (3) certifies each Green increment. Higher-order
interaction is not an independent carrier, but new lawful joint contact
beyond preceding reports. Arbitrary nonnested summaries must be retained
via their realized common refinement, not have their gains added as if
independent. For an increasing countable family, bounded-feature L²
martingale convergence identifies the limiting Green field on the
sigma-algebra generated by that family. For finite target alphabets,
bounded conditional entropy and martingale convergence give the analogous
Shannon limit. This is relative completion, not access to an unrestricted
objective algebra. It neither assumes nor proves that source history is
separated by that family.

An ordinary power spectrum is only a second-order invariant; for real
finite signals time reversal has the same squared Fourier magnitudes,
although chronological marks may differ. Equal spectrum is not equality
of path laws. This explains the necessity of paying the report residual,
not a construction of a communication channel. A static complete marked
history may determine all its deterministic summaries; supplying those
summaries again has zero conditional gain.

## RL-05. Synthetic inference receipts [TESTED MODEL; exact algebra and float descriptions]

`probe.py` uses fixed binary condition-sensor probability models, not
network histories. Both the target labels and the observation paths have
explicit probability laws (equal prior; rational transitions). Target
labels are placed at antipodal circle points only as a declared diagnostic
chart; this is no claim of a canonical geometry on arbitrary labels.
Each enumerated path receives its exact rational joint mass. The count,
initial mark and adjacent-pair summary, and then local triple summary
are nested with the earlier reports. The full path completes the bank.
For each cell, posterior probability is rational; the target Green
stress is exactly one half the square of the posterior change. The
independent direct conditional-Green computation equals each projection
difference exactly, and every joint mass is accounted for. Conditional
Shannon values use ordinary natural-log floating arithmetic and are not
rigorous numerical certificates; theorem (3) supplies the proof.

Controls predeclared in the model code: identical regimes must give zero;
IID histograms must exhaust the posterior; first-order transition counts
with origin must exhaust the first-order law; the second-order path law
requires additional local context, and triples with initial two marks
must suffice for the particular chosen law. The first-order sufficiency
follows by grouping identical factors in its path likelihood; the
second-order sufficiency follows by grouping factors by the preceding
two marks. This is a declared finite model, no inference of native
arithmetic dynamics or actual instrument contact.

Eight observations (256 paths each, exhaustive, natural-log units):

| Fixed model | I(histogram) | I(marked pairs) | I(marked triples) | I(full) |
|---|---:|---:|---:|---:|
| Identical/null | 0 | 0 | 0 | 0 |
| IID | .166038307 | .166038307 | .166038307 | .166038307 |
| First order | .244985933 | .252321688 | .252321688 | .252321688 |
| Second order | .140945197 | .146553665 | .147785559 | .147785559 |

The second-order pair-to-triple increment is .001231894 nats (diagnostic
float), with positive exact rational Green increment (see RESULTS.json),
whose decimal approximation is .000278029; 4 Delta J is approximately
.001112116 nats. The longer ten-observation aperture repeats the check
with a positive triple increment and no full-history residual for this
model; it is a same-law aperture control, not an independent population.
The null and sufficient-summary exact rational zero cases and all local
Pythagoras checks are in dedicated tests. Atomic Green diameter and
sharpness controls separately use exact rational coordinates; KL/J
approaches 4 numerically, and the Taylor proof in RL-01 establishes it.

## RL-06. Applicability and boundary

The earned domain is passive scientific inference from declared, lawful
observations: for example condition monitoring, environmental sensing,
and assessing how much a published aggregate omits. It can inform whether
more history or lawful context is useful. The unit is nats or bits about
a specified target, per observation window; these estimates are not link
throughput, bandwidth or bit-error rate. A satellite image or sensor
report is an analogy for information accumulating over observation time,
not evidence of a physical communication rate. Explicit authenticated
telemetry over approved interfaces is the appropriate application if a
server should deliberately report its state. There is no measured idle
traffic baseline, network protocol model, covert-rate conclusion or
mechanism for avoiding monitoring; those are not established by this
math. The network usability conjecture is not validated.

## Local claim ledger and next lamps

| ID | Verdict / status | Scope / receipt | Next discriminating probe |
|---|---|---|---|
| RL-01 | SURVIVES / PROVED LOCAL | All circle probability pairs, sharp 4 in nats; Jordan/Jensen/Pinsker and two-point Taylor | Other declared carrier metrics; recompute diameter, do not reuse 4 |
| RL-02 | SURVIVES / PROVED LOCAL | Conditional KL and exact inherited Green projection residual; finite native phase injectivity and bounded-energy warning; chain rule | Apply to actual authenticated native finite clock reports, keeping all measured residual mass |
| RL-03 | PRODUCTIVE FAILURE / REFUTED (unrestricted converse); repaired PROVED LOCAL | Fixed positive bounded harmonic counterfamily; finite-band and explicit L²-tail inequality | Establish native source-derived tail bounds instead of assuming band limitation |
| RL-04 | SURVIVES / PROVED LOCAL; universal second-order sufficiency REFUTED | Nested marked acquisition and nonnegative debt; time reversal obstruction; RL-05 second-order model | Compare independently acquired legally marked sensor report families, with full-law holdouts |
| RL-05 | SURVIVES / TESTED MODEL | Fixed synthetic probabilities; exact Green arithmetic, descriptive Shannon floats; null, IID and finite-order controls | New stochastic operating laws and independent implementations, predeclare criteria |
| RL-06 | HYPOTHESIS / UNVERIFIED beyond stated inference domain | No network data or performance measurements | For authorized telemetry, separately measure approved explicit transport's performance; no concealed-channel study |

Obstruction to native sharp two-sided control is a probe/pathway gap for
source-derived tail/density information, and a logical boundary for the
unrestricted converse. Phi-resolved and sigma/source-map-resolved are
not the same: conditional Green norm is exact on the declared circle
law, while an unacquired target coordinate or arithmetic seam remains
unknown. Pi normality, the native transverse chronological coupling,
Collatz, RH, and physical identification all remain OPEN. No existing
ledger entry is promoted by this additive packet.
