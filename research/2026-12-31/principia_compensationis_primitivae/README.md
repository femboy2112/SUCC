# PRINCIPIA COMPENSATIONIS PRIMITIVAE
## Complementary centered rails, exact resonant carry and sharp two-clock CUCC coercivity
2026-12-31 · exact child of #1215, 82b77ca4d9bd27ead2a91cd3388f30067042f18e.

Author's load-bearing suggestion: the primitive cofactor is
related to the rail b*2^a-1 -> 2*b*3^a-1. Work from the
actual integer computation, not just separately projected
2-adic and 3-adic phases. Retain the primitive cofactor,
all signs, absolute J*0 marks, PP, Gamma and RZ chronology.
We obtain a sharp **local primitive observability coercivity
theorem**, not global Collatz convergence. The native primitive
budget becomes a concrete fixed-origin target.

## CP-01 — The two complementing rails and their common source

Let x be positive odd, a=v2(3x+1), y=T(x)=(3x+1)/2^a.
For x>1 split both centered rails:
\[
 x-1=2^b3^d u,\qquad x+1=2^p3^q v,
 \qquad (uv,6)=1.
\]
At x=1 record the minus zero marker, not a valuation of zero;
the plus rail is still 2, with (p,q,v)=(1,0,1).
Common-source gluing is the exact equation
\[
 2^p3^q v-2^b3^d u=2.
\]
In particular min(b,p)=1, max(b,p)>=2, min(d,q)=0 and
gcd(u,v)=1. The primitive pair is not a product of
independent probability laws. In categorical terms take the
two integer decoders (minus recover x=e+1, plus recover x=h-1).
The compatible paired carrier is their pullback over the
actual positive odd N rail. Specifying one compatible pair
reconstructs x uniquely; any maps to both decoders with
equal recovered x factor through the pullback uniquely.
Each actual T arrow acts on the pullback by evaluating
both rails at y; this respects identity/path composition.
No unconstrained Cartesian product of p-adic state spaces
is declared authentic. Addresses from native nat_address
label events separately from their integer payloads.
We use "CUCC" for this explicit common-source pairing rather
than importing a claim that it exhausts all earlier CUCC
constructions.

## CP-02 — The user's minus-one rail is the complementary homogeneous branch

Subtract or add the reference unit:
\[
 2^a(y-1)=3(x-1)+4-2^a,
 \quad 2^a(y+1)=3(x+1)+2^a-2.
\]
The minus rail is homogeneous at a=2 (3/4 contraction);
the plus rail is homogeneous at a=1 (3/2 expansion).
The *same* actual Collatz a is selected by the integer,
not two independent clocks. For x>1:
- b=1 gives a=1; b>=3 gives a=2.
- b=2 gives a=2+v2(3^{d+1}u+1).

On plus homogeneous a=1, (p,q,v)->(p-1,q+1,v).
If x=B*2^k-1 with B odd and k>=1, exactly k-1 initial
a=1 arrows give
\[
 x_{k-1}=2B3^{k-1}-1.
\]
This is the literal author rail; if a denotes the number
of executed homogeneous turns, write x_0=B*2^{a+1}-1
and x_a=2B*3^a-1. The exponent offset is necessary
because we stop at an odd state whose x+1 has dyadic
depth one. Indeed if k>=2, x_i+1=2^{k-i}3^i B until
i=k-1 and the next letter is not 1. The B here is an
odd mantissa, which may itself contain powers of 3;
writing B=3^q v exposes the **unchanged** prime-to-six
cofactor v. For k=1 the run is empty. At x=1 the true
trajectory never leaves a=2. Minus homogeneous a=2
similarly (b,d,u)->(b-2,d+1,u) while b>=3, as proved
in #1212. These are two genuine complementary transfers,
not an identification of one with the other.

## CP-03 — Two ternary cancellation apertures

