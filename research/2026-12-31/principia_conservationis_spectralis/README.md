# PRINCIPIA CONSERVATIONIS SPECTRALIS
## Fixed-origin Hurwitz moment conservation, clock-stamped Gamma and recharge rigidity

**Steelman.** The exact source-identifying Hurwitz rail should yield
more than a representation: a fixed-origin spectral current whose
history accounts for all recurrent recharge. Couple the source
potential, neutral J*0 boundary, bipolar Riemann-Zappa and rate-three
Gamma without throwing away secondary carries.

**Verdict.** The source-compensated quadratic moment gives a positive
current with exact disjoint 2/3-adic clock valuations, a native rate-nine
Gamma chronology, and a blind decoder of the local integer and two
clock coordinates from one exact pulse. Its cumulative fixed-origin
dyadic residual is EXACTLY total consumed binary rank, hence gives
an exact signed recharge conservation law. The odd-source Hurwitz
moment transports the entire binary RZ shell tower (one depth shift)
and regenerating horizons encode the exact upcoming equal-letter run.
The root-subtracted real quadratic flux is nonnegative and sublinear
on a distinct nonroot prefix; this does not bound non-Archimedean
recharge, and the silent family proves a sharp obstruction to a
source-independent coupling from RELATIVE real flux. A fixed-source
sublinear recharge inequality and nontrivial-cycle exclusion remain
open. No claim of physical heat, BBP asymptotics or Collatz proof.

Direct additive child of #1214 IDENTITATIS SPECTRALIS,
c2177e46bed420cc04a03690b6435f311993d127. Earlier carry and status intact.

## CS-01. Native squared Hurwitz current and all moment orders (Disclosed)

For a fixed positive odd initial source x_0 and literal accelerated
Collatz x_(i+1)=(3x_i+1)/2^a_i with a_i=v2(3x_i+1), set

    K_i=sum_(j<i) a_j,    rho_i=2^K_i/3^i,    X_i=rho_i x_i.

The prior native Gamma offset C_i obeys 2^K_i x_i=3^i x_0+C_i,
and X_(i+1)-X_i=rho_i/3 >0. The Hurwitz potential is P(x)=x(x+1)/2.
Its first-order arithmetic boundary permits removal of the linear term:

    Q_i=rho_i^2 [2P(x_i)-x_i]=X_i^2.

This is the declared origin-normalized quadratic spectral observable,
not a Lyapunov function on the unnormalized integer. For any integer
d>=1 the dth power belongs to the moment algebra of the exact
support atom/neutral boundary. Define W_i^(d)=X_i^d and
j_i^(d)=W_(i+1)^(d)-W_i^(d). Then

    j_i^(d) = 2^(d K_i) [(3x_i+1)^d-(3x_i)^d] / 3^(d(i+1)).

In the common chronological denominator 3^(i+1), take
u=3*2^K_i*x_i, v=2^(K_i+a_i)*x_(i+1)=u+2^K_i.
The native signed J*0 pulse is delta_v-delta_u. Its dth moment
is the integer numerator I_i^(d)=v^d-u^d, with all support and sign
retained. In particular,

    j_i^(2) = (2^(2K_i)/3^(2i+2)) (6x_i+1).

This is directly the convolutional factorization

    (delta_v-delta_u)*(delta_v+delta_u)=delta_(2v)-delta_(2u).

Its second moment divided by four gives v^2-u^2. The executable
uses the ordered native convolution journal, including the cancelling
cross terms, with independent direct polynomial evaluation.
For x=3 ->5 (a=1,i=0), the common supports are u=9,v=10,
the signed square current has numerator 19 and denominator 9,
and the folded convolution has supports 18 and 20. This is a native
Collatz signal, not an external fitted coefficient or an identification
with a BBP prime.

The underlying monoid series and moments of its FINITE signed
boundaries are the same J*0 carrier as IS. Each legal partial branch
acts on the marked normalized tuple (x,i,K,X) and preserves the
clock relation; composing such branches adds their compensated moment
increments by telescoping. In particular moment differences are
additive on the marked path category, a rational-valued cocycle.
They are not an additive homomorphism of arbitrary Collatz states.
No infinite unregularized arithmetic sum is evaluated.

