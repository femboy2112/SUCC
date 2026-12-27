# PRINCIPIA RIGIDITATIS SPECTRALIS
## Source-visible quotient, three-plus-one carry, and a coupled elliptic response

**Research-only stack on INTERACTIONIS SPECTRALIS #1095.** The
identification of spectral Lambert with oriented J*0 is inherited
with provenance from ES and the December 6 SL-07 construction.
This packet gives a uniform-in-width estimate on an explicitly
transported source-visible *perturbation* metric. It does not claim
a uniform ground gap on the unconstrained original Talisman, a
uniform observation probability, actual autonomous Hamiltonian
dynamics, π normality, or Collatz.

## RS-01 — The kernel really is 3(t+1)+1, with an exact inverse

Fix the IS source chart J<=n<=J+t, t>=1, b=16, q=1/16.
The marked coefficient x_(n,a), a in (1,4,5,6), has
denominator d_(n,a)=8n+a. Set normalized birth weights
y_(j,a)=x_(J+j,a)/d_(J+j,a), j=0,...,t. Let

    A_j = sum_a y_(j,a)
    g_j = (A_j-A_(j+1))/(b-1), j=0,...,t-1.

Here g is the actual computational-Gamma force, NOT the Duck
increment A. The source perturbations keep the native upper-raw
start v_0 fixed (so its variation is zero). The frozen IS
receiver at a nonmoving Green chamber has kernel exactly ker g.

For each age, use ordered native lane labels (1,4,5,6); the
following real Walsh chart is a declared basis, not a claim about
the action of the Klein group on residues:

    W = [ 1  1  1  1
          1  1 -1 -1
          1 -1  1 -1
          1 -1 -1  1 ]
    (A_j, beta_(j,1), beta_(j,2), beta_(j,3)) = W y_j.

W W^T=4I. The three beta channels are orthogonal, zero-sum
within the normalized birth metric. Then

    ker g = (direct sum over j of ker sum_a) + span(common A)
    dim ker g = 3(t+1)+1.

This is a direct sum, not just a dimension count. The complete
non-orthogonal but convenient coordinate tape is

    (g_0,...,g_(t-1); A_0; beta_(j,ell)).
    A_j=A_0-(b-1) sum_(k<j) g_k,
    y_j=W^T (A_j,beta_j)/4,
    x_(J+j,a)=d_(J+j,a) y_(j,a).

Thus the visible force, one aggregate boundary origin and all
three signed lane modes reconstruct EVERY original coefficient
exactly. The tape also keeps all original pole, age, seed, CRT,
winding, and signed source marks. Do not confuse the aggregate
origin A_0 with the native upper-raw seed v_0, which separately
fixes the computational history.

In the normalized birth Euclidean metric the orthogonal
complement is obtained by subtracting mean Abar from A and
setting beta=0. The Pythagorean identity is

    ||y||² = (1/4) sum_j |A_j-Abar|²
             + (1/4)[(t+1)|Abar|²+sum_j ||beta_j||²].

For given g the minimum-norm representative uses
A_0=(b-1)/(t+1) sum_(k=0)^(t-1)(t-k)g_k and beta_j=0.
This choice is not canonical in the unweighted raw coefficient
metric; no claim of such metric invariance. The origin and local
coordinates are retained even when a minimum section is displayed.

### Integral sewing and the author's Collatz lead

The author noticed the exact rewriting 3t+4=3(t+1)+1 and
said "ohai there collatz." Provenance records this lead; it
does not establish a Collatz conjugacy. Over an integral normalized
birth lattice, the simpler coordinates (A_0, successive A
differences, the first three entries y_j at each age) have an
integer-linear inverse: recover A and use the fourth entry
A_j minus the first three. This is a unimodular change of
coordinates for the whole lattice; the original denominator
constraints remain additional marks. For the actual integer
coefficients we clear denominators by their common LCM and carry
that scale and each original denominator.

Walsh is orthogonal over the reals but **not unimodular**:
det W has absolute value 16, since W W^T=4I. Its Smith
invariants are (1,2,2,4): gcd of entries 1, gcd of 2-minors 2,
gcd of 3-minors 4 by adjugate=±4W^T. Therefore any Walsh
tuple on the normalized integer lattice must meet the mod-4
condition W^T w in 4 Z^4; deleting it creates false lattice
points. Over Z_3 and Z_5 the Walsh transform is invertible
(det is a 2-power); over Z_2 it is not. Separately the force
scale b-1=15=3·5 has nonunit valuation at both 3 and 5, so
for cleared integer birth coordinates dividing differences
by 15 requires the actual prime-resolved divisibility data.
The actual lane denominators need not be units at those primes.