Define signed inhomogeneities C_-=4-2^a, C_+=2^a-2.
For each positive rail z with source depth l=v3(z),
outgoing Z satisfies 2^a Z=3z+C. If C=0 then its
ternary depth increases exactly by 1. If C≠0 set
m=v3(C), k=min(l+1,m). Then
\[
 F=3z/3^k+C/3^k,\quad 2^aZ=3^kF.
\]
For nonzero Z, v3(Z)=k+v3(F). When l+1≠m,
v3(F)=0. When equal, the signed unit sum F may give
arbitrarily deep extra carry. If F=0 retain the
terminal zero event; do not assign v3(0).
For a odd the minus carry has m=0, hence d'=0.
For a even the plus carry has m=0, hence q'=0.
In fact y≡(-1)^a mod3, so after every arrow exactly
the parity-selected ternary rail is active (minus
for even, plus for odd), with the exact minus zero
exception at y=1.

For even a>=4 the minus depth is
m=1+v3(a/2-1); for odd a>=3 the plus depth is
m=1+v3((a-1)/2). Derive by the elementary LTE
identity v3(4^j-1)=1+v3(j): if 3∤j geometric sum
is j mod3 after dividing by 4-1, then cubing a number
≡1 mod3 adds exactly one valuation since
t^2+t+1≡3 mod9. For example 69->13 and 101->19
both a=4,b=2,d=0, but d'=1 and 2 respectively.

Alive native moving-source resonance controls for k>=2:
\[
 x^-_k=5+32\,3^{k-1}
 \stackrel{a=4}{\longmapsto}1+2\,3^k,
\]
\[
 x^+_k=16\,3^{k-1}-3
 \stackrel{a=3}{\longmapsto}2\,3^k-1.
\]
In the respective rail l=0,m=1 and outgoing ternary
depth k (extra k-1). Direct inversion verifies exact
odd arrow. Thus no uniform cap on extra ternary carry
based just on a and the starting ternary depth, even
with starting dyadic depth fixed on both families.
This is a finite varying-source obstruction, not an
infinite nonmerging fixed-source trajectory. Both
the signed sum and all prime-free factors are kept.

## CP-04 — Authentic bipolar Ping-Pong and both Gamma kernels

On live minus edges use parent centered PP:
r_-=a+b'-b, s_-=d+1-d',
rho_-=2^a(y-1)/(3(x-1))=2^{r_-}3^{-s_-}u'/u.
For the plus rail set r_+=a+p'-p, s_+=q+1-q',
\[
 \rho_+=2^a(y+1)/(3(x+1))
 =2^{r_+}3^{-s_+}v'/v.
\]
Its common-minimum PP reference is a=1:
\[
 2(y+1)=3(x+1)-(2^a-2)y.
\]
Thus K_+=-(2^a-2)y; plus PP common charge is
1+p'-p, separate skew a-1. r_+=0 iff a=1
(otherwise p=1 and r_+>=a), whereas live r_-=0
iff a=2. The signed ternary losses may be negative;
primitive cofactor changes are essential.
At merger minus rho=0 and no minus valuation computed;
plus raw edge continues even on 1 and has r_+=2 at
every subsequent steady clock. For live budget observables
stop **both derived streams** at the merging edge, zero
extend them, and preserve the entire original raw tape.
Do not classify the actual plus vacuum reference as silence.

With q_-=3/4, q_+=3/2, actual branch drives
\[
 f^-=(1-2^{a-2})y,\quad f^+=(1-2^{a-1})y
 =2 f^--y.
\]
The two Duhamel histories are coupled, not independent:
z'_±=q_± z_±+f^±. The parent absolute Gamma
P_N x_N=H_N x_0+C_N, P_N=2^{sum a}, H_N=3^N,
gives both signed affine carriers
\[
 P_N(x_N\pm1)=H_N(x_0\pm1)+C_N\pm(P_N-H_N).
\]
The code replays plus convolution against the raw Gamma
frame and preserves the parent minus, lag-one PP and signed
carry as separate source observations. Plus homogeneous
mode is unstable, minus stable; their physical interpretation
is not assumed.

## CP-05 — Joint charge, product rail and primitive compensation

