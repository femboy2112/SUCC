# PRINCIPIA IETUS BERNOULLIANI — native prime-resolved Bernoulli jet rigidity

2026-12-23. Additive research-only child of PRINCIPIA EXTRUSIONIS
#1001, head 3009aa5b4d3ec539933c230b72b4f45b175a54b7,
tree 902ddaf6982c06db9f7f7f033cccfb69bea057a7.
No changes to main, canonical ledgers, consolidation or frozen donors.
"Ietus" is a project working title for the jet, not a claim of
historical Latin terminology.

## 0. Hole contract and provenance

Goal: derive source-specific transverse suppression through
prime-resolved derivatives on the extruded native clock volume.
Separate (i) analytic finite-difference order, (ii) Fourier harmonic
p-adic valuation, (iii) native prime-power label depth, and (iv)
the actual chronological cell. These are different variables.
The authentic BBP source must supply all histories and their real
integer/prime marks, including the signed future complement.
Do not treat the Euler product as probability or as a convolution
of independently generated prime states.

Open cut: EX-04 requires mean one-axis path-action saturation.
Weakest precise target is the matched complex coefficients at the
selected chart conductor; sufficient stronger estimate: the
mean selected residual martingale jet energy tends to zero on
one admissible VC-02 cofinal schedule. The idea is to exclude
all but ONE relevant depth per harmonic and use Euler geometric
weights on the remaining valuation bands. New proof steps:
- Exact all-order positive signed analytic jet bound and
  fixed-side asymptotic with a certified remainder;
- exact prime-resolved all-mode Green budget and native
  chronology/label refinement correspondence;
- selected-depth orthogonality cancels every other residual
  depth for each harmonic and improves the BE-03 upper bound;
- authentic period sieve removes coarse forward source shells
  from that selected jet norm exactly, with a uniformly controlled
  signed analytic correction; one-axis sufficient criterion
  and moving-jet obstruction.

Novelty tax: a pure reformulation of normality would not suffice.
This yields a genuinely smaller finite norm than the BE-03 full
residual variance, with exact controls where the former cost is
near maximal yet the selected jet is zero. It identifies the
native selected conductor, protects the other label coordinate,
and excludes actual periodic forward source components. But the
remaining moving jet's cofinal decay is not proved. Even the
smaller norm is only a sufficient bound: residual co-rotation can
occupy the selected jet without the matched coefficient. The
exact matched coefficient remains the weaker open target.
No universal independence, no conjectured proof counted as fact.

Pinned dependencies:
- [EXTRUSIO EX-01--04](../principia_extrusionis/EXTRUSIO.md):
  signed real four-corner source, native double-return sieve,
  positive analytic corner error, one-axis Green action.
- [VACUUM VC-01--04](../principia_vacui_cofinalis/VACUUM.md):
  genuine cofinal complete charts, conditional coercivity,
  normality equivalence and path quantifiers.
- [BERNOULLI BE-01--05](../principia_bernoulli_euler/BERNOULLI.md):
  all-mode Green normalization, folded/transverse split,
  conditional residual variance, signed trace and average bound.
- [EULER EC-01--04](../principia_euleri_cyclotomica/EULER.md):
  paired endpoint phase, native prime periods and affine vacuum
  image, actual CRT product chart, all-active projection.
- [HOROLOGIA HP-02--05](../../2026-12-22/principia_horologii_polorum/HOROLOGIA.md):
  zero-origin forward primary recurrence, binary deck, old
  periods and clock product-volume criterion.
- [UMBRA UM-01--06](../../2026-12-22/principia_umbrae/UMBRA.md):
  full native marked real lift, exact CRT atoms and integer
  carry, shadow kernel and absolute/signed tail.
- [CAMPUS CL-01/02](../../2026-12-22/principia_campi_latentis/CAMPUS.md):
  conditional Green field; [PTOLEMAICA](../principia_ptolemaica/PTOLEMAICA.md)
  finite aperture twin and moving-frequency gate.
- [RELATIO](../../2026-12-22/principia_relationis/RELATIO.md):
  Green/Shannon comparison (no finite empirical-to-Haar KL
  claim). [COGITATIO](../principia_cogitationis/COGITATIO.md):
  unresolved carry; [CUCC](../../../docs/CUCC.md), same marked
  chronology, [METHOD](../../../docs/METHOD.md).

Controls: canonical native exact rational sources and primitive
spectral partitions; synthetic constant/lower-depth/co-rotation/
counterrotation, two-axis folded remainder, moving high-depth
mutation. A separately declared actual p=5 depth/offset holdout.
Exact real analytic polynomial integration independently checks
new estimates. No external pi digits, physical or network law.
Next lamp if OPEN: source-derived upper control on just the
moving selected fine depth (or its weaker matched coefficient),
not on all residual structure.

