# PRINCIPIA FORMARUM MOBILIUM — native moving-frame differential vacuum

2026-12-23. Additive research-only child of PRINCIPIA IETUS
BERNOULLIANI #1002, exact head e62f0b686b80aa0f114c9e4601eb9fac9b07850b,
tree 3ae3098f8804b503a39303bede78bbe26eeedfe6.
No changes to main, earlier donors, canonical ledgers or consolidation.

## 0. Contract and provenance

The author's intuition: the causal vacuum rail must remain present
in higher-order moving-frame derivatives, not be identified with the
derivative itself. Formalize the moving frame over actual extruded
prime-clock labels, with complete signed source and invariant kernel
retained. The open cut from JB-05 is native moving-conductor matched
coherence. Target a smaller sufficient upper test than the selected
residual jet norm: resolve the latter into successive transported
conductor descents and derive their higher-order differential
energies and exact invariant rail. No physical quantum or curvature
claim. A moving frame is a lawful coordinate transport on the
actual chart, not an arbitrarily imposed perturbation of pi.

Novel proof steps: exact higher-order covariant differences with
invariant projection, prime-specific repeated-difference
normalization and conductor tomography, conditional descent that
selects a nested frequency coset INSIDE the JB selected depth,
and stronger exact folded-other-axis cap. Lower-depth phase factors
can be excluded from the appropriate descended norm with authentic
periods; uniform analytic error persists at every normalized order.
One descent suffices on a route; conversely normality implies slow
cofinal descent (indeed selected jet norm) by fixed-period Haar
integration, but no native actual decay is proved.
Novelty tax: the finite upper bound strictly improves JB-03;
co-rotation can have maximal selected jet but zero first descent;
higher-order differential moments resolve conductor levels rather
than just recasting energy. The missing asymptotic estimate remains
genuine. Cheapest hostile model: a counterrotating exact character,
a constant invariant added to field, alias of binomial moment at
order p, and partial descent whose lower levels still resonate.
Tests use exact rational Gram paths and independent spectral
moment inversion on finite groups; new authentic ternary depth
and quinary offset holdout. No independent prime resampling.

Pinned dependencies:
- [IETUS JB-01--05](../principia_bernoulli_jet/IETUS.md):
  signed analytic all-order jet, Euler-valuation budget, native
  congruence (5), selected conductor b=A-a, coarse shell exclusion
  and moving-jet tightness obstruction.
- [EXTRUSIO EX-01--04](../principia_extrusionis/EXTRUSIO.md):
  signed real four-corner native source and uniform tail,
  subgroup Green path action, complete cofinal one-axis criterion.
- [VACUUM VC-01--04](../principia_vacui_cofinalis/VACUUM.md):
  native cofinal covering, fixed-target innovation versus
  chronological phase statistics, admissible slow-route quantifiers.
- [BERNOULLI BE-01--05](../principia_bernoulli_euler/BERNOULLI.md):
  normalized Green field, folded/transverse budget, uniform
  lag average, signed trace and coercive window estimate.
- [EULER EC-01--04](../principia_euleri_cyclotomica/EULER.md):
  paired endpoint evaluation and actual affine CRT vacuum.
- [HOROLOGIA HP-02--05](../../2026-12-22/principia_horologii_polorum/HOROLOGIA.md):
  zero-origin primary shell returns and normality/profinite
  product volume.
- [UMBRA UM-01--06](../../2026-12-22/principia_umbrae/UMBRA.md):
  native real-lifted source, signed integer CRT carry, forward/
  shadow transport and native kernel.
- [CAMPUS CL-01/02](../../2026-12-22/principia_campi_latentis/CAMPUS.md):
  conditional Green field; [COGITATIO](../principia_cogitationis/COGITATIO.md)
  knowledge aperture; [PTOLEMAICA](../principia_ptolemaica/PTOLEMAICA.md)
  moving-frequency gate.
- [CUCC](../../../docs/CUCC.md) common marked chronology,
  [METHOD](../../../docs/METHOD.md).
  "Talisman" is the lawful report/completion and phase transport
  on this carrier, not a physical operator. Analytic differential
  order, Fourier harmonic valuation, chart conductor and history
  sides are separately typed.

