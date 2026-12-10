# An all-order causal carry action with the boundary flux retained

**Status:** PROVED LOCAL finite identities and a uniform paper inequality;
finite implementation checks are in `carry_action_probe.py`. The actual
zero-seed signed current and base-16 normality of pi remain OPEN.

This is an additive extension of the exact path calculus at
`9e61c4f724dad640d4f0995f168385ee68168d43`. It does not replace the native
conductor isometries or introduce a new Hamiltonian. It compiles arbitrary
orders of their signed readouts into an integer carry field, and keeps the
boundary sectors which a Haar-seed calculation would remove.

## 1. Provenance and the exact question

The October Noether packet already proved the constrained source action,
pure-gauge scalar holonomy, the first 17-factor radix resonance and the first
balanced 34th-moment correction. The `count_out` packet already isolated its
positive source defect. Those are calibrations here, not new results:

- [NWR-01--09](../../../2026-10-30/noether_radix_ward/NOETHER_RADIX_WARD.md).
- [CQ-03/04](../../../2026-10-30/count_out/COUNTING_QUOTIENT.md).
- [CA-05/06](../../principia_causalis/CAUSAL_PATHS.md): native isometry and
  ordered finite character action.
- [PI-01--05](../../principia_influence/paths/INFLUENCE_AND_MEMORY.md): doubled
  influence, selected commutator and exact retarded memory, including the
  hidden-initial term.
- Read-only sibling #783, commit
  `cb46296c49670990eadbfa1249b7b3167e8915b8`,
  `research/2026-12-09/principia_horizontis/PATHS.md`, HO-05/06: full binary
  plus odd precision and multitime insertions.

**Hole contract.** Can one retain every source phase and the selected boundary
at arbitrary moment order, rather than enumerate a few neutral resonances?
If so, which quantitative information does closing the boundary discard?
The proposed finite transfer action answers the first question. A carry-mass
bound answers the second for slowly varying sources. It supplies a new
all-order instrument and a limitation theorem, not a signed cancellation
theorem. None of the results below claims world-literature priority.

## 2. Definitions

Fix an integer radix b>=2, a finite clock interval n=0,...,L, real source
increments g_1,...,g_L, a specified anchor z, and an integer harmonic h!=0.
Let

    x_0(s)=z+s,
    x_n(s)=b*x_(n-1)(s)+g_n,
    x_n^0=x_n(0),
    W(s)=sum_(n=0)^L e(h*x_n(s)),   e(t)=exp(2*pi*i*t).

Thus x_n(s)=x_n^0+b^n*s. The comparison variable s is explicitly a changed
initial preparation. The selected preparation is s=0. For an actual BBP
window beginning at clock B, set z=R_B(0), L=B-1 and

    g_j=15*r(B+j),
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

The anchor R_B(0) is computed from the literal original zero seed; it is not
chosen to fit a target phase. These conventions use R=15U, so the factor 15
in the forcing must not be dropped.

For nonnegative integers p,q, expanding W^p*conj(W)^q selects occupation
vectors a_n,z_n>=0 with sum a_n=p and sum z_n=q. To avoid confusing the
occupation z_n with the scalar anchor z, write c_n=a_n-z_n. The coefficient
of this pair of multisets is

    w(a,z)=p!*q! / product_n(a_n!*z_n!) > 0.

Its seed charge and source phase are

    Q=sum_n c_n*b^n,
    P=sum_n c_n*x_n^0.

Its contribution is w(a,z)*e(h*P)*e(h*Q*s). These are actual signed
closed-time readouts: p forward and q conjugate insertions. The insertions
are an observable, not new random source trajectories.

## 3. CP-01: Euclidean carry coordinates retain every flux sector

Set u_(-1)=0 and, successively for n=0,...,L, uniquely define integers
u_n and digits d_n in {0,...,b-1} by

    c_n+u_(n-1)=d_n+b*u_n.                         (CP-CARRY)

Euclidean division is essential for negative c_n. A negative total charge
generally has a nonzero negative terminal carry; it must not be thrown away.
Summing CP-CARRY after multiplication by b^n gives exactly

    Q=sum_(n=0)^L d_n*b^n + b^(L+1)*u_L.           (CP-FLUX)

Set g_(L+1)=0 only as an endpoint notation. Discrete summation by parts using
x_(n+1)^0=b*x_n^0+g_(n+1) gives the exact source action

    P=sum_(n=0)^L d_n*x_n^0
       -sum_(n=0)^(L-1) u_n*g_(n+1)
       +b*u_L*x_L^0.                              (CP-ACTION)

