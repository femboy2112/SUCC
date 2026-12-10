# TR-01–04. A finite, local quantum-talisman gate and signed energy-routing instrument

Conventions: c_light=1, b=16, e(t)=exp(2 pi i t). Use exactly TL-01/02 of #821 and IX-04/05 of #831. All energy units, clock rates and phase references are declared; no experimental calibration or intrinsic Planck scale inferred.

## TR-01. A finite authenticated phase algebra with reversible native steps

Original source:
    R_0=0, R_n=b R_(n-1)+g(n),
    g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)].
The grouped identity g(n)=15[4/(8n-7)-1/(8n-3)-(3n-1)/((2n-1)(4n-1))] proves odd reduced denominators. Choose finite horizon N and odd common denominator D of all g(1),...,g(N) and permitted rational comparison seeds. For example the odd part of lcm(1,...,8N), multiplied by any extra seed denominator, suffices; this uses only an address bound, not future observed phase values. For a finite bank of rational frequencies q=a/d (reduced), write d=2^k o, o odd, and let O be the lcm of the odd parts o in the bank. Set M=D O, odd.

Use an internal register A in Z/MZ, initially A=[D R_0]_M. Its permutation at clock n is
    A -> b A + D g(n) mod M.
It is reversible because gcd(b,M)=1. Hence the unitary U_n on C^M sends computational basis |A> to the displayed basis state. Keep the register at the authentic zero seed and test nonzero rational seeds with the SAME U_n.

For a rational r with denominator dividing D, the inherited additive solenoid lift is iota(r)=[r,(r at 2,0 odd)]. In its conductor-d port
    p_d(iota(r))=(r-z_d)/d mod1,
the CRT residue z_d is zero mod o and agrees with r in Z/2^kZ. The reduced denominator of (r-z_d)/d divides D o, since its numerator is divisible by 2^k after multiplication by D. Multiplying this port by 2^k gives r/o mod1, and multiplication by 2^k is invertible on the odd torsion group of denominator D o. Therefore the exact phase argument is
    q-port(A) = [a (2^k)^(-1) A]_(D o)/(D o) mod1,
where A=D r mod M. This is an exact finite representation of ALL specified ports, even with even d. It requires the unwrapped rational-domain source contract; it is not a separating representation of arbitrary completed solenoid states. In particular it does not contradict TL-04's pure hidden dyadic completion fiber. The finite bank uses a fixed common denominator, not a claim of a fixed finite register for unbounded new primes. Enlarging O can require new retained winding; an old residue alone need not determine the enlarged register.

Let M_q multiply each basis state by e(q-port(A)). The calculation just given proves
    U_n^* M_q U_n = chi_q(iota(g(n))) M_(bq),
including both signed quadratures. The odd parts of denominators of bq divide the original odd part, so these pullbacks stay defined at this finite aperture. The known signed source prefix is used at each step; the action does not magically calculate g(n) without a driver. The selected basis state gives the exact readout without sampling a random seed. If the register is in a superposition, controlled readout can entangle and condition it; preservation of an actual computational basis history is NOT nondemolition measurement of an arbitrary unknown quantum state.

The memory cost of this declared implementation is log2 M bits in ideal alphabet units (ceil(log2 M) qubits for an embedding), not a complexity lower bound or a physical energy cost. The probe's N=160 finite bank has 1825 denominator bits and 1845 register bits. We do not build a matrix of that dimension; exact modular evaluation certifies the permutations and diagonal phases.

## TR-02. A local, relational, reciprocal clock action

Finite dimensional gates can be interpolated in a connected unitary group; this does not give a continuous affine flow of the full solenoid (CJ-07 no-go remains). Choose a finite bank of register and excitation degrees and a fixed nonnegative internal energy H0, constant on the register's computational states and degenerate on the one-excitation rail block. Every register permutation and the phase/rail gates of TR-03 can be chosen to commute with H0; extend by identity on unused sectors. Let W(s) be a smooth unitary matrix, commuting with H0, whose values at integer internal clock coordinates s equal the required successive gate products. Existence: for each step choose a finite Hermitian logarithm on each energy block and a smooth switch constant near endpoints. This explicitly compiles a finite source-labelled gate schedule; it is not an autonomous derivation of the BBP arithmetic or a spatially compact operation on the infinite band code. Extra readout vertices can have their own subclock labels.

Define the Hermitian connection
    A(s)=i hbar W'(s) W(s)^*.
