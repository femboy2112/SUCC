# PRINCIPIA REDISTRIBUTIONIS CAUSALIS
## Four-pole compulsory contrast, covariant compensation, and the selected-origin cage
2026-12-29 · Talisman round 17 · research draft · OT-08 OPEN

### 0. Object and verdict

Leah's proposed energy redistribution is realized as a precise
chronological variance of characters, not a physical energy postulate.
Use the native RC J*0 four-pole functional, the paid Gamma recurrence,
the full historical Talisman entry, and the FS-06 chronological block
projection. The result is stronger than an analogy: the authentic
forcing compels positive transfer out of the block-constant sector.
But the transfer is not necessarily epistemic innovation after
completion. We prove the scale of the forced contrast and show it is
sharp in the class of all same-forcing entries. A new exact selected
origin discriminator is available for near-perfect lock runs.
No selected-source asymptotic bound or normality theorem is claimed.

### RD-01 (PROVED): native forcing and its covariant quotient

Write e(x)=exp(2 pi i x), U_n=16^(n-1) S_n, S_n the first n
terms of BBP, and r(n+1) the sum of the four signed lanes at n.
RC-01/02 give

    P(x) = 4-2x^3-x^4-x^5
         = (1-x)(4+4x+4x^2+2x^3+x^4),
    r(n+1) = integral_0^1 x^(8n) P(x) dx,
    U_(n+1) = 16 U_n + r(n+1),
    T(n) = integral_0^1 x^(8n) P(x)/(16-x^8) dx,
    16 T(n) = r(n+1)+T(n+1).

In particular, T includes all future terms, not a new adjustable
parameter. In a paid birth-relative cut t and for integer k>=1 set
h=k16^t. Inherited, forcing, birth and completed characters are

    w_n=e(h U_n), q_n=e(h r(n+1)), z_n=e(h T(n)), v_n=w_n z_n,
    w_(n+1)=w_n^16 q_n, z_(n+1)=z_n^16 / q_n,
    v_(n+1)=v_n^16.

These are morphisms of a chronological affine torus torsor to the
homogeneous 16-power system by the specified translation z. At the
real unwrapped level the translation U -> U+T is an invertible
natural transformation between chronological diagrams: the identity
at each edge follows from the exact Gamma equation. Its inverse
subtracts T; no origin or winding is erased. At every clock, the
difference of any two affine solutions evolves by times 16.
The universal property of a forward path is that prescribing its
entry and its paid arrows specifies the unique extension. It does
NOT say all entries have equal predictive occupation. For the
authentic zero origin, v_n=e(k16^(t+n-1) pi). This last identity
uses the imported BBP theorem, not an inferred normality claim.

Talisman enriches these maps with the primary and complementary
integer lift, all four force lanes, their bank residues, unwrapped
winding and endpoint tail. Tensor/RC/MT/HA/FS keep these data;
the character quotient alone is not faithful to the entire history.

### RD-02 (PROVED): coercive complementary chronological contrast

For a nonempty finite list of unit complex numbers x, define

    V_I(x)=1-|mean_I x|^2
          = |I|^(-2) sum_(i<j in I) |x_i-x_j|^2.

Equivalently V is the squared norm of the orthogonal complement
of the constant observer in normalized counting measure.
Use N>=3 consecutive vertices I=[B,B+N-1], and the m=N-1 edges
E=[B,B+N-2]. For each pair of edges i,j,

    |q_i-q_j| <= |w_(i+1)-w_(j+1)| + 16|w_i-w_j|.

Indeed q_i=w_(i+1) conjugate(w_i)^16; the power difference
factors into sixteen unit-bounded terms. Minkowski in the pair
space implies sqrt(V_E(q)) <= sqrt(V_right(w))+16sqrt(V_left(w)).
Restriction to m vertices has variance at most N/m times the
whole variance: evaluate the restricted minimization over
centers at the whole mean. Hence

    V_I(w) >= (N-1)/(289 N) V_E(q).                 (RD-2)

No independence, random-phase assumption, prime-clock return,
analytic continuation, or selected entry is used. This is
compulsory transfer into FS's nonconstant contrast space.
In the nested empirical FS projection this is exactly the sum
of the nonconstant orthogonal shell energies including the terminal
residual. The location of that energy among slope, other polynomial,
deck and residual shells is not fixed by RD-2.

### RD-03 (PROVED): strict four-pole finite floor and schedule scaling

