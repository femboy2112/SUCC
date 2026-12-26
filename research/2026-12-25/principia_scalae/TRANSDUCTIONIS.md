# PRINCIPIA TRANSDUCTIONIS ADELICAE — binary clock inversion and ternary carried holonomy

2026-12-25. Additive on AEQUIVALENTIA, exact parent
`a71f8d974b79ca4b7e3d6d6866b5c1d0ff617cab`, draft #1061.
Maintainer authorized work on this branch. No canonical promotion.
**Base-16 normality of π remains OPEN.**

## 0. Object and contract

The proposed cross-place computation is not a map that throws away
one address and substitutes another. Its domain is the exact
zero-origin rational BBP history and its analytic completion:

    α=π/16, r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16U_{n-1}+r(n), T_n=16^n α-U_n.

PP-01 gives the neutral pole generator, AG-01 its exact gauge quotient,
and the source tail is O(n^-2). All four signed pole arrivals remain.
Distinguish the dyadic rational clock from the actual binary digits,
the ternary primary jet from an integer prefix address, and the real
selected floor from any independently sampled primary state.

Steelman: exact chronological carry permits compatible observations
in the 2- and 3-adic places, and a source-derived mixing law may follow.
Crucible: constant radix digits can have a perfectly uniform ternary
prefix-address orbit; a neutral gauge cannot supply a new endpoint.
The aim is a nontrivial native joint theorem plus the exact boundary
where the floor enters. No assertion of physical QCD, actual randomness
or source normality from a marginal counting law.

## TA-01. The authentic 2-adic rational state is an invertible clock [PROVED LOCAL]

The signed pole combination simplifies exactly to

    r(x) = (120x²-89x+16) /
             [(2x-1)(4x-1)(8x-7)(8x-3)].

All denominator factors are units on Z_2. Let P,D denote numerator,
denominator. For distinct x,y∈Z_2,

    P(x)-P(y)=(x-y)[120(x+y)-89],
    D(x)-D(y)∈2(x-y) Z_2.

Thus (P(x)D(y)-P(y)D(x))/(x-y) is odd and

    v_2(r(x)-r(y))=v_2(x-y).                         (TA-1)

Define the convergent backward 2-adic clock

    F(x)=Σ_{j≥0}16^j r(x-j),    x∈Z_2.

Its first summand dominates every other difference by at least
four 2-adic orders, so F also satisfies (TA-1). It is an isometric
bijection Z_2→Z_2: for every u, the induced map on residues modulo
2^u is an injection of a finite set into itself, hence bijective;
these inverses are compatible. The contraction equation and the
zero-origin recurrence give the exact relation

    F(x)=16F(x-1)+r(x),
    U_n=F(n)-16^n F(0).                              (TA-2)

In particular when 4n≥u the recorded rational state U_n mod 2^u
identifies n mod 2^u exactly by F's inverse. This is a statement
about the 2-adic rational rail; it is NOT a digit-frequency result.
The same proof works at every positive integer u, including
growing precision with 4n≥u. Direct BBP evaluation at negative
integer arguments is used only to define the analytic 2-adic
clock, not to alter the chronological zero seed.

## TA-02. Cross-place transduction needs the ordinal quotient [PROVED LOCAL]

There is no nonzero continuous additive homomorphism
Z_2→Z_3: if φ is one, continuity along 2^k→0 forces
2^k φ(1)→0 in Z_3, hence φ(1)=0, then density of Z implies
φ=0. This does not rule out arbitrary nonlinear continuous maps.

For a finite native state U_n mod 2^u with 4n≥u, invert F to
get 0≤r<2^u and factor the actual ordinal

    n=r+2^u q,   n mod 3^m=(r+2^u q) mod 3^m.

The missing quotient q mod 3^m is exactly the extra finite carry:
for fixed r, it parametrizes all ternary addresses bijectively.
Equivalently the joint finite clock is Z/(2^u 3^m) by CRT,
with compatible projections. On any interval of L ticks with
4n≥u, every deterministic decoder from U_n mod 2^u alone has
success probability at most

    3^{-m} + 2^u/L

for predicting n mod 3^m, under uniform counting of the interval.
Indeed each binary-residue class contains at most
L/(2^u3^m)+1 occurrences of its selected ternary residue;
sum over 2^u classes. Full ordinal carry is a witness; a local
2-adic address is not a 3-adic one. This estimate is about exact
chronological residues, not random choices.

## TA-03. Exact ternary birth and carried-event normal form [PROVED LOCAL]

Write pole offsets b=(7,4,3,2) and signed residues c=(4,-2,-1,-1);
at tick n the individual denominators are 8n-b_l. For a≥1,
let D=3^a and N_a denote the first tick at which an individual
denominator is divisible by D. The first births are exactly

    N_a=(D+7)/8       (a even),
    N_a=(2D+2)/8     (a odd).

