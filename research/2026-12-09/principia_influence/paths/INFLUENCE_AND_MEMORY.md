# Paired influence, retarded memory, and the source boundary

**Status:** PROVED LOCAL finite identities and counterexamples; exact finite
replay in `probe.py`. The selected signed current and base-16 normality of pi
remain OPEN. These are paper proofs, not a proof-assistant certificate or a
claim of scholarly priority.

**Provenance.** This extends CA-05--08 at parent
`fdc7f652c4d60dbba12591d37e44595e3620fa6d`, not the historical originals.
The current observable is TA-06 from the read-only side donor
`d55ed578dfea5820499436348259ca5a3a7af750`,
`research/2026-12-09/principia_talismanis/TRANSDUCER.md`.
The exact four-pole forcing and zero seed are retained throughout the actual
source computations. Toy ensembles and altered seeds are labeled explicitly.

## 1. What a causal path integral must retain

The predecessor already supplies a correct finite path sum, including the
changing denominator, its counting normalization, chronological source phases,
the zero-seed boundary, and the paired readout. The new question is what happens
when an observer retains only some of those variables.

Two operations must be distinguished. Eliminating a variable exactly retains
its influence on both paths. Replacing it by independent noise changes the
problem unless a separate theorem permits that replacement. A Feynman
time-ordered propagator is not, merely by its name, a retarded response kernel.
Here causality is the explicit ordering of the finite recurrence; response
kernels below vanish outside that ordering. No continuum path measure,
Hamiltonian, physical Planck constant, or quantum nature of arithmetic is
postulated.

The historical motivation is Feynman--Vernon's elimination of an external
system through an influence functional and Schwinger's direct computation of
expectation values. The finite constructions below are derived from scratch;
those physical papers do not prove an arithmetic cancellation theorem.

## 2. PI-01: the exact doubled influence matrix

Let a finite clock set have weights `p_t >= 0`, `sum p_t = 1`, and declared
unit phases `A_t,F_t`. Define

    C = sum_t p_t A_t F_t,
    Gamma(t,s) = F_t conjugate(F_s).

Then the closed pair of paths gives exactly

    |C|^2 = sum_(t,s) p_t p_s A_t conjugate(A_s) Gamma(t,s).       (PI-PAIR)

The matrix Gamma is positive semidefinite, rank one, has diagonal one and
satisfies the cocycle identity

    Gamma(t,s) Gamma(s,u) = Gamma(t,u).

Proof: it is the outer product `F F*`, and expand the squared sum. These facts
hold for every deterministic source, including the literal BBP complement.
There is no decay of individual influence-matrix moduli: `|Gamma(t,s)|=1`.
Nevertheless the signed sum can tend to zero through coherent cancellation.
Decoherence is therefore unnecessary for this arithmetic target.

If an explicitly declared finite hidden record `r` is instead sampled with
weights `alpha_r`, its influence matrix becomes

    Gamma_alpha(t,s) = sum_r alpha_r F_t^(r) conjugate(F_s^(r)).

It is a convex mixture of these rank-one matrices, and its rank is at most the
number of records. Equivalently, for unitary controlled hidden histories
`U_t`, a hidden density matrix `rho`, and one fixed initial hidden boundary,
the finite influence is `Tr(U_t rho U_s*)`. This is a Gram matrix, hence positive
semidefinite, with unit diagonal. In the phase-eigenstate special case it is
exactly the rank-one Gamma above. This is the precise two-path information
which survives an exact trace. Discarding it and retaining its diagonal is an
additional operation, not exact elimination of the same selected boundary.

**Hostile controls.** For `F_t=conjugate(A_t)`, equation PI-PAIR is exactly one,
even if A has a flat or highly diffuse spectrum. In contrast, a deliberately
uniform ensemble of all clock characters has `Gamma_alpha(t,s)=1_[t=s]` and
return power `sum p_t^2`. These two outcomes share Gamma's diagonal and unit
path intensities. They disagree only in retained cross-path phase information.
Thus a purported source-preserving replacement by a diagonal influence fails
this exact control. The first control changes the complement and is not a
counterexample to pi normality.

## 3. PI-02: the literal current is an inserted commutator

Use the finite Hilbert space with clock basis `|t>`, `1<=t<=B`, normalized
constant vector `u=B^(-1/2) sum_t |t>`, diagonal operators `D_A,D_F`, and the
truncated forward shift

    S_d |t> = |t+d> if t+d<=B, and 0 otherwise.

For the UNIFORM drive, the selected current from TA-06 is exactly

    I(d) = <u| D_A [D_F,S_d] |u>
         = B^(-1) sum_(t=1)^(B-d) A_(t+d) (F_(t+d)-F_t).        (PI-VERTEX)

