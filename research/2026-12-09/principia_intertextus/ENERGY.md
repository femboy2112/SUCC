# IX-07–09. Energy cost of retaining the arithmetic clock and selected boundary

Use the positive incoming channel and clock interval Delta of IX-05/06. All energies here refer to the calibrated Killing time of the declared geometry and not the locally redshifted energy, compact detector energy VA-02, or a measured physical arithmetic cost. The auxiliary reference line has zero energy.

## IX-07. Sharp clock-band energy theorem (paper proof)

Suppose f_1,...,f_N in K=L2(R_+,dp) give mutually orthonormal integer clock histories
    {exp(-ik Delta p) f_i : k in Z, 1<=i<=N}.
Let theta=Delta p mod 2pi in [0,2pi), and fiberize by
    v_i(theta)_j=sqrt(2pi/Delta) f_i((theta+2pi j)/Delta), j>=0.
With measure dtheta/(2pi), this is an isometric representation on L2([0,2pi),l2(N_0)). Orthogonality of all shifted vectors makes every Fourier coefficient of the L1 functions <v_i(theta),v_l(theta)> equal to the coefficients of the constant delta_il. Uniqueness of Fourier coefficients in L1 (Fejer summation) implies that the N vectors are orthonormal almost everywhere in each fiber. Set alpha_j=sum_i |v_i,j|^2. Then 0<=alpha_j<=1 by Bessel and sum_j alpha_j=N. Pointwise, the sum of the increasing energies (theta+2pi j) weighted by alpha_j is at least the sum of its N smallest entries; moving any mass from higher j to an unused lower j cannot increase the sum, or subtract the threshold entry and compare deficits. Tonelli yields the sharp inequality, allowing infinite expectations,
    sum_(i=1)^N <f_i,hbar p f_i> >= (pi hbar/Delta) N^2.
Equality occurs for N first-band basis vectors e_i0 (bands j=0,...,N-1). Each orbit by itself needs mean energy at least pi hbar/Delta in this single incoming channel. If every vector is restricted to p<=P, the number of complete orthogonal histories is at most floor(Delta P/(2pi)): for almost every theta the fiber dimension must be at least N, and its essential minimum is the displayed floor. First bands attain the bound. The proof does not assume actual physical orthogonality of prime rails; it concerns exact orthogonal basis histories of the discrete arithmetic dilation.

The energy need not be positive for every conceivable encoding of a finite observation or for the compact vacuum limit. In any positive generator model, even the weaker estimate
    ||(exp(-i Delta H/hbar)-I)psi||^2 <= 2 Delta <H>_psi/hbar
follows from |exp(-ix)-1|^2<=2x for x>=0. Thus vanishing Killing energy freezes any fixed-time step in norm; it cannot describe a normalized state with an orthogonal one-step successor at the same calibrated time interval. The sharp pi/Delta bound above requires the entire orthogonal shift family in one channel. Additional independent geometric channels can change capacity. No quantum speedup or source-derived hbar is claimed.

## IX-08. Retaining the selected point without pretending a Dirac state is in L2

On H_S let d>=1 be a finite common denominator and L>=0. Define the normalized finite Fourier packet
    psi_(d,L)=(L+1)^(-1/2) sum_(j=0)^L chi_(j/d).
Its density relative to Haar is the Fejer kernel in p_d. Direct counting gives
    <psi,M_(a/d)psi> = max(1-|a|/(L+1),0)
for any integer a, and expectation zero for rational labels outside (1/d)Z. This is exact from the overlap of the two finite frequency intervals, not a random prior on the selected source. Under the ACTUAL signed BBP evolution U_n...U_1,
    <psi_n,M_(a/d) psi_n>
      =chi_(a/d)(iota(R_n)) max(1-|a| b^n/(L+1),0).
