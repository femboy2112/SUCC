# PRINCIPIA HORIZONTIS — computation across a nonfaithful arithmetic boundary

Research-only child of #988, pinned at a8ad5e58c33bfd554b42c47c576d6c1f283deb08.
Author direction: Tom Murphy VII's *NaN gates and flip FLOPS*;
floating-point encoding both bears arithmetic information and
implements computation; investigate infinity/NaN as an analogy
of interior/exterior transport while retaining the unknown carry.

**Result.** An infinity/NaN tag can carry executable information
while forgetting arbitrarily large families of relative histories.
The authentic BBP phase is lost to fixed-precision rounding
before overflow, its significand stabilizes at every fixed precision,
yet its phase boundary has infinitely many cluster points.
A new exact adversarial family proves that arbitrarily accurate
polynomial kernels can preserve the zero seed, any prescribed
finite number of exact BBP pulses, arbitrarily many jets at BOTH
endpoints, and positivity, while having dyadic periods and hence
a non-normal radix orbit. The full analytic law or full moment
family identifies the source, but finite local data do not.
This is a sharp obstruction to proving native cofinal sewing from
finite observations or finite endpoint jets alone. No normality
proof is claimed.

## 0. Passport and hole contract

Source: [SS-01–06, #988](../principia_susceptibilitatis/SUSCEPTIBILITAS.md),
[HP-04–05, #985](../principia_horologii_polorum/HOROLOGIA.md),
[FC-05, #983](../../2026-12-21/principia_frontis/FRONTIS.md),
[LM-01–07, #982](../../2026-12-21/principia_liminium/LIMINA.md).
Previous strongest result: actual chronological pairings with
the mandated 17² current and a compensated cofinal selected
phase; the complete dynamic complement is not yet controlled.

Primary external references (read 2026-12-22):
- Tom Murphy VII, *NaN gates and flip FLOPS*, SIGBOVIK 2019,
  https://tom7.org/nand/nand.pdf, especially §§1.3, 2, 3.
  A deliberately humorous computer science paper; the gate
  truth table, rather than its jokes about real numbers, is used.
- IEEE 754-2019 standard landing page:
  https://standards.ieee.org/ieee/315/6210/ .
  Relevant sections 6.2 (NaNs), 7.2 (invalid operations),
  7.3–7.4 (division by zero and overflow), 9.6
  (minimum/maximum variants). The 2019 maximumNumber replaces
  the 2008 maxNum for our quiet-NaN input domain.
  Local C fmax receipts are not a standards conformance suite.

Primary object: literal R, zero-origin U_n, binary phase y_n
and full signed chronological complement, not an arbitrary
electronic simulation. Observable: finite encoding, retained
relative defect, analytic endpoint data and actual phase.
Mechanism under test: boundary completion / context transport.
Success predicate for this round: a mathematically faithful
boundary lift, a discriminating native theorem, and an adversary
that separates local endpoint evidence from global source
rigidity. For normality the target remains the native signed
residual difference tending to zero in density on an
actual counting-preserving even-to-odd deck correspondence.

Rivals declared before the probes:
A. Infinity/NaN uniquely identify the arithmetic state or encode
   every path that reached them. Refuter: different operations
   with identical result tags and differing histories/flags.
B. Fixed finite numerical precision preserves the asymptotic
   radix readout until overflow. Refuter: exact rational
   quantization of the native phase before overflow.
C. Finite exact history plus arbitrarily high endpoint jets
   and uniform approximation force the sought global deck.
   Refuter: an explicit zero-seed, dyadic-period rival matching
   every declared finite condition, including positive source.
D. The full marked source law identifies the phase; only the
   projection may forget relative histories. Survives this
   round. Its sufficient extra structure is NOT the proof of
   native joint residual cancellation.

Dependency cut: replacing BBP-specific estimates by carrier
fibres alone is still insufficient. Pure Boolean universality
is intrinsically useful but carries no implication about pi.
Precision transport gives an actual deterministic information
loss theorem; exact moment/jet twins give a strong adversary
against endpoint-local proof strategies. The latter two
are orthogonal to the existing birth-wave selector and are
the main results. A physical black-hole interpretation,
abstract reversible gate model and analytic continuation
are different notions; no gravitational theorem is inferred.

## HZ-01. Exceptional labels compute but do not carry all history

Let qN denote a quiet NaN, I positive infinity. Use
N=logical false and I=logical true. On D={qN,I}, identify
NaN representations only at the status level.
Define J(a,b)=I−maximumNumber(a+b,−I).
Tom's 2008 operation maxNum and a C fmax implementing its
quiet-NaN behavior give the same table on this domain.
J(qN,qN)=J(qN,I)=J(I,qN)=I; J(I,I)=qN.
Thus J is NAND, closed on D, and complete for finite Boolean
circuits (NOT(a)=J(a,a), AND=NOT J, OR by De Morgan).
Arbitrary computations additionally require a clock,
memory, wiring, and unbounded resources in the mathematical
model. A finite floating word alone is not a whole computer.

Correction to the playful paper: with the declared encoding,
maxNum restricted to D is OR and multiplication is AND;
the surrounding prose reverses the names, but the explicitly
displayed NAND gate is correct. NaN and infinities have
bit encodings. IEEE binary formats encode infinities with
all-ones exponent and zero trailing significand, NaNs with
nonzero trailing significand. The binary3 format proposed
in the paper is hypothetical. Do not infer general
IEEE conformity or a speed advantage from the NAND table.

The arbitrary-input claim "finite plus finite remains finite"
does not hold at fixed precision. With binary64 DBL_MAX
twice, the inner sum overflows and the gate returns NaN.
This general-domain counterexample does not impair the
two-symbol NAND proof.

### The typed boundary fibre

For a deterministic computation f:X→Z and a projection
q:X→Y, a completed label y has a fibre q^{-1}(y).
f descends to that label iff it is constant on every fibre.
Typed one-operation completion is the image of

    x -> (q(x), f(x)),

with both projections. It is universal in the elementary
precise sense: every refinement r of q through which f
factors has a unique map from im(r) to im(q,f), determined
by the pair. This is the coarsest observation sufficient
for the chosen operation. It is NOT the full history unless
the pair is injective.

For an allowed family of computation contexts ℱ, take
x~x' iff q(C(x))=q(C(x')) for every allowed context C
(including identity and respecting domains). For total
contexts closed under composition this equivalence is
stable under those contexts, and is the largest such
equivalence refining visible equality. Proof: compose
the separating context with the operation; conversely
any stable refinement of q must agree under every context.
This is the contextual quotient, not a claim that
IEEE equality == is an equivalence on all floating words.

For NAND, the output I has three input histories, and qN
has one. Therefore even on D² no postprocessor of the
output can reconstruct both inputs. An injective record
(J,carry) needs at least three carry labels (two bits in
worst-case fixed-width binary storage). Such a record
exists by enumerating each fibre, or using the reversible
extension (a,b,c) -> (a,b,c XOR NAND(a,b)).
This is a combinatorial information requirement, not a
thermodynamic cost theorem. Under uniform independent
Boolean inputs the entropy of the history conditional on
the output is (3/4)log_2 3 bits. It is not determined
by whether the result is NaN or infinity alone.

Actual binary64 C11 receipt: all four NAND cells;
I−I and 0/0 give NaN and FE_INVALID; existing quiet NaN
plus 1 gives NaN without FE_INVALID. Finite overflow
and 1/0 both give I but have different flags. fmax
can return a finite value from one quiet NaN operand.
J(I,−I) returns I while invalid remains flagged.
Thus status and operation/exception record are distinct
observers. Payload, flags, rounding mode and instructions
may contribute diagnostic information, but do not
universally recover an arbitrarily long history. The
receipt is specific to local C/libm and round-to-nearest.

## HZ-02. Completing separately and subtracting does not commute

For any bounded real sequence r_n take exact interior
paths A_n=n+r_n, B_n=n. Both tend to positive infinity,
but A_n−B_n=r_n. For any fixed L, constant r_n=L is
possible; arbitrary bounded time-varying residuals are
also possible. If a completion stores only the two
infinity labels, the difference fibre contains every
bounded sequence. In particular there is no
single-valued extension of real subtraction continuous
at (+infinity,+infinity) on the product of individually
completed real lines (two constant residual controls suffice).
Infinity is a legitimate endpoint for certain paths; it
is not a limit of NaN values.

This is not merely an overflow effect. In binary
precision p with unbounded exponent and ties-to-even,
the two exact operands 2^m+r and 2^m round to the same
2^m for every fixed bounded r once m is sufficiently
large. One-sided spacing at the binade boundary is
2^(m-p) below and 2^(m-p+1) above; both become arbitrarily
large. Subtracting BEFORE quantization preserves r up to
the rounding of r itself. Subtracting AFTER independently
quantizing produces zero. With a finite exponent range,
eventually both may instead overflow and subtraction is NaN.
Neither output determines r.

A faithful lift can use (A,B,A−B) with the paired difference
retained, or, on this bounded-difference domain, (B,r) from
which A is exactly recovered. At sequence level quotient
bounded residuals by sequences tending to zero if only
ordinary asymptotic readouts are required; distinct
classes remain even when both marginal limits coincide.
For a radix problem the economically relevant subgroup is
the circle residual modulo sequences null in density,
not the ordinary absolute error of either large operand.

The black-hole analogy is purely mathematical: interior
relative histories can be inaccessible after an observer
projection, and the joint comparison may require a more
faithful representation. No assertion about horizons,
unitarity, gravity, singularities, physical information
retrieval, or energy follows from this model.

## HZ-03. The authentic zero-origin BBP precision horizon [PROVED]

Use the actual SS-01 definitions

    R(t)=(1−t)/D(t),
    D(t)=(2−t²)((t−1)²+1),
    alpha=integral_0^1 R=pi/16,
    T_n=integral_0^1 t^(8n)R(t) dt,
    U_n=16^n alpha−T_n, U_0=0,
    x_n=U_n/16, y_n=x_n mod1.

Let a_n=U_n/16^n. Since the literal polynomial force
r(j)=integral_0^1 t^(8(j−1))(16−t^8)R(t)dt
is strictly positive, a_n increases to alpha.
a_1=47/240>1/8 and alpha<1/4. Thus for every n>=1,

    2^(4n−7) <= x_n < 2^(4n−6).

Define e_n=4n−7, s_n=x_n/2^e_n=8a_n. The exact
significand satisfies

    s_n = pi/2 − 8 T_n/16^n.

In particular s_n -> pi/2 in [1,2), with the
full chronological phase still present in the pair
(s_n,e_n). For every fixed binary significand precision
p, round_p(s_n) eventually equals round_p(pi/2),
since pi/2 is irrational, not a dyadic rounding boundary.
The significand alone freezes at every fixed resolution.

With RN ties-to-even in a binary binade and unbounded
exponent, the spacing of the rounded x_n is

    Delta_(n,p)=2^(4n−p−6).
    |RN_p(x_n)−x_n| <= 2^(4n−p−7).

Rounding across the upper binade boundary still respects
this half-spacing bound because the boundary is a grid
point. Positive power-of-two rescaling commutes with
this ideal unbounded-exponent quantization. Therefore
as soon as 4n−p−6>=0, the rounded x_n is an integer.
The readout y_(n,p)=RN_p(x_n) mod1 is exactly zero.
This is true even if the original x_n was supplied
as a perfectly exact rational, before any iterative
floating error or overflow could occur.

For p=53, every n>=15 within binary64's finite range
has rounded phase zero. n=14 also happens to round to
an integer in the exact receipt. n=258 is the first
overflow of this x_n (not U_n) in binary64 round-nearest,
because e_257=1021 and e_258=1025. No assertion about
other algorithms' overflow tick is made. Exactly
227 nonzero native binary-primary labels are erased by
integer rounding in n=15,...,257, in the receipt.
The native z_n=(2(n mod2)−n) mod16 is the 2-primary
address of U_n mod16, not its real fractional digit.
If z_n≠0 then y_n≠0 as a rational circle phase; the
converse need not hold. Example n=15: z=3,
while the ordinary circle distance of y_n to rounded
zero is approximately 0.4484722155.

Conversely p(n)=4n+l(n) implies circle error at most
2^(-l(n)−7); so surplus precision tending to infinity
is sufficient for uniform recovery of phase. This
uses unbounded exponent or a separate exact exponent
coordinate. For the whole binade class the threshold
is sharp in the following sense: if p(n)−4n is bounded
above by C along an infinite subsequence, its grid
spacing is at least 2^(-C−6) there. Two inputs at the
lower binade boundary and a fixed increment
delta=min(1/4,2^(-C−8)) then share the rounded value
but have distinct fixed-separated phases. No universal
real-phase recovery from this encoding alone along
that subsequence. This is not a claim that a particular
algorithm for pi necessarily needs those bits: modular
arithmetic, symbolic knowledge, and exact source
reconstruction can avoid direct large-real rounding.

The actual "precision debt" is the retained difference

    rho_(n,p)=x_n−RN_p(x_n),  y_n=y_(n,p)+rho_(n,p) mod1.

Once the visible rounded phase is zero, this residual
contains the ENTIRE authentic phase. Its arithmetic
content can grow despite vanishing relative error.

### HZ-03b. The moving phase boundary is infinite, not just a NaN tag

Let b_n=16^(n−1) alpha mod1. By BBP, d(b_n,y_n)<=T_n/16
->0, and b_(n+1)=16 b_n mod1. For every fixed p,
y_(n,p)=0 eventually in the unbounded-exponent model.

Yet b_n cannot have a finite omega-limit set K. Proof:
compactness gives a nonempty K, dist(b_n,K)->0, and
continuity gives F(K)=K for F(t)=16t on the circle.
If K is finite, F restricts to a permutation. Once
the orbit is sufficiently close to K, nearest labels
are unique and follow that permutation: choose
epsilon less than one third the minimum separation
and small enough that 17 epsilon is less than that
separation. The same argument works for singleton K.
From that point d(b_(n+j),F^j(k))<epsilon for every j.
Choose epsilon<1/32. A nonzero circle difference
within epsilon has next distance 16 times as large
as long as it remains within epsilon. Remaining
within epsilon forever therefore forces d(b_n,k)=0.
Since a finite cycle of F consists of rational points,
this would make alpha rational, contradicting pi's
irrationality. Thus K is infinite. The same K is the
cluster set of the authentic y_n.

In particular, in the unit-circle readout
exp(2 pi i y_(n,p)), taking n->infinity at fixed p
then p->infinity gives 1. Reversing the limits gives
the authentic native phase sequence, which does not
converge at all. The local projection and the moving
chronological completion do not commute.

The compact boundary of (s_n,y_n) at s=pi/2 is
precisely {pi/2} x K. It cannot be reduced to finitely
many angular tags if the readout is required to
approximate every sufficiently late tick. This
does NOT prove K is the whole circle, or that
its empirical measure is Haar. Negative control:
beta=sum_{j>=1}16^(-2^j) is irrational but its radix
orbit converges to zero in density (among the first
N times, only O(d log(N+d)) have a nonzero one of
the next d digits). Its cluster set is also infinite.
Hence an infinite fibre does not force normality.

## HZ-04. Two-endpoint, finite-history, positive nonnormal twins [PROVED]

This is the new adversarial theorem for the native
analytic susceptibility programme, not an approximation
to pi's digits. Let N>=0, K,L>=0, epsilon>0.
There exists a polynomial P_* with rational coefficients
(a new KERNEL, not the original BBP numerator P) such that

(i) P_* has the same derivatives as R through order K
    at 1 and order L at 0;
(ii) for every 1<=j<=N,
     integral_0^1 t^(8(j−1))(16−t^8)P_*(t)dt = r(j);
(iii) alpha_*=integral_0^1 P_* dt is dyadic rational;
(iv) |P_*(t)−R(t)| <= epsilon * t^(L+1)(1−t)^(K+1)
     on [0,1].
For epsilon<1/4, P_*(t)>0 on [0,1), and it vanishes
at 1. The full zero-origin r and U histories through N
are EXACT, not merely rounded, while its eventual
radix orbit approaches zero, so it is not normal.

Construction. Write w(t)=t^(L+1)(1−t)^(K+1),
f_0(t)=1, f_j(t)=t^(8(j−1))(16−t^8) for 1<=j<=N.
These N+1 polynomials have rational coefficients,
and span the monomials 1,t^8,...,t^(8N) by triangularity
(top t-degree 8j for j>=1). Their weighted Gram matrix

    G_ij=integral_0^1 w f_i f_j dt

is rational and strictly positive definite: any nonzero
linear combination is a nonzero polynomial, positive
squared integral against w>0 on (0,1). Thus G is invertible.
All moments are exact rationals; for expanded monomials
one can use the integer beta identity
integral t^a(1−t)^b=a!b!/(a+b+1)!.

A rational Hermite polynomial J matching both endpoint
jets exists. Explicitly choose the upper Taylor
polynomial in u=1−t, then add (1−t)^(K+1) times a
degree-L polynomial to repair the lower jet, solving
a triangular system with unit constant coefficient.
All Taylor coefficients are rational since R is rational
with nonzero denominator at both endpoints. For the
special upper-only case L=-1, omit the lower repair and
use w=(1−t)^(K+1).

The quotient H=(R−J)/w extends analytically through both
endpoints. D(t)=(2−t²)((t−1)²+1) lies between 1 and 4
on [0,1], and H=Hnum/D with Hnum=(1−t−D J)/w a rational
polynomial, by exact divisibility. Define

    Q_M(t)=Hnum(t)/4 * sum_(m=0)^M (1−D(t)/4)^m.

Then ||Q_M−H||_infty <= C (3/4)^(M+1) with
C=sum of absolute monomial coefficients of Hnum.
Hence B=J+w Q_M is rational and approximates R
arbitrarily closely in the weighted norm of (iv),
while already matching both jets. No Weierstrass
existence oracle or numerical fitting is needed.

Choose any nearby dyadic alpha_* (e.g. rounding
integral B on a fine dyadic grid). Set targets
v_0=alpha_*, v_j=r(j) for j>=1. Form the rational
vector b_i=v_i−integral f_i B and solve

    c=G^(-1)b,
    P_*=B+w sum_i c_i f_i.

Then integral f_i P_*=v_i exactly, and the correction
cannot change either specified jet. Moreover, b tends
to zero as M and dyadic precision increase; G^-1 is
fixed for the declared finite N,K,L, so the correction
can be arbitrarily small in the weighted norm.
This proves (iv). Explicitly, with F_i=sum of absolute
coefficients of f_i, delta=||Q_M−H||_infty bound,
dyadic grid error eta, each |b_i|<=F_i(delta+eta);
sum_i |c_i|F_i <= A(delta+eta) where
A=sum_ij F_i |G^-1_ij| F_j. Choose M and dyadic
precision so delta+A(delta+eta)<epsilon. Our code
uses exact rational comparisons and verifies the
actual correction norm with these coefficient bounds.

For positivity, R/(1−t)=1/D>=1/4. The weighted
perturbation is bounded in absolute value by
epsilon(1−t), so epsilon<1/4 suffices.

Define the rival authentic-to-itself recursion

    T_n^*=integral_0^1 t^(8n) P_*(t) dt,
    U_n^*=16^n alpha_*−T_n^*,
    U_(n+1)^*=16 U_n^*+
      integral_0^1 t^(8n)(16−t^8)P_*(t)dt, U_0^*=0.

This follows by exact subtraction, and (ii) implies
U_j^*=U_j for all j<=N. Every arithmetic coordinate
of those literal rational states agrees; the construction
does not assert the same future prime denominator
lanes or the original four poles. Since alpha_* is dyadic,
16^(n−1)alpha_* is an integer for all sufficiently
large n. T_n^* tends to zero by boundedness and dominated
convergence; hence U_n^*/16 mod1 ->0, never Haar.
No inference from finite phase counts.

We also have the uniform tail comparison

    |T_n^*−T_n| <= epsilon integral t^(8n) w(t) dt
                   = epsilon Beta(8n+L+2,K+2)
                   = O(n^(-K−2)).

So arbitrary finite orders of the analytic endpoint
asymptotics are retained while the global radix measure
of the rival is degenerate. For native R,
R(t)=(1−t)+O((1−t)^2), whence
T_n=1/((8n+1)(8n+2))+O(n^-3), and n²T_n->1/64.
The paired SS-01 logarithmic norm exp(8T_n) tends
to 1 with this tail law. Preserving finite asymptotic
orders of this norm does not certify normality;
we do not claim the native paired logarithm
factorization itself is shared by the rival.

If the whole analytic germ at either endpoint is
fixed, the situation changes. Two analytic functions
on a connected neighborhood agreeing in every Taylor
coefficient there agree identically by the identity
theorem. Alternatively the ENTIRE moment family
r(j) fixes R even among continuous kernels:
for difference G(t)=(16−t^8)(R(t)−P_*(t)),
integral G(t) t^(8j) dt=0 for all j>=0.
Polynomials in t^8 are uniformly dense in C[0,1]
(by Weierstrass approximation of g(u^(1/8))), hence
integral G²=0 and G=0. No freedom left.
This gives a sharp finite/infinite observation distinction.
Of course fixing the exact rational four-pole formula
also fixes R; the theorem never refutes a proof exploiting
that global formula. The adversaries cannot be installed
as authentic BBP histories indefinitely.

For reproducibility: the controls include upper-only
(N,K)=(0,0),(1,1),(3,3),(6,4),(8,7), a two-endpoint
(N,K,L)=(5,4,3), and a CERTIFIED weighted-close
(N,K,L)=(2,2,2) rival with epsilon=1/32.
The latter is strictly positive on [0,1), degree 457,
target 6908435304715/35184372088832 (dyadic), and the
computed exact weighted-error bound displays as
0.001467121019... . Each specified moment and jet is
checked by expanding the final polynomial and integrating
monomials, independently of the beta Gram construction.
Mutation adding w preserves jets but changes the
integral and first pulse. Alternative rational periods
are also tested. Scope: no adversary duplicates infinite
authentic source or every recurrent shell at all times.

## HZ-05. The next native carry-sewing target

SS-05b already constructs cofinal actual chronological
maps with a prescribed sharp 17² current and a fresh
native compensator. For a stage S,q and selected edges,
c_m−c_n=epsilon_edge+R_S,q(m)−R_S,q(n) mod1, where
R_S,q=c−O_S−W_q is the entire dynamic complement
(not the kernel R). Passing to triangular arrays of
edges E_N, define the group of circle-valued arrays
modulo the subgroup null in density:
a~b iff for every delta>0, the proportion of paired
edges with d(a,b)>delta tends to zero. The null arrays
form a subgroup by triangle inequality and union bound.
In this category the compensated seam is exactly the
class of the relative complement; its vanishing is
the existing sufficient gate, not a newly proved
vanishing theorem.

The important lesson of HZ-01–04 is a *noncommutation*
criterion for proposed future cuts. A completion that
forgets the relative phase cannot infer the signed
current from the independent completed endpoints.
Even an infinite collection of finite-precision limits
taken before moving the chronological index is not the
same operation as applying the co-moving phase receiver.
Endpoint asymptotics and positivity, no matter how many
finite orders are retained, are not a substitute for
the authentic global source law.

Next lamp: exploit global continuation of the fixed
four-pole rational kernel together with co-moving
character transport. A serious candidate must use the
coupling of all moments or the literal pole/conductor
law, predict the authentic phase behaviour, and reject
the HZ-04 nonnormal twins at a declared structural
step. It must still retain both endpoint histories
and the SS-05 forced 17² current. A failure to reject
the twin when only finite moments/jets are used is a
decisive counterexample to that proof route. A rejection
because the four-pole law is different is necessary,
not by itself sufficient for native seam rigidity.

No context-saturated finite probe, code trace, proof
of an infinite phase fibre, or boundary metaphor can
supply the density-null residual without that missing
argument. Base-16 pi normality remains OPEN.

## 6. Claim ledger and validation

| Claim | State | Boundary / evidence |
|---|---|---|
| J is NAND on {quiet NaN,+Inf} | DISCLOSED | Table proof, local C receipt |
| Arbitrary input J agrees with the two-symbol detector | REFUTED | Finite overflow example |
| Status determines path/exception history | REFUTED | C flags, 3-to-1 NAND fibre |
| Joint residual is recoverable from independent infinity limits | REFUTED | Arbitrary bounded r_n difference |
| Least one-operation/contextual refinement | DISCLOSED | Explicit universal factorization |
| Native BBP precision horizon and scale threshold | DISCLOSED | Exact binade derivation and rational rounding |
| Native phase boundary has infinite cluster set | DISCLOSED | Expansivity and irrationality; not Haar |
| Finite precision normalizes the whole phase | REFUTED | Exact integer rounded phase, nonzero primary labels |
| Finite two-endpoint jets and exact source prefix force normality | REFUTED for the stated kernel class | Positive arbitrarily close dyadic rivals, HZ-04 |
| Complete analytic germ or all moments identify source | DISCLOSED | Identity theorem / density |
| Carry class vanishes for native chronological seam | OPEN | HZ-05 identifies required global lift; #988 carry retained |
| Physical black-hole information-theoretic identification | NOT ESTABLISHED | Analogy only |

From the repository root:

    python research/2026-12-22/principia_horizontis/probe.py
    python -m unittest discover -s tests -p 'test_principia_horizontis.py'
    cc -std=c11 -O0 -frounding-math -fno-fast-math -fno-builtin \
      research/2026-12-22/principia_horizontis/native_nan.c -lm -o /tmp/succ-native-nan
    /tmp/succ-native-nan

RESULTS.json contains reproducible finite exact-rational
checks (decimal errors are displayed approximations only);
IEEE_RECEIPT.json is the local native executable receipt.
No pre-existing donor, canonical registry, main, or release
changes. The complete residual remains explicit.
