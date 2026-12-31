# PRINCIPIA DYNAMICES PONTIUM
## EHHS: equations of motion, reversible information transport, and the virtual-field aperture

Additive child of #1204 HORIZONTUM GEMINORUM, parent commit
265bdcb7928231e8804c3e0daaf8691cd8ce4044. We keep the entire N-encoded
J*0 mark and payload rail, native Gamma force/phase, PP affine
histories, raw/completed Riemann–Zappa atlases and all chronology
debt. New finite dynamical laws are disclosed below. These are
equations for defined arithmetic/quantum-information encodings,
not equations of Einstein gravity or a proof of Collatz.

**Target.** Distinguish three clocks: native Gamma raw conductor births;
paid arithmetic digit/observation refinements; fixed-source PP or BBP
report time. They need not equal one another. Build a lawful reversible
transport from marked source histories, evaluate its boundary geometry,
and identify the exact missing observable when an observer sees only
a virtual-field quotient. No ensemble may substitute for the actual
fixed-source population.

**Steelman.** Leah's proposed observational virtual-field carrier can
be a quotient of the full integer/history carrier. A frame need not
expose the information its dynamics use. **Crucible:** do identical
visible reports force identical future reports? Are hidden endpoint
possibilities quantitatively controlled? Does an entanglement change
remain explainable by a reversible mechanism with explicit resources?
**Verdict:** no universal projected closure, exact finite ambiguity
dimension, and an explicit report-controlled coherent lift. Native
fixed-source global rigidity is still a different question.

## DP-01 — Carry bridge equation of motion on the coherent Gamma reference

Fluxus gave a two-bit innovation kernel at odd radix 3, with transition
matrix K=((2/3,1/3),(1/3,2/3)) in each coordinate. The two-bit
carry state is (a,a+b) for bits a,b; all digit sums and carry paths
are retained. In each Smith coordinate and for a positive paid gap g,
set q_g=3^(-g), p_g=((1+q_g)/2,(1-q_g)/2).

One more paid digit convolves the binary law with K. Therefore

    q_(g+1) = q_g/3
    p_(g+1) = p_g K
    r_g = exp(-epsilon_g) = (1-q_g)/(1+q_g)
    r_(g+1) = (1+2*r_g)/(2+r_g).

This last fractional-linear update is a closed discrete modular
equation of motion. It follows by algebra, not by estimating a
temperature. The two-bit gap bridge has purity

    P(g) = ((1+q_g^2)/2)^2
    S2(g+1)-S2(g) = 2 log((1+q_g^2)/(1+q_g^2/9)) > 0.

In natural-log units, a continuous interpolation in digit gap t>0
has dq/dt=-log(3)q, d epsilon/dt=-2 log(3)q/(1-q^2),
and dS2/dt=4 log(3) q^2/(1+q^2). Interpolation is optional;
the discrete statement is exact. The rate tends to zero, and the
two-coordinate entropy saturates at log 4; it does not exhibit
unbounded interior growth. Hartman–Maldacena's physical computation
of time-dependent entanglement in AdS/CFT motivates the question,
but is not the same time variable, state or growth law.

Realization: at finest level ell, independently prepare a uniform
logical secret and the complete marked native Gamma character
pad. Invert its known character phases before applying the
phase-free affine maps. The natural section (y0,x0,y1,x1,...)
and all actual character birth parent/digit labels invert each
successive birth. The same finest coherent reference supplies
the earlier prefix distributions; no re-sampling of raw BBP
observations. The exact integer census of transitions conditional
on incoming carry reproduces K tensor K. The probe checks whole
finest support at levels 3 and 4, recovering all earlier character
prefix phases and source marks from the same pad. Raw birth times
are retained separately from the gap index. The all-Renyi spectrum
law applies to this phase-corrected tensor; signed ESX phase
generally changes spectra (inherited phase control retained).

## DP-02 — Cut motion and interior growth/merger law

