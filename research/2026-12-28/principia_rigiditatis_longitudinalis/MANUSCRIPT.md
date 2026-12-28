# PRINCIPIA RIGIDITATIS LONGITUDINALIS
## Integer subdivision, native longitudinal Ward identity, and harmonic rank debt

2026-12-28 · OPERATION TALISMAN round 5 · research, not a proof of normality.

Parent: TC / draft #1167, `fbda07ca03e58a9967eef2e5f2a38ba52803e3d5`.
Dependencies: OT-01–08, RE-01–06, MT-01–06, TC-01–07; the existing
Gamma causal/future inverse lanes and Talisman full solenoid lift, not
new freely chosen state variables. [Campaign](../../../docs/ascensio/OPERATION_TALISMAN.md).
No main merge. All comparisons explicitly carry origin and chronology.

### 0. User's proposed geometry and typed boundary

The J*0 idea: between integer atoms, the observer pays a computational
address rather than assuming an independent continuous object is an
integer. One rigorous realization here is the inverse diagram of
radix cells: integer address j at depth d denotes
[j/16^d,(j+1)/16^d); the maps to shallower cells are integer division,
and child addresses are 16j+e, e=0,...,15. The intervals are exact
rational enclosures. In FinSet use W_d={0,...,16^d-1}, with prefix morphisms
W_(d+1)->W_d, j->floor(j/16); these are NOT homomorphisms
of the cyclic groups. In Set (also in compact Hausdorff
spaces, with W_d discrete), the inverse limit has the universal
property that every compatible family of maps into W_d factors
uniquely through the space of infinite digit addresses. The endpoint
evaluation sum e_i/16^i mod 1 is continuous and surjective. Its
kernel equivalence identifies exactly equal evaluated addresses
(in particular the terminating/recurring-15 and circle seams).
The induced quotient is homeomorphic to the circle by compactness
and the Hausdorff target. This is an inverse limit construction,
not the arrival of an observer at infinite elapsed computation.
The radix seam is not an erased integer winding; the unwrapped source,
integer endpoint and completion carry of MT-03 remain available.

This gives a categorical-first finite-address refinement diagram,
with affine integer transition maps, not a proof that physical time
is computation or that irrational numbers are discretely quantized.
The ordinary density of the rationals means there is no minimum
positive rational separation without a chosen finite address budget.
Euler's constant gamma appears below as a *rank-renormalization*
constant, not as a quantization rule for irrational values (even its
irrationality is not known). The precise negative-one/positive-two
zeta coupling belongs to the circle Green kernel.

### 1. RL-01 — exact return-affine transport (PROVED)

Use exactly OT's zero-seeded U_0=0, U_n=16U_(n-1)+r(n), where
r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2). On I_X=[a,b],
N=b-a+1, keep D,Q,L=D/Q, the bank, Z_n=D U_n, its winding,
bank remainder and unwrapped complementary quotient. Use every
marked edge (n,n+h), n in [a,b-h], h<=H. Define the **unwrapped**
gap g_(n,h)=U_(n+h)-U_n. For the next internal edge,

    g_(n+1,h) = 16 g_(n,h) + delta_(n,h),
    delta_(n,h) = r(n+h+1)-r(n+1).

All four signed lane differences are retained, before any projection.
In the TC/AO-2 upper reference V_n=U_n+r(n+1)/15, the same
identity is Delta_h V_(n+1)=16 Delta_h V_n - Delta_h G_n,
G_n=(r(n+1)-r(n+2))/15. These are the forward and reverse
Gamma equations with the original boundary marks; the return
edge packet TC-03 pays the Q-overflow separately. This is
an exact identity on the literal rational tape, not a continuum
approximation. Any alternative entry following the same forces
also satisfies it.

OT-06 gives -r'(t) between 15/(32t^3) and 15/(4t^3), t>=2.
Consequently delta is negative, and

    15h/[32(b+1)^3] <= |delta_(n,h)| <= 15h/(4a^3).

For z_n={U_n+T_n}, T_n=sum_(j>=1)16^-j r(n+j),
the completed gap transport is exactly multiplication by 16
modulo 1. The tail **difference**, not just the tail itself,
satisfies |T_(n+h)-T_n|<=h/(4a^3), by summing the derivative
upper bound against sum 16^-j=1/15. Thus replacement of a raw
gap by the completed gap at the same start costs at most
mh/(8a^3) in the tent observable K_m(x)=max(0,1-(m/2)||x||_T).
It does not replace raw states in the proof; it pays their comparison.