## FM-01. Exact covariant moving difference and invariant rail [PROVED LOCAL]

Let G be the realized finite product chart (or one cyclic axis
conditional on complement), with uniform counting. For each target
harmonic h set w=e_h(W) from native lag vacuum and r=e_h(R) from
complete signed residual, g=wr=e_h(Z). Multiplication U_w is unitary
on L²(G) and T_s g(x)=g(x+s) is the actual label translation
permutation. Define

    V_s=U_w^* T_s U_w,
    nabla_s=V_s-I,
    nabla_s r(x)=[w(x+s)/w(x)] r(x+s)-r(x).

Thus nabla_s^d=U_w^*(T_s-I)^d U_w for any d>=1; for a sequence
of shifts all covariant differences commute because translations
commute. This is exact, even for an affine phase with varying
offset conditional on other labels. No continuous derivative
of the discrete history assumed. If writing a smooth phase
w=e^(2 pi i omega x) in a separate continuous model gives
d/dx+2 pi i omega, that is an analogy, not the bridge being used.

For a subgroup H of allowed chart translations, let P_H
average over H-cosets, an orthogonal projection, and
Q_H=U_w^* P_H U_w. It projects onto the covariant invariant
rail (common kernel of all nabla_s, s in H). For d>=1 and
uniform group integration of s_1,...,s_d independently
as a REFERENCE SUM over translations of the SAME chart,

    2^-d E ||nabla_(s_d)...nabla_(s_1) r||²
                    = ||r||²-||Q_H r||².               (1)

Proof: E_H (T_s-I)^*(T_s-I)=2(I-P_H) and every translation
commutes with P_H. By induction the average product is
2^d(I-P_H), also valid in Hilbert-valued finite fields.
Raw initial field r need not be independent of the shifts;
shifts index all actual label permutations; no histories
are independently simulated. For full axis H, Q_H r is
w^-1 times the conditional mean of g given the other axis.
It is the matched invariant, not "nothingness."

For r=w^-1, g=1, all positive covariant derivatives vanish,
but ||Q_H r||²=||r||²=1. Adding a constant to g leaves all
positive derivative observations unchanged yet changes
the invariant. A differential-only observer is Ptolemaically
blind to that rail, even at arbitrary order. To retain the
complete field one must keep Q_H r and the relevant complex
differences (or exact source); the energy identity alone
does NOT reconstruct phase or the marked integer/future
lift. A statistical vacuum means matched rail tends to
zero and averaged action saturates; derivative vanishing
can instead mean full invariant coherence.

## FM-02. Repeated same-shift moments and prime conductor tomography [PROVED]

Do not conflate (1)'s product of independently summed
translations with d repetitions of ONE translation.
For a cyclic finite label group Z/p^lambda, p odd,
the Fourier character of exact order m=p^c has raw
repeated-shift differential moment

    Lambda_(m,d) = (1/m) sum_(v mod m) |exp(2 pi i v/m)-1|^(2d)
                 = sum_(|u|<=d, m|u) (-1)^u binom(2d,d+u).  (2)

Derive expansion of (2-z-z^-1)^d or multiply the signed
binomial coefficients of (T-I)^d, then average root
orthogonality. m=1 gives zero, d>=1; m>1 gives positive
Lambda. If d<m, only u=0 survives: central binomial
binom(2d,d). At d=m odd, two aliases u=±m enter with
negative sign, so Lambda_(m,m)=binom(2m,m)-2. Specifically
Lambda_(3,3)=18 not 20; Lambda_(5,5)=250 not 252.
All these are native finite cyclic quotient moments,
not a physical identification of 3 with differential order.

For a Hilbert-valued field g on Z/p^lambda, let P_j
be average over label fibers x mod p^j, P_0 mean, P_lambda=I.
Let e_0=||P_0 g||², e_c=||(P_c-P_(c-1))g||² (mean
normalized L²). Exact Fourier mass by conductor p^c.
Write M_d=E_s||(T_s-I)^d g||². Then

    M_d=sum_(c>=1) Lambda_(p^c,d) e_c,
    S=M_1/2=sum_(c>=1)e_c,
    e_0=||g||²-S.                                     (3)

