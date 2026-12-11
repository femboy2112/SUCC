# GE-04–05 — The paired inverse observer, 15/17 and the Γ mirror

## Two different inverse comparisons

On the radix-history solenoid G=S_16, A=times 16 is invertible. AN-36 establishes R(u,v)=(v,Au+(I-A)v), (R-I)(R+A I)=0 (here A acts on each coordinate), C=Au+v, D=u-v; after crossing C'=C,D'=-AD. The (C,D) map has 17-fold diagonal kernel. A single difference port L_-=A-I has kernel H_15. Do not confuse these.

Compare a label g relative to the authenticated section with its forward copy Ag. It produces d_-=Ag-g. If we merely run the second copy backwards, A^-1 g-g=-A^-1 d_-, so no new information. The inverse clock alone preserves the same kernel. If the second copy is already oriented by parity P_g:g->-g, comparison of -A^-1 g with g gives d_inv= -A^-1 g-g. Transport back in the DECLARED common orientation by -A to obtain

    d_+=-A d_inv=(A+I)g.

This produces a genuinely complementary port, kernel H_17. Parity of labels means group inverse, not multiplication of a quantum ket by -1. Group parity commutes with A and does not reverse time on its own. Indeed any group automorphism of the solenoid commutes with integer multiplication; none conjugates A to A^-1. For a doubled sheet B(g,h)=(Ag,A^-1 h), exchange E(g,h)=(h,g) gives EBE=B^-1, an exact reversal on the enlarged space. E P_both also squares to identity and reverses B. The two copies need not remain identical under B; diagonal correlation evolves into (Ag,A^-1 g), not a stationary EPR ray in general. On H_255, A²=I and the two sectors reduce to eigenvalues +1 on H_15 and -1 on H_17. The sign/clock bookkeeping, not a universal physical chirality, is what yields these formulas.

Joint observations reconstruct g exactly:

    g=(times 2)^-1 (d_+-d_-),
    g=8 d_+ -9 d_-.

The second Bezout formula also works on the ordinary circle without dividing by 2. At hidden resolution x=16^k, L±=x±1 and g=(x/2)d_+-(x/2+1)d_-. Thus the joint map is injective, continuous with continuous inverse on its compact image. No continuous global section of a single odd-degree cover, no contradiction of AN-37. A phase rotation acting on the one observed marginal cannot manufacture the missing port.

Finite coherent version: on an odd cyclic label grid Z/Q, define V|g>=|15g>|17g>, a basis-state isometry since the paired values determine g. It can be implemented as a reversible permutation on input and initialized auxiliary registers, with g uncomputed using Bezout (any injective map on the initialized subspace extends to a permutation on a sufficiently large equal finite space). It does not clone arbitrary unknown states. Full joint access can apply V* on the image to recover every coherent code state. Tracing a port destroys some off-diagonal coherences whenever the corresponding discarded values differ. On Q=255 the first port has 17 possible values, the second 15, the image is their full Cartesian product, and the joint has 255 distinct values. No independent quantum operations may infer a remote label from entanglement alone.

For character chi_q of G (q in Z[1/2]), the joint phase product chi_(q/2)(d_+) conj(chi_(q/2)(d_-))=chi_q(g). On circle use chi_(8q)(d_+) conj(chi_(9q)(d_-)) for integer q. This is a cross-spectrum in a declared common basis, not a product of separately measured marginal means. The linear observable ranges of the two individual quotient pulls contain modes divisible by 15 or by 17 respectively; even their sum misses q=1. Their multiplicative algebra closure contains all characters by Bezout. Concrete continuous countercontrol: measure with density 1+epsilon Re chi_1, 0<|epsilon|<=1, relative to Haar on G. Both pushforwards are Haar (all nonconstant surviving coefficient indices are multiples of 15 or 17, never ±1), but the joint record differs from the Haar pushforward. Finite Q=255 analogue: on the 17x15 port grid change four cells in a 2x2 checkerboard by +epsilon,-epsilon,-epsilon,+epsilon from the uniform joint, small enough to keep nonnegative. Marginals unchanged, joint different. Invariance under A is not claimed for the continuous perturbation. Entropy, separately complete local spectra and phase-correct joint observations must be distinguished.