These are concrete arithmetic seams, not a new Collatz map.
The number three comes from four lanes minus one sum; any four
lanes give that rank count, even unrelated to BBP or Collatz.
A next lamp is an explicit Oily-Macaroni signed carry map to
these three marked contrast channels that intertwines both
iterations and retains the integral lattice conditions. Mere
dimension agreement cannot promote that identification.

## RS-02 — Exact inverse and the limits of Gamma receiver rigidity

Write u_j for a variation of the actual upper-raw history,
u_0=0, u=(u_1,...,u_t). The force coordinates satisfy

    g_j=b u_j-u_(j+1).
    F_v=-(I-bS_t),  u=F_v^-1 g.

The perturbation of the observed relative angle is
Y u=(u_t-u_j)_(j=0,...,t-1). Y is invertible:
u_t=y_0, u_j=y_0-y_j, j=1,...,t-1. (Here y denotes
relative angles, not the birth weights of RS-01.)

The native ATTENTION row carries p_cemetery and p_self and
t observed positive slots p_i. Set p_* = p_cemetery+p_self.
The restriction of the IS log-tilt covariance is

    C_o = diag(p_o)-p_o p_o^T,
    C_o^-1 = diag(1/p_o)+(1/p_*) 11^T.

Proof by direct multiplication; both frozen anchors have log
derivative zero. Discarding their mass changes the inverse.
Source-derived log tilt slopes at observed slots are
d_i=k'_i/k_i of the angular Green kernel, where k_i>0.
In each moving regular chamber, k'_i=(2r+1)/16-1,
r=cell mod16, is nonzero. The bare receiver form on u is

    L_v=diag(d_i) Y,
    H_F=L_v^T C_o L_v,
    H_F^-1= L_v^-1 C_o^-1 L_v^-T.

This is a literal factorization of IS H_x:
H_x=V^T H_F V, with V mapping original marked coefficients
to anchored upper-raw variations (IS source_chart).
An exact tangent inverse is h_i=dp_i/p_i-
(dp_cemetery+dp_self)/p_* followed by L_v^-1.
Reject a nonconserving probability tangent or inconsistent
anchor proportionality.

There is even a finite same-cell inverse: the new row's odds
against the cemetery give k_i=(p_i/p_cemetery)(prior_cemetery/prior_i).
Decode relative angle using the retained original Green cell
and its known nonzero slope; restore u via Y^-1 and g via F_v.
The two independent anchor slots must agree; reject a move
leaving the declared regular cell. Full marks, including
integer winding and raw phase branch, must be carried. This
does not make the globally periodic compatibility injective.
INTACT prior, source absolute labels, cemetery, and self tilt
are mandatory. The original seed and complementary tape are
still necessary for coefficient inversion.

### Sharp form estimates in native coordinates

The angular kernel is affine in each sixteenth cell. Its tilt
attains min k_min=469/512 at 1/2 and max k_max=597/512 at 0.
Hence 32/597<=|d_i|<=480/469. From Cauchy-Schwarz,

    p_* sum_i p_i |h_i|² <= h^* C_o h <= sum_i p_i |h_i|².

For integer Gamma shape s>=1, normalized Gamma prior pi_i,
p_i>= (k_min/k_max) pi_i and p_*>=p_self >=(1-q)^s
because k_self=k_max. Consequently

    H_F[u] >= (1-q)^s (k_min/k_max)(32/597)^2
                        sum_i pi_i |u_t-u_i|²,
    H_F[u] <= 2(480/469)^2 ||u||².

Both constants are uniform in t in their stated metrics
(the lower bound depends on s). The upper follows
|u_t-u_i|²<=2(|u_t|²+|u_i|²), with i<t and u_0=0.
There is NO positive lower uniform in the unweighted u norm
for Fisher alone: for fixed shape s and t>=2, u_1=1, all
other u=0, gives H_F[u]=d_1² p_1(1-p_1), which tends to
zero as t grows (the prior of age t-1 is a fixed-degree
polynomial times q^(t-1)). This hostile mode works at every
regular chamber. The receiver's local inverse is exact but
can be severely ill-conditioned for old historical directions.

