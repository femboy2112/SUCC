# Principia Cohaerentiae Analyticae — native coherent counter-balance
Round VIII, 2026-12-20; exact parent e56cd55ddb76929fe3fe5c6676d4a431a90d9a85.

## Hole contract
Target: for every fixed integer h!=0, every time-first temporal
spectral cluster mu_z of the literal U_n has mu_z({0})=0.
Current state OPEN. PB and AB transport the primitive atom into a
dense signed binary shell without erasing it. The proposed new
dependency cut is a source-time estimate for whole clock readout
subspaces (not a fixed finite list of Fourier probes), and a
quantitative characterization of what dense shell energy can survive.
The latter is a structural theorem, not a cancellation estimate.
The former can actually be proved in an expanding but bounded
congruence aperture. The weakest sufficient missing edge remains
an upper bound on the dense coherent invariant row AB10, in the
time-first order. No assumption of independent prime registers,
normality, or Haar law of the real place is permitted.
Falsify any shortcut by the curved-mask constant analytic payload,
a hostile joint stationary law, a short/aliased progression, or
the changed-seed source-slip control. Fresh finite probes include
unequal progression occupancy, growing exact historical prime
packets, exact signed phase increments, and cutoff mutations.

## CA-01. Full spectral-type conservation (PROVED)

Use the literal U_n, all its signed CRT components, Q_a=16^a,
q_a=Q_a/gcd(Q_a,|h|), and the native analytic alignment
K^a w_a=C_a z from AB1 in any one PB-02 joint time-first
cluster. Write e(t)=exp(2pi i t). Here K is the unitary
temporal shift, z=e(hU) in the stationary model; the binary
coordinate contains the time odometer. C_a is the exact
unit-modulus periodic binary phase
e(-h F_2(t+a)/Q_a), interpreted by residue. Its Fourier
expansion is a finite combination of chi_k=e(k t/q_a).

Let E(S) denote the spectral projection of K on a Borel
set S in R/Z. Multiplication by chi_k is unitary and
intertwines K with e(k/q_a)K. Thus

    E(S) M_(chi_k) = M_(chi_k) E(S-k/q_a).          (CA1)

Let D be the subgroup of dyadic rationals modulo 1.
If S is D-translation-invariant, then E(S) commutes
with each M_(chi_k) and hence with M_(C_a).
Since C_a has modulus 1 and K^a does not change spectral
measures,

    mu_(w_a)(S)=mu_z(S)                            (CA2)

for every D-saturated Borel set S. In particular each
countable eigenfrequency orbit lambda+D retains its
entire mass, and the union of ALL dyadic spectral atoms
does too. This permits unresolved rational aliases;
it is NOT equality of measures at individual frequencies.

Much more: write the Lebesgue decomposition of the
spectral measure into pure point, absolutely continuous,
and singular continuous parts. All three total masses
are invariant under every native inverse depth. To see
this, the pure-point Hilbert subspace is closed (the
closed span of eigenspaces); each rational shift maps it
onto itself and hence maps its orthogonal complement
onto itself. For the absolutely continuous subspace,
if mu_f is absolutely continuous then E(A)f=0 for
every Haar-null A; this remains true after any chi_k
translation, finite sum, or norm limit. M_C and its
inverse M_conj(C), both finite combinations of
characters, preserve this closed subspace in both
directions. Its orthogonal complement is the singular
subspace: by Lebesgue decomposition of mu_f one can
separate f by its own singular support using E.
The singular-continuous subspace is the intersection
of singular and non-atomic subspaces and is preserved.
Thus their orthogonal projectors commute with M_C.
For each type T,

    ||P_T w_a||²=||P_T z||².                       (CA3)

This argument requires no simple spectrum or ergodicity.
It applies to each common stationary cluster; it does
not assert all clusters have the same spectral type.

