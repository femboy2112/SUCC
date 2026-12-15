# PRINCIPIA CHEBYSHEVII LIMITIS — real cyclotomic decoder and finite capture
## RN-61–67 | 2026-12-14 | PROVED LOCAL; universal capture OPEN

Author cue: "i summon chebyshev here." Read AGENTS.md, docs/METHOD.md,
[RN-55–60](CYCLOTOMIC_BOUNDARY_RESOLUTION.md),
[RN-46–54](ADELIC_BOUNDARY.md),
[GA-31–34](../../2026-12-13/principia_gandalf/CHEBYSHEV_COLLATZ.md),
and [RO-13–18](../../2026-12-13/principia_rotationis_collatz/CHEBYSHEV_FM.md).
This is the **chronological parity phase**, not RO-13's separate
log-height FM phase. Classical Chebyshev composition, parity
conjugacy and finite polynomial interpolation are inherited.
New combination: real ring reduction, orientation transport,
exact finite Gram/decoder, a residual-to-same-source gate, and
a binary-pole counterfeit of an unrenormalized ternary energy.
No physical quantum interpretation or universal Collatz proof.

### RN-61 — real polynomial tower and cumulative closure factorization

Let theta(n) be the binary chronological phase from the shortened
Collatz journal (DG-122/128, RN-55), z=exp(2 pi i theta(n)),
x=cos(2 pi theta(n)). Below x denotes the
real phase coordinate, not the arithmetic seed n.

For m>=1 put d=2^(m-1), M=3*2^m=6d.
The primitive complex cyclotomic polynomial is z^(2d)-z^d+1.
Dividing by z^d and setting x=(z+z^-1)/2 gives the real polynomial

    P_m(x)=2 T_d(x)-1.

Its degree is d and it has d distinct simple real roots: one
from each conjugate pair of primitive M-th roots. Explicitly,
the nodes are cos((pi/3+2 pi j)/d), j=0,...,d-1. Distinctness
follows because equality of cosines would force j=k mod d or
j+k+1/3=0 mod d, the latter impossible. Every complex
preimage of a node on the unit circle has odd conductor 3
and exact binary order factor 2^m.

By T_2(T_d)=T_(2d)=T_d(T_2),

    P_(m+1)=P_m composed with T_2.

For m>=0 also define C_m(x)=2 T_(2^m)(x)+1. Since
2 T_2(u)+1=(2u+1)(2u-1), telescoping gives

    C_m(x)=(2x+1) product_(j=1)^m P_j(x).                 (1)

This is an exact cumulative terminal-layer factorization.
The factor 2x+1 is the collapsed {1,2} cycle;
P_j=0 is the genuine first-entry layer j. No approximate phase
test is implied. For actual positive arithmetic seeds, their
phase is non-dyadic (eventually constant tapes decode to
0 or -1, neither attainable from positive seeds), and C_m=0
iff the shortened trajectory has entered {1,2} by clock m.

The normalized product H_m=product_(j=1)^m P_j has H_m(1)=1 and

    H_m'(1)=2 sum_(j=0)^(m-1) 4^j=2(4^m-1)/3.

Thus precisely twice GA-31's binary variance occurs as the
endpoint jet of the cumulative first-entry polynomial. This
is an algebraic normalization identity, not a Lyapunov norm
on selected integer trajectories.

### RN-62 — real orientation decoder, exactly one bit retained

On the primitive M-th ring the real projection is invariant
under conjugation. For all odd 2-adic arithmetic seeds with
non-dyadic phase, theta lies in (1/2,1); cosine is strictly
increasing on this half circle. The odd initial mark therefore
selects exactly one of each conjugate pair, and the real
coordinate alone is injective on that restricted ring.
The restricted source condition matters: conjugate phases
decode to even versus odd sources, not identical arithmetic
states. Fractional/negative odd seeds remain in the layer.

For a marked real orbit x_(j+1)=T_2(x_j), let e_j be the
parity of the corresponding shortened arithmetic state.
Since e_j=1 iff sin(2 pi theta_j)<0 and
sin(2t)=2sin(t)cos(t),

    e_(j+1)=e_j XOR 1_{x_j<0}.                            (2)

No primitive D=3 phase meets a dyadic seam or cosine zero.
The update transports the single orientation bit under every
doubling; e_0=1 for an odd source. Thus a real polynomial
orbit and its initial orientation recover the entire
binary journal. At the terminal real fixed point -1/2,
(2) flips parity, correctly distinguishing 1 and 2 instead
of falsely identifying their arithmetic states. Given a
root node and m, use the inherited literal inverse decoder
from the marked cycle port to recover the localized seed,
then check positivity/integrality/source equality. A purely
real coordinate does not supply its arithmetic legality.

### RN-63 — exact Chebyshev Gram, minimal-degree cardinal decoder

On the d distinct real nodes of P_m, take the uniform
counting reference (not a law of an actual selected orbit).
The exact average trace of T_k is

    (1/d) sum_nodes T_k(x) =
       0                  if d does not divide k,
       cos((k/d) pi/3)    otherwise.

