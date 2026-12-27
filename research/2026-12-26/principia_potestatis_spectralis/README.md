# PRINCIPIA POTESTATIS SPECTRALIS
## The graded powerset and three carried convolutions

2026-12-26 · research-only stack on REACTIVATIONIS SPECTRALIS #1101.
The motivating screenshot has ranks 1,4,6,4,1. The user asks to find
the convolution in that geometry and develop the native graded powerset
emission algebra, faithful Gamma transport, Oily-Macaroni and Talisman.
All proofs below are finite/local. See CLAIMS, PROVENANCE, VALIDATION.

### 1. The rank convolution is a projection of a marked Laurent product (PTX-01)

Retain RX's exact four-lane Walsh matrix W (lane order 1,4,5,6) and
let v(E) be the incidence vector of a subset E of those four lanes.
This is a **multi-hot** source signal, not XOR of the four old labels
as binary strings. The identification of their ordered positions with
four consecutive Collatz time bits is declared. The four original
one-hot sign columns are w_a=(1,beta_a); beta_a are the tetrahedral
vertices (+++),(+--),(-+-),(--+). W^T W=4I. Define

    w_E = W v(E) = (k,beta),     k=|E|,
    P(z,u,v,w)=product_a (1+z X^(beta_a)),

where X^beta=u^beta1 v^beta2 w^beta3. In the marked Laurent group algebra
the product is ordinary additive convolution in the full rank+contrast
label, not just cardinality. Coefficients:

    P_0=P_4=1
    P_1=uvw+u/(vw)+v/(uw)+w/(uv)
    P_2=u^2+u^-2+v^2+v^-2+w^2+w^-2
    P_3=P_1(u^-1,v^-1,w^-1).

Since W is invertible, all sixteen full rank+contrast monomials are
distinct, each with coefficient 1. Setting u=v=w=1 forgets the carry:

    (1+z)^4=(1+2z+z^2)^2
    (1,2,1)*(1,2,1)=(1,4,6,4,1).

The two factors may be taken on lane pairs (1,4) and (5,6). This is an
exact tensor factorization, not proof of a unique physical SUCC/FUCC
split: any disjoint pair partition works. The full Laurent convolution
retains the actual pair membership. Rank k=2 comes from grades
(0,2),(1,1),(2,0), multiplicities 1+4+1. This is the first convolution
behind the screenshot.

The source Gamma binomial kernel is gamma_r(s)=(s)_r/r!.
At s=-4, gamma_r(-4)=(-1)^r binom(4,r) for r<=4 and vanishes above.
Thus (1+z)^4 is the negative-order Gamma series evaluated at -z,
where z marks rank, not native chronological shift qS. In contrast
(1-z)^(-4) counts arbitrary multiplicities of four species:
gamma_r(4)=binom(r+3,3). The squarefree law is the restricted one; it
does not annihilate repeated activations of a chronological history.
The overlap carry must be retained.

### 2. The five shells and the Boolean Walsh convolution (PTX-02)

Complementation is (k,beta) -> (4-k,-beta); inversion v=W^T w/4.
The norm identity ||w||^2=4k yields

    ||beta||^2 = k(4-k).

Rank 0/4 project to the same origin, rank 1 and rank 3 are dual
tetrahedra forming a cube, rank 2 is exactly the six vertices
+-2e_i of an octahedron (rank 2 words 1100,1010,1001 are the positive
axes; 0011,0101,0110 their negative partners). Full w is a scaled
orthogonal image of the four-cube, not a lossless 3D projection.
With uniform reference measure on each k-shell,

    E[beta | k]=0, Cov(beta | k)=k(4-k) I_3 /3.

Proof: exchangeable incidence covariance diagonal k(4-k)/16 and
off-diagonal -k(4-k)/48; W contrast rows sum to zero and have norm 2,
hence the asserted covariance. This is a chosen uniform subset law,
not selected chronology.

