# PRINCIPIA SUSCEPTIBILITATIS — Gaussian endpoint susceptibility and the native hidden carry

2026-12-22. Additive research child of #987 at
6e78b7f299220dde1a461d261d13eb8ba0d10bad. Author direction:
derive transverse deck motion through the authentic BBP endpoint
coupling, retaining the complete unknown-unknown carry; investigate
the relation i^(-i)=sqrt(e^pi) as a causal/complex norm identity.

We obtain a paired complex logarithmic realization of the actual
BBP generating kernel, its exact signed susceptibility over the
entire zero-origin polynomial history, and a Gaussian virtual
endpoint lift meeting the binary deck increment at EVERY positive
even tick while preserving every pre-existing odd-prime lane.
Its unpaid charge is localized to one explicitly constructed
new prime at an exact high depth. After retaining and splitting
off that charge, the virtual projected deck motion is exact.
Crucially, a separate genuinely native source certificate proves
that this virtual motion CANNOT be chronologically realized by
preserving all individual recurrent clocks: parity populations
of the 17² exact-depth shell disagree, although their reduction
mod 17 is identical. The sought authentic lift must actually
redistribute correlated primary carries, not preserve every
one independently. SS-05b realizes the optimal forced current
in actual chronology and compensates the joint selected phase
with a fresh native birth, leaving the exact complement.
Pi base-16 normality remains OPEN.

No main, earlier donors, Claude consolidation, canonical
registry, merge or release changes. No physical energy model.

## 0. Passport, hole contract, and rival tests

