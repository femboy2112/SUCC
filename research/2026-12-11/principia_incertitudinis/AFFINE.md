# IN-01–02 — Affine uncertainty and logarithmic causal resolution

## Domains and normalization

Use DY-05's half-density representation on L²(R,dz),
    U(a,c)f(z)=a^(-1/2) f((z-c)/a), a>0.
All coordinates and generators initially dimensionless. Translation S_s=e^(-isP), dilation V_a=e^(-i(log a)K), with P=-i d/dz and K=-i(z d/dz+1/2), the self-adjoint Stone generators. On the Fourier side (angular Fourier convention) P=k, K=i(k d/dk+1/2). The dense common test domain of smooth compactly supported momentum functions away from k=0 is sufficient for the commutators below. Each sign sector is invariant. Extensions of inequalities to states with finite requisite second moments can use the corresponding closed quadratic forms; we do not assert every product of unbounded operators is defined on every normalized ray.

    V_a P V_a* = a P, [K,P]=i P.
    V_S V_F - C_SF² >= <P>²/4,

where V_S=Var(P), V_F=Var(K), C_SF=Re< (P-<P>)psi,(K-<K>)psi>. Proof: positivity of the 2x2 Gram of the two centered derivative vectors, imaginary part -<P>/2 in the (P,K) order. This is Robertson–Schrödinger applied to the exact affine law, not a new general uncertainty inequality. Absolute value variant: [K,|P|]=i|P| on both sign sectors and same common domain, giving Delta K Delta |P| >= <|P|>/2, avoiding cancellation for the reflection-symmetric state. Raw P signed mean can vanish; do not apply the nonzero-mean bound to that state.

For p*>0 define Y=log(|P|/p*) by spectral calculus. Invariance of the spectrum under dilation gives V_a Y V_a*=Y+log a. Under the unitary map on each sign branch k=+/-p* exp(y), fhat -> sqrt(p* exp(y)) fhat(+/-p* exp(y)), Y is multiplication by y and K=i partial_y. Thus [K,Y]=iI and Delta K Delta Y>=1/2 for normalized states with finite moments in these canonical variables (standard integration by parts / approximation). The two branches are copies of the same log representation. For Y_16=Y/log16, Delta K Delta Y_16>=1/(2 log16). This is the intrinsic logarithmic resolution pair of this specified affine representation. A real-line log coordinate is not an exact continuous generator on a fixed finite circle/solenoid/Γ register. No reverse clock or negative physical energy introduced.

If one supplies an action unit h0>0 and defines physical-dimension generators P_phys=h0 P, K_phys=h0 K for these dimensionless coordinates, [K_phys,P_phys]=i h0 P_phys and [K_phys,Y]=i h0 I. The value h0 is not fixed by these algebraic facts. In a physical realization, coordinate units and measured energy/time/action calibration determine it. Rescaling the generator units consistently changes the coefficient but leaves dimensionless phase probabilities. This is not a derivation or modification of SI ħ.

## Exact saturating packets

On positive k use alpha>0, r>0, kappa real, with normalized momentum wavefunction
    f(k)=(2r)^alpha / sqrt(Gamma(2alpha)) *
              k^(alpha-1/2) exp(-r k) exp(-i kappa log(k/p*)).
It lies in the form domains needed below, since its log-coordinate wavefunction has decaying tails. Its probability law is Gamma(shape 2alpha, rate 2r), and direct differentiation gives
    K f = [kappa+i(alpha-r k)] f.
Thus <P>=alpha/r, Var(P)=alpha/(2r²), <K>=kappa, Var(K)=alpha/2, C_SF=0. Product of standard deviations is <P>/2 exactly. Consequently fractional translation uncertainty Delta P/<P>=1/sqrt(2alpha) forces Delta K>=sqrt(alpha/2) for this family; the bound Delta K * Delta P/<P> >=1/2 holds generally on positive chirality. The conjugate-log canonical inequality instead has Gaussian saturators in y, not generally these gamma packets in k. These are distinct uncertainty relations. Taking a reference wavefunction is not preparing it from BBP arithmetic.

## IN-02. Entropy in the log coordinate

For a pure normalized state in one sign sector with well-defined finite differential entropies, use unitary angular Fourier transform in y. K has the reflected Fourier variable (sign immaterial for entropy). By the sharp Hirschman–Beckner/Bialynicki-Birula–Mycielski theorem,
    h(Y)+h(K)>=log(pi e).
References: Bialynicki-Birula and Mycielski, CMP 44 (1975), https://doi.org/10.1007/BF01608825 ; Beckner, Ann Math 102 (1975), https://doi.org/10.2307/1970976 . All logarithms natural. The proof here uses their Fourier theorem, not a newly proved entropy inequality. For bin widths delta_y,delta_k>0, if histogram entropies finite, differential entropy <= bin Shannon entropy + log width (conditional entropy on a finite-width interval at most log width). Thus
    H_Ybins+H_Kbins >= log(pi e/(delta_y delta_k)).
For literal support in a y interval of width w, h(Y)<=log w and h(K)>=log(pi e/w). The uncertainty is in measurement outcomes on a specified coherent state, not necessarily entropy of a global pure state or a dissipated heat flow.

More robust finite confidence result without differential entropy assumptions: let P_I be projection onto a y interval of length w, Q_J onto a K interval of length l. The Fourier integral kernel of Q_J F P_I has modulus 1/sqrt(2pi), hence its Hilbert–Schmidt norm sqrt(w l/(2pi)) is an upper bound on its operator norm. For any normalized state with ||P_I psi||²>=1-epsilon,
    ||Q_J psi|| <= min(1,sqrt(w l/(2pi))+sqrt(epsilon)).
Proof by splitting the vector into P_I and its complement. For epsilon=0 all K bins of width l have probabilities <=min(1,w l/(2pi)); min-entropy >= max(0,log(2pi/(w l))). For both chiral sectors the transform is a direct sum; use the same operator norm, or condition on a retained sign. The bound gives an explicit finite operational uncertainty rather than treating a differential entropy as the number of hidden arithmetic possibilities.

These relations require noncommuting observables on the SAME coherent representation. The two classical labels 15g,17g of GE-04 are jointly measurable and jointly determine g; nothing in these facts alone implies complementary quantum observables. A fixed finite pair of SUCC shift and FUCC dilation permutations even has a common uniform eigenvector. Classical source identity, quantum measurement incompatibility, entanglement, and inaccessible records must remain distinct.