### 2. RL-02 — native zeta Green kernel (PROVED)

Take B(x)=B_2({x})={x}^2-{x}+1/6. Integrating by parts gives
Fourier coefficient 1/(2 pi^2 k^2) for k!=0 and zero mean.
Thus (-1/2)d^2B/dx^2=delta_0-1 distributionally,
precisely the mean-zero SUCC circle Green function.
Its diagonal value satisfies the classical Bernoulli zeta identities

    B(0) = zeta(2)/pi^2 = 1/6 = -2 zeta(-1).

Here zeta(-1) is the analytically continued value, NOT a sum
of positive integer costs. For m>=4 and s=2/m,

    K_m(x) = s + [2B(x)-B(x+s)-B(x-s)]/(2s).

Proof: compute on the intervals bounded by 0,+/-s modulo 1;
or Fourier-expand, whose nonzero coefficient is
s*[sin(pi k s)/(pi k s)]^2. The exact polynomial computation
also verifies all boundary values. In particular no inequality is
obtained just by using a finite diagonal Green trace.

From Fourier coefficients, or the Bernoulli polynomial multiplication
formula,

    sum_(j=0)^15 B((x+j)/16) = B(x)/16.

The affine inverse-branch operation on integer addresses therefore
acts on this Green kernel by a rigorous factor, rather than by an
assumed Lorentz or quantum geometry. The zeta coupling is native to
the pressure observable itself.

### 3. RL-03 — all-branch longitudinal pressure Ward identity (PROVED)

The 16 inverse-branch tents are disjoint in their positive supports
for m>=4. The exact subdivision (including seams) is

    K_m(16x+delta)
      = sum_(j=0)^15 K_(16m)(x-(j-delta)/16).

Proof: the distance of 16x+delta to the nearest integer is 16
times the minimal circle distance of x to one of the translated
16 branch centers. At most one summand is positive; both sides
vanish at the endpoint of each support.

For *fixed* X,H and the same unaltered starts, set

    P_(m,H) = (1/N) sum_(h<=H) sum_(n=a)^(b-h) K_m(g_(n,h)),
    P^j_(16m,H) = (1/N) sum_(h<=H) sum_(n=a)^(b-h)
                                     K_(16m)(g_(n,h)-j/16).

The pressure from TC is P_(m,H), and P^0_(16m,H)=P_(16m,H).
Lifted branch index j is an integer address; retain all sixteen,
not just the branch whose return is near zero. Talisman primary
and complement retain their full Gram phases: for a prime subset
S, total e(k g) = e(k Delta A_S) e(k Delta C_S), and the alias
translation multiplies by e(-kj/16). Changing S transfers common
phase between the two Gram entries exactly as TC-05, not the
total or its branch index.

Define E_m=sum_j P^j_(16m,H)-P_(m,H). Compare the two sums on
internal pairs using RL-01 and the Lipschitz constant m/2 of K_m.
Each lag loses one endpoint and gains one, costing at most 1/N.
Summing h gives the deterministic, all-start bound

    |E_m| <= H/N + 15 m H(H+1)/(16 a^3).                 (1)

For completed gaps the detuning is identically zero and the
bound becomes H/N. For the comparison of raw and completed
pressures the analogous bound is m H(H+1)/(16a^3).
No independently sampled phases, and no averaging over entries.

Let A_m=P^0_(16m,H)-(1/16)sum_j P^j_(16m,H) be the signed
zero-channel excess. Then

    P_(16m,H) = P_(m,H)/16 + A_m + E_m/16.             (2)

This is a finite longitudinal conservation law with a precisely
bounded frame displacement, not yet longitudinal exhaustion.
The signed excess need not be positive. In particular controlling
only transverse origin transport cannot force A_m to vanish.

Fourier expression (absolutely convergent for each finite scale):
write c_k(t)=(2/t)[sin(2 pi k/t)/(2 pi k/t)]^2 with c_0=2/t,
and S_k=(1/N)sum_(h<=H)sum_n e(k g_(n,h)).
Root-of-unity orthogonality selects k divisible by 16 in the
branch mean, hence exactly

    A_m = sum_(k:16 does not divide k) c_k(16m) S_k.    (3)

For k and -k the terms conjugate. This is the signed
nonmultiple-of-16 character defect, not independent new
statistical data. TC-05 supplies the paid Fourier truncation
tail at aperture 16m (bound <=16m H/(pi^2 K) for the individual
tent sum and the nonmultiple subseries).

