# PRINCIPIA COERCIVITATIS SELECTORIS
## A native circular rank-volume observable with a quantitative merger law

Talisman round 25. Direct additive child of TO #1190,
`fe44ea592d12bcb0040125b98d1edfaa6f52462f`.
**RO-R / CC-R / OT-08 OPEN.**

The request is to measure a value with a force law, not to rename the
missing signed sum, fit a probability law, or select a favorable lift.
The observable below sees the actual original-zero source as a finite
configuration of rational phases. Its value certifies an upper bound
on merger charge simultaneously at every translated aperture of the
declared width. No candidate-origin average, word labels, or pair
counts enter the measurement. The charge is separately computed as a
hostile test. The universal implication and the native tail transport
are proved; the all-epoch upper bound is NOT inferred from finite data.

### CS-01 (PROVED) — source, orientation and all carry

Use the authentic four marked lanes

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16 U_(n-1)+r(n),
    D_n=lcm(D_(n-1),denominator(r(n))), a_n=D_n U_n.

The observable's source coordinate is x_n=A_n/D_n with
A_n=a_n mod D_n in [0,D_n). For the inherited aperture M=16^h,
the paid TO branch gives A_n=(D_n w_n+R_n)/M exactly,
w_n=Q_n mod M, Q_n=floor(M U_n), R_n=M a_n-D_n Q_n.
Keep Q, R and a; this expression is a readout, not a replacement
for the unwrapped lift. The primary scan reconstructs x from those
marks. An independent scan computes A directly by modular recurrence.

For any chronological a<b put rho=D_b/D_a and let
g_ab=D_b sum_(j=a+1..b)16^(b-j)r(j) be the signed chronological
segment. Then

    a_b=16^(b-a) rho a_a + g_ab,
    A_b-rho A_a == (16^(b-a)-1)rho A_a+g_ab (mod D_b).

Thus a selected oriented arc between phases at these clocks is an
integer determinant divided by D_b, with its chosen whole-turn
winding: (A_b-rho A_a+v D_b)/D_b. Reverse the determinant sign
when the geometric order reverses the chronological order, retaining
the winding; ties and full turns are legal. Do not replace the signed
segment with an unmarked congruence report.

The categorical object is a finite marked chronological configuration
on the circle, with chronological event IDs even at repeated points.
A common circle rotation and relabeling of *geometric* order preserve
its cyclic rank volumes, while source/origin marks remain on the
configuration. The readout forgets those marks only after validation.
This is not a naturality assertion for the non-injective radix map.

### CS-02 (PROVED) — one measured rigidity value, with a fixed scale

Use the inherited dyadic atlas: B=2^m, L=2^floor(9m/20),
K=C0*2^ceil(2m/5), M the least radix power >=2K. Fix C0 independently
of all observations (receipt C0=1). In each complete length-L cell J
sort the L actual circle phases as x_0<=...<=x_(L-1), with
x_(i+L)=x_i+1 (multiplicities retained). Set

    q=ceil(L/M), eta=q/(M L),
    s_(J,i)=x_(i+q)-x_i,
    C_B = q/(B L) sum_(J,i) 1/(s_(J,i)+eta).             (CS-1)

This is a regularized reciprocal rank-volume. It measures the cost
of crowding q successive gaps into a small arc. q is chosen by the
atlas, not by the observed words, and eta is fixed before measurement.
There are B terms. The denominator is strictly positive even for
exact coincidences, no exceptional points are dropped. If q=L the
rank arc is one full turn. No floor(M*x) or lag equality appears in
CS-1. The finite value is intrinsic to the circular configuration,
including across aperture seams.

Each cell has sum_i s_(J,i)=q by the cyclic telescoping identity.
Define z=s+eta and zbar=q/L+eta. The scalar has a fixed floor and
an exact positive-square expansion:

    M/(M+1) <= C_B <= M,
    C_B = M/(M+1) *
      [1+(1/B) sum_(J,i) (z_(J,i)-zbar)^2/(zbar*z_(J,i))]. (CS-2)