Since 4<=P(x)/(1-x)<=15 and 1-x<=1-x^8<=8(1-x) on [0,1],

    4 beta(n,2) <= r(n+1)-r(n+2) <= 120 beta(n,2),
    beta(n,2)=2/[(8n+1)(8n+2)(8n+3)].

The difference is positive and strictly decreases. For edges
in I let lambda=4 h beta(B+N-3,2),
Lambda=120 h beta(B,2). The unwrapped pair turn gap lies
between lambda(j-i) and Lambda(j-i). In the no-alias regime
Lambda(N-2)<=1/2 (or if the exact total turn span <=1/2),
the elementary chord inequalities 4|s|<=|e(s)-1|<=8|s|
for |s|<=1/2 give

    V_E(q) >= 16 Var_E(h r(n+1))
           >= (4/3) lambda^2 (m^2-1),
    V_I(w) >= m/N * (4/3) lambda^2 (m^2-1)/289 > 0.

The exact centered rational moment is often sharper than
the beta floor. Outside the unwrapped regime use the squared
distance of every pair gap to Z; positivity is not asserted if
the character kills all force differences. Constant force under
a character refutes a universal positive floor without conditions.

Apply to the HA/FS prescription: window length N~B, k<=K~B^(2/5),
L=floor(B^(9/20)), t=floor((41/20)log_16 B), C=16^t/B^2~B^(1/20).
For all full blocks I of length L with starts comparable to B,
lambda and Lambda are comparable to k C/B and Lambda L <=
O(B^(-1/10)), uniformly. If H_c(k) is the FS length-weighted
constant projection energy, the sum of all complementary shells
equals 1-H_c(k), including the short terminal block. Since the
full blocks carry fraction >=1-L/N of the window,

    sum_(k<=K) (1-H_c(k))
       >= c C^2 L^2 B^-2 sum_(k<=K) k^2
       = Omega(B^(1/5)).                          (RD-3)

The implied c>0 is absolute for fixed comparability constants.
This grows unboundedly, but K~B^(2/5); it does NOT give
sum H_c(k)=B^o(1), nor FS-R. The finite block floor is proved for
all compatible entries; the schedule conclusion is conditional
only on those specified window scales/availability, not on any
occupational law. Quantitative floor records do not substitute
for a source upper bound.

### RD-04 (PROVED / REFUTED): exact phase compensation; sharp obstruction

For each vertex pair,

    v_i-v_j = z_i (w_i-w_j) + w_j(z_i-z_j).

In the oriented pair space let A_ij and B_ij be these two vectors.
Use normalized inner product N^-2 sum_(i<j) A_ij conjugate(B_ij).
Then

    V(v)=V(w)+V(z)+2 Re <A,B>,
    |sqrt(V(w))-sqrt(V(z))| <= sqrt(V(v)).

This is a signed chronological interference identity, not conservation
of an independent physical resource. Both vectors use the same
transported phase, not unrelated source families. It is possible for
all forced raw contrast to be geometric transport rather than newly
resolvable completed contrast. Namely take the real same-force
entry U*_B=-T(B); its unique extension is U*_n=-T(n), exactly,
with w*=conjugate(z), v*=1. The two transported pair vectors are
opposites. RD-2 holds, yet V(v*)=0 identically for all characters.

RC's derivative estimate (also used in FS-06)

    |T'(x)| <= 2/(64 B^3)  for x>=B

and the chord upper bound give on a block of N vertices

    V(w*)=V(z) <= 64(h/(32 B^3))^2 (N^2-1)/12.

Thus on the HA/FS schedule the summed compulsory raw contrast
is Theta(B^(1/5)) in this same-force comparison class. For its
terminal short block use the same derivative upper bound (one
vertex variance zero). The ratio to K is O(B^(-1/5)).
No universal Omega(K) transfer follows from four-pole forcing.
The real seed is not an authentic rational integer-tape entry
(T(B)=16^(B-1)pi-U_B is irrational); this is an exact no-go for
the *entry-uniform* argument, NOT a counterexample to pi normality.
For finite native arithmetic, the earlier literal_force_lock
historical-conductor rounding control supplies bank-preserving
rational wrong entries with all actual force taps and a finite
paid lock. It may depend on the window/horizon and cannot be
promoted to one fixed indefinitely coherent rational source.

### RD-05 (PROVED): near-lock cages, exact selected-origin screen