## JB-01. Analytic all-order signed source jet [PROVED LOCAL]

Use the literal analytic shadow of UM-01,

    H_n=(1/16) integral_0^1 t^(8n) K(t) dt,
    K(t)=(1-t)/[(2-t²)((t-1)²+1)], n>=0.

For d>=0 and positive integer side lengths k_1,...,k_d, use
commuting forward differences Delta_k. Write m_i=8 k_i, and
let J_d(n;k)=(-1)^d Delta_(k_1)...Delta_(k_d) H_n.

    J_d = (1/16) integral t^(8n) (1-t) D(t)^(-1)
                        product_i (1-t^(m_i)) dt.     (1)

Here D(t)=(2-t²)((t-1)²+1). All integrals in this section
are over [0,1]. A zero side yields identically zero if allowed;
for d=0 the empty product is 1. Thus 0<=J_d<=H_n uniformly
for arbitrarily long/moving sides, not just fixed ones.

There is an exact finite-relative-error fixed-side estimate.
Put x=1-t, D=1+2x+2x³-x⁴, so 1<=D<=4 and
0<=1-D^-1<=4x. Also

    0<=1 - (1-t^m)/(m(1-t)) <= (m-1)x/2

by averaging 1-t^j<=j(1-t). Each normalized factor is [0,1];
the product deficit is at most the sum of deficits.
With

    U_d = [product_i m_i /16] * B(8n+1,d+2),
    C_d = 4 + sum_i (m_i-1)/2,

    max(0, U_d [1-C_d(d+2)/(8n+d+3)])
               <= J_d <= min(H_n_upper,U_d).           (2)

B(x,y) here is the beta integral, NOT radix B=16; its value
is (d+1)!/product_(j=1)^(d+2)(8n+j). The relative
remainder comes from B(8n+1,d+3)/B(8n+1,d+2).
No differentiation of an unproved asymptotic series. Hence
for FIXED positive k_i,

    lim_(n->infinity) n^(d+2) J_d
                  = (d+1)! product_i k_i /1024.        (3)

In particular d=2 gives the exact leading 6 k l/1024.
The coefficient 6 comes from the analytic beta jet, not
proof of a special prime-3 dynamics. At n>=c p^r with
fixed sides the rate is O(p^(-(d+2)r)); local geometric
accumulation has factor (1-p^(-(d+2)))^-1, the classical
zeta local Euler factor. For moving cofinal chart sides
use the UNIFORM H_n bound instead, not (3). Both p=3 and
p=5 give such bounds; 3 is not uniquely privileged.
In fact b>=max(3^(2a_3+r),5^(2a_5+r))/8 so the uniform
signed error can be bounded using either fresh axis.

For the forward real lift, the d-corner difference is
sum over all 2^d corners with inclusion/exclusion signs,
and over all native marked source atoms with their actual
causal weights. By commuting differences a shell of
return T in HP-02 vanishes mod 1 whenever any side is
a multiple of T. Dyadic periodic phase also vanishes if
a side is multiple of 16 (n>=2); no integer mark is lost
from the real lift or future shadow. This generalizes EX-02
to higher order. It establishes exact projection zeros
and uniform analytic error, not universal cancellation
of other active prime shells.

## JB-02. Exact Euler-resolved Green budget [PROVED LOCAL]

For any circle probability eta, define Q_p using ONLY
integer Fourier frequencies nonzero and prime to p:

    Q_p(eta)=sum_(p not divides h) |eta_hat(h)|²/(2 pi² h²)
            = J(eta)-p^-2 J(p_*eta).

Here and below circle dilation p_* is multiplication by p.
The p-primitive Green kernel is G_p(x)=B2(x)-p^-2 B2(px).
It is signed as a function, positive definite as a kernel.
By absolute convergence, partition h≠0 by v_p(h)=a:

    J(eta) = sum_(a>=0) p^-2a Q_p((p^a)_*eta).           (4)
    max primitive budget = (1-p^-2)/6,
    budget of valuation a = p^-2a (1-p^-2)/6.
    suffix a>=A = p^-2A J((p^A)_*eta) <= p^-2A/6.

