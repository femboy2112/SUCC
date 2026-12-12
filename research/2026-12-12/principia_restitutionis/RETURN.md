# RS-01–02 — Clean work, relative phase, and a calibrated null echo

## RS-01. Clean-return firewall (PROVED LOCAL; classical reversible phase kickback and inner products)

A finite source/clock register has orthonormal basis |x>. Let W be a workspace with pure initial state |0>, and a reversible controlled computation send |x>|0> to |x>|f(x)>. Such a computation can be implemented on a finite group by controlled addition with an initially zero work register. A phase gate multiplies the work state by exp(i phi(f(x))), then the inverse computation restores |0>:

    |x>|0> -> exp(i phi(f(x))) |x>|0>.

By linearity this resets W exactly even on coherent source superpositions, but it implements the arbitrary diagonal phase g(x)=exp(i phi(f(x))) on the source. Source basis labels are unchanged; relative phases are not. A work ground Hamiltonian H_W with unique ground |0>, gap Delta>0 and ground energy E0 satisfies
    Tr[(H_W-E0) rho_W] >= Delta (1-<0|rho_W|0>).
Thus exact zero endpoint excess energy certifies return to the pure work ground (and factorization from all remaining registers). It does not certify identity of the induced source operator, nor the path-integrated work, interaction energy or stress. A diagonal source phase tensored with identity on work even commutes with H_W. Physical implementation/control resources are a separate question. For degenerate vacuum, zero excess only certifies support in the ground eigenspace.

**Even return of a ray is insufficient.** On a finite abelian grid D with normalized |Omega>=|D|^-1/2 sum_d |d>, take a nontrivial character chi and g=conjugate(chi). Then the selected real amplitude F=E_d chi(d)g(d)=1, a coherent lock. Let T_a|d>=|d+a>, and V_g|d>=g(d)|d>. The commutator echo
    E_a=V_g^* T_a^* V_g T_a
has action E_a|d>=g(d+a) conjugate(g(d))|d>=conjugate(chi(a))|d>. Hence the entire clock vector returns to the same ray, the workspace is clean, and every endpoint density matrix in this branch is unchanged, despite maximal selected bias. The constant relative phase is visible only against an independent coherent reference branch. This refutes a generic clean-vacuum or density-return-to-normality inference, not the possibility of a source-specific theorem. The phase equality is an exact hostile control.

**Information-preserving measurement limit.** If a unitary sends each member of a family |psi_x>|0> to |psi_x>|r_x>, with the source state itself unchanged, unitarity gives
    <psi_x|psi_y>=<psi_x|psi_y><r_x|r_y>.
For any nonorthogonal pair the normalized record vectors are identical; along connected overlap graphs all records coincide (phase convention fixed by unchanged input ket). A version allowing unchanged source rays gives identical record rays. Orthogonal clock labels can be read and retained; an arbitrary nonorthogonal Gaussian preparation cannot be read without disturbance by just imposing exact return of the source. If the unitary must preserve every coherent superposition of orthogonal labels as a ray, linearity similarly prevents a nonconstant output record. Keep the talisman/observer record separate from the vacuum claimed returned. No physical erasure or energy extraction follows.

## RS-02. Calibrated null-return inequality (PROVED LOCAL, conditional on authentic gates)

Let C be a retained cycle label with conditional uniform coordinate d in a finite abelian group D (RS-04 constructs this for the actual BBP source). Normalize all norms by uniform counting measure. Write the authentic selected phase as
    Z_C(d)=gamma_C chi_l(d) g_C(d),   |gamma_C|=|g_C|=1,
where chi_l is the declared native character, and g_C the exact complementary phase (not a free fit). Define F_C=E_d Z_C(d).

Fix a nontrivial character shift a, i.e. lambda_l(a)=|1-chi_l(a)|^2>0, and define
    D_C(a)=E_d |g_C(d+a)-g_C(d)|^2.
The work-register reset can implement V_g exactly in the ideal finite model. The commutator E_a above leaves only the phase ratio; for the uniform clock state
    ||(E_a-I) Omega||^2=D_C(a).
Prepare an independent control |+>, apply identity in its first branch and E_a in its second, then measure in +/- basis. The probability of minus is D_C(a)/4: expand (I-E_a)|Omega>/2. The null g=constant has probability zero. In the locked hostile case g=conjugate(chi_l), the whole state ray is returned but D_C=lambda_l, and the coherent control detects it exactly.

By changing variables,
    E_d chi_l(d) g_C(d+a)=conjugate(chi_l(a)) E_d chi_l(d)g_C(d).
Subtract and use Cauchy-Schwarz to get the sharp inequality
    lambda_l(a) |F_C|^2 <= D_C(a).
Equality for g=conjugate(chi_l) gives the sharp lock calibration. For finite shifts a with weights w_a>=0, sum the inequalities; the Fourier/Dirichlet identity is
    sum_a w_a D_C(a)=sum_k lambda_k |ghat_C(k)|^2,
    lambda_k=sum_a w_a |1-chi_k(a)|^2.
Proof: on each normalized character T acts by its character factor (or conjugate for ket action), orthogonality of distinct characters and Parseval. Fourier convention ghat(k)=E conjugate(chi_k) g. Selected amplitude is gamma_C ghat_C(-l). This gives a typed phase-sensitive return test, not a scalar energy score.

On G of retained full cycles, with epsilon=1-|G|/B and barD the conditional average of D_C, the actual shell average satisfies
    |W_B^raw(h)| <= epsilon+(1-epsilon) sqrt(barD/lambda_l).
The first term retains all omitted clock mass. The inequality is Jensen/Cauchy-Schwarz over C. At the five-bank growing aperture, choose a in a single coordinate with chi_l nontrivial odd order; choose a so that its character is nearest -1. Then lambda_l>=3, uniformly once that coordinate grows. Thus an authenticated cofinal bound barD->0 is sufficient for fixed-h selected cancellation, without a hidden shrinking spectral-gap denominator.

**Factoring our own contribution.** A reference must be independently specified and executed in the same transported basis and clock. If an observer-only diagonal phase factor b_C(d) is independently known, remove it multiplicatively, not by subtracting magnitudes or marginal Hamiltonian expectations. If the resulting measured complement differs from the true g by RMS at most eta over (C,d), then by the triangle inequality and the isometric translation,
    sqrt(barD_true) <= sqrt(barD_measured)+2 eta.
The preceding Weyl bound pays this error explicitly. A clock-independent phase cancels in the commutator automatically; an unknown clock-dependent phase does not. Selecting b=g or b=Z just to force a null would erase the target and is inadmissible. A true physical implementation additionally needs a declared energy-conserving dynamics, clock, resource and output channel. The abstract control here is an exact finite instrument specification, not evidence of such an implementation.

Note that demanding barD->0 is stronger than necessary. If g is another nonconstant character with k!=-l, F_C=0 but D_C may be order one. The actual finite source calibration and the narrower signed return test are in SELECTED.md. The new theorem is the explicit sharp conditional transfer and calibrated relative-echo distinction; no claim that the required residual vanishes on pi's chronology.
