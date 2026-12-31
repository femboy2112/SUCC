# PRINCIPIA DECOHERENTIAE OBSERVATORIS
## Exact history-only aperture decoder, real/adelic Zeno realization and spectral fibre

Additive child of #1206 DYNAMICES PONTIUM, pinned parent
70d9fbfaf4e1cf0fe66f95f29e8cba3e750b18a8. All earlier marked
N-encoded J*0, signed Gamma, PP, RZ and EHHS history preserved.
No import, archive or earlier claim rewritten.

**Question:** recover missing finite aperture indices by exploiting
already paid history, not by silently reading the seed from its N
address, inspecting the unobserved output, or assuming an exact real
oracle. Separately construct the strongest precise version of Leah's
integer -> real -> adelic -> realized integer Zeno hypothesis.

**Verdict:** exact necessary and sufficient decoder for a finite
arbitrary valuation word with any collection of paid prime-power
state and transverse reports; a native signed Gamma clock inverse;
a blind full integer decoder from paid exact signed differences;
and a sharp no-new-information test for prospective target reports
and next valuation. The general bounded-precision closure claim
remains false, with surviving candidate fibres explicitly retained.
Real/adelic branch evolution is conjugate and commutative, but a
literal continuum traversal is neither necessary nor implied.

## DO-01 — Native signed Gamma clock decoder

Start with the actual independently rebased lag-one PP frames
in talisman_entanglement.lag_one; do not input source x, states,
the valuation letters or frame labels to the inverse. Let the
two words at frame index j have dyadic products P_j, Q_j. For
a word a_0,...,a_T, define

    P_j = 2^(a_0+...+a_(j-1))
    Q_j = 2^(a_1+...+a_j)
    D_j = P_j-Q_j; D_0=0.

The absolute full and half-odd affine lanes have recurrences
C'=3C+P, B'=3B+P(2-2^(a-1)). Independently rebasing the right
word yields signed differences with impulses c_j,b_j at j>=1:

    c_j = D_(j-1)
    b_j = 2 D_(j-1) - D_j/2.

Thus a previously hidden dyadic product difference is recovered
by the other lane:

    D_j = 4 D_(j-1) - 2 b_j.

The C lane independently checks the delayed difference. Indeed
for one absolute frame, 2B=C+H-P (H=3^j), which also yields the
same identity after subtracting equal H. This is endogenous
algebraic redundancy, not a new stochastic sample.

For first nonzero D_j, earlier letters a_0,...,a_(j-1) are
equal by induction. Write |D_j|=2^v(2^g-1), g>=1, which
must have that form (v=v2(D_j), g=log2(oddpart+1)). Then

    a_0 = v/j             if D_j<0
    a_0 = (v+g)/j         if D_j>0.

Proof: D_j=2^((j-1)a_0)(2^a_0-2^a_j).
If D_j<0 the lower exponent is a_0, otherwise a_j=a_0-g.
These formulas determine the origin clock uniquely under
positive-integer tests. Recursively recover each later letter
from

    2^a_j = 2^a_0 - D_j / 2^(a_1+...+a_(j-1)).

The implementation checks all powers, divisibilities and both
forward replay lanes. No ambiguity remains once a nonzero
difference has been paid. At a wholly silent prefix all letters
are equal but their common value is unknown from these lanes.
Every constant positive valuation word is possible (DO-02);
one extra paid anchor or the exact transverse inverse below
resolves it. No early recovery before the first nonzero impulse
is credited to the later observation. B_j already depends on
a_j; this is not a method of predicting an unobserved letter.

Actual PP source tours and inherited silent pulse controls
are retained. The long silent cases R=4,5,8 have first nonzero
clocks 108,44,172 respectively; the decoder recovers all paid
letters only when that difference is available. Source zero/merger
comparison stops are retained; the original chronology continues
through its requested cap, but post-merger marks are not claimed
as live PP correction events.

## DO-02 — Universal finite word as a congruence cylinder

Number a finite word a_0,...,a_(n-1); A_i=sum_{j<i} a_j,
H_i=3^i, C_0=0,C_(i+1)=3C_i+2^A_i. The exact affine history is

    2^A_i x_i = H_i x_0 + C_i.

DP-06 proved cylinder equality for a realized word. In fact
every finite positive valuation word is realized by positive odd
seeds in exactly one residue class:

    x_0 = r_2 mod 2^(A_n+1),
    r_2 = (2^A_n-C_n) H_n^(-1) mod 2^(A_n+1).

Proof: the right side makes the terminal affine numerator have
valuation exactly A_n. For i<n, write
C_n=3^(n-i)C_i+2^A_i C_suffix with C_suffix odd since its
first term is odd and all later contributions even. Reducing
modulo 2^(A_i+1) forces H_i x_0+C_i = 2^A_i mod
2^(A_i+1). All earlier states are odd integers; each branch
relation imposes exactly the chosen valuation. Positivity follows
by induction from the positive seed and odd map. Conversely
the actual terminal parity gives the stated congruence.
This is checked independently over complete small periods.