## CS-02. Adelic clock stamping and Gamma at rate 3^d (Disclosed)

For positive odd x, f_d(x)=(3x+1)^d-(3x)^d is odd and 1 mod 3.
Therefore, without cancellation,

    v2(j_i^(d)) = d K_i,
    v3(j_i^(d)) = -d(i+1).

The two valuations recover the exact local clocks from a single
EXACT pulse. At d=1 the primitive coefficient is 1: no source
identity can be recovered from that pulse alone. At d=2 it is
6x_i+1, so

    i=-v3(j)/2-1, K=v2(j)/2,
    x_i=(3^(2i+2)*j/2^(2K)-1)/6.

For d>=2 the coefficient polynomial is strictly increasing on
positive integers, so exact inversion by an integral monotone
search is lawful. This is a local state-and-clock certificate, not a
proof that the clock occurred on the declared origin; verify the
actual adjacent branch and source recurrence. Reject malformed
pulses, wrong parity, invalid clock and wrong integer coefficient.
No claim that finite residues identify an exact rational.

For a nonempty actual interval [l,r), the strictly increasing
binary valuations and strictly decreasing ternary valuations
imply unique minimum terms in each place. Thus

    v2(sum_(i=l..r-1) j_i^(d))=d K_l,
    v3(sum_(i=l..r-1) j_i^(d))=-d r.

There is no cancellation of the extremal clocks. Aggregate stamps
recover start binary clock and end ternary clock; they do not in
general reconstruct every internal branch. The interval implementation
checks decoded consecutive clocks and (for d>1) actual adjacent
states and letters. For d=1 it only checks clock shape, not source
chronology.

The common-conductor rate is native:

    G_(i+1)^(d)=3^d G_i^(d)+I_i^(d),   G_0^(d)=0,
    sum_(t<i) j_t^(d)=G_i^(d)/3^(di).

Use actual Gamma(order=1, rho=3^d) AND its inverse; all increments,
numerators and complete word tape retained. Order two is the first
source-sensitive lift and has rate 9; degree one recovers the
usual normalized affine offset. This is the promised spectral
completion of the original Hurwitz first moment, with independently
checkable chronological carry.

In the dyadic RZ tower, rational pulse residues have odd denominator.
For two DISTINCT clock positions l<r, their first split is
min(d K_l+1, depth+1). This is an exact horizon prediction from the
clock alone; compare each native signed shell and variation weight.
Same-clock or unrelated-source comparisons require their actual
coefficient difference. Censored split is not actual equality.

## CS-03. Fixed-origin conservation and exact recharge rank (Disclosed)

For d=2 let S_N=sum_(i<N) j_i^(2). Then

    x_0^2+S_N = X_N^2,
    v2(x_0^2+S_N)=2K_N,
    v3(S_N)=-2N (N>=1).

Given a paid exact origin and aggregate S_N, the associated terminal
normalized integer X_N is the positive rational square root.
The ternary stamp recovers N; v2(X_N) recovers K_N; recover
x_N=X_N*3^N/2^K_N and verify actual finite replay from x_0.
The inverse does not get computation time for free.

On the nonmerging native lag-one pair, let
u_i=v2(x_i-x_(i+1)), A_N be cumulative binary recharge and J_N
cumulative downward letter variation (native PP). The established
native recharge ledger is A_N+J_N+u_0-u_N=K_N.
Substitution yields the FIXED-ORIGIN SPECTRAL CONSERVATION:

    A_N + J_N + u_0 - u_N
        = (1/2) v2(x_0^2 + sum_(i<N) j_i^(2)).

All prefixes are checked, including terminal partial horizons and
the native stop at true merger; a zero difference is not assigned
a finite valuation. This pays the clock exactly by the residual
origin carrier. It is a non-Archimedean equality, not an upper bound
on A_N. In Q_2, K_N>=N ensures X_N^d->0 for EVERY infinite
accelerated chronology, so the convergent dyadic signed sum is
exactly -x_0^d. This is origin-identifying closure of the moment
current, independent of whether the actual path ever reaches 1.
In the real place, all the j_i are positive. Do not interchange
the limits or assert a real cancellation from the dyadic identity.

