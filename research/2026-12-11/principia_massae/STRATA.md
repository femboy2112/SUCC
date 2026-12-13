# MA-06 — An entangled fixed-gap radix bank and a growing-depth capacity

This is an alternate instrument to FOCALIA IB-1/2. FOCALIA's many signed primitive harmonics detect growth in separate bands and tie to optical focusing; here we deliberately use the simpler nonprimitive dilation tower to price repeated copies of a persistent fixed mode. No improvement to the selected carry upper bound is asserted. The tower uses different spectral labels, not independent source samples.

## Source-specific input and uniform transport

For completed z_n and native cofactor v_n of the proof spine, ||z_n-v_n||<=delta_B=(8B+1)^-2+H_B^-1 on shell. Let W_y(k)=B^-1 sum e(k y_n), and choose H_B^cut an increasing positive integer harmonic cap, e.g. floor(log_2 B). Distinguish it from arithmetic conductor H_B. Use positive h<=H_B^cut with 16 not dividing h, weights w_h=2^-h. Set
    D_B^F=sum_h w_h |W_v(h)|²,
    E_B(L)=sum_(0<=j<L) sum_h w_h |W_v(16^j h)|².
Each label 16^j h is distinct. The actual completed radix shift gives |W_z(16^j h)-W_z(h)|<=2j/B, by removing the two boundary strips of shifted shell (upper bound still valid if strips overlap). Circle Lipschitz bounds give
    |W_v(16^j h)-W_v(h)|<=2j/B+2pi h (16^j+1)delta_B.
For complex amplitudes of modulus <=1, power difference <=2 times amplitude difference. Since sum w_h<=1 and sum h w_h<=2, summing yields
    |E_B(L)-L D_B^F|<=2L(L-1)/B+
       8pi delta_B[(16^L-1)/15+L].
For 0<=L<=Lmax=floor(log_16 B) the right side is o(1) uniformly, using actual conductor growth or the elementary lower bound H_B>= product of sufficiently many coprime odd prime powers. Proof spine gives exponential conductor growth, so delta_B=O(B^-2). For a general exact radix tape use delta=0; for truncated comparison digits use the declared truncation error. Normality iff D_B^F->0 on covering dyadic shells by dominated convergence and the canonical fixed primitive Weyl criterion. This does not assume statistical independence of tower modes. A fixed bias |W_z(h)|>=eta along arbitrarily late shells forces D_B^F>=c>0 on those shells. Thus E_B(L)->infinity whenever L->infinity there, with linear-in-depth growth and an absolute transport error. A bound at Lmax is stronger than normality for general tapes; do not use a converse without a rate.

## A closed-state entropy/energy accounting model

At each aperture use a marked pair of qubits for each distinct (h,j), with specified calibrated single-wing excited energy epsilon>0 (zero ground energy). Set
    a_hj=2^(-h/2) W_v(16^j h),
    t_hj=|a_hj|²<=1/2,
    |Xi_hj>=sqrt(1-t_hj)|00>+a_hj |11>.
This is a chosen normalized preparation retaining the complex source phase, not an automatic native interaction. The joint product of these pairs is pure. Each wing has independent Bernoulli diagonal occupations, with entropy
    S_B(L)=sum h2(t_hj), h2(t)=-t log t-(1-t)log(1-t),
and expected energy epsilon E_B(L) in its specified sum of local gaps. Total expected energy of the two wings is 2epsilon E_B(L), and S(C|O)=-S_B(L) for their pure joint state. This is an exact realization of entropy stratification with a compensating conditional entropy, and a positive internal excitation load. It does not equate that load to the physical gravitational rest mass of an observer. Entropy of the defect bank increases with unresolved spectral excitation; the empirical DIGIT entropy has the opposite interpretation. Retain both state definitions.

Because h2(t)>=2 log(2) t for 0<=t<=1/2 by concavity, S_B(L)>=2 log(2) E_B(L). Persistent bias therefore grows both internal expected energy and entanglement entropy across successive FUCC scales, under this specified independent-register and fixed-gap encoding. Copies are deliberately paid; coherent shared computation could avoid this expense. An arbitrary reversible encoding of the same label need not have this energy. A large degenerate one-excitation space can support log R entanglement entropy at a single fixed energy; hence no universal mass-entropy proportionality. The paired register is not the underlying state of pi.

Adaptive theorem: fix any C_E,C_S>0 and define L_aff(B) as maximum L in [0,Lmax(B)] satisfying E_B(L)<=C_E and S_B(L)<=C_S. (C_E in excitation units; fixed epsilon converts it to energy.) Then
    pi base-16 normal iff L_aff(B)->infinity.
If normal, for any fixed L every fixed t_hj tends to zero. Dominated convergence applies to E by sum 2^-h and to S by sum h2(2^-h)<infinity (h2 increases on [0,1/2], and h2(2^-h)=O(h 2^-h)). Thus any fixed L eventually satisfies both caps. Conversely on a fixed biased subsequence E_B(L)>=L c-o(1), impossible under a fixed cap with L->infinity. This is a different capacity criterion from MA-05, though both use the same source; neither provides an independent selected upper estimate.

## Hard energy cutoff instead of merely expected energy

The single-wing excitation count N_occ of the specified product state is a sum of independent Bernoulli variables with mean E and variance sum t(1-t)<=E; these are properties of the PREPARED register, not the selected chronology. Project the joint matched bank onto N_occ<=K for fixed integer K>=1. Projection commutes with each wing energy. The conditional state upon success has support at total pair energy <=2epsilon K; failure flag and discarded sector are retained in a full instrument. It is not equal to the original state. For E>K,
    Prob(N_occ<=K)<= E/(E-K)^2
by Chebyshev; also Prob(N_occ>K)<=E/(K+1) by Markov. Define L_hard(B) as maximum depth with success probability >=1-epsilon0 for a fixed 0<epsilon0<1. Monotonicity in depth follows by adding nonnegative independent Bernoulli outcomes; for any fixed L on a normal source E->0, so success->1. On a persistently biased subsequence with L->infinity, E->infinity and success->0. Thus the same iff growing-depth criterion holds. Exact full state of unbounded bank size need not fit a hard finite energy reservoir. The test is a mathematical projection on a prescribed state, not a proved method to create that state and filter it using only that reservoir. An energy-conserving unitary preparation with battery, switching work, controller and causal acquisition still has to be supplied. Reusing excitation budget across shells by a coherent inverse requires actual global access and paid controls; no silent reset.

Comparison of all three criteria (adaptive regularizer in MA-03, entropy-word capacity MA-05, excitation/entropy capacity here): all necessary and sufficient for the original selected normality given their calibrated data, no presupposed convergence rate, and no summability premise. They are not a proof that the authentic observer has such a capacity trajectory. The raw finite phasor bank is deliberately NOT averaged over seeds. The source-fitted measurement choices are declared; a locked or biased completed trajectory is the hostile control.