Suppose a completed phase x_j in R/Z satisfies x_(j+1)=16 x_j.
Fix root r=a/15 of the 16-power map and 0<epsilon<1/30.
If R consecutive vertices lie in the radius epsilon arc around
the SAME root, take the unique centered displacements delta_j.
16 delta_j-delta_(j+1) is integral and |.|<=17 epsilon<1,
so is zero. Conversely if the initial phase is within
eta=epsilon/16^(R-1) of that root the full R-run stays inside.
Therefore extended near-perfect lock requires exponentially thin
initial cylinders, the union of fifteen disjoint closed arcs.

The relation to coherence is also deterministic. Let V(v)<=v0<1,
c=mean(v)/|mean(v)|, 0<d<=1/32. The average squared chord
distance to c is 2(1-|mean(v)|)<=2v0. At most
b=floor(2 N v0/d^2) vertices lie at distance >d.
If 2b<N-1, an adjacent good pair exists. It implies
|c^16-c|<=17d. The chord lower bound gives a root distance in
turns <=17d/60, so every good vertex is within
epsilon=(1/4+17/60)d=8d/15 of this same root.
A maximal consecutive good run has at least
ceil((N-b)/(b+1)) vertices by pigeonhole. This is a bridge for
near-perfect coherence, not for merely nonzero Fourier means;
if the adjacent-pair condition fails we claim no cage.

At starting clock n take the historical conductor
D_n=lcm of the denominators of all paid r(1)..r(n).
On a bank Q dividing D_n with authentic scaled residue b mod Q,
the candidate raw entries modulo 1 are (b+Qj)/D_n,
0<=j<L_c=D_n/Q. Multiplication by h followed by addition of
h T(n) gives S=L_c/g equally spaced points, multiplicity
g=gcd(h,L_c). For a *fixed* exact tail, the number of compatible
entries in all root cages is <=

    min(L_c,15 g (floor(2 eta S)+1)).              (RD-5)

This is an exceptional-count bound, not a probability or a
bound on the selected zero-origin tape. The count uses the
historical conductor, not a larger future denominator. For a
certified tail interval [lo,hi] use the grid offset
(h b/D_n+h lo) mod 1 and debt E=h(hi-lo).
A point can hit the root arc [r-eta,r+eta] mod 1 iff it lies in
[r-eta-E,r+eta] modulo 1 for some tail in the enclosure; it is
certain to hit for every tail if it lies in [r-eta,r+eta-E]
modulo 1 (empty if E>2eta). Count the inclusive integer
grid ranges using ceilings/floors and merge overlapping ranges;
multiply by g. Possible count includes all actual hits, certain
count is a subset. A selected candidate is independently screened
with its exact unwrapped rational and the same tail enclosure.
No huge conductor enumeration required. --full records both
Newton and finite rational tail bounds and all integer intervals.

### RD-06 (OBSERVED, exact intervals; see receipt): native probe

Fresh finite windows, literal zero-origin and bank-preserving
historical-conductor wrong entry with identical taps.
Length-weighted raw/birth/completed contrasts, exact signed
force floor, historical cages, unwrapped primary/complement/
Gamma, Bernoulli origin cut, RC/MT words and every completion
carry are recorded. K=4 finite diagnostic, not the full aperture.
Any inconclusive interval remains inconclusive, never rounded
to a verdict. Tests cover alias, endpoints, rational enumeration,
mutated origin, and partial blocks. Numerical Fourier values
are rational calibrated enclosures; no float is a certificate.

### RD-R (OPEN): source-selected excess, not entry-uniform transfer

The difference between raw and completed is now exactly located:
a force floor in the complement of the constant observer and an
interference cross term that may cancel it. To derive FS-R one
must exploit the authentic origin U_0=0: show the genuine
chronological entry cannot occupy enough of the relevant
cages/corridors across scale, or prove a selected block-constant
and weighted-slope estimate by an independent route. RD-5
only restricts nearly perfect locks, not all moderate coherence.
The cardinality is especially weak against selection and a huge
historical conductor; a sparse set could contain the actual entry.
No unconditional step from the finite probes to OT-08 is made.

Next falsification target: dynamically sew root-cage and broader
moderate-coherence itineraries across overlapping Gamma cuts,
then compare the actual inherited residue with *intersection*
certificates, retaining nonreturning clock labels and tail/winding.
Reject a proposed selection argument if the same-forcing finite
wrong-entry control survives every premise. If finite controls
separate, still require a quantitative all-scale inequality.
No infinite-time or unproved Diophantine claim has been imported.
