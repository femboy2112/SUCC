# PRINCIPIA CURVATURAE ARITHMETICAE
## Finite-actuation suspension, signed angular moment rigidity and arithmetic curvature

Research-only child of [HOLONOMIAE ARITHMETICAE #1049](https://github.com/femboy2112/SUCC/pull/1049),
exact parent c2bbe1781bbaa41444a1b13034dbfce7760fb39a,
tree af80b87a648637eec535c80bcddcfa396ea591a1.
No source, historical default, registry, CI or flagship modification.

## 0. Object; four distinct levels of reversibility

The author's finite-actuation/ordered-composite intuition is taken
literally as an observational question: when can angular clocks
retain a chronology and when does the retained chronology move
the selected observer? Keep these claims distinct:

1. An invertible finite-dimensional endpoint with a known force.
2. An invertible *full angular response* with a known sampling window.
3. A compact all-prime carrier with reverse clock and branch data.
4. A selected chronological anti-concentration bound, not an average
   over newly introduced analytic or deck variables.

Use exact AP #1034, CV #1038, DLG #1041, RTP #1047, HA #1049.
See [AP](../principia_aperturae_causalis/MANUSCRIPT.md),
[CV](../principia_cancellationis_volventis/MANUSCRIPT.md),
[DLG](../principia_dualitatis_gammae/MANUSCRIPT.md),
[RTP](../principia_radicum_perturbatarum/MANUSCRIPT.md),
[HA](../principia_holonomiae_arithmeticae/MANUSCRIPT.md).
GCT/negative-order, PB/TURRIS, original BBP twisted boundary, P/Q
talisman conductor and mixed-clock work are ancestral, not replaced.
The registry/audit snapshot is in
[CURRENT_FRONTIER](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md)
and [CLAIM_AUDIT](../../../docs/integration/main_xxxii/CLAIM_AUDIT.md).
The selected point's uniqueness is not its typicality.
This note uses elementary linear ODE transport, DFT, finite-field
two-node Prony reconstruction and affine group arithmetic, not
claims of novel general theory for these classical ingredients.

Notation: b=16, m=b^K-1 for fixed K>=1, Ω_j=W_j+γ_j from
the literal BBP cut in AP. On actual ticks:

    Ω_(j+1)=bΩ_j-f_j,
    W_(j+1)=bW_j+w_j,
    γ_(j+1)=bγ_j-f_j-w_j.

All signed lanes, f_j>=0, plateau zeros, integer decks, signed w,
and zero-origin rule are inherited. Late |f_j|=O(1/j);
0<Ω_j-b^j α=ε_j=O(1/j), α=(b-1)mπ/b (CV/DLG).
The source probes use rational BBP, not numerical π.

## AC-01 — Finite response, co-rotating normalization and its cost

For an underdamped scalar oscillator with real drive F(t),

    x''+2κx'+ω0²x=F,      ω=sqrt(ω0²-κ²)>0,
    z=x+i(x'+κx)/ω,
    z'=-(κ+iω)z+iF/ω.

Thus, writing c=-(κ+iω), a=exp(cτ) on a duration τ,

    z(t+τ)=a z(t)+η,
    η=(i/ω) ∫_0^τ exp(c(τ-u)) F(t+u) du.

The inverse is a^(-1)(z(t+τ)-η). On L such intervals,
z_L=a^L z_0+Σ a^(L-1-r)η_r; no instantaneous actuation is
required. The interaction coordinate exp(-ct)z(t)
integrates the rotated weighted impulse exactly. Inversion
requires both quadratures and the complex weighted forcing
moment, not only the unweighted impulse area. Reverse noise
gain in the endpoint is exp(κ Lτ). Loss of the force or
projection to x alone cannot be repaired by normalization;
distinct drives can have the same endpoint moment.

For a fixed known real nonnegative pulse shape P on [0,τ]
with ∫P=1, its transfer g=∫exp(c(τ-u))P(u)du satisfies

    |g| >= exp(-κτ) cos(ωτ/2) > 0,    0<=ωτ<π.

Proof: rotate the entire integrand by exp(iωτ/2); all angular
phases lie in the closed arc [-ωτ/2,ωτ/2], its real component
is at least cos(ωτ/2) times its modulus. If κ>=0, the modulus
is >= exp(-κτ). Thus a known scalar impulse amplitude can
be recovered from its complex weighted output for a short
pulse, with the displayed error gain bound. Outside this
aperture no unconditional inverse: at κ=0 a uniform pulse
over 2π/ω has g=0. A single endpoint cannot reconstruct an
arbitrary intra-pulse profile. Keep profile/forcing carry.

An exact formal finite-actuation realization of the raw AP
edge is possible with a complex two-quadrature drive. Let
c=(log b+2π i ℓ)/τ, ℓ integer; pick H(0)=0,H(τ)=1
absolutely continuous. Solve

    X'=cX-f_j exp(c(u-τ)) H'(u),
    X(u)=exp(cu)Ω_j - f_j exp(c(u-τ))H(u).

At u=τ, X=bΩ_j-f_j=Ω_(j+1). At the endpoint the inverse
is (Ω_(j+1)+f_j)/b. The phase profile and H may be recorded
as extra coordinates. This is a constructed driven response,
not a derived electromagnetic model; c has positive real
part (radix gain). A passive oscillator needs an external
normalization/gain and appropriately transported forcing.
Arbitrary damping alone does not create the source. This
local raw interpolation does not descend to the full
compact solenoid, as the next theorem proves.

## AC-02 — No same-fibre actuation isotopy; reversible clock suspension

HA's all-prime S=lim_q R/qZ is a compact abelian group.
Let i:R→S send x to every x mod q, and π:S→R/Z its base.
The maps T_f(x)=b x-i(f) are homeomorphisms (HA), since b
is an automorphism on the full inverse limit. Even allowing
arbitrary continuous maps (not only group homomorphisms),
there is NO homotopy S×[0,1]→S from identity to T_f, b≠1.

Proof: assume H(x,0)=x and H(x,1)=T_f(x). The continuous
circle path g(x,t)=π(H(x,t))-π(x) starts at zero. By compactness
and uniform continuity, partition time so each adjacent
increment of g lies in the arc of length <1/2 centered at zero.
Sum the unique real lifts of these small increments to get
a continuous real function L(x) on S with
L(x) mod 1 = (b-1)π(x)-f. On i(R), the continuous expression
L(i(r))-(b-1)r+f is integer-valued, hence constant.
This contradicts boundedness of L on the compact S as
|r|→∞. QED. This proof does not assume an isotopy is linear,
and applies to all integer b≠1 for which the endpoint is
defined. It does not rule out a continuous *individual*
raw leaf trajectory or an enlarged carrier.

Construct the reversible suspension instead. For an actual
finite edge list f_j use the glued chain of copies S×[0,τ],
identifying (x,τ) in cell j with (T_fj(x),0) in cell j+1.
Translation in the interval coordinate gives motion of
arbitrary finite duration on the interior of that chain;
reverse is defined until the initial boundary. For a
two-sided force sequence σ, use the skew homeomorphism
G(σ,x)=(shift σ, b x-i(σ_0)), inverse uses σ_-1, and its
mapping torus (σ,x,τ)~(G(σ,x),0). Translation is a
two-sided suspension flow. Extension to an unknown past
is not presumed native; retain the past/initial boundary.
One clock turn gives the actual affine fold. Finite
covers need the HA higher-cover inverse or original deck;
do not set branch ambiguity to zero. Thus clock, lift,
or equivalent extra structure is mathematically necessary
for a continuous same-endpoint actuation on this carrier.

## AC-03 — Ordered arithmetic holonomy, exact irrational chart and precision

For any nonzero λ, T_p(x)=pλx+1 is invertible. For an
ordered word w=(p1,...,pk), initial x=1, the endpoint is

    X_w(λ)=1+p_k λ+p_k p_(k-1) λ²+...+n λ^k,
    n=Π p_i.

Successive coefficient ratios recover the reversed word,
including repetitions. For fixed transcendental real
0<λ<1, any nonempty word produces a transcendental real,
since a nonconstant integer polynomial at transcendental λ
cannot be algebraic (otherwise λ is algebraic over an
algebraic number field). Different words give different
values and different phases mod 1: a difference cannot be
an integer since its polynomial is nonconstant with
constant coefficient zero. For fixed n=Π p^m_p the prime
word multiplicity is exactly k!/Π m_p!, k=Σ m_p.
Allowing arbitrary ordered factors >=2 gives the union
over lengths, not that same prime-word count. n=1 is
the empty word with constant endpoint (excluded).

Stronger finite-aperture version without a transcendence
oracle: choose Q=b^L>n+1 and λ=1/Q; start x=√2.
Then for any ordered factors of n

    X_w = A_w + (n/Q^k)√2,
    A_w=Σ_(r=0)^(k-1) d_r/Q^r,
    d_0=1, d_r=Π_(i=k-r+1)^k p_i.

Digits d_r are positive integers <Q; they decode by
finite base-Q arithmetic from the rational part in the
quadratic field Q(√2), with the final n restoring p1.
Different lengths have different irrational coefficients;
different same-length words have distinct A. At a fixed
n,k their phase separation in circle distance is at least
Q^(-(k-1)): real differences are multiples of that spacing,
nonzero, and absolute difference <1 because
Σ_(r>=1) n/Q^r=n/(Q-1)<1. For k=1 there is only one
word, so separation is vacuous. Exact recovery of word
from a real/phase measurement for known n,k follows
by nearest code point if error < half this separation.
This gives an explicit finite precision cost, not uniform
precision across composites. Formula in the quadratic
field recovers all word lengths; no claim of globally
uniform separation across n,L.

At constant λ, adjacent swapped p,q have endpoint
difference (q-p)λ times the product of all subsequent
multipliers. The ordered holonomy loop
(T_p T_q)^(-1)(T_q T_p) sends x↦x+(q-p)/(pqλ).
It is nonzero for p≠q. In general F_p(x)=a_p x+c_p has
F_q F_p-F_p F_q=(a_q-1)c_p-(a_p-1)c_q; a common fixed
point makes all maps commute. This is a nontrivial
affine realization of chronological arithmetic curvature,
not a canonical association mandated by n alone.
Neither this design's new irrational seed nor freely
ordered primes is an admissible change to the AP source.

## AC-04 — Native retarded angular slit: reversible in weighted norm

For a native t-window, define a complex multiplier variable z

    R_(j,t)(z)=Σ_(r=0)^(t-1) b^(-r-1) f_(j+r) z^(r+1).
    A_(j,t)(z)=Σ_(k=0)^(t-1) b^k f_(j+t-1-k) z^k.

These are reversed charts: R(z)=z^t A(1/z)/b^t for z≠0,
extended polynomially at 0. A(1)=DLG P(1); the joint
Mellin-angular chart is Σ b^k f_(j+t-1-k) z^k C_k(s),
C_k(s)=(s)_k/k!, no discarded lane. Exact endpoint:

    Ω_j=b^(-t) Ω_(j+t)+R(1).

The proper demodulation retains the endpoint term at
b^(-t)Ω_end, not a freely rotated seed. For z on the unit
circle, define the formal reconstructed complex raw state
Ω_j(z)=b^(-t)Ω_end+R(z). It is a diagnostic chart with a
retained imaginary part; its real projection's integer deck
is recomputed, not held artificially fixed. At selected z=1
it is the exact authentic state.

For any t-th root sampling ζ^l, the indices 1,...,t are
distinct mod t. DFT inversion and Parseval yield

    b^(-r-1) f_(j+r)=(1/t)Σ_l R(ζ^l)ζ^(-l(r+1)),
    (1/t)Σ_l |R(ζ^l)|²=Σ_r b^(-2r-2) |f_(j+r)|².

So the full sampled normalized angular response reconstructs
the entire finite force word (not just the endpoint moment).
The inverse is unitary in the weighted norm; ordinary force
error for the oldest inverse exponent r=t-1 can amplify by
b^t. If intra-edge shape is unknown the sampled word only
recovers edge amplitudes, not the microhistory. Keeping a
single z=1 does not provide this inversion. A different
force with equal weighted sum can match it exactly.

## AC-05 — Uniform angular aperture inertia (including arbitrary per-row phases)

Native f≥0 implies for |z|≤1,

    |R(z)|≤R(1)=ε_j-b^(-t) ε_(j+t)≤ε_j;
    |Ω_j(z)-Ω_j|≤2ε_j=O(1/N), j∈[N,2N).

For the equality use Ω_j=b^jα+ε_j and the exact endpoint;
no asymptotic independence. This holds for every t>=1 and
all unit angles, including different angles/windows per row.
The phase is relative to the retained native endpoint;
discarding the endpoint or winding invalidates the result.

For each row let x_j={Re Ω_j(z_j)} and y_j=γ_j. On a
cofinal aperture Q=b^L=o(N), the circle distance is eventually
<1/Q. Each Q-bin can receive observations from at most three
adjacent old bins; if C_Q(x)=Σ bin counts²/T², split each old
bin into its destinations. Cauchy-Schwarz across the at
most three contributors and Σ split counts²≤(old count)²
give C_Q(x)≤3 C_Q(y); symmetry gives the reverse. Thus

    (1/3) Q C_Q(γ) ≤ Q C_Q(x) ≤ 3 Q C_Q(γ).

By CV and RTP this preserves the selected Q^{o(1)} collision
normality criterion (with the existing seam factors), not
individual digit blocks at seams. For fixed harmonic h,
|S_x(h)-S_γ(h)|≤4π|h|max ε_j. Consequently arbitrary
bounded angular variations of the local force response
cannot manufacture asymptotic selected normality. This is
strictly a real-projection comparison on the same native
boundary. It is neither an average over other source seeds
nor a result for unnormalized forward oscillator output.

## AC-06 — Four angular moments recover the actual two signed birth ticks

Use DLG-05's genuine first pole birth p>max(5,t-1), p∤m,
with a unique literal lane denominator of valuation one
and both edges in the aperture. Write d=k_hi-k_lo>0
for their actual chronological gap, β≠0 in F_p. DLG gives

    [p A(z)]_p=β z^lo-bβ z^hi.

This is a formal rational coefficient reduction, not the
evaluation of a complex irrational modulo p. Define the
angular Euler operator E=z d/dz, and the four rational
numbers M_r=(E^r A)(1), r=0,1,2,3. Then their p-primary
marks m_r=[pM_r]_p satisfy

    m_r=β lo^r-bβ hi^r.
    H_p=m0 m2-m1²=-bβ² (hi-lo)² ≠ 0.             (AC-6)

The last inequality uses 0<d<t≤p, p∤b. In particular
the pair cannot disappear from its signed angular moment
rank even when a specific lower moment degenerates.
Two-node Prony reconstruction (proved here for this input):

    s=(m0 m3-m1 m2)/H_p,
    v=(m1 m3-m2²)/H_p.

Directly m_(r+2)=s m_(r+1)-v m_r with s=lo+hi,v=lo hi;
solve the two equations since determinant H_p≠0.
The roots of X²-sX+v are lo,hi; their representatives
in [0,t-1] are unique. Order them. Weights are
(hi*m0-m1)/(hi-lo)=β and (m1-lo*m0)/(hi-lo)=-bβ.
Thus the four moments and the prime/aperture identify both
actual chronological edges j+t-1-hi and j+t-1-lo and their
sign relation. The decoder is not given the edge positions
or β. With both weights known up to β there may be simpler
specialized decoders, but no minimality claim is made.

If p is unprotected, valuation one fails, multiple nodes
occur, or t>p, the hypotheses matter. A one-node mutation
has H_p=0, while fake two-node packets can reproduce a rank
two signature. The determinant plus positions is a *local*
certificate under source assumptions, not a primality
test or source-authentication oracle.

### AC-07 — Native angular curvature determinant has squared birth conductor

Set H=M0 M2-M1² over Q. Since a_k=b^k f_(j+t-1-k),

    H=Σ_(k>l) a_k a_l (k-l)² >=0.

This is the unnormalized second angular moment variance,
computed from the actual nonnegative total forces, not
from independently assigned primary signs. For every fresh
p in AC-06, (p²H) mod p=H_p≠0, hence v_p(H)=-2.
If P is the product of the distinct actual fresh primes,
then P² divides the reduced denominator of H. For a
nonempty packet H>0. This combines an archimedean positive
quantity with a genuinely signed local moment witness.
The doubled exponent is exact; no archimedean separation
lower bound of useful size follows from denominator alone.

There is a native counterfactual swap diagnostic:
exchange the raw f entries of the two birth hits, leaving
all other entries fixed. For A^swap(1)-A(1),

    [p(A^swap(1)-A(1))]_p
      = β (b^d-1)(1+b^(1-d)).

Proof: the difference is (b^hi-b^lo)(f_later-f_earlier).
Substitute [pf_later]=β b^-lo and [pf_earlier]=-bβ b^-hi.
The diagnostic can vanish (e.g. b^d=1 or b^d=-b mod p).
It is therefore weaker than the rank-two witness and is
not used as an unconditional anti-cancellation claim.
The swap is not the authentic history. No new prime
distribution theorem is asserted; DLG's unconditional
local packet and conditional PNT-AP supply remain distinct.

## AC-08 — Chronological affine curvature is invisible to the old fibre

Take an HA common protected odd-prime packet q on actual
I=[N,N+T), and D=lcm denominators Ω_j on I. Then for every
edge within I, D f_j is integral, and D f_j≡0 mod q:
D f_j=b DΩ_j-DΩ_(j+1) and old address transport
a_(j+1)=b a_j mod q. Work in the arithmetic rational chart
where D x can be reduced mod q (denominator coprime to q);
all native row values and affine F_j(x)=b x-f_j and F_j^-1
preserve that domain since q is odd. The address map sends
each affine generator to multiplication by b and each
inverse to b^-1. In particular *every* word in these maps
with total exponent zero acts trivially on the old address.

Yet direct raw curvature is generally nonzero:

    F_k F_j(x)-F_j F_k(x)=(b-1)(f_k-f_j),
    (F_j F_k)^(-1) (F_k F_j)(x)
      =x+(b-1)(f_k-f_j)/b².

All such loops are counterfactual paths, not claims the
native orbit traverses them. Their raw differences are
visible but their old-fibre D-address is exactly unchanged.
This no-go is for the fixed common protected chart, not
for all fresh primes, arbitrary covers, or chronological
windows crossing a new birth. It holds for arbitrary
composition/inversion of the allowed old-window edges.
Changing a delay shape while keeping the same normalized
endpoint edge cannot evade this theorem.

## AC-09 — Selected-fibre transport and the remaining debt

For HA common frame on I let

    F_h(s)=(1/T) Σ_j e(h Ω_j+s a_j/q), e(x)=exp(2πix).

HA gives q^-1 Σ_s |F_h(s)|²=1/T for all integer h.
The selected circle harmonic is F_h(0), not the mean.
For edges wholly inside I, exact

    e(bh Ω_j+bs a_j/q)
       = e(h Ω_(j+1)+s a_(j+1)/q) e(h f_j).

Comparing length T sums, including the two unmatched
endpoint terms, gives for all h,s

    |F_(bh)(bs)-F_h(s)| ≤ 2/T+(2π |h|/T)Σ_(j∈I except last) f_j.

The label dynamics s↦bs preserves zero. AC-08 shows that
all old-window affine curvature loops induce no old-address
translation. Therefore neither finite reversible actuation,
old-fibre frame orthogonality, nor the allowed chronological
commutators by themselves yield mixing from s=0 to s≠0.

More strongly: DLG-08's finite wrong rational seed retains
the entire force polynomial, all these angular moments,
all fresh birth determinants and arbitrary prescribed
finite dyadic marks, while forcing the raw row inside
(0,1) and zero winding. The lock has additional denominator
support and is NOT AP. Old protected p-primary marks are
unchanged; HA's conditional frame can be rebuilt with its
own common D. Thus any proof based solely on a force word
and these birth certificates without authentic origin/deck
coupling also applies to this hostile finite control. This
is a structural obstruction to that proof route, not a
counterexample to π normality.

The next native lamp: a *moving-boundary* old/new chart
intertwiner induced by actual pole entry and the origin
(normalized deck included), with quantitative signed
compensation for the transition of D and its newly admitted
p-primary coordinate. It must actually identify a
nonzero transverse contribution to the selected energy,
not merely reweight all roots or translate an arbitrary
synthetic actuator. Derive and test exact overlap residuals
against the same-force wrong-origin lock before claiming
a selected bound. Actual selected primitive energy
RTP-19/HA remains OPEN; so does the π normality conjecture.

Carry: entire literal f, lanes, plateau, Ω,W,γ,w, seed,
edge and clock direction; force profile/weighted moment,
normalization and quadratures, topological suspension and
initial boundary, finite-cover inverse branch, all angular
Fourier samples and unweighted inverse noise cost;
irrational synthetic chart parameters, multiplicative and
chronological coefficient data; actual prime mark weights,
positions, p restrictions, all untested primes, full H,
swapped diagnostic and zero primary exceptions; old chart
D,q, bank, excluded new conductor, raw loop residual and
selected s=0; endpoint debts and seam floors. No cancellation
of unknown-unknown carry by convention.

## AC-10 — Moving birth boundary: exact three-level innovation quotient

The preceding obstruction motivates moving the chart through
actual conductor admission rather than inventing swaps. For
a fixed native t-window [j,j+t] (now t+1 states), fix a
DLG-05 fresh packet p with earlier/later strict tick e<l,
hi=j+t-1-e, lo=j+t-1-l. Define the demodulated raw
primary (integer representatives are unnecessary)

    c_p(r)=b^(j+t-r) [p Ω_r]_p,  r=j,...,j+t.

Before the earlier edge Ω_r is p-integral. The p-mark of the
raw update gives exactly

    c_p(r+1)-c_p(r)=-b^(j+t-1-r) [p f_r]_p.

Only two right sides are nonzero: +bβ at e, -β at l.
Consequently

    c_p(r)=0,          r<=e
           bβ,         e<r<=l
           (b-1)β,     l<r.                        (AC-10)

All three values are distinct because p>5, p∤b and β≠0.
This is the actual demodulated origin-to-birth profile;
plateaus occupy their correct places. It is independent
of arbitrary sampling angles and is not a free permutation.

Let D1=lcm denominators of every actual raw Ω_r in the
window; v_p(D1)=1 for every such packet p, while p∤D0
for D0=denominator of initial row. The new D1-address
mod p reads (D1/p)[pΩ_r]_p. In the time-normalized
chart the coordinate is therefore (D1/p)c_p(r), a unit
multiple of the intrinsic primary. On an overlapping
old divisor q of D0, the new D1-address reduces to
(D1/D0) times the old D0-address whenever D0Ω_r is integral
(or has denominator coprime to q in the modular chart).
For a common protected old q with no new q-primary
valuation this factor is a unit. If a q-valuation rises,
record that factor and retain the higher primary;
do not assert a bijection in the old modulus. More
generally D0 may be an earlier common chart denominator,
not only the initial denominator, with the same hypothesis.
This is a typed conductor-admission rule, not identification
of old and new raw address vectors without normalization.

For P=product of the fresh packet primes, define a joint
address C(r) mod P by CRT fusion of c_p(r). If packet
empty use P=1 and constant C. For u<v, C(u)=C(v) iff
no marked boundary e+1 or l+1 lies in (u,v]. Proof:
each coordinate moves through three distinct values and
never returns within this window; equality of joint
address requires equality of every coordinate. Hence
joint address fibres are *exactly* contiguous cells
between the distinct chronological boundary ticks.
Let their lengths be ℓ_1,...,ℓ_M, T=t+1, each >=1,
Σℓ_i=T, M=1+#distinct boundaries. For arbitrary
complex weights v_r additive character orthogonality gives

    (1/P) Σ_(s mod P) |Σ_r v_r e(s C(r)/P)|²
        = Σ_cells |Σ_(r in cell) v_r|².             (AC-11)

With |v_r|=1/T this is ≤Σ ℓ_i²/T²≤max ℓ_i/T; for
v_r=1/T equality in the first bound. For arbitrary v,
Cauchy-Schwarz bounds the RHS by (max ℓ_i)Σ|v_r|².
This is an exact Gram conditional projection indexed
by actual fresh prime chronology: no independently
re-sampled clock, first/second hit confusion or hidden
within-cell collision discarded. If all cells singleton,
it becomes an exact tight frame like HA, but no
unconditional asymptotic singleton or max-cell bound is
asserted. For the actual four finite windows, see receipt.

The basis s=0 is still selected. This new character
mean supplies an explicit normalized birth quotient and
a residual cell-length measure; it does not prove
selected-fibre cancellation. A p-integral homogeneous
seed shift has zero normalized p-primary throughout
the window; the DLG wrong-origin control also preserves
this quotient. Thus the next lamp is an origin-sensitive
coupling of the new moving quotient with the inherited
raw selected phases, not more complete frame averages.

Cross-work constraint map. [FORMARUM MOBILIUM FM-01](../../2026-12-23/principia_formarum_mobilium/MOBILIUM.md)
supplies the exact conjugated difference invariant rail
on a finite translation chart. AC-10 similarly derives
an exact conditional projection, but its cells come from
a nonstationary birth history, not a full cyclic subgroup;
no translation commutation imported. AC-06 gives
higher angular derivatives detecting two-node rank;
they are not FM's covariant derivatives on the chart.
[HORIZONTIS HORIZONTUM HH-01](../../2026-12-23/principia_horizontis_horizontum/HORIZONTUM.md)
retains entering/departing horizon contributions and
uncontrolled coherent work: AC-10 explicitly tracks
both ordered impulse hits at the moving boundary,
but no identity between its BBP primaries and the
Pascal signed measure/RH Hilbert form is asserted.
[LOCAL_CONDUCTOR](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md)
and [MIXED_CLOCK](../../2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md)
provide origin-sensitive P/Q carry and binary lag
structure; the fresh-prime projection must be joined to
those selected carries rather than substitute for them.
The present AC-08 no-go makes that distinction necessary.
No sibling branch merged, no hidden shared measure
identification. All stated bridges require the matching
domain; the remaining cross-phase estimate is open.

## AC-11 — Fresh-birth modulation preserves mature temporal flatness, conditionally

Read-only sister snapshots (fetched and inspected by immutable commit):
[MEMORIAE ORIGINIS](https://github.com/femboy2112/SUCC/blob/2f248819ad02e533922803c68c246ba426a3837d/research/2026-12-24/principia_memoriae_originis/MANUSCRIPT.md)
MO-01/05 inherited annihilator and forbidden seed;
[FIBRAE ORIGINIS](https://github.com/femboy2112/SUCC/blob/751d9c7f4edb4da75146e6ac6d6ffba8e7393c44/research/2026-12-24/principia_fibrae_originis/MANUSCRIPT.md)
FO-03/05 persistent packet and resonant absolute mode;
[RESONANTIAE TALISMANIS](https://github.com/femboy2112/SUCC/blob/62d8d0bcb50444533a1154139d06daad229dd312/research/2026-12-24/principia_resonantiae_talismanis/MANUSCRIPT.md)
RT-05, equation RT-10 diagonal/scattering/leakage;
[IMPULSUS ADELICI](https://github.com/femboy2112/SUCC/blob/a35495ffccc1fdd65e026379647059d37767c0f1/research/2026-12-24/principia_impulsus_adelici/README.md)
IA-02/03 native temporal signed fusion and mature primary
spectral flatness; [DEFECTUS ADELICI](https://github.com/femboy2112/SUCC/blob/55f34990600f9307b3a021eda1ab3ccd28b99805/research/2026-12-24/principia_defectus_adelici/README.md)
DA-03/04 mixed-place conditioned reduced order and
complement capacity. Their indices, apertures and weights
are not silently identified with this branch's AP raw rows.

An elementary quantitative adapter for a *same-index*
mature temporal primary and fresh marker is as follows.
On a length-T chronological sequence let α_r be a
unit-modulus old primary phase and assume
max_l |αhat_l|²≤a, with normalized temporal DFT.
Let w_r=e(s C(r)/P) be a unit character of a specified
fresh subset from AC-10, evaluated on those SAME
chronological states; it is piecewise constant on M
contiguous cells (or fewer after restriction to an
ordered subsequence). Define cyclic variation

    V=Σ_(r mod T)|w_(r+1)-w_r|≤2M.

For 0<l<T, d=min(l,T-l), DFT of the cyclic
difference gives

    |what_l| ≤ V/[T |e(l/T)-1|] ≤ V/(4d).
    Σ_l |what_l| ≤ 1+(V/2) H_floor(T/2).

Here H_n=Σ_(k=1)^n 1/k and the inequality
|sin πd/T|≥2d/T holds on [0,T/2]. The zero
mode is bounded by 1, including T=1 (H_0=0).
Since (αw)^hat=αhat*what, exact finite convolution,

    max_l |(αw)^hat_l|²
        ≤ min(1, a [1+(V/2) H_floor(T/2)]²).       (AC-12)

In particular a single fresh prime yields M≤3,V≤6
and a log² T loss in squared peak; B fresh primes
give M≤2B+1. Thus any simultaneous mature old-primary
power saving of the IA-03 type survives a fixed or
sufficiently slowly growing number of demodulated fresh
births, provided the SAME temporal phase and observation
fibre satisfy the peak hypothesis. No independence of
old/new phases is assumed. This is a deterministic
adapter and conditional consequence, not a new application
of IA's subgroup theorem to AP's different indexing.
IA works with persistent J progressions and reference
lag phases, so one must derive the corresponding
birth profile on that same J chart before using its
asymptotic averaged bound. Masks, endpoints and
lost packet weights must also be paid. An arbitrary
complement w=-phase α can align with α; bounded
variation of the specified fresh character is the
actual restriction here. No cap on the complete signed
Gamma complement is inferred.

## AC-12 — Conditional cell projection and why it cannot replace origin scattering

Let T=t+1, uniform counting on native states, P_C the
orthogonal projection onto functions constant on each
AC-10 chronological cell (not the product P of primes).
Its range is exactly the span of characters e(s C/P):
one direction is obvious; for the converse the Fourier
average (1/P)Σ_s e(s(C-c)/P) is the indicator of a cell.
Thus Gram AC-11 is precisely the cell-sum form. For any
two complex fields u,v on the same rows,

    <u,v>=<P_C u,P_C v>+<(1-P_C)u,(1-P_C)v>.

The residual product cannot be dropped unless bounded.
If w_r=e(hΩ_r) is the *actual* selected phase, use
the orthonormal cell indicators u_a=1_cell/sqrt(ℓ_a/T)
and multiplication D_w. Put μ_a=(1/ℓ_a)Σ_cell w_r.
Then

    <u_a,D_w u_b>=δ_ab μ_a,
    ||(1-P_C)D_w u_a||²=1-|μ_a|²,
    |Σ_a (ℓ_a/T) μ_a|² ≤ Σ_a (ℓ_a/T)|μ_a|².

Proof: disjoint supports, normalized projection onto
each constant, then weighted Cauchy-Schwarz. Therefore
this basis has identically ZERO off-diagonal scattering
for every actual phase (or counterfeit). For singleton
cells, leakage is also zero and all |μ_a|=1, regardless
of the selected mean. This is an explicit obstruction
to substituting the local birth-cell basis for RT-10's
nonlocal virtual-age interference basis: even maximal
chronological resolution may certify no selected
cancellation whatsoever. To use RT-10, compute the
actual overlaps between its nonlocal phase columns and
the moving cell projection, plus the signed residual
product; mere rank/fine cells cannot force scattering.

The same-origin MO/FO resonance and the IA/DA
complement-capacity obstruction are compatible with
this result. The testable new route is now: recover
birth edges by AC-06, project with AC-10, pay the
same-index temporal modulation cost of AC-11, then
bound the *actual* mixed origin/complement product
in the remaining sector. Full common-phase pass
requires both within-cell leakage and cross-cell
phase, not a new average or a chosen seed. Status
OPEN for that bound. No changes made to sister branches.