Let one gap g=a+b be split by observing a previously hidden
intermediate carry. The Markov semigroup gives q_g=q_a q_b.
The spectrum of the old joint carry labels is a coarse-graining
of the spectrum of the new full carry labels, by summing over
the intermediate labels. The extra label is genuinely retained,
not reidentified with an earlier variable. Consequently all
Renyi entropies are nondecreasing under this refinement.

For S2 the exact increment is

    log(P(a+b)/(P(a)P(b)))
      = 2 log(2(1+q_a^2 q_b^2)/((1+q_a^2)(1+q_b^2))).

Its log argument exceeds 1 since
2(1+uv)-(1+u)(1+v)=(1-u)(1-v)>0.
Removing the intermediate cut has precisely the inverse increment.
Insertion after the last existing cut introduces a new P(g) factor.
For arbitrary layer partition at two paid levels, take the two
Smith chains separately, obtain ordered cuts and their consecutive
gaps, and retain both complete cut lists. With multiplicities
G_old,G_new, cancellation gives

    Delta S2 = log(product_removed P(g) / product_added P(g)).

This is an exact signed geometric accounting law; the same gap
multiplicity can arise from different absolute cut locations, so
the reduced differential is not sufficient to reconstruct the
history. Cut editing is a change of observed bipartition of the
constructed tensor; appending layers is a declared finest coherent
extension. Neither implies a physical two-sided local unitary
can create entanglement. Local isometries on a fixed partition
leave its Schmidt spectrum unchanged.

## DP-03 — Mark-dependent reversible native transport

Objects: one finite nonempty marked common domain M, with the
full source payload and absolute clocks on the J*0 rail, fixed
modulus q>=1, and two reports A_m,B_m in Z/q. They may be PP carry
labels (four states) or Gamma quotient reports. They are not
assumed i.i.d. Declare the mathematical purification

    |Psi_A> = (1/sqrt(N)) sum_m |m>_L |A_m>_R, N=|M|.

The left basis is an occurrence register (not copies of unknown
arbitrary quantum payload). Its Schmidt spectrum is the exact
A-fibre census n_a/N. Right report is the observational virtual
field; the left record contains the full declared source. This
construction uses equal amplitudes over the chosen finite
marked population as a preparation prescription, not a claim
about its naturally realized physical state.

Given the full source transition, delta_m=(B_m-A_m) mod q.
Let D be its distinct-value message alphabet. On L, compute a
label for delta_m into a clean message via a controlled permutation
(the source table is a declared oracle, no free computation).
Transfer that |D|-dimensional subsystem to R, where controlled
addition changes the report from A_m to B_m. Transfer the same
message back to L and uncompute the label using the unchanged
mark. This is an explicit unitary circuit on the declared
registers (extend basis permutations to unused inputs; the
message-label alphabet can use modular index addition). Signed
unwrapped carry, source table, before/after values, clock and
phase are retained. Its inverse uses the same table and reversed
gates. The N record is not a measurement of a quantum secret.
A source-phase diagonal on marks is a local reversible gauge.

Let J_ab count joint old/new fibre sizes. The exact Schmidt-rank
trace across the operational L/R bipartition is

    rank(A) -> rank(J) -> rank(J) -> rank(B).

Why: (A,delta) and (B,delta) are each in bijection with (A,B) on
support; before/after the message moves the right basis reports
are A, (A,delta), (B,delta), B respectively. Independent
orthogonal mark vectors give the fibre dimensions. In fact
the middle spectra are identical joint weights J_ab/N.
For local phase choices no change to these spectra. The price
is two explicitly moved systems of dimension |D|, not a supply
of fresh Bell pairs. Necessarily rank(B)<=rank(A)|D| and the
reverse inequality also holds. Reuse of the *same* carrier
does not certify independent retained factors. Distinct source
marks are not physical Hilbert tensor factors.