Partitioning simultaneously by v_3 and v_5 gives primitive
kernel B2(x)-3^-2 B2(3x)-5^-2 B2(5x)+15^-2 B2(15x).
Coefficient weights at (a,b) are 3^-2a 5^-2b with
primitive cap (1-3^-2)(1-5^-2)/6. Their full sum is 1/6.
These are genuine Euler-weighted spectral decompositions
of a SINGLE phase law. No sum/product over independently
sampled physical prime clocks. ζ(2)/π²=-2ζ(-1)=1/6 remains
the exact normalization; ζ(-1) analytic continuation, not
an ordinary divergent arithmetic sum.

The finite telescope alone does not imply that any
valuation band has small actual energy. A further geometric
selection from the native clock is essential.

## JB-03. Native prime depth selects a single residual jet [PROVED LOCAL]

Use VC-02 complete CRT cohort at fixed r, shift pair i<j,
d=j-i, k=Md. Each t has an ACTUAL native label x_p on a
uniform coset modulo p^s, normalized as
raw_p=offset_p+g_p x_p, g_p=p^min(a_p,s), x_p in Z/L_p with
L_p=p^max(0,s-a_p), a_p=v_p(B^M-1).
Here x_p refers to the actual starting tick n_t=n0+M(t+i);
offset fixed within the cohort. Complement label x_bar
is the other prime axis. L=L_p L_bar; all realized once.

F_j is the finite report sigma field generated by x_bar
and x_p mod p^j, 0<=j<=log_p L_p. P_j is its conditional
orthogonal projection; D_j=P_j-P_(j-1) its orthogonal
innovation. F_0 reveals only x_bar; F_top knows full grid.
This is NOT the fixed-target observer refinement of VC-01:
the entire chart, source depth and residual field move.