## CS-04. Hurwitz odd-cylinder isometry and future run charge (Disclosed)

For odd x,y (including all marked accelerated states),

    P(x)-P(y) = (x-y)(x+y+1)/2.

The second factor's numerator is odd. For x!=y,

    v2(P(x)-P(y))=v2(x-y)-1,
    v3(P(x)-P(y))=v3(x-y)+v3(x+y+1).

The entire binary horizon tower is transported with exactly one
level shift: I_j(P(x),P(y))=I_(j+1)(x,y); for j>=1,
Z_j(P(x),P(y))=Z_(j+1)(x,y)/2. Both equality and signed/variation
shells follow; the initial binary shell is known since x,y odd.
P maps the odd residues modulo 2^(d+1) bijectively to residues
modulo 2^d: equal values modulo 2^d iff sources equal modulo
2^(d+1), and both finite sets have size 2^d. This is a native
conjugate chart, not an independently acquired extra bit.
In the ternary channel retain the additional factor x+y+1;
for two consecutive noninitial states it is zero mod 3 exactly
when both incoming valuation letters are even (both states 1 mod3).
No unjustified ternary isometry.

A sharper local rigidity follows for the lag-one pair. Let
a=a_i and finite u=u_i. If a_i=a_(i+1), differences transport
by 3/2^a and u_(i+1)=u_i-a (strictly positive because both next
states are odd). If a_i!=a_(i+1), then u_i=min(a_i,a_(i+1))
by the unequal binary valuations of 3x_i+1 and 3x_(i+1)+1.
The consecutive equal-letter run beginning at i must end in
finite time: otherwise repeated decrements of finite u by a
eventually force a nonpositive separation depth. Let L be its
length and b!=a be the following letter. Exact charge:

    u_i = a(L-1)+min(a,b) = a L - max(a-b,0).

Writing u_i=q a+r with 0<=r<a yields:
* r>0: remaining run length q+1 and following letter exactly r.
* r=0: remaining run length q and following letter strictly >a.

Thus a paid horizon depth and current branch letter are sufficient
to decode the entire remaining SAME-LETTER run and, for a downward
switch, the very next letter. No extra independent source bits
are needed for that forecast; it does NOT predict arbitrary later
runs or imply a bounded lookahead from a censored residue.

At an unequal-letter transition i with nonzero next lag difference,
native recharge r_i=u_(i+1). It PREPAYS the forthcoming constant
run's binary expenditure, less its final downward gap. All secondary
carry is present. This identifies the mechanism of repeated recharge:
new blocks can expose new rank while previously exposed rank is
being consumed. The executable verifies exact forecasts on native
tapes, preserving censored cuts and validating complete runs by
independent actual_word tests.

## CS-05. Positive radiation with the root vacuum removed (Disclosed)

The trivial root has x_i=1 but X_i=(4/3)^i from the original source
clock. Even the normalized square pulse is positive there; it is not
a steady-state excitation observable until its root contribution is
subtracted. At each actual clock define

    h_i = j_i^(2) - (7/9)rho_i^2 = (2/3)rho_i^2(x_i-1)>=0.

It vanishes iff x_i=1. Retain both positive current and explicitly
declared root counterterm:

    sum_(i<N) h_i + (7/9)sum_(i<N) rho_i^2 = X_N^2-x_0^2.

At nonroot odd x>=3 the ratio h_i/j_i^(2)=(6x-6)/(6x+1)
lies in [12/19,1). Hence on an everywhere nonroot trajectory,
finite total vacuum-excess flux is equivalent to finite total
square flux and to convergence of the positive occupation
sum sum 1/x_i by X_N=x_0 product_(i<N)(1+1/(3x_i)).
This is a real-place statement; it cannot erase the secondary
valuation budget.

For any distinct NONROOT prefix of N pre-turn states, all after
the initial turn lie in the odd nonzero classes mod6. Sorted
noninitial states y_k satisfy y_k>=3k. Consequently

    X_N <= (x_0+1/3) product_(k=1..N-1) (1+1/(9k)).

