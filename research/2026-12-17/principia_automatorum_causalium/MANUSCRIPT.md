# PRINCIPIA AUTOMATORUM CAUSALIUM
## Endpoint-conditioned phase automata, finite path integral, entropy obstruction and sharp stiffness threshold

**2026-12-17 — additive donor for draft #934, parent
`21cbd672efc88b830a9667d0a2a2ace1daa067c4`.** No main merge,
no RH, normality or Collatz proof. "Holographic" means finite
boundary compression with explicitly retained histories or
adequate cut states, not a physical gravity duality. Positive
Euclidean path weights are a model, not a physical quantization.

### Contract and provenance

DG-111 gives the actual marked divisor-incidence and activation
order. PC-01–05b gives the native returns L_D=lcm(1..D),
prime-power strict births b=p, the discrete Green action and
phase-preserving reciprocal boosts. CVF-03/05/05b derives the
oriented finite impulse response and the exact mismatch action
for two marked seam grids L|M; it also distinguishes the
complete endpoint response from the sum of local response costs.
We now retain the grid label as an automaton state and treat the
admissible shifted anchors as an explicit competing history
family. In the literal source journal the anchor is fixed and
a non-nested shifted seam is not automatically a lawful event.
If authenticated source legality excludes all rivals, locking
is deterministic and there is no statistical entropy problem.
The complete-rival automaton below is a stress test of a relaxation
of that legality, not an inference of new physical histories from
the prior integer source. No prime positions are fitted.

Steelman: for a source-derived local phase action, the endpoint
partition should reconstruct the selected finite observer and
test whether its minimizing history is probabilistically
dominant as arithmetic aperture grows. We find an unconditional
counterexample to the latter, and a sharp conditional dominance
criterion. Physical beta/temperature, path measure, action
choice, analytic time and any identification with Weil/BBP
remain extra hypotheses. All statements scoped below.

### HA-01. Marked finite causal automaton and exact native local cost
**PROVED LOCAL / CONDITIONAL model.**

Fix a finite chain L_0=1, L_j=b_j L_{j-1}, b_j>=2,
j=1..m, chosen from the strict activations of the native L_D
(e.g. b=2,3,2,5,7,2,3,... in true order; no duplicate
non-prime-power period births). More generally the formulae
hold for any declared subdivision factors. Let K_j=q_j L_j
be a finite comparison grid with integer q_j>=1 and K_{j-1}|K_j.
These comparison grids can all be realized as subgrids of a sufficiently
large native comparison aperture because every finite common
multiple divides a later L_D; this does not mean K_j itself
must be a native least return length, or that instrument access
to every possible displaced source has been established.

A seam of conductor L_j anchored at s/K_j is identified
modulo displacement 1/L_j. Its distinct states are precisely
s in C_{q_j}=Z/q_j Z. Put kappa_j=K_j/K_{j-1}, an integer.
The previous seam anchor embedded in the new comparison grid
has index kappa_j s modulo q_j. This map on previous states
is well defined because kappa_j q_{j-1}=b_j q_j. Define the
marked directed transition from s to s' by deviation
    d_j=s'-kappa_j s mod q_j,
    t_j=d_j/q_j in [0,1).
Every deviation has one candidate endpoint; the complete
rival bank is all q_j choices. A restricted authenticated
bank is any declared subset of those edges, retaining
necessary labels or additional memory (see HA-02).