For every live arrow let B=b+p, D=d+q, U=uv;
x^2-1=2^B3^D U. The product correction is not free:
\[
 2^{2a}(y^2-1)=9(x^2-1)+6x+10-2^{2a}.
\]
Hence
\[
 \rho_-\rho_+=2^{r_-+r_+}3^{-(s_-+s_+)} U'/U .
\]
In particular the signed primitive log changes exactly
compensate the signed prime valuations and product
inhomogeneity. The raw product forcing can have either
sign. The unnormalized product primitive is neither monotone
increasing nor decreasing: actual 7->11->17 gives U=1,5,1.
Retain both factors rather than erasing sign and cofactor.

Exact all-live N-clock telescopes:
\[
 R_-=A_N+b_N-b_0,\quad R_+=A_N+p_N-p_0,
\]
\[
 R_-+R_+=2A_N+B_N-B_0\ge 2N+3-B_0,
\]
\[
 R_--R_+=(b_N-p_N)-(b_0-p_0).
\]
No independent recharge on a homogeneous rail, but the other
rail charges. Both lower envelopes are linear on every
surviving trajectory; neither a signed imbalance nor
normalizing the product implies an upper supply constraint.
Cumulative two-rail loss is 2N+D_0-D_N. The exact product
of the complete rho terms equals 2^{2A_N}(x_N^2-1)/
(9^N(x_0^2-1)); finite cut composes by endpoint cancellation.

Extend the #1215 stripped-height decomposition to both rails:
w_-=log2(x/2^b), w_+=log2(x/2^p), lambda=log2 3,
eta=log2(1+1/(3x)). Then, on live edges,
\[
 r_\pm=\lambda+\eta+w_\pm-w'_\pm.
\]
The reciprocal injection is shared exactly, and w_+-w_-=b-p.
The two positive Dirichlet charge series have separate
stopped lanes but the same lambda and eta parts on survivors.
Their signed difference is the exact transported depth
coboundary, not automatically summable on every survivor.
Since both b_N and p_N<=log2(x_N+1),
R_±<=sum log2(3+1/x_i)+log2 x0-depth_0+
log2(1+1/x_N); where "depth_0" is b0 or p0.
This is a linear bound, also valid for stopped streams with
an enlarged fixed constant after merger. For never-repeating
x_i, reciprocal injection's mean tends zero and #1215
estimates apply unchanged. Thus each live stopped spectral
lane has lower/upper singular strength in [1,lambda]
on hypothetical escape, both equal the same cycle mean
c>lambda on nontrivial periodicity, and both zero on
merger. This uses Abel summation and the separate live
lower bounds R_±>=N+1-depth_0. A bounded depth imbalance
is sufficient to remove the relative singular difference;
it is not established universally. Two exact Oily harmonic
log-clock defect ledgers are computed separately from the
actual charges; their finite relative defects alone do
not pay either absolute budget.

## CP-06 — Sharp primitive coercivity, two clocks rather than one

This is the main new observation. Let
\[
 M(x)=\max(u(x),v(x)),\qquad
 P(x)=\max(M(x),M(Tx)).
\]
At x=1 use the plus primitive 1 and the explicit minus
zero marker. For every positive odd x:
\[
 \boxed{(x-1)/8\le P(x)\le3(x+1)/4.}
\]
Here the primitive cofactors are **full integers**, not
finite residues. Proof by exhaustive arithmetic regimes:

1. If the minus rail has b=1,d=0, it exposes u=(x-1)/2.
   If plus has p=1,q=0 it exposes v=(x+1)/2.
2. Otherwise the deep binary rail has zero ternary depth,
   because exactly one binary depth is 1 and at most one
   ternary depth is positive. If this is minus with b=2
   or 3, u=(x-1)/2^b >=(x-1)/8.
3. If the deep minus rail has b>=4, a=2 and b'=b-2>=2,
   d'=d+1=1. Hence at y the plus rail has p'=1,q'=0,
   v'=(y+1)/2=(3(x-1)/4+2)/2 >=(x-1)/8.
4. If the deep plus rail has p=2, v=(x+1)/4.
5. If deep plus p>=3, a=1, p'=p-1>=2, q'=q+1=1.
   Thus the next minus rail has b'=1,d'=0;
   u'=(y-1)/2>= (x-1)/8.
6. x=1 handled separately. The upper bound uses
   each primitive <=(state+1)/2 and T(x)<=(3x+1)/2.