All positive moments ignore e_0; keep it separately.
Using orders d=p^j, higher c>j have central moment C_d.
Hence triangular inversion

    2 e_j=C_d S-M_d
             -sum_(1<=c<j)(C_d-Lambda_(p^c,d)) e_c.    (4)

The diagonal 2 uses p odd, not a generic even-prime
normalization. This determines every conductor energy
given total energy and these differential moments;
not the complex Fourier coefficients themselves.
Rational direct difference versus independent integer
binomial alias and subgroup energy checks in probe.
Orders grow exponentially at high conductor and
subtractions ill-conditioned numerically; no practical
unbounded-order precision assertion.

A much better conditioned, native short instrument:
on the P_j-projected field, translate by v p^(j-1)
within that quotient (v mod p, complement retained).
Only the depth-j conductor quotient can respond; lower
depths invariant there. With any d>=1,

    Lambda_(p,d)^-1 E_v ||(T_(v p^(j-1))-I)^d P_j g||²
                    = ||P_j g||²-||P_(j-1) g||².       (5)

All nontrivial characters of the p-quotient have the
same moment (2). Hence EVERY order carries the same
normalized differential debit and the conserved lower
rail. The equality uses exact quotient order, not
a small-gap estimate at the full p^lambda carrier.
It is an exact orthogonal ledger for nested moving
frames; high orders are redundant for total energy
at one fixed quotient but their proper normalization
contains the prime alias structure. Summing (5)
telescopes to the retained invariant plus the full
higher-order action. No automatic vacuum from the
telescoping identity.

## FM-03. Native conductor descent inside the selected residual jet