For example if the original mu has singular mass s,
the root measure has total-variation distance at least
s from Haar (sup over Borel sets convention), for every
a, by taking its singular support. AB14's proved weak
Haar limit can coexist with this constant lower bound.
For a formal z=1 on the actual curved odometer, every
root measure is pure point, at total variation distance
one from Haar. This kills the proposed inference from
all fixed lag moments or from weak root spectral
flattening, even if all such moments are controlled.

## CA-02. Linear spectral support necessity against arbitrary
adaptive line sets (PROVED)

The AB8–9 sparse Bessel budget across depths used only
O(sqrt(q_a)) selected lines to get a summable bound.
Here we prove a different, clusterwise, sharp-scale
statement for the ACTUAL observed line energies, not
only the separated contribution of g_0 in AB11.

Write z=z_pp+z_c, the pure-point and continuous components
in this same cluster. For any finite set F of frequencies,
put z_F=E(F)z, M=|F|, and eta=||z_pp-z_F||². Choose F
inside the countable atoms; eta may be made arbitrarily
small for the FIXED cluster. A continuous component has
no output atoms after any finite periodic multiplier
by CA1. Expand C_a=sum beta_k chi_k. An output eigenspace
at lambda receives at most M terms from z_F, each
weighted by a beta coefficient of modulus <=4/sqrt(q_a)
from AB6. Cauchy-Schwarz and orthogonality of input
eigenspaces give

    ||E({lambda}) M_C z_F||²
        <= (16 M/q_a) ||z_F||².

For ANY finite frequency set A and all sufficiently
large depths q_a>=32, the triangle inequality gives

    sqrt(mu_(w_a)(A))
      <= 4 sqrt(M |A|/q_a) ||z_F|| + sqrt(eta).      (CA4)

Here A may be chosen AFTER reading the entire actual
root spectrum, and may include non-dyadic frequencies.
No simple-eigenvalue or diagonal approximation is used.
For any sequence A_a with |A_a|/q_a->0, first choose F
with eta small, then a large. Consequently

    mu_(w_a)(A_a) -> 0                            (CA5)