**Sharpness:** x=233->175. Rails
232=2^3*29, 234=2*3^2*13,
174=2*3*29, 176=2^4*11.
P(233)=29=(233-1)/8. No improvement of the universal
coefficient 8 for this observable. A one-clock version
with coefficient 8 fails: x=161, x-1=32*5, x+1=2*3^4,
M=5<20. Next clock repairs missing exposure.
No external S-unit theorem needed.

For x>=3, x/12<=P(x)<=x. Thus log2 P(x) and
log2 x differ by at most log2 12 uniformly. Also
w_-+w_+=2log2 x-B with
log2 x-log2(8/3)<=w_-+w_+<=2log2 x.
Consequently
\[
 \log_2 P-\log_2(8/3)\le w_-+w_+
 \le2\log_2 P+2\log_2 12 .
\]
This is genuine local coercivity linking the elusive
primitive carrier and the exact previous spectral height
lane, not a postulated monotone potential. It proves
no universal upper bound on P. Any nonrepeating
trajectory has x_n->infinity and therefore P(x_n)->infinity.
If a source has bounded P throughout, then x bounded and
eventual periodicity follows; conversely eventual periodic
orbits (including merger) have bounded P. Finite liminf
of its Cesaro mean also implies eventual periodicity,
since escape forces all sufficiently late P>K for each K.
Exclusion of hypothetical nontrivial cycles requires
a separate mechanism.

**Finite hitting certificate:** for certified basin H=4095,
if at any actual arrow full primitive pair P<=511, then
x<=8*511+1=4089<=4095 and source eventually reaches 1.
Equivalently all never-merging trajectories have every
P>=512. Receipt verifies the parent's all-2048 exact
terminating basin traces, cap 256, maximum 87. Failure
of the sufficient test is not nonconvergence; neither
can finite residues prove a full integer upper bound.
The certificate uses the raw P even at merger, not
the stopped derived zero.

## CP-07 — Primitive-capacity spectral trichotomy

Stop the primitive budget stream just before first
merging arrow, retaining the raw pair observation at
that arrow; otherwise B_n=P(x_n) on live edges.
For an integer capacity K>=1 put C_n=min(K,B_n).
Define the exact positive finite-cap spectrum
\[
 Z_{x,K}(s)=\sum_{n>=0} C_n/(n+1)^s,\quad\Re(s)>1 .
\]
Its normalized Dirichlet and ordinary Abel strengths,
and logarithmic harmonic mean, all exist:
- merger: finite support, strengths 0;
- hypothetical escape: P(x_n)->infinity, eventual
  C_n=K, strengths K for *every fixed K*;
- nontrivial eventual cycle: C_n periodic and
  strengths equal its actual cycle mean min(K,P).
  For K beyond the finite peak this becomes constant
  independent of K; it is >=512 for K>=512 by the
  proved finite basin. For escape no finite saturation
  plateau in the cap parameter exists.

Proof: eventually constant or eventually periodic
bounded sequences have cumulative sum cN+O(1), use
Abel summation. For any finite actual prefix M, the
unseen normalized Abel tail <=K z^M (0<z<1);
integer Dirichlet exponent s>=2 tail <=K/((s-1)M^{s-1}).
If merger observed, both exact tails zero. This gives
a computable family of rigorous enclosures, not an
infinite verdict from a finite observation. At K=512,
hypothetical survivors have C=512 on every live arrow;
this particular cap is a two-way *asymptotic* diagnostic,
not additional proof of no survivor. Full primitive
mean below 512 on a fixed origin would force merger.
This criterion requires independent upper coercivity,
not just bounded cap. All frequency units declared;
no entanglement or physical speedup inferred.

## CP-08 — Joint CRT observer: exact finite pullback and nonseparation

Observe on each rail its exact depths and its primitive
cofactor mod m, m a positive multiple of 6. The depth
and primitive residue (b,d,z) determine
x≡1+2^b3^d z mod m 2^b3^d (minus), and similarly
x≡-1+2^p3^q t mod m 2^p3^q (plus).
Their compatible intersection is exactly one residue
class modulo
\[
 m\,2^{\max(b,p)}3^{\max(d,q)}.
\]
Existence is the ordinary gcd compatibility of the two
congruences, uniqueness mod lcm. Because m contains 2
and 3 and the residues are prime to six, every positive
odd point of the intersection has the exact stated
depths and residues. The explicit minus zero marker
is a distinct singleton x=1, not a finite residue
pattern. Thus joining authentic CUCC reports provides
a lawful mixed-power aperture refinement, not mere
multiplication of independent likelihoods.