Proof: apply 1/z = 1/zbar -(z-zbar)/zbar²
+ (z-zbar)²/(zbar² z); all linear terms cancel within each cell.
The upper bound follows from z>=eta. Equality at the lower bound
means all q-rank volumes equal q/L (not necessarily each elementary
gap when q>1). The square is a genuine coercivity defect with a
known reference value, without a fitted normalization.

A second consequence of the same value is a count of local
compressions: the fraction of B starts with s+eta<=t*q/L
is at most t*C_B. This is just the positive reciprocal sum; it
does not assume a spacings distribution.

### CS-03 (PROVED) — merger coercivity at every translated aperture

For any common angular shift theta of the bins and every cell J, let
N_w be counts in the half-open width 1/M arcs. (The shifts can even
differ by cell.) Let F_all(theta)=M/(BL) sum_(J,w) N_w(N_w-1),
the ordered off-diagonal count. Every inherited ordered long charge
F_B(theta), with H>=0, satisfies F_B(theta)<=F_all(theta).

For a bin containing N>q points, exactly N-q consecutive q-rank
arcs lie entirely between the first and last points of the bin's
linear lift. Their summed lengths are at most q/M: each elementary
gap contributes at most q times. Add the regularizer to every arc;
the total is at most q/M+(N-q)eta<=2q/M since N<=L.
Cauchy-Schwarz on these actual q-arcs gives

    sum_in_bin 1/(s+eta) >= M (N-q)^2/(2q).

The selected arcs in disjoint bins have disjoint start IDs even
at repeated phases; a seam is handled by the cyclic order. For hot
bins N>=2q, N(N-1)<=4(N-q)^2. For cold bins N<2q,
N(N-1)<=(2q-2)N. When q=1 every nonsingleton bin has
N(N-1)<=2(N-1)^2 and cold bins give zero. Summing,

    F_B(theta) <= F_all(theta) <=
    min{ M(L-1)/L,
         4 C_B                                  if q=1,
         M(2q-2)/L + 8 C_B                      if q>1 }.  (CS-3)

In particular the additive term is <2, and the constants do not
grow with B. This is a one-way inequality. No collision count is
used to evaluate C_B. The value certifies the merger quality for
the actual timeline, for all aperture translations at once.

In particular this acts directly on the inherited typed J*0
convolution. In TO-2 write c_n=V_n(w_n), ell_n=sum_w V_n(w),
s_n=(delta_(w_n)-uniform_M)*Vtilde_n(0)=c_n-ell_n/M.
Let mu_B=(L-H-1)(L-H)/L² when H<L; use zero otherwise.
The exact TO-3 relation and the triangle inequality give

    -mu_B <= (2M/(BL)) sum_n s_n <= C_bound(C_B)-mu_B,
    (2M/(BL)) sum_n |s_n| <= C_bound(C_B)+mu_B.         (CS-3b)

This preserves the signed current rather than treating only the
positive shell terms. It does NOT require the centered sum to tend
to zero, which would be stronger than RO-R. Also TO-8 now gives

    (Mh/B) log^+ K_B(1) <= (h/2) C_bound(C_B).

Thus a single rank-volume measurement forces explicit bounds on
actual merger charge, signed J*0 total variation and selected TO
capital, without evaluating any future histograms in that measurement.
Individual signed dyadic shells are not asserted small.

Non-equivalence/hostile calibration: take even M, L=qM, and put q
points just below and q just above each odd grid boundary j/M, at
distance eps from it. Each unshifted bin contains exactly q points,
so its normalized off-diagonal charge is (q-1)/q. Yet at least L/2
q-rank arcs have span 2eps. For eps=o(eta) the score is >=
(1-o(1))M/2. Small charge does not imply small CS-1 even at all
large scales. The measurement can flag geometric local compression
which happens to straddle the chosen word boundary. This stronger
sufficient criterion is deliberately not called an equivalent
renaming of RO-R; failure of CS-R need not refute RO-R.

The locked and tagged TO histories have high charge, hence MUST have
large score by CS-3 even when seam counts and maximum ridge lengths
are small. The same implication rejects RO's globally coherent
flat-force countermodel and the RL Gaussian-moment sliding code
whenever their previously proved high-charge regimes apply. This
does not confuse their origins/forces or claim an additional
pointwise numerical replay of RL.

### CS-04 (PROVED) — native four-pole completion transports the value

