# QS-01–08 — vacuum heat on the native base, exactly

Conventions. Signature (−,+). Native base of CJ-01 (#829): for integer r ≥ 2,

    c = r(r−1),  h = r − 1/2,  h² − c = 1/4,  D = y² − c,
    dx/dy = √D / y,  F(x) = 2(y(x) − h),  g₂ = −F dt² + F⁻¹ dx².

Primes are x-derivatives. F' = 2y/√D, F'' = −2cy/D², R = −F'' = 2cy/D² > 0. Tortoise ds = dx/F,
u = t − s, v = t + s, g₂ = −F du dv. Horizon y = h (x = 0), surface gravity κ_H = F'(0)/2 = 2h, matching
Pontis PO-07 (β_H = π/h). ħ is an independent calibration. "Field" means one real massless scalar on the
two-dimensional base; N such fields multiply every stress by N. Nothing below uses digits of π.

## QS-01. The stress of every static thermal state (CLASSICAL formula, re-derived)

For any static lapse F and any κ_s ≥ 0 put

    T_uv = (ħ/96π) F F'',
    T_uu = T_vv = (ħ/96π)(F F'' − F'²/2) + ħ κ_s²/(48π).

Then T^a_a = ħR/(24π) and ∇^a T_ab = 0. Proof. In conformal gauge the trace fixes T_uv = −(F/4)T^a_a.
Conservation is ∂_s T_uu = F ∂_s(T_uv/F) = (ħ/96π) F² F''', so T_uu = (ħ/96π)∫F F''' dx, and
∫F F''' dx = F F'' − F'²/2 + const. A static, time-symmetric state has one constant; a thermal state at
Killing temperature κ_s/2π contributes πT²/12 = κ_s²/(48π) per chirality. ∎ This is the
Christensen–Fulling / Davies–Fulling–Unruh result; the probe re-derives both identities for arbitrary F
and reproduces the three textbook Schwarzschild values as a convention control. κ_s = 0 is the static
(Boulware) vacuum.

Horizon lemma. Let N_κ = F F'' − F'²/2 + 2κ_s². Then N_κ' = F F'''. At a simple zero of F with
F' = 2κ_H: N_κ = 2(κ_s² − κ_H²) + O(F²). So T_uu/F², the flux seen in a frame regular across the future
horizon, is finite iff κ_s = κ_H. For any smooth F. ∎

## QS-02. Closed form on the native base (PROVED LOCAL)

On the native base the unique horizon-regular static thermal state has κ_s = 2h and

    T_uu = T_vv = (ħc/48π) · F² (y² + 2hy + c) / D²,
    T_uv = −(ħc/48π) · y F / D².

Proof. 96πT_uu/ħ = 8h² − 2y²/D − 4cy(y−h)/D² = (2c/D²)[4D² − D − 2y² + 2hy], using 8h² − 2 = 8c, and

    4D² − D − 2y² + 2hy = (y − h)² (4y² + 8hy + 4c).  ∎

Consequences, all exact:

* Regularity is manifest: T_uu/F² = (ħc/48π)(y² + 2hy + c)/D² is smooth and positive at y = h, with value
  ħc(3h² + c)/(3π).
* Radial null energy is nonnegative and strictly below its asymptote on the whole exterior:

      (y − h)²(y² + 2hy + c) − D² = −(3y² − 2hy − c)/4 < 0  for y ≥ h,

  so 0 ≤ T_uu < ħc/(12π). (3y² − 2hy − c equals 1/4 at y = h and is increasing.)
* Every other static thermal state differs by a constant: T_uu(κ_s) = T_uu(2h) + ħ(κ_s² − 4h²)/(48π).
  The static vacuum has T_uu = −ħh²/(12π) at the horizon, so T_uu/F² → −∞ there.
* The static-frame energy density of the regular state is
  ρ = (ħc/24πD²)[2(y − h)(y² + 2hy + c) − y]; it equals −2ħch/(3π) at the horizon and is positive far out.
  Pointwise energy conditions fail near the horizon while the radial null one holds.

## QS-03. Two temperatures; the mismatch is the rank invariant (PROVED LOCAL)

F = 2x + O(1), so with ρ_R = √(2x) the far base is −ρ_R² dt² + dρ_R²: a Rindler end with κ_∞ = lim F'/2 = 1
and R → 0. The asymptotically inertial vacuum is therefore the static thermal state with κ_s = 1
(CLASSICAL Rindler fact), and the static vacuum has T_uu → −ħ/(48π). For the horizon-regular state

    lim_{x→∞} T_uu = ħ(κ_H² − κ_∞²)/(48π) = ħc/(12π) = ħ r(r−1)/(12π),

because 4h² − 1 = 4c. Hence: **no static thermal state is both regular at the horizon and asymptotically
empty.** The obstruction is exactly c, the same integer that sets the curvature (R = 2cy/D²) and the
tangential NEC threshold of CJ-01. It vanishes only at r = 1, where the base is flat.

Boundary. This is the base geometry's own two-temperature mismatch. It is not a derivation of physical
Hawking radiation, and no evaporation (Unruh-type, non-static) state is treated.

## QS-04. s-wave lift and a uniform backreaction ratio (MODEL: anomaly approximation)

On the CJ-02 lift, ρ² = βy. The probe recomputes the four-dimensional Ricci tensor directly and confirms
Ric(ℓ,ℓ) = F(y² + c)/(2D²) for the radial null frame vector ℓ = e_t + e_x, so the designed classical
matter has T^cl_uu = F²(y² + c)/(8κ_* D²). In the s-wave anomaly approximation
T^(4)_ab = T^(2)_ab/(4πρ²) the quantum-to-classical ratio of radial null fluxes is

    ε(y) = [ħ κ_* c / (24π² β)] · (y² + 2hy + c) / (y (y² + c)).

Both fluxes vanish like F² at the horizon, so ε is finite there. dε/dy has numerator
−(y⁴ + 4hy³ + 2cy² + c²) < 0, so ε is decreasing and

    sup ε = ε(h) = [ħ κ_* c / (24π² β)] · (3h² + c) / (h (h² + c)).

CJ-02 requires 1/β > 16ch² + 2, which gives the β-free lower bound
ε(h) > ħκ_* c(3h² + c)(16ch² + 2) / (24π² h(h² + c)); it is 0.857… ħκ_* at r = 2 and grows like r⁵.
So at fixed ħκ_* the large-rank lifts leave the perturbative regime at the horizon first.

Boundary. The s-wave anomaly approximation drops the dilaton coupling and the barrier W_0 of CJ-06; in
four dimensions it is an approximation with known defects, not a theorem about the minimally coupled
field. The 2D statements QS-01–03 are exact for conformal matter on the base.

## QS-05. The exact static semiclassical system (PROVED LOCAL)

Take the Horizontis HO-04 realization with matter coupled to the native metric:

    S = (1/2G) ∫ √−g [Φ R + V(Φ)] + S_matter[g],   V(Φ) = F'(x)|_{x = Φ}.

Metric variation gives ∇_a∇_bΦ − g_ab □Φ + ½ g_ab V = −G T_ab; dilaton variation gives R + V'(Φ) = 0.
For a static configuration g = −f dt² + dx²/f, Φ = Φ(x), with λ = GħN/(24π):

    (uu)   Φ'' = −λ N_κ[f] / f²,          N_κ[f] = f f'' − f'²/2 + 2κ_s²,
    (uv)   (f Φ')' = V(Φ) − λ f'',
    (Φ)    f'' = V'(Φ).

The probe derives (uu) and (uv) from the tensor equation by direct covariant differentiation. The system
is closed: for conformal matter the stress is the exact functional of f in QS-01, so no further
approximation enters in two dimensions.

Theorem (no horizon without matching heat). If (f, Φ) solves the system with f smooth, f(x_H) = 0,
f'(x_H) = 2κ_H ≠ 0 and Φ twice differentiable at x_H, then κ_s = κ_H. Proof. Evaluate f²Φ'' = −λN_κ[f]
at x_H: the left side is 0 and N_κ = 2(κ_s² − κ_H²). ∎ For κ_s ≠ κ_H the leading behaviour is forced:
Φ'' ≈ λ(κ_H² − κ_s²)/(2κ_H² ξ²) with ξ = x − x_H, so Φ ≈ −[λ(κ_H² − κ_s²)/(2κ_H²)] log ξ. For the static
vacuum the coefficient is the universal λ/2. The dilaton, which is the area variable of the lift,
diverges: the static vacuum cannot coexist with the horizon it was defined on.

First order. Φ = x + λp, f = F + λq. Then p'' = −N_κ[F]/F², q' = F''(p − 1) − (Fp')', and the third
equation q'' = F'''p follows identically (the probe checks this Bianchi compatibility for every κ_s and
arbitrary F). On the native base with κ_s = 2h,

    p'' = −2c (y² + 2hy + c)/D²,
    p'  = 4(c + hy)/√D + 2√c · arcsec(y/√c) + const,

with p'(h) = 8(c + h²) + 2√c·arcsec(h/√c) and p'(∞) = 4h + π√c before the constant. Since
p'' ~ −2c/x², p = (const)·x + 2c log x + O(1): the regular state's asymptotic bath gives the dilaton a
logarithmic tail with coefficient 2cλ. The two constants in p and the one in q are the dilaton
scale/zero and the mass shift; no gauge-invariant entropy or temperature correction is extracted here.

Boundary. HO-04's potential is reverse-engineered from F and is not unique; coupling matter to the native
metric rather than a Weyl-rescaled one is a declared choice (the anomaly is not Weyl invariant). Existence
of a nonlinear solution with a regular horizon is not proved; only necessity and the first order.

## QS-06. Exact rational spot values (OBSERVED, exact)

probe_receipt.json lists 48πT_uu/ħ for the regular state and the static vacuum at r = 2, 3, 5 and four
radii each, as exact rationals, together with g(h) and the β-free bound of QS-04. Example, r = 2:
regular 0, 2016/289, 41184/5329, 199905159/24990001 → 8 = 4c; static vacuum −9, −585/289, … → −1.

## QS-09. The mass family: heat never drops to the asymptotic temperature (PROVED LOCAL; entropy in the declared realization is MODEL)

For fixed V = F' the classical vacuum solutions of the HO-04 theory are f = F − m, Φ = x. The horizon sits
at y_H = h + m/2, for y_H > √c (at y = √c the curvature R = 2cy/D² diverges). With D_H = y_H² − c:

    κ_H = y_H/√D_H,     κ_H² − κ_∞² = c/D_H > 0,
    T_H = κ_H/2π,       dT_H/dy_H = −c/(2π D_H^{3/2}) < 0,
    x(y) = √D − √c·arcsec(y/√c) + const,
    dM = T_H dS  with  M = m/2G,  S = 2πΦ_H/G = 2πx(y_H)/G.

So every member has T_H strictly above the asymptotic Rindler temperature 1/2π, with negative specific
heat, and T_H ↓ 1/2π only as M → ∞. The horizon-regular state of each member (κ_s = κ_H; its flux has a
double zero at y_H) carries asymptotic null flux ħc/(48πD_H). The native point m = 0 is D_H = 1/4, giving
QS-03's ħc/12π. The two-temperature obstruction of QS-03 is therefore a property of the whole family, and
its size is the rank invariant c divided by D_H. The entropy normalization (dilaton zero and scale) is
arbitrary in HO-04; only the first law and the signs are asserted.

## QS-07. The static vacuum is the physical false friend (CRUCIBLE; verdict REFUTED-as-stated, repaired form is an EQUIVALENCE)

Author's hypothesis (2026-12-10): the observer can run the false-friend talisman loop for ever, always
finds complete structure, always has more carrier than it can see; the talisman is energetically
neutral; therefore the completion at the infinite place is a null-information causal rail, and the only
thing observable there is vacuum heat, i.e. statistical randomness, i.e. normality.

Steelman. Read "causal rail" as a horizon and "vacuum heat" as the thermal state an observer cut off by
that horizon sees. In physics this inference is the Hawking/Unruh one, and it is correct **only with one
extra hypothesis**. QS-02–05 make that hypothesis explicit on the repository's own geometry:

| Loop premise | Exact counterpart on the native base | Holds for the regular state | Holds for the static vacuum |
|---|---|---|---|
| A causal rail exists and is never crossed | Killing horizon at y = h, static exterior | yes | yes |
| Complete structure at every finite place | smooth, conserved, anomaly-correct T_ab on every compact exterior set | yes | yes |
| No energy injected | static state, zero net flux T_tx = 0 | yes | yes |
| Always more carrier | s ranges over all of ℝ; the horizon is at infinite tortoise distance | yes | yes |
| **Regular across the rail** | T_uu/F² finite at y = h | **yes** | **no** |
| Vacuum heat | κ_s | 2h | 0 |

Every premise the hypothesis states is satisfied by the static vacuum, which has temperature exactly zero.
Heat is forced by the row the hypothesis does not state. So the inference "rail + cofinal structure +
neutrality ⇒ heat" is false in the physical model it was drawn from, with an exact countermodel. This is
independent of, and agrees with, the arithmetic countermodels already in the ledger (CVL-01 cofinal lock,
DM-01 deleted winding, RC-04 fixed-order white blocks, the same-forcing seed −π/16).

What survives, exactly. Regularity across the rail selects the temperature uniquely (QS-01 lemma). The
arithmetic counterpart of that selection is classical:

Lemma (scale rigidity; CLASSICAL). Let μ be a probability measure on ℝ/ℤ invariant under T(x) = bx.
Then μ̂(h) = μ̂(b^j h) for all j ≥ 0, so sup_{h≠0}|μ̂(h)| ≤ limsup_{|n|→∞}|μ̂(n)|. If μ is Rajchman
(μ̂(n) → 0), in particular if μ is absolutely continuous, then μ is Haar. ∎

Every weak-* limit of the prefix empirical measures N⁻¹Σ_{n<N} δ_{T^n x}, x = π/16, is T-invariant
(endpoint telescoping, as in DM-03), and π is normal in base 16 iff Haar is the only such limit. Hence the repaired statement of the hypothesis is:

    π is normal in base 16  ⇔  every limit measure of the selected orbit is Rajchman
                             ⇔  "no discernible structure at arbitrarily fine scales".

The phrase "the null carrier has no discernible structure" is therefore *equivalent* to the target when
it is read as fine-scale regularity of the selected limit measures. It is not implied by the loop: the
lock δ₀ is invariant, is reached by a cofinal fully decodable loop (CVL-01), and has μ̂ ≡ 1. Dictionary:

| Horizon physics | Selected arithmetic |
|---|---|
| static vacuum (κ_s = 0), singular on the rail | lock / deleted winding, μ̂ ≢ 0 at every scale |
| regular state, κ_s = κ_H forced | Haar, entropy log b forced |
| Hadamard regularity across the bifurcation surface | Rajchman / absolute continuity of selected limits |
| proving regularity needs the global state, not exterior data | proving it needs TARGET PS, not finite decoding |

Status of the dictionary: ANALOGY with exact statements on each side; no map between the two sides is
constructed, and no arrow of the proof spine is changed. The talisman's unlimited decoding power is the
exterior observer's ability to measure every local observable of either state; both states pass.

Next falsification opportunity. A proof that some source-specific property of the zero-seeded four-pole
recurrence forces Rajchman limits while failing for the seed −π/16 and the deleted-winding packet would
change the verdict. Nothing weaker can, because both controls satisfy every loop premise.

## QS-08. What Einstein–Hilbert–Heisenberg–Schrödinger still needs (LEDGER)

Have, with labels inherited: native 2D base and its dilaton realization (HO-04); 4D lift with designed
positive matter (CJ-02); one local covariant classical action with dynamical ruler (DM-06); self-adjoint
probe Hamiltonian (CJ-06); unitary signed arithmetic propagation and its Heisenberg law (CJ-07);
stroboscopic incoming-channel intertwiner (IX-05/06); existence of the HHI state on the two-sided bridge
(PO-07). Added here: the explicit renormalized stress of 2D conformal matter in every static thermal
state, the closed static semiclassical system, its horizon theorem and first order.

Still missing, in order of tractability:

1. **Exact quantum metric in the native 2D sector.** ΦR + V(Φ) gravity has a two-dimensional reduced
   phase space (mass M and its conjugate Killing-time shift P) and is exactly Dirac-quantizable for every
   V (Louis-Martinez–Gegenberg–Kunstatter 1994; Kuchař 1994 for Schwarzschild). The classical vacuum
   family is f = F − m, Φ = x, with horizon at y_H = h + m/2. Carrying the quantization out for the
   native V would give states ψ(M), iħ∂_τψ = Mψ, [M, P] = iħ and y_H as a function of the mass operator. This is the one place where all four names act on the same Hilbert space
   with no fixed background. OPEN here; classical method, native input.
2. **Nonlinear static solution of QS-05** with a regular horizon, and the gauge-invariant O(λ)
   temperature/entropy shift. OPEN.
3. **Four-dimensional renormalized stress in the HHI state on CJ-02.** The Anderson–Hiscock–Samuel
   analytic approximation applies to any static spherically symmetric metric and would replace QS-04's
   s-wave model. OPEN.
4. **Source-derived matter.** K, Z, V of CJ-02 and V(Φ) of HO-04 are inverse-designed; λ = GħN/24π and the
   choice of conformal matter are free. A derivation from the signed BBP fields is OPEN (repository item
   EX-11 / TP-09 / DM-10).
5. **Observable-level intertwiner** between the arithmetic Koopman system and the field algebra, matching
   clocks. A testable candidate: one source tick = Killing time (log 16)/κ_H, so that ×16 is the affine
   dilation U → 16U of the horizon generator. HYPOTHESIS, untested.
6. **Non-static (evaporating) states and time-dependent backreaction.** OPEN.
7. **General ER=EPR** (identification of bridge geometry, entropy and operator algebras) and the
   **selected π cancellation** remain OPEN and are not approached by this packet.