On a timelike curve X with proper time tau, use classical normalized complex amplitudes z (z^*z=1) and an internal coordinate s. The reparametrization-invariant worldline action is
    S = -m0 integral d tau
        + integral [(I/2)(ds/d tau)^2-z^* H0 z] d tau
        + (i hbar/2) integral (z^* dz-dz^* z)
        - integral z^* A(s) z ds,
with m0,I>0. All internal coordinates are spacetime scalars along the curve. The connection term and symplectic one-form are metric-independent. Normalization is conserved by the equation or can be imposed with a multiplier (its overall phase is irrelevant).

The amplitude equation is i hbar dz/d tau=(H0+A(s) ds/d tau)z. Substituting z=W(s) zeta cancels the connection term from the symplectic one-form and gives the free internal amplitude and free clock kinetic action, since [W,H0]=0. Thus the kinetic clock momentum I ds/d tau stays constant in the isolated system, while canonical
    p_s=I ds/d tau-z^* A z
retains the orientation-dependent connection reaction. This canonical change alone is not transfer of physical kinetic energy. In a declared local readout frame held fixed at the endpoints, transport between s_0,s_1 is W(s_1)W(s_0)^* with the free internal phase. Co-rotating the reference frame would erase that relative gate: the detector reference is substantive.

Metric variation, holding the path and its coordinates fixed, gives worldline stress
    T^{mn}(x)=integral [m0+z^*H0 z+(I/2)(ds/d tau)^2]
                      u^m u^n delta_g(x,X(tau)) d tau.
Indeed varying d tau in the quadratic term at fixed ds contributes its kinetic energy with the same mass sign; the metric-independent one-forms contribute no direct stress. The bracket is constant in the isolated gauge-transformed system, and its center follows a geodesic. This is a local covariant classical-amplitude model with positive effective mass. It is not a quantized metric or stress tensor of an actual quantum particle; joint relativistic constraint quantization is not asserted.

At the level of quantum INTERNAL dynamics in a fixed proper-time parameter, put P=-i hbar partial_s on L2(R) and
    H_T = (P+A(s))^2/(2I)+H0 = W [P^2/(2I)+H0] W^*.
The identity follows from W P W^*=P+i hbar W'W^*. With domain the W image of the free Hamiltonian domain, H_T is positive self-adjoint. Its propagator is exactly W exp(-i t (P^2/2I+H0)/hbar) W^*. A normalized input W(s)f(s)eta in a fixed H0=E sector evolves as W(s)f_t(s)eta times exp(-itE/hbar). Condition on a clock reading s in a finite interval around n: its reduced internal state is a mixture of W(s)eta. If sup on the interval ||W'||<=C and |s-n|<=delta, trace norm error from the target pure state W(n)eta is <=2 C delta by the pure-state distance inequality and convexity. A nonzero probability of that clock interval is required; this is a conditional relational gate, not an exact clock arrival guarantee in an arbitrary quantum state. Preparing the correlated clock wavepacket, maintaining the reference and selecting the interval have costs not established here. Classical s with positive velocity gives the exact endpoint gate. This realizes an autonomous positive internal generator and explicit canonical reaction, with a declared local worldline action, NOT the requested full local field implementation of the infinite geometric intertwiner.

## TR-03. Excitation-routing energy transduction (paper proof)

An excitation register has battery state |B>, two rail states |0>,|1>, and two outgoing labels |S>,|D> (sink, retained/return); in the one-excitation block each has energy E>0. Use unitary permutations to transfer the battery into the rail pair, Hadamard to split, and the controlled diagonal phase from TR-01. The state is
    |psi_theta>=(|0>+exp(i theta)|1>)/sqrt(2), theta=2pi q-port(A).
The receiver uses
    B_alpha=(1/sqrt(2)) [[1,exp(-i alpha)],[1,-exp(-i alpha)]]
followed by relabelling its outputs S,D. Both operations are unitary, and commute with H0 on the degenerate block. As a finite collision model these are local internal interactions at a vertex. They do not by themselves specify photon propagation, spatial momentum exchange or a field Hamiltonian on the native exterior.

The sink probability is p_alpha=(1+cos(theta-alpha))/2, and the retained probability is 1-p_alpha. Their sum is one. A single ideal excitation deposits either E or zero in the sink and the complementary excitation is retained, if the port is measured. E p_alpha is a MEAN, not fractional mass creation by an individual photon. A classical continuous split of energy fractions with the same formula is a different effective input model. If both ports are absorbed with no labels, energy is E in every case, so no phase is recovered. Even perfect observation of one bright-port probability at alpha=0 loses the distinction theta versus -theta. Full signed phase requires two calibrated quadratures.

