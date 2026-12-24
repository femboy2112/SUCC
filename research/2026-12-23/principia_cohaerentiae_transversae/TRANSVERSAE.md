# PRINCIPIA COHAERENTIAE TRANSVERSAE
## Reciprocal Haar cancellation, square-index rounding carry and local critical Gram coercivity

2026-12-23. Additive research child of APERTURAE CRITICAE #1008,
head f063552e914908506385df0454098b67304d5547,
tree dd10dea525bbf431d32dfc54bba668f2469b7b24.
Independent SUCC global energy bound remains OPEN. No nontrivial zero
coordinates or external RH proof used. External-status convention in
[RH_HANDOFF](../../../docs/RH_HANDOFF.md) applies. No historical edits,
merge or release.

## 0. Source passport and live sister reading

Goal: the signed cross-window cancellation of the actual square-index
prime-clock history, with all prime powers, mean and origin source,
rounding, boundary, and far interaction retained. The critical
half-density has a distinguished exact orthogonality which must not be
asserted at other densities. Use this to localize the remaining quadratic
criterion, not declare the local Gram automatically small.

- [AC-01--06](../principia_aperturae_criticae/CRITICAE.md):
  actual mean-killing aperture T_q, signed Euler jet, PNT-paid inverse,
  sister H_N envelope, square-index criterion, finite virtual flux.
- [TP-01--05](../principia_trianguli_pascaliani/PASCAL.md):
  actual Pascal prefix GCD and divisor-birth tensor, reciprocal Oily beta
  moments, pole-faithful proportional apertures. No auxiliary prime law.
- [CO-01--06](../principia_completionis_ordinalis/COMPLETION.md): complete
  LCM clock, causal half-window inverse, Gamma/pole transport and
  rightmost-zero criterion, factorial blindness and matched countermodels.
- [BE-02/03](../principia_bernoulli_euler/BERNOULLI.md) and
  [FM](../principia_formarum_mobilium/MOBILIUM.md): fold/detail split and
  typed differential action. The present real-line Gram is not those
  separate BBP Green coefficients or a completed Weil form.