**Proof.** Substitute c_n=d_n+b*u_n-u_(n-1). In the phase sum, all interior
u_n coefficients are b*x_n^0-x_(n+1)^0=-g_(n+1); the last one is b*x_L^0.
The initial term is zero because u_(-1)=0. The flux identity is the same
telescoping with x_n=b^n. Both formulas hold for every occupation vector,
with no averaging or asymptotic approximation.

The carry register is bounded uniformly in the number of clocks:

    -ceil(q/(b-1)) <= u_n <= ceil(p/(b-1)).         (CP-REGISTER)

For example, the lower bound -M is invariant under floor((u+c)/b) when
q<=(b-1)M and c>=-q; the upper bound follows similarly. These are safe
bounds, not asserted minimal bounds for each budget.

The field u is an auxiliary coordinate of a signed moment expansion. It is
not the actual emitted digit/carry of R_n, and it is not a new physical
particle. Its coupling to the actual source is nevertheless explicit:
the local interior action is -u_n*g_(n+1).

## 4. CP-02: an exact transfer action, including the selected zero boundary

Introduce budget variables X,Y and a Laurent boundary variable Z. For
old carry v and new carry u, define the finite, budget-truncated matrix

    T_n(v,u) = sum X^a*Y^c/(a!*c!)
       * Z^(d*b^n) * e(h*(d*x_n^0-u*g_(n+1))),

where the sum has 0<=a<=p, 0<=c<=q and d=v+a-c-b*u in {0,...,b-1}.
Terms exceeding X-degree p or Y-degree q are discarded. The last edge uses
g_(L+1)=0. Define the terminal vector

    v_L(u)=Z^(u*b^(L+1))*e(h*b*u*x_L^0).

Let e_0 select incoming carry zero. Then the identity of finite Laurent
polynomials is

    F_(p,q)(Z)
      = p!*q! * [X^p Y^q] e_0 T_0 T_1 ... T_L v_L
      = sum_Q C_Q Z^Q,                            (CP-TRANSFER)

where

    C_Q=sum_(a,z:charge Q) w(a,z)*e(h*P).

Evaluating the polynomial at Z=e(h*s) yields exactly W(s)^p*conj(W(s))^q.
In particular,

    selected s=0:       W(0)^p*conj(W(0))^q = sum_Q C_Q,
    Haar seed average:  integral W(s)^p*conj(W(s))^q ds = C_0. (CP-BOUNDARY)

The latter equality follows from integer character orthogonality, h!=0.
**Coefficient extraction is not substitution Z=0:** the polynomial may have
negative powers. The two boundary prescriptions in CP-BOUNDARY are distinct.

**Proof.** Each factor picks the occupancies at one clock and records their
unique Euclidean carry transition. The product of factorial weights produces
the multiset coefficient. CP-FLUX and CP-ACTION supply the exponent of Z and
the phase. Conversely every occupation pair yields exactly one matrix path,
so no histories are duplicated or missing. Splitting the matrix product at
any clock composes the exact finite action, with the intermediate carry and
remaining budgets retained.

**Complexity boundary.** The carry register and budget indices are finite
at fixed p,q. Evaluated complex transfer matrices can be contracted without
listing the exponentially large integer charge range. If all separate C_Q
are requested, their number and their exact coefficient representation may
grow; the theorem does not promise polynomial bit complexity. Rational source
denominators and phase precision also have costs. Computing W directly is
often much cheaper. The transfer action's value is its explicit source and
boundary bookkeeping, not a claimed computational speedup.

### An exact calibration that catches boundary deletion

Take b=16, L=3, z=0 and every g_j=0. At the selected seed s=0, W=4, so
|W|^2=16. The zero-charge sector contains only the four diagonal clock pairs,
so its Haar-seed value is 4. Replacing the open boundary sector sum by C_0
has changed 16 into 4 while keeping every individual unit path intensity.
This is an exact negative control, not a counterexample to pi normality.

## 5. CP-03: neutral moment paths have a paid carry-mass budget

Now take p=q=k>=1. For a neutral path Q=0, CP-FLUX and
0<=sum d_n*b^n<b^(L+1) force

    d_n=0 for every n,    u_L=0.

Consequently

    c_n=b*u_n-u_(n-1),
    sum_n u_n=0,
    (b-1)*sum_n |u_n| <= sum_n |c_n| <= 2k.       (CP-BUDGET)

**Proof.** Sum c_n over n, use sum c_n=k-k=0 and the two zero endpoints;
the result is (b-1)sum u_n=0. The reverse triangle inequality gives

    sum |b*u_n-u_(n-1)|
      >= b*sum|u_n|-sum|u_(n-1)|
      = (b-1)*sum|u_n|.

The occupation masses give the final 2k. In particular the sum of positive
carries and the absolute sum of negative carries are each at most k/(b-1).