For a fixed finite bank of rational probes with common d and |a|<=A and n<=N, L+1>=A b^N/epsilon suffices for uniform error at most epsilon in the complex phase expectation. Replacing the probed point by another anchor multiplies these phases by chi_q(b^n anchor); the known source does not hide the seed. For the initial-state probe transported to q/b^n, the factor b^n cancels in the overlap estimate (pay the changed rational conductor of the port). These are sufficient costs, not complexity lower bounds for every possible representation. Choosing an expanding cofinal d and L realizes the selected point weak-* on C(S), by character density. It does not prove selected orbit equidistribution or give a normalizable exact point vector.

Encode the finite packet using I and I_n of IX-06. It occupies finitely many bands and the reference line, hence has finite energy in the form domain. Its moving encoded evolution is U_G^n I psi, so the geometric Killing energy is conserved across the homogeneous evolution. The finite band labels and their energy depend on the chosen enumeration; the control implementing moving readouts has not been assigned a physical energy.

## IX-09. An exact localization/energy obstruction for this band encoding (paper proof)

In fact the exact selected-point limit cannot have bounded Killing energy within THIS fixed band-orbit encoding, even if one chooses better packets than IX-08. Let normalized vectors psi_m in H_S satisfy <psi_m,M_a psi_m>->1 for every integer a (already implied by approaching evaluation at zero; the phase-adjusted version works for any fixed point). Then ||M_a psi_m-psi_m||->0 for each a. Let F be a finite union of N nonzero dilation orbits, possibly together with {0}, and P_F its Fourier-coordinate projection.

For any rational x and positive integer M, the number of a in {1,...,M} with x+a in F is at most
    1+N(2+floor(log_b M)).
For a single orbit all its labels have one sign, with geometrically spaced magnitudes. At most one of the progression's entries of that sign can have magnitude <1. Among magnitudes >=1 in an interval of length M-1, k distinct orbit magnitudes have spread at least b^(k-1)-1, so k<=1+floor(log_b M). Add the possible zero. This bound is uniform in x (even for orbits accumulating at zero). Hence, summing Fourier-coordinate probabilities and using the translation of frequency labels by M_a,
    M^-1 sum_(a=1)^M ||P_F M_a psi_m||^2 <= [1+N(2+floor(log_b M))]/M.
For any fixed M, each norm on the left differs from ||P_F psi_m|| by a quantity tending to zero. Take limsup_m and then M->infty: ||P_F psi_m||^2->0 for every finite union of orbits.

The preimage under I of the first J bands plus the reference line is just such an F. On every remaining band the energy is >=2pi hbar J/Delta. Consequently
    liminf_m <I psi_m,H_G I psi_m> >= 2pi hbar J/Delta
for every J. Thus the energy diverges as m->infty. This also applies at every fixed marked time when approximating its actual point via the moving encoding. The proof is specific to the fixed assignment of an entire dilation orbit to each contiguous band. It does NOT rule out every alternative spectral encoding with theta-dependent orbit mixing or extra channels, classical point readouts, nonnormal limiting states, or physical low-energy approximations with different observables. It does refute the claim that the exact selected point can be introduced as a bounded-energy normalized state in the particular explicit intertwiner.

This distinguishes the two vacuum analogues in #826 and #829. Horizon-escaping Weyl packets can have vanishing Killing energy and compact signatures, but the fixed encoded representation of increasingly complete selected-state readout requires unbounded mean Killing energy. The compact-observable statistical vacuum of #826 is a different limit on the binary-clock Hilbert space; it has not been intertwined with this localization limit. Zero Green deficit cannot be identified with zero physical energy by a change of notation.

Status: IX-07–09 DISCLOSED by the above paper proofs and finite combinatorial controls, within the declared one-channel spectral code. Actual energy calibration, local detector/reaction action, dynamical metric quantization and asymptotic arithmetic cancellation OPEN. A decisive next test: derive an independently fixed, local stress and phase-port interaction that realizes the encoded observables, then check its Ward identity and backreaction against the native geometry and the same-forcing changed-seed lock. A source-to-curvature identification that discards signs or replaces the selected boundary with Haar fails the existing controls.