in each common cluster. The rate need not be uniform
over DIFFERENT clusters. This extends the depthwise
sparsity threshold from square-root scale to every
sublinear set (but does NOT extend AB9's summability).

More quantitatively, for any delta>0 choose F such
that eta<=delta/4. If a finite A captures at least delta
mass, then CA4 forces

    |A| >= delta q_a/(64 M ||z_F||²).

If z_F=0 no such A exists. Thus a positive pure-point
mass requires line count linear in q_a at sufficiently
large depth. This holds for the OBSERVED coherent root
spectrum including interfering input aliases, unlike
the isolated-contribution statement AB11.

For primitive shell E_(q_a) in PB6 the full mass tends
to mu_z(D). If this is positive, any set carrying a
fixed positive amount of that mass contains Theta(q_a)
lines: lower bound above, upper bound q_a/2 for the
primitive grid. It is a genuinely dense obstruction.
The scale is sharp in the actual curved-mask stationary
control z=1: AB6 gives paired masses 16/q_a, with all
mass on q_a/16 allowed pairs, so O(q_a) lines suffice.
No sublinear diagnostic, even with adaptive spectral
selection, can certify original zero-atom exclusion
from root atomic decay alone.

## CA-03. Full clock-conditioned native forecast Gram (PROVED)

We now prove an upper bound in actual chronological time,
orthogonal to the preceding stationary conservation.

Use the selected p=2 source of ES (the same proof for
p=1 contrast uses its own analytic tail, not its binary
isometry). Fix h!=0 and 0<eps<1/2. On I=[N,2N),
let A_N={a>=1 : N^eps <= 16^a/N^p <= N^(1-eps)},
B=max A_N, and V_a(n)=e(h16^a X_(n+B-a)) for a in
A_N union {0}. These are the ACTUAL signed forecasts.
For a>b, V_a conj(V_b)=e(-h L_ab(n)) with

    L_ab(n)=16^a s_(n+B-a)-16^b s_(n+B-b).

By ES-04's positive moment integral, L_ab(n)-L_ab(n+1)
is positive, decreasing, and comparable (uniformly)
to lambda_a/N, lambda_a=16^a/N^p. For M positive
integer, increments along every arithmetic progression
of step M in I are sums of M consecutive increments,
hence are decreasing and comparable to M lambda_a/N
as long as M<=N. Take M<=N^(eps/2). All steps including
one extra endpoint are <1/2 for sufficiently large N
(depending on h,p,eps); the lower bound retains factor
M. The exact ES-02 summation-by-parts proof then gives
for every residue r mod M and consecutive subwindow
J subset I of m samples,

    |sum_(n in J, n=r mod M) V_a(n) conj(V_b(n))|
      <= min(m_r, C N/(M lambda_a)),               (CA6)

where m_r is the number of samples in that residue.
This is a selected signed chronological sum on an
arithmetic progression, not a unit-group/Galois
average. The empty cell has zero contribution.

Let C_(M,J) be the finite Hilbert subspace of functions
on J depending ONLY on n mod M, with the actual counting
weights m_r/m. Let P_C be conditional expectation
(empirical orthogonal projection), and P_a=M_(V_a)
P_C M_(conj V_a) the orthogonal projection onto V_a C.
Multiplication operators are unitary, so for a!=b

    ||P_a P_b|| = max_(r:m_r>0)
             | mean_(J, n=r mod M) V_a(n) conj(V_b(n)) |.

The equality follows by restricting the middle operator
P_C M_(conj V_a V_b) P_C to C: it is diagonal on the
normalized cell indicators. In particular no factor
M is lost, even if ALL clock lines are retained.
For m>=2M, m_r>=m/(2M), so CA6 gives
||P_a P_b||<= min(1, C N/(m lambda_min)), where
lambda_min=min_(a in A_N) lambda_a. For m<2M the same
bound with an enlarged C follows by the trivial norm 1
since lambda_min<=N^(1-eps), M<=N^(eps/2).
All statements hold for sufficiently large N, not
for arbitrarily chosen finite N outside the step bound.

By the direct-sum Gram/Schur argument of AB7, for ANY
complex payload f on J and any subset A of the bank
(including a=0 if desired), K=|A|>=1,

    sum_(a in A) ||P_C(conj(V_a) f)||_J²
        <= [1+(K-1) min(1,C N/(m lambda_min))] ||f||_J².
                                                        (CA7)

For J=I the factor is 1+O(log N N^-eps) for the full
bank (uniform in M<=N^(eps/2)). This is a new Bessel
estimate on entire growing-dimensional CLOCK-CONDITIONED
subspaces, not a collection of separate scalar means.
The test f may be a signal carrying a candidate
invariant component or a function of any source mark;
it need not be independent of the clock partition.

In the selected channel, suppose d>=1 satisfies
q_d=16^d/gcd(16^d,|h|) dividing M. The aligned actual
inverse-root W_d(n)=w_d(n+B+d) has

    W_d(n) = C_d(n+B) e(h16^(n+B) alpha)
                         e(-h s_(n+B+d)/16^d).

Here C_d is the AB aligned binary mask, M-periodic
in n+B. Since V_0(n)=e(h16^(n+B)alpha)e(-h s_(n+B)),
W_d C_(M,J) and V_0 C_(M,J) differ by multiplication
by a unit-modulus function with distance O_h(N^-2)
from 1 (absorb the periodic C_d exactly). Their
orthogonal projector difference is O_h(N^-2) by
unitary conjugation. Accordingly the cross projection
of the WHOLE clock-conditioned native root subspace
onto V_a C for a in A_N is bounded by
min(1,C N/(m lambda_min))+O_h(N^-2).
The common analytic phase and binary-mask winding
are not dropped in these calculations; their
cancellation in Gram products is exact.

This is a genuine two-aperture advance: the
supercritical forward depth a and the smaller
resolvable root depth d are different parameters.
It does not assert high-frequency forecast subspaces
are identical to the original temporal invariant
space. In fact ES06 shows their fixed-lag spectra
can be identical while the global subspaces in CA7
separate. Whole-shell conditional dephasing does
not close the time-first local invariant projection.

## CA-04. Cofinal native mixed clock bank; no fake periodic prime
components (PROVED)

At source prefix J0 let D_J0=lcm(den(U_i):0<=i<=J0),
an odd integer, and O_J0=ord_(D_J0)(16), with order 1
if D_J0=1. The rational denominators of U_i divide
lcm(1,...,8J0) by the literal four poles and integer
radix, so D_J0<=(8J0)!. For n>=J0, the signed frozen
historical contribution of prefix i is
16^(n-i) U_i, with ALL its odd-primary components
transported by the authentic clock. Every one of
these primary angles is periodic in n, of period
dividing O_J0. This is the precise OLD-prefix
component of the source, not a claim that the FULL
current p-primary register is periodic; later births
and their carry/innovation remain in the retained
exact remainder U_n-16^(n-i)U_i. Each prefix has
its own original integer winding as well (not a
periodic angle). No actual prime-power input has been
replaced by an independent random variable.

Take binary aperture q=2^k largest power of two <=
N^(eps/4), and
J0=floor(eps log(N)/(64 log log(N))) for large N.
Set M=lcm(q,O_J0). Since O_J0<=D_J0 and
log((8J0)!)<=8J0 log(8J0)<=eps log(N)/8 eventually,
M<=N^(3eps/8)<=N^(eps/2). Both k and J0 tend to infinity.
The exact binary address F_2(n) mod q and the entire
frozen historical odd-primary prefix-angle bank through
J0 (or arbitrary products or signed functions of them)
are functions of n mod M. Their joint readout subspace
is contained in C_(M,J), so the CA7 Bessel upper
bound holds for the entire mixed readout, with the
same operator bound (smaller projectors).
Time labels can also be kept instead of quotienting
to the actual bank image. This gives a cofinal sequence
of *historical* observer apertures, eventually
retaining every fixed prefix and fixed binary
resolution, within the actual selected-time bound.

Critical qualification: this does not retain ALL
moving near-N prime denominators inside that periodic
subspace. They remain in the original f and each
V_a/W_d, not independently averaged; functions of
their full contemporaneous marks need not factor
through M. Treating them as frozen or choosing a
period comparable to their full product destroys the
step bound in CA6. A source-specific conditional
bound for those moving marks is a separate open edge.

## CA-05. Exact local barrier and next dependency cut

The remaining dense signed invariant may survive
through every theorem above. The formal invariant
analytic payload z=1 with literal F_2 masks has
full primitive energy and root weak Haar. CA1–5
show its spectral type and dense mass must remain.
The ES forecasts with a homogeneous rational anchor
(e.g. alpha'=0, same literal positive analytic
tail, changed U_0) have precisely the same
forecast Gram as actual source because the anchor
cancels from each product V_a conj(V_b). Therefore
CA6–7 hold in the hostile same-tail resonant control
as well, even with the TRUE selected clock functions
used as test multipliers. This does not make that
changed seed a second actual zero-origin source;
the binary oracle is kept fixed as an external
periodic test subspace in this control, not falsely
claimed to be its own binary isometry.
Also when M lambda_max/N is no longer small the
progression phase may alias by integer increments;
the lemma's hypothesis cannot be relaxed solely
because the original per-step phase is small.

The earned narrowing is:
1. inverse depth cannot reduce any conserved
   dyadic-coset mass or spectral type;
2. any positive observed dense primitive mass
   requires genuinely linear-many lines, not just
   a large individual line hidden by interference;
3. even all clock-conditioned supercritical
   forecasts have an essentially orthogonal
   budget in a cofinal frozen mixed bank, with
   explicit cell occupancy and a resolvable
   independent root aperture.

Next lamp: estimate the actual **nonperiodic, locally
renewed** prime-wavefront interaction with the full
binary-conditioned analytic coherent row at a fixed
temporal averaging scale, or prove a quantitative
bridge across scale that avoids ES06. In particular
the source-theoretic uniqueness of the zero origin
must enter an upper bound, not just authenticate
coordinates. Original primitive zero atom, pi
normality, RH and Collatz remain OPEN.

## CA-06. Moving-prime readout saturation: why arbitrary
full-history conditional tests cannot be the missing bound (PROVED)

For I=[N,2N) use SCC-02's actual moving prime bank B_N and
a_p(n)=p U_n mod p, including its unique birth time and
old-prime persistence. Fix K and coefficients of magnitude
<=15 as in SCC-03; fix h!=0. For any nontrivial sparse
signed word (at most K distinct times, nonzero integer
coefficients), SCC-03 gives surviving primes of log mass
>=c_K N after removing p|h, eventually uniformly in all
words. The total bank log mass is <=C N by the SAME
fixed-modulus prime number theorem used in SCC-03.
Normalize weights log p on the bank. Thus every such word
is detected by at least a fixed weight fraction
kappa_K>0 independent of N. The family of all words
has cardinal <=K(30N)^K. Apply greedy weighted coverage:
for any remaining collection, the weighted mean number
detected by one prime is >=kappa_K times its size, so
some prime detects at least that many. Iterating leaves
at most (1-kappa_K)^j K(30N)^K uncovered. In O_K(log N)
steps all are covered (previously selected primes cannot
detect any surviving words). This gives a deterministic
existence and selection argument for a logarithmic-sized
sub-bank certifying EVERY bounded sparse word at once.
No probabilistic independence assumption on prime
components; this uses classical finite set cover and
the already proved SCC prime survival.

For K=2 it follows the actual h-phase mark tuple on
that sub-bank is injective in n. For K=4 it also
separates all unordered two-time multisets including
doubles (cancel repetitions to get the allowed signed
word). This is a simultaneous certificate theorem,
not a claim of optimal sub-bank size or historical
priority: #768 CV-05 already obtained clock recovery
from a few particular frozen prime registers; our
coverage argument treats all fixed bounded sparse
relations in the moving SCC bank.

Now take C_move to be ALL functions of such an injective
mark tuple on I. Since every singleton time fiber is
resolved, C_move=L²(I). For ANY actual unimodular
forecast V_a, M_(V_a) P_(C_move) M_(conj V_a)=I.
In particular all pairwise projection overlaps have
norm ONE and for every nonzero f the CA7 left side
equals K_bank ||f||², where K_bank is the number of
forecasts. Thus a nontrivial whole-subspace Bessel bound
for arbitrary functions of even a logarithmic number
of suitable moving-prime registers is mathematically
IMPOSSIBLE. Not missing data, not a failure of the
source, and not a reason to delete any history.

The next native estimate MUST restrict the class of
admissible signed clock observables (e.g. a fixed
character or a controlled interaction complexity)
while keeping all marks as data, OR exploit the
specific time-first analytic invariant test rather
than quantifying over arbitrary functions of the
full record. This is a stronger boundary than simply
requiring M lambda_max/N small: arbitrary readout of
an injective history has no cancellation left to prove.
Finite greedy receipts include fresh N=23,47,89 and
exact actual rational marks, with both single-time
and unordered-pair labels separated. They establish
the finite boundary, not the asymptotic PNT input.

## Provenance / novelty
PB-02 and AB1/6/7/10/14 in pinned parent, ES-01–06
and SCC-02 direct donors within this draft; VC-01
#963 at 903d8468c8cb60d8a70e1a307774f1ceeee81634
for the actual binary isometry only. CA1–3 are
spectral-theoretic conservation, CA4–5 a stronger
observed-line sparsity obstruction, CA6–7 and the
cofinal mixed-clock construction new selected-time
upper bounds; CA-06 a simultaneous sparse-relation
selection theorem and exact full-readout no-go. Classical spectral and elementary
Fourier tools are not claimed as historical
inventions. Finite exact replay supports the
derivations but does not prove infinite estimates.