The second convolution is genuinely spectral. Index the rows/columns
of the native W by G=F2^2 in the given order 00,01,10,11. Its entries
are characters (-1)^(i dot j). For the unnormalized Walsh coordinates
w_E,w_F, binary intersection is

    w_(E cap F)(r) = (1/4) sum_(p in G) w_E(p) w_F(r xor p).

Proof: W[(W^T w_E/4) pointwise (W^T w_F/4)], and the character
orthogonality kills all triples except r=p xor q. Therefore union
w_E+w_F-w_intersection, symmetric difference
w_E+w_F-2w_intersection. At the raw integer incidence level,

    v_E+v_F=v_(E xor F)+2v_(E cap F)
           =v_(E union F)+v_(E cap F).

The intersection is exactly the overflow/carry of two binary
activations. All 256 ordered pairs are exercised; naively taking XOR
throws away overlap. The four old sign-encoded words are not an
independent F2 basis; XOR-ing them gives collisions. The incidence
powerset and real Walsh basis are the faithful alternatives.

For many emissions retain additive multiplicity m_a in N^4 (or its
invertible Walsh image), and, when order matters, the original ordered
tape. Squarefree algebra on a disjoint support product can be obtained
by projection, but rejecting overlapping terms alone is not a faithful
carry operation. Also rank, Boolean support and multiplicity are not
interchangeable.

### 3. Oily-Macaroni: convolution of affine chronological operators (PTX-03)

Index a word by elapsed binary time A, odd step count k and carry C,
with 2^A y=3^k x+C. For two chronological marks (first a then b):

    (A,k,C) star (L,h,D) = (A+L,k+h,3^h C+2^A D).

This follows by substitution, is associative and has identity (0,0,0).
It is NOT commutative: 01 and 10 have the same time and rank but
carries 2 and 1. Equivalently act by homogeneous matrices
M_(A,k,C)=[[3^k,C],[0,2^A]], with second matrix on the left.
Convolve measures on this monoid by bilinearly extending star. The
ordered two-point step measure mu=delta_(1,0,0)+delta_(1,1,1) obeys:

    mu^(*4) = sum_(b in {0,1}^4) delta_mark(b)
    mu^(*A) = sum_(b in {0,1}^A) delta_mark(b).

