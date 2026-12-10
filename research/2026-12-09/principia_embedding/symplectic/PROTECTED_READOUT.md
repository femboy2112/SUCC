# Protected source coordinates and reciprocal reaction

**Status: proved within declared canonical models.** These results distinguish
a source-authenticated readout from a dynamically isolated physical subsystem.
They do not identify a canonical generator with physical energy or derive GR.

The observer O, talisman T and remaining carrier R are separate systems in
the declared product model. O's reconstruction is a coordinate of O. This
product assumption is explicit; it is not claimed for every constrained gauge
theory. All statements below are local on smooth connected product charts
unless a global domain is stated.

## Provenance and the genuinely new edge

The classical cotangent lift preserves the canonical one-form; see Ana Cannas
da Silva, [Lectures on Symplectic Geometry, section 2.4](https://math.mit.edu/classes/18.157/S2012/lecturesonsymplecticgeometryanacannas.pdf).
The repository already contains the exact source-only step
`(x,p)->(16x+r(n),p/16)` and its canonical action, AQC-06/08 in
[action_quantum_carrier](../../../2026-10-31/action_quantum_carrier/PROOFS.md),
and its chosen time-one Hamiltonian interpolation in
[realized_path_dynamics](../../../2026-10-31/realized_path_dynamics/PROOFS.md).
The constrained-action adjoint and its seed-boundary restriction are NWR-01
in [noether_radix_ward](../../../2026-10-30/noether_radix_ward/NOETHER_RADIX_WARD.md).
The parent's all-order flux is CP-01/02 in
[CAUSAL_CARRY_ACTION.md](../../triangle_action_current/paths/CAUSAL_CARRY_ACTION.md).

Those are inherited ingredients. The new application is a coupled O/T/R
readout construction, an exact rank law for reciprocal reaction, and a
source-faithful identification of the parent's boundary flux with both seed
sensitivity and the reaction on the source's conjugate variable. The energy
obstruction states why this construction alone cannot finish the GR argument.

## SR-01. Full canonical autonomy forbids one-way interaction

Let `M=M_T x M_Z`, where Z includes O and R, with product symplectic form
`omega=omega_T+omega_Z`. Let a smooth symplectic diffeomorphism have the form

    F(z_T,z_Z)=(f(z_T), h(z_T,z_Z)).

Thus the *entire canonical T state*, including its conjugate variables, is
autonomous. Then `h` is locally independent of `z_T`; the map splits into
two independent symplectic maps.

**Proof.** In symplectic coordinates the derivative is
`D F=[[A,0],[B,C]]`. Its invertibility makes A and C invertible. The off-diagonal
block of `DF^T diag(J_T,J_Z) DF=diag(J_T,J_Z)` is `B^T J_Z C=0`.
Since `J_Z C` is invertible, B=0. The remaining diagonal identities make f
and h symplectic. Connected product slices remove the local integration
ambiguity. The assertion is about autonomy on an open full phase-space
domain, not a single preparation or a constrained submanifold.

The continuous Hamiltonian version has the same boundary. If Hamilton's
equations for all canonical T coordinates depend only on T for every state
in a connected product domain, the T gradient of H is independent of Z.
Mixed derivatives vanish, so `H=H_T+H_Z+constant` locally and the Z equations
are independent of T too. External drives, dissipative reduced equations and
noncanonical constrained models are outside these hypotheses.

## SR-02. Protected configuration readout admits a reciprocal completion

The weaker property required by an authenticated arithmetic readout can
hold. Let t be the T configuration coordinate, z all O/R configurations, and
let

    t'=f(t),              z'=psi(t,z)

be a configuration diffeomorphism. Write
`A=D_t f`, `B=D_t psi`, `C=D_z psi`. Both A and C are invertible. The unique
fiber-linear lift preserving the canonical one-form is

    p_z'=C^(-T) p_z,
    p_t'=A^(-T)(p_t-B^T p_z').                    (SR-LIFT)