Use complete VC-02 chart, p-axis L_p=p^lambda and
complement x_bar. JB-03 native label congruence:
x_p(t)=x_p(t') mod p^j iff t=t' mod p^j.
Every actual fiber therefore has L_p/p^j ticks and
t fixed mod L_bar p^j. A v p^(j-1) shift in quotient
labels is a permutation on the projected chart;
lift it to actual chart labels by translation there.
Actual chronological sides can wrap or differ in
length: do NOT replace iterated label differences by
equal-length raw n-shifts. All evaluation uses actual
marked endpoints and sums; P_j averages actual fibers.

For lag d=j'-i, vacuum order m=D/gcd(D,d);
A=v_p(m). For h=p^a u, p not divides u, a<A,
resolved w=e_h(W) as function of x_p has conductor
p^b, b=A-a (JB-03). On label Fourier index modulo
p^lambda its frequency nu=p^(lambda-b) times a unit.
The frequency shift U_w maps residual Fourier index k
to k+nu. Therefore for 0<=j<b,

    P_j(wr)=w * projection of r to
             k in -nu + p^(lambda-j)Z mod p^lambda.    (6)

There is an irrelevant modulus-one factor on complement.
The displayed coset lies entirely inside conductor b:
k has valuation lambda-b since j<b. In particular
P_j(wr)=P_j(w D_b r). The retained coset has p^j
members out of p^b-p^(b-1) primitive indices at depth b.
At first descent j=b-1 the fraction of possible indices
is 1/(p-1); it is a COUNT, NOT a universal energy
suppression fraction. At j=0 exactly the matched
frequency -nu remains. This is finer than merely
selecting b's whole innovation norm. In the moving
frame, subtraction of the vacuum conductor exposes a
nested set of lower-conductor rails inside that one depth.

For each valuation band a<A define full primitive
Green field F_a=p^-a phi_p(p^a Z) in the Hilbert target
indexed by u prime to p; phi_p has coefficients
e_u/(sqrt(2)pi|u|). Define

    c_a=p^-2a(1-p^-2)/6,
    C_(a,j)=E||P_j F_a||²
           = p^-2a E Q_p(Law(p^a Z|F_j)),              (7)
    J_a = p^-2a E||D_b phi_p(p^a R)||².

The final notation uses D_b on chart coordinates, not
target harmonic. By (6), for j<b,

    0<=C_(a,0)<=...<=C_(a,b-1)<=J_a<=c_a.

The step C_(a,b) may exceed J_a, as lower residual
conductors transport into the moving depth b. This is
why the first descent cannot be substituted by C_b.
Apply (5) to F_a at every j. It yields exact native
higher-order retention identity

    C_(a,j-1) + Lambda_(p,diff_order)^-1
                E_v ||Delta_(v p^(j-1))^diff_order P_j F_a||²
                 = C_(a,j).                          (8)

Orders d=1,2,p are explicitly evaluated by signed
binomial Gram on actual fully realized subfibers in the
probe, not inferred from the identity alone. All higher
harmonics included through the primitive Bernoulli
kernel rather than a cutoff. Taking multiple differential
orders at the same quotient tests normalization, not
independent evidence of a new asymptotic law. At moving
conductor b the invariant rail descends in successive
higher-order forms as an explicit retained component.

## FM-04. Sharpened native path bound and period-conditioned rails [PROVED LOCAL]

For any integer descent ell>=1 define the retained budget

    V_ell = sum_(a<A) C_(a,max(0,A-a-ell)).

It is nonincreasing in ell>=1, with V_1 <= JET_(p,A)
and V_extreme=sum C_(a,0) once ell>=A. The latter is
exactly the actual matched p-nonfolded conditional energy.
The complement within full nonfolded m includes only
p^A-divisible harmonics NOT divisible by m. Its weight
is exactly

    c_other = (p^-2A-m^-2)/6 >=0                           (9)

since p^A|m. (JB-03 used the looser bound p^-2A/6.)
Therefore for every authentic complete chart

    T_m <= E_Hp <= c_other + V_ell
                    <= c_other+JET_(p,A)
                    <= c_other+V_H(R).                (10)

Here E_Hp is EX-03 averaged remaining energy conditional
on complement. When m=p^A, c_other=0 and the maximal
descent sum equals E_Hp exactly. Bound for A=0 is
trivial. The first descent can be strictly stronger than
selected jet cost: in native-compatible synthetic
p^A vacuum with r=w (co-rotation), full selected jet
is large yet V_1=0 (p odd, factor 2 unit); r=w^-1
(counterrotation) has invariant all the way down.
Choice r character giving g=w^p places coherence one
step lower, so first descent may retain action even when
ultimate matching mostly absent. These are controls,
not alternate authentic BBP data. They demonstrate
the extra localization beyond JB-selected conductor.

Source-specific phase elimination: for a descended
norm C_(a,j), the native shell with period T either
1) T|k -> forward lag vanishes mod 1 or
2) T|M L_bar p^j -> lag is F_j-measurable by JB-04.
Multiplying by the latter measurable circle character
preserves the norm of P_j F_a exactly. To exclude a
factor from BOTH energies in (8) requires the stronger
condition T|M L_bar p^(j-1) (or T|k).
Do not confuse this sufficient return with necessity.
No active source phase erased from the signed exact
matched coefficient; real marked source and shadow
retained from UMBRA/EX-01. Integer and dyadic forward
circle lags vanish for k multiple 16, not real/shadow
information. The projected lifted translation paths
are within the full CRT subfibers, actual times satisfy
the appropriate congruence, all binomial actions use
signed combinations over those actual labels.

Analytic error: complete lag correction Delta_k H_n is
bounded by H_b0 where b0 earliest birth cutoff. Primitive
kernel p^-2a G_p(p^a x) Lipschitz <=p^-a(1+1/p);
for every conditional norm C_(a,j) signed endpoint
error <=2p^-a(1+1/p)H_b0, independently of j and side.
By (8) the normalized action error is at most twice
this bound, independent of differential order d despite
raw binomial coefficients. Summing required valuation
bands gives <=2(p+1)/(p-1)H_b0 for descended energies
and <=4(p+1)/(p-1)H_b0 for normalized action differences.
The native cofinal b0 grows exponentially: exact
analytic error tends to zero without amplifying it by
B^k or high differential order. This transfers
EX-02/JB-04's source precision into the higher moving
frame. Not decay of the active odd-shell coupling.

## FM-05. Cofinal descent criterion and conditional converse

In VC-02 all r, d<=r have A=r-v_p(d)->infinity uniformly
in lag d; c_other<=r²p^-2r/6->0. From (10) and EX-04,
on ANY admissible cofinal chronological route,

    mean V_1->0 ==> mean E_Hp->0 ==> mean T_m->0
            ==> base-16 pi normality.                 (11)