The neutral source action therefore satisfies, for L>=1,

    |P| = |sum_(n=0)^(L-1) u_n*g_(n+1)|
        <= k*osc(g)/(b-1),                       (CP-RANGE)
    osc(g)=max_(1<=j<=L) g_j-min_(1<=j<=L) g_j.

To see this, subtract the midpoint of the source range from every g_j;
sum u_n=0 cancels that midpoint, and use CP-BUDGET. If L=0, take osc=0;
every neutral phase is already zero. The bound is on the unwrapped phase,
not an inference from a small fractional representative.

### CP-03a. The sharp integer carry budget

The preceding bound has a stronger integer form. Define, for k>=1,

    K_b(k)=max(0, floor((k-2)/(b-1))).

For every neutral balanced path, its positive and negative carry masses
are equal and obey

    M=sum_n max(u_n,0)=sum_n max(-u_n,0) <= K_b(k),
    |P| <= K_b(k)*osc(g).                         (CP-SHARP)

**Proof.** Put u_(-1)=u_L=0 and define the reverse-triangle slack

    E_n=|b*u_n-u_(n-1)|-b*|u_n|+|u_(n-1)| >= 0.

If the path is nonzero, sum u_n=0 implies the presence of both positive
and negative carries. A finite positive run must have an exit from
u_(n-1)>0 to u_n<=0, where E_n=2*|u_(n-1)|>=2. Likewise a negative run
has an exit to a nonnegative value, again contributing at least 2. These
are distinct exits. All other slacks are nonnegative, so

    sum |c_n| >= (b-1)*sum |u_n|+4
               = 2*(b-1)*M+4.

Since sum |c_n|<=2k, integer M is at most floor((k-2)/(b-1)). The zero
path has M=0 and is covered by the displayed maximum. Subtracting the
midpoint of the source range again proves the action bound.

**Sharpness with interval length free.** For any m>=1, take m consecutive
carries +1, then m consecutive carries -1, then the terminal carry 0.
The positive and negative masses are each m. With
c_n=b*u_n-u_(n-1), both occupation totals are

    k_min=(b-1)*m+2,

and the slack is exactly 4. Take a_n=max(c_n,0), z_n=max(-c_n,0).
Adding the same nonnegative occupation at one clock on both branches raises
both totals without changing c or u. For every k with K_b(k)=m, exactly
k-k_min such common occupations make M=K_b(k). To attain the action bound
as well, choose g_(n+1)=g_max where u_n>0 and g_min where u_n<0.
Then |P|=m*(g_max-g_min). This proves optimality over all finite interval
lengths and real source arrays, not necessarily on a specified short window
or on the literal BBP source. The moment inequality below is improved by
this result; its complete averaged constant is not asserted sharp.

### Recovery of prior Ward results

For unbalanced moments, the same calculation gives
(b-1)sum u_n=p-q. Thus a neutral sector is empty unless p-q is divisible
by b-1. For balanced k<=b, CP-SHARP gives K_b(k)=0 and hence c=0;
this recovers the previously proved radix collision theorem. At k=b+1
the first nontrivial neutral fields have
one +1 and one -1 carry, yielding g_j-g_i with weights b+1 for adjacent
injection times and (b+1)^2 for separated times. For b=16 these are the
already known weights 17 and 289. The all-order transfer and CP-BUDGET do
not stop at this first pair; the probe checks larger budgets as well.

## 6. CP-04: a uniform all-order source-range inequality

Define the unnormalized or identically normalized balanced moments

    M_g(2k)=integral_0^1 |W(s)|^(2k) ds,
    M_0(2k)=integral_0^1 |sum_(n=0)^L e(h*b^n*s)|^(2k) ds.

M_0 is strictly positive and includes **all** unforced radix collisions.
It is not an independent-phase or Gaussian approximation at growing k.
For every finite L, every real forcing and every integer k>=1,

    0 <= 1-M_g(2k)/M_0(2k)
      <= min(1, 2*pi^2*h^2*K_b(k)^2*osc(g)^2)
      <= min(1, 2*pi^2*h^2*k^2*osc(g)^2/(b-1)^2). (CP-STIFFNESS)

**Proof.** The neutral-sector expansion has the same positive multiset
weights for every forcing. Pair (a,z) with (z,a); their phases are opposites.
Hence

    M_0-M_g = sum_(neutral occupations) w(a,z)
                   *[1-cos(2*pi*h*P)] >= 0.

The sum of all these weights is exactly M_0. Apply
1-cos t<=t^2/2 and CP-SHARP; CP-RANGE gives the simpler final bound.
Finally M_g>=0 by its integral definition, giving the optional upper bound 1.
This proves every quantifier; no finite scan is
used to lift the statement.

