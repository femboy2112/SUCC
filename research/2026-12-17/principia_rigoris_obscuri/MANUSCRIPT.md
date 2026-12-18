# PRINCIPIA RIGORIS OBSCURI
## Native Gamma-time redshift, complementary stress transport and selected resolved dark-current decay

2026-12-17. Additive child of [HI #951](../principia_interferentiae_holographicae/MANUSCRIPT.md)
at df3f388aa0110e1107ab2f4118dcf653cc45d595. Depends on
AR #950, VA #949, PL #948, PA #947, AS and AQ. No imported
or core material modified. **Full selected unfiltered dark action
and pi normality OPEN.**

**Steelman.** The authentic source might determine a source-time
warp for complementary phase transport rather than an independently
chosen thermal bath. We derive a positive, exact BBP Laplace-time
measure and its Gamma logarithmic-time multiplier, a causal
radix-factorized bright/dark stress recursion including its geometric
seam, a selected bound on the stress transport defect, and a
Gamma-resolved selected dark-current bound. These are source-sensitive
statements on the actual folded marks, not a selected-to-Haar
identification. The original unfiltered selected dark bound
would imply the outstanding full action criterion. It is not
established here. The AR-06 phase-lock control obeys the derived
bounds and still supports unfiltered bias.

## DO-01 — Native source-time measure and Gamma redshift (PROVED)

The literal positive P force from PL is
`r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)`.
Use a=n-7/8, and the positive paired differences with
(d_i,w_i)=(3/8,2),(4/8,1),(5/8,1). Exactly,

    r(n) = (1/8) sum_i w_i (1/a - 1/(a+d_i))
         = integral_0^infty exp(-n s) A(s) ds,
    A(s)=(1/8)exp(7s/8) sum_i w_i (1-exp(-d_i s)).
                                                               (DO-LAP)

A(s)>0 for s>0. It is the literal four-pole force written
as a Laplace integral, without introducing a stochastic source.
Let mu_n(ds)=exp(-n s)A(s) ds/r(n), the normalized POSITIVE
force density. No claim that the actual observer samples s.
Put b_i=a+d_i, r_i=(w_i/8)(1/a-1/b_i), pi_i=r_i/r(n).
The i component of mu_n has density

    a b_i/(b_i-a) (exp(-a s)-exp(-b_i s)), s>=0.

This is exactly the convolution of two exponential densities
with rates a and b_i. In particular the normalized rescaled
source-time u=n s is a mixture of sums of two independent
exponentials with rates a/n, b_i/n, converging to Gamma(2,1).
This mixture is a representation of the deterministic
integral, not evidence of independent random causal marks.

Write kappa=15/64. From A(s)=kappa s+O(s² exp(7s/8))
for all s>=0, rescaling in DO-LAP gives

    r(n)=kappa/n²+O(n^-3),
    || density(n s)-u exp(-u)||_L¹(du)=O(1/n).             (DO-GAMMA)

Indeed the integrated difference before normalization is
O(1/n) after multiplying n²/kappa, by the exponential
moment bound integral u² exp(-(1-7/(8n))u)du. The normalizing
denominator then has the same 1+O(1/n) factor. Alternatively
each component is the convolution of exponential densities
whose rates differ from 1 by O(1/n), and their L¹ difference
is O(1/n) by differentiation and integration in the rate.

There is also an EXACT Gamma scale-mixture representation:
exp(-a s)-exp(-b_i s)=s integral_a^b_i exp(-t s)dt.
Thus mu_n is the mixture of Gamma(2,rate t) densities
t² s exp(-t s), with the normalized mixing weight

    dnu_n(t,i)=w_i t^-2 1_(a<=t<=b_i)dt
                 / sum_j w_j integral_a^b_j v^-2 dv.

Equivalently, as an identity of measures, ns=(n/T)G, where
G has unit-rate Gamma(2) law and T has law nu_n independent
of G in this representation. The logarithmic source-time
warp is EXACTLY the convolution log G+log(n/T), where the
second summand lies in an O(1/n) interval for n>=2.
No independent physical clocks are claimed. This
representation explains the following multiplicative
Gamma Fourier factor without a fitted spectral law.

There is a sharper, exact source-time twist. For real omega
let M_n(omega)=integral (ns)^(i omega) mu_n(ds). Taking the
Mellin transform of DO-LAP with z=1+i omega, then using
a^-z-b^-z=z integral_a^b t^(-z-1)dt, yields

    M_n(omega)=Gamma(2+i omega) *
      [sum_i w_i integral_a^b_i t^-2 (n/t)^(i omega)dt]
      /[sum_i w_i integral_a^b_i t^-2 dt].                 (DO-MELLIN)

This is an exact Gamma factor times a convex phase average,
at every integer n>=1. In particular

    |M_n(omega)| <= |Gamma(2+i omega)|,
    |M_n(omega)-Gamma(2+i omega)|
         <= C |Gamma(2+i omega)| min(1,|omega|/n)
                       for n>=2.

The second estimate follows from |log(n/t)|=O(1/n) on
each interval and |exp(ix)-1|<=min(2,|x|). The reflection
and recurrence formulas give

    |Gamma(2+i omega)|²=(1+omega²) pi omega/sinh(pi omega),

with value 1 at omega=0. Thus logarithmic source-time
frequencies are exponentially suppressed in this actual
force-induced integral, with no fitted profile.

The positive force-tail ledger T_n=sum_(m>=n)r(m) satisfies
T_n-T_(n+1)=r(n), T_n~kappa/n. A natural *defined* logarithmic
force lapse tau_n=-log r(n) obeys tau_n=2 log n-log kappa+
O(1/n); tau_(n+1)-tau_n=2/n+O(1/n²) by the rational pole
formula. This is source redshift in an arithmetic scale,
not a spacetime clock, radiation flux or a derived metric.
The cofactor q_n=r(n)+16a_(n-1)-a_n differs by O(exp(-c n))
using LC; the density and Mellin claim are for the original
positive source, not an invented positive representation of q_n.
The entire original anchor remains in the phase transport below.

## DO-02 — Authentic complementary stress transport (PROVED)

Use the very same AR common-bank label y and corrected PL
phase theta=s z_n(y)-t z_m(y). Write theta'=theta at both
clocks advanced by one. With actual corrected source q,

    theta'=16 theta+delta mod 1,
    delta=(s q_(n+2)-t q_(m+2))/16 = O(B^-2).

All common edits occurred by B, so this is the same
literal delta for every y including the hostile AR-06 mark.
Let A_K(x)=K^-1 sum_(h=0)^(K-1)e(hx), Phi_K=|A_K|² as HI.
Grouping native charge digits exactly gives

    A_(16K)(theta)=A_16(theta) A_K(16 theta).

In the actual next clock, the *compensated* charge vertex is
A_K(theta'-delta), not A_K(theta') with the mark omitted.
The same identity at r consecutive clocks gives a product of
A_16(16^j theta); the source phase correction in clock j
is exactly sum_(l<j)16^(j-1-l) delta_l. This is our
phase-aligned radix bridge derived from the actual chronology.

Define D_K(theta)=L(theta)(1-Phi_K(theta)) (signed dark stress),
L(theta)=1/4-||theta||. Exact refinement and source twist give

    D_(16K)(theta)
     = (1-Phi_16(theta)) L(theta)
       + Phi_16(theta) D_K(theta')
       + Phi_16(theta)(1-Phi_K(theta'))[L(theta)-L(theta')]
       + E_K(theta,theta'),                               (DO-WARD)

    E_K = Phi_16(theta) L(theta)
                    [Phi_K(theta')-Phi_K(16 theta)].

The first term is the record at the new radix cut; the
second is transported complementary stress; the third is
geometric change of the parent kernel. The last term is the
exact phase-rephasing cost, signed. Dropping the third term
is invalid even if delta=0, since L(theta) need not equal
L(16 theta). Similarly a pointwise derivative estimate
Phi_K Lip O(K) times delta does not tend to zero at a fine
aperture K>>B². This is the off-axis stress seam.

The genuine positive norm budget is distinct from signed
stress. Let p_j=Phi_16(16^j theta) and S_0=1,
S_l=prod_(j<l)p_j. Then S_l=Phi_(16^l)(theta), and

    S_l-S_(l+1)=S_l(1-p_l)>=0,
    sum_(l=0)^(N-1) (S_l-S_(l+1))+S_N=1.                (DO-RELEASE)

The first nonbright output can be recorded with its radix
level by retaining product charge registers. Orthogonal
channel norm conservation follows from HI-BUDGET on each
register and the telescoping identity. At each level the
phase 16^j theta is computed by compensating the authentic
accumulated delta; it is NOT the raw next phase. This
causal record is an exact informational release ledger,
not a thermodynamic temperature or evaporation process.
Multiplication by signed L yields stress ledger, which
need not be a positive energy distribution.

For comparison use uncorrected chronological phases at
L steps: P_L=prod_(j<L)Phi_16(theta_j), theta_(j+1)=
16 theta_j+delta_j mod1. Define the winding-retaining
stitched phase theta_* = theta_0 + sum_(j<L)16^(-j-1)delta_j
mod 1, using the actual delta lift. Then
theta_j=16^j theta_* - sum_(j<=i<L)16^(j-i-1)delta_i mod1.
On both clocks in a shell this latter shift is O(B^-2)
uniformly in length. Phi_16 is absolutely Lipschitz
(finite polynomial). Telescoping products in [0,1] gives

    |P_L - Phi_(16^L)(theta_*)| <= C L/B².                (DO-STITCH)

Thus the uncorrected warped sequence is close to a
straight radix bridge on the ENDPOINT-stitched phase,
not generally the original seed phase at very fine
resolution. This is a boundary-word effect of AS-08:
a fine carrier phase coordinate cannot be freely re-centered.

## DO-03 — Selected complementary transport defect and late release

(PROVED selected, uniform across AR label bank.) Choose
Q=floor(B^(3/4)), J,K native powers of 16 with K large,
and restrict to both clocks for which the required
advance remains in the shell. Removing the O(B) boundary
pairs costs O(1/B) in normalized action. HI-04's *contact
count proof*, not merely its Fejer estimate, shows that
for any aperture parameter alpha>=C log B/B, alpha<=1,
the number of time-cut pairs at distance <=
c0 alpha/(64 B²) from ANY center of denominator <=Q
is O(B²(alpha+1/log B)), uniformly in y.

If a circle instrument obeys

    |G(x)| <= min(1,C1/(K²||x||²)),                       (DO-ENV)

then for any location-dependent integer 1<=q<=Q,
the same contact count proves

    B^-2 sum_(n,m,s,t) max_(1<=q<=Q) |G(q theta)|
       = O(1/log B+min(1,(B²/K)^(2/3))).                 (DO-SCREEN)

The reason is ||q theta||=q dist(theta,(1/q)Z/Z).
Off the contact bank it is >=rho, simultaneously for
all q. Balance alpha=max(C log B/B,(B²/K)^(2/3)),
rho=c0 alpha/(64 B²), and use DO-ENV exactly as HI.
This is uniform also for instruments chosen per pair
satisfying one absolute envelope (and a phase factor
e(h theta) of modulus one with arbitrary integer h).
For K=16^ceil(log_16(B² log² B)) the bound is O(1/log B).

Apply DO-SCREEN to Phi_K(16 theta) (16<=Q eventually),
and HI-SELECT to Phi_K(theta') on the advanced pairs.
Hence on the literal source y=0, and uniformly in y,

    B^-2 sum |E_K| = O(1/log B).

This proves SELECTED decay of the complementary stress
TRANSPORT DEFECT, despite its uncontrolled individual
Lipschitz estimate. With normalized historical exposures
w_nm=(2B-max(n,m))/B³<=1/B², the same holds in the
absolute weighted sum. In DO-WARD one may replace
L(theta') by L(16 theta) in the geometric seam bracket
with O(B^-2) extra error in normalized stress. The
seam itself and first-cut record are not proved small.

A further aperture-rigidity corollary concerns the original,
unfiltered dark stress, without a Gamma multiplier. Put
K0 at this fine resolution. Every choice of K>=K0,
including a different K per time-cut pair, has the SAME
envelope min(1,1/(4 K0²||theta||²)). Hence

    sum w_nm sup_(J,K>=K0) |D_J(theta)-D_K(theta)|
      <= (1/2)sum w_nm min(1,1/(4 K0²||theta||²))
      = O(1/log B).                                      (DO-STABLE)

Only allowed apertures on the carrier need be considered;
the envelope even holds for arbitrary integer apertures.
Equivalently each fine unfiltered dark action differs from
the original full signed action by O(1/log B), uniformly
in pair-dependent resolution. A limit proof therefore
cannot be manufactured by choosing a slightly different
horizon cutoff. This is rigidity of the dark stress, not
decay of its common asymptotic value.

For DO-RELEASE choose l with 16^l=K at the same fine
resolution. The entire L-weighted late record after
level l is absolutely dominated by (1/4)S_l, hence its
normalized selected current is O(1/log B), for any
length of further compensation. No estimate of the
early dark record follows. For the uncorrected path,
DO-STITCH alone gives a small difference from the
terminal-stitched gate, not a bound for that gate;
do not apply HI contact count to arbitrary shifted
theta_* as if its chronology were still the same.

## DO-04 — Source-induced Gamma charge bridge and resolved dark current

(PROVED selected in declared readout.) DO-01 gives a
canonical positive mixture of two exponential clocks per
pole pair. Use it to prepare a *declared charge readout*,
not to alter the BBP force. At a source clock N>=2,
take each exponential time multiplied by NK and rounded
down separately to a nonnegative integer, and add the
two resulting Weyl charge indices. For pole i the
indices are geometric with ratios
rho_a=exp(-a/(NK)), rho_b=exp(-b_i/(NK)),
a=N-7/8, b_i=a+d_i. Their exact normalized
character factor at a phase x is

    G_(N,K)(x)=sum_i pi_i
      [(1-rho_a)/(1-rho_a e(x))]
      [(1-rho_b)/(1-rho_b e(x))].                         (DO-PACKET)

This is computed by summing the two geometric series,
not postulating an unrelated Gamma spectral source.
Equivalently prepare a coherent register with amplitude
sqrt of its charge weights (including the pole mark),
apply controlled authentic Weyl loops, and sandwich
against the same prepared ket. The resulting amplitude
is DO-PACKET. The positive weights come solely from
DO-LAP; scale K, separate rounding and register preparation
are choices of the resolving instrument. This construction
is not a statement that the BBP source physically emits
geometric-distributed charges. Fold all integer charge
indices modulo the actual terminal lifted conductor
D_(2B); on the authentic rational phases the character
factor is unchanged, so a finite coherent instrument
suffices. Complementary output channels can be retained
and completed unitarily as in HI.

For N>=2, 0<a/N,b_i/N<=1, rho>=exp(-1), and
1-rho<=1/K. Since
|1-rho e(x)|²=(1-rho)²+4rho sin²(pi x),
each geometric amplitude is <=min(1,sqrt(e)/(4K||x||)).
The product and convex sum satisfy DO-ENV with C1=1
(using e<16). In the continuum limit the two geometric
charges divided by K approach the same source-time
variable Ns, whose limit is Gamma(2,1). The Gamma factor
in DO-MELLIN is exact at finite N; DO-PACKET is a
separate discretization of the same source measure in
a declared arithmetic basis, not identical to DO-MELLIN.

Define the dark resolved current on actual time-cut pairs
using D_J(theta) (arbitrary dark aperture J) and any
fixed mask, integer h, 1<=q<=Q, possibly pair-dependent:

    C_(J,K) = sum_(n,m,s,t) w_nm D_J(theta) e(h theta)
                            G_(N,K)(q theta),            (DO-CURRENT)

where N can be n+2, m+2 or any clock >=2, possibly chosen
per pair. A physically motivated signed-drift readout may
combine the two positive force packets of the two legs with
weights proportional to s r(n+2),t r(m+2); its envelope is
the same by convexity. It is not valid to normalize a
signed drift through its possible zero. Do not rewrite
the original dark action using this packet without a
reconstruction/remainder estimate.

Because |D_J|<=1/4, |e|=1 and every G obeys DO-ENV,
DO-SCREEN proves the absolute selected bound

    sum w_nm |D_J(theta) G_(N,K)(q theta)| =
           O(1/log B),                                   (DO-DARK)

at the stated fine resolution. This is true even for
arbitrary J and q/h choice, on the actual literal BBP
marks without historical averaging or altering their
source, and uniformly on AR common-label histories.
This is a Gamma-RESOLVED dark-current cancellation
bound, stronger than a signed estimate for the specified
readout. It does NOT establish the disappearance of
the unfiltered current sum w_nm D_J(theta).

Independently the exact source log-time twist yields
an exponentially small uniformly bounded frequency
resolved current when omega->infinity:
multiply any normalized bounded shell stress by
M_N(omega), then its absolute value is O(|Gamma(2+i
omega)|) by DO-MELLIN. The Mellin modulation, like
DO-PACKET, is not an original signed-stress identity.

## DO-05 — Crucible: what remains on the horizon (PROVED obstruction)

Take the exact-zero-seeded AR-06 common force shadow y_B.
It retains every canonical anchor and exact P-Q null,
and for n>=B its q/delta sequence coincides with the
literal source. HI shows its unfiltered dark action
(with fine J) has positive liminf: full action liminf
>=4/[3(log 16)^3], while its bright action ->0.
All of DO-03 and DO-04 nevertheless hold on this very
same mark. Also DO-01's intrinsic positive BBP source
shape is unchanged on this post-B shell. The warp and
resolved dark decay cannot alone exclude a macroscopic
unfiltered dark component, even under authentic local
force chronology. Its early force-excitation passport
fails; this is not a counterexample to normality.

For every B the identity
D_J = D_J G_(N,K) + D_J(1-G_(N,K)) holds (complex
signed decomposition, not a probability split). Thus the
selected normalized remainder carries any unpaid stress,
even if DO-DARK holds. Equivalently by HI-TOP only full
active-prime interaction terms of the unfiltered signed
action can survive asymptotically. Neither phase
filtering, a Gamma envelope, nor a change of observer
clock pays the global selected origin. The true
winding closure and full force passport are necessary.

Next falsification target: prove a genuinely source-
sensitive bound on the unfiltered dark action (or the
full active differential) using the zero-seeded global
integer endpoint word of AS-08. It must distinguish
AR-06 and TR-06. For normality no physical assumptions,
postselection, dephasing or arbitrary source-weighting
may replace that estimate.

## DO-06 — Hawking/ER=EPR analogy: stated boundary

Hawking's *Particle Creation by Black Holes*, Commun.
Math. Phys. 43 (1975), pp. 199–220, derives a Gamma
function in the asymptotic Fourier/Bogoliubov amplitudes
from the logarithmic phase relation near a collapsing
horizon (see eqs. 2.18–2.20).
https://www.ift.uam-csic.es/sites/default/files/Hawking%20Particle%20Creation.pdf
Our Mellin Gamma arises independently from the analytic
positive four-pole source and a two-exponential causal
time integral. The absolute frequencies, physical
surface gravity, vacuum and thermal distribution in
Hawking's calculation have not been identified with
these arithmetic variables. DO-MELLIN's Gamma(2+i
omega) does not equal a Hawking spectrum by itself.
Coordinate redshift of signals from an infalling
observer and semiclassical Hawking radiation are
distinct effects; no identification of radiation with
the specific observer's rejected records is proved.

HI's Choi/isometric ER/EPR-shaped algebra remains
valid for each new controlled register and its retained
complement, with full norm/information conservation.
This is an arithmetic encoding analogy, not a
Lorentzian connection or a traversable bridge proof.
See HI-05 for Maldacena–Susskind and Gao–Jafferis–Wall.

**Ledger.** DO-01 exact force Gamma factor PROVED.
DO-02 exact complementary warped transport and release
PROVED. DO-03 selected transport defect and late record
decay PROVED. DO-04 selected Gamma-resolved dark current
PROVED in declared readout. DO-05 refutes inferring
unfiltered cancellation from those alone. Literal
unfiltered selected dark bound and normality OPEN.
No RH, Collatz, physical EHHS or Hawking proof.
