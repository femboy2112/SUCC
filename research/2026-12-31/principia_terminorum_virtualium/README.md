# PRINCIPIA TERMINORUM VIRTUALIUM (TV)
## Virtual spectral completion as the boundary-condition differential of observer actualization

2026-12-31. Additive sequel to REALIZATIONIS DEFECTUS #1224.
**Scope:** exact finite-slot boundary/contact identifiability, frame response,
marked Gamma and Riemann-Zappa differential, hierarchy of residual echo
scales. No promotion of OT-08, RO-R, pi normality, RH, or physical claims.

### 1. Source and actualization (TV-01)

Fix the authentic BBP basis on original one-based force clocks \(n\ge1\):
$$
x_n=8n-7,\quad s=(0,3,4,5),\quad a=(4,-2,-1,-1),\quad
r_a(n)=\sum_i a_i/(x_n+s_i).
$$
Replacing a by any rational coefficient vector z defines a candidate, not
another authenticated source. Define the boundary moments
$$
B_q z=(\sum_i z_i s_i^j)_{0\le j<q},\qquad b_q=B_q a.
$$
In particular b_1=0, b_2=(0,-15), b_3=(0,-15,-59).
The boundary is the Laurent jet at infinity:
$$
\sum_i z_i/(x+s_i)=\sum_{j\ge0}(-1)^j (B_{j+1}z)_j x^{-j-1}\qquad(x>5).
$$
The higher moments are authenticated constraints of this fixed source,
not consequences of neutrality. The pole locations are supplied by
the carrier, not inferred from these moments.

Let I be the visible slots of a marked observer report, H its hidden
complement, h=|H|. Let v=P_I a be its zero-extended visible vector
(zeros are masking, never an assertion the hidden source values vanish).
Let J_H insert the hidden coordinates into the full basis. A lawful
completion satisfies
$$
B_q J_H c=b_q-B_q v.
$$
Existence follows from the actual source; inconsistent extra reports
must be rejected. The admissible completion fiber is affine:
c_0+ker(B_q J_H). This is the CUCC joint fiber of visible and boundary
observations on the same source, not a product of independent reports.
For 0<=q<=h the hidden moment matrix has rank q (Vandermonde on
distinct offsets), so the fiber has dimension h-q.

A single hidden slot and neutrality uniquely fix the virtual coefficient.
For I={0,1,2}, this is -1 in the prescribed fourth slot. With two
hidden slots neutrality alone leaves a line. The analytic pole is not
fictitious: virtuality specifies its role relative to the report,
constraint family and carrier. The hidden fiber is not independent
new arithmetic information.

### 2. Sharp mixed boundary and chronological contact (TV-02)

For distinct authentic positive force clocks n_1,...,n_L, add
the exact unwrapped observations r_a(n_l). Candidates agreeing with
all reports differ from a by a z supported on H with
$$
B_q z=0,\qquad \sum_{i\in H}z_i/(x_{n_\ell}+s_i)=0.
$$
Then the ambiguity fiber has dimension exactly
$$
\boxed{\max(0,h-q-L).}
$$
In particular q boundary moments plus h-q distinct chronological
contacts are necessary and sufficient for exact coefficient
identification on fixed support, irrespective of which distinct
positive force clocks are used.