The allowed denominator residues mod 8 are 1,4,5,6.
When a is even, D≡1 mod 8 and the first multiple is D at
pole 1; when odd, D≡3 and the first allowed multiple is 2D
at pole 4. Larger multiples cannot arrive earlier (for a=1
check the first tick directly). Thus on the shell
J_a=[N_a,N_{a+1}) all terms so far have denominator valuation
at most a, even when the actual reduced denominator loses
its top power through signed cancellation.

For k≥1 with a≥max(1,2k-2), put M=3^{a-k+1}, τ=3^{k-1}.
Use the exact framed primary state and its unframed counterpart

    H_{a,k}(n)=16^{-n} 3^a U_n mod 3^k,
    Z_{a,k}(n)=16^n H_{a,k}(n) mod 3^k.

Inverses of 16 are taken in Z/3^k; ord_{3^k}(16)=τ.
Multiply the entire exact history by 3^a and reduce modulo 3^k.
Any individual denominator not divisible by M contributes
0, since its valuation is at most a-k. Every remaining event
has denominator M m, m positive, and satisfies

    M m ≡ -b_l (mod 8),   n_e=(M m+b_l)/8 ≤ n.
    increment in H = 16^{-n_e} c_l 3^{k-1}/m mod 3^k.     (TA-3)

Here 3^{k-1}/m is evaluated in Z_3 (cancel the exact power of
3 before inverting the unit). For events on or before this
shell v_3(m)≤k-1, so the value is integral. Earlier events
are included from tick 1, not reset at N_a.

Since a-k+1≥k-1, M is divisible by τ, and hence

    n_e ≡ 8^{-1} b_l (mod τ).

For τ=1 take this residue to be 0. The entire phase multiplier
in (TA-3) is thus pole-labelled, independent of the particular
multiple m. This is native transported primary holonomy, not
a sampled CRT numerator. All invisible lower terms are divisible
by 3^k at this precision; the exact chronological history
remains the witness for subsequent refinements.

**Scale profile.** Let x=8n/D and (L_a,R_a)=(1,6) for even a,
(2,3) for odd a. On J_a, x∈[L_a,R_a); the end corrections
are O(1/D). Define h_{parity,k}(x) as the sum of (TA-3) over
eligible (l,m) with 0<m<R_a τ, v_3(m)≤k-1 and m/τ≤x, using
the multiplier 16^{-(8^{-1}b_l mod τ)}. Eligibility M m ≡ -b_l
mod 8 depends only on a's parity and k, since 3 has period 2
mod 8. This finite step profile is **exactly independent of a
within its parity**. The actual event threshold is
x≥m/τ+b_l/D; replacing it by m/τ changes the state only on
at most one integer tick per event (b_l<8).
There are O(3^{k-1}) such events with an absolute constant.
Thus H_{a,k}(n)=h_{parity,k}(8n/D) apart from at most
O(3^{k-1}) exceptional ticks, with exact thresholds always
available. This is an explicit computation of all retained
ternary orders, including signed cancellations.

**Top trit (k=1).** At even birth there are exactly three
top-order injections before the next birth, at denominators
D,4D,5D, contributing 4,-1/2,-1/5 modulo 3. Each is 1.
So the leading trit on the intervals x∈[1,4),[4,5),[5,6)
is respectively 1,2,0 (with the exact shifted thresholds).
The zero is cancellation of the top order, not loss of
the deeper carry. At odd birth the only top injection before
the next birth is -1/2 at 2D, giving leading trit 1 on [2,3).
Therefore the top-trit limiting counts in even shells are
P(0,1,2)=(1/5,3/5,1/5), and odd shells have P(1)=1.
No Haar statement is made for the full normalized ternary
marginal; these biases are part of the authentic geometry.

## TA-04. Joint binary-clock/ternary-holonomy counting with growing resolution [PROVED LOCAL]

Let n be counted uniformly on J_a. Fix u≥0 with 4N_a≥u,
and k as in TA-03. Let C be the ideal event cell containing
x=8n/D (split [L_a,R_a) at the distinct m/τ thresholds).
Consider the exact triple

    (C, U_n mod 2^u, Z_{a,k}(n)).

Compare it to the following finite law: choose a uniform
real position X on [L_a,R_a), use its cell C; then independently
choose b uniform on Z/2^u and t uniform on Z/τ, and output

    (C, b, 16^t h_{parity,k}(X) mod 3^k).

The total variation distance is

    O(2^u 3^{2k-a}),                                  (TA-4)

with absolute constant, including the varying cell count.
In particular the law holds in the joint growing-resolution
regime 2^u3^{2k-a}→0. This is a genuine deterministic
joint counting statement for the literal zero-origin rational
state, not separate marginal assumptions.

