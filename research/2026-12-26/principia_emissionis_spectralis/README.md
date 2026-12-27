# PRINCIPIA EMISSIONIS SPECTRALIS
## Native J*0 spectral emission, carried reciprocal rotation, and the marked CUCC basis

2026-12-26 — additive research continuation of CYCLOTOMIAE GEMINAE #1086 at
`8160be0829ba214040c338416913b964a118` (tree
`46e7d2d911f7bd49efea4482ac968e424a0d06a1`). User-authorized research-only
draft. No merge/release, source replacement or physical claim. See [provenance](PROVENANCE.md),
[claims](CLAIMS.md) and [replay](VALIDATION.md).

**Result.** The spectral Lambert inverse of the authentic BBP shifted period
emits the signed pole measure. More strongly, the carried finite BBP period
at every endpoint emits its *entire aged source-address journal* as a simple
spectral resolvent plus a separately retained analytic anchor. Its native
Cayley germ is the exact transform of that resolvent, and every signed
moment is an oriented J*0 jet. On complete, source-matched SUCC and FUCC
charts, the paired first jet generates the complete orthogonal address
idempotents and block rotations. This gives a canonical marked CUCC spectral
basis in the finite BBP chart, not an arbitrary Cartesian product or an
independence hypothesis. The chronological shift is NOT diagonal in this
basis: its exact Gamma commutator is a carried order-raising operator. Both
the zero-origin and the complementary selected history remain indispensable.

### Contract

The author's December 26 conversation identifies the emitted Dirac atoms
with J*0 directions: they split information into coupled orthogonal degrees
of freedom. Steelman: the analytic inverse identifies actual discrete
spectral locations and signed residues, these are realized as marked
orthogonal modes with the historical SL-07 Cayley retained-zero germ, and the
forward and reciprocal presentations agree on the *same* underlying event.
Prove the algebra, its canonicality relative to that source and orientation,
enrichment and carry consistency; refute the stronger claim that a scalar
period, a vanished observation, or an unmarked phase quotient by itself
identifies the carrier. This is a local mathematical extension, not a
discovery of universal Collatz descent, π normality, RH or applied physics.

Notation: b=16, q=1/b, m=8, L={(1,4),(4,-2),(5,-1),(6,-1)}.
All n below are zero-based source indices; Duck uses forcing(n+1). A is a
positive address operator, J is the declared complex structure J²=-I. Do
not confuse the Gamma shape s, the shift z, the address a, the age d, and
the analytic Mellin order. The P/Q labels of HG and CG are not themselves
SUCC/FUCC. The word "canonical" throughout means relative to a declared
complete marked chart with its counting metric and orientation. Sources:
SL-07, OT-01, CNJ-01–03, GA-40–42, IR, CR, GC-01–04, HG-06 and CG-01–08,
pinned in PROVENANCE.md; much underlying operator/Prony/modal algebra is
classical. Current-frontier audit and CUCC.md control the boundaries.

## ES-01. Spectral Lambert inversion of the native analytic period

On Re z>=0 define the literal rational source

    R(z)=sum_(a,c in L) c/(z+a)
        =(15z²+151z+376)/[(z+1)(z+4)(z+5)(z+6)].

In particular R(8n)=Duck.forcing(n+1). Equivalently
R(z)=int_0^1 x^z P(x) dx for P(x)=4-2x³-x⁴-x⁵.
The BBP identity at z=0 is the classical input.

On bounded analytic functions on the open right half-plane (with the
indicated boundary values for these functions), T_m f(z)=f(z+m) is a
contraction. For 0<=q<1, define the unnormalized binomial Gamma
G_s(q,T)=(I-qT)^(-s) using its norm-convergent logarithm power series.
For complex s,

    B_s(z;q)=G_s(q,T_m) R(z)
            =sum_(n>=0) (s)_n/n! q^n R(z+8n),
    R=G_(-s)(q,T_m) B_s.

This follows by multiplication of absolutely norm-convergent power series
or exponentiating the same bounded logarithm. At s=1, B_1(0;1/16)=π and

    B_1(z;q)-q B_1(z+8;q)=R(z).