No derivative or limiting approximation appears. The forward shift is not
silently treated as unitary: its missing endpoint support is explicit. For
`K_(H,J)=H^(-1) sum_(j=0)^(H-1) S_(jJ)`, linearity gives

    mean_(j<H) I(jJ) = <u| D_A [D_F,K_(H,J)] |u>.               (PI-INSERTION)

This is a source-native interaction vertex: the complementary phase and the
causal displacement fail to commute, and the actual primary phase performs
the signed readout. It needs no added interacting Hamiltonian.

The exact chronological boundary identity is

    C(0)-C(d)-I(d)
      = B^(-1) [sum_(t=1)^d A_t F_t
                 - sum_(t=B-d+1)^B A_(t+d) F_t],              (PI-BOUNDARY)

where `C(d)=B^(-1) sum_(t=1)^B A_(t+d)F_t` and A must be defined on those
additional clocks. Its modulus is at most `2d/B`. The proof is cancellation
of the overlapping sums. The exterior A values in C(d) have not been supplied
by the truncated shift; PI-BOUNDARY pays for precisely that difference.

Consequently TA-06's already-proved local reference cancellation yields the
same target in operator form:

    W_B(h) = <u| D_A [D_F,K_(H,J)] |u>
             + O_h(B^(-1/12) log B + JH/B + log B/B),

with its inherited choice `H=floor(B^(11/12))`, `J<=B^(1/24)`, actual same-harmonic
3--5 bank, actual complement, dyadic shells, and fixed nonzero h. This equation
is conditional only on the cited finite/asymptotic donor statements, not a new
proof of their analytic estimates. The local identity PI-VERTEX is standalone.

**Boundary:** controlling the norm of the whole commutator is stronger than
the selected signed matrix element. Indeed

    ||[D_F,S_d]||_HS^2 = sum_(t=1)^(B-d) |F_(t+d)-F_t|^2,

which erases A and all cancellation between clocks. Neither this positive
quantity nor Gamma's diagonal decides the selected target. The lock above
must remain a control for every proposed signed bound.

## 4. PI-03: exact retarded elimination with the initial term paid

Fix a finite horizon N and

    g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)],
    R_0=0, R_n=16R_(n-1)+g(n),
    D=lcm_(1<=n<=N) den(g(n)),  c_n=D g(n) in Z.

D is odd. On the fixed common grid `G=Z/DZ`, set
`x_n=[D R_n]_D`, so `x_n=16x_(n-1)+c_n mod D`.
This retains the native conductor births exactly. If native `D_n` divides D,
the embedding `j_n(x)=(D/D_n)x` satisfies

    j_n(16(D_n/D_(n-1))x + D_n g(n))
      = 16 j_(n-1)(x) + D g(n)  (mod D).

Thus use of the larger grid is an exact extension of the same trajectories;
it does not authorize averaging over the added states.

For any declared initial distribution define its Fourier moments
`z_n(h)=E e(h x_n/D)`, with `e(x)=exp(2 pi i x)`. Their recurrence is

    z_n(h)=e(h c_n/D) z_(n-1)(16h),     z_n=L_n z_(n-1).       (PI-L)

L_n is a permutation of Fourier labels with phase factors, hence unitary in
the counting inner product. Let P be ANY fixed orthogonal projection, Q=1-P,
`v_n=Pz_n`, `w_n=Qz_n`. An arbitrary harmonic truncation is a coefficient
projection, not an asserted completely positive channel or a new probability
distribution. Direct substitution gives the retarded identity

    v_n = P L_n P v_(n-1)
          + sum_(j=0)^(n-2) K_(n,j) v_j + eta_n,

    K_(n,j) = P L_n Q L_(n-1) Q ... Q L_(j+1) P,
    eta_n   = P L_n Q L_(n-1) Q ... Q L_1 Q z_0.             (PI-MEMORY)

For n=1 the sum is empty and `eta_1=P L_1 Q z_0`. Each interior gap in a
kernel contains a Q. Proof: solve
`w_n=Q L_n P v_(n-1)+Q L_n Q w_(n-1)` by finite substitution, then insert
it in the equation for v. This is a discrete finite version of the projection
method, with all hidden-initial forcing retained. There is no Markov or
stationarity approximation.

An initial coarse record does not determine `Qz_0`. Setting it to zero is a
new initial condition. For the actual zero seed, `z_0(h)=1` at EVERY h, so
the hidden-initial term is generally extensive rather than absent.

## 5. PI-04: arithmetic first-return kernel and a no-return horizon

Take P to retain a set of Fourier labels K. Write

    C_(n,j)=sum_(r=j+1)^n 16^(n-r) c_r.