The grade projection (A,k,C)->k sends this to the screenshot's
ordinary binomial convolution. The exact carry of an arbitrary parity
subset E of chronological positions 0..A-1 is

    C(E)=sum_(j in E) 2^j 3^(# later positions in E).

If F_(A,k)(u)=sum_(|E|=k)u^C(E), adding one step gives the
nonstationary convolution recurrence

    F_(A+1,k)(u)=F_(A,k)(u)+u^(2^A) F_(A,k-1)(u^3).

The substitution u->u^3 and the shift 2^A are precisely the two
different clocks. At u=1 the recurrence is Pascal. The chronological
word is determined by (A,k,C): solve x=-C(3^k)^(-1) mod 2^A, replay
A shortened Collatz steps from any positive representative. For any
word, the parity-lifting induction in RX guarantees one legal binary
cylinder, so distinct words cannot share the full mark. Conversely
arbitrary integer marks must be replay-validated, not assumed legal.
Retain x=x0+2^A h and y=y0+3^k h; given exact terminal and a valid
mark, x=(2^A y-C)/3^k, with positivity and integer checks. The complete
carry journal contains each ordered bit, partial mark, signed ternary
digit summand, high quotient, endpoint parity and integer lift.
Leading even segments and unfinished odd segments are allowed.
Only odd-start, odd-terminal time segments may be passed wholesale to
native CCa.mark as accelerated valuation words. There is no forced
odd sewing between arbitrary blocks, and no discarded boundary flag.

A clean failure of rank-territory decoding: 0011 at x=28 and 1001
at x=29 both end at 17 with k=2,A=4 but carry 20 vs 11. Even positive,
odd-start and odd-sewn histories can alias at fixed rank and duration:

    112741 : 1000 1100 1100 1010 -> 3763; C=47401
    112755 : 1100 1010 1001 1000 -> 3763; C=16783

Both A=16,k=7. Difference C=14*3^7. Thus knowing exact y, total odd
rank and total time does NOT reconstruct the full enlarged language.
This is a decisive counterexample to extending RX-04 without additional
carry, not a failure of that restricted four-word theorem.

### 4. Exact sixteen-symbol Gamma reactivation (PTX-04)

Use the actual RS/RX marked denominators d_(j,a)=8(J+j)+a, J>=0,
t+1 ages. A declared multi-hot coefficient intervention
x_(l,a)=d_(l,a) v(E_l)_a at l<t, and E_t=empty, has aggregate k_l.
RX's full order-raised formula remains valid, because it was linear
on all raw coefficients. With gamma_r(s) q^r weight, normalized
aggregate after raw Gamma is

    A'_j = k_j + sum_(l<j) gamma_(j-l)(s) q^(j-l)
                         sum_(a in E_l) d_(l,a)/d_(j,a).

Original g sees ranks only. From transported g' and A'_0=k_0 recover
every A'_j by A'_(j+1)=A'_j-15g'_j. At chronological age j>=1,
subtract all decoded terms earlier than j-1. The residual is

    R_j = k_j + s q sum_(a in E_(j-1)) rho_a,
    rho_a = 1-8/(D+a), D=8(J+j)>=8.

All 16 subset sums of rho_a are distinct. Proof: r1<r4<r5<r6.
For singleton and triple ranks inject by strict ordering. Two-subset
sums are ordered r1+r4 < r1+r5 < r1+r6 < r4+r5 < r4+r6 < r5+r6,
where middle gap is
8[3/((D+1)(D+4))-1/((D+5)(D+6))]>0. Rank classes are disjoint:
r1+r4-r6 = 1-8[1/(D+1)+1/(D+4)-1/(D+6)] is increasing in D
and equals 1/63 at D=8. This also separates rank 2 from rank 3.
The rank 0/1 and 3/4 separations are strict from rho>0.

If 0<4|sq|<=1, leakage lies in a strict signed subunit interval,
so floor(R_j) for sq>0 or ceil(R_j) for sq<0 recovers current rank.
The fractional correction recovers previous subset exactly, including
the empty subset, using the previous rank as a consistency check.
Induction starts from carried A'_0 and ends at the zero terminal cell.
If rank tape is supplied, any nonzero rational sq works, irrespective
of the subunit bound, by subtracting the known k_j. Full raw coefficient
Gamma also has exact inverse -s. Neither a discarded origin nor an
omitted final age is allowed. Same-rank last words alias if the final
age is dropped; s=0 kills separation. No decoder for arbitrary unmarked
real coefficients is claimed.

Finite-error target: let delta_j be the minimum gap of the 16 subset
sums, and M_j their maximum. Among all joint candidates integer rank
0..4 and subset, a lower separation bound is
min(|sq| delta_j,1-|sq| M_j)>0 in the subunit regime. If each
reconstructed aggregate error is strictly below half this gap, nearest
candidate decoding (rather than fragile literal flooring at zero) is
exact by induction, since earlier decoded inputs are exact. For per-cell
visible force error <=epsilon and origin error <=epsilon_0, the
aggregate error bound is epsilon_0+15 j epsilon; recover the initial rank
exactly (or via an independent half-unit origin margin). Same-rank gaps are
O(D^-2), so finite resolution cannot be assumed uniform across J.
This is a sufficient error margin, not a proof of actual source noise
decay or admissibility. The native code implements exact rational
decoding, not an approximate nearest-neighbor receiver.

### 5. Gamma transport of Boolean multiplication, and mixed ages (PTX-05)

Let L_s be the full native raw coefficient Gamma (invertible with
L_-s), on the finite marked history algebra. At each raw cell define
x circ y=x*y/d, the pointwise incidence product after normalization;
unit is d. Then for already transformed records define

    X circ_s Y = L_s( L_-s X circ L_-s Y ).

This is an associative, commutative, unital algebra, and L_s is its
exact isomorphism from the incidence algebra (by conjugation).
It preserves intersections, complement relative to transported unit,
and idempotents of the original subsets. XOR and union are transported
using the same overlap formulas in section 2. It is native in the
sense of the actual denominator operator, not a new proposed Gamma
law. The ordinary pointwise product after mixing is NOT this product.

There is a third grade/time interaction: let Y'_ja=L_s x /d at age j.
For any subset E, its squarefree grade product is

    product_(a in E) Y'_ja
    = sum_(l_a<=j for all a in E) product_(a in E)
         [gamma_(j-l_a)(s) q^(j-l_a) x_(l_a,a)/d_(j,a)].

This is a full multichronological convolution, not one shared age or
one application of scalar Gamma to the original grade product. Keep
every independent age tuple and its signed weight, and the common-age
diagonal separately. Two different singletons emitted at consecutive
ages give a nonzero rank-two product after mixing even when the
common-age contribution vanishes. The probe records a concrete
counterexample. Degree zero is the empty product 1.
This connects the rank generating convolution to actual chronology
without claiming that Gamma itself preserves the Boolean simplex.

### 6. Full-carry Talisman masked sewing (PTX-06)

For arbitrary A,k the exact carry range is

    lo=3^k-2^k <= C <= 2^(A-k)(3^k-2^k)=hi.

Indeed the ordered odd positions satisfy i<=j_i<=A-k+i for i=0..k-1;
each positive summand is monotone in j_i. Both extreme words are
legal (all odds first or last). This bound includes k=0. Select the
smallest positive depth d with 3^d>hi-lo. Then residue r=C mod3^d
recovers C=lo+((r-lo) mod3^d) if C<=hi, and replay validates it.
For example A=4,k=2 width=15; two ternary digits are insufficient,
three suffice. Unlike earlier restricted RX, rank K alone is not
guaranteed to be enough. At fixed A,k the complete carry is faithful,
and no source seed quotient is silently reset.

Use RX.source_port(d), which calls pinned CT.birth_bound and CCa
Talisman rows on the actual BBP source, with R=15P_n independently
checked against inherited Duck and 3^d|D. Supply the full chronological
carry as explicit comparator mask, and use CT.masked_ternary to
observe r through the same-source turn. Retain the complete R,D,M,
raw pole lanes, source clock and mask; the CT journal supplies all
signed terms, high quotients and interdigit carries. Lift r in the
interval, reconstruct the word from (A,k,C), and with exact terminal
recover source and quotient. The fact that this comparison can recover
a provided carry does not make it an unmodified source observation.
Probes include all sixteen four-step words and a two-block example.
The end-to-end coupled probe passes the recovered Gamma symbols to the
Oily mark and same-source port, replays the terminal/source, and retains
RX reciprocal-anchor comparison including its full homogeneous mode.
The source birth bound grows exponentially in d; no efficient large
port or selected BBP availability theorem is supplied.

### 7. Verdict and next discriminator (PTX-07 OPEN)

The screenshot's binomial shadow lifts to three exact convolutions:
rank/marked Laurent addition, Boolean overlap under XOR-indexed Walsh
convolution, and the ordered affine monoid of Oily-Macaroni.
Actual Gamma acts on the carrier with an exact conjugated product
and a multichronological grade convolution. The delayed scalar
receiver is faithful on the declared multi-hot set, not arbitrary
carrier data and not an endogenous source law. 
Next: find naturally admitted selected history cells realizing these
subset symbols or a faithful observable equivalent; quantify the
complete multi-age interaction including the RX homogeneous 16^j anchor
mode and TS masked-port availability without comparator choice. For
Collatz, full time-block coding is mathematically faithful but neither
finite words nor positive arithmetic carries prove that every orbit
returns. The fixed-A,K alias is a mandatory adversarial regression.
No normality or Collatz theorem is claimed.