CVF-05's unique oriented mean-zero response between the two
sources has squared inverse-derivative cost
    A_j(s,s')=a_j^0 + v_j(d_j),
    a_j^0=(L_{j-1}^-2-L_j^-2)/12,
    v_j(d)=L_j^-2 chi(d/q_j),
    chi(t)=t(1-t).
The finite compiler of CVF-05b on a common grid (e.g. K_j
for this edge, since previous grid embeds) certifies exactly
the same cost with rational source differences and no continuum
quadrature error. Therefore a complete history gamma has
    A(gamma)= (1-L_m^-2)/12 + sum_j v_j(d_j).
Its unique zero-surplus history from a fixed initial seam
is d_j=0 for all j, provided that candidate remains legal;
this is exactly nested seam authentication. No unknown global
action theorem is used: we deliberately choose the additive
sum of prior step costs, as opposed to the squared response
between just two endpoints (which erases intermediate errors).

Two comparison choices:
- FIXED overgrid K for the whole finite experiment: q_j=K/L_j,
  kappa_j=1, reduction of previous anchor modulo q_j. This is
  the native chronology of the seam indices, not shrinking
  or relabeling a phase. Here v_j(d)=d(q_j-d)/K^2 exactly.
- MOVING overgrid K_j=q L_j for constant q: kappa_j=b_j and
  seam label obeys s'=b_j s+d mod q. This is a different
  schedule of available phase resolutions, with exact
  embedding between the comparison grids. It is a valid
  model for infinite time with the same number q of alternatives
  at every step. In particular q=2 is a half-cell rival at
  every aperture, not a new prime clock. These are auxiliary
  comparison grids, and only their conductor sequence is the
  actual DG/PC source wavefront.

A fixed finite K cannot support infinitely many strict
increases of conductor; do not pass to an infinite chain at
fixed K. Either use a triangular family of fixed-overgrid
experiments or the moving-overgrid model with embeddings.
For q_j=1 there is no distinguishable alternative at that
cut. There is no thermodynamic entropy of unobservable
duplicates of the SAME seam unless actual separate histories
are marked and counted.

Next: recover from a genuine CUCC instrument which shifted
seams and marked source labels are actually legal at each
cut; the full-rival count is a hostile upper envelope, not
evidence that those rivals occur physically.

### HA-02. Exact finite endpoint path integral with source phases
**PROVED LOCAL / Euclidean model, standard finite sums.**

Choose nonnegative inverse cost scales beta_j (units chosen
so A_j is dimensionless after multiplication), and a declared
equal counting measure on candidate marked transitions. On
each edge the Euclidean weight is exp(-beta_j A_j).
The baseline a_j^0 is independent of the seam path for fixed
conductor chain, so write
    lambda_j=beta_j/L_j^2,
    w_j(d)=exp[-lambda_j chi(d/q_j)],
    T_j(s',s)=w_j(s'-kappa_j s).
In a restricted bank set T_j(s',s)=0 on disallowed edges;
parallel genuinely marked transitions instead sum their weights
and cannot be silently quotiented. The common baseline factor
exp(-sum beta_j a_j^0) may be restored in any partition.

The relative endpoint kernel is
    Z_m(e;s0)= (T_m ... T_1)(s_m,s0)
where e=s_m-(K_m/K_0)s0 mod q_m. Expanding the matrix
multiplication adds weights of every marked legal path.
Splitting any fixed history at an intermediate complete
cut s_r gives exact sewing by summing s_r; if constraints
depend on an earlier event, the cut state must be augmented
with the necessary memory. A finite-state implementation is
only guaranteed at a fixed finite aperture/horizon. E.g.
a final parity gate depending on an earlier erased mark is
not an admissible Markov factorization on seam label alone.

For a complete-rival bank each d_j is freely chosen and
uniquely determines the next seam. The endpoint affinely
depends on all marked increments:
    e = sum_{j=1}^m kappa_{m:j} d_j mod q_m,
    kappa_{m:j}=K_m/K_j (and kappa_{m:m}=1).
Every map d mod q_j -> kappa_{m:j} d mod q_m is well defined
since kappa_{m:j} q_j=(L_m/L_j)q_m. Thus full phase
transport is the group-ring convolution of the pushforward
increment weights. In discrete Fourier form,
    Z_m(e;s0)=(1/q_m) sum_{r=0}^{q_m-1}
       exp(-2pi i r e/q_m) product_j
       [sum_{d=0}^{q_j-1} w_j(d)
             exp(2pi i r kappa_{m:j} d/q_m)].
This follows by finite root-of-unity orthogonality. It
preserves the phases including the true integer multipliers,
not a product of magnitudes or fitted independent prime
phases. Notice that independence is in relative transition
coordinates for the declared complete counting bank, not
an empirical law of arithmetic observations.

Put z_j=sum_d w_j(d)=1+R_j, with
    R_j=sum_{d=1}^{q_j-1} exp(-lambda_j chi(d/q_j)).
The free-terminal partition is product z_j and the normalized
Gibbs law is exactly the independent increments
P_j(d)=w_j(d)/z_j. For fixed endpoint it is their bridge
(conditioning on the finite sum modulo q_m). In full bank
all endpoints at final grid are reachable because the last
increment can choose the required residue. Bridge transition
probabilities can be computed by backward suffix weights:
    H_m(s)=1_{s=s_m^target},
    H_{j-1}(s)=sum_{s'} T_j(s',s) H_j(s'),
    P_bridge(s'|s)=T_j(s',s)H_j(s')/H_{j-1}(s)
where H_{j-1}>0. Telescoping gives the exact normalized
conditional path weight. This is classical conditional/transfer
matrix dynamics, not an invented quantum shortcut.

The chosen counting ensemble minimizes the free energy
sum_gamma P(gamma)sum_j beta_j A_j(gamma) - H(P)
on any nonempty finite allowed endpoint path set.
Subtract the minimal free energy -log partition and obtain
sum P log(P/P_Gibbs)>=0 (by log x<=x-1, equality iff the
probabilities agree). Thus this weights energy and entropy
in exactly one declared model. Different priors, physical
beta or nonlocal actions yield a different minimizer.
The finite product is the derived Euclidean path integral
*conditional on this ensemble*; a Lorentzian exponent
exp(i A/hbar) gives different amplitudes and no positive
probability dominance theorem. One cannot import the Gibbs
inequalities to that analytic continuation.

Next: verify actual boundary accessibility and legality,
including source-dependent multiplicities and parity gates;
no native selected BBP/Collatz probability law is assumed.

### HA-03. Endpoint energy minimum, positivity and boundary compression
**PROVED LOCAL** in the appropriate indicated bank.

#### Endpoint minimization at a common fixed comparison grid

For fixed K and constant beta>0, q_j=K/L_j decrease
strictly by integer ratios, and q_m=Q. For nonzero endpoint
displacement e mod Q, a path must have sum d_j ≡ e mod Q.
Let f_q(d)=d(q-d) for representative d in 0..q-1.
For residue r=d mod Q,
    f_q(d)>= f_Q(r) for Q|q.
Proof: among d≡r mod Q, the concave quadratic f_q is minimized
at d=r or d=q-Q+r (for r>0; for r=0 d=0 is enough).
The values exceed or equal f_Q(r) by (q-Q)r or
(q-Q)(Q-r), respectively. If q>Q and d!=0 the inequality
is strict (including r=0). Also f_Q(a)+f_Q(b)>=f_Q((a+b) mod Q):
when a+b<=Q the difference is 2ab, and when a+b>=Q apply
the same argument to complements Q-a,Q-b. Iterating yields
the lower bound
    sum_j v_j(d_j)>= e(Q-e)/K^2.
It is attained by locking all earlier stages then using d_m=e.
For strict births this is the unique minimizing path, since
each earlier nonzero increment incurs strict excess over
the projected f_Q. Thus
    min A_endpoint = (1-L_m^-2)/12 + chi(e/Q)/L_m^2.
For Q=1 the endpoint is always compatible with locking.
This statement requires the complete rival bank, equal beta
if discussing the weighted action, and the common grid.
A varying beta schedule or restricted bank can move or forbid
the optimal defect. In particular, at a prescribed off-grid
boundary the cheapest mismatch is postponed to the finest
aperture, where its absolute cost tends to zero. An arbitrary
fixed incompatible endpoint cannot have an all-locked path.

#### Positive Fourier coefficients and preferred endpoint

On C_q the normalized CVF-03 Green kernel r_q(d) is
positive definite: its Fourier coefficients are the nonnegative
eigenvalues of the inverse cycle Laplacian, zero at 0.
It satisfies chi(d/q)=2[r_q(0)-r_q(d)] exactly (constant
finite-size term cancels). Therefore
    w(d)=exp(-2 lambda r_q(0)) exp(2 lambda r_q(d)).
It has nonnegative discrete Fourier coefficients: pointwise
products of kernels with nonnegative Fourier coefficients
have nonnegative convolution coefficients, and the exponential
is a uniformly convergent sum with nonnegative Taylor weights
for lambda>=0. For q>=2, lambda>0 gives *strictly* positive
Fourier coefficients at every frequency (the n=0 constant
and n=1 Green term suffice). For lambda=0 only the zero
Fourier coefficient is nonzero; q=1 is trivial.
Normalized projected increments still have nonnegative
characteristic functions: each character of C_Q pulls back
to a character of C_{q_j}. The endpoint sum therefore has
nonnegative Fourier coefficients as a product. In particular
    1/Q <= P(e=0) <= 1,
    P(e)<=P(e=0) for every e.
If Q>1 and all lambda_j>0 then the second inequality is
strict for e!=0 (indeed positivity of all pulled-back
factors makes all Q endpoint coefficients positive).
The most likely endpoint is the aligned endpoint in this
model even if almost all histories contain phase errors.
The Euclidean path ensemble can hide them in a boundary
compression: equality of the endpoint is not legality of
every contributing history. This is not valid for arbitrary
signed/complex Lorentzian path phases or restricted banks;
the energy source and full translation-invariant branch
measure are load-bearing.

For a compatible endpoint, the all-locked path has relative
weight one and the exact posterior is
    P(lock | e=0)=1/Z_m(0;s0)
      = [product z_j]^-1 / P(e=0).
Consequently
    [product z_j]^-1 <= P(lock | e=0)
      <= min(1,Q/[product z_j]).
No assertion of independence after conditioning! In a
fixed-width final register these inequalities transfer
vanishing full-path lock probability to its endpoint bridge.
If Q grows, the factor Q must be retained; no universal
necessary bound for bridges with arbitrary growing final
register follows from this argument.

Next: compare maximal endpoint versus actual history
probabilities under the real phase source, not just a
boundary readout. Test genuine illegal phase histories that
restore their endpoint.

### HA-04. Energy-vs-entropy obstruction for the native unscaled action
**REFUTED unconditional dominance; PROVED counterexample.**

Assume strict b_j>=2, L_0=1. For every history, since
chi<=1/4,
    0<=sum_j v_j(d_j)<= (1/4) sum_j L_j^-2 <= 1/12.
Thus the ENTIRE surplus of an arbitrarily long history is
uniformly bounded in the unscaled inverse-Green action.
This is the direct consequence of earlier null-bucket
contraction. For common finite beta, all relative path
weights lie between exp(-beta/12) and 1, regardless of
history length. If beta_j are bounded above by beta_max
the same bound with beta_max holds.

In the full candidate bank there are exactly product_j q_j
different paths from a fixed s0, because increments are
independent choices. For ANY fixed terminal label there are
exactly product_{j<m} q_j, since final d_m is then unique
once earlier choices are made. Let endpoint be compatible
with the locked route. Its posterior obeys
    P(lock | e=0) <= exp(beta_max/12) / product_{j<m} q_j.
If at least two alternatives occur at every stage, this is
at most exp(beta_max/12) 2^{-(m-1)} ->0. This is true even
though the relative energy minimum is unique. Example use
the authentic strict prime-power sequence and moving
K_j=2 L_j with its exactly testable half-cell displacement;
q=2 for every j, no hypothetical clock birth. Or choose
common K=2 L_m per horizon; all q_j>=2 and fixed Q=2.
All retained candidates are hypothetical comparison histories,
not declarations of physically authenticated seam moves.
This refutes the proposed universal energy dominance for
any model admitting those rivals. If the source actually
forbids them, the bound is not applicable and the entropy
must be recalculated from legal paths.

Even scaling by L_j^2 alone (cancelling the null-bucket
factor in v_j) yields lambda_j fixed and each 2-choice
increment has relative weight exp(-lambda/4)>0.
Hence the free all-locked probability still decays
geometrically; for endpoint Q=2 the HA-03 inequality
shows the bridge all-lock probability does likewise.
Source-uniform geometric preference per activation is not
uniform exact path dominance across unbounded time.

An endpoint-minimizing or greedy local action argument
cannot overcome this entropy. A proof of universal physical
dominance requires new legal constraints, evolving stiffness
or a source-dependent measure excluding enough alternatives.

### HA-05. Sharp finite-resolution energy-entropy criterion
**PROVED LOCAL / conditional dominance theorem.**

For q_j>=2 the smallest positive phase cost in the
weighted action is at d=1 or q_j-1:
    alpha_j=lambda_j (q_j-1)/q_j^2
            = beta_j(q_j-1)/(L_j^2 q_j^2).
Use alpha_j=+infinity for q_j=1 (R_j=0). This is the
minimum *distinguishable* error cost, not the energy of
a fixed macroscopic shift. A crude energy-entropy bound is
    R_j<=(q_j-1)exp(-alpha_j).
The exact seam geometry yields a sharper dimension-free bound.

For every q>=2, alpha>=1,
    exp(-alpha) <= R <= C exp(-alpha),
    C=2/(1-exp(-1/4)).
Proof: lower bound by the first nonzero offset. For q=2
or 3 the exact multiplicity is 1 or 2 and suffices. For
q>=4 use symmetry d<->q-d and d=1..floor(q/2). Difference
from first cost:
    lambda[chi(d/q)-chi(1/q)]
      = lambda(d-1)(q-d-1)/q^2
      >= (lambda/(4q))(d-1)
      >= (alpha/4)(d-1),
since q-d-1>=q/4 for q>=4, lambda/q>=alpha.
Summing the geometric envelope gives the bound. For
alpha<1 the lower bound alone gives R>=e^-1.
This uses the actual quadratic seam distance, not arbitrary
counting entropy or a fitted gap.

Consequences for any finite complete bank:
    P_free(all locked)=product_j (1+R_j)^-1.
For compatible endpoint,
    P_bridge(all locked)>=product_j (1+R_j)^-1.
For S=sum_j R_j, the product is >=exp(-S) (because
log(1+R)<=R), so the posterior error is <=1-exp(-S)<=S.
For a triangular family of finite horizons with every alpha
large, sum_j exp(-alpha_j)->0 suffices for probability
of all-locked history to approach 1, for both free and
compatible endpoint conditions. For free law it is also
necessary: product tending to 1 forces sum log(1+R)->0,
hence supremum R->0 and sum R->0; then lower bound by
sum exp(-alpha). For arbitrary endpoint bridges no such
necessity is asserted (conditioning can forbid all rivals
at some stages). At a single fixed finite bank a canonical
sufficient design for error <=epsilon is
    all alpha_j >= max(1, log(C m/epsilon)).
This is a logarithmic history-length stiffness threshold
for the actual least distinguishable perturbation.

In an infinite compatible moving comparison chain (or
another explicit sequential model, not fixed finite K):
    P_free(lock at every stage)>0
      iff sum_j R_j<infinity
      iff sum_{j:q_j>=2} exp(-alpha_j)<infinity.
First equivalence follows from the product of normalized
independent increment probabilities. If infinitely many
R>=1 the product vanishes; for R eventually small,
log(1+R) is comparable to R. Second equivalence follows
from the bound and the lower bound when alpha<1.
Likewise P_free(nonzero d_j infinitely often)=0 iff the
same series converges, and equals 1 if it diverges:
the independent deviation indicators have event probabilities
R_j/(1+R_j), summable exactly when the same series is;
ordinary union-tail bound and the independent complementary
product prove both assertions directly. Eventual locking
almost surely does not force every past deviation to vanish.
For a sequence of finite compatible bridges with final
Q uniformly bounded, divergence of the cumulative series
forces all-lock probability to zero by HA-03. If Q grows
one must separately control Q relative to product z_j.
This equivalence is not an assertion about all infinite
conditioned bridges, which require a consistent boundary
law before any such probability can be defined.

In terms of genuine scale and comparison precision, a
sufficient stagewise schedule for summability is
    beta_j >= L_j^2 q_j^2/(q_j-1) *
              [(1+eta) log(j+1)+c], eta>0,
with c>=1 and no cost when q_j=1.
Conversely if alpha_j<=log j+C0 for all sufficiently large
strict stages with q_j>=2 then the series diverges, since
exp(-alpha_j)>=exp(-C0)/j. At fixed q the critical order of
beta is L_j^2 log j; as the resolution q increases one
also needs the factor q (because the smallest discernible
fractional displacement is 1/q, and chi near the seam is
linear, not quadratic). To ensure probability near one of
locking ALL stages rather than merely positive probability
or eventual locking, increase c so the full upper bound on
the series is small. For example taking c ->
infinity in a family of schedules makes error ->0.
This is not a claim that a natural physical beta follows
this schedule; that is exactly the missing source law.

If marked alternative multiplicity is bounded by m_j>=1
per nonzero deviation, equal locked weight one in relative
units for every state, then replace the R_j upper bound
by m_j C exp(-alpha_j). Even with history-dependent
admissibility, this bound controls the total off-lock
weight by row bounds and path expansion if a single
all-locked route remains legal. Sufficient summability is
then sum m_j exp(-alpha_j)<infinity; a term log m_j must be
paid in the stiffness. Arbitrary weights on locked and
unlocked transitions or nonlocal boundary priors require
a new comparison. Restricting the complete-rival bank
with the same weights and keeping its all-locked route
can only decrease the off-lock partition for a compatible
endpoint.

Next: authenticate a physical or operational stiffness law
that meets this threshold, or demonstrate native legality
reduces rival multiplicity more strongly. The CVF action
selects a local minimum, but neither it nor mere preservation
of the positive Green trace supplies beta_j.

### HA-05b. Two renormalizations and a finite-source stiffness compiler
**PROVED CONDITIONAL operational comparison**; no claim of native physical beta.

At comparison grid K_j=q_j L_j the raw CVF-05b leakage
is literally d(q_j-d)/K_j^2. Two plausible calibrations
of exactly that local cost are:
    beta_j=beta0 L_j^2   -> alpha_j=beta0 (q_j-1)/q_j^2;
    beta_j=beta0 K_j^2   -> alpha_j=beta0 (q_j-1).
The first is conductor-normalized, tied to the shrinking
null bucket. The second is comparison-grid normalized:
every nonzero integer source displacement retains a finite
lattice cost d(q_j-d). They are distinct, and neither is
established as the physical free energy by the inverse
Green trace alone. In particular increasing phase monitor
resolution q at fixed beta0 in the first calibration LOWERS
the smallest distinguishable error energy; in the second
it raises it. This is a discriminating experimental
consequence. At fixed q both fail infinite exact history
dominance if beta0 stays finite and all rivals remain possible.

There is nevertheless an explicit compatible finite-bank
schedule satisfying the sharp criterion with the second
calibration: choose q_j a nondecreasing power of two
with q_j-1 >= c log(j+1) + h, c>1/beta0, h>=1/beta0.
For example the smallest power of 2 above the right hand
side plus 1 makes q_{j-1}|q_j, so K_{j-1}|K_j. Use
actual L_j strict births and K_j=q_j L_j as the comparison
grids. Then
    sum_j exp(-alpha_j) <= exp(-beta0 h)
         sum_j (j+1)^(-beta0 c) < infinity.
By HA-05 this model eventually locks almost surely and gives
positive probability of every-stage locking. By increasing
h, probability of any error is arbitrarily small. For finite
horizons with common K=Q L_m, all q_j>=Q and the
grid-calibrated source cost suffices for high-probability
all-lock if beta0(Q-1)>=max(1,log(Cm/epsilon)).
These are explicit existence theorems with declared
calibration and richer comparison access, not a law selecting
that access from actual dynamics.

Equivalently if a real comparison operation paid the same
edge action n_j independent additive times with baseline
beta0, the effective beta_j=beta0 n_j. Required comparison
budget sufficient for high-probability locking at horizon m:
    n_j >= [L_j^2 q_j^2/(beta0(q_j-1))]
             max(1,log(Cm/epsilon)).
This is order L_j K_j log m for large q_j; at scale K_j
one would need order L_j log m full scans if one additive
cost unit corresponded to one chronological event. This last
interpretation is conditional; repeating an observation need
not generate independent action or reset the phase. The
equality states the number of repeated multiplicative
weight factors, not an experimentally demonstrated thermal
cost. The next falsifier is comparing actual source costs at
different monitor resolutions, rather than assume K_j^2
because it yields the desired verdict.

### HA-06. Analytic resolution limits and critical temperature-width law
**PROVED CONDITIONAL / local asymptotic theorem.**

For a single step with q->infinity, lambda fixed, the
normalized residue law with weights exp(-lambda chi(d/q))
converges weakly (Riemann sums of continuous periodic
functions) to the continuous density
    rho_lambda(t)= exp(-lambda chi(t)) /
                  integral_0^1 exp(-lambda chi(u)) du.
There is no atom at exactly locked phase, even if lambda
is large but finite. At fixed finite lambda the mass of the
exact lock is asymptotic to 1/[q integral exp(-lambda chi)].
This is a continuum *phase resolution* limit, not an
arbitrary analytic continuation of the finite endpoint
matrix along physical time. A common fixed K path integral
over finitely many stages similarly gives the appropriate
integrals when K->infinity at fixed L_j and lambda_j;
for finite stages independent relative increments and
continuous endpoint phase under the induced maps suffice.
For exact discrete endpoints, passing to conditional
densities requires an additional bridge limit; not asserted
from weak convergence alone.

There is an explicit sharp double-scaling regime.
Let q->infinity with lambda/q->a in (0,infinity). Use centered
integer labels d (choose the one Nyquist representative for
even q). For fixed nonzero signed d, eventual weight
    exp(-lambda |d|(q-|d|)/q^2) -> exp(-a |d|).
For |d|<=q/2 the weight is bounded by
exp[-(lambda/q)|d|/2] <= exp(-a |d|/4)
for all sufficiently large q. Extend by zero outside the
centered window. Dominated convergence in l1 proves convergence
of the normalized law of signed d to the two-sided geometric
law
    P(d)= [(1-exp(-a))/(1+exp(-a))] exp(-a|d|).
Exact lock probability tends to tanh(a/2).
If lambda/q->infinity it tends to one by HA-05's bound.
If lambda/q->0 it tends to zero: for any fixed finite
number of signed modes the weights all tend to one, so
the partition diverges as the window grows. Therefore
lambda proportional to q is the per-step transition scale,
not lambda constant, and the logarithmic history penalty in
HA-05 must be added for global locking. This is a precise
inverse-temperature/resolution law rather than a claim of a
bulk thermodynamic phase transition.

In the continuous density, phase displacement itself tends
to zero as lambda->infinity: writing u=lambda min(t,1-t),
the distribution of u converges to Exp(1) with equal
orientation probabilities for the two halves. Proof:
    (lambda/2) integral exp(-lambda chi(t)) dt
      = integral_0^{lambda/2} exp[-u(1-u/lambda)] du -> 1,
using domination exp(-u/2), and inserting bounded continuous
test functions of u gives the exponential law. Exact atomic
locking and small continuum phase deviation are different
events, and the order of these limits matters.

For an explicit infinite moving comparison chain with fixed
q, normalized complete increment probabilities define an
ordinary product probability on finite choices (cylinder
weights factor and extend by standard countable product
construction). The seam state itself follows the recursion
of HA-02. Exact all-lock probabilities and eventually-locked
criteria in HA-05 are meaningful there. One may choose
real anchor representatives theta_j at each stage so
theta_j-theta_{j-1} is the signed displacement of magnitude
<=1/(2 L_j); because L_j>=2^j all such histories have a
limiting angular anchor by absolute convergence even when
they have infinitely many wrong phase acts. Its existence
is not authentication of the history, just as the final
comb of CVF converges for displaced sequences. This is an
additional concrete limit showing why convergence of a
virtual field alone does not imply dominance of locked paths.

Next: recover a source-valid phase resolution versus actual
observer aperture, rather than identify q with L or send
both to infinity without specifying their relative scales.

### HA-07. Automata on a sheet: exact sewing, square anomaly and history marks
**PROVED LOCAL / countermodel.**

Represent permitted conductor/state transitions as a
directed acyclic graph, e.g. with independent forward and
reciprocal aperture labels and states on their common cut.
For a chosen topological layer order, sum over legal paths
using the local edge kernels of HA-02; more generally for a
finite lattice history with local cell factors a complete
separating boundary assignment yields a transfer sum over
the two sides by factoring independent internal labels at
fixed boundary. Any extra memory/gate crossing the cut must
be included in its state. This finite sum identity is the
qualified holographic boundary composition; a full tensor
network of lattice configurations is NOT the same object
as the path sum over monotone routes. This manuscript
explicitly constructs the latter on a chain of conductor
births and tests the stronger sheet closure in a square.
For a DAG with two alternative schedules, sum over each
legal marked schedule only if source chronology allows it.
In a complete-rival model for every schedule, with compatible
endpoints and one all-locked seam route per schedule,
if sup over schedules of product_j(1+R_j)<=1+epsilon,
then the total off-lock weight relative to total locked
weight is <=epsilon even with arbitrary nonnegative
schedule prior and path-independent baseline within each
schedule; it follows by summing the individual bounds.
This controls phase defects, not uniqueness of an activation
ordering, whose extra entropy is a different problem.

For an explicit finite sheet, let p,r be two distinct
prime channels and set L_{i,j}=p^i r^j on 0<=i<=I,
0<=j<=J. Take a common grid K multiple of L_{I,J},
q_{i,j}=K/L_{i,j}. On a horizontal or vertical edge from
an adjacent earlier corner, attach HA-01's local cost with
the corresponding b=p or r and phase comparator q at the
target. When both orders are admissible, the endpoint
partition vector obeys the exact dynamic recursion
    Z_{i,j}=T^{S}_{i,j} Z_{i-1,j}
             + T^{F}_{i,j} Z_{i,j-1},
omitting missing-boundary predecessors; Z_{0,0}=delta_s0.
Here T^S and T^F are source-local refinement transfer
matrices, not simply commuting projectors. They are named
for complementary sheet routes; the concrete lattice uses
two activated prime channels and does not claim that all
SUCC/FUCC directions correspond one-to-one to primes.
The recurrence enumerates all monotone marked routes and
phase histories by their last edge. Restoring common
baseline factor at constant beta is the same for every
route. The deterministic locked route count at the common
compatible final endpoint is binomial(I+J,I). Relative
weights of all locked routes are one; alternative phase
histories multiply the number of paths per schedule. For
fixed common K and all q>1, the earlier HA-04 comparison
applies to each schedule (same number of edges), so with
bounded beta the posterior over the union of schedules
also tends away from global phase locking as sheet
linear size grows and each route has at least two choices
per step. Conversely the sup-schedule bound above controls
defects independent of schedule entropy if each route
meets the threshold. This is a concrete finite-sheet
partition, not a claim of invariance under changing
physical foliation.

There is a sharp distinction between deterministic seam
flatness and Euclidean transfer flatness. The locked seam
maps are exactly flat on the sheet: their product is the
same scalar multiplication K_end/K_start modulo final q
regardless of the path of refinements, and with constant beta
the locked baseline telescopes. But do the full
endpoint weighted transfer matrices commute on a square?

**No, even the fully symmetric rival-bank model is not
automatically flat.** Let initial L=1, take factors 2 and
3 in either order, final L=6, choose common comparison grid
K=12. Final q=2 and intermediate q is 6 on route 2,3 vs
4 on route 3,2. This is a legitimate refinement square
in a two-parameter clock bank; only the first order is
the literal increasing divisor chronology through 2 then 3.
The alternative is a controlled reordering rival, not a
claim that source chronology has changed. Take constant beta
such that y=exp(-beta/K^2)=1/2. Since v=d(q-d)/K^2 the
step weights exactly equal y^{d(q-d)}. Project the
intermediate increments into mod 2:
    A_6=(1+2 y^8, 2 y^5+y^9),
    A_4=(1+y^4, 2 y^3),
and convolve with final weights w_2=(1,y). At y=1/2,
relative endpoint partitions:
    route (2,3): Z_0=1065/1024, Z_1=291/512;
    route (3,2): Z_0=19/16,    Z_1=25/32.
Check first route: A_6=(129/128,33/512),
Z_0=129/128+33/1024=1065/1024,
Z_1=129/256+33/512=291/512.
Second route:
A_4=(17/16,1/4), Z_0=19/16, Z_1=25/32.
(Equivalent endpoint ratios differ, computed below in probe.)
Even normalizing each route's endpoint partition does not
remove the discrepancy: in route (2,3) P(0)=1065/1647=355/549,
in route (3,2) P(0)=38/63. They are unequal. The common
baseline factor cancels in these probabilities. Direct
one-edge refinement from 1 to 6 produces still another
relative endpoint kernel (1,y), because intermediate
choices are omitted. Hence the local inverse-response
cost is not a scale-consistent heat semigroup or a flat
2D transfer connection merely by virtue of phase-locked
seam flatness. Do not collapse histories by permutation
of refinement order without adding source-derived sewing
laws/cell counterterms. This is precisely a missing
condition for a full sheet path integral.

A prospective repair is explicitly carrying schedule marks
and using their lawful ordered kernel, so no false flatness
claim is needed; another is characterizing a new effective
coarse action -log of the appropriate convolved weights
(up to an endpoint-independent normalization). This latter
is derived by integrating out intermediate source paths;
it generally differs from the original local quadratic
formula. An actual continuum sheet would need a compatible
choice of measure/action under such eliminations or a
source-specific non-flat connection with admissible
holonomy. No Lorentzian worldsheet dynamics or string
quantization is asserted here.

Next: test authentic 2/3 square chronology, prime order
and dual rail cell geometry; measure the transfer anomaly
and determine which path labels are retained by CUCC. Do
not declare covariance flatness or geometry independent
of scheduler order without a proof.

### HA-08. Ledger verdict and missing arrow

We constructed the finite cost automaton from the prior
native seam difference source, an exact endpoint-conditioned
path integral and Fourier phase packet, and a sharp conditional
energy/entropy law. The original unscaled action gives a
rigorous no-go for unrestricted global locking. The aligned
endpoint can still be uniquely preferred. True history
dominance in complete-rival banks is paid by the smallest
resolvable energy gap, with a log-history threshold and a
width penalty. A fixed-point field, preserved phase source
and minimum action cannot alone supply this stiffness.
A genuine full sheet also needs a source-derived choice of
schedule or a nontrivial sewing law: the 2/3 square is a
finite obstruction. These are productive failures, not
claims of automatic physical thermalization.

The next verdict-changing step is a source-derived restriction
or stiffness budget: from authentic forward/reciprocal
causal action determine which phase alternatives can actually
be produced, their marked path multiplicities, comparison
resolution and inverse cost scale. Verify against the
explicit entropy countermodel, the finite square anomaly,
and source-dependent phase residuals. Then test the actual
selected digit/carry or Collatz affine histories and the
completed signed Weil functional on their genuine domain,
including authentic prime powers, archimedean terms and
poles. A positive Euclidean transfer matrix/phase kernel
does not establish signed Weil positivity or RH. No
BBP/Collatz invariant sampling has been obtained.
No claim of RH -> normality. No infinite physical history
has been run.

### Provenance

- [CVF-01–07](../principia_campi_virtualis/MANUSCRIPT.md) at
  parent (especially CVF-05/05b mismatch and native compiler).
- [PC-01–08](../principia_periodi_causalis/MANUSCRIPT.md)
  and [NC](../principia_numerorum_causalium/MANUSCRIPT.md).
- [DG-111](../../2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md),
  blob a43fb90727d1f888e9d3e4a35d945255126af0cc;
  docs/CUCC.md and docs/METHOD.md read at parent.
- Finite transfer matrices, conditional Gibbs path laws,
  geometric-series tail bound, classical probability and
  Fourier convolution are standard tools; the explicit
  arithmetic seam cost, automaton realization, threshold and
  square counterexample follow by the local derivations above.
  Exact finite probes adjacent are regression receipts, not
  evidence for a universal unconditioned source claim.