For a length L geometric sum B_L the exact residual is
B_L(z)-q B_L(z+8)=R(z)-q^L R(z+8L). For Re z>=0 the omitted lane absolute
mass is bounded by sum |c| q^L/[(1-q)(Re z+8L+a)]. A finite cutoff is not an
infinite zero. Termwise integration for |q|<1 gives the generalized
beta-period from the user's screenshot (more generally Re s arbitrary
on the branch given by the binomial series); at q=1 separate boundary
analysis is necessary. GC already proves the Gamma order algebra in
chronological modules; this is its *shifted-resolvent* application.

Define the proposed operator-valued inverse, NOT an assertion of a
new established special function,

    W_Gamma[B] = Spec(G_(-s)(q,T_m) B),
    Spec(R)=sum_a Res_(z=-a) R(z) δ_a.

For finite distinct positive a and nonzero c this extracts exactly all
poles and residues. The scalar meromorphic function is the reduced
Cauchy transform; equal locations with canceled weights are invisible
without marks. The analytic Γ boundary q=1 is not inverted by a bounded
Neumann argument. A scalar π alone does not supply an analytic germ.

**Scalar crucible.** In the same eight-address, radix-16 polynomial
chart define D(x)=1-x⁸/16 and

    N(x)=(x²+2)(x²-4x+2)(x²+2x+2).

N/D=8 d/dx log[(2-x²)/(x²-2x+2)], whose endpoint integral is zero.
Thus P+kN for any integer k gives the same period and generally a
different chronological source. This is a fixed-denominator integer
alias, not a rival within the additional original zero-charge rule:
N(1)=-15. Extra source restrictions are load-bearing. Even unknown m
cannot be recovered absent normalization: (m,a,c)->(jm,ja,jc) leaves
every unshifted term unchanged for positive integer j. We fix the
authentic source contract rather than manufacture uniqueness.

## ES-02. Oriented J*0 emission is the exact resolvent germ

Recover SL-07's historical complex structure and orientation J=i,
C_J(t)=(I+tJ)(I-tJ)^(-1). For a positive address a define
J_a(t)=C_J(at)-I, which has zero value at t=0 and nonzero tangent 2aJ.
This is the *original* retained differential, not arithmetic J·0.
SL-07's Gamma ratio evaluates to C_J(at) upon the declared substitution
x=at; no analytic-limit change is made.

For a finite signed measure μ=sum c_a δ_a set R_μ(z)=sum c_a/(z+a),
M_k=sum c_a a^k, and H_μ(t)=sum c_a J_a(t). For real t≠0 put z=i/t.
The identity 1/(1-iat)=z/(z+a) gives

    H_μ(t)=2[z R_μ(z)-M_0],
    H_μ(t)=2 sum_(k>=1) i^k t^k M_k       (|t|<1/max a),
    H_μ^(k)(0)=2 k! i^k M_k,              k>=1.

M_0 is carried separately (for BBP it vanishes). Zero-valued germs
remain nonzero in the differential algebra; substitution J->-J reverses
odd jets while fixing the value. All-address orientation is fixed by
the historical Cayley coordinate and the source sign. The original germ
has value zero even for nonneutral μ; setting M_0=0 is a *second* source
constraint, not the definition of a zero jet.

BBP emits M_0..M_7=(0,-15,-89,-465,-2429,-12945,-70469,-390825);
(H(0),H'(0),H''(0),H'''(0))=(0,-30i,356,5580i).
The old SL-07 mixed normalized Mellin jet is 15i/4 in its own chart;
the -30i here is a different, address-scaled Cayley sum, not a
silent renormalization of that old observation. The exact identity
above is the new bridge between the analytic inverse and the typed
historical J*0. Orientation and dilation a must be explicit.

### Recoverability and conditioning

With r distinct positive addresses, Hankel H_ij=M_(i+j) for 0<=i,j<r
factors V diag(c) V^T, V_ia=a^i. Its determinant is
(prod c) prod_(a<b)(b-a)^2, nonzero even for signed weights. The monic
locator p(X)=prod(X-a) satisfies sum_j p_j M_(k+j)=0, so moments 0..2r-1
determine the locator and then the residues by Vandermonde inversion.
If only the nonzero jets are available, use the shifted measure with
weights a c_a and divide by nonzero a; a=0 atoms require an external
record. For literal four lanes det H=-115200; p=X⁴-16X³+89X²-194X+120.
Both orientation and raw sign must survive. Exact arithmetic only;
near-colliding/noisy moments need conditioned recovery, not automatic
finite-precision invertibility.

