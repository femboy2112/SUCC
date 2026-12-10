# PRINCIPIA EMBEDDING: three embedded sectors and the price of observation

**Research state:** proved statements within explicit models, exact symbolic
and finite controls, and an open source-to-gravity/arithmetic boundary.
This packet does not assert full GR, a gravitational holographic law, or
normality of pi. No claim of worldwide mathematical priority is made.

Direct parent: draft #786, `048920ba0355d5bbef4f283d35471b1eaef06540`.
The work is additive to that parent. Read-only donors #784
(`003f389870eb606c5c99d8d2fd41063d40c6d54f`) and #785
(`f007b8ef67b5088decd32c7872850cf1664a81cb`) were inspected for overlap;
they are separate branches, not silently merged ancestors.

## 1. The user's clarification fixes the ontology

There are three material sectors in the proposed organization:

| Sector | Actual content | Where its representation belongs |
| --- | --- | --- |
| O, observer | Embedded observing system, acquisition mechanisms, memory and reconstruction | The reconstructed model is part of O |
| T, talisman | Authenticated source grammar, original seed, legal readouts, and any declared physical implementation/reaction variables | A protected source coordinate need not be the complete T state |
| R, remaining carrier | All actual embedded systems other than O and T | They continue to exist whether O can observe them or not |

An observer-relative encoding of R is an output of the O--R coupling. It is
not a new independently energized external world, and it is not the definition
of R. In an interacting field model, one action includes the three sectors and
their mutual interaction terms. Assigning the interaction energy among the
three is additional bookkeeping; the total stress is the physical source in
the declared Einstein model. A sector can contain many fields.