This follows from summing exp(i k (pi/3+2 pi j)/d) and taking
real parts. On 0<=h,k<d use
2 T_h T_k=T_(h+k)+T_|h-k|. In the unscaled basis t=(1,T_1,...,
T_(d-1)), the normalized Gram matrix G has separated constant
entry 1 and nonconstant block

    G_B=(1/2) I + (1/4) J,
    J_(h,k)=1_{h+k=d}, 1<=h,k<d, J²=I.

With normalized basis (1,sqrt(2) T_1,...,sqrt(2) T_(d-1))
the corresponding block becomes I+J/2. Eigenvalues lie in
{1/2,1,3/2}; the 1/2 and 3/2 eigenvalues are the antisymmetric
and symmetric paired harmonics (some subspaces can be empty).
Condition number <=3 uniformly in m, in this exact basis
and complete node-counting norm. This does NOT give uniform
point separation in Euclidean x or a spectral gap for actual
Collatz dynamics. The reflection coupling comes exactly from
T_d=1/2; for a generic level T_d=lambda with |lambda|<1,
the same argument replaces the block by I+lambda J and
condition bound by (1+|lambda|)/(1-|lambda|).

Since G_B^-1=(8/3) I-(4/3) J, the concrete real source
projector kernel is

    K_d(x,y)=(1/d)[1
        +(8/3) sum_(h=1)^(d-1) T_h(x) T_h(y)
        -(4/3) sum_(h=1)^(d-1) T_h(x) T_(d-h)(y)].       (3)

