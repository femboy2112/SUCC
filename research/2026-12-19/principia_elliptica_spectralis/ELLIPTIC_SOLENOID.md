# Recursive elliptic geometry, transported Fourier modes and the Oily solenoid

## 0. Provenance and target

Author's requested architecture: analytic loop clock and arithmetic path on the other real component; normalize by actual OILY-MACARONI, repeatedly move the loop to the front, retain the spectral multiplier and connect the recursive clocks so revolutions accumulate in the next clock. Do not substitute a generic FFT for the requested elliptic geometry.

Pinned predecessors:

* [#309, FOUR_POLE_ATOMIC_SUBSTRATE](https://github.com/femboy2112/SUCC/blob/8e9d8a4d7d42bb0931f899ac221f27fccf090b36/research/2026-10-26/FOUR_POLE_ATOMIC_SUBSTRATE.md): exact two rational BBP atoms, original output rows, relative sign, finite compiler and packet grading. [OILY_MACARONI_SOURCE_BRIDGE](https://github.com/femboy2112/SUCC/blob/8e9d8a4d7d42bb0931f899ac221f27fccf090b36/research/2026-10-26/OILY_MACARONI_SOURCE_BRIDGE.md): Gamma mixture, tilted source and countermodels.
* [Farey–Gauss genesis](https://github.com/femboy2112/SUCC/blob/f515096f499e11ee59fad5ea7c6b011ba4012bb2/research/2026-10-27/FAREY_GAUSS_GOLDEN_GAMMA_GENESIS.md): selected all-ones continued-fraction itinerary and harmonic/Gauss digit tails. Explicitly NOT identical to the original packet source.
* [#884 OILY-MACARONI Collatz](https://github.com/femboy2112/SUCC/pull/884), OM-B2/B3: multiplier and sign blindness, first-moment criticality, counterexamples.
* [PRINCIPIA CURVARUM](../../2026-12-11/principia_curvarum/CURVES.md): earlier singular nodal/cuspidal cubic charts for N; these are not smooth elliptic curves. The present extension changes the geometry rather than silently relabeling that result.
* Source implementations at this base: [bbp_atomic_substrate.py](../../../observational_succ/bbp_atomic_substrate.py), [farey_gauss_defect.py](../../../observational_succ/farey_gauss_defect.py), [bbp_log_mixture.py](../../../observational_succ/bbp_log_mixture.py).
* Classical background: [Chao Li, Minor Thesis I: Endomorphism Rings of Elliptic Curves](https://www.math.columbia.edu/~chaoli/docs/MinorThesis1.html) (lattice/isogeny correspondence), [Minor Thesis III: Complex Multiplication and Singular Moduli](https://www.math.columbia.edu/~chaoli/docs/MinorThesis3.html) (differential action); use standard finite abelian character orthogonality and Fourier theory of compact abelian groups. The relevant special-case proofs are given below.

Steelman: recursion means a morphism of the *carrier*, not merely changing sample indices. Preserve the analytic differential (local scale/phase), the finite lift fiber (discrete history), and the source's actual output and arithmetic observation. The correct object is a cover and its marked lifts, not a decomposition that literally duplicates information. No nontrivial zeta zeros or pi digits are construction inputs.

Throughout write pG=1+i, b=(1+i)/2=1/(1-i), avoiding confusion with pi or a prime p. Char zero unless explicitly specified.

## 1. First fold: pull the real loop forward (ES-01)

E: y²=x³−x has discriminant 64 and j=1728. The real projective curve has two circles: the bounded oval x in [−1,0], and the identity component x≥1 together with O. T=(0,0) is order 2, in the other component. For x≠0 the chord formula gives

    tau(P)=P+T=(-1/x, y/x²).

This extends at O and T, exchanging them. Thus the involution exchanges the real components. The orbit sum coordinates

    X=x−1/x,       Y=y(1+1/x²)

are invariant under tau. Since y²=x(x²−1),

    Y²=X(x+1/x)²=X³+4X.

The map q:E→E': Y²=X³+4X sends O,T to O; it is degree two, with kernel {O,T}. It is a group homomorphism: equivalently use the chord sum with iP below and the explicit normalization, or the classical pointed-morphism theorem. No singularity appears: E' has discriminant −4096. On real points E' is connected. For finite X≥0 the two inverse coordinates are

    x=(X+epsilon sqrt(X²+4))/2,
    y=Y/(1+x⁻²), epsilon=±1.

The sign picks the original component. Include O,T above O. A real continuous section exists by choosing the identity component. Yet the complex cover is connected, nontrivial and unramified, and its kernel has two sheets: there can be no global continuous section, since the induced map on fundamental lattices has index two, cannot have a right inverse over Z. Thus algebraic folding has not destroyed the torus hole; it has moved the twofold choice into a marked lift. The scalar x+1/x is anti-invariant, with square X²+4. For an arbitrary function f on a fiber, (f(P)±f(P+T))/sqrt(2) are the two exact Haar coefficients. The sign of the second changes when the root lift changes. No global scalar branch after complexification.

Direct differentiation gives q* (dX/2Y)=dx/2y. Set u=1+i and (x',y')=(X/u²,Y/u³); u⁴=−4 gives E'→E over Q(i). The full map is [1+i]: the automorphism [i](x,y)=(-x,iy) acts on dx/(2y) by i, and a chord addition P+[i]P gives x'=(x−1/x)/(2i) and the above y'. Equality extends to exceptional points; alternatively same differential uniquely determines pointed homomorphisms in characteristic zero. Thus the normalized fold is degree two with pullback u times the invariant differential. The conjugate orientation gives [1−i].

Real-only caveat: the normalization is not a real isomorphism. Repeated folds are complex elliptic covers, NOT a succession of new disconnected real ovals. Finite field: for odd p first fold exists, but the rational-point image is only half the rational points when T is rational (group homomorphism, rational kernel order two, isogenous equal-size groups). For p≡1 mod4 Gaussian orientations exist in F_p; for p≡3 mod4 pass to F_{p²}. Frobenius conjugates i via i↦i^p; hence its action intertwines the two orientations at inert primes. Do not import real topology, signs or analytic logarithms into finite fields without a map. Char 2 is bad reduction.

## 2. Exact full two-atom BBP bridge (ES-02)

E(C) is a square complex torus C/Lambda, with Lambda stable under i and a rank-one Gaussian lattice (up to scaling take Lambda=Z[i]; real structure can be chosen conjugation-invariant in this real rectangular model). Inverse germs of [1−i] have tangent multiplier b=(1+i)/2. Define two real-linear maps on the universal cover:

    A(z)=b conjugate(z),     D(z)=b z.

The first is an inverse germ of F_C(z)=(1+i) conjugate(z), the second an inverse germ of F_D(z)=(1−i)z. Both forward maps respect the square lattice. F_C is antiholomorphic (orientation reversing), NOT an algebraic isogeny over C; F_D is a genuine isogeny. Germs are chosen through the identity; general inverse branches differ by lattice-derived torsion.

In basis (1,b) on the reflected channel A(1)=b, A(b)=1/2, so

    C=[[0,1/2],[1,0]].

In basis (1,i) on the holomorphic channel D has matrix

    D=[[1/2,-1/2],[1/2,1/2]].

These are the **exact original BBP atom matrices** from #309, no fit or equality of just eigenvalues. C²=I/2, D⁴=−I/4. M=C⊕D is realized on the real tangent of E×E. M⁴=(I⊕−I)/4 and M⁸=I/16. The inverse forward covering has degree 4 per step and F⁸=[16]×[16] on the torus. The scale is 16 after eight steps in each complex coordinate, while the product covering degree is 16⁴=65536 (do not confuse scalar with cardinality).

Metric: basis (1,b) is not orthogonal in Euclidean norm. Its Gram matrix is [[1,1/2],[1/2,1/2]], hence differs from the published diag(2,1) metric but both satisfy CᵀGC=G/2. Holomorphic block Euclidean norm obeys same contraction. The metric choice is not unique; contraction alone supplies no selected arithmetic decay.

Keep original v=(1,0,1,0)ᵀ and w=(0,−1/8,1/4,0). Direct sums of geometric lifts produce c_m=w M^m v. Resolvent evaluation (as in #309) then recovers

    R(x)=−x/[4(2−x²)]+(2−x)/[4(x²−2x+2)]
        =(4−2x³−x⁴−x⁵)/(16−x⁸).

The actual coefficient block is (1/4,0,0,−1/8,−1/16,−1/16,0,0). The unchanged arithmetic observation is
[
r(n)=16sum_{m=0}^7 c_m/(8(n-1)+m+1),qquad
T_n=int_0^1 x^{8n}R(x),dx.
]
Therefore the full source coefficient compiler, including its signed output and harmonic observation, is represented. The geometric construction alone does not select v or w. The real output w is defined on lifted tangent coordinates, not a global single-valued linear observable on a compact torus. Any continuous homomorphism E(C)→(R,+) is zero by compactness; thus a global reconstruction must retain lift information. The four-state source coefficient compiler is not the infinite-rank tail, nor a proof of decay of e(h U_n) for U_n=16^n T_0−T_n. Here T_0=pi/16; the input is the exact rational kernel, not digits.

Crucible: delete conjugation in A but keep the readout/bases. At m=2 c_2=0 becomes −1/8. Retaining only D still reproduces its eighth return and fails the authentic output. The reflected/holomorphic pairing is essential. The exact basis change is new to this packet, not a claimed new classical CM theorem. An orientation reversal cannot be replaced by one holomorphic multiplier with the same real matrix determinant: C has det −1/2, D has det +1/2.

## 3. Finite kernel hierarchy and transported Fourier decomposition (ES-03)

For r≥1 let K_r=ker[pG^r] ≅ Z[i]/pG^r Z[i]. Each has 2^r elements. Digits d_j∈{0,1} give unique residues z=Σ_{j<r} d_j pG^j: divide by pG successively, whose residue is parity of Re(z)+Im(z). This is a bijection of sets, NOT an isomorphism to independent binary addition.

Even r=2m: pG^{2m}=2^m i^m, so K_r≅(Z/2^m)². Odd r=2m+1: the integral matrix of 1+i is [[1,−1],[1,1]] of determinant 2 and Smith form (1,2); multiplying by 2^m gives K_r≅Z/2^m × Z/2^{m+1}. For r=8 it is Z/16 × Z/16, maximum character order 16. It is not cyclic beyond depth 1; independent bits do not have independent carries.

Pair every Gaussian residue t with the character

    chi_t(z)=exp(2 pi i Re(t z/pG^r)).

Changing either representative by pG^r times a Gaussian integer changes the exponent by an integer. Nontrivial t gives a nontrivial character: test z=1 and z=i, which detect both coordinate fractions. Thus this pairing is perfect (the kernel and character set have equal finite cardinality). For a chosen lift P above Q=[pG^r]P let

    fhat_t(Q;P)=2^(-r/2) sum_{S in K_r} conjugate(chi_t(S)) f(P+S).

Then Fourier inversion is f(P+S)=2^(-r/2) Σ_t chi_t(S) fhat_t(Q;P); Parseval holds. Replacing lift P→P+R takes fhat_t→chi_t(R) fhat_t, by a change of summation variable. Coefficients are therefore sections with a specified character transformation law, not independent absolute complex numbers without a gauge. The first sign flip is exactly K_1's nontrivial character. Inter-level factorization may use one binary fiber at each level, but carries must be transported; direct product Walsh characters do not describe K_3.

Globally let P_r f(z)=2^(−r) Σ_{S∈K_r} f(z+S) on L² of the normalized square torus (P_0=I). These are nested orthogonal projections; P_rP_s=P_max(r,s). In ordinary torus Fourier coordinates, P_r retains the dual sublattice (A_pGᵀ)^r Z², equivalently the characters trivial on K_r. Their intersection is {0} since A_pG multiplies Euclidean length by sqrt(2). Thus by Fourier Parseval P_r f→mean f in L². Set W_r=P_r−P_{r+1}; the orthogonal telescoping identity is

    f=mean(f)+sum_{r>=0} W_r f,     ||f||²=|mean(f)|²+sum ||W_r f||².

This is a genuine recursive Fourier decomposition of the elliptic carrier, with Gaussian-divisibility bands rather than ordinary radial frequency bands. It is not fitted to a particular computation. Inverse local differential scale and discrete character phase are different types of scalar. On the normalized flat torus let H=−Δ/2 on mean-zero functions. Pullback U f=f∘[pG] is isometric in L², sends frequency k→A_pGᵀk and H U=2 U H; consequently H⁻¹U=(1/2)U H⁻¹. This is an exact local inverse-Hamiltonian bridge to SUCC-style Green transport under a specified flat torus metric; it does not identify the canonical historical action of SUCC or the completed Weil form. Pure rotation/scale is harmonic geometry; full source sign and transport remain needed.

## 4. Connect the recursive clocks: the elliptic solenoid (ES-04)

Define the compact abelian inverse limit

    S=lim_left(E(C) <-[pG]- E(C) <-[pG]- ...).

A point (P_0,P_1,...) obeys [pG]P_{j+1}=P_j. This is connected (surjective inverse limit of connected compact groups) and each finite projection is onto. It is not E×E×... with independent clocks. Let the basepoint be O. Its fiber is lim_left K_r with transitions induced by [pG]; the representation z/pG^r mod Lambda identifies the transitions with reduction mod pG^r. This is the additive Gaussian-adic completion Z_2[i] (pG²=2i makes the filtrations cofinal), abstractly two copies of Z_2. This is a compact totally disconnected fiber of a connected solenoid, not another real oval. The full solenoid has character group the direct limit of Z² under A_pGᵀ, identified via the Re pairing with Z[i][1/pG]=Z[i][1/2]. A representative t/pG^r acts by exp(2 pi i Re(t P_r)) in lattice-normalized coordinates; compatibility of representatives follows from the covering relation.

Seam transport: lift the base path z(t)=t lambda for lattice lambda∈Z[i], 0≤t≤1, starting at zero. The compatible lift on level r is t lambda/pG^r. At the end the base clock returns to O but its next fine states have moved by lambda/pG^r. In fiber labels the monodromy is z→z+lambda, with exact Fourier eigenvalue chi_t(lambda). This is the requested coarse revolution bumping the finer clocks. Translation along each straight seam yields an orientation-dependent carry.

To implement arbitrary marked impulse c_0=lambda, let d_j be original digits and recursively compute

    d'_j = (Re(d_j+c_j)+Im(d_j+c_j)) mod 2 ∈{0,1},
    c_(j+1)=(d_j+c_j−d'_j)/pG ∈ Z[i].

Then for every finite r, by telescoping,

    Σ_{j<r} d'_j pG^j + pG^r c_r = Σ_{j<r} d_j pG^j + lambda.

Thus the carry transfers absolutely no information mysteriously: keep the remainder and the signed Gaussian overflow, or all compatible residues. At input 1 plus 1, the first carry is 1−i, the next is −i, the next is −1. The first three output digits are (0,0,1); 2=pG²−pG³. A naive binary increment gives (0,1,0), wrong modulo pG³. At each depth the transported phase is exactly chi_t(lambda); these are measured in the same declared common character basis.

### The single-clock obstruction is genuinely sharp

For r≥2 the order of any element of K_r is at most 2^ceil(r/2), strictly below 2^r. In particular a full revolution in ONE fixed direction cannot visit all possible states of the rth clock fiber. At r=8, 16 steps visit 16 states out of 256; the other 240 are invisible from that orbit. Completion does not magically produce a cyclic 256-state clock. Using the two seam directions 1 and i generates K_r at every depth and a dense subgroup of the inverse-limit fiber. At even levels this looks exactly like two independent binary odometers (one per torus lane); at odd levels the Gaussian fold shears the radix basis. A deliberately scheduled two-seam path can enumerate all states of any finite depth. A single irrational-slope *nonclosed* base flow may instead be dense, but is no longer a fixed completed-loop clock. This is why coupling, not mere repeated translation, is load-bearing.

At r=8, pG^8=16, so the seam shifts are exactly 1/16 and i/16 in normalized level-eight position, with roots of unity of order at most 16. The two-dimensional carry state is geometrically forced by the torus, not by a numerical coincidence of coefficient matrices.

## 5. OILY: authentic source clocks and the clock/path coupling (ES-05, ES-06)

Set Omega=phi⁻¹−gamma. Do not assume it irrational; proving it irrational is equivalent to proving a corresponding relation about gamma, currently not known. The historical Farey–Gauss realization has lambda_n=F_n/F_(n+1), gamma_n=H_n−log(n+1), Omega_n^F=lambda_n−gamma_n. The #309 endpoint packet/BBP Gamma log mean instead gives Omega_n^B=Omega−eta_n, where eta_n=E_(nu_n) log(1+B/(8n)) and nu_n is the prescribed inverse-square tilted source mixture, B as in the pinned dossier. Both converge to Omega but are different time series. From Fibonacci exponential convergence and the harmonic expansion,

    Omega_n^F=Omega+1/(2n)+O(n⁻²).
    Omega_n^B=Omega−7/(16n)+O(n⁻²) (source theorem #309).

Writing T_n^F and T_n^B for their first-n accumulated defects (NOT the BBP Green T_n of §2), summing yields

    T_n^F=n Omega+(1/2)log n+C_F+O(n⁻¹),
    T_n^B=n Omega−(7/16)log n+C_B+O(n⁻¹).

Therefore T_n^F−T_n^B=(15/16)log n+C+O(n⁻¹). Replacing the true source by the same limiting constant discards unbounded history; the two clocks cannot be conflated. The #309 bound eta_n≤7/(16n) and certified Farey interval at n=64 prove Omega_n^B>0 for n≥11; earlier signed impulses must be retained or an explicit origin shift chosen. The Farey sum has injective mod-one phases: T_n^F−T_m^F is a rational plus log((n+1)!/(m+1)!), which cannot be an integer for n>m by Hermite–Lindemann. This says non-recurrence, not uniformity.

Choose an Abel coordinate U:R/Z→E(R)^0 via the real invariant differential normalized by its period. For any unwrapped source time t≥0 let A(t)=T+U(t mod 1) on the loop, and B(t)=(1+t,sqrt((1+t)^3−(1+t))) on the branch. The pair retains t and phase; A(t) alone forgets winding (however discrete sample injectivity may occur). B is a declared monotone readout, NOT a group homomorphism and NOT an arithmetic derivation of N without the source sampling convention. If one chose B(t)=U(t) instead, the pair is just torsion translation of the same clock and contains no independent history. This is a direct countermodel to information emerging merely by having two components.

For solenoidal lift, select normalized direction v∈C and S_v(t)= (t v/pG^r mod Z[i])_{r≥0}. At integer real clock crossings v=1 the fiber increments by one with the recursion of §4; for arbitrary 2D trajectories use integer seam crossings along each coordinate and record the marked path. Oily drives t=T_n^F or T_n^B, signed as necessary. At each finite level the Fourier observable associated to q∈Z[i][1/2] is e( Re(qv) t ), e(s)=exp(2 pi i s). This is a genuine source-sampling map into the solenoid, not an arithmetic proof of the alleged physical clock.

**Conditional Weyl criterion for our declared clock (not pi normality).** Suppose t_n=n Omega+c log n+C+O(1/n). For a character frequency h=Re(qv), if h Omega∉Z then the normalized sum of e(h t_n) tends to zero: partial sums of e(h Omega n) are bounded, and summation by parts with n^(2 pi i h c) has O_h(log N) numerator, plus O_h(log N) total error from the 1/n term. If h Omega∈Z, integral comparison yields normalized modulus tending to 1/sqrt(1+(2 pi h c)^2), including h=0. Thus merely retaining a logarithmic defect cannot remove an exact resonance. No unproved Diophantine assumption is smuggled in. For v=1 pure imaginary q gives h=0, so the full solenoid is never sampled uniformly by that axis alone. Uniformity for a specified v requires absence of all nontrivial resonances, equivalently rational independence of 1, Omega Re(v), Omega Im(v); for a one-dimensional real subsolenoid it reduces to irrationality of Omega. Even if satisfied this concerns the new clock, NOT selected BBP/Collatz arithmetic. For the two Oily sources, the resonance moduli differ because c differs.

## 6. The actual Oily packet law appears in the solenoid fiber (ES-07)

At uniform Haar measure on the inverse-limit fiber, digits d_j∈{0,1} are iid fair: every prefix of length r has mass 2^−r by quotient uniformity and the unique digit bijection. Take successive run lengths k,l of zero digits terminated by one, i.e. path word 0^k 1 0^l 1. Probability 2^(−k−l−2); the two are independent. The mass for total j=k+l is (j+1)/2^(j+2), with PGF (2−z)^−2. This is exactly the endpoint law of #309, with golden fixed point q*=phi^−2 selected by iteration from zero, and Omega=(1−gamma)−q*. The isogeny tower supplies a concrete carrier for the two binary loop stages, not a derivation of the selected packet grading from torus geometry alone.

More strongly, preserve the whole x-dependent source law from #309: u=x−x²/2, v=x²/2 for 0≤x≤1. On the declared two stages, assign cylinder weights (1−u)(1−v)u^k v^l. This is a measure on terminated Gaussian-adic prefixes (append any fixed or Haar tail); not Haar except at endpoint. The weight normalization is exact; the raw sum of unnormalized path weights u^k v^l reproduces R(x)=(1−x)/[4(1−u)(1−v)], and the inherited sharp layer defect (M+2)/2^(M+1) follows because u,v≤1/2. All signed output and harmonic observation must still come from §2/#309. This is a source-preserving *declared embedding* of the packet measure on cylinder words; alternative prefix codes/regroupings yield different q*. The geometry alone does not mandate the two-stage stopping rule or the x-dependent weights. Match of endpoint PGF is insufficient for source identification. The correct selected Weyl character remains Dark.

For odd 2-adic Haar x and odd positive m, T_m(x)=(mx+1)/2^a on a=v_2(mx+1) finite almost surely. Cylinder {a=k} has conditional odd-Haar mass 2^−k and maps with normalized Haar onto odd 2-adics by the affine bijection inverse x=(2^k y−1)/m. Iterating proves iid valuations in this ensemble, so two excess a−1 runs share the exact PGF. Also E[m2^−a]=m/3, uniquely selecting m=3 under mean multiplicative neutrality in this odd unit-shift affine family. But m=5 has the same packet and solenoid carry structure; ordinary geometric digit transport cannot exclude nontrivial positive 5x+1 cycles, and for m=3 integer return requires additional order/sign/integrality/history information. No Collatz proof or derivation of the choice of unit shift, affine family or neutrality from the Oily constant.

## 7. Toward the Fourier decomposition of computation (ES-08)

Let an actual state transition F on the cover descend to f on the quotient. Choose lifts at P and f(P). On each finite fiber F acts by a function sigma_P:K_r→K_r defined by F(lift(P)+s)=lift(f(P))+sigma_P(s). For a finite-fiber signal with coefficients in the declared characters, the Koopman operator has character matrix

    C_(chi,psi)(P)=2^(-r) sum_s conjugate(chi(s)) psi(sigma_P(s)).

This follows by substituting Fourier inversion then taking the Fourier coefficient. If sigma_P(s)=L_P s+a_P with L_P a group homomorphism, the matrix is zero except at chi=psi∘L_P, where the scalar is psi(a_P). Translation alone gives diagonal phases. General computation need not descend, need not satisfy the affine hypothesis, and can mix modes. A counterexample on K_2=(Z/2)² is sigma(a,b)=(a,ab): for psi=(-1)^second the pullback is (-1)^(ab) with four nonzero Walsh coefficients (1/2,1/2,1/2,−1/2). That is exactly a nonlinear interaction, not an independent mode shift.

The solenoid makes phase transport and historical lifting explicit. It does not imply compression or efficient evaluation; keeping every fiber coefficient costs the original number of degrees of freedom, and Fourier factorization alone may produce dense coupling. A CUCC candidate is a *joint* report retaining quotient state, character sections, seam cocycle, scale and source output; the SUCC-like state and FUCC-like phase views are projections. Establishing native CUCC equality requires the authentic joint law/action, not the name.

## 8. Authentic two-lane BBP solenoid, not an invented transverse clock (ES-09–11)

**Erratum (2026-12-19):** Initial draft 38781efdb3e1471e6f16d4e27a2447656a625845 used a minus forcing sign in this section and its self-comparison probe. Canonical SUCC uses U_(n+1)=16 U_n+r(n+1), as is independently implemented in bbp_natural_carrier.orbit_state and succ_internal_matrix_walk.original_state. The erroneous lift described −U_n. The display, carries, delayed transport and finite receipt are corrected below; the old receipt remains in Git history. The integral formulas, atom/cover identities, and Weyl equivalence under sign conjugation were unaffected. The revised exact probe checks both canonical orbit implementations and explicitly rejects reversal of the plus sign at n=1.

The previous sections left a real pathway gap: one seam cannot sample the Gaussian fiber, and picking an unrelated second analytic direction would fail provenance. The original #309 TWO-ATOM source itself provides a distinguished pair of coordinates. Keep the reflected and holomorphic output contributions separate:

    R_C(x)=−x/[4(2−x²)],   R_D(x)=(2−x)/[4(x²−2x+2)], R=R_C+R_D.

Let c^C_m and c^D_m be the original component outputs using the original v,w and respective blocks. Both return after eight steps with coefficient factor 1/16. Define the lane forcing and tail

    r_J(n)=16 Σ_{m=0}^7 c^J_m/(8(n−1)+m+1),
    T_J(n)=∫_0^1 x^(8n) R_J(x) dx,  J=C,D.

All r_J(n) are exact rational. From the period coefficient series, T_J(n)=Σ_{j≥1}16^−j r_J(n+j). No arbitrary seed, empirical fit or pi digit needed. The sum is the authentic r(n), T_n. Starting from zero individually define

    U_C(n+1)=16 U_C(n)+r_C(n+1),
    U_D(n+1)=16 U_D(n)+r_D(n+1),
    Z_n=U_C(n)+i U_D(n).

Then for EVERY n≥0,

    U_C(n)+U_D(n)=U_n,
    Z_(n+1)=16 Z_n+(r_C(n+1)+i r_D(n+1)).

This is an actual two-lane arithmetic source, NOT merely a common limiting scalar or endpoint match. The two forcing vectors are not collinear: at n=1 and 2 they are (−131/96,2159/480) and (−2249/6720,121631/262080), determinant 489731/561600>0. These are exact source values, establishing two directions in forcing, NOT orbit-density or independent seam generation. The lane functions are signed and their positive/negative cancellation is load-bearing.

### The two real directions carry analytic constants

Integrate the original partial fractions directly:

    T_C(0)=−log(2)/8,
    T_D(0)=pi/16+log(2)/8.

Indeed d(log(2−x²))/dx=−2x/(2−x²); substituting u=x−1 gives the D primitive (arctan u−(1/2)log(1+u²))/4. At x=1 the angle is zero, at x=0 it is −pi/4. Therefore

    U_C(n)=−16^n log(2)/8−T_C(n),
    U_D(n)=16^n (pi/16+log(2)/8)−T_D(n).

Each tail tends to zero by boundedness on [0,1], in fact T_C(n)~−1/(32n) and T_D(n)~+1/(32n), using (m+1)∫_0^1 x^m f(x) dx→f(1) for continuous f. Their first-order contributions cancel in T_C+T_D=T_n~1/(64n²), the inherited source theorem. This is a genuine coupling of log and circular channels, not two independent random variables. Selected pi arithmetic is their *sum*, so taking just one channel changes the target. The analytic constants here are outputs of actual rational source integrals, not extra clock controls.

### The actual selected orbit in the solenoid

Define the continuous group map s:C→S by s(z)_r=z/pG^r mod Z[i]. It is injective, because the intersection of pG^r Z[i] is {0}. Its image is dense: a character q∈Z[i][1/2] trivial on all z∈C must have q=0. Let X_n=s(Z_n). Because multiplication by pG on S is an automorphism (its inverse shifts to the next coordinate), [16]=[pG^8] is invertible on S. The exact inhomogeneous solenoid transition is

    X_(n+1)=[pG]^8 X_n + s(r_C(n+1)+i r_D(n+1)).

For the originally selected integer h, the base character with t=h(1−i) recovers exactly

    chi_(h(1−i))(X_n)=exp(2 pi i h (U_C(n)+U_D(n)))=exp(2 pi i h U_n).

This closes a *representation* arrow including original signed source, harmonic observation, initial zero and selected phase. It is tautological in the arithmetic recurrence and does NOT close the demanded signed-decay estimate. Do not label it the previously missing quantitative CUCC intertwiner: that additionally needs control of historical stress and/or cancellation, not just conjugacy/encoding.

At level 8k and n≥k the rational identity is

    Z_n/16^k = Z_(n−k) + Σ_{j=0}^{k−1} (r_C(n−j)+i r_D(n−j))/16^(k−j).

Consequently deep clocks retain delayed state plus the actual signed forcing history. The two unwrapped winding coordinates W_n=(floor U_C(n),floor U_D(n)) and phases theta_n=(U_C(n),U_D(n))−W_n obey exactly

    W_(n+1)=16 W_n + floor(16 theta_n+(r_C(n+1),r_D(n+1))),

with componentwise signed floors. The final integer vector is a Gaussian-adic carry impulse from §4, not a fabricated transverse rotation. At 8-fold depth, 16W_n has shifted four binary places in each lane. Whether this actual sequence generates both seam directions often enough for effective equidistribution remains open. Noncollinear forcing is insufficient.

### All solenoid Weyl tests reduce to the genuine two-dimensional torus tests

For any q∈Z[i][1/2] nonzero choose a fixed k≥0 with t=16^k q∈Z[i]. The depth formula gives q Z_n=t Z_(n−k)+o(1) since every lane forcing tends to zero. Thus the normalized Weyl averages differ by o(1) from those of the delayed torus character t. Conversely torus characters are already solenoid characters. By character density/compact-group Weyl criterion,

    X_n Haar-equidistributed in S  iff  Z_n mod Z[i] Haar-equidistributed in E(C).

Writing t=a+ib, the frequency is a U_C−b U_D. Since the bounded-source tails vanish, this is equivalent to cancellation for each integer (a,b)≠(0,0) of the base-16 multiples of

    −(a+b) log(2)/8 − b pi/16.

The selected t=h(1−i) is exactly the pi-only direction. The full test includes independent log(2) and mixed directions and is strictly more demanding as a test family than selected pi cancellation. No such joint equidistribution is claimed. This reformulation shows where the spectrum of the actual computation sits, and precisely which arrow remains unpaid. A rational replacement seed gives periodic/resonant controls even with the same cover degree; geometry cannot force the arithmetic constants to be normal.

## 9. Next discriminating lamps

1. **Source-preserving seam selection:** §8 now embeds the actual two signed BBP lane accumulators and selected e(hU_n) exactly. Next derive a signed quantitative estimate or authentic history action on these carries, including harmonic integration, zero seed and full joint packet law. Require distinct outcomes for original r(n), dropped-pole, altered output, changed seed, rational nonnormal control and same-marginal/different-joint control. The representation alone does not distinguish normal from nonnormal sources.
2. **Two-axis source necessity:** identify the authentic mechanism supplying the second independent seam, or prove it absent. A single fixed seam is refuted by the Smith form; an arbitrary added transverse phase is not provenance. Probe marked loops whose selected history differs but instantaneous state agrees.
3. **Historical energy:** compare actual source work with transported character action under each refinement, with zero-origin and all signed modes retained. The flat inverse Hamiltonian scaling above is only the geometry baseline. Derive genuine source-relative difference and hostile controls before any RH connection.
4. **Collatz:** use literal finite odd affine valuation cylinders with same packet but m≠3, negative integer controls, and source-selected integrality constraints; pin exact lift selection. Need distinguish positive integer return, not merely mean neutrality or 2-adic parity law.
5. **Computation:** establish a typed faithfulness theorem for a nontrivial actual gate/circuit with input/output and causal history, not just truth-table point count; spectral transfer must reconstruct the actual computation and survive seam/gauge changes. Compare against direct Fourier/FFT and classical odometers. No speedup claim until measured under identical information contract.

Verdict: classical geometry supports the proposed recursive fold; a new-to-this-packet exact two-atom tangent correspondence and Gaussian-adic solenoid/carry realization survive. Full arithmetic or physical identification remains open. The strongest obstruction is not lack of a pretty geometry but lack of a source-forced, signed, winding-sensitive intertwiner with the actual computation.