This pays the finite **report-transport** pathway debt of EH-06,
not fixed-source independent physical factor generation. At each
time the report purification is local-isometric to its current
TFD on Schmidt support; the choice of this basis varies with the
fibre. For use in EHHS, encode the two supported registers using
the parent threshold trees, freshly declared local pads when
needed, and explicit decode/re-encode when acting on logical
registers. The full marked Schmidt isometry must retain source
metadata, not discard its orthogonal record. This gives a
composed finite circuit on the declared reports; no unique
unified native Gamma+PP source or physical gate engine derived.

## DP-04 — Riemann–Zappa current is a source term for bridge motion

Let M,S count ordered off-diagonal pairs respectively merging
(A_m!=A_n and B_m=B_n) and splitting (A_m=A_n and B_m!=B_n).
Let P_A,P_B,P_J be the three purities (joint spectrum above).
Then exactly, including diagonal contribution in every purity,

    P_A-P_J = S/N^2
    P_B-P_J = M/N^2
    P_B-P_A = (M-S)/N^2.

The independent proof counts intersections of the two equivalence
relations. Each ordered pair belongs to the same, crossing, or
neither fibre. Define normalized temporal current j=q(M-S)/N^2.
Its lag coefficients retain absolute h=|clock_m-clock_n|, every
pair's two equality flags and the declared chronology exclusion.
The finite time-current Dirichlet function is

    J(s) = q/N^2 sum_{h>=1} h^(-s)(M_h-S_h).

This is the new **time-update** lag operator, not identical to
the inherited RZ **aperture-shell** function. At s=0 it is exactly
j. The complete value is remaining plus excluded, with both signed
coefficients retained. Now the report bridge equation is

    Delta S2 = -log(1+j/(q P_A)) = log(P_A/P_B).

It is not autonomous without the joint marked current. For
von Neumann entropy the exact balance is
H(B)-H(A)=H(B|A)-H(A|B), with conditional probabilities from
J, not from two unrelated epochs.

For the actual RZ dyadic aperture within an epoch, keep cell tags
on the bridge. With C=B/L cells of equal size and all B occurrence
records, the disjoint tagged spectrum is p_(cell,r)=n_(cell,r)/B.
Its purity P_j obeys

    F_j = 2^j C P_j = f_j + D_j,

where f_j is the actual inherited long-lag charge and D_j is the
full ordered diagonal-plus-excluded short-pair debt with the
same normalization. F_j is average cell charge, **not** mean
entropy nor a renormalized long-pair probability. Because dyadic
refinement splits fibres, F_(j+1)>=F_j while P_(j+1)<=P_j.
The exact RZ source equation in the aperture direction is

    Delta S2 = log(2F_j/F_(j+1))
             = log(2F_j/(F_j + Delta f_j + Delta D_j)).

**Native hidden-current example (seed 27, depth 3).** The 41
paid lag-one comparison edges (including the true-merger edge)
have 318 ordered mergers and 318 ordered splits. Both endpoint
purities equal 645/1681, whereas the joint purity is 327/1681;
the exact Schmidt-rank trace is 4 -> 13 -> 13 -> 4. The zero-order
signed current J(0) vanishes, but the h^(-1)-weighted current
J(1)=99373/18403588 is nonzero. Thus unchanged endpoint area
does not imply inactive interior carry evolution; different lag
weights expose a current invisible to the scalar entropy. This
is an observed native finite example, not an asymptotic bias
bound. Recovering joint statistics requires marks or sufficient
additional observables.

Thus both temporal and aperture evolution can be computed in
different native directions without hiding the chronology debt.
The disjoint cell-tagged bridge is a defined coherent report
encoding; actual raw and certified-completed atlases remain
separate. The inherited raw-population nonuniformity is not
erased by this construction.