### 4. RL-04 — forcing exhaustion on the prescribed ladder (PROVED);
### selected zero-alias exhaustion (OPEN)

Write M=M_X=16^d; hold H=H_X=floor(M^(1-eta/2)) fixed for the
ENTIRE internal ladder, eta in (0,1). Do not change clocks,
prime bank, interval, or independently choose a new entry at
each depth. Iterating (2) from m=16 gives

    P_(M,H) = 16^(1-d) P_(16,H)
              + sum_(j=1)^(d-1) 16^(j+1-d) A_(16^j)
              + (1/16)sum_(j=1)^(d-1) 16^(j+1-d) E_(16^j).

The base <=16H/M ->0. The error sum is bounded by a convergent
geometric factor times H/N+O(M H^2/a^3)=o(1), since a,N
are of order X and M<=X^(2/5). This genuinely exhausts the
**native affine detuning and causal endpoint error**, uniformly
for all the same-tape entries; no redaction of carry is made.
All of the unresolved pressure is therefore the signed sum

    L_(X,eta)=sum_(j=1)^(d-1) 16^(j+1-d) A_(16^j).      (RL-04*)

One has P_(M,H)=L_(X,eta)+o(1). The pinned sufficient gate
TC-07 is equivalent to L_(X,eta)->0 for each fixed eta.
By TC-04, that would imply OT-08. This is not claimed
necessary for OT-08 itself. Nonnegative pressure implies
liminf L>=0, not an upper bound. Earlier levels cannot be
dismissed merely because the weights decay: |A_m|<=H,
so truncating more than log_16 H + omega(1) old levels is
a valid uniform estimate, whereas a fixed depth cutoff is not.
Do not substitute a bound on the longitudinal Ward error for
a bound on the signed spectral excess.

### 5. RL-05 — Euler–Mascheroni as causal rank regularization (PROVED)

Here the native charge has an *equivalent* harmonic formulation,
not just a sufficient pressure condition. Use the raw M-cell
fibers from OT, and retain true chronology; within each cell,
order visits by n, and give them ordinal rank i=1,...,c.
For distinct visits n,m define the exact arithmetic bank weight

    w(n,m)= (1/W) sum_(p:L_p does not divide m-n) log p.

It is the MT-01 retained weight, not an assumed random
prime label. The self-charge is excluded in these pairs and
restored in the earlier fiber charge when used. Set

    R_X = (1/(2N)) sum_(n!=m, same cell)
                     w(n,m)/|rank(n)-rank(m)|.

With w replaced by 1, this is exactly

    R_X^0 = (1/N) sum_cells c (H_c-1),

since sum_(1<=i<j<=c) 1/(j-i)=c H_c-c.
Here H_c=sum_(k=1)^c 1/k. The MT-01 all-lag bound
1-epsilon_X<=w<=1 and epsilon_X log N=o(1) give
0<=R_X^0-R_X<=epsilon_X R_X^0=o(1).
For harmonic numbers, 0<=H_c-log c-gamma<=1/c
by elementary integral comparison. With at most M occupied
cells and M/N->0, obtain the exact leading asymptotic

    R_X = log(N/M) + D_KL(p_X || unif_M) + gamma - 1 + o(1).   (4)

The error is between -epsilon_X R_X^0 and M/N.
MT-02 already sandwiches B_X against D_KL to O(1).
Thus the original OT-08, at the UNCHANGED aperture, is
equivalent to

    [R_X - log(N/M) - gamma + 1]/log M -> 0.          (RL-05*)

That is an exact meaning for a logarithmically
renormalized longitudinal stress, not a numerical claim
that gamma measures an irrational unit. The rank is a causal
ordinal within a fiber, not elapsed time. Define the real
chronological energy C_X by replacing the rank separation
with |n-m| in the same sum. The nonnegative stretch
S_X=R_X-C_X records precisely what was lost by compressing
unequal return gaps. No bound on C_X alone controls R_X.