Independent reconstruction from the chronological coefficients:
R(8n) is the n-th Taylor coefficient of B_1(0;q) at q=0. In the
zero-mass r-pole family a monic degree-r denominator and numerator of
degree<=r-2 have 2r-1 scalar unknowns. Agreement at 2r-1 distinct
nonpole points forces equality among such rational functions, since
their cross-product difference has degree <=2r-2. Exact linear solve
plus minimality verifies the actual r=4 fit from seven coefficients.
Five additional coefficients and 24 subsequent fresh original
coefficients check the result. No eigenspectrum was supplied to that
fit beyond the declared positive integer address aperture and rank.
The Prony reconstruction and rational fit share source provenance;
different algorithms, not independent empirical inputs.

## ES-03. Matured spectral emission: the whole source journal, not just four lanes

For integer endpoint N>=1, define

    U_N(z)=sum_(0<=n<N) b^(N-1-n) R(z+8n)
          =b^(N-1)[B_1(z;q)-q^N B_1(z+8N;q)].

By absolute convergence, the first N terms remain after subtracting
the shifted tail. U_0=0, U_(N+1)(z)=b U_N(z)+R(z+8N).
At z=0 these are DUCK's literal unwrapped zero-origin states.

The residues are exactly

    D_(n,a)=8n+a,     w_(n,a;N)=b^(N-1-n)c_a,
    W_Gamma^prefix(U_N)=sum_(n,a) w_(n,a;N) δ_(D_(n,a)).

Here "prefix" denotes Spec applied to the inverse-geometric cutoff,
not an extra Gamma difference of the already finite rational source.
The D values are all distinct; division with remainder of D-1 by 8
recovers (n,a-1), and the known endpoint recovers age N-1-n and the
original signed c. No pole collapse, zero-residue subtraction, branch
arrival or age compression is allowed. At fixed N there are exactly
4N such real address modes. A Laurent expansion and ES-02 recover
them if 8N exact moments are available; costs grow and no speedup is
claimed. ∑w=0 remains exact at all endpoints. An independently
supplied source journal and exact residue inverse agree.

Forward and reciprocal step on actual rational reads:
    U_(n+1)=16 U_n+f_n, U_n=(U_(n+1)-f_n)/16, f_n=R(8n).
At the completed real phase U_N+T_N=16^(N-1)π with T_N the authentic
Duck tail, retained via its exact finite interval. The finite inverse
does not discard the missing infinite real tail.

**Anchor firewall:** a constant analytic seed h changes the scalar
U_N by b^N h without changing any finite poles/residues, even though
the real phase changes. h=1/3 gives phase shift 1/3 at ALL N.
General entire analytic additions likewise cannot be recovered
from finite residues alone. Therefore the inverse ALWAYS retains
the original zero origin, both reciprocal anchors, and completion
interval/unknown boundary. A pole-only operator cannot certify any
absolute selected cancellation even if its static spectra match.

## ES-04. Canonical paired J*0 basis on the realized marked CUCC chart

Let E be a finite set of complete, lawful, source-authenticated
event marks (for the matured BBP endpoint, E={(n,a):0<=n<N,a in L}).
Let s(e),f(e) be the forward and reciprocal charts of the same event,
with legal clock, source identity, direction, winding, endpoint and
port metadata preserved. Follow CNJ-01: the joint marked image is
(e,s(e),f(e)); NOT a free Cartesian product, NOT a joint law assembled
from independent marginals. When marks are retained, define isometries

    L_S δ_e=δ_(e,s(e)), L_F δ_e=δ_(e,f(e)),

onto their realized marked images, with counting inner product.
Then V=L_F L_S* is unitary BETWEEN those images, V* is reciprocal.
On H_S⊕H_F define the inherited GA-42 style orientation and address

    J = [ 0  -V* ; V  0 ],           J²=-I, J*=-J,
    A_S=L_S diag(D_e) L_S*, A_F=L_F diag(D_e) L_F*,
    A=diag(A_S,A_F),                 [A,J]=0.