The null control is any constant source g_j=g: sum u_n=0 makes every neutral
phase exactly zero, so M_g=M_0 for all k. A varying source can give a strict
defect; it cannot exceed the explicitly paid range bound. This sharpens the
old first-resonance bookkeeping into a statement at unrestricted order.

### CP-05: specialization to the literal four-pole late shell

The original positive Laplace source has
0<r(n)<=15/(8n-7)^2. For completeness, its numerator is
Q(x)=2(1-e^(-3x))+(1-e^(-4x))+(1-e^(-5x))<=15x; integrate
e^(-(8n-7)x)Q(x) over x>0. This keeps all original signed poles before the
positive bound is applied.

On the B-clock shell R_B,...,R_(2B-1), b=16 and
g_j=15r(B+j), 1<=j<=B-1, so for B>=2

    osc(g) <= 225/(8B+1)^2.

CP-STIFFNESS gives the completely explicit all-order estimate

    0 <= 1-M_B,g(2k)/M_B,0(2k)
       <= min(1, 101250*pi^2*h^2*K_16(k)^2/(8B+1)^4)
       <= min(1, 450*pi^2*h^2*k^2/(8B+1)^4).      (CP-BBP)

Thus for fixed nonzero h and **any** integer schedule k(B)=o(B^2), the ratio
of these two seed-ensemble moments tends to one. The moments need not be
small, and their comparison is not a statement about their selected value
at s=0. This result means that increasing the equal-order Haar moment through
this regime still sees nearly the unforced lattice moment on a late window.
It does not imply that all source information disappears: the exact finite
correction remains computable, and source-sensitive unbalanced or normalized
defect observables are different instruments.

## 7. What this buys for the path and particle-field questions

There is now an exact, all-order chronological field representation with:

- occupation insertions on both conjugate branches;
- a bounded integer carry register at each fixed order;
- the actual signed source coupling -u_n*g_(n+1);
- emitted radix digits and an explicitly retained terminal carry;
- a boundary flux prescription that differentiates the selected zero seed
  from a seed ensemble.

This is a finite oscillatory path sum, with normalization derived from
multinomial counting. No positive path probability or physical Planck
constant is inserted. It is a useful precise version of a hidden internal
field producing an observed scalar. The internal field here is a combinatorial
coordinate of source-preserving interference, not a gluon, Higgs field,
or newly identified physical interaction. Adding an independent mediator
would require a separate action and a proof that it reproduces CP-TRANSFER.

Feynman--Vernon's original work motivates retaining an external system's
effect as an influence functional after elimination. The finite identities
here are proved directly and do not inherit a quantum physical interpretation
from that analogy. [Caltech's author record](https://authors.library.caltech.edu/records/x858p-sg795)
identifies the original 1963 paper and its 2000 reprint. Accessed 2026-12-09.

The exact remaining arithmetic lamp is the open-flux sector sum
sum_Q C_Q at the literal selected boundary, or the already identified selected
commutator in PI-02/IC-optimized. CP-STIFFNESS controls C_0's source response.
It supplies no bound on the missing Q!=0 contributions. Any proposed
path-integral cancellation must state which boundary sectors it estimates
and survive the 16-versus-4 boundary-deletion control.

## 8. Claim ledger and validation boundary

| Claim | Earned state | Support and limit |
| --- | --- | --- |
| CP-01 carry action and every boundary flux | PROVED LOCAL | Exact telescoping, all finite occupancies; implementation replay |
| CP-02 arbitrary-order transfer and boundary prescriptions | PROVED LOCAL | Bijective occupation/path expansion; no speedup or continuum claim |
| CP-03 neutral carry-mass and source-range bounds, with sharp integer refinement | PROVED LOCAL | Integer budget and two-exit slack proof; exact attaining families, no independence assumption |
| CP-04 all-order moment ratio bound | PROVED LOCAL | Positive counting weights, paired phases, elementary cosine bound |
| CP-05 authentic late-shell bound, k=o(B^2) | PROVED LOCAL | Original four-pole source bound plus CP-04; comparison ensemble only |
| First 17-factor / 34th-moment resonance | INHERITED | NWR-07/08 and CQ-03/04; recovered as calibration |
| Replacing the selected boundary-sector sum by its neutral sector preserves the selected observable | REFUTED AS A GENERAL IMPLICATION | Exact selected 16 versus neutral 4 control |
| Selected BBP signed current tends to zero | OPEN | No bound on the full boundary-flux sum supplied here |

The probe compares exact Fraction phase dictionaries from the transfer action
with a separate multiset enumeration, including actual four-pole rational
windows. Its mutations are also reduced in a prime cyclotomic field before
being declared detected. Floating moment-defect values are diagnostics only.
The paper arguments above carry the all-order and asymptotic claims.
Same-model implementations are not independent mathematical referees.
Repository-wide validation is reported by the parent packet separately.