## DO-03 — Pull every paid report back to the origin; retain all debt

Let a paid report consist of an opaque N mark, time i, kind
(state or signed transverse difference), p in {2,3}, depth d,
and residue u. The decoder may not decode a hidden seed from
the mark. The instrument supplies residues from actual marked
tapes only to validate afterwards. Modulus one is trivial.

For a **state** report x_i=u mod p^d, pull back via

    H_i x_0 = 2^A_i u-C_i.

For a **PP transverse** report delta_i=x_i-x_(i+1)=u mod p^d,
use the exact branch relation

    (2^a_i-3)x_i = 2^a_i delta_i+1.

Here alpha_i=2^a_i-3 is a unit at both 2 and 3.
Consequently the pulled back congruence is

    alpha_i H_i x_0 =
        2^A_i (2^a_i u+1) - alpha_i C_i.

For p=2 the modulus on this expression is 2^(A_i+a_i+d)
(state: 2^(A_i+d)); alpha_i H_i is invertible and gives
one residue at precisely that depth. For p=3 the modulus
is 3^d, and 3^i cancels after explicitly testing divisibility
of the right side by 3^min(i,d). The remaining depth is
max(0,d-i); alpha_i is invertible. A failed constraint or
overlapping inconsistent residue is rejected, not averaged.

In particular a same-depth paid PP difference provides the
dyadic information of the **next** state and ternary information
of the **current** state. This is relative to a known letter,
not an unused measurement of an unknown output for free.
All actual reports, carry RHS, coefficients and depth are
retained on the rail so that reduction to maximum depth does
not erase chronology.

Because prime-power congruence classes at one prime are nested
when compatible, the entire historical constraint intersection
is exactly a single CRT progression of positive seeds

    x_0 = r + L h, h in N,
    L = 2^b 3^c, 0<r<L,

where (empty maxima omitted)

    b = max(A_n+1,
            max_state(A_i+d_i),
            max_delta(A_i+a_i+d_i))   [dyadic reports]
    c = max(0,max_reports(e_i-i))      [ternary reports].

The normal form is independent of report order; the marked
witness tape is not discarded. Every seed in the progression
is valid, and every valid seed is in it. This supplies the
universal property: any assignment realizing all the given word
and report maps factors through this precise intersection,
with a unique nonnegative progression index h. No probabilistic
prior is needed. The two exponent maxima are a max-plus
historical precision ledger, not an additive count of fresh bits.

## DO-04 — Exact decoder frontier and relative decoherence law

At terminal time n the candidate integer is

    y(h)=y_0+S h,
    y_0=(3^n r+C_n)/2^A_n,
    S=3^n L/2^A_n.

For target bipolar depths (d,e), the exact number of distinct
possible terminal residue pairs is

    R = 2^max(0,d-(b-A_n)) 3^max(0,e-(c+n)).

The map h mod R -> target residue pair is a bijection (orders
of S at each prime, followed by CRT). Recover either direction
with exact modular arithmetic; the actual index is only selected
once a report distinguishes it. R=1 is the precise test for no
new information needed at that target. Otherwise at least R
distinguishable side states are needed in the worst case; this
is sharp but NOT a sum of independent new entangled factors.
An independent finite source interval also suffices if it
contains exactly one candidate. In particular for a known starting
bound, a long enough paid word can distinguish the source; the
word is information, not an oracle for eventual termination.

If extra reports already on the historical rail increase L to
L'=L K, the surviving old indices h=h_0+Kk. Hence

    R' = R/gcd(R,K).

Under a declared *uniform coherent* reference over one candidate
for each target residue, a compatible resolved branch has rank R'
and purity 1/R', compared with 1/R. The exact information/area
drop under conditioning is log gcd(R,K). On a uniform cohort
h mod lcm(R,K), put H=h mod R and J=h mod K. Direct joint counts
give I(H:J)=log gcd(R,K) and H(H|J)=log R'. This is a classical
fibre-information identity and an EHHS flat-spectrum comparison
if coherently prepared; it is not literal physical decoherence.
Keeping the outcome register accounts for information rather
than deleting it. Changing the population by conditioning must
not be misrepresented as a parent RZ current over an unchanged
population; the complete pair/current tapes of DP remain separate.

