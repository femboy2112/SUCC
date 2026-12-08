# GO-08/09 — The signed objective commutator as a common spectral field

The goal is to compare observer reports in a common clock and phase basis. We use the actual marker from SW-04, not an arbitrary random phase. The new finite bound controls the observer trial spectrum and the binary clock characters simultaneously. The remaining unknown is how the actual selected phase couples to that spectrum across radix frequencies.

## GO-08. A Fejer-majorant bound, with no logarithmic loss

Use I_B as above, N=|I_B|~B/4, c_n=n/4. By SW-3 the actual rational marker xi_n lies in a fixed arc of length <1/4 for sufficiently large B and
    xi_m-xi_n >= (m-n)/(512 B) for m>n in the shell.
For any bounded complex signal |a_n|<=1, any integer M>=1 (use M a power of two for a binary clock register) and J>=1 define
    Phi_B(j,r) = (1/N) sum_n a_n e(j xi_n+r c_n/M),
    |j|<=J, 0<=r<M.
This is an exact signed trial/clock observation of the same chronology. It may use a_n=e(h Q_B D^P_n), or one half of the signed commutator signal a_n=e(h Q_B D^P_n)(e(xi_n)-1)/2.

Set K=2(J+1) and use the elementary Fejer kernel
    F_K(t)=sum_(|j|<K)(1-|j|/K)e(jt)
          =K^-1 |sum_(a=0)^(K-1)e(at)|^2.
It is nonnegative, and F_K(t)<=min(K,1/(4K ||t||^2)) with F_K(0)=K, by the finite geometric sum and |sin(pi t)|>=2||t||. All coefficients at |j|<=J are at least one half. Exact finite orthogonality over the clock characters gives
    sum_(r mod M) sum_(|j|<=J)|Phi_B(j,r)|^2
       <= (2M/N^2) sum_(n,l:c_n=c_l mod M) F_K(xi_n-xi_l).
There is no absolute-value averaging of the original signed commutator itself; the bound results from positive kernel expansion. The complex a_n factors were bounded by one after that expansion.

Within each clock residue, the rth neighbor in chronological order has physical separation >=4 M r, hence marker separation >=M r/(128 B), with no circle wrap of the differences. The row sum of the kernel is at most
    K+2 sum_(r>=1) min(K,4096 B^2/(K M^2 r^2))
       <=3K+256 B/M.
For the last inequality set A=64 B/M; if A/K>=1 split at ceil(A/K) and bound the remaining reciprocal-square tail by its integral, and otherwise use sum r^-2<2. Consequently
    sum_(r mod M) sum_(|j|<=J)|Phi_B(j,r)|^2
                 <= 2M(3K+256B/M)/N
                 << 1+M(J+1)/B.                    (GO-10a)
This is a uniform finite global observation-band bound, with an absolute constant, for every signal a, including the hostile coherent lock. It does not imply that any specified low-frequency trial/clock coefficient vanishes. The same result for the full commutator signal costs a factor four. The source-specific marker spacings and the actual clock residues are essential to this particular uniform bound. No claimed bound on a two-dimensional bank of INDEPENDENT real pi phase frequencies follows.

There is also an improvement of SW-8 for arbitrary retained finite label partition Gamma with C_B nonempty cells, independent of trial j, and any nonzero integer h:
    (1/L) sum_(j=1)^L E_Gamma
        |E_B[a_n e(h j xi_n)|Gamma]|^2
           << (C_B/N)(|h|+B/L).                     (GO-11)
Proof: as in SW-8 a row has at most O(|h|+B delta) other samples with ||h(xi_n-xi_l)||<=delta. This counts all near-resonant integer centers and uses the lower marker spacing. Replace the absolute geometric sum in SW-8 by the nonnegative Fejer kernel of order K=2(L+1); the positive-j band has weights >=1/2. For each row the central band of radius 1/K costs O(K|h|+B). At dyadic radius 2^v/K the kernel is O(K 2^-2v); summing O(|h|+B 2^(v+1)/K) sample counts over those bands costs O(K|h|+B) as well. The same bound holds on any subset cell. Expanding each squared conditional sum, applying that row bound, then weighting the cells by their actual mass gives GO-11 after division by L. The logarithm in the earlier absolute first-power kernel estimate is removed by the squared-denominator Fejer tail. This is an actual improvement for the null-gauge finite trial instrument, not a selected pi Weyl saving.

frame_probe.js checks exact rational upper envelopes of the kernels in the actual marker records at two shell sizes. It does not evaluate approximate complex kernel phases and claim exact equality. The proof of GO-10a and GO-11 is analytical; finite tests calibrate their inputs.

## GO-09. The limiting signed objective frame and its radix covariance

Fix a stationary subsequential joining nu from GO-04, and let s in T be the real evaluation of the original completed return digit stream. Let G=(u,c) be the full clock, with law du times Haar_2. For fixed nonzero integer h define the global conditional field
    f_h(u,c)=E_nu[e(hs)|G].
