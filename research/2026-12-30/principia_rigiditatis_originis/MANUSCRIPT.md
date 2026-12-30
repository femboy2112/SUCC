# PRINCIPIA RIGIDITATIS ORIGINIS
## Native integer collision rigidity, flat source deformations, and the analytic origin boundary

Talisman round 22 · child of #1186
cc3b639b14de62000f94d9256a1cef50d7d36992.
**CC-R / OT-08 OPEN.** A new equivalent integer gate to CC-R,
and a stronger global countermodel isolating the genuinely
source-specific edge. No normality theorem is claimed.

Leah's historical origami is a marked law and a realized
history together. CC-01 controlled propagation of a same-force
entry. Here we ask how much of the exact force law is necessary
to discriminate the fixed origin's spectral behavior. A
source can agree with every finite coarse arithmetic report
and asymptotic jet yet have different completed digits if the
law is allowed to change by a sufficiently small residual.
The signed orbit sums are consequently converted to an exact
integer obstruction without permitting a source replacement.

### RO-01 (PROVED) — two-sided Fejer collision equivalence

For a probability measure mu on R/Z, write
A_K=sum_(k=1..K)|mu_hat(k)|^2. Let M=16^h be the least
radix-16 power >=2K (so 2K<=M<32K), and p_w the probabilities
in the half-open length-1/M bins. Put C_M=sum_w p_w^2.
The following uniform bounds hold, with conservative constants:

    (M C_M)/192 <= 1+A_K <= 261 M C_M.            (RO-1)

Proof of the left bound. The Fejer kernel
F_K(t)=K^-1 |sum_(j=0..K-1)e(jt)|^2 has expansion
1+2 sum_(1<=k<K)(1-k/K)cos(2 pi k t).
It is nonnegative, and for two points in the same bin,
||t||<=1/M<=1/(2K). The elementary sine inequalities give
F_K(t)>=(4/pi^2)K (also at t=0). Consequently
K C_M<=(pi^2/4)(1+2A_K)<3(1+2A_K). Multiplying by M/K<32
gives M C_M<=192(1+A_K).

For the right bound use F_(2K+1) whose first K weights
are >1/2. Then 1+A_K<= double integral F_(2K+1)(x-y).
Let d be cyclic bin distance. For d<=1 bound the kernel
by 2K+1<=3K. For d>=2, ||x-y||>=(d-1)/M, and
sin(pi||t||)>=2||t|| gives

    F_(2K+1)(t) <= M^2/[4(2K+1)(d-1)^2]
                  <= 128 K/(d-1)^2.

For each cyclic bin offset r, Cauchy-Schwarz gives
sum_w p_w p_(w+r)<=C_M. There are at most three offsets
with d<=1 and at most two at each other distance;
sum_(j>=1)1/j^2<=2. Hence integral<= (9+512)K C_M,
and K<=M/2 gives the displayed conservative 261.
Neither inequality assumes equidistribution, independence,
or a smooth density. It applies to each finite empirical cell.

Let B=2^m, L=L_m, K=K_m and partition the absolute epoch
[B,2B) as in CC-04, with all cells of length L. The selected
completed empirical measure in each cell gives, after
weighting by L/B,

    1 + A_m  asymp  (M/(BL)) sum_(J,w) N_(J,w)^2,       (RO-2)

where N counts completed words in that cell. Constants
independent of B. This is a two-sided equivalence for the
particular CC atlas, not the weaker assertion that an
untrimmed collision gate is necessary for OT-08 itself.
The inherited CP-03 mass-weighted target retains its distinct
logical role; CC-R is only sufficient for that target.

### RO-02 (PROVED) — full native quotient/carry descent

Use TR's exact historical lifts a_n=D_n U_n, D_n odd and
U_(n+1)=16 U_n+r(n+1) with the four signed rational lanes.
For any integer M, define the unwrapped integer quotient and
remainder

    Q_n=floor(M U_n),  R_n=M a_n-D_n Q_n,
    0<=R_n<D_n,        w_n=Q_n mod M.                   (RO-3)