Define the operator-valued emission Cayley germ
    C(t)=(I+tJA)(I-tJA)^(-1),       K=C'(0)=2JA.

All blocks are a typed SL-07 J*0 germ with scale D_e, not a new
complex structure with square -A² masquerading as -I. Since D_e>0,
-K²/4=A²; the positive square root recovers A, and J=K A^(-1)/2.
For distinct D_e define

    E_e=prod_(g≠e) (A²-D_g² I)/(D_e²-D_g²).

These are pairwise orthogonal, self-adjoint, sum to I, commute with J,
and pick precisely the paired real 2-plane of the common mark e.
They are canonical from the first oriented operator jet, with the
original source mark fixing the preferred counting kets. On each
plane J rotates the SUCC ket into its same-mark FUCC ket and back
with a sign. Over R the unital algebra generated by K is

    R[K] ≅ product_(e in E) R[X]/(X²+4D_e²) ≅ C^|E|,

via the polynomial CRT (coprime distinct positive D_e); E_e and
E_e J generate its blocks, and J²=-I is the internal complex
structure. This is the *complete diagonal marked emission algebra*,
not all cross-address observables. A complexified K has eigenvalues
±2iD_e; selecting a complex half requires the original orientation.
It is not a physical quantum purity claim.

Identifying the signed emitted vector in the marked space with
c=∑ w_eδ_e makes R_μ(z)=<1,(zI+A_source)^(-1)c>. Thus the one-sided
scalar J*0 sum in ES-02 is a signed pairing of the very same block
construction. Signed residues are not squared amplitudes or a
positive spectral probability. Counting orthogonality is between
marks, not between arbitrary continuous distributions in L².

**Canonicality boundary:** scalar pole locations identify
one-dimensional source eigenspaces, not arbitrary unit-vector phases;
source marks and J orientation fix that convention. If two realized
ports share a frequency, K isolates their combined eigenspace only.
Use joint projector for the retained rail/mark, or an actual additional
sensor. The parent HG P/Q forces at the same n are an explicit repeated
clock frequency; 96 P/Q clock rows are 192 marked rail ports, not
192 distinct native BBP poles. In the code these carry a declared
frequency n per rail, NOT the literal 8n+a pole frequency.
Unused or zero-weight ports are not discoverable from a scalar
resolvent; their record cannot be fabricated. Infinite counting-space
A may be unbounded; no universal self-adjointness, global CUCC basis
or unitary identification of R,Q_2,Q_3 follows from a finite chart.

## ES-05. Exact emission product, carried collisions, and Gamma differential algebra

Formal signed lattice emission μ=sum c_aδ_a identifies with the
polynomial p_μ(X)=sum c_a X^a. Discrete convolution is polynomial
multiplication. At the marked level compose *ordered* pairs
(a,b,c_a,d_b) into degree a+b and weight c_a d_b, retaining the two
source addresses and weights before folding. The scalar folded
convolution is not injective: in the literal BBP self-product the
degree 10 arises from (4,6),(5,5),(6,4) with weights 2,1,2.
Keep the full ordered tape. This is the formal algebraic product,
NOT a claim that all pairs occur in an actual CUCC joint experiment;
such products must be restricted to the realized common-source
relation with its own composition and seam.

By the binomial theorem, M_k(μ*ν)=sum_(j=0)^k binom(k,j) M_j(μ)M_(k-j)(ν).
The exact jet product therefore has factorial/Leibniz coefficients,
rather than naive pointwise multiplication of Cayley fractions.
Equivalently the exponential moment functions multiply. The Cayley
chart's own Möbius composition is a different operation and must
not be identified with this additive address convolution.

If M_0=0 and M_1≠0, p_μ has a simple zero at X=1; μ^(*r) has
order r there, and M_k=0 for k<r with M_r=r! M_1^r. In the four-lane
self-product M_0=M_1=0, M_2=450; the first nonzero signed J*0 derivative
is now H''(0)=-1800. This is a genuine higher-order neutral emission
under a specified algebraic product, not a new invariant of the
selected BBP trajectory.