The source has the positive moment representation

    r(n)=int_0^1 x^(8(n-1)) P(x) dx,
    P(x)=4-2x^3-x^4-x^5
        =(1-x)(4+4x+4x²+2x³+x⁴).

In particular P(x)<=15(1-x) on [0,1].
The exact completion is T(n)=sum_(j>=1)16^-j r(n+j);
X_n=U_n+T(n)=16^(n-1) pi by the classical BBP identity.
Native r is positive decreasing and T(n)<=r(n+1)/15.
The tail difference, using 1-x^8<=8(1-x), obeys

    0<=T(n)-T(n+1)
      <=8 int_0^1 x^(8n)(1-x)^2 dx
      =16/[(8n+1)(8n+2)(8n+3)].

Here x^(8(n+j-1))<=x^(8n), and sum_(j>=1)16^-j=1/15.
Thus subtracting one common T at the cell endpoint (a rotation)
leaves actual matched point motions of size at most

    delta_B=16(L-1)/[(8B+1)(8B+2)(8B+3)].

The coarser absolute bound delta=r(B+1)/15 also suffices.
For any circle point motions bounded by delta with 2L delta<1,
choose a common seam outside all the motion arcs: their union has
length at most 2L delta. Cut there, then match via sorted order
statistics; each sorted coordinate moves <=delta, irrespective of
order exchanges or ties. The cyclic q-rank arc differences are
<=2delta, including wrapping arcs, since periodic extension adds
the same whole turn. Every positive regularized denominator is
>=eta; their ratios lie between (1+2delta/eta)^(-1)
and 1+2delta/eta. Hence

    C_B(raw)/f_B <= C_B(completed) <= f_B C_B(raw),
    f_B=1+2 delta_B/eta.                               (CS-4)

Since eta>=1/M² and M=O(B^(2/5)), L=O(B^(9/20)),
the literal source drift gives f_B=1+O(B^(-7/4)).
This is paid completion/phase transport, not just a count of
crossed seams. The coarser absolute factor is 1+O(B^(-6/5)).
No seam-free assumption or probabilistic sorting is needed.
The same bound transports any same-force entry; it cannot alone
select the original zero. Changed forcing invalidates the native
tail law unless separately justified.

### CS-05 (PROVED implication, OPEN native uniform estimate) — RO and OT

The single measured quantity implies the finite RO-R inequality
(CS-3) at literal zero. Apply CS-4 and CS-3 to the completed
orbit. RO-1 applied cellwise gives the finite bound on the global
harmonic energy A_m inherited from CC:

    1+A_m <= 261 [M/L + C_bound(f_B*C_B)],              (CS-5)

where C_bound is the right side of CS-3. The diagonal M/L is
explicit; no signed cross-term was dropped because RO-1 uses the
nonnegative Fejer kernel on the exact empirical cell. Equivalently
this bounds the sum of squared signed Fourier means. The
same inequality controls all shifts of the observation aperture;
no signed merger coefficients are assumed independent.

An all-epoch statement

    C_B(original-zero exact four-pole) = B^o(1)          (CS-R)

(i.e. for every eps>0 a bound O_eps(B^eps)) suffices for RO-R,
then CC-R, then the inherited RC-06/CP-03 route to OT-08.
We have not proved CS-R. In particular a clean geometric scalar
and a source-derived stability law do not supply its global
upper bound. The finite theorem answers what the actual value
forces, not whether this value is bounded indefinitely. CS-R is
stronger than the particular raw collision criterion; it may be
harder, and a proof of RO-R need not use it.

The next verdict-changing source calculation is a bound on the
frequency/volume of compressed q-rank arcs of the exact determinants
in CS-01 across the global chronological atlas. The rigid scale
(eta>=1/M²) and the common-translation tail law remove completion
and word-seam bookkeeping from that calculation. Neither oddness,
new-prime nonzero determinants, four-pole positivity, the ensemble
reverse law, nor finite Gaussian moments alone give a lower bound
on these selected macroscopic arc volumes. Do not rebrand that
unpaid step as a completed proof.

See RECEIPT, ORACLE, VALIDATION, CLAIMS, PROVENANCE for numerical
scope, controls, exact source reconstruction, and checks.