Do not store only w_n. For a consecutive step put
F=r(n+1). Then direct Euclidean division gives

    Q_(n+1)=16 Q_n + floor(16 R_n/D_n + M F).          (RO-4)

All quantities use the declared historical D_n, not a new
denominator at the next window. For a positive lag d define
F_(n,d)=sum_(j=1..d)16^(d-j)r(n+j). The exact long-lag
collision condition is

    w_(n+d)=w_n
      iff (16^d-1) Q_n
            + floor(16^d R_n/D_n + M F_(n,d))
                         = 0 mod M.                   (RO-5)

This is a source-derived congruence test, not a random
radix digit model. Every signed lane, scale ratio and floor
carry remains available; the unwrapped Q_n and R_n identify
the actual raw state. The formula telescopes by ordinary
Gamma and is independent of parenthesization.

For completed X_n=U_n+T(n), the native positive tail
T(n)<=r(n+1)/15=O(n^-2) gives M T(n)<1 eventually on the
atlas, because M=O(B^.4). Thus

    c_n=floor(M X_n)-Q_n in {0,1},

and the completed bin is w_n+c_n mod M. For each cell, each
raw bin splits into at most two completed bins and each
completed bin receives at most two raw bins. By
(a+b)^2<=2(a^2+b^2), the squared collision counts
C_raw and C_comp differ by at most a factor two in either
direction. This argument pays the seam rather than requiring
that few seams occur, and stores each actual flow
(w_n, completed bin, c_n). It handles terminal circle
wrap, including w=M-1 to 0. No uniform distribution is
used. Consequently (RO-2) with *raw* integer word counts
is still equivalent to CC-R.

