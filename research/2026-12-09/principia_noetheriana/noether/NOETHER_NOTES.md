# Noether I/II, charge-balanced carry vertices, and the retained boundary

## Provenance and contribution boundary

The October `research/2026-10-30/noether_radix_ward/NOETHER_RADIX_WARD.md`
already establishes the constrained first-order action, its global seed-shift
symmetry, the distinct conserved multiplier and seed invariants, pure-gauge
scalar phase loops, and the selected-boundary obstruction. December
`principia_causalis/CAUSAL_PATHS.md` CA-05/06 already establishes the native
conductor isometry and finite path action; CA-07 already identifies the
source rechart `g -> g + eta_n - 16 eta_(n-1)`. The all-order
`triangle_action_current/paths/CAUSAL_CARRY_ACTION.md` CP-01/02 already
retains all moment boundary charges and the exact carry transfer action.
These were read at donor commit
`35256dda697d99207bd45a22e1b4ec1116b368a1`, not silently merged into
POTESTATIS.

The extension here is an explicit off-shell Noether-II identity for that
source rechart, a continuous phase intertwiner for the actual digit/carry
tensor with the crucial radix-weighted carry leg, and a unified exact
contraction showing the remaining boundary charge. The finite diagram is a
refinement of the existing path calculus, not a new claim of a path integral.
Conclusions about selected cancellation remain unproved. The point is to use
symmetry to remove redundant descriptions without removing the selected
observable or introducing independently averaged source paths.

Primary references (classical methods, not arithmetic conclusions):

- E. Noether, *Invariant Variation Problems*, original 1918, Tavel translation,
  https://arxiv.org/abs/physics/0503066 and full text
  https://arxiv.org/html/physics/0503066v3 . The first theorem relates
  finite-dimensional continuous variational symmetries to conservation
  laws; the second relates arbitrary-function symmetries to dependencies
  among Euler expressions.
- J. E. Marsden and M. West, *Discrete mechanics and variational integrators*,
  Acta Numerica 10 (2001), 357–514, DOI
  https://doi.org/10.1017/S096249290100006X , Theorem 1.3.3; full author PDF
  https://www.cds.caltech.edu/~marsden/bib/2001/09-MaWe2001/MaWe2001.pdf .
- P. E. Hydon and E. L. Mansfield, *Extensions of Noether's Second Theorem:
  from continuous to discrete systems*, Proc. R. Soc. A 467 (2011),
  3206–3221, https://arxiv.org/abs/1103.3267 , DOI
  https://doi.org/10.1098/rspa.2011.0158 . This explicitly supplies a
  finite-difference second theorem.

## N1. What is, and is not, the conserved charge

Set `b=16` and keep the literal source

    g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2).

On a finite horizon use the real first-order constraint action

    S[R,p;A] = sum_(n=1)^N p_n (R_n-b R_(n-1)-A_n).

The physical mathematical source is the fixed background `A_n=g(n)`.
Variation in `p_n` produces the exact recurrence. Variation in interior
`R_n` gives `p_n-b p_(n+1)=0`. The global family symmetry
`delta R_n=b^n epsilon`, with fixed source, preserves the action and gives
the inherited Noether momentum `Q_n=b^n p_n`. It is conserved on the adjoint
equations. It is distinct from the actual local arithmetic charge
`pr_p(R_n/b^n)` and from the seed invariant. In particular, a conservation
statement about the adjoint momentum is not a statement that local arithmetic
charges are unchanged by the forced source.

The original boundary `R_0=0` is moved by every nonzero epsilon. Accordingly
this family symmetry is not a symmetry of the selected fixed-boundary
problem. The action is differentiable on real lifts, so invoking the discrete
Noether theorem is legitimate there. This invocation does not manufacture
an infinitesimal Lie action on the finite torsion groups themselves.

## N2. An explicit off-shell second-theorem identity

Let `(D_b R)_n=R_n-bR_(n-1)`. For arbitrary node values epsilon_n, define

    delta R=epsilon,  delta A=D_b epsilon,  delta p=0.

The constraint residual and action are unchanged off shell. Let E_R and E_A
denote Euler derivatives, allowing source variation only as a formal
covariant variation. Then

    E_R=D_b^T p,  E_A=-p,
    E_R + D_b^T E_A = 0                         (N-II)

identically, without using any equation of motion. For 1<=n<N this reads

    E_(R,n)+E_(A,n)-b E_(A,n+1)=0.

