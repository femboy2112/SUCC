# PRINCIPIA CAPACITATIS COMPLEMENTARIAE
## A circle-calibrated zero origin, complementary lattice selection, and the tracking threshold

**Status:** research only, no π normality, RH, physical EHHS, or unproved
prime-distribution assertion. Parent PA (#1036, f7d54549); source and CS
signed intervals unchanged. Sister ES at 6146c379 independently derives
the protected odd conductor packet and consecutive-screen embedding
decoder. PC uses an *independent geometric screen* instead of ES's
future BBP screen, and gives the calibration-capacity and adversarial
tracking dichotomy. Existing
[polygon enclosures](../../../observational_succ/pi_polygon_normality.py),
[CIRCLE_CYCLOTOMIC_ORIGIN_GAUGE](../../2026-10-24/CIRCLE_CYCLOTOMIC_ORIGIN_GAUGE.md),
[CIRCLE_ZERO_FRAME_TRANSPORT](../../2026-11-17/causal_clock_scrambling/CIRCLE_ZERO_FRAME_TRANSPORT.md),
and PI_PATH_SELECTION_LIMITS are antecedents, not new circle geometry.

### 0. Steelman: the observer attempts a one-turn walk

Leah's proposal: an observer knows circle geometry and its own length
unit, independently calibrates one circuit without receiving a numeral
for π, then compares the **actual BBP-derived walk** with that circuit.
The authentic zero origin closes the loop; a wrong fixed origin cannot
close the same one-turn lift. Does the comparison bind the full
complementary CRT rail strongly enough to exclude exceptional arrivals?

Canonical notation (no new digit stream):

    b=16, r_t=4/(8t−7)−1/[2(2t−1)]−1/(8t−3)−1/[2(4t−1)],
    A_J=Σ_(1<=t<=J) b^(-t) r_t,
    δ_J=b^(-J) r_(J+1)/15, B_J=A_J+δ_J,
    A=lim A_J=π/16 (classical BBP identity).
    U_J=b^J A_J, V_J=b^J B_J,
    q_ij=m(b^j−b^i), m=b^k−1, fixed k>=1,
    J=D_j: m b^j δ_J>=1>m b^j δ_(J+1).
    I_B=[B,2B), M=largest b-power <=B, ρ=1/M.

The Γ increment, exact four signed lanes, dyadic and prime-primary
coordinates, full complementary fraction and deck are those of VA/GI/CS/PA.
The cut J=j−2 log_b j+O_k(1). Denote CS's relative signed coefficients by
C_1(J), C_2(J); for large J,

    B_J−A ∈ δ_J [C_1−C_2,C_1],
    C_1=O(1/J), C_2=O(1/J²),
    [l_J,h_J]=[A_J+δ_J(1−C_1), A_J+δ_J(1−C_1+C_2)].

Use clipped endpoints as in CS at small J. For all native shell pairs
the width of q_ij[l_J,h_J] is <=64/B². All proofs compare signed raw
lifts before taking circles. The existing source, including every
prime history, is kept unchanged.

## PC-01. Independent circumference enclosure (no explicit π)

Assume Euclidean circle of radius one, a calibrated length unit, and
the standard Euclidean perimeter/arclength of convex polygons and
circle. Let C be the circumference, measured by rational interval
observations of regular polygons. A classical BBP identity identifies
A=C/32. This identity is a dependency, not a new empirical assertion
or a proof of π normality.

Start with the circumscribed square, m_0=4 and half-side length t_0=1.
Bisect its central angles using a right triangle; if m=4·2^n and t
denotes the half-side of the circumscribed polygon, then

    t_next=φ(t)=t/(1+sqrt(1+t²)),
    2m t/sqrt(1+t²) < C < 2m t.

This is the stable half-angle recurrence, not an evaluation of π or
trigonometric constants. Since φ(t)<=t/2, t<=4/m, and the exact
polygon enclosure width is <=m t³<=64/m²=4·4^(-n).

A completely rational implementation chooses S=2^(3n+20) and stores
t in [a/S,d/S]. Initially a=d=S. Its updates are

    a' = floor(S a/(S+ceil(sqrt(S²+a²)))),
    d' = ceil (S d/(S+floor(sqrt(S²+d²)))).

All square roots here mean integer floor/ceiling square root.
φ is increasing with derivative
1/[sqrt(1+t²)(1+sqrt(1+t²))]<=1/2. For 0<=t<=1,
each endpoint differs from its exact φ by <=2/S: the denominator
error is at most 1/S and outward rounding costs at most 1/S.
Hence width <=(d−a)/(2S)+4/S, giving d−a<=8 inductively.
The lower and upper circumference outputs are

    C_minus=2m a/ceil(sqrt(S²+a²)), C_plus=2m d/S.

The function t/sqrt(1+t²) is 1-Lipschitz. Rounding its square root
costs <=1/S, so the excess width over the exact polygon enclosure
is <=34m/S. Thus

    0<C_plus−C_minus < 5·4^(-n).
    G_n=[C_minus/32,C_plus/32], |G_n| < (5/32)4^(-n).     (PC-1)

The recurrence is independent of BBP terms, selected residues and
digits. Its correctness is pure elementary geometry; code uses
integer isqrt and rational arithmetic. It measures a reference already
in the carrier, not a computed numeral supplied to the reference.
Exact finite checks compare its interval to the independent signed
BBP source only AFTER construction. The original polygon theorem
is credited; the contribution here is a stable dyadic certificate
at the exponentially fine scale needed by the prime lattice.

## PC-02. One-turn closure authenticates exactly the fixed raw seed

For a fixed additive seed s in R, keep every increment and set

    walk W_J(s)=32(A_J+s), U'_J=U_J+b^J s, B'_J=B_J+s.

The true positive BBP increments imply W_J(0) increases strictly to C.
The raw signed one-turn residual satisfies

    C−W_J(s)=32(A−A_J−s) --> −32s.

Therefore W_J(s) -> C iff s=0; for each fixed nonzero s its absolute
error is eventually >=16|s|. Moreover b^J(A−A_J)=O(J^-2), whereas
b^J|A−A_J−s| -> infinity if s!=0. This identifies the fixed zero
seed without assuming uniformity of the expanding radix phases.
A seed that aliases by any full turn, e.g. s=C/32=A, closes the
same endpoint but has wrong signed length/winding. Both length and
one-turn mark are load-bearing.

**Two distinct circle types.** The physical arc circle is R/CZ,
whereas the digit phase is measured modulo one chosen length unit,
R/Z. Walking a multiple qA on the *same physical circle* gives
qA/C=q/32 turns, a rational winding; it cannot establish BBP
equidistribution. Normalize physical *length* by 32, then transport
by q in the arithmetic unit circle. This is a comparison of two
scale structures, not the identification of their quotients.
No metric independence of observers or actual quantum measurement
is entailed.

## PC-03. Complementary calibration capacity and native reconstruction

Let a finite chronological source enclosure S=[l,h] contain A.
Given G=[g_l,g_h] independently containing A, a candidate seed s
passes the one-turn comparison precisely if G intersects S+s:

    s ∈ I=[g_l−h,g_h−l], |I|=|G|+|S|.                 (PC-2)

This is interval consistency, NOT evidence that every candidate is
the actual seed. For a seed lattice (1/D)Z the exact candidate index
interval is [ceil(D(g_l−h)), floor(D(g_h−l))]. There are at most
1+floor(D(|G|+|S|)) indices (zero included). With D(|G|+|S|)<1,
only zero is consistent. More generally a known CRT base x_0 and
raw reference interval [u,v] select the lattice

    x_0+(1/D)Z ∩ [u,v]
    = {x_0+z/D : ceil(D(u−x_0))<=z<=floor(D(v−x_0))}.

An empty or multiple candidate fiber is recorded as such, not guessed.
No deck integer omitted; exact interval counting includes ties.
For projected phase q·s mod1 the lattice map Z/D -> Z/D is
multiplication by q; its kernel has size gcd(D,q), joint kernel
gcd(D,q_1,...,q_r). The raw map retains each lift. One cannot count
the same complementary phase information repeatedly as independent.

### Native protected packet (ES-01 credited)

For J sufficiently large the raw odd envelope of B_J is

    L_J=lcm(8t−7,2t−1,8t−3,4t−1  (1<=t<=J),
            15·(8J+1),15·(2J+1),15·(8J+5),15·(4J+3)).

This equals the ES effective oddpart envelope. It is a divisibility
bound on the denominator, not equality with the reduced denominator.
Let P_J be the product of primes p>5 in the DG/ES packets

    p=1 mod4, 2(J+1)<p<=8J;
    p=3 mod4, 3p>8J+6, p<=4J.

Each divides L_J exactly once and occurs in precisely one original
pole with t<=J, not in the upper correction. For the first packet
t=(p+7)/8,c=4 if p=1 mod8, else t=(p+3)/8,c=−1;
for the second t=(p+1)/4,c=−1/2. Direct divisibility of the four
effective odd lanes proves these statements (p² and all other
multiples excluded by the bounds, for sufficiently large J).
The raw p-primary component of B_J is

    [c b^(-t) mod p]/p.

The dyadic component is [V_J mod b^J]/b^J, obtained independently
by modular recurrence: compute u_0=0, u_t=b u_(t−1)+r_t mod b^J
using odd denominator inverses; add r_(J+1)/15 modulo b^J.
This equals the actual dyadic primary because V_J has odd denominator.
Let x_0 be the sum of these protected primary components modulo 1,
E_J=L_J/P_J. CRT gives the **whole** unwrapped fiber

    B_J ∈ x_0+(1/E_J)Z, gcd(P_J,E_J)=1.                   (PC-3)

Here E_J is the residual odd denominator, not the critical cut D_j.
Every missing
odd phase and raw integer is represented by the integer z, not
summed as independent random variables.

From the fixed-modulus prime number theorem in AP (same classical
dependency as PA and ES), log L_J=(6+o(1))J: the first prime powers
of p=1 mod4 run to 8J+O(1) (weight 4J), and p=3 mod4 to 4J+O(1)
(weight 2J); higher powers cost O(sqrt(J)log J).
For the two packets, log P_J=(3+2/3+o(1))J. Thus

    log E_J=(7/3+o(1))J < J log 16.               (PC-4)

Strict margin log16−7/3>0. No independence assumption or prime-gap
conjecture. More generally any protected product P coprime to
L_J/P with log P >= (6−log16+η)J for fixed η>0 has the same
exponential capacity surplus. This is sufficient, not necessary.

### Geometry-first decoder (new comparison, not ES future BBP screen)

Let n=2J+ceil(log_2(J+1))+8 (the code may use one extra step).
At this depth |G_n|=O(b^-J/J²), with δ_J=Theta(b^-J/J²).
The actual Γ enclosure produces the raw reference screen

    [u,v] = G_n + δ_J [max(0,C_1−C_2), min(1,C_1)].

Here interval addition is the sum of endpoints, not replacing
the common unknown with independent noise. Width <=|G_n|+δ_J,
therefore by PC-4, E_J(v−u) -> 0. PC-2/3 select a **unique
raw B_J**, including winding, at every sufficiently large cut.
The decoder only receives geometry, local r_(J+1) and CS correction,
and exact protected binary and prime marks; it never evaluates A_J
or B_J as a real sum. The direct audit computes them afterward.
Exact uniqueness entails reconstruction of every complementary
primary coordinate via its denominator; there is no unknown-unknown
value set to zero. No speedup claim (the modular recurrence and
polygon both have costs).

For shifted histories with s constrained to the raw odd envelope
L_J and all these protected marks unchanged at the reference, CRT
forces s∈(1/E_J)Z. In this declared alternative class
PC-2, with the same natural-resolution geometric bracket and
signed source interval, uniquely enforces s=0, for all sufficiently
large J. This is stronger than rejecting any fixed wrong seed
eventually: it is **uniform on this finite moving seed lattice**.
It does not cover arbitrary real seeds or alternative denominators.
It does not show that the selected phases avoid high contacts.

## PC-04. Crucible: near-zero, same-envelope late locks

PA-06's shift toward −A fails the circle test dramatically. But is
unscaled convergence of the attempted circle sufficient uniformly
with the *smaller PA common band*? No.

Use PA's exact J_0=D_B, active bank P_B, pre-window raw envelope
Q_B (product of primes outside P_B). PA proves

    log Q_B=(47/8+o(1))B > 2 B log b,
    gcd(Q_B,2 product P_B)=1.

In particular Q_B/b^(2B) dominates every polynomial. For each B
choose T=B+ceil(8 log_b(B+1))+k+O(1) with T<2B eventually.
Independently construct G=[g_l,g_h] with width <1/Q_B (PC-1)
and choose

    R_B = floor(b^T g_l)/b^T,
    s_B = floor(Q_B (R_B−g_h))/Q_B.

All rounding is directed. The seed is negative, lies in the same
pre-window raw denominator envelope, and satisfies

    |s_B|<b^(-T)+2/Q_B,   |A+s_B−R_B|<2/Q_B.             (PC-5)

It preserves the complete binary rail and every PA active p-primary
component, since its denominator is coprime to their primes.
The Γ history/cut is unchanged. All odd coordinates that DO change
remain explicitly marked; it does not preserve the full DG/ES
packet. Since |s_B|->0, the one-turn residual converges uniformly
on any shell with J comparable to B. Even the moving entry error
m b^B |s_B|=O(B^-8) for fixed k; it can be far smaller than the
native signed error. This is a family, not a fixed nonzero seed,
and not an alternative true zero-origin source.

It also passes the actual *signed source screen at entry*, not just
a chosen macroscopic tolerance. To establish this without assuming
digits, put a=8J_0+1 and X=8t for t>=0 with geometric weights
w_t=(15/16)16^(-t). In the positive partial-fraction decomposition
of r_(J_0+1) from CS, each normalized ratio is

    f_d(X)=a(a+d)/[(a+X)(a+d+X)], d∈{3,4,5}.

The weighted sum of f_d is (A−A_J)/δ_J. The second order
Taylor upper polynomial is 1−C_1+C_2 (<=1 for a>=32:
C_2/C_1<=3 E[X²]/(a E[X])=27.2/a).
For X=8 the Taylor remainder magnitude is at least
512 a²/(a+8)^5>=16/a³ for a>=8: the negative third derivative
contains the term >=6a²/(a+8)^5 throughout [0,8].
Weight w_1=15/256 gives

    h_J−A >= (15/16) δ_J/a³.                            (PC-6)

Likewise the first-order lower gap is >=(15/64)δ_J/a²,
using f''>=2a²/(a+8)^4 and that same weight, for large a
when the lower bound is not clipped. At entry m b^B δ_J>=1,
a=O(B), so both the geometric aperture <1/Q_B and |s_B|
are o(δ_J/a³). Eventually G lies within [l_J+s_B,h_J+s_B].
Thus the native signed entrance comparison cannot by itself
reject the moving near-zero family when only PA's common band
is protected.

Yet b^i R_B is integral for i>=T. For all T<=i<j<2B,

    ||q_ij(A+s_B)|| < 2m b^(2B)/Q_B = o(1/B).

The translated CS interval has width <=64/B² and contains
the shifted completed phase. Hence all those pairs are CERTAIN
contacts for large B. The suffix has B−O(log B) labels, so for
each fixed 0<ε<1 its high-arrival density tends to one, and
normalized log charge tends to one. No actual Γ or authentic
phase has been replaced in the proof; the wrong seeds are a separate
adversarial class. This refutes the uniform seed-blind implication
even with asymptotically perfect macroscopic one-turn closure,
a very good moving entrance check and the common PA protected band.
A finite coarse closure condition does not replace full complement.

## PC-05. Moving-scale tracking rigidity: transfer of the log charge

The same circle provides a sharper *late* comparison. At the final
shell row j_*=2B−1, J_*=D_(j_*), the actual upper reference satisfies
m b^(j_*)|B_(J_*)−A|=O_k(1/B): critical scale times C_1(J_*).
For a family of constant-per-shell seed shifts s_B, impose the
independently anchored unwrapped test

    m b^(j_*) |B_(J_*)+s_B−A| <= K/B                      (PC-7)

with fixed K. It is observable with a geometric bracket of width
o(b^(-2B)/B), treating an uncertain inequality as uncertain.
One can demand a stronger shrinking tolerance; the true upper
reference has the signed Γ correction and is not exactly A.
Subtracting the true bound yields a constant K' with

    sup_(i∈I_B) m b^i |s_B| <= K'/B.

This is a phase-transport statement, not merely convergence of
unscaled one-turn length. To convert it into a genuine rigidity
theorem for the CS target, let x_i=m b^i A mod1 and
y_i=m b^i(A+s_B) mod1. More generally suppose any two ordered
clouds have circle distance <=K'/B at every label, and each has
correct certain/possible contact intervals containing its raw
pair lift with width <=64/B². For large B this width <ρ/2.

Use Q=bM cells, load p_a of x, D_Q(x)=Σ p_a log(Qp_a).
As in CS-3, each earlier point in the same fine x cell is a
certain x contact. Factorial ranks give

    D_Q(x) <= log(Q/B)+1+S_x^-.

Every POSSIBLE y contact has x-distance <=ρ+64/B²+2K'/B.
Thus it lies in a cyclic x-cell neighborhood of size at most

    N=min(Q, 2 ceil(Q(ρ+64/B²+2K'/B))+3)=O_(K',b)(1).

Writing s_a for total x-cell mass in that neighborhood, sum_a
s_a<=N. Jensen on occupied cells proves (same log-sum mechanism
as CS, now between transported clouds)

    S_y^+−D_Q(x)<=log(1+N B/Q).
    S_y^+−S_x^-<=1+log(Q/B+N).

Exchange x,y for the reverse inequality. This entails bounded
difference of log charges for any choice of true/certain/possible
statistic in the two clouds. In particular their normalized
charges divided by log B have the same vanishing criterion,
hence their high-arrival density criteria (CS/HA).
This is **stability of the exact native prevalence budget**,
not a proof that either charge vanishes. In PC-04, if a varying
wrong seed really meets (PC-7), its locked charge can no longer
be an independent fake explanation: the authentic source must
itself carry asymptotically the same obstruction. We do NOT assert
the near-zero wrong seed always fails PC-7 in the absence of a
normality or prevalence theorem.

The critical distinction is between the initial observer acquiring
a valid origin and the observer maintaining that origin under the
expanding clock. Full protected lattice selects the origin; a fine
late screen transports calibration at the right resolution.
Neither condition is a statistical flattening mechanism.

## PC-06. Carry, categorical interpretation, and the exact next hole

A raw observation is a fiber of the CRT projection; the real
geometric screen is another subobject of the SAME raw address
space. Their intersection is a pullback of inclusions, which can
be empty, singleton, or a multiple fiber. Forgetting the deck
before forming the intersection changes the object: the modulo-one
and modulo-C quotient maps differ. When PC-3/4 make the pullback
a singleton, every unobserved coordinate is the unique image of
that single lift. This is a finite reconstruction theorem, not
a natural isomorphism between arbitrary completions. As resolution
and packets change, retain the full interval and lattice maps;
uniqueness at one cut does not silently choose a different history
at another. Γ sews the literal consecutive B_J by its original law.

Retained carry: the zero anchor, all four signed lane laws,
δ_J, C_1,C_2 and bounded shared unknown, two length scales,
one-turn winding, exact geometry bracket and integer rounding,
raw odd LCM vs reduced denominator, complete dyadic and protected
birth packet, exact complementary lattice index / alternate
index range, all raw CRT/deck marks and shifted countermodel
anchors, PA lag profile and contact flags, no randomization.
The receipt records factorized exact arithmetic and audit; any
individual omitted port is reconstructible using the raw reference
and the parent signed law. No information loss is reinterpreted
as a physical vacuum or quantum indeterminacy.

**Next hole, not a restatement of reconstruction:** exploit the
actual recovered complementary phase across consecutive *moving*
packets/cuts to bound its simultaneous compensation of the
active primary phases on PA's high-arrival labels. Equivalently
show the transported normalized log budget vanishes (or use the
weaker direct signed Green cancellation from VS/IU). The geometry
can now act as an independent screen for a source-dependent
cross-window estimate; what is missing is an inequality comparing
actual chronology with its own completed geometric reference
that gives a SMALL high-arrival set, not merely a unique point.
An arbitrary contact cloud can be perfectly reconstructed. The
new theorem excludes a large class of wrong anchor completions,
and identifies exactly the precision that prevents fake phase
locks from corrupting the criterion; it does not exclude authentic
high-contact patterns. In particular no proof of π normality
has been claimed or smuggled in through the circle.