Let H>=0 be a paid lag cutoff and Z_m the number of ordered
matching raw pairs across the same cell with distinct clocks
and lag >H. Exact pair decomposition gives

    sum_(J,w) raw_N_(J,w)^2 =
       B + (# ordered short pairs matching) + Z_m.

At most 2BH ordered short pairs exist. After multiplying by
M/(BL), the diagonal and short contribution are bounded by
M/L and 2MH/L. At K=O(B^.4), L asymp B^.45 choose
H=O(log B), or H=floor(B^eta) for any fixed 0<eta<1/20.
Both contributions tend to zero. Hence the new integer gate

    (M/(B L)) Z_m <= B^o(1)                             (RO-R)

is EQUIVALENT to CC-R, which is sufficient via CC-04/RC-06/
CP-03 for OT-08 under their inherited hypotheses.
RO-R means for every epsilon>0 a bound O_epsilon(B^epsilon)
eventually. The finite exact obstruction is just the
long-lag congruence (RO-5) at the original zero-origin
four-pole source, within one global chronological atlas.
No Fourier sign or real completion uncertainty remains in
this census. No claim of its uniform upper bound is made.
This is the intended constructive lamp.

### RO-03 (PROVED) — exact zero-origin flat-source controllability

CC-01 excluded gluing independent *same-force* locks. We
now allow a strictly marked change in force and ask whether
the entire denominator tower plus late anchors and arbitrarily
accurate asymptotic force estimates suffice to distinguish
the signed sum. They do not. This is a different control
from the previous wrong-entry construction.

Fix s>=128. Retain the native r(n) and define, for n>=s,

    g_n=D_floor(n/8),       a_n^*=16^-n/g_n.

For n<s set e_n=0. (The star distinguishes this grid mesh
from the native scaled lift a_n.) A rational perturbation is
e_n=z_n/g_n with z_n an integer, and modified force
r'(n)=r(n)+e_n. Retain all four original lanes and the
separate ordered correction rail, not a replacement or
silent perturbation of the literal taps. Use U'_0=0 and
the same affine radix recurrence with r'.

Let x=X_0=sum_(n>=1)16^-n r(n)=pi/16. Given any real
target y with |y-x|<=a_(s-1)^*, choose recursively

    S_(n-1)=sum_(j=s..n-1)16^-j e_j,
    z_n ~ nearest integer to (y-x-S_(n-1))/a_n^*.

Exact nearest rounding yields residual <=a_n^*/2. For
computable y, the implementation instead uses a certified
interval of width <=a_n^*/4 for y-x and rounds its midpoint,
with deterministic tie rounding. Then directly

    |y-x-S_n| <= a_n^*,          S_n=S_(n-1)+z_n a_n^*,
    |e_n| <= 16/g_(n-1)+1/g_n <= 17/g_(n-1).            (RO-6)

The base residual is the assumed bound; the inductive bound
follows by triangle inequality and multiplying by 16^n.
As a_n^*->0 this converges to the target exactly.
No origin reset is needed, even though the completed
initial value has been changed by the entire future source.

TR-01 proves D_m is divisible by every odd positive
q<=m. The inherited fixed-modulus PNT-AP log-product
estimate applied to p<=m, p=5 mod 8 gives
log D_m >= (1/4+o(1))m. Thus e_n=O(exp(-c n)) for any
fixed 0<c<1/32 (enlarging the constant). In particular
r'(n)-r(n)=O_A(n^-A) for every A>0. The perturbation is
flat at inverse infinity. No effective short-prime-gap
hypothesis. There is also a discrete precision boundary:
D_m divides lcm(1,...,8m), whose log is (8+o(1))m by
the same classical PNT and summation of prime powers
(the >=2 powers cost o(m)). Consequently
log g_n <= (1+o(1))n. Any sequence on the correction grid
(1/g_n)Z satisfying |e_n|=O(exp(-(1+epsilon)n)) for fixed
epsilon>0 is eventually identically zero: a nonzero grid
element has magnitude >=1/g_n. Its normalized completion
change then comes from a finite rational correction sum.
This is a sufficient precision rigidity bound, not the
sharp exponential threshold nor a proof of spectral
cancellation; ordinary all-orders polynomial flatness is
much weaker.

We can also certify positivity for the explicit s=128
and every later n (not just finite samples). The native
r(n)>1/(16 n^2) follows directly from its numerator
>=47 n^2 and denominator <512 n^4. For m=floor((n-1)/8)
we have n<=8(m+1), m>=15. Exact native D_15 =
43447793125724345874191285637804251475 exceeds
544*(8*13001)^2. For 15<=m<13000 use monotonicity
D_m>=D_15. For m>=13000 each of the largest powers of
3,5,7,11 not exceeding m divides D_m and exceeds m/p.
Their product exceeds m^4/1155, which is >=
544*64*(m+1)^2 for m>=13000 (use (m+1)^2<=4m^2).
Thus D_m>544 n^2 throughout. By (RO-6),
|e_n|<1/(32 n^2)<r(n)/2, and all modified forces are
positive, with r'/r in [1/2,3/2]. The completed tail T'
therefore satisfies 0<T'(n)<=3T(n)/2.

The moment geometry's *fixed-order eventual signs* also
survive. Native r(n)=integral_0^1 x^(8(n-1)) P(x) dx,
P(x)=2(1-x^3)+(1-x^4)+(1-x^5)>=(4)(1-x).
For each fixed integer j>=0,

    (1-E)^j r(n)
      >= 4 integral x^(8(n-1)) (1-x)^(j+1) dx
       = 4 Beta(8n-7,j+2) asymp_j n^(-j-2).

The j-th finite difference of e_n is still exponentially
flat, by a finite binomial sum. Therefore (1-E)^j r'(n)>0
for all sufficiently large n depending on j. This does NOT
prove complete monotonicity uniformly in j, or the existence
of the exact native moment density for r'. It shows why any
fixed number of asymptotic derivative/moment-sign probes
does not discriminate these sources.

### RO-04 (PROVED) — preservation of historical conductors, births and banks

Because g_n|D_(n-1), adding e_n cannot alter the least
common historical denominator:

    lcm(D_(n-1),denom(r(n)+e_n))
      =lcm(D_(n-1),denom(r(n)))=D_n.

Both divisibilities follow by adding/subtracting e_n in
the old rational lattice. From D'_0=D_0 induction proves
D'_n=D_n at every n. Every new least-conductor birth
and reveal clock from CO-01/02 is preserved exactly.

For any prime p whose exponent first increases to e at n,
e_n is p-integral after multiplication by p^(e-1):
its denom divides D_(n-1), so p^e e_n=0 mod p.
The older raw carry U'_(n-1)-U_(n-1) lies in the old
lattice as well. Thus p^e r'(n) and p^e U'_n have the
same leading p-primary marks as the original at the
birth, with the same nonzero residue. No assertion that
every lower or later primary digit agrees.

For a horizon B and p in (7B,8B], p=5 mod 8, p cannot
divide g_n for any n<=B: the denominators in the four
native lanes through floor(n/8) are <=n<=B. Therefore
U'_B-U_B is p-integral, and pU'_B has exactly the native
late primitive residue -16^(B-r_p) mod p. This holds
for EVERY B simultaneously, including the nonreturn
blockers of CO-03. Similarly if p is a native Talisman
bank prime and the overlap end <p, then p does not divide
any g_n through the overlap. The original and modified
raw states scaled by the common conductor have identical
bank residues at every overlap clock. The native bank
ports and primitive prime marks are not lost, but the
complement and unwrapped history are different.
No inference that the original exact same-force tests
would accept the modified sequence: they must reject it.

All global changes have a signed marked Gamma ledger

    delta_b = 16^(b-a)delta_a
                 + sum_(a<i<=b)16^(b-i)e_i,
    16^-b delta_b=S_b.

The correction term is a witnessed force difference, not
an unmarked new initial offset. The compatibility condition
CC-01 is valid in each modified marked source separately;
the native same-force compatibility test sees the defect.
This also identifies the sharp observational sensitivity:
for the completed tapes X'_n-X_n=16^n(y-x).
An arbitrarily tiny nonzero normalized initial completion
difference is expanded in physical radix time. Exact
force / source lineage matters even when the observer's
finite asymptotic toolkit cannot see the correction.

### RO-05 (PROVED / REFUTED) — one coherent anchored sparse source

Choose p>=1 large with 16^-p<=a_(s-1)^* and let
P=floor(16^p x) (computable by the exact geometric BBP
tail brackets, since x is irrational). Set

    y=P/16^p + sum_(j>=1)16^(-p-j^2).

This y shares the literal prefix of p digits, differs from
x by at most 16^-p, and is irrational: the tail has
unbounded gaps and infinitely many ones. It is a computable
target in RO-03's controllable interval. For all n the
constructed modified completed tape is exactly 16^n y,
on ONE source with zero raw entry, fixed chronological
law, unchanged conductor tower, preserved leading births,
all late prime marks and banks as above, and exponentially
flat corrections. The prefix can be arbitrarily long.

By the CC-05 sparse proof, shifted by the finite p,
outside O(sqrt(B) log B) clocks per epoch [B,2B) its
unit phases for k<=K=O(B^.4) are within o(1) of 1.
Indeed the next nonzero digit at gap >=h contributes at
most (16/15)16^-h; choose h=ceil(2 log_16 B).
Chords of the remaining bad clocks are <=2. Averaging
over every cell and every k gives A'_m/K_m ->1.
The same historic common prime blocks every short-lag
harmonic until a late reveal cut, but the total signed
release is asymptotic to K_m (diagonal o(1)). By RO-01/02
the integer long-lag charge also grows at order K_m
(up to fixed constants). This is a countermodel to
the implication from zero origin + global coherence +
historical conductor + late anchors + all algebraic
asymptotic jets + fixed-order eventual moment signs to
CC-R. It is NOT a counterexample to the exact BBP
force or pi normality. It does not assert that all
possible literal sparse-looking phases are excluded.
If y were in fact x, the same construction would have
zero correction and prove no distinction; the finite
receipt certifies actual differing force marks for the
chosen explicit splice. More generally a different sparse
prefix extension can always be chosen: there are at least
two distinct such extensions inside the cylinder.

### RO-06 (PROVED) — analytic class rigidity, not spectral rigidity

What authentic information survives this challenge?
Exact rational force, not just its local jets. Native
r(n)=P(n)/Q(n), P=120n^2-89n+16,
Q=(2n-1)(4n-1)(8n-7)(8n-3).
If P'/Q' is any other rational function of n with
deg P'<=2, deg Q'<=4 and no pole for the relevant large n,
and

    P'(n)/Q'(n)-P(n)/Q(n)=O(n^-9),

then P'Q-PQ' is a polynomial of degree <=6 but is
O(n^-1) (since both denominators are O(n^4)).
It vanishes identically. Hence the seven exact inverse
power coefficients n^-2 through n^-8, with vanishing
constant and n^-1 coefficients, uniquely determine the
rational function *within that class*. The code recovers
these jets by clearing z=1/n and formal series division.
This number of jets is sharp in the unrestricted degree-(2,4)
class. An integer Bezout certificate is

    A=18645 n-6739,
    C=-79552 n^3+128856 n^2-61958 n+8859,
    A Q + C P =225.

Take P_e=P+e A, Q_e=Q-e C for any nonzero rational e.
Degrees are preserved and the difference from r is exactly
225 e/(Q Q_e) with leading term 225 e/(512^2 n^8).
Thus the first six coefficients n^-2 through n^-7 agree
exactly although the seventh differs. This is a finite
rational-class discriminator, not merely an asymptotic
slogan. It does not preserve the authentic conductor and
is not the previous flat control.

This is a source-selector theorem; it is not a theorem
that selecting the source proves its normality. More
generally any two rational functions with exponentially
flat difference coincide by the leading term at infinity.
The flat adversary is rational-valued at each clock but
not one rational function of n if nonzero. Do not conflate
those two categories.

There is a second analytic rigidity theorem, independent
of the degree bound. Assume a competing forcing has an
integrable moment density P'(x) with
r'(n)=integral_0^1 x^(8(n-1)) P'(x) dx, and P'-P is real
analytic on the connected open interval (0,1) and extends
analytically through x=1. If every polynomial-order
asymptotic jet of r'-r vanishes, then P'=P. Indeed if
h=P'-P has first nonzero Taylor term
a(1-x)^j at 1, integrate the local expansion on
[1-delta,1]. Its leading contribution is
a Beta(8n-7,j+1), of order n^(-j-1); the next term is
O(n^(-j-2)) and the remaining interval is exponentially
small by integrability. This contradicts flatness. If no
Taylor coefficient is nonzero, analyticity gives h=0 near
1 and then throughout (0,1) by the identity theorem.
Merely an integrable positive density is insufficient:
adding 1_[0,1/2] changes the moments by the exact
exponentially flat 2^(-(8n-7))/(8n-7) and preserves all
Hausdorff difference signs. This separate nonanalytic
control is not claimed to preserve the historical D tower.
The analytic class, rather than any finite local asymptotic
probe, discriminates the fixed literal moment law.

For the native class, exact r(n) plus U_0=0 pins the entire
history and its CO/CC signed merger. For the flat control,
local probe adequacy without exact class membership cannot
select the right source even with all asymptotic jets.
The remaining task is to use the exact four-pole formula,
not its finite polynomial approximation or denominator
support alone, to bound the integer RO-R congruence census.
No new source-specific asymptotic estimate of that census
has been proved here.

### RO-07 — finite audit and next lamp

Read VALIDATION and RECEIPT. Independent all-pair counting
checks the sparse occurrence-list histogram; derive certified
completed words and exact carried quotient steps. Independent
block-energy intervals check the Fejer comparison. Whole
flat replay is from zero with explicit force correction
ledger, all native lifts and signed taps kept; replay prefix
unchanged at a shorter horizon. Native bank reports preserve
bank residues but expose distinct force corrections, never
treated as same-force BBP sources. The raw/comp flow bound
is structural, no numerical fit.

The next decisive question is whether exact native signed
four-pole Gamma carries can support enough long-lag
self-collisions in (RO-5) to force a power-sized normalized
count. Restrict experiments to the literal source, with
the flat adversary as a matched hostile class control.
RO-R / CC-R / OT-08 OPEN.

A particular finite sign discriminator is decisive: literal
B=1024 releases negatively, but literal B=2048 releases
POSITIVELY after calibrated interval refinement. Thus a
universal nonpositive signed-merger law is refuted on the
authentic source, not merely on an adversarial surrogate.
The finite positive value is small; neither sign supports
an extrapolation of the needed power-saving bound.