For h in K and `l=n-j>=2`, the only possibly nonzero matrix entry in row h of
K_(n,j) is the column `16^l h mod D`. It equals

    e(h C_(n,j)/D)

precisely when that final label lies in K and ALL intermediate labels
`16^r h mod D`, `1<=r<l`, lie outside K. Otherwise it is zero. The immediate
term is the same endpoint rule at length one. This follows by multiplying the
single nonzero entry in each row of PI-L. The causal memory is an exact
first-return kernel, with the original source phase on every return.

The initial term at row h is

    eta_n(h)=e(h C_(n,0)/D) z_0(16^n h)

if every label `16^r h`, `1<=r<=n`, is outside K, and zero otherwise.
This formula includes the initial endpoint Q.

For centered low labels `K={-H,...,H} mod D`, assume `0<|h|<=H<D/2`,
`16|h|>H`, and

    16^L |h| < D-H.                                         (PI-HORIZON)

Then there are no returns of this row through length L. Proof: before the
first possible wrap the positive magnitudes lie strictly between H and D-H;
the same argument applies to negative h. All intermediate residues are
outside K. For the literal zero seed and every `n<=L`,

    z_n(h)=eta_n(h)=e(h C_(n,0)/D),

with modulus exactly one. The direct and every retained-memory contribution
to that row vanish. **Discarding the hidden-initial term would predict zero
for an actually unit-modulus observable.** A long absence of memory returns
therefore does not imply loss of the selected source information.

This is the concrete theorem the coarse path reduction adds: a finite
observation horizon can move all source dependence into an initial-boundary
term while the retained memory is identically zero. It supplies a falsifier
for any attempt to infer selected cancellation from memory-kernel decay alone.
There is no claim here that time averages of those unit-modulus values cannot
cancel; that is precisely the still-open signed target.

### PI-04a. The native no-return horizon is asymptotically linear

The conductor growth used here is **inherited**, not a newly discovered
denominator theorem. See CC-03 in
[`interferentia_complementary_conductor/CONDUCTOR.md`](../../../2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md)
and the direct reduced-forcing proof in
[`operation_causal_vacuum/VIRTUALIS.md`](../../operation_causal_vacuum/VIRTUALIS.md).
They give, for the exact common forcing denominator defined in PI-03,

    log D_N = (6+o(1))N.                                    (PI-ENVELOPE)

For clarity, the short verification is as follows. The combined source is

    g(n) = 60/(8n-7) - 15/(8n-3)
             -15(3n-1)/[(2n-1)(4n-1)].

At any fixed clock, no prime p>5 divides two of these four odd denominator
factors. Their pairwise gcds divide 1, 3 or 5, and `3n-1` is coprime to both
`2n-1` and `4n-1`. The relevant coefficient is a p-unit. Consequently the
reduced denominator of g(n) retains the full p-adic depth of every such factor.
The inherited lane-envelope law therefore transfers exactly to D_N at p>5:
its p-primary exponent is the greatest a>=0 for which q=p^a satisfies

    q=1 mod4 and q<=8N-3, or q=3 mod4 and q<=4N-1.             (PI-DEPTH)

For q>1 this condition comes from the actual lane addresses. If a prime power
divides an address of the opposite mod-4 class, its odd multiplier is at
least 3, so it already falls below the direct smaller cutoff; there is no
extra high-prime class. The first prime powers contribute

    theta(8N-3;4,1) + theta(4N-1;4,3) = 6N+o(N)

by the classical fixed-modulus prime number theorem. Powers of exponent at
least two contribute at most `O(sqrt(N) log N)` by the crude count of primes
below sqrt(8N) times their maximum logarithmic depth. The exceptional 3 and 5
cost `O(log N)`, and 2 is absent. This rechecks the exact reduced-forcing
domain; no selected terminal-numerator saturation theorem is needed.

**Corollary (new use of that inherited rate).** Fix a low band H. Define the
certified no-wrap length

    L(N,H)=max{L>=0: 16^L H < D_N-H}.

For all sufficiently large N,

    L(N,H) = (6/log 16 + o(1))N > N.

Every delayed memory kernel for that band is therefore identically zero
through the entire actual N-step source history. To prove this for every row,
a label still in the low band after its first step is killed by the first
interior Q; a label outside it cannot return before L(N,H), by PI-HORIZON.
The zero label never leaves the retained band. For each nonzero h in the band,
put `r(h)=floor(log_16(H/|h|))`. After its finite retained transport, namely

    n > r(h),