At the endpoints it reads `E_(R,0)-b E_(A,1)=0` and
`E_(R,N)+E_(A,N)=0`. These boundary terms are part of the identity.

**Fixed-source restriction.** Requiring delta A=0 forces
`epsilon_n=b^n epsilon_0`. Requiring the marked boundary to be fixed then
forces epsilon_0=0. Thus the full local gauge covariance exists on the
enlarged source/state description; it is not a license to change the source
or average over initial seeds of the original problem.

**Dynamical-source warning, with exact reason.** If the source A is varied
as an independent physical degree of freedom in this action without adding
a source action, its Euler equation is p=0. This makes the multiplier
Noether charge zero. A genuine dynamical field completion needs additional
terms and hypotheses. On a history line, D_b is surjective even with
epsilon_0=0, so every source background can be transformed to every other
one if such source changes are admitted. Gauge covariance of the family
alone therefore cannot distinguish the authentic four poles from an
arbitrary source mutation.

## N3. Exact open-boundary charge contraction

Fix a common native denominator K divisible by all reduced denominators
of g(1),...,g(N), set c_n=K g(n) integer, and let
`x_n=[K R_n]_K`. For the authentic source, K is odd, but the following finite
identity does not require b invertible. Take x_0=s and integer insertion
labels h_0,...,h_N. Define

    Z_c(s;h)=sum_(x_1,...,x_N mod K)
       product_(n=1)^N delta_K(x_n-bx_(n-1)-c_n)
       * e_K(sum_(t=0)^N h_t x_t),

where e_K(u)=exp(2pi i u/K) and delta_K is the ordinary 0/1 congruence
indicator. Every positional history except the unique driven one vanishes.

Define backward charge lines

    P_n=sum_(t=n)^N b^(t-n) h_t,
    Q=sum_(t=0)^N b^t h_t = h_0+bP_1.

Then the entire finite diagram contracts exactly to

    Z_c(s;h)=e_K(sQ + sum_(n=1)^N c_n P_n).       (N-OPEN)

The proof can be positional substitution. Alternatively expand every
delta_K as `K^-1 sum_k e_K(k residual)` and sum interior x first. The local
Fourier conservation conditions are

    h_n+k_n-b k_(n+1)=0,   h_N+k_N=0,

so k_n=-P_n. The surviving boundary charge is Q. The K factors from summing
the x vertices cancel the K^-N character normalization exactly.

Under a finite source rechart

    c'_n=c_n+epsilon_n-b epsilon_(n-1),  s'=s+epsilon_0,

the exact covariance is

    Z_(c')(s';h)=e_K(sum h_n epsilon_n) Z_c(s;h).  (N-WARD)

This is the finite-character counterpart of N-II. It follows from the
same backward charge telescoping, and is valid for all source states and
all insertions; it does not assert decay.

**Boundary test.** Haar averaging the initial residue instead gives

    K^-1 sum_s Z_c(s;h)
      = 1_[Q=0 mod K] e_K(sum c_nP_n).

For the marked source s=0, all Q sectors remain, each with unit modulus.
This is the same source-selection distinction already exhibited at all
moment orders by CP-BOUNDARY, now attached to the explicit Noether-II
identity. A gauge dressing using only the same source Wilson factor
`e_K(-sum cP)` makes the observable e_K(sQ), which is source-independent.
That dressing is valid but cannot be offered as a source-sensitive normality
test. An actual reference/probe and its charged transport must remain.

## N4. The exact carry vertex is a radix-weighted phase intertwiner

The actual grouped digit vertex is

    a_t+f_t+c_(t-1)=z_t+b c_t,

where digits a,f,z lie in 0,...,b-1 and carries lie in {0,1}. Define the
five-leg constraint tensor

    T(a,f,c_-;z,c_+)=1_[a+f+c_-=z+b c_+].

For every real theta, not just finite characters, its supported entries obey

    exp(i theta(z+b c_+)) T
      = T exp(i theta(a+f+c_-)).                (N-VERTEX)

In operator notation this says T intertwines diagonal input charges
`Q_a+Q_f+Q_c-` with output charges `Q_z+b Q_c+`. This tensor is a constraint
tensor, not an isometry after input records are discarded. The phase
covariance is nevertheless exact and differentiates to the integer charge
law. No SU(3), Yang–Mills dynamics or particle charge is implied.