**No-future-letter decoder.** At the current terminal fibre of
step S, the paid dyadic precision is B=b-A_n. If
a=v2(3y_0+1)<B, the same valuation holds for every candidate,
so append that letter without observing the next state. The
next fibre uses unchanged r,L; its dyadic precision decreases
by a, its ternary precision increases by one. If a>=B,
then all valuations >=B are possible (solve the affine
congruence in h, whose coefficient after removal of 2^B
is odd). No unbounded tail choice is certified. Conditional on
a supplied next letter one can rerun DO-03 but cannot count it
as already recovered. For equal finite current depth d, when
the next letter a is known and no stronger past report exists,
the usual next ambiguity 2^min(a,d-1) survives. Thus repeated
finite history at unchanged depth is not universal closure.
An earlier adequate precision reserve can pay multiple steps:
given a finite word of sum A, origin dyadic precision A+d is
sufficient for target d>=1; if no other constraints strengthen
it and d>=2, one fewer bit leaves exactly two target values.

## DO-05 — Blind full integer recovery from signed PP history

A separately paid exact delta at edge i and its valuation a
gives, from the native PP branch equation,

    x_i = (2^a delta_i+1)/(2^a-3).

The denominator never vanishes for a positive integer a.
Invert the paid affine frame to get x_0, check integrality,
positivity, and the entire forward word and delta tape.
This is a true exact decoder with no origin or terminal
argument. In nonconstant cases DO-01 supplies the letter
from signed Gamma difference impulses alone. This is stronger
than the previous decoder that required the exact terminal.
But an exact delta is an unbounded integer observation; this
is reuse of paid source information, not free precision.

For a constant-word silent Gamma prefix, an exact zero delta
forces x_i=1 and a=2 (positive odd fixed point). For two
consecutive nonzero exact differences in a constant word,

    delta_(i+1) = (3/2^a) delta_i.

Their ratio determines 2^a=3 delta_i/delta_(i+1), so the
common exponent has a native decoder too. It is not claimed
from a single nonzero delta without any clock anchor.
The inverse tests all supplied exact differences. Therefore
signed Gamma lanes and two consecutive exact past PP differences
recover the exact finite seed/word in these domains, including
fully silent constant words. This does not predict whether any
unknown positive odd integer eventually reaches one.

The probe supplies full actual chronology to the instrument
only; the decoder arguments are signed impulses and selected
past differences, with the seed withheld. The prior modular
probe still labels its separately paid next valuation and
anchor; the full decoder removes the anchor on exact data.
Twenty native source/window conditions, held-out 6171 and
12345, and three authentic inherited silent pulse histories
are validated. For seed 27, 12 turns and depth 8, the initial
report and word yield 128 endpoint candidates; admitting the
already paid delta reports reduces this to one. Predicting
one more step at that same depth restores four candidates.
The sufficiently precise initial anchor instead closes both
next valuation and report without a future-letter oracle.
Finite capacity savings do not prove sublinear PP recharge
or RO-R/OT-08.

## DO-06 — Real/adelic/realized integer Zeno conjugacy

