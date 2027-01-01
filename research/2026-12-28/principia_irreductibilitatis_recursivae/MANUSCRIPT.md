# PRINCIPIA IRREDUCTIBILITATIS RECURSIVAE
## Weighted pole quotient, Pascal seam, dual-clock dephasing and selected phase focusing

2026-12-28 · OPERATION TALISMAN round 13 · additive research only.
Direct parent [REALIZATIONIS COMPUTATIONALIS #1177](https://github.com/femboy2112/SUCC/pull/1177),
commit b85d4fb36ee1a207bd99c3fa59eabf184a10cc0d, tree
717983ece4d4ace94b2a58af178d8bb991b1c675.
[Claims](CLAIMS.md) · [Provenance](PROVENANCE.md) · [Validation](VALIDATION.md).

Leah: BBP's intrinsic recursive formulation should prevent accumulated
rational phases from cohering macroscopically; Pascal and Euler–Mascheroni
may appear at the seams. Steelman: study the exact obstruction to
straightening the rational force, retain it under chronological blocking
and Pascal refinement, and derive a genuine dual-character cancellation
law on the same native arithmetic marks. Ask whether the selected real
character inherits it. A strong adversary below has infinite rank,
positive BBP-type moments, balanced seams, non-telescoping poles under
every finite block, and a rational completed value. This falsifies the
unqualified local-to-statistical implication, not the hypothesis for
the authentic four BBP rails.

Index convention in this round: r(n)=forcing(n+1), n>=0, so
U_(n+1)=16 U_n+r(n); t_(n+1)=16 t_n-r(n);
Y_n=U_n+t_n=16^(n-1)pi. P(x)=4-2x^3-x^4-x^5.
Use E f(n)=f(n+1), and D0(x)=1-x^8/16 for polynomial denominator
(distinct from full-window integer conductor D=QL). Classical BBP
identity inherited from RC, not reproved. Fixed target CP/FE/RC:
authentic zero anchor, all large X, full good-prime bank, N of order X,
M=16^floor((2/5)log_16 X), selected completed chart, all carry retained.

## IR-01 — The weighted pole quotient, not just a non-telescoping witness (PROVED)

Work in the rational function vector space over Q, allowing complex
poles when discussing impossibility of a rational primitive. For each
translation orbit of a pole and each pole order m, write finite terms
as a_j/(n+alpha+j)^m, j integer, canonical rational 0<alpha<=1
(for complex poles choose an arbitrary orbit representative).
Different orbits and pole orders never mix under E. A finite proper
rational function has finitely supported coefficient strings a_j.
On each string E is the forward Laurent shift j->j+1.

For lag block h>=1, split into residue strings j=r mod h, 0<=r<h.
Define

    sigma_(alpha,r,m;h)(a)=sum_(j=r mod h)16^(j-r) a_j.     (IR-01a)

The map 16^h-E^h multiplies the Laurent polynomial on that string by
16^h-z. Its kernel quotient is evaluation z=16^h. Explicitly, the
weighted sum of 16^h b_j-b_(j-h) cancels by a finite shift of index.
Conversely, if sigma=0, start below the first index with b=0 and
iterate b_j=(a_j+b_(j-h))/16^h. At the final index b_j=0 by the
weighted sum identity; the finite primitive is constructed exactly.
The homogeneous equation has no nonzero finite-support solution.
Polynomial parts have a unique polynomial primitive: on degree <=d
the operator is triangular with nonzero diagonal 16^h-1. Thus the
weighted signatures give a necessary AND sufficient criterion for
rational solvability of (16^h-E^h)b=a, including higher pole orders.
A rational primitive involving poles in another orbit cannot hide
them, since its finite end-poles would appear in the forcing.

Categorically, direct sum the Laurent strings and take the cokernel
of the shift endomorphism; the weighted residue is the universal
linear quotient killing its image. The polynomial sector maps to
zero. No topological convergence assumption on these finite strings.

For r(n)=4/(8n+1)-2/(8n+4)-1/(8n+5)-1/(8n+6), at h=1 the
four nonzero signatures are exactly

    (alpha; sigma)=(1/8;1/2),(1/2;-1/4),
                    (5/8;-1/8),(3/4;-1/8).

Therefore no rational g(n) solves (16-E)g=r, even with complex
coefficients and even if equality is only required at all sufficiently
large integer clocks (then rational identity). The authentic tail is
not a rational function of the clock. This is not a claim that an
individual tail value is transcendental by this argument.

## IR-02 — J*0 positional quotient, meromorphic tail, Pascal and blocking (PROVED)

For arbitrary polynomial P=sum_a c_a x^a the integer functional
r_P(n)=sum_a c_a/(8n+a+1) marks one simple pole per monomial.
For a=b+8j (0<=b<8), its residue c_a/8 contributes 16^j c_a/8
to the orbit alpha=(b+1)/8. Thus the eight weighted coordinates are
precisely the coefficients of the positional reduction

    [P] in Q[x]/(x^8-16), divided by 8.                  (IR-02a)

E corresponds to multiplying P by x^8, hence to scalar 16 on the
quotient. This is a lawful finite quotient of the CP/RC additive
integer functional, NOT the multiplicative Euler monoid or a
literal multiplication by zero. The kernel is the ideal (D0).
If P=D0 Q, the BBP realization integral is integral Q, rational.
Accordingly [P]->[integral P/D0] defines a Q-linear map from the
eight-coordinate quotient to R/Q (well-defined since a polynomial
change by D0 Q changes the integral by a rational number).
Nonzero quotient class need not have nonzero image. IR-04 makes
that distinction concrete.

For any finite shift filter F(E), including Laurent shifts,
sigma(F(E)r)=F(16)sigma(r). Thus the entire collection of finite
constant-shift filters killing the BBP obstruction is exactly the
ideal (E-16). Every nontrivial positive-lag Pascal cube

    F(E)=product_i (1-E^h_i)
    F(16)=product_i(1-16^h_i) !=0

retains it. Unit Pascal order k multiplies each signature by
(-15)^k. This is exact signature scaling, NOT an energy inequality
or sample inflation. Keep all signed subset corners, including
coincident lags. Polynomials satisfying F(16)=0 do admit exact
rational primitives; this is a useful positive control.

Block at lag h: U_(n+h)=16^h U_n+B_h(E)r(n),
B_h(E)=sum_(j=0..h-1)16^(h-1-j)E^j. The four orbit classes split
into 4h classes with signatures 16^(h-1-j)c_a/8, all nonzero.
There is no rational h-block straightener with respect to
16^h-E^h. This includes every finite fixed block h, not a theorem
about arbitrary nonstationary algorithms or state spaces.

There is also an analytic realization of the same invariant:

    t(z)=sum_(k>=0)16^(-k-1) r(z+k).

For compact sets avoiding the indicated poles the series converges
locally uniformly (finite initial terms, tail O(16^-k/k^2)).
It extends meromorphically across the plane with marked principal
part at z=-(alpha+J) of order m

    16^(-J-1) sum_(j<=J) 16^j a_(alpha,j,m).           (IR-02b)

For J beyond the final support this is 16^(-J-1) times the signature.
Hence every nonzero signature forces an infinite train of poles
in the analytic tail; for BBP all four trains begin at J=0.
This is an independently visible mechanism of computational
non-telescoping; no choice of finite rational gauge across a cut
removes the trains. IR-01 and IR-02b are two mathematical views
of the same pole data, not independent source evidence.

## IR-03 — Euler–Mascheroni seam and two distinct filter evaluations (PROVED)

For each lane a set beta=(a+1)/8, amplitude c_a/8. Its unweighted
chronological sum through N has the exact decomposition

    L_a(N)=(c_a/8) H_N+
           (c_a/8) sum_(n=0..N-1)(1/(n+beta)-1/(n+1)).
    H_N=sum_(m=1..N)1/m.

Since H_N-log N tends to Euler–Mascheroni gamma, each individual
lane carries (c_a/8)(log N+gamma) plus a finite offset. The offset
series converges absolutely; the omitted absolute correction is
bounded by

    |c_a(1-beta)/8| [ (N+min(beta,1))^-2
                      +(N+min(beta,1))^-1 ].

Proof: subtract reciprocals, bound the product denominator by the
square of its smaller factor, compare the decreasing tail with an
integral. No evaluation of digamma at rational arguments needed.

The BBP coefficient sum 4-2-1-1=0, so the common H_N, logarithm
AND Euler–Mascheroni seam cancel EXACTLY in the full combination.
They remain explicit signed marks on the individual lanes, not an
unpaid global gamma term. The positive forcing has convergent
unweighted sum (RC bound r(n)<=15 B(n,1)). This is a distinct
functional from the weighted BBP series. Gamma operator and
Euler–Mascheroni constant are not identified.

For a finite causal shift filter the polynomial realization is
P_F(x)=P(x)F(x^8). Its total lane amplitude is proportional to
P(1)F(1), but its obstruction is the positional class
[P]F(16). A positive-lag Pascal filter makes F(1)=0 while F(16)
is nonzero. Thus arithmetic seam balance and recursive
irreducibility are governed by DIFFERENT evaluations of the
same marked polynomial. Any full blocked forcing B_h keeps
P(1)=0. Omitting a lane or selecting a nonuniform subfamily need
not cancel the common harmonic term; no selected-bank gamma
coefficient is inferred without its marked counts.

## IR-04 — Strong rational adversary (PROVED REFUTATION of local-only implication)

Build a new BBP-type polynomial, not the authentic four lanes.
Set q1=x^2-2x+2, q2=2-x^2, both positive on [0,1].
They divide the denominator up to scalars and have the same
endpoint quotient q_i(1)/q_i(0)=1/2. Thus

    integral_0^1 (q1'/q1-q2'/q2) dx = 0.

Multiplying their log derivative difference by D0 yields the
explicit nonzero polynomial

    C(x)=-1+x+x^2/2+x^3+x^4/4+x^5/4-x^6/8.

(The polynomial multiplication identity C q1 q2 =
D0(q1' q2-q2' q1) is an exact certificate.)
Now set R=C-2(2x-1)D0. Its integral against 1/D0 is zero,
and R vanishes at x=1. Exact polynomial division gives

    R/(1-x)=1-2x-3x^2/2-x^3/2-x^4/4
                -x^6/8-x^7/8-x^8/4.

Define P_*=8(1-x)D0+R/2. By the coefficient absolute sum 23/4
of this quotient and 15/16<=D0<=1,

    (37/8)(1-x) <= P_* <= (87/8)(1-x).

Thus it satisfies RC's 4(1-x)<=P<=15(1-x), genuine positive
moments, all-order Hankel positive definiteness and strict
Newton tail bounds. P_*(1)=0 so its full harmonic seam cancels.
Yet [P_*]=[C]/2 has SEVEN nonzero shift signatures; every
finite Pascal and blocking obstruction persists, with 7h
nonzero classes per h-block. Its tail has infinite pole trains.

Nonetheless its exact BBP functional is

    integral P_*/D0 = 8 integral(1-x) = 4.

The authentic zero-origin analogue completes to
Y*_n=16^(n-1)*4, an integer for n>=1. Its raw U*_n=Y*_n-t*_n
has positive tail <=B(n,1)=O(n^-2). Uniformly for k<=M/2 at
n of order X and M<=X^(2/5), |e(k U*_n)-1|=O(X^(-8/5)).
Consequently its RC-06 selected raw Fourier band sum is
(1-o(1)) floor(M/2), maximally coherent on that scale.
This refutes the broad implication of non-telescoping,
balanced seams, positivity, infinite realization rank and
finite-block persistence to selected dephasing. It specifically
does NOT have BBP's four residues or Talisman first-port bank:
no claim that this is a counterexample to pi normality. It
isolates the need for the exact BBP source and complementary
carry, not merely the nonzero obstruction class.

## IR-05 — Native Gamma intertwiner and carried Pascal clock annihilators (PROVED)

Let Z_n=D U_n be the full scaled native lift over one authenticated
Talisman overlap. D=QL, Q product of the primary primes, gcd(Q,L)=1.
Within the overlap Z_(n+1)-16 Z_n=D r(n) is integer and divisible
by Q. For any integer-coefficient causal filter F(E) write

    F(E)-F(16)=(E-16)A_F(E).
    F(E) Z_n=F(16) Z_n+D A_F(E)r(n).                    (IR-05a)

Every coefficient of A_F is the explicit sum of finite geometric
segments of the corresponding signed F coefficients. This is
Gamma's original recurrence, not a fit to labels. Retain the
four signed rational taps separately (their individual scaled
denominators need not be integral), net force divisible by Q,
all winding and complementary quotient and primary residue.
For the tail, F(E)t=F(16)t-A_F(E)r; RC Newton bracket transport
certifies the same identity from both sides with all endpoints.
Completed F(E)Y=F(16)Y. No root projection erases the lift.

At each primary p the native nonzero label is a fixed unit
multiple of Z_n mod p; its order is ord_p(16). Thus filtered
primary residue is F(16) Z_n mod p. For Pascal
F(E)=product(1-E^h_i), active p iff no h_i is a return modulo
ord_p(16). On every active p filtering is an invertible
multiplication (permutation of characters); on every inactive
p the primary report is exactly zero, but the full force,
complement and integer winding are retained. Unit Pascal
filter (-15)^k is invertible on all original p>=17. The
global pole obstruction and native prime return annihilators
are separate; neither guarantees active-real cancellation.

For an active set define T=lcm of its prime orders (empty T=1).
Two filtered primary labels coincide iff their time difference
is divisible by T: nonzero initial marks and unit multiplier
make this exact on the paid overlap. Thus for N consecutive
eligible starts the primary collision probability is

    C(N,T)=[N+2 sum_(j=1..floor((N-1)/T))(N-jT)]/N^2.    (IR-05b)

In particular C=1/N when T>=N. No replacement of the authentic
n-marks by independent prime samples. Shortening the overlap
pays the terminal max-lag boundary, not an extrapolation.

## IR-06 — Native complementary-weight dual-clock dephasing (PROVED)

Write e(z)=exp(2pi i z), W_n=F(E)Z_n. CRT exactly splits the
actual real character

    e(k W_n/D)=e(eta(k) W_n/Q) e(k Q^(-1) W_n/L),
    eta(k)=k L^(-1) mod Q,                             (IR-06a)

where inverses are on the opposite moduli. The identity is
literal since the sum of the two CRT numerators is k mod D.
Full unwrapped W_n, all residues, and both selected phases
are retained. Let c_n be the complementary phase (or ANY
complex unit weights on these same marks) and define

    B(s)=N^-1 sum_n c_n e(s W_n/Q),  s in Z/Q.

Finite Fourier orthogonality over ALL characters gives

    (1/Q) sum_s |B(s)|^2 =
       (1/N^2) sum_(b mod Q) |sum_(n:W_n=b mod Q) c_n|^2
       <= C(N,T).                                     (IR-06b)

Proof: expand the square and sum each root geometric series;
only identical primary residues survive. Cauchy/triangle
in each fiber proves the bound. If T>=N then every fiber
is singleton and equality is exactly 1/N, regardless of the
complementary phases. This is a genuine compulsory dual-clock
mean-square dephasing result on the native filtration, including
Pascal cubes. For repeated fibers the implementation retains
the exact complementary root polynomial of surviving pairs,
rather than substituting independent phases or deleting them.

Define twisted, unfiltered actual-real coefficients

    A(k,s)=N^-1 sum_n e(k Z_n/D) e(s Z_n/Q).

As s ranges over the full dual, eta(k)+s ranges over all
characters once. For K positive modes, (IR-06b) gives

    (1/Q) sum_s sum_(k=1..K)|A(k,s)|^2 <= K C(N,T).      (IR-06c)

When the full-bank locator separates all N starts, the RHS
is exactly K/N; on prescribed scale K=floor(M/2) it is
O(X^(-3/5)). By Markov the fraction of twists with band
energy >=epsilon is at most K/(N epsilon). Same twist s
is used for every k; no independence assumption. This
derives dephasing of most entire twisted spectra, an
average over the full finite character dual.

But the authentic real character is s=0. It may be
exceptional. For any prescribed eta0 and distinct primary
labels b_n, artificial complex weights c_n=e(-eta0 b_n/Q)
give |B(eta0)|=1 while the dual average remains 1/N.
This calibration is a unit-weight alignment control, not a
valid replacement complementary recurrence. The primary
labels can be perfectly separated yet a selected coherent
product phase survives. No passage from average over the
finite dual to the selected real character without new
source-specific control. In particular even full primary
rank or active order does not do this alone.

## IR-07 — Recursive twist transport and the invariant focusing seam (PROVED local)

On the same contiguous marked raw window and its paid shift
by h>=1, write R_h=B_h(E)r(n)=16^h t_n-t_(n+h)>0.
The original native recurrence yields identity termwise

    e(k Z_(n+h)/D) e(s Z_(n+h)/Q)
      = e(16^h k Z_n/D) e(16^h s Z_n/Q) e(k R_h(n)).

The primary forcing is divisible by Q, so no missing modular
phase. Averaging and paying the window boundary gives

    |A(k,s)-A(16^h k,16^h s)|
        <= min(2, 2 min(h,N)/N + 8|k|16^h t_bound(n0)). (IR-07a)

Here t_bound=r(n0)/15 from RC and |exp(i u)-1|<=|u|,
2pi<8. For h fixed, k in the prescribed band, error is
O(h/N+16^h M/X^2). For h increasing, the displayed bound
must be paid; no claim that arbitrary length transport is free.
RC-06 already controls the complementary completion difference
at the same k. This recursion ties the actual frequency clock
to the primary character clock, but s=0 remains invariant
under multiplying s by 16^h. It does not rotate the selected
character into the generic dual. Repeated blocking can
replicate coherent modes, not force them to disappear.
The weighted pole class obstructs rational straightening,
but supplies no inequality on this focusing invariant.

For finite diagnostics only, certify selected real Fourier
energies using exact rational phase bins. Round each k Z_n/D
mod 1 downward to a grid of G=4096. A Taylor table on the
first quadrant (rotated exactly, rational pi bracket from
the inherited BBP identity, degree 20/21) approximates sine
and cosine with error <10^-12; sample components rounded
on denominator 2^30. For any point in the bin the component
error is <=8/G+2^-30+10^-12. Sum signed components and
square the exact interval bounds for each selected mode.
This is a calibrated finite check, distinct from the
dual average and not a proof of uniform selected decay.

Next verdict-changing target (OPEN): control the exceptional
twist at s=0 for the exact BBP four-lane zero-origin source,
or bound the already exact CP/FE signed long-lag contraction.
The raw sufficient RC-06 condition is sum_(k<=M/2)|A(k,0)|^2
<=M^o(1). The average outside the distinguished twist can
be tiny even when this fails. The necessary new comparison
must couple the actual complementary recurrence/entry and
the primary unit multiplier under growing resolution.
The explicit rational-null functional and alignment controls
must not be mistaken for authentic BBP instances. No
claim of selected decay, pi normality, RH, Collatz, or
physical Hamiltonian.