the actual moment comes entirely from the hidden-initial forcing and still
has modulus one. More precisely, with `r=r(h)` and `h'=16^r h`,

    z_n(h) = e(h C_(n,n-r)/D_N) eta_(n-r)(h').

The r immediate retained steps transport h to the outer band label h'; the
next step exits. This reduces to the bare `eta_n(h)` only when r=0. For an
interior band label, `eta_n(h)` itself can be zero while its earlier boundary
forcing propagates through the immediate retained channel. This distinction
is necessary in the retarded identity.
This is an all-sufficiently-large-N theorem, using the stated classical PNT,
not an extrapolation of the probe's finite list. No explicit numerical onset
is asserted.

L(N,H) is a certified no-return horizon of the Fourier-label graph. The
actual fixed-D_N source operators in PI-03 are defined only through N;
extending the BBP forcing beyond N would require enlarging the denominator.
The displayed coefficient therefore does not silently evolve the actual
source for more than N steps on the old grid. Nor is this observation-relative
Fourier horizon a spacetime event horizon.

## 6. PI-05: CRT closure is a zero-memory control

If M divides D, retaining functions of `x mod M` retains the harmonic set
`K_M={k D/M: 0<=k<M}`. Multiplication by 16 permutes K_M and its complement,
because D is odd. The phase multiplier in PI-L is diagonal. Therefore

    [P_M,L_n]=0,  K_(n,j)=0,  eta_n=0

for that retained sector, for every forcing and every initial boundary.
It is an exactly closed subsystem. When M is a product of selected primary
factors, this restates the actual CRT factorization as a projection theorem.
Introducing a nonzero prime-to-prime interaction kernel at this stage would
change the arithmetic propagation. The full scalar may still require a
coupled readout of retained and omitted sectors; closure of one sector does
not reconstruct the omitted initial phase.

The complement/current problem therefore lives in the observation and source
boundary relation. A useful added field must model that relation and must
transport PI-PAIR or PI-INSERTION back to the actual zero-seed source.

## 7. Receipts and next falsifier

`probe.py` uses only Python's standard library. It checks the memory expansion
twice: explicit exact group-ring operator composition versus the first-return
formula, and literal rational BBP recursion versus the fixed-grid phase.
It tests CRT closure, first-return onset, the hidden-initial omission mutation,
the native-to-fixed-grid intertwining, and exact current/boundary identities
with unit roots represented in an exact cyclic group ring. A zero group-ring
identity is stronger than its evaluation at a complex root of unity. A
nonzero group-ring polynomial is NOT automatically nonzero at that root;
reported mutation discrepancies are additionally reduced modulo the relevant
cyclotomic polynomial before being called detected.

For the finite double-path controls, the primitive q=5 character sum is
evaluated with the exact relation `1+z+z^2+z^3+z^4=0`. The diagonal influence
mutation fails on the coherent lock, the uniform-ensemble control supplies
the declared diagonal outcome, and the literal rank-one influence remains
intact. No floating output is a certificate and no finite check implies an
asymptotic theorem.

**Next verdict-changing probe:** derive a source-specific bound on the signed
matrix element PI-INSERTION using the original birth phases and actual
hidden-initial boundary. A candidate law must distinguish the literal zero
seed from same-forcing coherent locks. A kernel-only or diagonal-influence
law already fails the exact controls above. Exact integration can expose the
missing information; it cannot erase it for free.

## Primary literature, accessed 2026-12-09

- R. P. Feynman and F. L. Vernon Jr., *The Theory of a General Quantum System
  Interacting with a Linear Dissipative System*, Annals of Physics 24 (1963),
  118--173; [original paper hosted by INFN](https://www.roma1.infn.it/~presilla/teaching/mqm/feynman.vernon.1963.pdf),
  [Caltech author record for the reprint](https://authors.library.caltech.edu/records/x858p-sg795).
  Cited for the influence-functional method, not for the finite arithmetic
  theorems derived above.
- Julian Schwinger, *Brownian Motion of a Quantum Oscillator*, Journal of
  Mathematical Physics 2 (1961), 407--432,
  [doi:10.1063/1.1703727](https://doi.org/10.1063/1.1703727).
  Cited for direct expectation-value methods with ordered conjugate histories.
- Robert Zwanzig, *Memory Effects in Irreversible Thermodynamics*, Physical
  Review 124 (1961), 983--992,
  [doi:10.1103/PhysRev.124.983](https://doi.org/10.1103/PhysRev.124.983).
  The projection-method context is classical; PI-MEMORY is independently
  proved here by finite block elimination, with no thermodynamic assumption.
- Zeev Rudnick, *Primes in arithmetic progressions: fixed modulus*, 2015
  course notes, section 2,
  [author's university copy](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf).
  The fixed-modulus PNT is the explicit classical input in PI-04a; the
  arithmetic specialization and no-return consequence are derived above.
