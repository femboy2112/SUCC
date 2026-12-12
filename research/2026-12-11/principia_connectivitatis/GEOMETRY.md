# CT-06–07. Quantum causal reach and an exact static Einstein–wave-map realization

## CT-06 — Arbitrary coherent transport has a clock-speed horizon (DISCLOSED)

Fix a finite marked clock space with N|n>=n|n>, n in I_B. For a unitary V define its mean-square clock displacement

    D2(V)=B^(-1)||[N,V]||_HS²
         =B^(-1)sum_(m,n)(m-n)² |V_(m,n)|².

Take the same good suffix-rotation edges as CT-02 with no distance cap; success s(V) is their squared transition mass on the actual uniform input-clock ensemble. This score does not discard marks or postselect. For any integer H>=1, the mass of displacements exceeding H is <=D2/H², and the short-edge success cannot exceed M_B(L,H)/B by the Hall argument. Therefore

    s(V) <= M_B(L,H)/B + D2(V)/H².

Let L_B->infinity and s(V_B)->1. Put H_B=min(B-1,ceil(max(1,sqrt(D2)) exp(sqrt(L_B)))) (ignore B=1). Then long-edge loss tends to zero, or is identically zero when capped. CT-03 implies

    liminf log(1+sqrt(D2(V_B)))/L_B >= log b.

For Hamiltonian-generated V(t), i hbar V'=H(t)V, finite dimension and piecewise continuous self-adjoint H, Heisenberg gives

    d/dt(V* N V)=(i/hbar)V*[H,N]V,
    sqrt(D2(V(T))) <= ||V(T)*NV(T)-N||
                      <= hbar^(-1) integral_0^T ||[H(t),N]|| dt.

Thus independently bounded clock velocity v with ||[H,N]||<=hbar v implies the necessary resource scale

    liminf log(1+v T_B)/L_B >= log b

for near-unit good-edge success (allow v=v_B). This is a dimensionless chronological speed theorem, not a relativistic physical velocity bound. Local frame changes must transport N and the full connection consistently (SU-02); applying an untransported clock observable changes the contract. Neither norm of H alone nor constant total stress gives a bound on [H,N]. A physical locality theorem needs a native spatial metric and calibrated relation between clock displacement and proper distance; these remain OPEN.

## CT-07 — Exact covariant Einstein-static carrier with internal Weyl dynamics (DISCLOSED in constructed model)

The author wants activation to establish a fixed intrinsic arithmetic carrier, while observer/talisman dynamics traverse it. SUBTRACTIONIS gives interacting scalar sectors with stationary total stress. Here we give a separate exact model in which the finite marked Weyl operator itself enters a Schrödinger evolution embedded in an independent covariant matter action.

Let U be the complete-cycle permutation of CT-01, or any fixed clock unitary. On C^(2B) with SUCC/FUCC register define the Hermitian involution

    J_U = [[0,U*],[U,0]],  J_U²=I,
    H_int=hbar omega J_U, omega>0.

The exact solution q(t)=exp(-i omega t J_U) q0, ||q0||=1, satisfies q''=-omega² q, ||q'||²=omega², Re<q,q'>=0. Regard q as a real vector on S^(4B-1). For initial q0=|SUCC> tensor |psi>, the two clock components exchange completely at T=pi/(2 omega):

    q(T)=-i |FUCC> tensor U|psi>.

The time evolution preserves total norm and is reversible. In the Heisenberg picture any marked observable A has A(t)=exp(i omega t J_U) A exp(-i omega t J_U), A' = i omega[J_U,A(t)] (J_U is constant). Taking psi=D_r Omega, and comparing with a transported marked reference e(-r/b)D_r U Omega, the squared discrepancy at the swap is precisely |1-e(r/b)|² beta by CT-01. Similarly completed Z_h has the paid suffix error of CT-01. No actual BBP readout is changed. For this initial orthogonal register preparation the projective-state speed is omega (variance of J_U is one); the sphere target below retains the phase and is not identified with projective space.

Now independently vary the following classical Einstein–sphere-wave-map action (signature -+++; c=1):

    S= integral sqrt(-g) [ (R_scalar-2 Lambda)/(2 kappa)
             - F/2 g^(mu nu) <partial_mu Phi,partial_nu Phi>_real ] d^4x,
    Phi valued in unit sphere S^(16B-1), F>0, kappa>0.

Choose the closed static metric ds²=-dt²+a² dOmega_3² and standard round sphere embedding Y:S³->R⁴, |Y|=1, Delta_unit Y=-3Y, pullback Euclidean metric dOmega_3². Define

    Phi(t,y)=Y(y) tensor q(t)       (realification C^(2B)).

This is a normalized map to R^(16B). Its wave-map equation is Box_g Phi+(g^(mu nu)<partial_mu Phi,partial_nu Phi>)Phi=0. Indeed Box_g Phi=(omega²-3/a²)Phi; the contracted derivative norm is -omega²+3/a², so the equation holds exactly. Time-space cross derivative products vanish by Y dot dY=0 and q dot q'=0. The stress tensor from the independent metric variation has energy density and isotropic pressure

    rho=F/2(omega²+3/a²), p=F/2(omega²-1/a²).

It is constant in spacetime even though the marked internal state changes. Ric_00=0, Ric_ij=2 a^-2 g_ij. The Einstein equations G+Lambda g=kappa T are satisfied by

    a^-2 = kappa F omega²/(2-kappa F),  Lambda=kappa F omega²,
    0<kappa F<2.

Thus this is one exact self-consistent static classical spacetime with a genuine covariant field and a nontrivial internal Schrödinger/Heisenberg orbit that can carry the actual finite arithmetic Weyl echo. The first-order Schrödinger evolution is a chosen family of solutions of the second-order wave map, not a derivation of universal quantum mechanics or quantization of gravity. The curvature follows from the chosen round spatial embedding and stress, NOT from deriving the full arithmetic relation category's metric. At each finite aperture the construction is legitimate; it does not by itself provide one cofinal physical preparation or a localized observer. J_U is specified by the arithmetic matching construction, not derived from a local coupling term of this action. It specifies an invariant family of wave-map trajectories; the wave-map action has many other solutions. No external gravity claim.

Important no-go control: for fixed F,omega the total stress and metric are identical for ALL U,q0. In particular a constant locked tape (identity permutation, beta=1) and a balanced tape (complete cycles, beta=0) have the same static stress but distinct marked Weyl echoes. Even the swap time is independent of maximum clock lag, because ||H_int||=hbar omega, while ||[H_int,N_pair]||=hbar omega max|U n-n| for a permutation and N_pair=diag(N,N). It may violate any independently calibrated uniform clock speed bound. Static geometry cannot make this cost disappear; it fails to resolve it because the internal clock is not tied to spatial distance in this model. Compare MO-03 conservative motion and the recent Collatz gap-blindness results #883/#884. This is why static arithmetic geometry alone is insufficient to infer normality.

## Next EHHS integration

1. Derive a native intrinsic spatial/causal distance from the activated arithmetic category with the clock observable's calibrated variation and the correct local-frame connection (not simply identify clock index with physical distance).
2. Implement an observer/talisman local coupling with a proved proper-time and resource bound on [H,N], a source-preserving Weyl echo, and cofinal preparation without hiding the complementary winding.
3. Independently establish the actual selected interval discrepancy or window collision upper estimate. A conservation law can pay transport but cannot certify that the required edges exist on the zero history. Same geometry, wrong seed and bright lock remain mandatory controls.

The proved quantum horizon supplies a constraint that any such physical model must respect. It does not supply the missing native constructive transport or pi normality.