Actual source: U_(n+1)=16 U_n+r(n+1), so subtract known forcing from the next state first. Then x_(n+1)-r-x_n=15 U_n mod1 and x_(n+1)-r+x_n=17 U_n mod1. The reference-corrected affine observation of a general seed works the same way. This constructs two algebraically source-specific ports; the physical chiral coupling or access to both is not derived. For any T16-invariant probability on the circle, multiplication by m=15 or 17 pushing it to Haar implies the measure is absolutely continuous (a finite covering sends Lebesgue-null sets to null sets), and Fourier invariance plus Riemann-Lebesgue forces Haar. Thus either exact marginal limit alone can suffice as a statistical normality test on the invariant empirical limit, even though neither individually identifies g. This is consistent with AN-40; no selected estimate. The actual p_B cofactor must not be multiplied by arbitrary changing factors or twirled to replace the selected limit.

## GE-05. Entangled chiral knowledge volumes in the finite Γ representation

Use actual EX-01/DM-05 finite unfolded address records i=(n,a), d_i=(sqrt N n!)^-1, D=diag(d_i)>0, sum d_i²=1, rho=D². The reference

    |Omega>=sum_i d_i |i>_+ |i>_-

is a canonical purification of the same faithful reduced density on both wings (not necessarily a physical thermal state). State-dependent mirror for arbitrary finite matrix K:

    M_D(K)=D K^T D^-1;
    (K tensor I)|Omega>=(I tensor M_D(K))|Omega>;
    M_D(M_D(K))=K; M_D(KL)=M_D(L)M_D(K).

Proof from coefficient equality KD=D M_D(K)^T. Thus your proposed second opposite operation really returns the original operator, in the fixed matched basis. The marked knowledge Gram for operator vectors is preserved:

    <K Omega|L Omega>=Tr(rho K†L)
       =Tr(rho M_D(K)† M_D(L)).

Here the first action is on + and the second on -. This is equality of full corresponding state-vector inner products, not ordinary trace equality for all independent negative-wing observables. The mirror reverses order and is generally not a *-map for the ordinary Hilbert inner product. It is a *-anti-isomorphism in the metric eta=D^-2: M_D(K†)=eta^-1 M_D(K)† eta. Thus a self-adjoint K may have a non-Hermitian mirror in the unweighted metric; spectra agree algebraically by similarity to transpose. If [K,D²]=0 the self-adjoint mirror is ordinary Hermitian. The negative-wing spectral projector requires the correct metric or actual physical implementation; one cannot identify an arbitrary weighted transpose as a quantum channel. Transposition on an arbitrary d>=2 system is not completely positive (partial transpose of an entangled Bell state has a negative eigenvalue).

The finite Tomita construction makes the chirality precise (classical modular theory, see Witten, Rev Mod Phys 90 045003, https://arxiv.org/abs/1803.04993):

    J(sum c_ij |i,j>)=sum conj(c_ij)|j,i>;
    Delta=rho tensor rho^-1;
    J²=I, J Delta J=Delta^-1;
    S=J Delta^(1/2), S(K tensor I)Omega=(K† tensor I)Omega.

Direct proof on matrix units K=|i><j|: K Omega=d_j |i,j>, Delta^(1/2) scales by d_i/d_j, J maps to d_i |j,i>. The two chiral modular energies are opposite, K_mod=-log Delta, J K_mod J=-K_mod. Because J antiunitary it actually commutes with Delta^(it); do not call this a reversal of ordinary physical unitary time. The modal spectrum is exact: Delta on |i,j> is d_i²/d_j²=(n(j)!/n(i)!)²; -log Delta=2(log n(i)!-log n(j)!). At finite N the ratio spans [(N!)^-2,(N!)²]. The mirror of the actual Γ forward insertion coefficient d_j/d_i is exactly one on each reverse extension, as DM-05. This supplies the arithmetic asymmetry in the knowledge operator even though the entangled reference has equal Schmidt spectra. Bounded physical implementation of growing Γ mirror is not automatic: ||M_D|| in operator norm is cond(D)=N!, attained on an appropriate matrix unit. No all-aperture bounded mirror or zero-energy thermal cost follows.

Density spectra alone do not determine an operator or a joint state. For example d1,d2>0, d1≠d2, the two rays d1|00>±d2|11> have identical marginals on BOTH sides and different expectation of sigma_x tensor sigma_x (±2d1 d2). Applying a unitary to one half preserves the other marginal, so no negative-wing-only operation reconstructs arbitrary independent changes to the positive wing. This is the precise failure of the strongest reading of the author hypothesis. On the prescribed canonical purification with fixed basis and D, full complex mirrored K determines K exactly. On real circle measures, the signed Fourier amplitudes determine the opposite state as in GE-03. These are valid reconstruction theorems under their respective data contracts. No identification of Hilbert transform R with antiunitary modular J, no physical CPT or ER=EPR derivation, and no assertion that the arithmetic negative future tail equals either copy.
