# PRINCIPIA REFINEMENTIS NEWTONIANAE
## Retrospective record coercivity, Newton-Hensel rank refinement and exact finite survivor projection

Research-only stacked continuation of
[PRINCIPIA RIGIDITATIS EXONERATIONIS](../principia_rigiditatis_exonerationis/README.md)
(#1142, 6f0d31449a5e98196b58d01e8ba62584098964e2).
Read-only sister [PRINCIPIA INTEGRALIS CAUSALIS](https://github.com/femboy2112/SUCC/blob/7295a2ce4f963eca988fdd009f7581e6e9a023a8/research/2026-12-27/principia_integralis_causalis/README.md)
(#1138, 7295a2ce4f963eca988fdd009f7581e6e9a023a8) checked.
User's maximum/order-statistic and Newton-refinement analogy is
interpreted as exact record-driven adaptive CRT/Hensel lifting, not
as assuming random behavior of one fixed positive integer.

## Hole contract (fixed original source)

Positive odd values, accelerated T(x)=oddpart(3x+1), root 1.
The canonical head h=u*2^L-1 (u positive odd 3-unit, L>=1) labels
a maximal binary/ternary rail. Directed steps are actual positive
odd Collatz steps; signed head-clock arrows are lawful marked
co-terminal cospans, not fabricated forward steps. Let
S_i=sum_(j<i)(L_j-c_(j+1)) be the signed head clock and
H_N=max(1,max_(i<=N)(1-S_i)) the source ternary-address depth.

Prove a pointwise constraint on these records for a trajectory
without a smaller head, and a complete finite refinement procedure
that either compiles a compatible marked cylinder or excludes
it by actual source-order inequalities. Both are achieved.
Global target: for every fixed nonroot source a strictly smaller
co-terminal head occurs after finitely many discharges. This is
equivalent to Collatz by strict source induction as in RF.
It remains OPEN. New proof steps: positive-clock obstruction to
record growth, exact record-shell law, Newton inverse doubling,
binary-only survivor address grammar and finite character projection.
No density-to-pointwise inference. The remaining lamp is minimum
feasible source height along the nested binary-only survivor
cylinders, not the existence of further ternary precision.
Hostile controls: root S_i=i, resonant unbounded negative clock,
expanding repeated block with formal unit -1, finite q exhaustion
without descent, moved source, shallow phase projector. Fresh
finite source bound 65537, separate independent literal macro
reference, all actual intermediate states unrestricted.

## 1. The max/square-root analogy

If U,V are independent uniform variables on [0,1], the distribution
of max(U,V) has CDF F(x)=x^2, hence its inverse CDF (quantile) is
sqrt(p). Equivalently sqrt(U) has the same distribution as max(U,V).
This is equality in distribution, not pointwise equality or a
relation that automatically applies to the chronological clock.

Our H_N is the running maximum of 1-S_i, floored at 1. Its increments
are adapted to the actual preceding word, source unit and carry.
They are not independent uniform draws. The useful analogue is
an inverse *address refinement*, not a random variable model of
a fixed Collatz orbit. In fact the following theorem removes
all nontrivial H records from the entire surviving branch of
a fixed-source non-descent history.

## 2. Pointwise record coercivity: a ternary record pays descent

Use RF's exact composed multiplicative transport from a
nonroot head h>=3,

    (h_i+1)/(h+1)=(3/2)^S_i * 2^(-R_i) * P_i,
    R_i=sum_(j<i) r_j >= i,
    P_i=product_(j<i) (y_j+1)/(y_j+2^(-r_j)),

where y_j is the actual discharge arrival on rail j+1.
Suppose h_j>=h for every 1<=j<=i. Then y_j>=h_(j+1)>=h
because the canonical head is the minimum of its own rail.
Each carry factor strictly less than 1+1/h, giving

    1 <= (h_i+1)/(h+1)
      < (3/2)^S_i * ((h+1)/(2h))^i.

For h>=3, 2h/(h+1)>=3/2. Therefore

    (3/2)^S_i > (2h/(h+1))^i >= (3/2)^i,
    S_i > i.

This proof includes repeated arrivals/cycles; it needs no distinctness,
statistical independence or limiting assumptions. In particular,

    no smaller head through N => S_i>=i+1 for 1<=i<=N
                                 and H_N=1.          (5)

Contrapositive: a clock violation S_i<=i guarantees a smaller
canonical head by i; any new H record (H>1) is an especially
strong violation. If the earlier prefix has been verified
non-descending, the very next offending head is strictly smaller.
The original directed path and actual common-future witness are
given by the RF phase-correct cospan, with actual times, even if
the signed head clock is negative. No teleportation between heads.

At root h=1 the signed clock S_i=i and H=1, calibration proving
the strict inequality is for nonroot heads only. The converse
is false: a history may acquire a smaller head while H remains 1,
and even while S_i>i, as the interval gate/probe shows. H=1 is
a necessary condition on survivors, not proof of survival.

**Consequence:** the source 3-adic address aperture of an indefinitely
surviving nonroot head would remain exactly the initial one digit,
even while its current ternary phase grows and is computed from
carry. Do not infer that its endpoint ternary information is small.
With exoneration's exact deck u_i=b_i+2*3^(H_i+S_i)*q, the endpoint
3-adic precision H_i+S_i>=i+2 on any non-descending prefix.
Both statements concern the same source: no extra input digit
would be needed but the precision of its transported output grows.

### Unconditional fixed-source record stabilization (stronger result)

The depth bound does NOT require a no-descent hypothesis.
From the exact carry factor of RF,

    h_(i+1)+1 = (h_i+1)*(3/2)^w_i
                     * (y_i+1)/(2^r_i*y_i+1).

Define the compensated head coordinate

    E_i=(h_i+1)*(2/3)^(S_i-i).
    E_(i+1)/E_i = (3/2)*(y_i+1)/(2^r_i*y_i+1).

For r>=1 and y>=1 the factor on the right is <=1. Equality
requires r=1,y=1, which by u*3^L-1=2 implies u=1,L=1,
the root. On a nonroot head either r>=2 (ratio <=3/5)
or r=1,y>=3 (ratio <=6/7), as the rational function
(y+1)/(2^r*y+1) is decreasing in y for r>0. Thus

    E_i <= (h_0+1)*(6/7)^(number of nonroot head transitions).

In particular E_i<h_0+1 after any first transition from a
nonroot h0, regardless of later descent or root contact.
Since h_i>=1,

    2/(h_0+1) < (3/2)^(S_i-i).

Let K(h0) be the least integer K>=0 with
2*3^K >= (h0+1)*2^K (computed by exact comparisons).
For h0>1, integer signed clock therefore satisfies

    S_i >= i-K+1,  i>=1,
    H_N <= max(1,K-1) for EVERY N,
    H_i=H_(i-1) for all i>=K-1.

Proof substitute the S lower bound into 1-S_i<=K-i.
For i>=K-1, S_i>=0, hence no new record. In particular
H stabilizes after at most max(0,K-2) discharges and the
maximum depth is logarithmically bounded in original h0.
Root has S_i=i, H=1 separately. This is an unconditional
pointwise theorem, whether the source terminates, cycles
or escapes. A growing degree of endpoint ternary
information H_i+S_i does not require indefinitely many
new ternary *source* digits: after the finite horizon
all subsequent source refinement is binary. The remaining
exceptional question is therefore not to prove H diverges;
H cannot diverge for a fixed positive source. Nor does
stabilizing H certify termination. A hypothetical survivor
still has positive clock growth and continuing binary
constraints; its initial compatible residue must be controlled.

The compensated head E furnishes a related exact pole diagnostic:
if a root is reached at macro depth tau, E_i freezes thereafter
at E_tau=2*(2/3)^(S_tau-tau)>0. If the head orbit never hits
root, E_i<= (h0+1)*(6/7)^i. Thus the generating series of E_i
has a simple pole term E_tau/(1-z) plus a finite polynomial
when rooted, or is analytic for |z|<7/6 when persistent.
This is a residue test conditional on eventual behavior, not
a proof that each source has a pole. It complements the
sister IC cyclotomic pole probe with a direct retained-carry
bound rather than an unphysical cancellation prescription.

## 3. Newton-Hensel inverse refinement

Take an admitted exoneration prefix cylinder. Let its exact
source be u0=U+M*q, M=2^(V+1)*3^H and current unit

    u=b+2*3^kappa*q, kappa=H+S>=1.

Condition on next positive rank pair (r,a), where r is discharge
rank, a is the next binary rail exponent. Exact pair admissibility
is the exoneration equation

    3^L*u = 1+2^r*(2^a-1) mod 2^(r+a+1).

Subtract the constant and divide by 2,

    3^(L+kappa)*q = (1+2^r*(2^a-1)-3^L*b)/2
                         mod 2^(r+a).

The coefficient is an odd unit. The congruence has one residue
q0 modulo K=2^(r+a). This is a finite valuation inference,
not a probabilistic conjecture. The source refines to

    q=q0+K*j;
    u0=U_b+M_b*j, U_b=U+M*q0, M_b=M*K.

A Newton inverse genuinely computes the next address:
for a p-unit A and approximate inverse x satisfying A*x=1 mod p^d,
the update x'=x*(2-A*x) satisfies

    1-A*x'=(1-A*x)^2.

Thus the number of correct p-adic digits doubles. Starting mod p,
iterate with modulus p^min(2d,k) until the required k; all operations
are integer modular arithmetic. The implementation uses actual
Newton iterations for p=2 and p=3 and verifies the squared-residual
identity and final inverse against independent integer arithmetic.
The carried constant is never replaced with an inferred probability.
This is a true Newton-Hensel algorithm *for the source congruences*.
It is not a differentiable Newton iteration on the parity map,
nor a claim that Collatz convergence follows from inverse convergence.

## 4. The ternary record is exactly a lifting event

After the binary refinement, the next value before division by
its ternary phase is

    v(j) = (3^L*u + 2^r-1)/K = beta + 2*3^E*j,
    E=L+kappa,
    beta=(3^L*(b+2*3^kappa*q0)+2^r-1)/K.

The binary division is exact and beta is a positive odd integer.
Let v=v3(beta).

**Static branch:** if v<E, then c'=v for all j, with the same
unit sign mod6 because the slope after division is a multiple of 6.
Thus

    S'=S+L-v,   H'=H.

The child is one binary refinement of the source cylinder. In fact
H+S'=E-v>=1. Both output phase and next unit residue are fixed
by the complete previous marks plus the single new binary pair.
No further ternary input digits are needed.

**Record branch:** if v>=E, write B=beta/3^E. Then

    c'=E+g, g=v3(B+2j),
    S'=S+L-(E+g)=-H-g,
    H'=H+g+1.

The whole binary subcylinder is a record event, regardless of which
exact g occurs. This is the decisive simplification: one can detect
whether a ternary record is going to be needed before refining any
new ternary digits. For a chosen g>=0 and sign sigma in {1,5},
the next exact unit is selected by

    2j = 3^g*sigma - B mod 3^(g+1).

Since the actual numerator is odd, the residue mod3 determines the
unit mod6. Newton-Hensel inverse of 2 mod 3^(g+1) gives its unique
j0; source refines to

    u0=(U_b+M_b*j0) + M_b*3^(g+1)*j';
    u'=(B+2*j0)/3^g + 6*j'.

This gives the exact H jump and preserves the full source. Each
finite g and both unit signs have a positive source lift; no
unrealized infinite phase at a fixed positive source is introduced.
At positive u0 the numerator B+2j is positive, never zero.
Both branches agree with the all-prefix CRT compiler. Native Gamma
reconstructs the original unit carry pulses, and Talisman exact
signed ports are checked using the resulting complete marked child.

### Record branch density and order statistic (not orbit assumption)

For fixed full prefix and binary pair on the record branch, j
runs over all nonnegative integer quotients. Since coefficient 2
is a unit at 3, the density of exact valuation g is

    Pr_density(g=k | record, binary pair)=2/3^(k+1).

The record jump J=H'-H=g+1 therefore has
Pr_density(J=j)=2/3^j, Pr(J>=j)=3^(1-j).
Its CDF is 1-3^-j (conditional geometric law). Inverse sampler
is ceil(-log_3(1-U)) for uniform U except the zero endpoint.
This is a normalized arithmetic count of compatible lifts; the
actual j of a fixed source is not a random draw. Do not apply
F^2 of independent maxima to dependent records in an orbit.

A record can occur only in RF's resonance nu(r)=L, where
nu(r)=v3(2^r-1); nonresonant c'=min(L,nu(r))<=L and hence
S' does not decrease. The exact conditional binary rank-pair
law of exoneration bounds the probability of a record in any
marked cylinder by

    rho_L = sum_(r:nu(r)=L) 2^-r
          = 1/(2^D-1) - 1/(2^(3D)-1), D=2*3^(L-1).

Indeed nu(r)=L iff D|r and 3D does not divide r; summing over a
gives the rank density 2^-r. This is at most rho_1=20/63.
Record-active condition may reduce this bound further; it is
not an equality for every prefix. For j>=1,
conditional density Pr(H'-H>=j) <= rho_L*3^(1-j).
Thus high L makes record *opportunity* very rare, not a proof
of its absence on a fixed source. None of these estimates is
needed for the pointwise coercivity (5).

## 5. Binary-only survivor grammar and exact finite projection

Starting with a nonroot head and H0=1, (5) says an entire
record branch can be rejected from a no-descent search *before*
the expensive ternary lift. All its positive integer sources
are certified to have some smaller head by this horizon; if
the earlier prefix survived, the immediate new head descends.
Only static children can remain. The next signed clock must
also satisfy S_i>i. These restrictions leave H=1 identically,
so every candidate no-descent source cylinder has modulus

    M=3*2^(V+1).

Thus a full marked survivor word, including all actual ternary
phases and unit signs, is uniquely compiled from L0, initial
sigma, and binary pairs (r,a), provided the static and clock gates
pass. No independently adjustable ternary labels remain. If
the initial h is fixed, its known q selects exactly one pair,
rather than a probabilistic ensemble of them.

The static and clock gates are necessary, not alone sufficient.
Keep a third, exact affine source-order inequality gate. Given
prefix f with original u0=U+M*q, each unit
u_i=(Q_i*(U+M*q)+C_i)/P_i. For the initial head h0 and
current h_i, h_i>=h0 iff

    A_i*q+B_i>=0,
    A_i=M*(2^L_i*Q_i-2^L0*P_i),
    B_i=2^L_i*(Q_i*U+C_i)-2^L0*P_i*U.

These are integer affine inequalities, each cuts a half-line or
is constant, so after all cuts the feasible q's form one exact
integer interval, possibly empty. Include q>=0, h0>=3 and the
finite source bound. Intersect with the next rank-pair residue
and then update U,M. No restriction is applied to intermediate
heights. For source bound X, enumerate L0 with 2^L0<=X+1,
sigma in {1,5}, and cap initial unit at floor((X+1)/2^L0).
At each surviving prefix take the largest current unit u_max
on its exact feasible q interval. Every candidate next pair
r,a satisfies

    2^(r+a) <= 3^L*u-1+2^r <= 2*(3^L*u_max-1).

Therefore r+a <= floor(log2(2*(3^L*u_max-1))). This is a
derived finite bound, not an arbitrary exponent cap. Enumerate
all such pairs; discard if their congruence has no feasible q.
On each populated pair, apply record, clock and full affine
inequality gates in that order. Code verifies cardinality
conservation: source population equals remaining population
plus record-pruned plus clock-pruned plus inequality-pruned,
including partly pruned intervals. This finite compiler is
complete for original-source head non-descent: an actual
survivor cannot fail any gate by their proofs; every retained
source satisfies the exact marked history and all inequalities.
Every removed source has strict descent by the declared
horizon. Peer reference literal dynamics replicates every
source set and count in the bounded holdout.

### Exact character/path projector

For integer source u, projection onto a marked cell U mod M is

    Pi_M(u-U) = (1/M) sum_(k=0)^(M-1) exp(2*pi*i*k*(u-U)/M).

Orthogonality is 1 on the correct residue, 0 otherwise. The record
valuation-g shell itself is
Pi_(3^g)(B+2j)-Pi_(3^(g+1))(B+2j), with Pi_1=1.
The shells partition all actual positive numerator values; a
finite truncation leaves precisely the next deeper congruence.
This telescoping phase projection realizes the Hensel depth
filter by exact integer tests; no numerical complex cancellation
or physical realization is assumed. The surviving head indicator
is the sum over the compiled finite binary-prefix cells of
Pi_M times their affine interval indicator (and fixed initial
length/sign). Cells at a common horizon are disjoint for each
actual source and head. This is a chronological incidence/path
sum in the sense of the sister IC, retaining the same native
carry and actual words. It prunes all record paths by a proved
inequality, not by prescribing interference between fractional,
irrational or integer trajectories. No extra quantum amplitude
or causal-time completion is inferred.

## 6. Cofinal frontier, calibration and receipts

For a fixed nonroot head, every finite selected survivor
prefix is now governed by a **binary-only** source compiler
with positive signed clock surplus S_i>i and exact integer
inequalities. A hypothetical endless survivor must remain
on one compatible infinite address branch with H=1.
Because V>=2N, M>=3*2^(2N+1) grows without bound. For a fixed
unit u0, once M>u0 its source quotient q=0 and U=u0.
But modulus growth alone does not force U to grow. Root
and exhausted-source controls show why such an inference fails.
The remaining theorem is that the least *feasible* source
U+M*q_lo (including its initial head scaling) over all
surviving marked cells eventually exceeds every finite source
bound. This is a concrete next dependency cut, equivalent
to cofinal strict descent, not proved by scanner termination
on bounded inputs.

There is no uniform number of discharges sufficient for
all source heights: prior ER05 family h=4*(6*8^N-1)-1
has N expanding repeats. It has c'=0, S_N=2N and H=1,
so it also survives our record and clock gates for N steps.
Any global proof must be genuinely source-dependent.
Neither absence of further records nor existence of a
Newton limit detects termination. Unconditional stabilization above
actually excludes indefinite ternary-source refinement for every
fixed positive head, even a hypothetical nonroot one. Root is excluded at height
gate and has S_i=i; the record law is still well-defined.

Finite tests and holdout:
- Calibrate doubled-digit inverse at both native primes through
  129 digits in tests, 256 in probe; verify integer residual square.
- Compile static/record branches with independent literal
  discharge replay; shell masses, signed carry, native Gamma.
- Check no-smaller-head record theorem against independent
  literal histories; verify pruned sets exactly in small ranges.
- Deterministic probe at odd-value bounds 4097, 32769, 65537,
  horizons 12,24,32. Compare every count at every depth and
  final source lists to independent literal macro dynamics.
  At 4097 cap12, 1365 initial heads, 7 remain. At 32769
  cap24 all 10923 eliminated. At 65537 cap32 all 21845
  eliminated, with 1774 source eliminations attributed to
  record pruning, 11554 to the stricter signed-clock gate,
  and 8517 to affine inequalities, in that priority order.
  This is certificate validation, not a novel large numerical
  range or a universal proof.

NEXT LAMP: use the binary-only compiler, globally finite ternary
record horizon, exact positive clock
surplus, and prior fixed-source expansion debt bound to derive
minimum feasible source-height divergence across *all* surviving
aperiodic rank words, or another deterministic inequality forcing
descent. No general global Newton convergence, cofinal obstruction
annihilation, pi normality, RH or physical quantum realization claimed.