## RS-03 — Native primary differentiation: the missing sewing map

This is the exact bridge, not a fitted map between unrelated
clock spaces. Let P_n be the authentic unwrapped Talisman primary
rail, and A_n=R(8n) the literal BBP force for clock n+1.
The source-tail budget is A_n/(b-1) (Duck source_tail_budget).
The actual computational Gamma upper-raw state is therefore

    v_n=P_n+A_n/(b-1)
       =(P_(n+1)-P_n)/(b-1),

since P_(n+1)=b P_n+A_n. Thus the native upper-raw Gamma
state is the discrete derivative of the Talisman primary rail.
Taking one more shifted difference gives the actual Gamma
force (A_n-A_(n+1))/(b-1). No completed π used, no arbitrary
identification of P with the upper-raw state. The real extra
adjacent force needs the additional vertex at J+t+1; it is
known analytically, not an observed future digit.

For a coefficient intervention x with fixed upper-raw initial
value (variation u_0=0), let p_k be the variation of the
unwrapped primary state P_(J+k). Its seed must co-vary
p_0=-A_0/(b-1) (here A is the *variation* of the aggregate);
do NOT reset the primary seed independently. Exact recurrence
p_(k+1)=b p_k+A_k gives

    u_k=(p_(k+1)-p_k)/(b-1), k=0,...,t,
    z_k=(p_k-p_0)/(b-1)=sum_(j<k) u_j, k=0,...,t+1.

Hence Z:u->z, with z_0=z_1=0 and
(z_(k+1)-z_k)=u_k, is injective. It is independent of the
three local contrasts and aggregate-origin gauge, which
are preserved on the tape (p_0 itself changes with that gauge).
Omitting the last extra vertex kills u=e_t, a genuine visible
mode. This is not a cosmetic extension of the boundary.

The authentic Q force has distinct taps, at offsets 2,3,4,7
with weights 4,2,2,-1/2. The shared offset 4 is the
opposite-signed P tap. The Q-only poles are not silently
substituted by P poles. The entire HG/CG twin ledger, including
5/11 branch, complement, local integer carry, winding, phase
marks and native parent Gamma records, survives. The extra
Q lane marks preserve even the half-coefficient at offset 7.

**Boundary of the coupling.** We take the authentic fixed
midpoint graph H_T of IS and read it on the shared amplitude
z=Z u. The normalization by b-1 and the anchored primary
amplitude are declared response coordinates, justified by the
exact native derivative above. The graph is frozen at the
actual P/Q reference; this is not the Hessian of a moving
phase graph as both rails change, nor an assertion that arbitrary
coefficient interventions satisfy all native admission laws.
Indeed a zero-sum P contrast that changes the shared offset-4
tap can change Q if the opposite tap is moved with it (declared
intervention with Q-only taps fixed), while u=0 remains.
The comparison changes relative holonomy; the graph on the
full moving complement therefore need not descend to a
function of u alone. All complementary data must stay available.

## RS-04 — Uniform coercivity on the transported source-visible quotient

With the same unnormalized finite H_T as IS, define

    E_T[u]=<Z u, H_T Z u>,
    E_joint[u]=H_F[u]+E_T[u].

The unit relative coefficient is a normalization choice, not an
inferred physical unit. Any fixed positive coefficient of E_T
gives the same type of lower bound after scaling. H_F is the
Fisher form, not the source Hessian of log Z; H_T is a
quadratic common receiver, not an observed physical Hamiltonian.

**Theorem.** For all integers t>=1, J>=|h|>=1, fixed nonzero
integer harmonic h, regular native ATTENTION chamber and
integer shape s>=1, using all open chronological vertices
J,...,J+t+1,

    (7/64) ||u||² <= E_joint[u]
                         <= (5160952172/2227105125) ||u||².

The upper constant is about 2.31734. Bounds independent of
window width, J,h in this range, and Gamma probability shape.
More precise J,h constants below. This is uniform coercivity
in the transported metric ||u||², not in every coordinate metric
or on all unconstrained Talisman graph amplitudes.