- Directly inspected sister [#966 MANGOLDTIANAE](https://github.com/femboy2112/SUCC/pull/966)
  at 0dbc701b573584945c75aeee614155e3e86c1479, tree
  db58a2e3a759ab46206f4a6b7875e1c3a63c26d0, as already pinned in AC:
  actual odd Pascal common conductor and reconstruction-envelope
  damping. The carry of literal BBP phase is NOT the width.
- LIVE sister [#1009 NEXUS GEOMETRICI](https://github.com/femboy2112/SUCC/pull/1009)
  fetched read-only, head 81dad99ab88b966e1e343741d493e10c570a82cc,
  tree bdae4cb35afd75a55ba179c978b1c4b98bc74185. Read
  [NG-01/02](https://github.com/femboy2112/SUCC/blob/81dad99ab88b966e1e343741d493e10c570a82cc/research/2026-12-23/principia_nexus_geometrici/NEXUS.md):
  exact normalized Aphex response, two-vector Gram determinant,
  phase/normalization debt. Use the Gram interpretation below for a
  NEW deterministic real Hilbert-space construction, not the same
  numerical BBP beta_h, not a metric or entanglement identity.
  Actual source, action and noncommuting observation distinctions
  remain as in NEXUS. Neither sister branch merged or replayed as
  a complete suite; no physical conclusion or BBP normality claim.
- [CUCC](../../../docs/CUCC.md): marks and shared carrier, not independent
  copies. OILY finite beta bridge and native virtual reservoir are
  inherited without replacing either actual four-pole lane or future
  complement.

Classical inputs: [DLMF 25.16](https://dlmf.nist.gov/25.16) Chebyshev
prime-power functions and RH error criterion; [25.2](https://dlmf.nist.gov/25.2)
log derivative and [25.4](https://dlmf.nist.gov/25.4) completion;
classical PNT (including quantitative form in AC-02, e.g.
[Elkies](https://people.math.harvard.edu/~elkies/M259.02/pnt.pdf)).
Chebyshev upper bound psi=O(x) is sufficient for the rounding estimate.
Ordinary Haar half-density integration and Cauchy--Schwarz are
classical. No priority claim for generic Haar/Gram identities,
only the following exact marked construction and finite reduction.

## TR-01. The actual signed source becomes reciprocal Haar [PROVED]

Let psi(x)=log L_floor(x), R(x)=psi(x)-x for x>=1 and both zero
before 1. On [1,infinity), form the actual locally finite signed
measure

    dmu= sum_(n>=2) Lambda(n) delta_n - dx - delta_1.

The last term is mandatory: mu([1,x])=psi(x)-(x-1)-1=R(x).
All prime-power marks are supplied by earlier exact Pascal GCD
construction, NOT inferred from an independent prime law.
For n>=1 (n may be real for the continuum subtraction), define

    h_n(x)=1_(x>=n)-2 1_(x>=2n),  x>=1.

Then the actual T_2(x)=R(x)-2R(x/2)=int h_n(x) dmu(n).
The source integral is finite at each finite x. At x<2 this gives
the AC-01 origin contribution, not zero.

At CRITICAL sigma=1/2 the weight is x^-2 dx. Under y=1/x
it becomes ordinary Lebesgue measure on (0,1]. The h_n become

    h_n(1/y)=1_(0<y<=1/n)-2 1_(0<y<=1/(2n)).

These are genuine mean-zero Haar-shaped pulses, with negative
inner half and positive outer half. They are NOT a full Haar
basis (all inner intervals are anchored at zero). Integral
int_1^infty h_n(x) dx/x²=0 for each n. For n<=m the exact Gram is

    K_1(n,m)=int h_n h_m dx/x² = max(0,2/m-1/n).               (1)

Proof: integrate the four products of step indicators; int
1_(x>=u) dx/x²=1/u. In particular

    K_1(n,m)=0 whenever m>=2n.

Equivalently the later pulse is fully contained in the constant
negative part of the earlier pulse and its mean is zero.
This is EXACT cross-window orthogonality at critical half-density
on the actual paired signed source geometry. It holds termwise,
including the signed mean and origin rows, without assumptions
about prime separation. It is a statement about complete pulses,
not about their truncation at an arbitrary observation cutoff.

## TR-02. Finite square-index transport, actual measured rounding debt [PROVED]

Write b(u)=ceil(sqrt(u))² for real u>=1 and let
b_n=b(n), c_n=b(2n), r_n=c_n/b_n. The actual sample-step signal
T_2(floor(sqrt x)²) has kernel

    h^grid_n(x)=1_(x>=b_n)-2 1_(x>=c_n).

Do not quietly identify c_n with 2b_n. Define the explicitly
balanced comparison pulse

    g_n(x)=1_(x>=b_n)-r_n 1_(x>=c_n),
    h^grid_n=g_n+(r_n-2) 1_(x>=c_n).                          (2)

If c_n=b_n (initial degeneracy), g_n=0 and all relevant contribution
remains in the rounding carry. The denominator r_n is actual
square-index timing, not a fitted free coefficient.
For a=2sigma, let H_a=L²([1,infty),x^(-a-1)dx). At a=1,
each g_n has zero integral, and for n<=m (b,c monotone) its Gram is

    K^grid_1(n,m)=r_n max(1/b_m-1/c_n,0).                     (3)

In particular m>=2n implies b_m>=c_n and exact orthogonality
also AFTER balancing the square-index observer. Original
unbalanced grid marks are still present via (2).

Explicit carry: 0<=b(u)-u<=2sqrt(u)+1, hence
|r_n-2|=|c_n-2b_n|/b_n<=10 n^(-1/2) for n>=1
(use 2sqrt(2)+7<10). Let D(x)=int_(c_n<=x) (r_n-2) dmu(n).
By Chebyshev psi(Y)=O(Y) the total variation
|mu|([1,Y])<=psi(Y)+Y=O(Y). Partial summation gives
int_[1,Y] n^(-1/2) d|mu|(n)=O(sqrt(Y)). Thus

    |D(x)|=O(sqrt(x)),    D belongs to H_a for a>1,             (4)
    integral_X^infty |D(x)|² x^(-a-1) dx = O_a(X^(1-a)).

This is a genuinely unconditional, log-free square-index balancing
debt estimate, not a drop of the correction. At a=1 the bound
does NOT permit discarding it. Actual T_2 sample-step and full
signal differ in H_a for a>1 by AC-05. Therefore the exact
balanced signal int g_n dmu has finite H_a norm iff the actual
square-index sample signal does, and ultimately iff the native
R has finite energy for 1<a<2 by AC-03. This is an equivalence,
not the remaining upper bound. It preserves the square-index
chronology, unlike replacing it by a fictitious continuous
Haar average. At finite source cutoff U, integrate only n<=U;
both thresholds and the exact correction are reproducible from
those marks; later source has not been observed. No future
label creates an earlier pulse.

## TR-03. Off-critical distant rank-one, finite-cutoff debt, Gram sister [PROVED]

For a>0, n<=m, direct integration gives for the balanced grid

    K_a(n,m)=1/a [ b_m^(-a) - r_n max(c_n,b_m)^(-a)
                            +(r_n-1)r_m c_m^(-a)].

If b_m>=c_n this factors EXACTLY:

    K_a(n,m)=(r_n-1)(r_m^(1-a)-1)b_m^(-a)/a.                  (5)

For a>1 the distant bare basis entry is nonpositive; the
ACTUAL signed coefficient product dmu(n)dmu(m) may have either
sign. Cannot turn all cross interactions into absolute losses
or automatic cancellation. At a=1 it vanishes as (3).
The continuous unrounded case is obtained with b_n=n,c_n=2n,
r_n=2: far kernel = (2^(1-a)-1)m^(-a)/a.

For source blocks I_j=(2^j,2^(j+1)] (origin kept separately),
blocks with index gap >=2 satisfy (3) for all their pairs.
At critical a=1 the complete centered finite block signals
have exactly banded Gram (only self and adjacent blocks);
above critical the distant interaction between two such
blocks is a rank-one product of signed block integrals of
r_n-1 and (r_m^(1-a)-1)b_m^(-a)/a. For square-root blocks
the far identity depends on the actual threshold relation,
not merely a fixed index difference. Weighted far carry
cannot be declared zero at a>1. All formulas apply by finite
measure integration for finite blocks, or to finite atomic
source. No illicit infinite double-series interchange.

More importantly, fix finite source support and observation
cutoff X>=max(c_n,c_m). Then

    K_(a,X)(n,m)=K_a(n,m)
                   -(1-r_n)(1-r_m) X^(-a)/a.                (6)

For any earlier cut use the exact four step integrals with
I_X(u)=(u^(-a)-X^(-a))_+/a (zero if u>=X). When summing a
finite source, the omitted tail in (6) is the positive rank-one
quadratic term X^(-a)/a |int (1-r_n) dmu(n)|². That is the
tail of the TRUNCATED source, not the actual future; the latter
has additional marks. In a finite observation window even
critical far Gram entries can be nonzero: this precise endpoint
term must be retained. The centered signed source and origin
are integral to this accounting.

NEXUS #1009 gives interpretation, not source selection: for
two nonzero finite block vectors F,G in H_1, set
beta=<F,G>/(||F||||G||). Their normalized response Gram
has determinant 1-|beta|²; for critical separated complete
blocks beta=0 and determinant 1. Zero blocks have no
normalized ratio, and a finite X truncation may produce beta
nonzero via (6). Above critical (5) gives a real signed overlap
not a universal invariant zero. This is an exact Hilbert-space
orthogonality of arithmetic response vectors, not the sister
actual BBP beta_h, not equal to the selected phase proof, not
entanglement of physical systems or a spacetime theorem.

## TR-04. Exact local critical Gram block and cofinal energy coercivity [PROVED]

The preceding Haar geometry exhibits the missing local block
observable. We can entirely avoid uncontrolled infinite far
sums even in the critical-plus regime by measuring the actual
continuous block source, then pricing its scale. Define B>=1,
C_B(x)=mu((B,x])=R(x)-R(B) for B<=x<=2B, M_B=C_B(2B), and

    F_B(x)=int_(B,2B] h_n(x)dmu(n).

It is zero before B, equals C_B(x) on [B,2B) a.e., equals
M_B-2 C_B(x/2) on [2B,4B) a.e., and equals -M_B after 4B.
Endpoint conventions affect at most null sets in x; the origin
at 1 is retained separately. This is the COMPLETE pulse of
that finite block, including its known tail. Its critical
energy has exact completion of square:

    G(B)=int |F_B(x)|² dx/x²
        =3 integral_B^(2B) (C_B(x)-M_B/3)² dx/x²
                     + M_B²/(3B).                           (7)

Derive by summing the first piece, one-half the (M_B-2C_B)²
integral after x=2u, and tail M_B²/(4B).
Before completing square this is
3 int C_B² -2 M_B int C_B + M_B²/(2B),
all integrals with x^-2 dx; int_B^(2B) dx/x²=1/(2B).
The coefficient M_B/3 is a derived shift, not an optimized
free mean. Retain both terms. In particular M_B²/(3B)<=G(B).
Finite critical Gram cancellation makes separated block
vectors orthogonal; this local quadratic form itself still
contains signed near-pair interactions.

For a=2sigma>1 define the scale-priced (positive) local report

    L_a(X)=integral_1^X B^(1-a) G(B) dB/B.

This averages over all dyadic origins rather than demanding
pointwise control at chosen endpoints of sparse geometric
blocks; equivalently one may use B=theta*2^j, theta in [1,2)
with dtheta/theta and appropriate truncated ranges. The
window source through 2X is required, never assumed available
at X. This is not the unweighted Haar norm on a single block
or replacing the true primes by uniform random points.

Let E_sigma(Y)=int_1^Y |R(x)|² x^(-a-1)dx, and CO's
V_sigma(Y)=int_1^Y |R(x)-R(x/2)|² x^(-a-1)dx,
with declared origin extension. The lower bound in (7) and
the exact substitution x=2B give

    L_a(X) >= 2^a/3 [V_sigma(2X)-V_sigma(2)].

Thus CO-02 stable shift inverse proves

    E_sigma(2X) <=
       [3*2^(-a) L_a(X)+V_sigma(2)]/(1-2^(-sigma))².        (8)

Conversely (7) and (u+v)²<=2u²+2v² give
G(B)<=6 int C_B²/x² dx+2M_B²/(3B)
<=12 int_B^(2B) R(x)²/x² dx
    +(22/3)R(B)²/B+(4/3)R(2B)²/B.
Indeed int_B^(2B) dx/x²=1/(2B). After B integration, Tonelli
for the nonnegative integrands bounds

    L_a(X) <= C_a E_sigma(2X),
    C_a=12*2^(a-1)+22/3+(4/3)*2^a.                           (9)

For the double integral use x/2<=B<=x and B^(-a)
<=2^a x^(-a), interval length <=x/2. These are finite
two-sided inequalities, with origin debt exactly V_sigma(2).
They give a localized positive Gram criterion: for every
1<a<2, L_a(infty)<infty iff native E_sigma is finite.
By CO that family is equivalent to RH. This is NOT an
unconditional bound on G(B) or L_a. It is a new local
form of the surviving coarse obligation, with no unresolved
infinite distant Gram sums or normalization at infinity.

This local criterion separates the actual block mean M_B
and within-block signed cumulative fluctuations. Neither
term is proved small enough; a bound on the near Gram must
control them both. A sufficient target is
G(B)=O_epsilon(B^epsilon) for every epsilon>0 (in fact
a dyadic-scale averaged bound of this order suffices);
then each a>1 integral converges by choosing epsilon<a-1.
This is not assumed. It is substantially sharper than
pointwise prime positivity, and the hostile sources below
survive the entire pulse geometry.

## TR-05. Exact square-of-square sister damping signal [PROVED]

Use sister #966's H_N=odd(L_(2N-1)) for N>=2, raw K_N as
in AC-04, width D_N=1/H_N. At N=j², j>=2, actual prime
time x=4j² is a perfect square and its half is 2j².
The only differences between odd(L_(4j²)), odd(L_(4j²-1))
and similarly at 2j² are NONE, because the new endpoint is
even (an even prime power could only be a power of 2).
Hence EXACTLY

    T_2((2j)²)=log(H_(2j²)/H_(j²)^2)
                    +(2-floor(log_2(4j²))) log 2.            (10)

This is the actual sister reconstruction width ratio at
square indices, not the normalized BBP sawtooth. The binary
term is fully retained. Equivalently the rational full ratio
L_(4j²)/L_(2j²)^2 equals
(H_(2j²)/H_(j²)^2)*2^(2-floor(log_2(4j²))).
Finite exact tests verify the ratio with integer LCM paths
and prime-depth marks, no zero positions, no predicted phase.

The binary correction has summable energy in square-index
weight j^(-1-4sigma), sigma>0. Passing from all square-index
samples to even-square samples costs O(j log j) in each
intermediate sample by the same finite jump bound as AC-05
(interval between successive even squares length O(j)).
This difference is square-summable with that weight for
sigma>1/2. Therefore

    RH iff for every 1/2<sigma<1,
        sum_(j>=2) |log(H_(2j²)/H_(j²)^2)|²/j^(1+4sigma)
            < infinity.

This exactly places the surviving square-index current on
the authentic sister Oily envelope. The exponential decay
of each width itself does not imply its signed two-scale
ratio has small energy, and bare sign-free width is not a
substitute for literal BBP phase. The complete known
four-lane history, native sawtooth and finite virtual-flux
carry remain the AC/DU objects; no equality of those
energy forms is asserted. Source use is pinned, not merged.

## TR-06. Controls and remaining arithmetic cancellation

- Finite exact pair Gram derived four-step kernel vs independent
  interval sweep, exponent a=1 and a=3/2 at square endpoints.
  Distant critical Gram MUST be zero and above critical must
  match signed rank-one carry. Cutoff includes the exact tail
  correction; truncating a constant portion changes overlap.
  Test rational thresholds and degenerate early square cells.
- Raw actual centered source cells: include origin -1 and
  continuum subtraction, compile from Pascal prime marks;
  independent direct sample T and balanced plus correction
  enclosures. Complete finite critical Gram from pairwise
  kernels vs direct weighted interval integration; tail
  squared rank-one from known cutoff. Keep signed cells in receipt.
- Block (7) direct piece integral vs exact completion of square
  on integer and fractional B. Above-critical finite comparison
  follows from proof (8),(9), not finite extrapolation.
- Fake six changes exact raw marks and centered Gram, though
  far orthogonality holds for it too. Matched non-Euler
  reflection controls from CO-06 retain conductor difference
  and pole visibility. Positive prime-reweighted controls
  remain distinct actual arithmetic. Wrong half-density:
  distant Gram zero at a=1 only; rounding carry not discharged
  at a=1 merely by (4).
- Stronger structural countermodel: add R_mut(x)=x^beta-1/(1-beta)
  for x>=1, 1/2<beta<1, zero preorigin. This legitimate signed
  locally finite mutation obeys PNT-sized o(x), and
  int R_mut(x) dx/x²=0, so AC-02's signed zero and first
  Euler moment unchanged in R+R_mut. Yet its T_2 carries
  (1-2^(1-beta)) x^beta plus a bounded term, making H_a
  norm infinite for a<=2beta. The paired Haar geometry,
  (1)--(9), holds for this source too; if both original
  and mutated signals had finite energy at such a, their
  difference would, contradiction. Therefore exact far
  orthogonality, calibrated Euler moment, PNT, and local
  reconstruction alone do NOT prove the cofinal bound.
  This is a non-authentic added continuous signed source,
  not evidence about actual zeta. The integer prime source
  is what the next inequality must exploit.

Dependency cut: choose reciprocal-coordinate critical Gram
and actual square timing (different basis and specific
cross-window cancellation); local continuous block energy
priced by scale (different positive observable avoiding
far sums); square-of-square native H-envelope (sister
source, sparse criterion); signed Weil pin (distinct
missing positivity). Probe pass means finite identities,
arithmetic marks and rigorous interval overlap; failure
violates an identity; ambiguity is overlapping enclosures
for comparative numerical claims, never global convergence.
Exact cancellations now hold across completely separated
critical pulses, not the surviving coherent near sector.
We have proved a fine rounding-energy discharge and a
localized finite coercivity equivalence, NOT the required
uniform near-block arithmetic bound. Next lamp: explicitly
bound the signed centered C_B fluctuations and M_B²/B
in (7) using actual original prime-power marks, test against
the hostile mutation preserving the first signed moment,
and keep all adjacent-window overlap. RH PROVED BY THIS PACKET: NO.