Finite information cannot certify the coercive integer
bound. For any all-live N-clock source word let A_N=sum a,
B=max depth of either binary rail over all N+1 states,
D=max depth of either ternary rail. For any k>=1 choose
another seed
\[
 x'_0=x_0+k\,m\,2^{A_N+B+1}3^{D+1}.
\]
Inductively the actual valuation word is unchanged:
x'_i-x_i=3^i(x'_0-x_0)/2^{A_i}, divisible by
2^{a_i+1} at every pre-arrow source, preserving exact a_i.
The difference is also divisible by m2^b3^d for both
rails with an extra 2 and 3; it preserves exact depths
and cofactor residues. All finite joined reports coincide
at every clock, but absolute primitive P eventually
becomes arbitrarily large as k grows (coercivity).
These are lawful aliases on changing origins and fixed
finite history, not an unbounded actual fixed-source orbit.
No further reading of the same finite report can identify
the exact seed. Independent complete-period CRT census
and native aliases executable.

## CP-09 — Riemann–Zappa joint geometry and preservation of chronology

On the actual fixed cohort of N marked arrows, report each
rail before and after, together with its joined pair.
For any ordered pair of occurrence marks, let I_-, I_+
be marginal equality indicators. Then exact joint indicator
I_C=I_- I_+. Count all pairs including diagonal at each
endpoint; joint collisions <= each marginal collision
count. Difference is exact conditional lost-pair debt,
nonnegative at a cut but temporal differences signed.
For each lane L, the temporal change is sum over all
ordered off-diagonal pairs of I'_L-I_L; preserve signed
lags h=j-i, chronological exclusions abs(h)=1 and
remaining currents. Finite RZ Dirichlet polynomials
sum_h J_{L,h}/|h|^s for s=0,1,2, split exclusions.
The parent raw fixed-aperture PP RZ at modulus
2^{v2(m)}3^{v3(m)} is replayed on the identical occurrence
set and raw signed gap pair; both primitive reports
refine its equality. All native pair events remain in
the receipt; no arbitrary recoding of varying depths as
a constant q charge. Normalize collision counts by N^2
for purity. A normalized aperture or pair current retains
only equivalence classes; the CRT aliases preserve all
these joint/marginal reports and currents while primitive
magnitudes differ. This severs the invalid inference
"complete finite projected report equals full primitive
budget." Carry-preserving observation is the ambient
marked carrier, not uniform finite compression. No
physical ER=EPR, metric/gravity or quantum claim.

## CP-10 — Verdict and next discriminating probe

We have proved a sharp proper two-clock observation map
from the paired primitive integers to arithmetic magnitude,
exact dual prime transfer/branch resonance and the
associated two-rail spectral geometry. The primitive
cofactor is the place-free remainder on the author rail,
and the complementary cofactor observes what that
homogeneous rail conceals. The fixed-source global budget
is the still-open question: derive a native upper
constraint on persistent two-clock exposure and separately
rule out cyclic primitive mean >=512. In particular any
intrinsic fixed-origin bound or finite liminf mean would
exclude nonrepeating escape, but must not be claimed to
follow merely from finite source description, bounded
saturated capacity, or relative Oily finite part.
The paired signed compensation and exact matched/extra
charge ledger narrow the candidate. Next probe: renewal
over both homogeneous block types, with authentic
recharge/cancellation at each parity switch, seek
primitive product dissipation over return blocks rather
than on single edges (7->11->17 refutes naive monotonicity).
Use matched finite report aliases, arbitrary deep active
resonances, the sharp 233 witness, delayed inherited pulses,
and hard longer windows as controls. Preserve whole marked
source. Collatz, nontrivial-cycle exclusion, physical
ER=EPR or gravity, RZ-R/RO-R/OT-08 remain OPEN.