**Proof.** In the authentic null representation of IO-01
and SC-01, delta_n=P_n-Q_n=int_0^1 x^(8n) F(x) dx with
F(x)=(2x-x²/2-1)/(4-4x+2x³-x⁴), |F(x)|<=1.
Thus for every n>=J>=1, r>=1,

    |delta_n| <= 1/(8n+1),
    |delta_(n+r)-delta_n|
        <= 1/(8n+1)-1/(8(n+r)+1)
        <= r/(8n²).

Also the first bound on the difference is <=1/(8J+1)
for arbitrarily wide windows. Let theta_ij=π h(delta_j-delta_i).
Using π<4, cos(theta_ij)>=c=1-8 h²/(8J+1)²>7/8 when
J>=|h|. By the exact native two-rail work split,

    E_T[u]=2 sum_(i<j) (q^(j-i)/(j-i))
        [cos(theta_ij)|z_j-z_i|²+
         (1-cos(theta_ij))(|z_i|²+|z_j|²)].

Nearest edges already give

    E_T[u] >= 2 q c sum_k |z_(k+1)-z_k|²
             =2 q c ||u||² >=(7/64)||u||².

This holds even if delta is flat and unconstrained H_T has a
constant zero mode; anchored integration excludes that mode.
It does not contradict IO-04's closing late-shell ground gap
on the full graph Hilbert space. This is a different metric and
subspace. In fact the lower bound comes from the native kinetic
channel, not from rebranding the disappearing holonomy gap.

For the upper, define E_flat=2 sum_edges w_ij |z_j-z_i|².
The telescoping inequality and Cauchy-Schwarz give, for lag r,
sum_i |z_(i+r)-z_i|²<=r²||u||². Put

    R1=sum_(r>=1) r q^r=q/(1-q)²,
    R2=sum_(r>=1) r² q^r=q(1+q)/(1-q)³.

Then E_flat<=2R1||u||².
The off-diagonal correction to E_flat has absolute value
<=sum_edges 2w_ij(1-cos theta)(|z_i|²+|z_j|²).
Use 2(1-cos theta)<=theta² and |z_k|²<=k ||u||²,
with relative index k>=0 anchored at J. The exact null
difference bound gives

    |E_T-E_flat| <= D_(J,h)||u||²,
    D_(J,h)=(h²/4)[
      2(J^-3+1/(2J²)) R1 + (J^-4+1/(3J³)) R2].

Indeed for a lag r the sum of (2k+r)/(J+k)^4 is
<=2 sum_(k>=0)(J+k)^-3 + r sum_(k>=0)(J+k)^-4;
compare decreasing positive terms with their integrals.
All lags are covered by the infinite convergent geometric sums,
not a silent truncation. D_(J,h)=O(h²/J²) uniformly in width.
Thus E_T<= (2R1+D)||u||². For J>=|h|, D <=
(3R1+(4/3)R2)/4. Add the RS-02 upper bound, giving the
stated rational constant. Proof applies to complex linear
extension of the real source metric as well. Done.

The pullback H_T^v=Z^*H_T Z and H_F live on the SAME
declared quotient address chart (actual upper-raw clocks
J+1,...,J+t); retain all graph edge labels separately. Each
exact rational character channel undergoes the congruence, then
the zero-turn channel adds H_F. Joint mixed J*0 jets recover
each coefficient matrix exactly by IS two-sided Vandermonde.
This is a genuine coupling, not equality of the two forms.

### Which quotient metric can be uniform?

There is also a lower bound in force norm because
||g||=||F_v u|| <=(b+1)||u||:

    E_joint >= 7/18496 ||g||².

An upper in that same force norm need not be uniform due to
the b^age amplification of F_v^-1. Nor is there a uniform
lower bound in the normalized birth Euclidean quotient norm
from RS-01: choose u_1=...=u_t=1. Then g=(-1,15,...,15),
A_1,...,A_t form arithmetic progression with slope -225.
Their centered squared sum yields
||[y]||² >=225² t(t²-1)/48. Yet E_joint<=C t.
Hence the ratio can vanish like O(t^-2). This decisive
countermodel prevents promoting a transported-norm theorem to
an unqualified coefficient-space spectral gap. Using a
different metric requires an explicit additional estimate.

## RS-05 — Gamma transport: what descends and what reactivates carry?