Pinned source ancestry:
- [LM-01–07, #982](../../2026-12-21/principia_liminium/LIMINA.md):
  literal four-pole R, relative periods and marked zero, primitive
  endpoint unit, linear/quadratic endpoint fold; real 2-integral
  upper-endpoint parity obstruction and finite-jet adversaries.
- [FC-01–07, #983](../../2026-12-21/principia_frontis/FRONTIS.md):
  exact zero-origin binary/odd carry, actual chronological parity
  chart, fresh birth-wave compensation, joint residual.
- [HP-01–05, #985](../principia_horologii_polorum/HOROLOGIA.md):
  two-level pole clock and complete exact-depth affine recurrence.
- [DP-03–06, #986](../principia_duplicis_carrier/DUPLICIS.md):
  conditional Haar fibres; transverse symmetry not a kernel motion.
- [CL-01–07, #987](../principia_campi_latentis/CAMPUS.md):
  conditional Green field, exact hierarchy, deck susceptibility,
  integer impulse and the unforced-invariance gate.

Target: source-native, co-negligible even->odd chronology with
phase seam x_m−x_n->1/16 on the authentic fixed endpoint. The
source-native normality implication is already proved FC-05/HP-04.
A sufficient phase-seam theorem for the existing cofinal chart
family is small joint unknown residual; merely reformulating it
as stationarity of a virtual kick cannot count as closing it.

New edge paid: literal endpoint geometry -> paired holomorphic
logarithms -> exact historical susceptibility -> Gaussian CRT
virtual realization and explicit additional primary debt. A
separate actual chronological obstruction (SS-05) now excludes
individual exact-depth rail preservation, including at a fixed
finite p² level. This is a genuine new proof step about the
realization class, not a convergence proof for the π orbit.

Rival A: i^(-i) is a branch-free identity equating the norm of
an arbitrary phase space with a causal history. Refuted as stated:
branch choice and the marked path matter. SS-01 gives the exact
BBP path identity and two arm distinction.

Rival B: a real 2-integral endpoint can produce the full binary
deck on every even tick. Refuted LM-02c. Rival C: a Gaussian
extension and fixed diagonal orientation can realize it on
a virtual moved endpoint. SS-03/04 prove and test it.

Rival D: the remaining carry can be discarded because the new
endpoint is infinitesimally close in the real topology, or because
all existing prime histories agree. Refuted by exact new conductor
valuation and SS-05 native census. Rival E: an authentic parity
transport can preserve every fixed exact-depth shell separately.
Refuted by full-period exact arithmetic at p=17,s=2 (no π digits).

Acceptance: keep zero seed, literal four source lanes, all old
odd-primary phases and the explicitly induced new charge, preserve
complex branch and orientation, no arbitrary time-reconstruction
function, distinguish moved analytic paths and original chronology.
Probe failures: real-only projection cannot flip even parity;
earlier binary history is not preserved by the Gaussian mutation;
dropping new-prime component destroys exact denominator receipt;
lower-clock census sees no SS-05 disparity, higher clock does.

## SS-01. The literal BBP kernel is a coupled complex logarithm [PROVED]

Use b=16, P(x)=4−2x³−x⁴−x⁵,
D(x)=(2−x²)((x−1)²+1), R(x)=P(x)/(16−x^8)=(1−x)/D(x).
Write A(z)=integral_0^z R(t)dt, with analytic continuation
in a simply connected complex neighborhood of the marked
segment [0,1] avoiding the four poles and respecting zero
primitive at 0. T_n(z)=integral_0^z t^(8n)R(t)dt. Exact:

    U_n(z)=16^n A(z)−T_n(z)
          = sum_(j=1)^n 16^(n−j) r_z(j),
    r_z(j)=integral_0^z t^(8(j−1))P(t)dt.

U_n(z) is the SAME rational polynomial as in LM-02b,
with U_0=0; no added forcing coefficient. Denote original
U_n=U_n(1), r(j)=r_1(j), alpha=A(1). There is no issue of
path choice for these polynomials.

The literal rational partial fractions are

    R(x)=x/[4(x²−2)] − (x−2)/[4((x−1)²+1)].

Define a conjugate-oriented pair, with holomorphic square
root chosen positive along the real segment,

    w_±(z)=(1±i(z−1))/sqrt(2−z²),
    Phi_±(z)=(-1∓i) Log(w_±(z)/w_±(0)).

Use the analytic logarithms continued from value 0 at z=0.
For x real, w_−(x)=conj(w_+(x)), and Phi_−=conj(Phi_+).
Writing w_+(x)=rho(x) exp(i theta(x)) on the marked path,

    Re Phi_+(x)=−log(rho(x)/rho(0)) + theta(x)−theta(0),
    4R(x)=−d log rho/dx + d theta/dx.

The last equation follows from the displayed partial
fractions, since rho²=((x−1)²+1)/(2−x²) and
theta=arctan(x−1). Both sides analytic, hence the real-axis
identity upgrades by identity theorem to the paired
holomorphic identity on the chosen neighborhood:

    4A(z) = (Phi_+(z)+Phi_−(z))/2.                   (1)

The two endpoint radii are exactly equal to 1:
w_+(0)=(1−i)/sqrt(2) and w_+(1)=1. Their angles
are −pi/4 and 0. Therefore 4alpha=pi/4, alpha=pi/16.
The principal marked log of i is i*pi/2, so

    i^(-i)=exp(pi/2)=exp(8alpha).                     (2)

Other log branches give exp(pi/2+2pi k), k integer;
the marked BBP contour fixes k=0 in (2).
Equation (2) is not a new transcendence theorem.
It connects the user's stated identity directly to the
authentic source normalization.

The two marked complex histories are

    H_(±,n)(z)=exp(16^n Phi_±(z)−4U_n(z)).

Then (1) gives the exact product

    H_(+,n)(z) H_(−,n)(z)=exp(8T_n(z)).               (3)

On the actual real segment H_−=conj H_+, so the
paired product IS the squared norm of the marked
amplitude. At the original endpoint,

    |H_(+,n)(1)|²=exp(8T_n)
      = (i^(-i))^(16^n) exp(−8U_n).                 (4)

The entire rational causal history appears in the
logarithmic norm compensation; the analytic residue
is the remaining T_n. For n>=1 the imaginary phase
at 1 is −16^n*pi/4, an integer multiple of 2*pi,
so the marked positive arm there is actually positive
real. At n=0 its phase is −pi/4. The normalization
does not freely add a compensating phase.

This is the precise version of the user's history/norm
intuition for the marked endpoint. It is not an identity
for an arbitrary phase-space integral, and does not
make normality follow from a complex power of i.

### Virtual susceptibility of the pair

At z=1 the logarithmic derivatives satisfy

    w_+'(1)/w_+(1)=1+i,
    w_−'(1)/w_−(1)=1−i,
    Phi_+'(1)=−2i, Phi_−'(1)=+2i.

Since U_n'(1)=0, the two log amplitudes have first
derivatives −2i*16^n, +2i*16^n. Their individual
imaginary-direction derivatives of log norm are
+2*16^n, −2*16^n, while the first-order response of
the paired product cancels EXACTLY. Beyond the real
axis H_−(z) is not generally the conjugate of H_+(z);
the correct holomorphic continuation is their product,
not the norm of one arm. The complex field therefore
has an oriented susceptibility invisible in the paired
real path. Do not replace the pair by one arm and
apply its linear response to U_n.

At a displacement z_n=1+i eta 4^(−n)+o(4^(−n)) for
fixed real eta, Taylor expansion gives

    4^(−n) log |H_(±,n)(z_n)/H_(±,n)(1)| -> ±2 eta.

Indeed Phi_±' give the leading terms of order 4^n,
quadratic terms O(1), and U_n changes by O(1) (SS-02).
But log |H_+ H_-| changes by 8 Re(T_n(z_n)−T_n(1))
which is O(|z_n−1|²): R vanishes simply at 1 and
|z^(8n)| bounded on the short segment as n|z−1|->0.
Thus the two large reciprocal responses cancel while
the analytic tail remains controlled. This is an
exact paired virtual field construction, not measured
physical energy; logarithmic norm is not the CL Green norm.

## SS-02. Complete causal response profile of the complex endpoint [PROVED]

Select the fixed Gaussian diagonal readout
L(a+ib)=a−b=Re((1+i)(a+ib)). It restricts to identity
on the authentic real source. The orientation is a
declared choice of extension, compatible with the paired
Gaussian directions of SS-01; it is not uniquely forced
by the real source. It will be needed for SS-03.

The literal lane polynomial r_z(j) has

    r_z'(j)|_(z=1)=P(1)=0,
    r_z''(j)|_(z=1)=P'(1)=−15

for every j>=1; the monomial clock factor contributes
zero to the latter since P(1)=0. On a small complex
segment from 1 to 1+delta, expansion of (1+u)^(8(j−1))
and P(1+u)=−15u+O(u²) yields
r_(1+delta)(j)−r_1(j)=−(15/2)delta²+
O((j+1)|delta|³ exp(C j |delta|)).
The constant can be chosen uniform in j on the small
segment, by binomial expansion or integration of the
product derivative. No asymptotic information on π used.

Let z_n=1+i eta 4^(−n)+o(4^(−n)) and define the
actual change in the contribution of EACH HISTORY TICK,

    A_(n,j)=16^(n−j) L(r_(z_n)(j)−r(j)),
    1<=j<=n, and A_(n,j)=0 for j>n.

For all j<=n the quadratic expansion is uniform because
n|delta_n|->0. Hence in ell¹ over j>=1,

    A_(n,j) -> (15/2) eta² 16^(−j).                  (5)

Proof: the coefficients 16^n L(r_(z_n)(j)−r(j))
tend uniformly to (15/2)eta² over j<=n. Multiply
by the summable geometric weights 16^(−j); the omitted
tail j>n tends to zero. This retains the whole history,
not just a fixed initial subinterval or a first derivative.

Summing gives

    L(U_n(z_n))−U_n -> eta²/2.                       (6)

For eta=sqrt(2) the transverse positive unit is realized
with the exact normalized history profile

    A_j=15/16^j,  sum A_j=1,
    sum_(j>J) A_j=16^(−J).

The response is not an instantaneous external mutation
at tick n: most of its weighted action is supplied by
tiny variations of early historical forces. The geometric
history *amplitude* fraction 15/16 differs from the CL-02
Green-energy fraction 255/256. No identification of these
distinct metrics.

For the SAME endpoint z_n evaluated at time n+ell with
fixed integer lag ell (and n+ell>=0), the corresponding
expansion shows L(U_(n+ell)(z_n))−U_(n+ell) ->16^ell
when eta=sqrt(2). On x=U/16 mod1 this becomes a positive
deck kick at ell=0, asymptotically invisible when ell>=1;
earlier ell<0 have nonzero dyadic precursors. This is an
analytic fixed-path response at a moved endpoint, not
a chronological permutation realizing the native impulse.
It retains source history from zero; it does NOT fix the
individual prior forces or prior binary labels.

## SS-03. Gaussian orientation breaks the real-only parity obstruction [PROVED]

Write a literal lane as (a,k,b0)=(4,8,7),
(−1/2,2,1),(−1,8,3),(−1/2,4,1). Then
d_j=k j−b0 is odd, and the polynomial lane contribution
is a z^((8/k)d_j)/d_j. The four exponents are
8j−7, 8j−4, 8j−3, 8j−2.
All Gaussian endpoint parameters below belong to
Z_(2)[i] (real and imaginary rational components with
odd denominator). Their forcing is Gaussian 2-integral:
the two half-coefficient powers have sum zero mod 2
since z² in Z_(2)[i]/2 is 0 or 1, the exponents are
positive even powers >=4. Thus evaluating r_z(j)
mod 16 only needs z mod 32. Consequently
L(U_n(z)) mod16=L(r_z(n)) mod16.

At z=i, write r_i(n)=B_n+i A_n with

    A_n=4/(8n−7)−1/(8n−3),
    B_n=−n/((2n−1)(4n−1)).

For all **even** n, A_n=-1 mod16, while
B_n+n=2n²(4n−3)/((2n−1)(4n−1)) is 0 mod16 if
n=0 mod4 and 8 mod16 if n=2 mod4. For n even
z_n(native binary)=−n mod16. Therefore L(r_i(n))
=z_n(native)+1+8*1_(n=2 mod4) mod16.

At z=5i the imaginary coefficient changes by
(5−1)A_n modulo16 (odd exponents 1 mod4).
The powers 5^(8n−4),5^(8n−2) modulo32 are 17,9,
respectively, so the real change from r_i(n) modulo16
is −8/(2n−1)+4/(4n−1)=4 mod16. The change in
the negative imaginary part is also 4 mod16.
Thus L(r_(5i)(n))−L(r_i(n))=8 mod16.

Choose a_n=1 for n=0 mod4 and 5 for n=2 mod4.
For ANY Gaussian 2-integral endpoint Z such that

    Z ≡ i a_n mod32,

we have, for every positive even n,

    L(U_n(Z)) mod16 = z_n(native)+1 mod16.             (7)

This fills the real-only parity hole of LM-02c in
a declared enlarged space. It does not prove that a
Gaussian deformation is an admissible unforced actual
BBP state. For instance the Re-only readout fails at n=2.
Neither orientation nor complex endpoints may be inserted
without this explicit extension contract.

## SS-04. Source-exact old histories, full virtual deck, and new-prime debit [PROVED]

For every n>=2 even, let D_n be the odd lcm of ALL
literal d=k j−b0 over j<=n and four lanes; this includes
all native prime powers, even ones that later cancel.
Let p_n be any prime >8n, hence absent from D_n.
Choose denominator Q_n=p_n^s with s sufficiently large.
Construct a Gaussian rational endpoint

    Z_n=(A+iB)/Q_n

with the simultaneous CRT conditions

    A ≡ Q_n mod D_n,       B ≡ 0 mod D_n,
    A ≡ 0 mod32,          B ≡ a_n Q_n mod32.

Since Q_n is coprime to 32D_n, this gives
Z_n≡1 mod D_n in every existing odd local ring,
and Z_n≡i a_n mod32. The integer numerators range over
fixed cosets of spacing M=32D_n. By taking s large,
choose A/Q_n and B/Q_n within o(4^(-n)) of 1
and sqrt(2) 4^(-n), respectively. For reproducibility
probe.py chooses eta_n=floor(sqrt(2)*4^n)/4^n,
and Q_n>n²(d+2) M 4^n where d=8n−2.
It adds up to d steps of size M to A; thus the
entire endpoint accuracy is o(4^(-n)).

Why add those steps? D_n is the authentic old conductor,
while the enlarged arithmetic can introduce exactly one
new conductor, whose **full valuation** must be resolved.
The polynomial U_n(Z) has degree d=8n−2 and leading
coefficient −1/(8n−2), since the last lane at tick n
has the largest exponent. All coefficients p_n-integral
since p_n>8n. The reduction of
L((A+iB)^d) is a polynomial in A over F_(p_n)
of degree d with unit leading coefficient 1 (L(1)=1).
For fixed B, among d+1 choices A=A0+kM, 0<=k<=d,
at least one is nonzero mod p_n, because the choices
are distinct mod p_n and d<p_n. Choose the first.
This root count is valid even if i is not in F_(p_n):
it is a polynomial with Gaussian integer components
followed by the rational linear functional L, yielding
an ordinary polynomial over F_(p_n). It is not an
identification of Gaussian reduction with F_(p_n).

Define B_n^virt=L(U_n(Z_n)); keep original U_n at 1.
For every old prime p|D_n and every literal lane at every
tick j<=n, the difference of its projected coefficient
is p-integral: Z_n^e−1 divisible by D_n in the p-local
Gaussian ring, and the entire odd denominator of that
lane divides D_n. Division by 16 remains a unit at p.
Thus ALL old p-primary forcing phases (each lane and
exact depth separately) and the zero-origin recurrent
odd histories through n are unchanged. Every original
scaled-pulse state at an old prime is literally the same.
No p-by-p limit required here, no omitted prior depth.

At 2 use SS-03, so B_n^virt−U_n ≡1 mod16.
The real susceptibility SS-02 gives B_n^virt−U_n ->1.
Combining the rational denominator audit, define

    E_n=(B_n^virt−U_n−1)/16.

All old odd-prime components of E_n vanish, and it
is 2-integral by the binary increment. The sole
possible new denominator prime is p_n, and its valuation
is EXACTLY

    v_(p_n)(E_n)=−s(8n−2).                            (8)

Proof: multiply B_n^virt by p_n^(sd); the leading
coefficient times L((A+iB)^d) is a unit mod p_n by
construction, whereas all lower powers have positive
valuation. U_n and 1 are p_n-integral and 16 is a unit.
Thus denominator is precisely p_n^(sd) after reduction;
no cancellation of the leading conductor is possible.
In particular E_n≠0 for each such moved endpoint, but
E_n->0 in the ordinary real topology.

Let x_n=U_n/16 mod1, x'_n=B_n^virt/16 mod1.
We have the **complete virtual seam**:

    x'_n=x_n+1/16+E_n mod1,
    z'_n=z_n+1 mod16,
    c'_n−c_n=E_n mod1.

This is a positive transverse analytic response with
exact native binary target at every even n, preserving
the ENTIRE native odd source history, and an explicit
unpaid external charge. The tiny real remainder has
an arbitrarily deep arithmetic denominator. All local
carry is retained; it is not an error term thrown away.

### Exact corrected virtual deck and its information ledger

Primary decomposition of Q/Z is direct. From the moved
phase x'_n alone and its declared new prime p_n, compute
its p_n-primary component (CRT on its rational numerator
and denominator). Because original x_n has no p_n
component and 1/16 has none, this readout is E_n mod1.
Consequently the split

    x'_n -> (x'_n−pi_(p_n)(x'_n), pi_(p_n)(x'_n))
         = (x_n+1/16, E_n)                           (9)

is an EXACT corrected virtual deck and retained extra
rail. Addition recovers the entire moved phase.
It does not use a real phase matching lookup. Keeping
the pair rather than forgetting the second coordinate
records every added bit of rational primary charge.
It remains only a virtual projection of a moved
analytic path, not an executed unforced source step.

Conversely, if a proposed rational endpoint deformation
had all old prime components unchanged, binary increment
1, and NO new odd conductor, its deviation from U_n
would be an integer congruent to 1 mod16. If it tends
to 1 in real norm, it must equal 1 exactly eventually.
This is an exact no-free-conductor test, not proof
that such a rational endpoint exists or is impossible.
The explicit construction above pays with a new rail.
It also does not preserve the earlier binary history:
the same moved endpoint Z_n changes the lower-tick
binary addresses, even though all their old odd lanes
stay exact. The probe exhibits this directly at n=6.

## SS-05. Native parity susceptibility: an individual recurrent shell MUST move [PROVED finite-period certificate]

This is a different, authentic unforced result.
Let X(n)=X_(17,2)(n) in Z/289, HP-02's exact-depth
history-labelled shell, with X(0)=0. Input F(n) is
the sum of exact 17² pulses from the four original
odd lanes, each pulse obtained by reducing
289*a/(16 d_j) modulo 289 when v_17(d_j)=2,
zero otherwise. It is the literal r(j) decomposed by
exact depth, NOT an arbitrary new source.

Then

    X(n+1)=16 X(n)+F(n+1) mod289.

F has period Q=289²=83521 (the source denominators
are linear in n, so a shift by Q preserves both depth
and reciprocal unit at exact depth 2). Since
16^Q=-1 mod289, the Q-tick affine monodromy
x->−x+C has square identity. From any seed, the full
clock returns by 2Q=167042. The actual zero-seed
C_0=68; so this two-turn return is not a Q return.
The latter C and the finite counts below are certified
by direct exact integer/Fraction iteration of the stated
full period. This can be independently reproduced
without using HP's table lookup. The prior HP table
gives the identical counts.

For that complete period count even ticks and odd ticks
separately. Both have Q=83521 labels. For each state
a mod289 write A(a)=even count, B(a)=odd count.
The exact signed histogram G=A−B has only twenty
nonzero entries:

    +17 at {8,25,43,60,77,92,168,172,248,280}
    −17 at {27,59,76,87,93,111,128,145,151,160}.

In particular label 280 occurs 356 times on even ticks
and 339 times on odd ticks. Full L1 discrepancy=340.
By the exact periodicity this is not a finite sampling
trend: it gives the actual limiting finite-shell
conditional marginals.

For ANY partial injective map matching actual even
chronology to actual odd chronology while preserving
X exactly, at most sum_a min(A(a),B(a))=83351 pairs
can be covered per asymptotic 83521 labels. For [0,N),
complete-period counts differ from those limiting
proportions by a bounded boundary contribution,
regardless of the lag of the pairing. Thus no
co-negligible even/odd chronological correspondence
can preserve this fixed shell on all but o(N) labels;
the unmatched fraction of even sources is at least
170/83521. This proves an actual source obstruction
to preserving all individual exact-depth clocks,
not merely a fake endpoint law or a failure of a
particular matching algorithm.

This is compatible with HP-04: a legal real deck need
only preserve the *sum* of all coherent primary carries,
not each history-labelled rail. SS-04's virtual Gaussian
lift preserves this shell, so SS-05 shows why that
stronger virtual preservation CANNOT simply be
implemented as native chronology. Realization must
exchange information across the remaining rails.

### The obstruction lives exclusively in the higher 17-adic resolution

Every residue class mod17 has **exactly zero net signed
histogram**: sum_{a=r mod17} G(a)=0. This is also a
finite exact certificate, not claiming a statistical
law. Thus reducing the shell from mod289 to mod17
makes its even/odd distributions identical. The
chronological discrepancy is completely invisible
to this lower clock.

For character frequency h mod289, let
S(h)=sum_a G(a) exp(2pi i h a/289). Then
S(h)=0 for h divisible by 17 (coarse clock).
For every h coprime to 289, S(h)≠0. Proof:
the polynomial G(X) has degree <289. If a primitive
289th root annihilated it, it would be divisible by
Phi_289(X)=1+X^17+...+X^272. This polynomial is
irreducible over Q by applying Eisenstein at 17 to
Phi_289(X+1) (all nonleading coefficients divisible
by 17, constant 17, not 17²). The quotient degree
would be <=16, so the coefficients of G would be
constant on each residue class mod17 across all 17
lifts. But the displayed histogram has nonconstant
fibres (e.g. residue 8). Hence every primitive
higher character detects the discrepancy.

Equivalently G(X) divisible by X^17−1, since the
residue sums vanish. It is an exact intra-fibre
signed carry at the 17² layer. The user-requested
"unknown unknown" phenomenon is therefore exhibited
on an actual fixed source primitive spectral shell:
coarse observations agree perfectly, but the higher
arithmetic phase forces real chronological exchange.
The compensated coherent sum may still converge;
this is not a lower bound on the full real deck
error, since other rails can cancel it.

### SS-05b. Optimal intra-fibre current, compensated by an actual birth [PROVED finite/cofinal selected seam]

We can do more than exhibit the defect. On the actual
period P=167042, bucket the even and odd tick residues by
X_(17,2). Pair as many equal labels as possible in
each bucket, in increasing chronological residue order.
There are exactly 83351 such pairs. Within each coarse
residue class mod17, the remaining even and odd totals
agree by SS-05. Pair them in increasing order. This
consumes every residue, gives exactly 170 unavoidable
nontrivial intra-fibre transfers, and maximizes the
number of exact-depth equalities among ALL parity
bijections. This is an actual signed current, with both
labels still retained, not a quotient in which their
difference is set to zero.

Lift this matching to M0=lcm(16,P)=1336336. For each
even a mod16, and each pair (r,s) modP, choose the
unique residues t,t' modM0 satisfying

    t=r modP, t=a mod16,
    t'=s modP, t'=a+1 mod16.

Existence and uniqueness follow from gcd(P,16)=2.
The source binary address z_n=(2(n mod2)−n) mod16
by FC-02, so z_(t')−z_t=1 mod16. This is a
bijection on the actual even/odd clock,
with the desired binary deck and the same optimal
17² current independently on each binary cohort.
For a larger finite recurrent bank S containing
(17,2), use a period M divisible by M0 and its
observer periods, and extend the residue map by
copies on each M0 block. No other shell is required
to equal its old value: retain each old and new
label, and write delta=O_S(t')−O_S(t) mod1.

Now take a fresh even ternary depth q=3^(2h) outside
S, with the marked unit birth W_q of FC-04b/HP-03.
Let K be a multiple of M beyond its birth. The two
actual cohorts K+t+Mi and K+t'+Mi, 0<=i<L, where

    g=gcd(q,16^M−1), L=q/g,

each have distinct W_q values in a coset of the
same subgroup of mesh g/q, by the unit-generator
lemma HP-03. This depends only on the common stride
M, not on t'−t being an adjacent step. Their
difference coset therefore contains an element
d at circular distance at most g/(2q) from −delta.
Translation of the W_q labels by d matches the
cohorts bijectively. Every matched actual edge
retains its old and new labels, realizes exactly the
prescribed 17² current and binary increment, and obeys

    (O_S(m)+W_q(m))−(O_S(n)+W_q(n))=epsilon mod1,
    ||epsilon||_T <= g/(2q).

Tiling every full window of length ML gives the
counting-preserving finite chart. On later windows
the birth cosets are unchanged (their period under
stride M divides L), and the old labels are periodic.
For a cofinal sequence of S and fresh depths, choose
q so g/q tends to zero; v_3(16^M−1) is fixed at each
stage. The same HP-04 threshold construction gives
co-negligible discarded boundaries and a cofinal
selected seam. The positive fraction 170/83521
of forced old-shell transfers persists throughout.
With the complete complement

    R_S,q(n)=c_n−O_S(n)−W_q(n) mod1,

we retain the exact identity

    c_m−c_n=epsilon+R_S,q(m)−R_S,q(n) mod1.

Neither the complement nor the exact-depth
difference has been discarded. This proves actual
native transverse motion on the finite selected
phase, with an explicit cofinal lift, not on the
full real phase unless the complement seam vanishes
in density. It is a refinement of HP-04 with a
prescribed nonzero optimal recurrent current,
instead of forcing adjacent residues in every bank.

Probe: independent exact rational birth labels at
q=81, two representative residue pairs (one exact
match and one forced transfer), all eight binary
interfaces, 27 edges per interface and pair:
432 actual edges, maximum observed selected defect
1/459, below the proved generic mesh-half 1/54.
The base optimal matching itself is checked on all
83521 pairs. The 432 samples do not test the full
real remainder or cofinal convergence.

## SS-06. Native realization frontier, not surrogate normality

We now have a precise comparison diagram:

    literal BBP R -> paired complex logarithmic holonomy
                  -> Gaussian virtual endpoint
                  -> (exact projected deck, explicit new prime).
    actual BBP chronology -> fixed recurrent parity census
                  -> forced hidden higher-shell transport.

They agree on the desired transverse displacement and
specify the primary bills. They are not identical
morphisms: the virtual construction changes analytic
endpoint, earlier binary labels, and adds a conductor
outside the old native history; native chronology
must change at least one fixed old shell across
positive-density pairs.

The next proof target is not "find a chronology retaining
every old local phase." SS-05 decisively excludes it.
Instead construct the actual pairings of HP-04 such that

    sum_(all shells) (X_(p,s)(m)−X_(p,s)(n))/p^s ->0
    mod1 in density, with z_m−z_n=1 mod16,

with the entire history-labelled vector retained and
the p=17,s=2 disparity SEWN into the complementary
rail, not hidden by reducing or averaging it away.
Equivalently, the virtual deck after carrying its
charge must be matched by the native *joint signed*
response, with asymptotic counting preservation.
The weakest sufficient condition is still the full
real phase seam, not individual p matching and not
a requirement of exact rational equality.

A constructive next instrument: extend SS-05b and compare the full
higher-shell transition current of actual FC-04
chronological pairs to the virtual conserved
projection (9). The fixed exact parity discrepancy
above is a nontrivial calibration every proposed
realization must pass. For each fixed shell track
both old and new labels and preserve the sum of all
signed changes. The new prime in (8) may not be
declared a freely available native birth wave:
it was induced by a moved endpoint, and an actual
birth has an entire surrounding recurrence history.
It must be coupled, not just identified by its label.

No proof of native same-unforced-law stationarity or
normality follows. A complex norm identity, local
conductor preservation, large reciprocal susceptibilities,
and even an exact projected deck on a virtual path
cannot imply that the source realizes it chronologically.

## 7. Computation and claim ledger

Run from repository root:

    python research/2026-12-22/principia_susceptibilitatis/probe.py
    python -m unittest discover -s tests -p 'test_principia_susceptibilitatis.py'

Actual exact finite checks: source polynomial vs independent
Horner evaluation; Gaussian 2-adic direct modular oracle;
old per-lane primary audit, CRT and exact new denominator;
signed ell¹ history profile; no exact future coalescence
for moved source; fixed finite recurrent parity census; full optimal base matching and
432 exact sampled compensated-current edges.
RESULTS.json records exact conductor depths, old-lane checks,
binary labels, hashes of exact E_n and displayed approximations
of the real response and ell¹ profile (not certificates of
a limiting theorem). All asymptotic statements are proved
above, not inferred from these small n. The p17,s2 count is
the finite complete-period determination of an exact
periodic observer, supported by its proved period, not
an extrapolation from π digits.

| Claim | Status | Domain / receipt |
|---|---|---|
| SS-01 paired logarithmic holonomy, marked i^(-i) relation | DISCLOSED | Authentic R; branch fixed; exact analytic identities |
| SS-01 pair reciprocity / separate-arm normal response | DISCLOSED | Complex local extension, no physical norm identification |
| SS-02 full historical ell¹ susceptibility | DISCLOSED | Actual polynomials on moved endpoints; all old time contributions |
| SS-03 Gaussian virtual binary deck on every even tick | DISCLOSED | Fixed chosen diagonal orientation; 2-integral endpoint CRT |
| SS-04 all old odd lanes preserved; exact new conductor and projected deck | DISCLOSED | Explicit one-new-prime Gaussian mutation, original zero seed |
| SS-05 exact parity population disparity; coarse projection hides it | DISCLOSED | Authentic p=17,s=2 entire proved period; exact finite census |
| Native parity lift preserving all individual fixed recurrent shells | REFUTED | SS-05 unmatched mass fraction |
| SS-05b actual optimal intra-fibre current, compensated selected phase | DISCLOSED | Exact parity bijection, CRT, native birth mesh, cofinal selected seam; full complement open |
| Literal equality of marked norm with arbitrary continuum phase space | NOT ESTABLISHED | Only explicit marked path norm identity proved |
| Gaussian virtual deck is an executed source chronology | NOT ESTABLISHED | Changed endpoint, earlier binary history, new conductor |
| Joint chronological residual vanishes / π normality | OPEN | Full signed exchange still unpaid |

No claim that imaginary coordinates are a physical time or
energy axis. The orientation L is a mathematical extension
chosen to test the author's virtual field idea; it is not
deduced as a unique physical observer.