Proof. Let
$$
D_H(x)=\prod_{i\in H}(x+s_i),\qquad
f_z(x)=P(x)/D_H(x),\quad
P(x)=\sum_{i\in H}z_i\prod_{j\in H,j\ne i}(x+s_j).
$$
The map z -> P is a bijection onto polynomials of degree < h:
evaluate at -s_i and divide by D_H'(-s_i), which is nonzero.
Vanishing of the first q Laurent coefficients at infinity is
equivalent to deg P < h-q (including the zero polynomial).
Since contact clocks have x_n>=1 and offsets are nonnegative, none
is a pole. L contacts impose divisibility by
\(\prod_\ell(x-x_{n_\ell})\). The remaining polynomial has degree
<h-q-L; hence the exact dimension, also for redundant contacts.
If q+L<h an explicit nonzero indistinguishable difference is
$$
z_i=\frac{\prod_\ell(-s_i-x_{n_\ell})}{D'_H(-s_i)}
\quad(i\in H),
$$
zero outside H. Its numerator has roots only at those contact
clocks. Every other positive force clock separates it. This
construction is independent of row reduction. Necessity is within
the unrestricted rational coefficient model; a prior discrete
alphabet or extra information can change it. h=0 is trivial.

Contacts can come from the original source Gamma,
r_a(n)=U_n-16U_{n-1}, U_0=0. They are marked chronological data
already paid for by the source, not independently chosen coefficients.
A binned/wrapped state lacks this guarantee; virtual information
cannot substitute for actual contact. If the needed U pairs are
already in the journal, no new independent data are purchased.
Otherwise the rank theorem states the missing contact, not a proof
of access.

Categorical interpretation: O=(P_I,B_q,(r(n_l))_l). Equality of
observations is the kernel pair of this linear map. The quotient is
its image, and any function constant on these fibers descends uniquely.
The mixed contact theorem separates the remaining kernel exactly at
q+L=h. This instantiates operational Yoneda/ASC AO-1 joint detection,
not a claim that finite readouts separate every causal object.

### 3. Boundary differential and gauge (TV-03)

Fix a rank-q boundary B and a right inverse R onto a specified
complement (e.g. q distinct pivot slots). The zero-extended section
and residual are
$$
c_R(v)=R(b-Bv),\qquad \kappa_R(v)=a-v-c_R(v).
$$
Thus \(B\kappa_R=0\), and \(a=v+c_R+\kappa_R\).
For hard masks choose pivots inside the hidden slots. For a weighted
actualization chart \(w_i\in[0,1]\), set \(v_i=w_i a_i\).
The real extension is affine; it models continuous reference-frame
variation, not an experimentally established physical observer.

For constant B,b,R the differential is exact:
$$
dc_R=-RB\,dv,\qquad d\kappa_R=-(I-RB)dv,\qquad
d(v+c_R+\kappa_R)=0.
$$
These equalities also hold for finite differences.
RB is a projection, (RB)^2=RB, ker(RB)=ker B. Boundary-imposed
spectral changes and boundary-invisible changes partition the
actualization differential. Changing to another right inverse S gives
$$
c_S-c_R=(S-R)(b-Bv)\in\ker B.
$$
The kernel carry changes by its negative; the full source is unchanged.

For differentiable B(t),b(t),R(t) with B(t)R(t)=I on a constant-rank
patch, differentiation yields
$$
\dot c=\dot R(b-Bv)+R(\dot b-\dot Bv-B\dot v),\qquad
B\dot c=\dot b-\dot B(v+c)-B\dot v.
$$
The second relation is independent of how a section is chosen. If the
boundary is reframed on the same source use b(t)=B(t)a. Rank jumps
need a new chart; no global smooth inverse or spacetime curvature
is asserted.

**Gauge vs path dependence.** On a common basis the additive
transition c_G-c_F telescopes around any closed chart loop. With
invertible basis transports T_GF satisfying T_HG T_GF=T_HF, use
\(\Delta_{FG}=c_G-T_{GF}c_F\), so
\(\Delta_{FH}=\Delta_{GH}+T_{HG}\Delta_{FG}\).
The loop discrepancy is zero for identity loop transport and is
(I-T_loop)c_F otherwise. Thus an endpoint-derived differential
is a coboundary, not evidence of intrinsic holonomy. Nontrivial
holonomy would require an independently justified nonflat carrier
transport or explicitly lossy composition.

Counterexample to boundary-only descent: E_A hides slots (0,1) and
completes on pivot 0; E_B hides (1,2) and completes on pivot 1.
Both are idempotent neutral sections. From a=(4,-2,-1,-1),
$$
E_BE_Aa=(2,-1,0,-1),\qquad E_AE_Ba=(1,0,0,-1).
$$
Their difference (1,-1,0,0) is neutral and observable by every
positive force clock. Each step fed its altered candidate into the
next. This is a **projection artifact**, not holonomy of the actual
source a. Retaining the actual kernel carry restores a on both routes.

### 4. Original-origin J*0 and Gamma (TV-04)

On any fixed marked H-clock force block beginning after n, define
the finite integer-clock rail
$$
{\cal J}_{n,H}(z)=\sum_{t=1}^H\sum_i
\frac{z_i}{x_{n+t}+s_i}\delta_{H-t}.
$$
Delta support here is the lag coordinate of the authentic N-encoded
J*0 encoding; the absolute force clock, pole, denominator and signed
coefficient are retained in the ordered convolution journal. This is
the declared finite BBP specialization, not a claim that arbitrary
source encodings reduce to these four slots. Evaluation at
\(\delta_j\mapsto16^j\) yields the local marked displacement
G_{n,H}(z)=U_{n+H}(z)-16^H U_n(z), with
$$
U_n(z)=\sum_{\ell=1}^n16^{n-\ell}r_z(\ell).
$$
Prefix Gamma is triangular, invertible by successive subtraction,
and tied to origin zero. The coefficient decomposition commutes
with evaluation and linear Gamma:
$$
G(a)=G(v)+G(c_R)+G(\kappa_R).
$$
Every signed product and prefix survives. Folded cancellation does
not erase ancestry. If the chart varies over source time, the same
equality holds entrywise, but applying a single current-frame projector
to accumulated history need not commute with a changing projector;
no such equivariance is assumed.

### 5. Unresolved moment determines the next echo scale (TV-05)

Let z be a fixed nonzero coefficient difference in the four-slot
carrier. Let q be its first nonzero moment (0<=q<=3 by Vandermonde).
Write \(\lambda=(-1)^q\sum_i z_i s_i^q\ne0\),
\(S=\sum_i |z_i|s_i^{q+1}\) and \(f(x)=\sum_i z_i/(x+s_i)\).
Taylor's theorem on t=s_i/x>=0 for (1+t)^(-1) and (1+t)^(-2)
gives the exact remainder estimates
$$
|f(x)-\lambda/x^{q+1}|\le S/x^{q+2},\qquad
|-f'(x)-(q+1)\lambda/x^{q+2}|\le(q+2) S/x^{q+3}.
$$
Indeed the normalized derivatives of orders q+1 have respective
absolute upper bounds 1 and q+2 on t>=0. For
\(x>\max(2S/|\lambda|,2(q+2)S/((q+1)|\lambda|))\),
both leading signs are fixed. Absolute derivative is between
\((q+1)|\lambda|/(2x^{q+2})\) and
\(3(q+1)|\lambda|/(2x^{q+2})\).

Fix C>=2, B sufficiently large for the cutoff, n,m in [B,CB], and
integer \(1\le |k|\le B^{q+1}\). Use the least positive integer H
with \(|k|16^H\ge B^{q+1}\), hence <=16 B^(q+1).
When H<=B, every x in the comparison lies between B and 8(C+1)B.
Integrate the derivative bounds over each force-clock step (dx=8),
multiply by positive Gamma weights, and sum geometric factor
(16^H-1)/15. Since \(|k|(16^H-1)\ge(15/16)B^{q+1}\),
$$
\boxed{c_{z,C}|m-n|/B
\le |k(G_{m,H}(z)-G_{n,H}(z))|
\le C_z |m-n|/B}
$$
with \(c_{z,C}=(q+1)|\lambda|/(4[8(C+1)]^{q+2})\) and
\(C_z=192(q+1)|\lambda|/15\). For m>n the echo before multiplication
by signed k has sign -sign(lambda); reverse orientation reverses sign.
For polynomial modes bounded by B^a with a<q+1, H=Theta(log B).
This is a new hierarchy of critical chronological scales:
$$
H_{\rm crit}(z)\simeq\log_{16}(B^{q+1}/|k|).
$$
This is an **unwrapped real** echo theorem; general residuals need
not have RD's native <1/4 no-wrap bound. At a comparable shell the
range is bounded by a fixed constant for fixed z,C, not necessarily
<1/2. No selected target-bank containment follows.

Calibrations:
- Delete fourth pole without restoring neutrality: first nonzero
  moment 0, force order B^-1, horizon B/|k|.
- Hide (2,3) with q=1, put correction on pivot 2:
  particular (4,-2,-2,0), residual (0,0,1,-1), first moment -1.
  Order B^-2, horizon B^2/|k|. A wrong spectral allocation can
  survive neutrality and appear at the same order as the native force.
- Hide (1,2,3), impose first two authenticated moments, pivot (1,2):
  particular (4,-1,-3,0), residual (0,-1,2,-1), second moment -2.
  Order B^-3, horizon B^3/|k|.
- Hide all four, first three moments leaves one dimension of ambiguity,
  order B^-4. Independent polynomial control certifies it.
- At full contact rank the residual vanishes; no residual horizon.

No fixed finite rational residual is identified with the actual
infinite BBP continuation tail. That tail is separately accounted
for in RD-07 and remains the central OT-08 obstruction.

### 6. Native Riemann-Zappa of the completion boundary (TV-06)

Work at original-zero clocks in a declared native atlas (M=16^m,
depth d=4m, same cell and eligible pair marks as RZ).
Let A_n,C_n,K_n be unwrapped prefix Gamma states of v,c,kappa.
U_n=A_n+C_n+K_n. Define
$$
b_n=\lfloor MA_n\rfloor,\quad c_n=\lfloor MC_n\rfloor,\quad
k_n=\lfloor MK_n\rfloor,\quad
\eta_n=\lfloor\{MA_n\}+\{MC_n\}+\{MK_n\}\rfloor.
$$
Then eta is in {0,1,2}, even for negative components (floor, not
truncation), and
$$
W_n=\lfloor MU_n\rfloor=b_n+c_n+k_n+\eta_n.
$$
Retain unwrapped stages: explicit, then boundary, then kernel, then
integer seam. Reduce modulo M only for native low-bit labels.
Final stage equals existing raw_word on verified original conductor
tower. CUCC sheet records clock, visible residue and completion tuple
(c_n,k_n,eta_n); a joint mark determines the full native label.
Marginal combination is not a replacement for this source.

For each actual marked pair (n,m), stage u=0..3, depth j define
\(I_j^u=1_{2^j\mid W_m^u-W_n^u}\), including I_0=1.
Existing RZ primitive shell is
\(S_j^u=2^j I_j^u-2^{j-1}I_{j-1}^u\), equal to the exact primitive
dyadic character sum in RD-06. The native frame_current is
\(D_j^u=I_j^{u+1}-I_j^u\), positive for a merger and negative for a
split. Thus the exact **completion boundary differential** is
$$
\boxed{S_j^{u+1}-S_j^u=2^j D_j^u-2^{j-1}D_{j-1}^u.}
$$
First stage pays the chosen spectral section, second pays the kernel
ambiguity, third pays nonlinear floor carry. Stage shell changes
sum exactly to full-minus-explicit shell. This persists under
normalization 2/(N L_cell) and any finite signed lag/epoch weights
on the same marked pairs. Absolute variation keeps all three
increments and may strictly exceed net variation. The probe sums
absolute increments with the native nonnegative normalizer; it does
not equate signed with absolute charges.

Equivalently, at a declared dyadic frequency the character of the full
integer gap is the product of explicit, boundary, kernel and seam
gap characters. The **primitive sum does not distribute additively**
over the gap components. The identity above uses actual successive
frame currents, not fabricated additive pole charges. A marked RZ
completion differential is not a Euclidean norm of dc, physical
energy or continuous angular Fourier coherence.

### 7. Remaining dependency

A sharp finite criterion tells when virtual completion is
source-identifying; a hierarchy tells when unresolved differences
become visible. The completion is a relative property of the
observer report and boundary constraints. In the authentic CUCC
joint object the kernel is the precise residual not paid by the
chart; changing a splitting cannot create a new degree of freedom.

A residual can remain spectrally silent for many clocks. Adding an
authenticated moment or mixed contact raises rank and eliminates
a dimension, not statistical coherence of the completed irrational
orbit. RZ gives an exact marked frame crossing including the seam,
not a uniform exhaustion theorem for selected Talisman log-charge.
RD-10/OT-08 remain Dark. Next lamp: constrain the actual selected
two-time phase numerator and infinite-tail compensation natively,
with RD's residual bank intact. Not another assertion of finite
rank uniqueness.