Any fixed ell>=1 (or legally chosen deeper ell)
gives a sufficient criterion similarly. This is a
weaker upper test than requiring all selected jets
to vanish; exact matched rail C_(a,0) remains the
minimal one-axis target. To prove mean V_1->0 it is
sufficient to control every fixed harmonic's descended
conditional mean energy as A moves, by uniform
summability of 1/h² and Euler valuation tails (JB-05).
No inference from fixed finite chart identities to
the moving family. All prefix ticks included by VC-02.

A useful converse, with the *existential slow-schedule*
quantifier, now also follows for the previous selected
JET norm. Suppose pi normal. Fix r (thus finite all
chart parameters and grid labels). Start ticks at fixed
residue mod ML are Haar by HP-05. The chart membership
of F_j is independent of starting phase because of
native congruence; fresh W pattern repeats on each
such progression since B^(ML)=1 modulo each fresh q.
Given Haar seed y=b_n0, lag at distinct t,t' has phase
difference with nonzero INTEGER frequency in y.
For residuals subtract their fixed W difference; this
only gives a unit constant multiplier. Each primitive
nonzero harmonic integrates to zero off the diagonal.
In F_j fiber size L_p/p^j, hence

    E_Haar C_(a,j) = c_a p^j/L_p,
    E_Haar J_a = c_a (p^b-p^(b-1))/L_p,
    E_Haar V_1 <= sum_(a<A) c_a p^(b-1)/L_p.

Because L_p=p^(s_p-a_p), b=s_p-2a_p-v_p(d)-a in
nonfolded bands, p^b/L_p=p^(-a_p-v_p(d)-a).
In VC-02 a_p>=2r+1 for p=3,5, since old bank includes
their depth r period and ord_p B=1. Consequently
the fixed-r Haar expectations of V_1 and JET both
go to zero at least as fast as p^-a_p/6. These are
conditional expectations in the declared Haar seed
reference, NOT actual native rates.

Fixed-r empirical block means equal these limits IF
normality, using HP-05 and continuity of finite Green
kernel on the circle. Choose increasing slow horizons
H'_r >= VC-02 arithmetic horizons and large enough
for the fixed-r convergence errors <=1/r for all N
beyond H'_r. No effective such spectral modulus assumed.
It follows that

    pi normal iff exists admissible slow native route
        with mean first descent V_1->0
    iff exists such route with mean selected JET->0.   (12)

The last equivalence is new in the existential schedule
sense: JB-05 correctly did not assert a pointwise or
arbitrary-route necessity of JET control; co-rotation
shows such necessity is false in general. The reverse
here uses normality ONLY as hypothesis, not an
unconditional estimate. We still lack the forward
source bound on even one route. Distinguish actual
proof step (6),(8)--(10), conditional reverse, and
equivalent criterion from unconditional asymptotic
cancellation, which is OPEN. No claims of physical
coupling or external ontological completeness.

## FM-06. Ledger and next lamp

DISCLOSED: FM-01 all-order covariant invariant/action
identity; FM-02 repeated-order prime alias moments and
triangular conductor inversion, quotient normalization;
FM-03 native exact conductor coset descent and moving
rail ledger; FM-04 tighter upper bound and source
coarse-factor removal with uniform shadow error;
FM-05 cofinal sufficiency and conditional slow-route
converse. OBSERVED: finite exact rational higher
difference Gram equalities, tomography controls and
native new-depth/offset receipts. REFUTED: positive
derivatives alone determine invariant; one repeated
shift has normalization 2^d for all p,d; selected
jet's entire energy must be controlled to bound lower
rail; conductor index count supplies universal energy
decay. DARK/OPEN: native mean first-descent suppression
or weaker matched invariant estimate along one actual
cofinal route. Next lamp: deal with the surviving
source phase on the single congruence coset (6) using
authentic continued prime-shell transport, rather than
higher-order normalization alone. Retain full phase
and signed integer/future carry beyond the scalar
Green ledger; do not equate a lost report distinction
with absence of structure. No RH or quantum claim.