Similarly replacing rank separation by its square
gives Q_X<=sum_(k>=1)k^-2=zeta(2), exactly for all fibers and
bank weights. This finite square-energy bound cannot estimate
the first moment uniformly: a single collapsed fiber of size N
has R_X^0=H_N-1 growing logarithmically while Q_X^0<=zeta(2).
The square trace (and the Green kernel's zeta(-1) identity)
are genuine arithmetic constraints, but do not preclude reuse
of ordered return paths. A claim of exhaustion from the
finite trace would have thrown away this longitudinal debt.

### 6. RL-06 — hostile discriminators (PROVED CONSTRUCTIONS;
### FINITE OBSERVATIONS in receipt)

(A) Use RE-04's historically legal changed-entry lock at
aperture 16M and H_lock=floor(X/8), not newly fabricated
forcing. It remains within 1/(16M) of a marked integer
on the controlled starts, so all edge gaps there have
K_(16M)>=1/2 for h<=H_X. Its zero alias pressure is at
least ((H_lock+1)H_X-H_X(H_X+1)/2)/(2N), growing with
H_X. It has the SAME literal four signed forces, same
bank, paid historical conductor, same entry winding,
zero transverse stress and the same bound (1). It follows
that some weighted longitudinal excess must remain substantial
on this family; the Ward law itself cannot exclude it.
These are differently chosen entries as X varies, not one
global fixed alternative seed, certainly not the authentic
zero-seeded source. A single-row +Q mutation preserves
the prime marks but produces two exact force violations.
The code detects both. This separates genuine literal
transport from merely bank-compatible transport.

(B) Pressure exhaustion is stronger than just marginal
entropy control on general address tapes. At d, take a
cyclic 16-ary de Bruijn word of order d, length M=16^d.
Split the cycle into blocks of length L=16^floor(d/2) and
duplicate each block consecutively; total period 2M.
Couple each interior d-word occurrence to its source
de Bruijn position; at most (d-1)/L of starts lie within
d-1 positions of a seam, so TV of the new empirical
word law from uniform <=(d-1)/L. Entropy deficit is at
most h_2(t)+t log(M-1) for this TV bound t (for small d
use the trivial log M bound if needed). Thus normalized
deficit ->0. Each interior start of a first copy has an
identical d-word at lag L in the second copy, with
K_M>=1/2. Pressure for H>=L is >=(1-(d-1)/L)/4 per
period. Repeating the period to fill N>>M, discarding
only the final incomplete period and boundary pairs,
preserves these asymptotics. The prescribed H_X>=L
for any fixed eta in (0,1) eventually. This gives a
scale-selected family of ordinary digit tapes, not a
fixed BBP source or a counterexample to OT-08.
It refutes inferring short-return exhaustion merely
from uniform moving-depth marginals on arbitrary tapes.
In particular, if a direct RL-05* upper bound can be
proved, it need not pay the stronger RL-04*.

### 7. Pinned verdict and next discriminating probe

The TARGET remains OT-08, not a new normality campaign.
RL-05* is equivalent to it; RL-04* is sufficient via TC.
The trajectory in user language: integer operations produce
a compatible refinement of the between-integer address
space; all alias channels are carried; the source's
smooth differential forces and chart-boundary errors are
exhausted. But a conserved phase may repeatedly re-enter
the same longitudinal branch. The harmonic rank defect
accounts for exactly this repeated occupancy. No estimate
above links the total *selected* nonmultiple-of-16 spectral
defect / normalized rank debt to the already realized origin
with the required upper bound. The J*0 mark guarantees a
unique authentic tape, not an upper bound on that tape's
spectral concentration.

Next: bound the signed nonmultiple-of-16 character sum on the
fixed origin via a discriminator involving source history,
not just finite continuation. Alternatively prove a direct
rank-debt bound by controlling long repeated visits on the
original global chronology without requiring short-return
Poisson statistics. For a proposed estimate, first test
same-literal-force reset, isolated phase mutation, and
duplicated-block controls. If it uses only local Ward
identities and total Green trace the lock is decisive against
it. If it uses global zero origin, state how its quantitative
bound depends on the actual complete source (not a uniqueness
claim), and exhibit a uniform estimate on the prescribed X
sequence. No averaging over a freely chosen origin.

Claim ledger:
- Disclosed/PROVED: RL-01–03, RL-04 forcing remainder, RL-05
  harmonic equivalence, RL-06 constructions within their domains.
- Observed: exact finite probe cases, conservative bank and
  explicit integer weights; no infinite sample claim.
- Refuted: longitudinal upper bound from just same-force
  local affine conservation, transverse stress, or finite
  square-rank/Green trace; marginal entropy alone implies
  pressure exhaustion for arbitrary scale-selected tapes.
- OPEN: RL-04* selected alias bound, RL-05*/OT-08.
  Pi normality remains open. No physical GR/QM or gamma
  quantization claim.

Reproduction: see VALIDATION.md and SHA256SUMS. Finite local
mirror of the relevant parent files, not a full-repository
build; remote parent and artifact hashes are checked separately.