For k>=2, Bernoulli on 1-1/(9k) gives
(1+1/(9k))^9 <= (1-1/(9k))^(-9) <= k/(k-1).
Handling k=1 separately, get an EXACT RATIONAL bound

    X_N^9 <= ((10/9)(x_0+1/3))^9 max(1,N-1).

The code audits it without floating point on each eligible
prefix. In particular total positive normalized square flux
and total root-subtracted heat are O_x(N^(2/9)); every positive
degree d<9 has sublinear raw moment flux O_x(N^(d/9)).
This is conditional on distinct nonroot pre-turn states, not
on a hypothesis about random valuation letters. It does not cover
a hypothetical cycle, where the product grows geometrically.

Corresponding positive time-Dirichlet heat:
* root capture: h vanishes forever afterward, a finite Dirichlet
  polynomial;
* infinite injective orbit: absolute convergence for Re(s)>2/9 by
  summation by parts;
* eventually nontrivial periodic orbit: each period multiplies rho
  by lambda=product(1+1/(3x_i))>1, so positive h grows by lambda^2
  per period. Terms fail to approach zero for any finite s.

This conditional trichotomy complements RZ's linear-recharge
spectral dichotomy. The injective case has a sublinear real
calorimeter while requiring linear nonmerged binary recharge.
No lower bound connecting these two norms has been proved.

## CS-06. Hostile silent recharge and the genuine blocker (Disclosed)

Reuse the native silent_parameter lift: for every R>=1 choose even
L>=4 with 3^(L+2) congruent to 2^(R+4)-7 mod 2^(R+5).
Existence: powers of 9 generate the residues 1 mod8 at these
conductors, since v2(9^t-1)=3+v2(t) by elementary squaring and
odd exponent multiplication. The target is 1 mod8. Increase
the even exponent by its period as needed. Set x=2^(L+1)-1.
The a=1 recurrence sends x_i+1 -> 3(x_i+1)/2 through L moves.
The next two letters are 2 (the second follows from
3^(L+2) congruent 9 mod16). At their endpoint
x_(L+2)=(3^(L+2)-1)/8, and v2(x_(L+2)+1)=R+1.
Each successive letter-one step reduces this depth by one,
so the next run has exactly R ones, then a bigger letter.
The recharge on entering it is exactly R by CS-04.

For N=L+2+R, let r=(2/3)^L, t=(2/3)^R. Summing normalized
affine increments gives

    X_N-x = 1 + (14/9)r - (16/9)r t <4.

Thus source-normalized quadratic flux is

    (X_N/x)^2-1 < 8/x+16/x^2.

As R->infinity, L->infinity (a bounded L subsequence would make
the fixed nonzero integer 3^(L+2)+7 divisible by arbitrarily
large powers of two). Relative real flux tends to zero even
as the binary recharge is unbounded. Four actual complete native
witnesses R=1,3,5,8, both Gamma lanes, and the crossing pulse
are archived. This refutes a source-independent near-zero bound
on recharge from this RELATIVE real flux alone. It does not
refute a fixed-source bound; the examples change x. Absolute
unscaled flux is not asserted to tend to zero.

## CS-07. Next discriminator (Conjectured)

The source-bound candidate must control A_N independent of
replaying an unbounded number of fresh computations. Exact
square-current residual identifies the total used rank, and exact
local pulse/forecasts show which secondary renewal it pays. The
positive real bound and dyadic identity do NOT imply one another:
in particular the normalized residual can shrink 2-adically
while growing in R. Need an independently justified fixed-origin
adelic inequality controlling secondary run admissions, including
the full non-Archimedean factors and original source certificate,
or an independent co-terminal descent forcing cheaper origin.
Cannot define a latent reserve by future termination or replace
rank by an actual future square aggregate before it is paid.
Neither universal Collatz termination, nontrivial-cycle exclusion,
BBP normality, physical thermodynamics nor Nous behavior follows.

See CLAIMS.md, VALIDATION.md, PROVENANCE.md and probe.py.