For d=1 the sums are empty. If V is the square evaluation
matrix V_(i,h)=T_h(x_i), then V is invertible (distinct nodes,
degree basis), G=V^T V/d, and V G^-1 V^T/d=I. This proves
K_d(x_i,x_j)=delta_ij exactly. On odd-oriented nodes the
projector distinguishes even the actual same-boundary,
same-conductor alias pairs RN-56. For fixed node y=x_j,
K_d(x,y) is the degree d-1 Lagrange cardinal polynomial

    P_m(x)/[(x-y) P_m'(y)], P_m'=2d U_(d-1).

It has minimal possible degree for the FULL bank, since it
vanishes at the other d-1 distinct nodes. A smaller subset
may need lower degree. The node-dependent coefficients are
real algebraic, not a rational-coefficient filter selecting
one irreducible conjugate; DG-129's firewall still applies.
Unknown/source-inadmissible labels are excluded by the
arithmetic gate, not by this orthogonality alone.

### RN-64 — binary-pole factorization and its exact renormalization

With u=T_d(x), the identity T_3(u)=4u^3-3u gives

    1+T_(3d)(x)=(1+T_d(x))(2T_d(x)-1)^2.                (4)

On [-1,1] both factors are nonnegative. The raw energy has
two reasons to vanish: the dyadic pole T_d=-1 and the
primitive ternary condition T_d=1/2. They are not equivalent.
After exact polynomial cancellation, the renormalized
observable is

    E_m(x)=P_m(x)^2=(2T_d(x)-1)^2.

This is well-defined even at a removable quotient zero.
At the dyadic pole raw energy=0 but E_m=9; at a genuine
ring node both are zero. Equation (4) is a mathematically
literal binary-pole removal, not an assumption that cubic
closure alone certifies Collatz.

Related cumulative identity:
1-T_(3d)(x)=(1-T_d(x))(2T_d(x)+1)^2. The extra dyadic
factor must likewise be retained or removed by exact
polynomial division before testing the cumulative gate.
The phase might still be a fractional root; a zero in a
formal ring is not automatically a positive integer source.

### RN-65 — uniform finite Chebyshev residual-to-source capture

Fix a positive odd INTEGER source n<=H (H>=1 integer) whose
full chronological phase theta exists whether or not it
terminates. Let m>=1, d=2^(m-1), x=x(n). Define integers

    B=3^m (H+1)+2^(m+1),
    ell=max(m, bit_length(B)),
    eta=min(1/2, 2d/2^ell).

Thus 2^ell>B. We prove the strict finite criterion

    |P_m(x(n))| < eta
        IMPLIES n is the exact arithmetic seed of a
        primitive D=3 phase of first shortened entry m.    (5)

In particular this certifies the ORIGINAL source's finite
path to the trivial cycle (and hence to 1). No prior
termination hypothesis for n is used.

Proof: take alpha=2 pi(1-theta) in (0,pi), so x=cos alpha.
If epsilon=|2cos(d alpha)-1|<1/2, then cos(d alpha) lies
in (1/4,3/4). In the monotone cosine branch containing
d alpha there is a unique alpha_* with cos(d alpha_*)=1/2.
Between the two, |sin|>=sqrt(7)/4, so by the mean value theorem

    |theta-theta_*|=|alpha-alpha_*|/(2 pi)
                   <= epsilon/(pi sqrt(7) d).

The chosen eta and pi sqrt(7)>6 imply this is strictly
less than 1/(3*2^ell). The odd-oriented candidate theta_*
has reduced denominator 3*2^m; at every ell>=m its
distance from a dyadic prefix seam is at least that margin.
Hence the first ell chronological bits match exactly.

The candidate localized seed is a/D=(2^m y-B_w)/3^s,
where y is 1 or 2, s<=m is the number of ones and
B_w=sum e_i 2^i 3^(later ones). The bound
0<=B_w<=sum 2^i 3^(m-1-i)=3^m-2^m gives
D<=3^m and |a|<=3^m+2^(m+1) after reduction.
By the classical parity-conjugacy cylinder lemma
(DG-08/127; or iterating the marked affine map with
odd denominator), 2^ell divides D n-a. But
|D n-a|<=3^m H+3^m+2^(m+1)=B<2^ell, hence D n-a=0.
Thus n=a/D exactly: both earlier orientation and arithmetic
source are correct. The candidate's actual first-entry
depth is m by construction. This proves (5), including
exclusion of candidate fractional states, without first
selecting a valid integer subset.

Equivalently, a positive odd source at height H NOT in
layer m has residual >=eta. This is an explicit FINITE
source/degree-dependent gap, not a uniform asymptotic
spectral gap. If full phase is not available directly,
the first b parity bits localize theta in an interval of
width 2^-b. The angular residual has Lipschitz constant
4 pi d, so b>=ell+5 already makes interval uncertainty
less than eta/4 when eta=2d/2^ell (as it is for this B).
Rigorous interval evaluation or exact rational phase
prefix comparisons can then discriminate zero from the
excluded region. The bound decays with m,H; an
approximation sequence without a rate below this moving
threshold is not a proof. The known finite prefix decoder
is an alternative exact method; no speedup is asserted.

### RN-66 — source-faithful counterfamily at the removed binary pole

Use RN-59's source family n_s with one fixed exact ternary
boundary Z, final binary growth grade r, fixed earlier
endpoint y, and variable terminal zero-run s. Write
theta_*=1-2^-r, n_*=2^r/3^r-1 and C=y theta(y)/3^r>0.
Then RN-59 gives

    delta_s=theta(n_s)-theta_*=C/(n_s-n_*), delta_s>0.

Take d=2^(r-1), i.e. the FIXED ring index m=r. At this
dyadic pole T_d(x_*)=-1. In the actual growing family,

    raw energy = 1+T_(3d)(x(n_s))
               = 1-cos(6 pi d delta_s)
               <= 18 pi^2 d^2 C²/(n_s-n_*)² -> 0,

while the renormalized energy E_r(x(n_s)) tends to 9.
These are real positive terminating root sources in the
SAME normalized ternary boundary shell, just not the
fixed layer r. This is a hostile arithmetic counterfamily
to confusing arbitrarily small raw cubic spectral energy
with source capture in that layer. Their true conductors
grow with s; no unknown divergent path is used.

For the first growth grade r=1 the real phase pole is the
band edge x_*=-1. Exact geometry is then

    1+x(n_s)=2 sin²(pi delta_s),
    8 C² <= (n_s-n_*)² [1+x(n_s)] <= 2 pi² C².

The bounds use 2 delta<=sin(pi delta)<=pi delta for
0<=delta<=1/2. The phase approaches the pole at inverse
height but its real Chebyshev coordinate approaches at
inverse-SQUARE height. For r>=2 the pole is strictly
inside [-1,1] and the nonzero derivative gives instead

    (n_s-n_*) [x(n_s)-x_*]
       -> -2 pi sin(2 pi theta_*) C > 0.

Hence the uniform real decoder's coefficient conditioning
(RN-63) must not be confused with geometric point
conditioning: the boundary pole is quadratic at the edge.
This matches GA-34's angle-vs-cosine deficit distinction
on a new, fixed-boundary source family.

### RN-67 — verdict and remaining mountain

SURVIVES: Chebyshev supplies a real primitive ring tower
and complete degree-optimal algebraic source projectors,
with explicit orientation transport and a finite
residual-to-same-source criterion. The full bank Gram
spectrum is bounded uniformly; a selected-source
capture theorem is not implied by that norm.
REFUTED: raw cubic spectral energy is a reliable
layer-closure proxy (RN-64/66); real phase without
orientation globally identifies arithmetic source (RN-62).
The true finite capture observable is P_m, not the dyadic
factor or the raw cubic energy. The exact ring factor
still requires the arithmetic source gate.

OPEN: for each positive odd ternary root n prove a
finite m with |P_m(x(n))|<eta(m,n), or a rigorously
authenticated strictly smaller common-future geometry.
By RN-65 this is now a calibrated exact residual target;
density of cyclotomic phases, approximate coherence,
uniform bank condition number, or small energy at a wrong
factor does not supply the required moving-bound estimate.
The fixed-layer counterfamily tests, source-origin
aperture, and noninteger decoded phases are mandatory
controls. Proof of global capture would prove Collatz.

## Reproduction

Run python3 cheb_capture_probe.py (standalone Python standard
library). See CHEBYSHEV_CAPTURE_RECEIPT.md. All proofs are
local under the stated hypotheses; exact finite probes
do not substitute for global source coverage.