Indeed `p_t' dt'+p_z' dz'=p_t dt+p_z dz` gives exactly these two equations.
Taking an exterior derivative proves symplecticity, including when A,B,C
depend on configuration. One may construct other symplectic lifts with
additional closed one-form translations; uniqueness here deliberately
requires a fiber-linear, canonical-one-form-preserving lift.

The source *coordinate* t is unchanged by the observer state, while its
conjugate variable pays the readout reaction. At fixed configurations,

    D_(p_z) p_t' = -A^(-T) B^T C^(-T),
    rank(D_(p_z) p_t')=rank(B).                   (SR-RANK)

Thus every independent infinitesimal source direction used by the O/R
configuration update has a reciprocal conjugate-reaction direction. This
is a rank identity, not a universal energy lower bound. Numerical gains
depend on chosen coordinate and momentum units, and a special preparation
can have zero kick despite a nonzero coupling.

### An exact three-sector BBP readout

Use configuration coordinates `(t,o,r)` and a prescribed source increment g:

    t'=b t+g,
    o'=o+lambda t+mu r,
    r'=c r+d,                 b c != 0.

Then the exact reciprocal variables are

    p_t'=(p_t-lambda p_o)/b,
    p_o'=p_o,
    p_r'=(p_r-mu p_o)/c.                         (SR-THREE)

Choose b=16 and
`g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)]`.
The selected T coordinate follows precisely `R_0=0` and the original
recurrence, for every observer and R preparation. O nevertheless records
both T and R, and both conjugate variables carry the required reaction.
The R coordinate exists whether or not `mu` is zero. Setting `mu=0` makes
that coupling blind; it does not delete R from the carrier.

Deleting a reciprocal momentum kick while retaining its readout shear
breaks symplecticity. For a pure `o'=o+lambda t` shear, keeping p_t unchanged
adds `lambda dt wedge dp_o` to the pulled-back symplectic form. This is the
exact mutation receipt. No independent fourth sector is needed for this
canonical bookkeeping: the conjugate variables belong to the same systems.

## SR-03. Source flux is the reaction to learning an initial seed

Fix finite L, radix b>=2, prescribed real g_1,...,g_L, and real coefficients
c_0,...,c_L. Let

    x_n(s)=b x_(n-1)(s)+g_n,       x_0(s)=s,
    O_L(s)=sum_(n=0)^L c_n x_n(s),
    Q=sum_(n=0)^L c_n b^n.

Implement this record by a canonical O-pointer shear at each clock, followed
by the canonical source propagation before the next clock. The readout shear
at n is `o->o+c_n x_n`, `p_x->p_x-c_n p_o`; p_o is constant. If p_x^in is
the momentum *before* the n=0 readout and p_x^out is after the n=L readout,

    partial_s O_L=Q,
    b^L p_x^out=p_x^in-p_o Q.                    (SR-FLUX)

**Proof.** The first identity follows from `partial_s x_n=b^n`.
At a propagation p_x is divided by b; at readout n it loses c_n p_o.
Multiplying the final equation by b^L makes the n-th kick exactly
`-c_n p_o b^n`. Summing proves the second identity.

For a signed moment in CP-01, c_n is the forward-minus-conjugate occupation
number, so Q is exactly the parent's integer boundary flux. The two meanings
are now linked by a declared instrument: Q measures sensitivity to the
initial source coordinate and the rescaled reciprocal source-momentum kick.
This interpretation does not replace the actual source seed with a random
physical state or postulate a measurable force in the arithmetic carrier.

### Retarded trajectory, adjoint readout and the neutral carry

Define a finite backward *sensitivity calculation*, not an advanced physical
evolution, by

    zeta_(L+1)=0,
    zeta_n=c_n+b zeta_(n+1),         n=L,...,0.

Then zeta_0=Q and direct finite summation gives

    O_L(s)=Q s+sum_(j=1)^L zeta_j g_j,
    partial_(g_j) O_L=zeta_j.                     (SR-RESPONSE)

For Q=0, let `u_n=-zeta_(n+1)`, `u_(-1)=u_L=0`. Then
`c_n=b u_n-u_(n-1)`, exactly CP-03's neutral carry field, and
`O_L=-sum_(n<L)u_n g_(n+1)`. This is the same signed source action, now
obtained by differentiating the actually retained readout. For open Q the
adjoint construction instead has incoming value `u_(-1)=-Q`; it must not
be confused with CP-01's incoming-zero Euclidean carry representation,
which also retains emitted digits.

Example: `c=(b,-b-1,1)` has Q=0 but `O_2=g_2-g_1`, usually nonzero. The
scaled source-momentum kick cancels while the record detects a source
difference. Neutrality therefore means insensitivity to the seed in this
observable, not absence of all source information.

With integer c_n and a fixed integer harmonic h!=0, the character is
`e(h O_L(s))=e(h P)e(h Qs)`. At s=0 all Q sectors remain. Integrating a
uniform seed kills Q!=0 by character orthogonality. SR-FLUX supplies a
conjugate-reaction meaning to this inherited boundary distinction; it does
not prove cancellation in the actual selected sum.

## SR-04. A universal cotangent completion does not supply positive energy

Let q be configurations and let a smooth canonical Hamiltonian H(q,p)
on `U x R^m` reproduce the prescribed first-order velocity `qdot=v(q)`
for **every** momentum p. Then

    partial_p H=v(q)  =>  H(q,p)=p dot v(q)+V(q).

If v(q_*) is nonzero at even one configuration, H is unbounded below on
that full momentum fiber: take `p=-a v(q_*)`, a->infinity. Thus no globally
lower-bounded canonical Hamiltonian on unrestricted momenta can reproduce
a nonzero fixed configuration velocity independent of every momentum.

The usual cotangent Hamiltonian `H=p dot v` realizes the configuration
flow and gives `pdot=-(Dv)^T p`. Its linearity is both its universality
and its physical limitation. Restricting momenta, adding constraints,
using a positive-energy model only on selected preparations, or introducing
an open-system limit are different hypotheses and are not ruled out.
Time-dependent authentic source increments also require explicit clock/work
accounting before asserting energy conservation. A clock can belong to R;
this does not determine its physical action.

This is the remaining source-to-GR gate: a canonical readout construction
must not be promoted to a positive physical stress tensor without an
independently justified constitutive model and normalization.

## Ledger and next probe

| Claim | State | Boundary |
| --- | --- | --- |
| SR-01 full canonical autonomy forces decoupling | PROVED LOCAL | Product symplectic model, full open phase-space domain |
| SR-02 protected readout and reciprocal rank identity | PROVED LOCAL application of classical cotangent lift | Added conjugate variables; no energy calibration |
| SR-03 flux = seed sensitivity = scaled pointer reaction | PROVED LOCAL source specialization | Exact finite readout; selected seed retained |
| Neutral carry equals negative future sensitivity | PROVED LOCAL transport of inherited identities | Neutral sector; open-sector endpoint differs |
| SR-04 fixed velocity on unrestricted momenta forbids lower-bounded H | PROVED LOCAL obstruction | Does not cover constrained or preparation-restricted realizations |
| Canonical completion proves full GR or pi normality | UNVERIFIED | Positive source-derived matter and signed-current bound absent |

The next discriminator is a source-derived, physically calibrated action
that preserves the authenticated T readout while accounting for its reaction
and produces the required gravitational equations. Separately, any claimed
normality estimate must control the selected boundary sum, not merely the
neutral sensitivity sector.

`probe.py` checks exact generic linear and nonlinear symplectic lifts,
reaction-rank fixtures, deleted-kick mutations, source-faithful pointer
histories, adjoint/carry identities and the energy obstruction. Its finite
receipt supplements these proofs; it is not a universal-proof certificate.
The nonlinear fixture has `o'=o+lambda t^2+mu r` and
`r'=c r+nu o+d`; its declared domain additionally requires
`c-mu nu!=0`. The singular equality is rejected explicitly, rather than
treated as a valid cotangent diffeomorphism.