Four separately prepared copies or four comparison preparations at references 0,pi,pi/2,3pi/2 give mean deposited energies Q_alpha=E p_alpha. Exactly
    (Q_0-Q_pi)/E=cos(theta),
    (Q_pi/2-Q_3pi/2)/E=sin(theta),
    sum_alpha Q_alpha=2E.
The four trials use 4E of initial excitation energy, the rest goes to retained channels. These differences are signed despite every flux being positive; this is a physical-response analogue of the previous four-corner polarization. No unknown quantum state is cloned: the finite source contract permits fresh preparations of the same labelled computation. If the initial state is unknown and arbitrary, these mean probabilities need a specified preparation/estimation protocol. Detectors and external reference switches may also consume energy. Momentum balance is independent of the block-energy algebra (TR-05).

For fixed nonzero integer h use the actual root phase theta_n=2pi h R_n, not the kick phase alone. For each shell B with fixed calibrated excitation flux E per clock and reference, the exact MEAN or classical-fraction contrasts satisfy
    (Q_0(B)-Q_pi(B)+i[Q_pi/2(B)-Q_3pi/2(B)])/(E B)
      = B^-1 sum_(n=B)^(2B-1) e(h R_n).
Here Q_alpha(B) sums calibrated sink fluxes, each preparation supplies the original source at its named clock. Hence both contrasts vanish at every fixed h iff base-16 pi normality (DC-03's raw/completed tail and prefix argument). This is an experimental-style equivalent criterion; it is not a proof of cancellation. With different excitation energies the aggregate becomes a weighted Weyl sum; known individual normalization or the prior VA-STEER coverage hypotheses are required. A changed-seed real lock makes the h phase approach 1, so the same instrument reports nonzero contrast. No adjustment of gate or mass can simply define it away.

For independent fresh preparations, two complementary output records suffice to estimate the two quadratures: each observed sign is +1 at S and -1 at D. Take reference 0 for real, pi/2 for imaginary. The expectations are the actual cos and sin at each clock, with no randomization of the deterministic arithmetic. Hoeffding for independent bounded variables of range 2, followed by a union bound, gives
    Pr(|W_hat-W|>eps) <=4 exp(-B eps^2/4).
This is only shot-noise control in the ideal declared repeated-preparation model. The mass/geometry measurement itself has further error. A fixed finite physical battery cannot fund infinitely many emissions each with nonzero common calibrated energy absent an explicit replenishment source. With summable emitted energy, an unnormalized mass contrast can vanish trivially; it is not a normality certificate.

## TR-04. An unconditional native hidden-rail signal

Use the actual kick g(n), q=15/2, the arithmetic radix-translation four-cycle phase of #831 IX-04. In the unwrapped domain,
    chi_(15/2)(iota(g(n)))=(-1)^n exp(15 pi i g(n)),
because g(n) mod2=n mod2. This parity follows directly from the grouped formula; g(n) ->0 in R by the original positive Laplace bound 0<g(n)<=225/(8n-7)^2. Thus at alpha=0 the ideal receiver routes late even clocks almost entirely bright, late odd clocks almost entirely dark, although the ordinary real kick amplitude vanishes. The erroneous-port probability at either parity is
    p_err(n)=sin^2(15 pi g(n)/2)
            <= (15 pi *225/2)^2/(8n-7)^4.
Using the decreasing-series integral estimate, the probability of ANY error from N onward in the ideal repeated model is at most
    (15 pi *225/2)^2 [(8N-7)^(-4)+1/(24(8N-7)^3)].
Union bound requires no independence; summability also gives almost surely only finitely many errors by the first Borel-Cantelli lemma, for an infinite sequence of ideal trials. For N=160 the rational bound with pi replaced by 22/7 is 595870171875/1029436782017672 < 0.000579. This is a certified bound, NOT an observed quantum experiment. An infinite experiment with fixed E must pay infinite supplied excitation energy. The sign witness concerns the native kick's hidden dyadic rail, not the selected root's full normality.

All TR-01–04 algebra/conditional theorems are PROVED LOCAL in the declared finite internal and reference models. A physical, local QFT realization of the full #830/#831 intertwiner, stress of the receiver/driver field, calibrated conversion into spherical bulk null radiation, and quantum-gravity backreaction are OPEN. The pure clock connection is deliberately not claimed to create gravitational mass or supply a work reservoir.