On the anchored variation coordinates F_v=-(I-b S_t);
G_s=(I-qS_t)^(-s) commutes with it. The integrated zero-padded
map Z intertwines the shifts:

    Z G_s^(t) = G_s^(t+2) Z.

Therefore on the declared quotient (g or u), forward Gamma can
be transported through the same anchored integration. For
real order s, both G_s and G_-s have operator norm bounded
by (1-q)^(-|s|), uniformly in finite width (absolute binomial
coefficients bounded by those for |s|). Moving coordinates
u_s=G_s u transports both forms by congruence
H^(s)=G_-s^* H G_-s. Hence uniform ellipticity of the
coupled response survives every fixed order, with lower
factor (1-q)^(2|s|) and upper factor (1-q)^(-2|s|).
No fixed bound for growing unbounded order asserted.
Nor is the unnormalized Gamma transformation unitary.

But the original spectral Lambert **coefficient** Gamma on
the extended chart cannot simply be identified with that
quotient action. Two distinct controls prove why.

1. Normalized birth-weight Gamma, applying G_s to each of four
age lanes, commutes with the Walsh contrasts and age-sum map.
However with S unilateral, for the difference g,

    g'_j=(G_s^(t)g)_j - A_0/(b-1) [(s)_(j+1)/(j+1)!] q^(j+1).

This follows from difference(S^r A)=S^(r) difference(A)-
(A_0/(b-1))e_(r-1). All ages r=1,...,t included; origin A_0
is unchanged. A constant A sequence is initially invisible
but emits nonzero force after positive order unless zero.
If the chosen section has A_0=0, the extra term vanishes.
Use a carried origin, not silent reset of the orthogonal
mean section. Order inverse with boundary restores the full tape.

2. The actual IS lane_gamma acts on RAW coefficients x.
Normalize by d_(j,a), then transport from old age l to j
with ratio d_(l,a)/d_(j,a). In Walsh chart the mixer is

    M_(mu,nu)(j,l)=(1/4) sum_a W_(mu,a) W_(nu,a)
                                       d_(l,a)/d_(j,a).

Multiply by Gamma lag coefficient (s)_(j-l) q^(j-l)/(j-l)!,
sum all carried ages. Off-diagonal mixing feeds latent contrasts
back into visible sums. Example: at age 0 choose two lanes
x_a=d_a,x_b=-d_b, so sum of normalized weights is 0; at
age 1 the contribution is s q[d_a/(d_a+8)-d_b/(d_b+8)]
nonzero for s!=0 and d_a!=d_b. This is an exact source
contrast reactivation under raw coefficient Gamma.
It refutes unmarked quotient invariance of the raw operator.
Our code constructs the complete coefficient mixer and verifies
against IS lane_gamma and inverse for signed/fractional orders.
The three latent degrees of freedom and global boundary are
**not disposable null modes** of the full chronological
evolution; their invisibility is receiver- and time-relative.

## RS-06 — Consequences, carry and the next lamp

On the stated frozen carrier the coupled form admits
uniformly controlled response inversion in u coordinates.
But the original source observation map is still only rank t;
local lane carry, aggregate origin, Q complement, absolute
seed, unknown-age cemetery, Green cell and phase windings
cannot be inferred from the compressed quotient. The native
source-selected observer, adaptive bank and authentic
unbounded order dynamics have not been identified with the
declared joint quadratic response. A common-origin rail
shift still preserves the baseline relative holonomy; the
fixed anchor excludes it from our estimate rather than
solving it by fiat. The extra analytic P vertex is not a
free observational sample.

The steepest remaining truth debt: establish a dynamically
lawful comparison from actual selected cofactor histories to
this coercive quotient (without consuming the complementary
carry), then control the *reactivation* of hidden modes
through the true time-dependent raw Gamma order and admission
constraints. One cannot infer selected cancellation by
dropping the very modes that the next Gamma emission can
make observable. New falsifiers: moving Green seams, growing
harmonic h/J, actual complementary tap edits, two clocks
with same quotient but different later emissions, opposite
seed/mean conventions, and lawfully adaptive large-order
history. A surviving uniform source-to-receiver coercivity
criterion in the actual native observer metric would be a
separate theorem. Neither BBP normality nor Collatz follows
from RS-04.

See CLAIMS.md, PROVENANCE.md, VALIDATION.md and receipt.json.