**Proof.** Replace actual event thresholds by ideal ones,
costing O(3^{k-1}/D) in probability by TA-03. Within any
ideal cell H is fixed, and U_n mod2^u=F(n) mod2^u by TA-01.
The pair (F(n) mod2^u, n mod τ) runs through the full
product exactly once on a period P=2^u τ, by isometry and CRT.
Therefore every complete period within the cell has the
model joint law (even when 16^t h's orbit is shorter).
An incomplete period costs at most P ticks, and summing
over O(3^{k-1}) cells yields O(P3^{k-1}/D).
Cell lengths from the integer grid differ from their
continuous uniform weights by O(1/D) each; the shifted
shell ends cost O(1/D). Combine. This compares discrete
cell labels, not the discrete real-coordinate measure to
a continuous measure in total variation. QED.

When h in a cell is nonzero modulo 3^k with v=v_3(h)<k,
its orbit is exactly the coset h·(1+3Z) modulo 3^k,
of size 3^{k-v-1}. Thus there is substantial mixing
inside the retained primary jet, with a preserved leading
charge and all event-cell dependence. The product with
the binary *clock* is exact up to the quantitative boundary
cost. The actual completed radix digits have not entered
this theorem.

## TA-05. The floor lives at a different ternary order [PROVED LOCAL]

Let

    A_n=floor(16^n α), x_n=16^n α-A_n,
    U_n=P_n/Q_n (reduced, Q_n>0 odd),
    B_n=P_n-Q_n A_n.

Then B_n is the exact signed residual, not generally the
nonnegative rational remainder, and

    B_n/Q_n=x_n-T_n,
    A_n=(P_n-B_n)/Q_n.

In particular -Q_n T_n ≤ B_n < Q_n. If write
U_n=floor(U_n)+fractional_part(U_n), the extra floor bit
ε_n=A_n-floor(U_n) is 0 or 1 for sufficiently large n
(positive tail <1); it equals 1 precisely when the
fractional part plus T_n reaches 1. No density-zero
assumption is made for ε_n. The actual next digit is

    d_{n+1}=A_{n+1}-16A_n
           =floor(16 frac(U_n)+r(n+1))
              +ε_{n+1}-16ε_n.

For the ternary address, put q=v_3(Q_n) and Q_n'=Q_n/3^q.
Recovering A_n mod3^m from the rational numerator and
signed remainder requires their difference at depth q+m:

    A_n mod3^m = (Q_n')^{-1}[(P_n-B_n)/3^q] mod3^m.

At scale a≥q, the corresponding normalized-state relation is

    3^a U_n=3^a A_n+3^a B_n/Q_n.

So if k≤a, the first k normalized ternary orders of U_n
do not see the A_n term at all. Recovering the selected
integer prefix via cancellation needs joint retained
information at precision a+m, with the signed residual
present at that precision. The proved growing-resolution
region of TA-04 does not cover that depth.

Exact static ambiguity control: with any integer L,
U_n→U_n+L, A_n→A_n+L preserves x_n,T_n and B_n/Q_n.
For L a multiple of 2^u and k≤a, the observed dyadic
residue and normalized ternary jet are both unchanged.
As 2^u is a unit mod3^m, the selected floor address
can take every residue mod3^m in these finite fibers.
These lifts are NOT alternate authentic zero-origin histories;
they show the incompleteness of the projected observables,
not nonuniqueness of the literal rational state.

## TA-05B. Selected-floor change scarcity and ternary return-lag transfer [PROVED LOCAL]

This is a genuine estimate for the authentic completed floor, not a
claim that the floor-correction bit itself has small prevalence.

From PP-01, r(n)>0 is strictly decreasing, hence so is
T_n=Σ_{j≥1}16^{-j}r(n+j). Also 0<T_n≤(8n+1)^{-2}.
For n≥1 set ε_n=A_n-floor(U_n). Because T_n<1, this is
exactly the indicator x_n<T_n. At an activation (ε_n=1,
ε_{n-1}=0), we have x_n<T_n≤16^{-L_n}, where

    L_n=floor(log_16((8n+1)^2)).

In the next L_n ticks doubling by radix 16 crosses no integer
boundary: x_{n+j}=16^j x_n for 0≤j≤L_n. On that stretch
ε_{n+j} is nonincreasing, as x grows and T decreases.
Consequently a second activation before n+L_n+1 is impossible.
For n in [B,2B), activations have spacing Ω(log B), so their
number is O(B/log B+1). Deactivations alternate with activations;
summing the dyadic blocks yields

    #{1≤n≤N : ε_n≠ε_{n-1}} = O(N/log(2+N)).       (TA-5B)

The first tick or ε_0 affects at most one transition. This bound
holds without any frequency assumption about π. It does NOT
imply that #{n≤N : ε_n=1}=o(N). The locked real seed x_n=0
with U_n=-T_n has ε_n=1 at every tick.

Now write F_n=floor(U_n), and let W^U_{n,d}=F_{n+d}-16^d F_n
be the rational-floor oriented word, not necessarily in the legal
radix word range. The completed word satisfies exactly

    W_{n,d}-W^U_{n,d}=ε_{n+d}-16^d ε_n.

At any ternary return lag 3^{m-1}|d, we have 16^d≡1 mod3^m,
so the word residues coincide unless some correction transition
occurs in (n,n+d]. Each transition spoils at most d starting
ticks. Hence

    #{1≤n≤N : W_{n,d}≠W^U_{n,d} (mod 3^m)}
      = O(d(N+d)/log(2+N+d)).                      (TA-5C)

For fixed m and returning d, or growing returning
d=o(log N), this proves a density-one transfer of native oriented
word residues, retaining the correction rather than assuming it
vanishes. In particular at d=1,m=1 the actual hex digit modulo 3
equals its raw rational-floor increment outside O(N/log N)
exceptional ticks. No word-frequency limit for that increment
has yet been derived. At nonreturning lags the persistent bit
cannot be dropped; at return lags growing too fast this bound
is vacuous. The condition 3^m≥16^d for exact word decoding
in TA-06 cannot be combined with a positive return lag d
(the return modulus is at most 3d). These are distinct gates.

## TA-06. Floor-coupled transport criterion and hostile constant-digit path [PROVED LOCAL]

For any real α let A_n=floor(16^n α), x_n={16^n α}.
The exact ℓ-digit future word (as an integer) is

    W_{n,ℓ}=A_{n+ℓ}-16^ℓ A_n ∈ [0,16^ℓ).

For 3^m≥16^ℓ, its two ternary endpoint addresses uniquely
decode it, via the representative in [0,3^m) of this
difference. Thus normality in base16 is equivalent to
uniform limiting pushforward of these oriented endpoint
pairs onto the 16^ℓ possible word values for every ℓ.
One-point ternary Haar is insufficient.

A stronger cross-place form: for any fixed positive integer q
(e.g. q=2^u3^m), α is 16-normal iff the empirical law of
(A_n mod q,x_n) tends to uniform on Z/q times Haar on [0,1).
The reverse implication is projection. For the forward
direction, use the circle of length q: its trajectory
16^n α mod q projects mod1 to the normal orbit. Any
subsequential weak limit ν on the length-q circle is
×16-invariant (continuous map; boundary telescopes).
Projection of ν is Haar. Consequently ν is absolutely
continuous w.r.t. normalized arclength, since the projection
has finite fibers and sends null sets to null sets. The
Fourier coefficients of ν satisfy ν̂(h)=ν̂(16^j h)→0 for
h≠0 by the Riemann–Lebesgue lemma, hence ν is Haar.
Weak convergence gives the claimed product law (cell
boundaries are Haar-null). This proves rational-lift
rigidity without assuming independence of the floor.
It is a criterion for actual completed orbits, not a new
estimate for π. Equivalently, q-adic address cells of the
prefix are mixed jointly with the selected real phase.

**Hostile control, even with the authentic dyadic clock.**
For α*=1/15=0.111... in radix16, prefix
P_n*=(16^n-1)/15. For n≠m,

    v_3(P_n*-P_m*)=v_3(n-m)

by LTE, since the denominator has valuation 1. Thus its
prefix-address map is bijective on every modulus3^k
as n runs modulo3^k. Even the joint pair
(F(n) mod2^u, P_n* mod3^m) has exactly the product uniform
law over each full CRT period. Yet x_n*=1/15 is constant
and every digit is 1. So the actual binary clock plus an
equidistributed ternary address can conceal total radix
bias; the cross-place coupling must involve the selected
floor or equivalent native word residual. This control
is deliberately not a rival with the same full BBP forcing.

## Verdict and next lamp

The same exact U_n supplies an invertible dyadic clock and a
ternary event frame, with a uniform growing-resolution joint
counting law (TA-04) and explicit period/cell witnesses.
The ordinal quotient is the exact missing cross-place address
carry. TA-05B also transfers exact completed word residues at ternary
return lags outside a density-zero transition set.
The canonical pole labels control the ternary holonomy
increments; their cancellation is retained, not averaged away.

**Actual normality is not proved.** The project now has a
sharp precision boundary: the existing mixing theorem probes
up to subcritical primary depth, whereas the selected integer
prefix enters at depth a+m and must be compared with the exact
signed real-floor residual. Next lamp: transport the native
event frame across this precision boundary using the true
zero-origin selected carry. A uniform bound for the oriented
word-pair law of TA-06 at every fixed word length (or G0 /
TARGET PS) would close the normality target. Neither CRT
uniformity nor a gauge relabelling supplies that bound.