Native Gamma step: at every actual n->n+1 inside each atlas
cell, raw Q'=16Q+K where K=floor(16R/D+M*force). For completed
quotient Q+c, use K+c'-16c; carry and correction are retained.
These force-derived reports predict the new modular labels
and the joint current. Last cell clock is retained on the
boundary tape. Native PP step: retain both exact odd maps
X=(3x+1)/2^a, Y=(3y+1)/2^b, and signed difference equation
2^min(a,b)(X-Y)=3(x-y)+K. Compute ternary carry reports from
both paid operands, with all high winding and internal sums.
The actual true-merger edge, if present, is in the report tape,
never counted as nonzero correction capacity. The old and
new empirical reports may be nonuniform or unchanged in
purity despite nontrivial joint current. PP n->n+1 and Gamma
n->n+1 refer to different source clocks, no illicit join.

## DP-05 — The EHHS boundary equation of motion

For fixed rooted ternary network, two finite stages with paid
tree dimension d_0,d_1, possibly different boundary regions
and bridge spectra p_0,p_1, let k_t be ordinary cut count,
c_t the crossing indicator, and P_t=sum_s p_(t,s)^2.
The EH-03 theorem supplies the full exact reduced spectra
at each stage, so

    S_alpha(t) = k_t log(d_t) + c_t S_alpha(p_t)
    Delta S2 = log(d_1^k_1/d_0^k_0)
                + log(P_0^c_0/P_1^c_1).

In a fixed authorized central cut with no flat bonds, DP-04
substitutes the actual marked current directly. For c_0=c_1=1
and k fixed, a Gamma code-dimension birth d_1=3d_0 adds k log 3,
plus the source spectrum increment. A boundary routing change
can add/remove ordinary or bridge entropy even if p is fixed.
A fixed-partition physical unitary identification is not
implied; marked report transport provides a particular declared
logical update and its communication cost, whereas geometry
comparison alone is a state-function equality. The probe checks
the full spectra through independent direct amplitude matrices
and brute weighted cuts on 64 pairs of changing boundary cuts;
it also computes native central weight changes with an adequate
finite deck dimension without allocating giant tensor trees.

## DP-06 — Virtual-field observability theorem for Collatz

For positive odd x, let T(x)=(3x+1)/2^a, a=v2(3x+1).
For a realized finite word a_1,...,a_n let A_i=sum_{j<=i} a_j,
A=A_n. The full affine relation is

    2^A_i x_i = 3^i x + C_i,
    C_(i+1)=3C_i+2^A_i, C_0=0.

A terminal exact odd integer x_n and the recorded word
uniquely reconstruct the original and every state by
x_i=(2^a_(i+1) x_(i+1)-1)/3; enforce all positivity,
integrality and exact valuation tests. All signed PP and
Gamma records remain on N. The projection to residues is
not injective and generally not dynamically closed.

**Exact finite cylinder.** For any other positive odd y,
it realizes the same n-letter word iff

    y-x == 0 mod 2^(A+1).

Necessity: subtract the two affine histories; terminal
difference is even, 3^n odd. Sufficiency: set y=x+2^(A+1)h
for an integer h preserving positivity; induction gives
y_i-x_i=3^i 2^(A-A_i+1)h, which is divisible by
2^(a_(i+1)+1) before each step, so valuation unchanged.
This yields an exact cylinder, not just a heuristic.

Fix also the initial bipolar residue report (x mod 2^d,
x mod 3^d), d>=1. By CRT the entire lawful word fibre is
the positive seeds in a progression of period

    L = 2^max(A+1,d) 3^d.

The terminal labels progress by 3^n L/2^A. The ternary
terminal residue mod 3^d is fixed. The dyadic residue
orbit has exactly

    r = 2^min(A,d-1)