For positive odd x put u=1-2^(-x) in (0,1). On the discrete
branch with a=v2(3x+1), define real power dynamics

    1-u' = 2^(-1/2^a) (1-u)^(3/2^a),
    (1-u')^(2^a) = (1-u)^3/2.

This follows from x'=(3x+1)/2^a and is an exact conjugacy
on the encoded discrete integer domain; exponent identities
are retained when a rational denominator would be wasteful.
It is not one global continuous extension over [0,1].
For even a increasing, x=(2^a-1)/3 tends to infinity and
x'=1; for x=4j+3 tending to infinity the valuation is 1,
and x' tends to infinity. Both u tend to 1 but the first
output is 1/2, the second tends to 1. The endpoint cannot
have a unique continuous output. This hostile limit prevents
an unwarranted identification of the whole real continuum
with the integer Collatz map.

At Zeno ticks tau_k=1-2^(-k), read the two prime apertures
and join by CRT. On the diagonal natural source x,

    CRT(x mod 2^k, x mod 3^k) = x mod 6^k.

For a paid valuation a the actual forward map is the
commuting finite diagram

    x mod 2^(k+a) -> ((3x+1)/2^a) mod 2^k,
    x mod 3^k     -> (3x+1)*2^(-a) mod 3^k
                       -> CRT -> x' mod 6^k.

Division in the first line means the integer quotient of a
canonical representative in the paid valuation class,
not inversion of 2 in Z/2^k. The diagram is compatible
under further reductions as exact integer maps. Given a
known finite bound x'<6^k, the realized output is already
exact at that finite tick. The code uses the independent
bound x'<=(3x+1)/2 when input x is known, not a guess from
apparent stabilization. With no bound, finite residues do
not certify that all high digits vanish. A general element of
Z_2 x Z_3 need not be the diagonal image of a natural.
Infinite inverse-limit refinement is a mathematical limit,
not physically traversing uncountably many points or a finite
operation of infinite information acquisition.

## DO-07 — Whole marked N rail in a continuum cell

The unary chart above is good for the simple power equation
but exponentially inefficient for large natural marks.
Use a different prefix-free real chart: for n>=0 and
m=n+1, length l=bit_length(m), code 0^(l-1) followed by
the l-bit binary m. The dyadic cell is

    [m/2^(2l-1), (m+1)/2^(2l-1)).

These disjoint cells partition (0,1) up to endpoint convention,
and their total lengths sum to one: for each l there are
2^(l-1) cells of width 2^-(2l-1). Exact interior address
decodes by reading the initial zero run and subsequent l bits.
This is the elementary Elias gamma prefix code, distinct
from both native Gamma and the analytic Gamma function.
Choose its midpoint to avoid ambiguous endpoint expansions.
For a finite signed rail, encode its length then each
zig-zag natural payload, keeping full mark, order, and carries.
Exact rational cells and inverses are tested, including
1024-bit marks, all zero/nonzero carries and signed tapes.
A countable infinite sequence of finite marks can likewise
be concatenated as a self-delimiting bit stream and embedded
in the ternary Cantor set (binary 0/1 -> ternary 0/2);
each finite marked prefix still requires its explicit digits.
This injective representation does not compress arbitrary N
information into a bounded-precision observation, or make
all future bits operationally accessible.

## DO-08 — Analytic Gamma/Hurwitz-zeta transform of the retained fibre

The *actual set of possible integer outputs*, not a hypothetical
uncoupled ensemble, is the progression y_0+S h of DO-04.
Its counting heat transform (t>0) is therefore

    Z_D(t) = sum_(h>=0) exp(-t(y_0+S h))
           = exp(-t y_0)/(1-exp(-t S)).

Mellin transformation gives, for Re(s)>1,

    integral_0^infinity t^(s-1) Z_D(t) dt
      = Gamma(s) sum_(h>=0) (y_0+S h)^(-s)
      = Gamma(s) S^(-s) zeta(s,y_0/S).

The equality follows by the Laplace integral for each positive
candidate, then absolute convergence (near zero Z_D~1/(S t),
at infinity exponential decay). This is a direct arithmetic
fibre -> analytic Gamma-Hurwitz-zeta bridge. It uses the
actual derived least endpoint and spacing, with no zero
positions, fitted spectral weights, physical temperature or
native raw-source uniformity inferred. At t=log 2 the individual
summands are precisely the missing tails 1-u(h) in the unary
Zeno chart. The Dirichlet and heat functions describe the
whole unresolved fibre. Two actual candidates with the same
paid reports have IDENTICAL such analytic data, regardless of
which h is the actual one. Even the full transform cannot
select the index without further observations; it does not
supply lost precision by a formal analytic continuation.
These functions are distinct from repo Riemann–Zappa lag
currents and the native source Gamma; this is a new explicit
spectral comparison, not a claim of their equality.

Exact rational integral-test brackets for integer s>=2:
with partial sum over h=0,...,K-1 and tail T=
1/[S(s-1)(y_0+SK)^(s-1)], the remaining sum is in
[T, T+(y_0+SK)^(-s)]. Monotone tighter enclosures checked
on five actual word cylinders. No unverified numerical
analytic estimate used.

For separate source authenticity, replay original-zero BBP
Gamma at all paid clocks 1..128 using the four native signed
taps, exact U'=16U+force, conductor lcm and unwrapped
numerator, comparing to the existing native recurrence.
This reconstructs exact paid original-zero Gamma rational
state without endpoint input. BBP analytic realization and
phase history are inherited, but no map identifying this
source with a specific PP seed's hidden index is asserted.

## DO-09 — Obstruction and next lamp

Finite historical decoding is now complete for the declared
constraint family. The native exact signed-lane and PP-delta
inverse gives a constructive path to full history when those
exact quantities are paid. At lower precision the surviving
index has a sharp dimension and the next valuation may also be
undetermined. Fixed-source decoder cost is still a pathway gap:
Can a restricted authentic additional Gamma/PP observable
recover the progression index mod R at a cost already covered
by prior history, uniformly as the source advances? Need a
lawful common-origin map from that observable, with positive,
negative, silence, alias and non-fitted holdout controls.
A full seed encoded in a natural mark or infinite real cannot
be counted as a cheap aperture observation.

No physical decoherence, ER=EPR, Hawking, Einstein equations,
global Collatz, fixed-source recharge, RZ-R, RO-R or OT-08
proof. All statements finite and conditional as specified;
nothing in the real or zeta representation weakens the
Kolmogorov/information cost of a noninjective projection.

Reference for standard Hurwitz-zeta integral/series identities:
NIST DLMF §25.11, https://dlmf.nist.gov/25.11 .
Arithmetic provenance is the pinned parent and actual source
tapes, not the analytic reference.
