# PRINCIPIA ACTIVATIONIS EPISTEMICAE
## Native birth-wavefront dephasing, finite-history pressure and inherited-origin resonance

2026-12-28 · OPERATION TALISMAN round 14.
Direct parent [IRREDUCTIBILITATIS RECURSIVAE #1178](https://github.com/femboy2112/SUCC/pull/1178),
commit a2fdfef45f6c7fbb9b4a498c34c9ea69fe2e1f76, tree
c095edb887dce5d4fe16fe30dde72887b5a6bb03.
Read-only [GENESIS OBSERVATORIS #1045](https://github.com/femboy2112/SUCC/pull/1045),
commit e74894c9a7ea490025d4b3c444f1ae3c359b5abe, GO-01/02/03.
[Claims](CLAIMS.md) · [Provenance](PROVENANCE.md) · [Validation](VALIDATION.md).

Leah: connect the old activating wavefront with the upgraded J*0
foundation and the finite-history/“law of small numbers” phenomenon.
Steelman: the near-lock of genuinely young local observers and their
later native phase spread are consequences of the actual arithmetic
tail. Derive a stronger discrete growing-aperture cancellation,
quantitative finite-window bounds, and a necessary spectral resonance
for an inherited origin to undo birth-bank dephasing. Do not replace
a fixed-origin sequence by an ensemble of reborn observers. The
psychological law of small numbers is an analogy, not a probability
axiom or a claim that real BBP digits are independent samples.

Conventions: b=16, e(x)=exp(2pi i x). r(n)=forcing(n+1) from RC/IR.
P(x)=4-2x^3-x^4-x^5. Authentic U_0=0, U_(n+1)=b U_n+r(n).
T_n is the uniquely bounded future tail, Y_n=U_n+T_n=b^(n-1)pi;
the classical BBP identity is imported. Let B>=1, 1<=N<=B denote
a paid consecutive birth window [B,B+N), t>=0 integer common age,
C=b^t/B^2, K>=1 positive character aperture. At asymptotic scale
N comparable to B, K=floor(M/2), M=16^floor((2/5)log_16 B).
For native Talisman paid subwindows B comparable to X but not
necessarily equal to X; all finite probe apertures declared.
No selected real correlation estimate assumed.

## AE-01 — J*0 birth operator and Gamma cocycle (PROVED)

The typed additive integer generator J(z)=sum_(j>=0) z^j.
RC's authentic evaluation gives

    T_n=integral_0^1 x^(8n) P(x)/(16-x^8) dx.

The n-th birth is a monomial shift of this same functional, not a
new seed or independent draw. For a local-zero observer born at n,
define the paid finite bridge

    F_(n,t)=sum_(j=0..t-1) b^(t-1-j) r(n+j).
    U_(n+t)=b^t U_n+F_(n,t),
    V_(n,t)=b^t T_n=F_(n,t)+T_(n+t),
    Y_(n+t)=b^t U_n+V_(n,t).                          (AE-01a)

These are precisely GO-1/2 transported through RC-01/02. Source
category: chronological cuts ordered by time; Gamma affine maps
compose since F_(n,t+s)=b^s F_(n,t)+F_(n+t,s). Local observer
identity is the empty bridge, not deletion of the inherited U_n.
Retain each of the four signed lane components of every bridge,
full integer origin, denominators, paid cut and future terminal.
RC exact Newton brackets at birth and endpoint intersect under
AE-01a. This is a typed lift: all equalities are on real/unwrapped
rational or completed coordinates, only afterward modulo one.

Let f(x)=P(x)/(16-x^8). RC proves (1-x)/4 <= f(x) <= (1-x).
Its positive density and (1-x^8)>0 on (0,1) imply

    d_n=T_n-T_(n+1)=integral x^(8n)(1-x^8) f(x) dx >0,
    d_n-d_(n+1)=integral x^(8n)(1-x^8)^2 f(x) dx >0.

Using 1-x <=1-x^8<=8(1-x), plus
1-x^8>=8 x^7(1-x), and beta integrals,

    1/[2(8n+1)(8n+2)(8n+3)] <= d_n
      <= 16/[(8n+1)(8n+2)(8n+3)],
    d_n >= 4/[(8n+8)(8n+9)(8n+10)].

Thus throughout the B-window, including the gap out of its
last start,

    1/(8192 B^3) <= d_n <= 1/(32 B^3).                (AE-01b)

The upper and lower follow by comparison to 8B and 16B,
respectively. Exact RC mixed-tail and Newton intersections
substantially tighten these conservative constants in code.
The older GO-5 asymptotic T_n~1/(64 n^2) gives critical age
2 log_16 n+O(1). At C→0, fixed birth-relative harmonics near-lock
over the whole B-window; at C→c finite, GO-03 yields the
non-Haar critical pushforward profile. For growing K the
near-lock condition is K C→0, not C→0 alone.

## AE-02 — Discrete derivative lemma and stronger growing-aperture theorem (PROVED)

Elementary lemma: let z_j=e(phi_j) for j=0,...,N. Assume
theta_j=phi_(j+1)-phi_j is monotone and contained in one
integer-free closed interval [m+rho,m+1-rho], 0<rho<=1/2.
Put a_j=1/(1-e(theta_j)). Then z_j=a_j(z_j-z_(j+1)).
Finite summation gives

    sum_(j=0..N-1) z_j
      =a_0 z_0-a_(N-1)z_N
       +sum_(j=1..N-1)(a_j-a_(j-1))z_j.

The real part of a(theta) is constant 1/2 and the imaginary
part is ±(1/2)cot(pi theta), monotone in this interval.
Since sin(pi rho)>=2rho and |cos|<=1,
|a_j|<=1/(4rho); total variation of a_j is <=1/(2rho).
Therefore |sum z_j|<=1/rho. This proves the needed discrete
first-derivative estimate directly, with no continuous
Riemann-sum loss. The extra z_N is a real paid boundary
term, not an extra occurrence in the sum.

Apply to phi_j=k V_(B+j,t). Its successive increments
are -k b^t d_(B+j), strictly increasing by AE-01b.
Choose t to be the largest nonnegative integer with

    K b^t <=16 B^3.                                  (AE-02a)

For K<=16B^3 this exists, and B/K < C <=16B/K.
For every 1<=k<=K all increments lie in [-1/2,0),
with distance from the nearest integer >= k b^t d_min
where d_min is the smallest gap in the window.
Consequently

    |mu_birth_hat(k)| =
     |N^-1 sum_(n=B..B+N-1)e(k b^t T_n)|
      <= min(1,8192 B/(N k C)).                       (AE-02b)

Using sum_(k>=1)1/k^2<=2,

    sum_(k=1..K)|mu_birth_hat(k)|^2
      <= 2*8192^2 (B/N)^2/C^2
      = O(K^2/N^2).                                   (AE-02c)

For N comparable to B, K comparable to B^(2/5), the birth
bank band has squared energy O(B^(-6/5)), norm O(B^(-3/5)).
This improves the immediate growing-aperture extension of
GO-6: O(K^3 C^2/B^2+C^(-2)), optimized at C~B^(1/5)
for squared bound O(B^(-2/5)). The discrete proof permits
the later nonaliasing age t approximately (3-2/5)log_b B,
rather than the earlier Riemann approximation. It gives
vanishing energy for every K=o(N) in the comparable
B,N regime at the corresponding age. This is an actual
birth-relative bank, not generic seeds and not numerical
normality evidence. The constants are deliberately
conservative; finite intervals may be far sharper.

By RC-06 Fejer collision majorization, on THIS birth bank
the completed birth-relative M-word collision mass is
O(1/M) at K=floor(M/2); hence CP-03's mass-weighted
entropy gate holds for the birth chart. It does not transfer
to the unweighted fixed-origin completed chart without
the inherited phase. A coloring/entropy assertion for
authentic prime selection is not made here.

## AE-03 — Finite-history pressure and deterministic short-window lock (PROVED)

On a consecutive L-start subwindow in the paid birth shell,
let D_lo,D_hi bound the scaled adjacent gaps b^t d_n
including the boundary. For each k, the real phase diameter
is <=(L-1)k D_hi. Multiply by the inverse phase of the
midpoint of the extreme phases (only for estimating magnitude);
cos y>=1-y^2/2, pi<4, imply the explicit sandwich

    max(0,1-8[(L-1)k D_hi]^2)^2
       <= |L^-1 sum e(k V)|^2
       <= min(1,(L k D_lo)^(-2))                     (AE-03a)

where the upper requires k D_hi<=1/2; otherwise upper=1
is retained. All quantities are exact rational certificates
using AE-01/RC. At L=1 every mode has energy exactly 1.
If L K D_hi→0 every one of the K modes is near locked
and the band energy divided by K tends to 1, even for
this authentic source. No stochastic small-sample assumption.

In a safe band let q=1/(L D_lo). Summing the upper
min(1,(q/k)^2) gives min(K,2q^2) for q<=1,
and min(K,3q) for q>=1 (split at floor q and bound the
inverse-square tail by an integral). Because gaps in a
comparable shell are of order C/B, transition length for
a fixed k is of order B/(kC), with finite constants.
Different resolution modes activate at different ages.
This is the deterministic finite-history analogue of
apparent coherence in tiny samples, not a claim that
samples become statistically independent by waiting.

Exact running-score balance also separates diagonal
finite history from signed interference. With
W_L(k)=sum_(j<=L)e(k V_j) and
E_L=L^-2 sum_(k=1..K)|W_L(k)|^2,

    (L+1)^2 E_(L+1)-L^2 E_L =
       K + 2 Re sum_k conj(W_L(k)) e(k V_(L+1)).       (AE-03b)

The new diagonal K cannot vanish, and signed interference
need not be positive. On a primary bank whose labels
separate the L starts, IR-06 whole-dual averaging cancels
every off-diagonal pair, for ANY fixed complement of unit
modulus; the exact mean band energy is K/L. Appending
another separated start gives K/(L+1) under the same
dual average. Neither monotonic selected energy nor
unconditional decay of selected cross terms follows.
Changing the bank across an activation requires an exact
projection/CRT carry and the corresponding collision census,
not a declaration of independent fresh samples.

## AE-04 — Talisman activation and inherited zero-origin memory (PROVED local)

On a native paid overlap D=QL, Z_n=D U_n and all literal
D r(n) are divisible by primary Q. From AE-01,

    Z_(n+t)=b^t Z_n+D F_(n,t),
    Z_(n+t) = b^t Z_n mod Q.

Since b is a unit on the primary bank, relative activation
does NOT scramble native primary labels: age transports
their order bijectively. The full complement and winding
are not identified with the birth tail. The exact CRT
factorization of e(k Z_(n+t)/D) uses both selected
characters, as in IR-06; every signed bridge, scaled
endpoint, primary residue, complement, unwrapped integer
quotient, local tail, original tail, and RC/MT completed
word/seam stays marked. Carry check uses the same paid
endpoints rather than substituting independently rounded
tail values. The actual completed phase is product

    e(k Y_(n+t)) = w_(k,n) z_(k,n),
    w_(k,n)=e(k b^t U_n), z_(k,n)=e(k V_(n,t)).         (AE-04a)

Changing the historical entry by rational delta alters
w by e(k b^(n+t-B)delta), but z is unchanged. Hence
no method using just the birth field can distinguish
all carriers sharing the forcing. The old UMBRAE/GO
relative-origin distinction is essential, not nomenclature.

There is an exact same-forcing nonauthentic locked control:
take U_0*=-pi/16, then U_n*=-T_n by uniqueness of the
recurrence and Y_n*=0 at all clocks. This alternate seed
is nonrational and not allowed in the literal source.
For a finite rational native control use the inherited
literal_force_lock at the first birth cut B=o.start:
same historical entry grid step 1/L_a, same full primary
bank, same signed forces, only changed origin. For last
aged clock H=B+N-1+t choose an integer target at B and
round the upper tail-bound offset down to that grid.
The explicit geometric tail width is b^(-(H-B)) Q_H,
Q_H=r(H)/15 in this indexing. Accounting for the optional
extra grid step if the shift would be zero, the complete
new phase at every aged clock is within
Q_H+2 b^(H-B)/L_a of an integer. All phases remain
origin-marked. This can produce near maximal finite
selected energy with identical birth energy and dual
average. The control is not a persistent alternate
fixed rational source at all scales, and does not falsify
normality of pi. It falsifies discarding the origin
on finite bank reasoning.

## AE-05 — Chronological resonance corridor for the inherited phase (PROVED)

On the same N birth starts j=0,...,N-1 let
w_j=w_(k,B+j), z_j=z_(k,B+j).
Use normalized finite chronological DFT
hat w(ell)=N^-1 sum_j w_j e(-ell j/N),
and similarly hat z. Parseval gives squared sum 1 for
each since the respective phases have unit modulus.
The true inherited-plus-birth mean is EXACTLY

    A_actual(k)=N^-1 sum_j w_j z_j
               =sum_(ell mod N) hat w(ell) hat z(-ell). (AE-05a)

For the reflected birth DFT, the phase increment is
ell/N-k b^t d_(B+j). Assume k D_hi<=1/2 and define

    I_k=[N k D_lo, N k D_hi] subset [0,N/2].
    dist(ell,I_k)=min_(m integer) distance(ell+mN,I_k).

Outside I_k the increments are monotone, stay in a
single integer-free interval, and have distance to any
integer at least dist(ell,I_k)/N. AE-02 lemma gives

    |hat z(-ell)| <= min(1, 1/dist(ell,I_k)).           (AE-05b)

For integer R>=1 define I_k^R to be the circular R-buffer
of I_k in Z/N. Outside it, at most four integer bins lie in
each annulus of successive distance width 1. Summing the
inverse-square bound,

    sum_(ell outside I_k^R)|hat z(-ell)|^2 <= min(1,8/R).
    #I_k^R <= min(N,2R+ceil(N k(D_hi-D_lo))+2).         (AE-05c)

This is a precise chronological frequency corridor that
the inherited origin must overlap to compensate the
birth wavefront. The sign is essential: origin positive
frequencies overlap reflected birth negative frequencies,
not the same sign. This is a Fourier localization result
on actual birth phases, not independence or probabilistic
concentration. Both edges paid, even for wraparound.
Code also calibrates finite selected corridor coefficients
with rational root intervals, not empirical floats.

Set H_k=sum_(ell in I_k^R)|hat w(ell)|^2. By Parseval and
Cauchy–Schwarz on both parts of (AE-05a),

    |A_actual(k)| <= sqrt(H_k)+sqrt(min(1,8/R)),
    sum_(k<=K)|A_actual(k)|^2
       <= 2 sum_(k<=K) H_k +16 K/R.                  (AE-05d)

An exact refined finite version uses birth in-band
energy G_k and its complement: square <=
2[H_k G_k+(1-H_k)(1-G_k)], using their certified interval
bounds separately. In particular persistent actual
focusing forces inherited energy in the chirped
corridor (if K/R paid). A large origin phase variation
alone is not evidence of dephasing. No origin spectral
nonconcentration is deduced merely from IR's pole quotient,
distinct primary labels, or wavefront positivity.

## AE-06 — Slow activation tradeoff and source-specific sufficient OT gate (PROVED implication; bound OPEN)

The later age AE-02a is optimal for birth-band dephasing
within that explicit alias budget, but its high harmonics
can have broad origin corridors. Choose instead

    t=floor((21/10)log_b B), C asymptotic order B^(1/10),
    K asymptotic order B^(2/5), R=floor(sqrt(B)), N~B.

This still has no alias for sufficiently large B;
AE-02b yields birth squared energy O(B^(-1/5)).
The exact count (AE-05c) now gives

    sum_(k<=K) #I_k^R = O(K R + K^2 C + K)=O(B^(9/10)),
    K/R=O(B^(-1/10)).

The corridor occupies a small fraction of all N*K
chronological frequencies. A hypothetical uniform bound
|hat w_k(ell)|^2=O(1/N) inside these corridors would imply
sum H_k=O(B^(-1/10)), and hence selected actual band
energy O(B^(-1/10)). Much weaker suffices:

    sum_(k<=K) H_k <= M^o(1)                           (AE-R)

for the EXACT authentic inherited phases and each required
large counting window. No such inequality is supplied by
this work. If established it gives the RC-06 sufficient
condition through AE-05d and the RC smooth completion
error (squared norm O(B^(-14/5)) for the prescribed band),
hence CP-03/OT-08. The age shifts the entire consecutive
chronological window by t=O(log B); returning to the
unshifted real window costs per character <=2t/N in
normalized mean and squared band cost <=4K t^2/N^2
=O(B^(-8/5) log^2 B). For finite fixed primary overlaps
that cost must be paid by trimming or authentic extension,
not silently transporting bank labels outside their
valid intervals. For N comparable to B the same proof
applies to the required window shape whenever the birth
starts and terminal are paid; otherwise use a finite
partition into comparable windows with their own carries.

The circular weight in AE-R is the actual U_n with
zero origin; no artificial phase correction, no random
prime or seed averaging. This reframes IR's distinguished
zero twist as an origin-dependent chronological resonance
estimate. The irrational locked seed has w=conj(z), placing
all the needed energy in exactly the matching corridor:
a counterexample to inferring AE-R from birth dephasing
alone. Finite rational same-forcing locks calibrate it
without violating the bank. Excluding that concentration
for the literal source is the next proof task. The root
of the issue is not generic Weyl equidistribution of
births but arithmetic origin compensation.

## AE-07 — Implementation and verdict

The phase-bin instrument uses IR's rational quarter-Taylor
root table. Midpoints of analytic intervals are rounded on
a 2^40 grid with exact error width/2+2^-40; per-mode
component budget is previous table epsilon plus 8|k|
times this error. Integer DFT frequency shifts use exact
numerator and denominator, no independently chosen roots.
Certified real/imaginary averages are squared with outward
rational component bounds; phase table calibration shares
the inherited BBP identity, not independent validation of
normality. Certified finite selected/birth/corridor energies
are diagnostics on marked holdouts; all caps and alias
failures are explicit. Compact binary-typed digests cover
raw rational and integer marks without decimal integer
conversion; --full emits source marks on request.

AE-01/02/03/04/05 are local or birth-bank theorems;
AE-06 is a source-specific sufficient implication, not a
closure of OT-08. Actual origin spectral nonconcentration
on growing chirped corridors remains OPEN. No proof of
pi base-16 normality, RH, Collatz, physical cosmology,
psychological mechanism, or observer-independent statistics.