members, all realized by nonnegative shifts. Therefore
any lossless decoder predicting the terminal bipolar residue
from initial report and realized word needs side information
with at least r distinguishable states in the worst case.
This bound is sharp: provide the progression index mod r.
It is a finite information cardinality, not a measured
entropy of an actual seed. If uniformly coherently preparing
one representative per terminal residue, one obtains a flat
rank-r report bridge with modular entropy min(A,d-1) log 2,
but uniform preparation is an additional declared convention.
Its uncensored bit capacity increases by
min(A+a,d-1)-min(A,d-1) for a new valuation letter a
and saturates at d-1. This is a potential observable-field
capacity, not evidence for independent fresh entangled pairs.
The **full integer** fibre remains infinite even after this
finite report capacity saturates.

A stronger indistinguishability construction preserves the
entire observed sequence at both moduli, not just its
initial report and letters: take y=x+2^(A+d+1)3^d h,
h>=1. Then every projected bipolar observation and
every letter agrees through time n, but every exact state
is distinct. Example seed x=1, n=6, d=4, shadow stays
indistinguishable at every paid frame yet its terminal is
1889569 instead of 1. This does **not** say that the shadow
never reaches 1 later. Even known imminent convergence of
one seed is not evidence that all members of its projection
arrive together.

Explicit failure of one-step closure: x=1 and
y=1+2^d 3^d with d>=3 share initial bipolar residues and
valuation a=2. But their next dyadic residues differ
by 3*2^(d-2)3^d modulo 2^d. At d=3, seeds 1 and 217
have outputs 1 and 163. Both input reports are (1,1)
mod (8,27); output reports differ dyadically. So even a
valuation-aware finite virtual field has no deterministic
universal next report map. Ternary evolution conditional
on a is closed since 2^a is a unit modulo 3^d. This is a
concrete asymmetry of the two observer frames.

This formalizes Leah's insight as a **relative observability**
claim: full arithmetic data are retained by a faithful
marked lift; their projections may hide exactly the
distinctions needed for the future. It does not establish
that a finite physical observer already possesses a
decodable global proof, that all information needed for
termination has bounded cost, or that the Collatz truth
is supplied by the finite carrier.

## DP-07 — Discrimination, carry budget and next lamp

An autonomous dynamics on the projected report, or on
separate old/increment marginals, is refuted by explicit
controls. For q=2, old=(0,0,1,1) and two delta assignments
(0,0,1,1) vs (0,1,0,1), both marginals match, but new
purities are 1 vs 1/2. Complete marked joint source data
distinguish the alternatives. Independent direct matrices,
integer transition censuses, exhaustive small CRT periods,
actual source reports, and dark-controls test different
parts; shared preparation is a common premise, not
independent physical confirmation.

The inherited PP relative correction budget is retained,
including the capped silent pulses R=4,5,8 with uncensored
4^R vs the same cap 4^4. No proof that these are fresh EPR
factors. Our unitary update reuses its message, and the
virtual aperture tracks distinguishing capacity rather than
accumulated independent entropy. No source-specific
sublinear recharge bound, RZ-R, RO-R, OT-08, Collatz closure,
physical ER=EPR, gravitational equations, thermodynamic
temperature or Hawking dynamics asserted.

**Next lamp:** fixed-origin sequential *decoder cost*: test
whether previous paid marks, active Gamma observations, or
conditional PP carry permit recovering the next required
progression index with strictly less new information than the
worst-case cylinder dimension, uniformly under the original
starting source. Need lawfully coupled source maps and a rank
ledger for independently retained factors. Distinguish
reconstruction with a known terminal exact value from predicting
that terminal. A proof must control the latter without using it
as an oracle. This is an identifiable pathway gap, not a
logical proof of impossibility.

### Conceptual literature (not arithmetic provenance)
- Maldacena & Susskind, Cool horizons for entangled black holes
  (2013), https://arxiv.org/abs/1306.0533
- Hartman & Maldacena, Time Evolution of Entanglement Entropy
  from Black Hole Interiors (2013), https://arxiv.org/abs/1303.1080
- Pastawski et al., Holographic quantum error-correcting codes,
  https://arxiv.org/abs/1503.06237 (parent EHHS context).