For a whole word of length L and arbitrary vertex phases theta_1,...,theta_L,

    sum_t theta_t(a_t+f_t-z_t)
      = -theta_1 c_0 + b theta_L c_L
        + sum_(t=1)^(L-1)(b theta_t-theta_(t+1))c_t.  (N-CARRY)

Only when theta_(t+1)=b theta_t do the interior carry legs cancel. With
theta_t=b^(t-1)theta this is precisely the packed integer addition rule.
For independent local vertex rotations the edge defects and endpoint flux
must be retained or transformed covariantly. Setting all carry weights to
one incorrectly deletes the radix scaling and fails whenever an outgoing
carry is nonzero.

For any source-constrained finite distribution over valid words, its full
characteristic function obeys the local differential Ward equation

    (partial_(lambda_a_t)+partial_(lambda_f_t)
      +partial_(lambda_c_(t-1))-partial_(lambda_z_t)
      -b partial_(lambda_c_t)) Z = 0.

The identity holds for arbitrary such weights, including actual empirical
clock samples, and therefore does not select those weights. At fixed a,f
and initial carry, the allowed z,c history is unique. Introducing independently
sampled internal carries or independent per-clock marginals changes the
diagram, even though each surviving vertex may satisfy its own charge law.

## N5. Conservation and local phase covariance allow maximal interaction

Noether constraints do not by themselves upper-bound the effective number
of cross-place gates. On two M-level registers consider

    U|a,c>=e_M(ac)|a,c>.

It commutes with every diagonal charge rotation on either register, and thus
with each local charge generator and their sum. Applied to the uniform
product input it creates

    |Psi>=M^-1 sum_(a,c) e_M(ac)|a,c>.

Character orthogonality gives reduced density I/M and entanglement log M.
Hence exact charge conservation, even separately at each register, is
compatible with unbounded interaction entanglement as M grows. This is a
declared countermodel to inferring a complexity upper bound from symmetry
alone; it does not claim that the actual BBP carry implements this gate.

Likewise in base 16, uniform a with f=0 gives uniform z, while the valid
complement f=[-a]_16 with its actual carry gives z=0. Both obey precisely
N-VERTEX and N-CARRY. Thus the unpaid arithmetic issue is the signed joint
source law and its boundary, not a missing vertex charge-conservation rule.

## N6. Optional row/column-gauge diagnostic

For unit phases F_ij in the selected clock rectangle, the four-corner
quantity `F_ij F_kl conjugate(F_il F_kj)` is invariant under row and column
rephasings. Its mean squared defect from one is

    E = mean_(i,k,j,l)|F_ij F_kl-F_il F_kj|^2
      = 2(1-Tr rho_row^2),

where rho_row is the reduced density of the normalized matrix phase state.
Choose an anchor row/column minimizing average defect. The phase outer
product `F_i,j0 F_i0,j / F_i0,j0` then approximates F in normalized Frobenius
norm at most sqrt(E), giving the inherited-primary bound

    |mean A_ij F_ij| <= sqrt(delta_B)+sqrt(E).

This is a diagnostic, often vacuous, and not a selected estimate. For the
literal terminal complement `F(t)=e(h w/b^t)` with t=1+iH+j the elementary
plaquette is exactly

    F_ij F_(i+1,j+1)/(F_(i+1,j)F_(i,j+1))
      = F_(i+1,j+1)^((b^H-1)(b-1)).

It is a row/column interaction invariant, not intrinsic spacetime curvature.
Counter-transforming A is required when rephasing F in a signed pairing.
The actual and locked histories can have comparable singular spectra but
opposite aligned overlaps, so the surviving proof target is the signed
diagram amplitude after these Ward redundancies are removed.

## Validation

`noether_audit.py` executed with Python integer/Fraction arithmetic. Receipt
records 90 off-shell identities, 12 action covariance cases, 45 exhaustive
position contractions, 45 separately enumerated Fourier contractions, 42
literal source contractions and 42 source gauge checks through n=64,
588 digit vertices, 40 packed boundary and 40 local Ward tests, 16 charged
positive/locked controls, and 493 exact Fourier orthogonality checks for
the interaction countermodel. Mutations rejected: reversed source sign in
12 cases, omitted radix carry weight in 294 cases, initial-boundary Haar
replacement in 3 cases. These are correlated code/derivation checks, not
independent reasoners, universal verification, or evidence for normality.