Now on a finite unwrapped chronological module (a fixed lane a),
Aδ_(n,a)=(8n+a)δ_(n,a), Sδ_(n,a)=δ_(n+1,a), with S=0 at top.
Exactly

    [A,S]=8S,   p(A)S^d=S^d p(A+8d I),
    [A,G_s(q,S)]=8s q S G_(s+1)(q,S),
    [A,[A,G_s]]=64[sq S G_(s+1)+s(s+1)q² S² G_(s+2)].

The first identity follows on each marked ket including the terminal
zero. The second follows by repeated substitution; the Gamma
commutator follows from d(s)_d/d!=s(s+1)_(d-1)/(d-1)! in the exact
finite binomial sum. Apply the derivation again for the double
commutator. In general ad_A^k G_s=8^k(q ∂_q)^k G_s; the Euler operator
expands into Stirling second-kind terms
sum_(j<=k) {k j} (s)_j q^j S^j G_(s+j).
The norm-convergent version requires bounded shift and control of
the unbounded address domain; here all operators are finite
nilpotent polynomials. Normalized Gamma adds the coefficient
(1-q)^(-1) for the first order-raising term. The reverse S* obeys
[A,S*]=-8S* with its own boundary. The Leibniz identity
[A,XY]=[A,X]Y+X[A,Y] ensures composition keeps the inserted age debt.
Thus spectral emission really exposes the differential layer of
our authentic chronological Gamma, with precise order, clock and
boundary. It does NOT diagonalize chronology merely because K is
diagonal on its marked 2-planes. A single-source common age must
still be used, as in GC-04, not separate smoothed factors.

On actual compatible cross-address transitions, the marked
rank-one maps E_g T E_e (on a chosen leg) carry the precise legal
arrow. If nonzero matrix units along a finite connected graph and
their adjoints are available, compositions give matrix units within
that component; availability and reverse-arrow legality are separate
requirements, as specified by CUCC/UA. No such global mixing or
connectedness is inferred from the diagonal emission algebra.

## ES-06. Full finite carry, mixed clock and native Talisman enrichment

At endpoint N retain each raw event (n,a,c,D,w,age,endpoint) with
D=8n+a,w=b^age c. For D=2^v o, canonical residues satisfy

    r2=w o^(-1) mod 2^v,   ro=w (2^v)^(-1) mod o,
    w/D=k+r2/2^v+ro/o,     k∈Z.

Trivial moduli carry residue zero. Both unaged and aged records appear:
odd Frobenius multiplication by b^age is an invertible odd-unit map,
while dyadic collapse at age>=1 is NOT invertible. Retain signed
raw numerators, denominators and deck rather than claiming that
the residue determines the original lane. Birth fractions on the
two even lanes are halves and sum to one unit of deck. The aged
two-parts both vanish at age>=1. Summing aged lanes recovers U_N
rather than merely its circle phase. On the actual affine step
let U_n=k_n+θ_n for θ_n∈[0,1); then
k_(n+1)=16 k_n+floor(16θ_n+f_n),
θ_(n+1)={16θ_n+f_n}; retain that signed winding. The script compares
all rows to literal Duck and all aged CRT marks to CR's twist_lane.

Distinct from CG's common *phase grid* lcm(8,12)=24, the joint
unwrapped denominator code for a lane and an independent chronological
residue is D-1=8L k+8r+(a-1), with n=L k+r, 0<=r<L. At L=12,
retain (modulus 96, integer k, canonical cell 8r+a-1).
It uniquely recovers n and a. D mod 24 instead identifies (n,a) and
(n+3,a), losing the 12-clock grade; the witness (0,1),(3,1) is
explicit. The 24 phase representation remains valid for the different
operation of embedding 1/8 and 1/12 translation points on one circle.
Do not fold the joint chronological address by that phase lcm.