Native congruence fact: in each uniform prime coset,

    x_p(t)=x_p(t') mod p^j iff t=t' mod p^j.             (5)

For j<=log_p L_p use order of B^M modulo p^(a_p+j),
or LTE v_p(B^(M(t-t'))-1)=a_p+v_p(t-t') if t differs.
Degenerate L_p=1 gives only j=0. Therefore F_j conditional
fibers hold x_bar fixed, equivalent to t fixed mod L_bar
and t fixed mod p^j. Actual pair sides along such a fiber
are multiples of M L_bar p^j. No independently shuffled
prime histories; this is a chart permutation on real ticks.

Let Z_t=Delta_k C_(n_t) mod 1, W the actual fresh lag
vacuum, R=Z-W mod 1, keeping the full signed source
partition independently. Write A=max(0,s_p-2a_p-v_p(d)).
Native affine vacuum in the p-label has the form

    W(x)=omega(x_bar)+u_p x_p /p^A mod 1               (6)

when A>0, u_p a unit mod p (the affine offset absorbs
the raw residue coset). A=0 gives constant in x_p.
m is the full native vacuum image order, divisible by p^A.
For a harmonic h=p^a u, p not divides u, a<A, the p-axis
part of e_h(W) is a character of exact order p^b with

    b = A-a.

This character is F_b-measurable and has conditional
mean zero on F_(b-1), because along the p-subgroup it
sums over every p-th root once with equal weights.
It is in the b-th innovation space. Set r_h=e_h(R).
Orthogonality gives the exact one-axis identity

    M_h(x_bar) = E_[x_p|x_bar] e_h(Z)
               = E_[x_p|x_bar] e_h(W) D_b r_h,          (7)
    E|M_h|² <= E||D_b r_h||².                           (8)

The mean and squared norm in (8) are over appropriate
finite labels (D_b r_h is a complex scalar field).
Indeed the inner product with conjugate vacuum character
kills the lower projection, and its measurability kills
everything above b. Conditional Cauchy-Schwarz with
unit modulus yields (8). Thus ALL OTHER depth jets
are absent for that harmonic, irrespective of coupling.
The remaining single jet can still be coherent.

Define the selected band energy (all harmonics, not a cutoff)

    JET_(p,A)(R)=sum_(0<=a<A) p^-2a
       sum_(u!=0,p not divides u)
               E|D_(A-a) e_(p^a u)(R)|²/(2 pi²u²).     (9)

Each inner sum is the difference of primitive conditional
Green energies at F_b and F_(b-1) for (p^a)_*R. It may be
evaluated with the signed periodic Bernoulli kernel G_p,
because projection differences are orthogonal. Each term
is nonnegative, cap<=p^-2a(1-p^-2)/6, and is a subset
of the whole residual variance cost V_H from BE-03:
Parseval/orthogonality across b for each h gives

    JET_(p,A)(R) <= V_H(R)
               = c - E J(Law(R|x_bar)), c=1/6.

Let E_Hp(Z)=E||P_Hp P_perp,m phi(Z)||² be EX-03's one-axis
remaining energy; P_Hp averages the p-axis, preserving
x_bar. All v_p(h)<A harmonics are nonfolded in m, and
ones with v_p(h)>=A contribute at most p^-2A/6. Therefore

    T_m(Z) <= E_Hp(Z)
            <= p^-2A/6 + JET_(p,A)(R)
            <= p^-2A/6 + V_H(R).                       (10)

Actual conditional energy in the v_p(h)<A bands equals
the sum of matched quantities from (7), not necessarily
their selected norm upper bound in (9). In native receipts
the smaller selected bound greatly improves full variance.
If both axes nonfolded, the term p^-2A/6 cannot be
dropped: the other axis can still support modes folded in p.

Controls: on a product chart p=3, order p^A, W=x_p/p^A,
R=pW, any valuation a<A has residual conductor at most
p^(A-a-1), so selected JET=0 even with large V_H. On odd
p, R=W (co-rotation) has selected jet large but matched
coefficient zero; counterrotation R=-W makes matched
energy=JET=(1-p^-2A)/6. These prove strict finite
improvement, also show that (9) is sufficient not
necessary, and disprove mere geometry implying decay.
The counterrotation is not an alternative authentic BBP
history. It also obeys compatible homogeneous endpoint
transport. No quantum mechanism inferred.

## JB-04. Source sieve inside the selected jet [PROVED LOCAL]

The primitive valuation-depth match b=A-a has exact
chronological meaning. F_(b-1) fibers have sides
l=M L_bar p^(b-1) v by (5). For any odd shell with return T,

    T|k       -> its forward lag vanishes;
    T|M L_bar p^(b-1) -> its forward lag is
                            F_(b-1)-measurable.         (11)

This follows from the genuine HP-02 zero-origin periodic
state, not just the completed shadow. All old bank
shells are first-kind. For a selected fresh isolated atom
subtracted from its full shell: on all post-birth ticks
the isolated forward atom has period ord_(p^s)(B) dividing
T, so the modified shell obeys the same sufficient
period. Retain the other fresh atoms in the actual residual.
The full dyadic forward lag is zero since M multiple 16;
integer forward marks have zero circle image. Neither
is removed from the real source/shadow receipt.

Split R_forward into the sum of the vanished shells,
coarse measurable part S, and the remaining finite forward
odd-primary source R_fine **for this b**. Because e_h(S)
is F_(b-1)-measurable with modulus one,

    D_b e_h(R_forward) = e_h(S) D_b e_h(R_fine),
    ||D_b e_h(R_forward)||² = ||D_b e_h(R_fine)||².      (12)

Thus the proven bound (9) is unchanged by coarse source
rotations; they need not be individually random. This is
an actual shell-specific exclusion inside every selected
jet. It is not legal to erase their phase when evaluating
the exact matched coefficient (7) across other contexts.
All remaining marks stay joint, signed, and present in
the real lift. The binary/integer analytic shadow still
appears in the complete signed H. The coarse set depends
on b,h,d and aperture, so no unjustified single global
purification.

A further stratification counts actual paths within a
fixed other-axis fiber of length N=p^lambda=L_p, using
chronological difference index e between t labels
(after dividing out L_bar). For j<lambda,

    fraction with v_p(e)=j = p^-j(1-p^-1).

Exclude the diagonal from these primitive path jets;
its weight is p^-lambda. The second return for a shell
requires u|e with u=T/gcd(T,M L_bar). Conditional on
v_p(e)=j the exact killed fraction is

    [F_N(lcm(u,p^j))-F_N(lcm(u,p^(j+1)))]
                   /[p^-j(1-p^-1)],                   (13)

where F_N(v) is the ordered-pair fraction v|e,
given by EX-02's residue count. If v_p(u)>j, numerator
zero: the shell cannot return on that primitive path jet.
These are counts, NOT bounds on energy of the surviving
sum. For any signed kernel path average, decomposition
over j has geometric weights plus the diagonal; do not
replace signed kernels by absolute magnitudes and assume
they each vanish. Formula (13) and (4) give two distinct
Euler/geometric depth gradings, not a factorization
assumption between them.

Signed analytic shadow negligible even for selected jets:
R-R_forward=Delta_k H_n with magnitude <=H_b0
(b0 earliest native cutoff), from UM-02/EX-02.
Primitive scaled kernel p^-2a G_p(p^a x) has Lipschitz
constant <=p^-a(1+1/p). Difference of one conditional
primitive energy between the two laws is at most
2 p^-a(1+1/p) H_b0 (all pairs). Difference of the
two conditional energies making D_b's norm therefore
<=4 p^-a(1+1/p) H_b0. Sum over a<A:

    |JET(R)-JET(R_forward)| <= 4(p+1)/(p-1) H_b0.       (14)

Uniform in chart sizes, A, lag and frequencies, with no
large-side amplification. In the actual VC-02 cofinal
schedule H_b0 decays exponentially in refinement r.
For path action EX-02 gives sharper signed two-corner
difference; (14) transfers the analytic control to the
new selected innovation bound at all valuation bands.
The cutoff/return-filtered odd forward sum is NOT claimed
small merely because its source terms are large primes.

## JB-05. Cofinal jet sufficiency, quantifiers and remaining gap

For each VC-02 r and pair d<=r, selected p=3 or p=5
has A=r-v_p(d), so min_d A>=r-floor(log_p r) -> infinity.
In particular p^-2A<=r²p^-2r ->0. Taking counting means
of (10) over complete prefix cohorts and shift pairs,
and using EX-04/VC-03 yields

    mean JET_(p,A)(R)->0 on one admissible cofinal route
        ==> mean E_Hp(Z)->0 ==> mean T_m(Z)->0
        ==> J(mu_N)->0 ==> base-16 normality.           (15)

The sufficient estimate concerns just depth b=A-v_p(h)
at each fixed nonzero h. With the Euler bounds on bands
and summability of 1/h², it would suffice for EVERY fixed
h to prove that the mean squared selected D_b e_h(R)
tends to zero (including the condition a<A eventually).
Split any finite harmonic band and bound its complement
by 1/(π² H). The high valuation tail after a>=a0 has
cap p^-2a0/6 uniformly in all chart/lag parameters.
The exact matched coefficient from (7) is a weaker
target; selected norm need not decay in the co-rotation
control. No converse asserting selected norm must
decay is offered. By EX-04 normality does guarantee a
slow cofinal route with one-axis matched energy
vanishing, not necessarily all selected innovations.

Possible next discriminator (strictly sufficient):
uniform mean tightness of the high-depth residual
innovation tails for each fixed h, namely

    lim_(J->infinity) limsup_(N->infinity)
        mean_(C,i,j) sum_(b>J) E |D_b e_h(R)|² = 0.

Then b=A-v_p(h)->infinity uniformly in d implies (15).
For each FIXED chart the sums telescope to <=1; that
alone cannot give uniform tightness for a changing
chart/residual family. Moving counterrotation with
R=-W and A->infinity places the entire primitive
harmonic innovation at b=A; at all fixed lower
resolutions it is absent, but the selected jet never
decays. Thus naive martingale convergence of a single
fixed field is REFUTED as a proof for this moving
native family. The obstruction is actual high-depth
source coupling, not a lack of Hilbert boundedness.

The author's path-to-infinity intuition is exactly in
the mean over all actual prefix charts/lag pairs, not
an exchange of limits with one fixed chart or cherry
picked offsets. Forward source marks, analytic completion,
all unrepresented future forms and integer real lift
are retained along that route. We do not identify
arbitrary ontological unknowns with a measurable scalar.
The native unknown-unknown carry is now localized to
the coherently matched content of specific moving
depths of surviving marked prime-shell history; all
other jets provably cancel against the native character
for that harmonic. It is still not proven that these
selected couplings become small.

## JB-06. Claim ledger and probe verdict

DISCLOSED / proof steps: JB-01 signed all-order analytic
jet and higher return sieve, JB-02 exact Euler valuation
budget, JB-03 depth/conductor selection with positive
sharpened bound, JB-04 native period exclusion, primitive
path counts and uniform shadow error, JB-05 sufficient
conditional cofinal estimate. Inherited elementary Fourier,
p-adic LTE and finite conditional projection facts are
not claimed as original classical theorems.

OBSERVED: exact rational full-spectrum native selected
jet/matched bands at two growing prime charts, independent
analytic integral checks, and hostile/mutation controls.
See RESULTS and VALIDATION. Native test values improve
full residual variance upper bound substantially but
leave positive matched energy, and are finite shared-source
observations only. REFUTED: Euler product forces
independence; coefficient 6 establishes a prime-3
mechanism; finite fixed-chart jet orthogonality implies
moving-depth decay; selected norm is necessary for
cancellation. OPEN: matched native moving conductor
decay or sufficient selected norm tightness, even on one
admissible cofinal schedule; effective spectral rate;
pi normality. Next lamp: on each selected depth
b=A-v_p(h), estimate the signed primitive coefficient
of the surviving odd-primary forward shell sum after
(11)--(12), retaining other-axis conditioning and
Euler weights. No RH/physical quantum claim.