This is a bounded complex function, defined almost everywhere in a FIXED common L2 space. It is not a function of changing finite ranks without specifying a joining. The subjective frame weight is
    xi(u)=-1/(8u^2), w(u)=e(xi(u))-1.
The multiplier w is bounded away from zero and has bounded magnitude on [1,2]. For each integer j and each continuous character chi of Z_2 define
    C_(h,j,chi)=int f_h(u,c) w(u) e(j xi(u)) chi(c) du dc.
These are actual limits of the finite calibrated signed delayed commutator from SW-05, augmented by the null trial phase e(j xi_n) and the fixed binary clock character chi(c_n). Indeed the marker converges uniformly to xi(u_n), the raw delayed phase is at distance O(B^-1) from the completed return, and all these fixed tests are continuous on the compact joining (the circle evaluation of digit sequences is continuous). This gives the explicit, signed common basis and pays the moving raw/completed transport. No arbitrary complex phase was attributed to a source-independent score.

The map t=xi(u) is strictly increasing from -1/8 to -1/32, with derivative 1/(4u^3). Extend
    F_h(t,c) = w(u(t)) f_h(u(t),c)/xi'(u(t))
by zero outside this arc on T x Z_2. It is square integrable. The displayed C are exactly its Fourier coefficients with the plus-sign convention (or the negatives of the indices in the minus-sign convention). Parseval on the compact product gives the exact identity
    sum_(j in Z, chi in dual Z_2) |C_(h,j,chi)|^2
       =int |w(u)|^2 |f_h(u,c)|^2 / xi'(u) du dc.    (GO-13)
Classical Fourier orthogonality can be proved here by first using finite binary-residue partitions, Fourier series on T and their density; no general physical orthogonality is assumed. The right side lies between c0 ||f_h||_2^2 and C0 ||f_h||_2^2 for positive absolute constants. For example take c0=4(2 sin(pi/32))^2 and C0=32(2 sin(pi/8))^2. Thus this is a complete observation frame for the signed CONDITIONAL defect on the global clock. High trial-frequency energy escaping finite observers is now measured in a single limit space. Parseval does not on its own imply any decay with h.

Stationarity (GO-6) yields the exact covariance
    f_(beta h)(u,c)=f_h(u,c+1).
To see this, test against a bounded measurable clock function g; invariance converts int g(u,c)e(beta h s) to int g(u,c-1)e(hs), and change variables in the Haar clock. Consequently
    C_(beta h,j,chi)=chi(-1) C_(h,j,chi).             (GO-14)
Both magnitude and total frame energy are invariant along each radix-frequency ladder. This is an actual shared-history constraint in the global observation space. A clock translation rotates a signed coefficient in a specified arithmetic character, rather than deleting its norm.

If pi is normal, GO-05 proves independence of s and the full clock in every such joining. Thus f_h=0 and every coefficient (GO-13) vanishes for h!=0. Conversely if pi is nonnormal, pick the same fixed h!=0 and source-witnessing shell subsequence as SW-05/LD-06; extract a joining with |int f_h|>=epsilon. Then
    sum_(j,chi)|C_(h,j,chi)|^2 >= c0 epsilon^2.
Some finite trial/clock spectral bank captures positive energy, and by GO-14 that SAME signed bank carries it at every frequency beta^a h. In fact a nonzero unconditional witness guarantees some coefficient with trivial clock character chi=1: integrate f_h over c, then use the same invertible marker frame on T. This is the objective signed-witness condition, not a requirement that every subjective observer see a defect. It remains true if high-resolution output-dependent policies lock or decorrelate their own local readings.

A sufficient further proof target is an all-shell estimate on the original signed commutator whose limit forces sublinear accumulated frame energy along one radix-frequency ladder for each fixed h (or even the decay of one such fixed nontrivial surviving bank after estimating all candidates). In particular, a uniform bound on
    sum_(a=0)^(R-1) sum_((j,chi) in F)
                   |C_(beta^a h,j,chi)|^2
that is o(R) for every fixed finite bank F and every stationary joining forces all coefficients to vanish by GO-14. This is only a scoped sufficient gate, related to the earlier global Fejer ladder of #471; no actual selected source estimate of this kind has been established. GO-10a controls the trial and clock axes for a SINGLE h but cannot sum across the radix axis: even a coherent lock passes that bound. Do not infer a contradiction by summing one bound across changing h or ranks without uniform arithmetic control.

Verdict: the genuine null path provides an objective signed frame and a sharper finite conditional mixing bound, and the full clock is a zero-rate factor. The global observer can account for spurious conditional/feedback defects, but it still has to measure the original signed nonnormality witness. The remaining estimate must exploit the literal four-pole weights at the selected zero seed, not the geometry of the observation system alone. Pi normality, R0, HARMONICA and RH remain OPEN.