This makes an operational sense of local presentation precise. Gravitational
holography requires an additional relation between geometric area and physical
information capacity. A limited readout or a finite observer memory alone does
not establish that relation. Bousso's
[holographic-principle review](https://arxiv.org/abs/hep-th/0203101) discusses
area bounds and light-sheets; Jacobson's
[equation-of-state derivation](https://arxiv.org/abs/gr-qc/9504004) assumes
horizon-area entropy, the Clausius relation and the relevant local horizon
temperature. The repository already records that conditional route in
OGS-07 of [operational_gr_source_action](../../2026-11-14/operational_gr_source_action/RESEARCH.md).
Those physical inputs are not inferred from a change of vocabulary here.

## 2. Strongest gravity result: the obvious stationary matter repair fails

The full proof is [THREE_SECTOR_GRAVITY.md](gravity/THREE_SECTOR_GRAVITY.md),
TG-04--05. This extends the parent's vacuum circle-lift obstruction to
arbitrary positive-kinetic scalar matter arranged in O/T/R, including
arbitrary mutual potentials and a nonaffine circle radius.

Take the declared stationary spacelike-circle ansatz

\[
 ds_3^2=-f(x)dt^2+f(x)^{-1}dx^2+
       \Phi(x)^2[d\theta+b(x)dt]^2,
 \qquad \phi_i=\phi_i(x),\quad \Phi>0.
\]

The target kinetic metric `H_ij` is positive definite, the fields are neutral
and circle invariant, and `kappa>0`. The field equations force

\[
 \Phi''=-\kappa\Phi H_{ij}\phi_i'\phi_j'\le0,
 \qquad
 2f\Phi''+f'\Phi'-f''\Phi=-\frac{2q^2}{\Phi^3},
 \qquad q=\Phi^3b'=\text{constant}.
\]

The second identity eliminates **every scalar potential**, including O/T/R
interaction terms. At a regular nonextremal horizon with `f=0`, `f'>0`,
`f''<0`, and a positive smooth radius, it makes the radius slope negative:

\[
 \frac{\Phi'_H}{\Phi_H}
 =\frac{f''_H-2q^2/\Phi_H^4}{f'_H}<0.
\]

Concavity then bounds the coordinate interval on which the radius can stay
positive by

\[
 L_* = \frac{f'_H}{-f''_H+2q^2/\Phi_H^4}.
\]

For the inherited Oily Gamma-limit base, with grade `r>=2`,

\[
 f'_H=2(2r-1),\qquad
 f''_H=-16r(r-1)(2r-1),\qquad
 L_*\le\frac1{8r(r-1)}.
\]

Its actual exterior has unbounded x. Therefore this stationary scalar
circle-lift class cannot complete that full exterior. The bound is in the
declared dimensionless radial coordinate, not proper distance or lifetime.
Loss of positive radius is not automatically a curvature singularity.

This does not exclude dynamic fields, winding/charged matter, nonminimal
couplings, other fibers, four-dimensional completions or the grade-active
ambient Hessian metric. It does exclude the attempt to fix this particular
stationary circle lift merely by adding arbitrary canonical scalar potentials.
Controls include a charged vacuum solution, a nonaffine regular-horizon scalar
solution with the opposite curvature sign, and a genuinely interacting
three-field positive-potential solution outside the horizon hypotheses.

TG-01--03 separately rederive the classical three-sector stress law. With
`U=sum_i V_i+W`, sector Euler expressions `E_i=Box phi_i-V_i'-W_i` obey

\[
 \nabla^a T^{\rm total}_{ab}=\sum_i E_i\nabla_b\phi_i.
\]

Freezing a varying talisman at its uncoupled equation while retaining W
leaves the residual `-W_T d phi_T`. The mechanism enforcing that source must
be included in T or R if it carries the missing stress. An Einstein equation
cannot absorb that unaccounted divergence.

## 3. Protected source coordinates can coexist with reciprocal reaction

[PROTECTED_READOUT.md](symplectic/PROTECTED_READOUT.md) distinguishes two
different autonomy requirements.

**Complete canonical autonomy.** On a product symplectic phase space, if the
entire T state evolves independently of O/R under a symplectic diffeomorphism,
then O/R also evolve independently of T. The triangular Jacobian's
off-diagonal symplectic identity forces the readout derivative to vanish.
This applies on a full open phase-space domain, not just one preparation.

**Protected configuration only.** For a configuration diffeomorphism

\[
 t'=f(t),\qquad z'=\psi(t,z),\qquad
 A=D_tf,\ B=D_t\psi,\ C=D_z\psi,
\]

the classical cotangent completion is

\[
 p_z'=C^{-T}p_z,\qquad
 p_t'=A^{-T}(p_t-B^Tp_z').
\]

The source coordinate is still autonomous. Its conjugate variables retain
the reciprocal reaction, with exact rank `rank(D_(p_z)p_t')=rank B`.
The explicit three-sector update

\[
 t'=16t+g_n,\quad o'=o+\lambda t+\mu r,\quad r'=cr+d
\]

with `c!=0` has

\[
 p_t'=(p_t-\lambda p_o)/16,\quad p_o'=p_o,
 \quad p_r'=(p_r-\mu p_o)/c.
\]

For the original `g_n` and `t_0=0`, the authenticated source is preserved
exactly. Deleting either reaction while retaining its readout shear fails
symplecticity. A special zero-momentum preparation can have zero kick; there
is no universal energy-price assertion.

### The carry flux now has a precise observer meaning

For `x_n(s)=b x_(n-1)(s)+g_n`, `x_0(s)=s`, and a signed record
`O_L=sum c_n x_n`, let `Q=sum c_n b^n`. The canonical pointer gives

\[
 \partial_s O_L=Q,
 \qquad b^L p_x^{\rm out}=p_x^{\rm in}-p_oQ.
\]

Thus the parent's boundary flux is both initial-seed sensitivity and the
rescaled conjugate reaction of this declared instrument. In the neutral
sector its backward sensitivity is exactly the negative future carry field,
with both endpoint conditions retained. Neutrality can coexist with a
nonzero source-difference record. At the actual seed zero all flux sectors
remain; averaging a seed would select a different boundary problem.

The canonical construction still has an energy obstruction: demanding
`qdot=v(q)` for every unrestricted momentum forces
`H(q,p)=p dot v(q)+V(q)`. If v is nonzero anywhere, this H is unbounded below
on that momentum fiber. A physically normalized matter action therefore
requires more than a universal cotangent lift.

## 4. What an embedded observer acquires, merges, and still cannot see

[CAUSAL_INTERFACE_BALANCE.md](observation/CAUSAL_INTERFACE_BALANCE.md)
treats causal affine readouts and adaptive interventions over a finite field.
For each feasible transcript h, initial states form
`{x:H_h x=b_h}`, and the actual current remainder is `Phi_h x+a_h`.
Put

\[
 N_h=\ker H_h,\quad K_h=N_h\cap\ker\Phi_h,
 \quad U_h=\Phi_hN_h.
\]

The exact branchwise balance is

\[
 \boxed{d=\operatorname{rank}H_h+\dim K_h+\dim U_h.}
\]

Its terms are acquired transcript distinctions, initial distinctions absent
from both the transcript and modeled current R, and still-hidden current R
distinctions. For a read C followed by intervention A,

\[
 \dim U_h=
 \operatorname{rank}(C|_{U_h})
 +\dim(\ker A\cap U_h\cap\ker C)
 +\dim A(U_h\cap\ker C).
\]

A reset can remove current ambiguity without acquiring any original-state
information. In a complete reversible carrier the apparently merged
distinction must survive somewhere. The actual retained observer register,
not an uncounted history of all its former states, determines its capacity.

For a uniform d-symbol initial comparison family, an initially fixed observer,
a fixed complete T state, and an injective complete carrier map,

\[
 H(R_n\mid O_n,T)=d\log q-H(O_n\mid T).
\]

If only a source coordinate tau is protected and T also has a varying
reaction register Z that starts in a fixed state, the correct identity instead is

\[
 H(R_n\mid O_n,\tau)=d\log q-H(O_n\mid\tau)
                         -H(Z_n\mid O_n,R_n,\tau).
\]

This is the information counterpart of the cotangent reaction. Freezing the
entire T state and protecting its readout are materially different premises.
The weighting is an explicit comparison family of R states; no source-seed
ensemble or thermodynamic entropy identification is introduced.

## 5. An unconditional arithmetic bound for a specified observer interface

[OBSERVER_CURRENT.md](arithmetic/OBSERVER_CURRENT.md) uses the actual
zero-seeded BBP 3--5 primary phase `A_h` and its literal complement `F_h`.
The observer reads low primary digits with period

\[
 T_{\rm low}=3^{\max(0,\ell_3-1)}5^{\max(0,\ell_5-1)}.
\]

Within each of M recorded operating intervals it has at most s internal
states, one time-homogeneous transition rule, and no fresh external input
except those digits. Its transient plus eventual period is at most
`s T_low`. The inherited RV-06 lag estimate therefore implies, for fixed
nonzero harmonic and sufficiently large B,

\[
 a_B:=\|\mathbb E(A_h\mid O)\|_2^2
 \le\delta_B:=\min\left(1,
      \frac{2MsT_{\rm low}}B+C_hM B^{-1/6}\log(2B)\right).
\]

Every actual intervention interval is paid, even when chosen from the data.
A hidden clock or per-tick fresh mode does not qualify as a one-state
autonomous observer. The probability here is uniform sampling of the actual
B clocks. It is not averaging the arithmetic initial condition.

The result composes elementary eventual periodicity with the repository's
existing arithmetic clock projection. It does not claim the underlying
projection inequality as a new theorem. Its new scope is the entire realized
finite-state encoding, without preselecting the eventual cycle or output table.

With `eta_O=F_h-E(F_h|O)`, the parent's prescribed smooth-window current obeys

\[
 \widetilde W_{B,w}(h)=\mathcal I^{(2)}_{B,w}(\eta_O)
 +O_{h,w}\left(V(w)\sqrt{\delta_B}
     +B^{-2/15}\log^{4/15}(2B)+\frac{\log(2B)}B\right).
\]

The incoming window, terminal-depth orientation, signed double displacement,
source and support restrictions remain unchanged. The observer's encoded
part is paid uniformly. Its unresolved signed current remains open.

For any observation partition a sharp complementary inequality is

\[
 |\mathbb E(A_hF_h)|
 \le\sqrt{a_B(1-r_B)}+\sqrt{(1-a_B)r_B},
 \qquad r_B=\|F_h-\mathbb E(F_h|O)\|_2^2.
\]

Thus persistent selected correlation of size eta, together with `a_B->0`,
forces `r_B>=eta^2-o(1)`. This is an inverse constraint on what the observer
has failed to encode; it does not prove the actual complement is reconstructible
within the budget. The changed-complement lock `F=conj(A)` still gives unit
correlation and passes through the residual exactly as it must.

## 6. Claim ledger, validation and next constructive targets

| Result | Earned status | Boundary still unpaid |
| --- | --- | --- |
| TG-05 finite-radius obstruction | PROVED conditional extension of the circle frontier | Dynamic/source-derived matter outside this stationary scalar class |
| TG-01--03 stress exchange and frozen-source residual | CLASSICAL identities, explicit specialization and controls | Physical coupling law and energy normalization |
| SR-01--03 readout/reaction and carry-flux identification | PROVED within product canonical models | Source-to-physical-state correspondence |
| SR-04 unrestricted-momentum obstruction | PROVED in its stated canonical class | Constrained or preparation-specific positive-energy realization |
| OI-01--05 adaptive distinction and memory balances | PROVED finite-model statements | Actual interface, noise stability and physical capacity-to-area map |
| EO-01--03 finite-state arithmetic encoding bound | PROVED paper deduction using pinned RV/WC estimates | Selected complementary residual estimate |
| EO-04 encoding/correlation deficit | CLASSICAL Hilbert inequality with sharp source application | A useful admissible approximation theorem for the literal complement |
| Full GR, gravitational holography, or pi normality | OPEN / not established | Each requires the separate missing source-specific theorem |

The [initial contracts](HOLE_CONTRACTS.md) record the targets and falsifiers.
[VALIDATION.md](VALIDATION.md) records the actual commands, controls, review
corrections, required repository gates and reproducibility boundary.
The manifest pins every new artifact except itself.

The gravity priority is now a source-authenticated **dynamical** matter model
with retained reaction, a physically justified energy normalization and full
field equations. Merely assigning a desired Einstein tensor the name of a
source does not construct that model. The arithmetic priority is an analytic
bound on the residual current or an actual complement approximation within
the proved observer budget. These are separate mathematical obligations.

Parallel agents derived the gravity, observation and arithmetic modules;
root derived the symplectic/source module, checked the inherited arithmetic
inputs and audited the joins. Cross-reviews and exact replays are recorded.
These are same-model collaborators sharing repository provenance, not blind
external witnesses, Lean proofs or evidence of physical particle fields.