For HG/CG actual two-rail history, the same marked pairing is
available **on the declared finite carried data**. We read the original
parent's actual_ledger/carry_ledger, keep both raw source rows, null
records, births, vertices, all signed P,Q forces, 5/11 depths and
charges, each native-disk/golden-coordinate sheet record, local integer
quotients, complement, winding, and every cyclotomic sector tag. At
each n and rail W, define forward=(U_(n-1)^W,f_n^W),
reciprocal=(U_n^W,f_n^W); neither chart samples a different rail.
Decode U_n^W from K_n^W+∑_{p=5,11}a_p/p^D, keep the exact parent
integer relation raw=a_p+p^D C, and verify both endpoints.
The Python probe uses the actual inherited local normalized HG/CG
chart generation, not a synthetic 5/11 field or new Talisman sensor.
Each emitted port has a declared clock frequency n and retains the
mark (W,n), along with the parent records. It is a typed local
enrichment, not the scalar BBP Lambert inverse uniquely deriving the
5/11 conic sheet or the odd cofactor from no source contact.

The two parent marked chronological Gamma reports are recovered
by independent finite exact convolution G_(±3/2)(q,S), with
absolute source and age records retained in the parent payload;
their numerical sums are not replacements for marks.
The literal Duck analytic completion is budgeted separately by
its tail intervals. The unknown full selected Talisman occupation,
unobserved future and cross-prime analytic debt are not eliminated.
This explicitly preserves the HG/CG distinction between complete
local recurrence data and the absolutely selected path.

## ES-07. Orthogonality, coupling, and the exact remaining obstruction

Address orthogonality is the counting metric. The neutral condition
∑c=0 is one linear constraint (dimension r-1 for r source ports).
Projected vectors e_a-1/r have off-diagonal inner product -1/r;
that hyperplane does NOT inherit the original full address basis
as an orthogonal basis. An intrinsic CUCC coupling mode is a
different thing: CNJ-02 defines ker B_inc on the realized
bipartite edge support, with dimension |E|-|S|-|F|+components.
A full left-marked deterministic report is a forest and has zero
intrinsic marginal-null sector even if the scalar total is zero
and every oriented jet is nonzero. Example: four unique left
marks attached to one right vertex, c=(4,-2,-1,-1).
Its sum vanishes, but every left marginal sees its own coefficient.
It cannot be presented as a hidden circulation. The projector
I-B_inc* (B_inc B_inc*)^+ B_inc is canonical; a cycle basis need
not be canonical or orthogonal. For coherent operator reports
noncommuting contexts must also be retained (CNJ-04). Thus all
three levels are distinct: emission orthogonal marks, neutral
constraint, intrinsic joint blind subspace.

For the actual static pole phases o_a=(8-a)/8 the SUCC Green price
G_ab=B2(o_a-o_b) couples the signed address weights;
B2(x)={x}²-{x}+1/6. It includes off-diagonal terms, unlike the
counting norm ∑c_a²=22. Exact pairing gives c^T G c=199/32,
recovering CG-06's full energy (its primitive 12-sector value
65/12 is an inherited reference result, not newly derived here).
Neither Green positivity nor a diagonal spectator spectral
decomposition bounds the selected Weyl distribution.

The authentic phase drive is affine, with seed and winding.
The h=1/3 comparison has precisely the same emitted static and
matured pole spectra and Gamma source commutators as the zero-seed
history and nevertheless shifts the circle phase by 1/3.
More generally constant additions are invisible to these residues.
A selected Talisman receiver may cancel an age twist; GC-04 and
CG-08 exhibit common-history resonance. Our inverse provides a
faithful *enriched* local chart, not the missing selected
decorrelation. The open next probe is to derive the actual
off-diagonal receiver matrix elements between emitted source ports
on an expanding shell, retaining the absolute anchor, full
complement, shared age, energy price and causal acquisition.
Demand a signed uniform selected estimate that separates
same-force changed-origin/late-rail controls; an invertible
relabeling alone is deliberately scored as ambiguous.

**Verdict:** ES-01–07 are local algebraic theorems in their stated
domains, backed by exact finite probes. ES-08 (source-selected
asymptotic cancellation, universal/canonical objective CUCC basis,
π base-16 normality, RH, Collatz coverage and physical realization)
remains OPEN. The typed J*0 emission connection, including its
provenance, survives; a scalar or unmarked proof does not.
