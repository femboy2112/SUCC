# GO-01–03 — Positive chronological observer and the one-sided full-shell commutator gate

Direct parent #736 at 38fb978de39d8108cdc5d1a7e80c6a98cafa7c2d. Authorial direction: use the global observer to distinguish the genuine arithmetic distribution from a subjective measurement's own induced defect. The objective law here is the uniform measure on the actual chronological sample with the literal zero seed; it is NOT a Haar average over possible seeds. Read #29 DB1–3 (join actual observations), #604 bidirectional selection (global seed averaging no-go), and #736 SW-04–09. No change to the source.

## GO-01. Source-native positive weight

Use b=16, beta=16^4, d=16, I_B={B<=n<2B:n=0 mod4}, N=|I_B|. Let D^P_n=U^P_(n+d)-U^P_n for the original zero-seeded four-pole BBP source. Let Z(t)=8-8t-4t^2-8t^3-2t^4-2t^5+t^6 be the actual zero-period polynomial and D^Z its original zero-seeded return. Inherit SW-04:

    ell=4 floor(log_beta(B^2)), Q=16^ell,
    xi_n=B^2 D^Z_n/d,
    -1/7<=xi_n<=-1/40 for sufficiently large B.

The last interval follows from D^Z_n=-d/(8n^2)+O_d(n^-3). Extend the marker to every n>=B using the same B and Q. Its genuine integral formula with |Z(t)/(16-t^8)|<=1 gives, for every integer s>=0,

    |D^Z_(n+s)-D^Z_n|
       <=64ds int_0^1 t^(8n)(1-t)^2 dt
       <=ds/(4n^3),
    |xi_(n+s)-xi_n|<=s/(4B).                           (GO-1)

The two factors 1-t^(8d) and 1-t^(8s) are bounded by 8d(1-t) and 8s(1-t), respectively. No extrapolation of monotonicity outside its earlier stated shell domain is needed.

For each fixed nonzero integer h define a_n(h)=e(h Q D^P_n), e(x)=exp(2 pi i x), and use the three SW-05 chart readings

    A_B^j(h)=E_B a_n(h)e(j xi_n), j=0,1,-1.

Here j=+-1 uses the fixed-for-the-whole-run rational comparison coefficient j B^2/(h d Q) of Z. These charts vary with h; the weight below does not. The original source and every faithful replay still use their specified original coefficients. Set

    C_B(h)=A_B^0(h)-(A_B^1(h)+A_B^(-1)(h))/2
           =E_B w_n a_n(h),
    w_n=1-cos(2 pi xi_n).

For large B,

    0<w_*=1-cos(pi/20)<=w_n<=2,
    |w_(n+4j)-w_n|<=2 pi j/B.                         (GO-2)

This is a positive chronological reweighting obtained from two signed source-native chart observations. It is not an independently chosen probabilistic perturbation of pi.

Write x=pi/16, R_n=frac((16^d-1)16^n x), S_n^*=R_(n+ell). Then S^*_(n+4)=beta S^*_n on the circle, and the actual raw/completed return error gives

    |e(h Q D^P_n)-e(h S_n^*)|<=2 pi |h| d Q/B^3,
    |C_B(h)-E_B w_n e(h S_n^*)|<=4 pi |h| d Q/B^3.     (GO-3)

In particular a fixed-h comparison error is O_d,h(B^-1). Translating the sampled shell by ell/4 sampled clocks costs O(ell/B), which vanishes. The selected completed phase law and its normality equivalence are inherited from SW-05/OS-06.

## GO-02. Exact global lag ladder, with a finite paid error

Put W_B^*(h)=E_B e(h S_n^*), bar w=E_B w_n. For an integer 1<=K<=N define the per-clock future average

    F_K(n)=K^-1 sum_(j=0)^(K-1) e(h beta^j S_n^*).

For each j, shifting the chronological average by j sampled clocks costs at most 2j/N. Thus |E_B F_K-W_B^*(h)|<=(K-1)/N. Cauchy–Schwarz under the UNIFORM original clock law gives

    w_* (|W_B^*(h)|-(K-1)/N)_+^2 <= E_B w_n |F_K(n)|^2.

Expand the right side, collect conjugate terms with lag r and starting exponent j, and retain the signed real part:

    E_B w_n |F_K|^2
       = bar w/K
          +(2/K^2) sum_(r=1)^(K-1) sum_(j=0)^(K-1-r)
                Re E_B w_n e(h beta^j (beta^r-1) S_n^*).

For the summand with k=h(beta^r-1), use S^*_(n+4j)=beta^j S^*_n. Reindex the shell. The two boundary segments contribute at most 4j/N (w<=2), and on the overlap the change of weight is at most 2 pi j/B by GO-1/2. Then apply GO-3 at k. This proves the explicit inequality

    w_* (|W_B^*(h)|-(K-1)/N)_+^2
       <= bar w/K
          +(2/K^2) sum_(r=1)^(K-1) (K-r) Re C_B(h(beta^r-1))
          + E_(B,K,h),

    E_(B,K,h)=4(K-1)/N+2 pi(K-1)/B
                 +4 pi d |h| Q beta^(K-1)/B^3.         (GO-4)

This is a signed, positive second-moment inequality on the selected source, not an independent seed ensemble or substitution of absolute pointwise chart differences. The last term may be very large at finite clocks. At each fixed K it vanishes as B->infinity. It also vanishes for K<=(1-epsilon)log_beta B with any fixed epsilon>0 (fixed h,d). No claimed estimate for the actual real resonant sum follows merely from the inequality.

## GO-03. One-sided full-shell real gate and finite witnessing bank

The following is a strict simplification of SW-05's test of all modes over the maximum of contiguous subintervals:

    pi is normal in base 16
      iff for every integer k>=1,
          limsup_(B->infinity) Re C_B((beta-1)k)<=0.   (TARGET GO)

Proof of sufficiency: for fixed h!=0 and K, every h(beta^r-1) is a nonzero multiple of beta-1, and Re C_B(-a)=Re C_B(a). Each real term in GO-4 has limsup<=0 by the hypothesis. Thus limsup |W_B^*(h)|^2<=2/(w_* K). Now send K->infinity. This is the inherited original selected normality criterion, since the delay shift is o(B). No interchange of K and B limits.

Necessity: if pi is normal, the selected fixed-h chronological prefix sums are o(T), hence every contiguous subinterval of a shell (including its O(log B) delay shift) has unnormalized sum o(B), uniformly in the interval. Abel summation with the bounded weight and bounded total variation in GO-2 proves E_B w_n e(h S_n^*)->0 for every fixed h. GO-3 transfers this to C_B(h). In particular the stated one-sided upper bound holds.

Quantitative obstruction: if there are fixed h!=0, epsilon>0 and unbounded witnessing shells with |W_B^*(h)|>=epsilon, fix K>=16/(w_* epsilon^2). The left side of GO-4 is eventually >=w_* epsilon^2/2, bar w/K<=w_* epsilon^2/8, and E_(B,K,h)<=w_* epsilon^2/8 eventually on those shells. Since (2/K^2)sum_(r=1)^(K-1)(K-r)<1, some r in {1,...,K-1} has Re C_B(h(beta^r-1))>=w_* epsilon^2/4. A fixed such r occurs on a further unbounded subsequence. Hence the failure must appear as POSITIVE real signed resonance in a finite lag bank depending only on that fixed witness. The marker's sign/arc and complete chronological weighting are load-bearing.

An alternative global-observer proof for the stronger zero-real-mode condition: define the probability measures of S^* with weights 1 and w/bar w. Both families' subsequential limits are beta-invariant by the shift-and-variation argument, and the first is dominated by (2/w_*) times the second. If every real Fourier coefficient of the weighted limit at multiples of beta-1 vanishes, its image under multiplication by beta-1 has Haar symmetrization (average with its reflection). This image is absolutely continuous, so the weighted limit and its dominated unweighted limit are absolutely continuous as well, by the finite covering's null-set property. A beta-invariant absolutely continuous probability is Haar: its Fourier coefficients are constant along beta-rays and Riemann–Lebesgue makes the nonzero ones vanish. The lag-ladder proof also handles the one-sided condition without requiring every real coefficient vanish a priori.

Hostile lock: for a coherent completed output S^*=0 with the same slow marker, the ideal real weighted coefficients are bar w>=w_*>0, so this test DOES distinguish that global law. The marker-based smoothing of a subjective chart may still pass, but the faithful symmetric commutator fails. This control is not another source-exact BBP run. A single negative weighted term, a finite collection of zero coefficients, positive unpaired energy, or source identification alone does not prove the all-mode upper bound. The source-specific estimate TARGET GO remains open; this theorem removes interval maximization and imaginary parts from the required verdict.

Ledger: GO-01–03 are exact source-native transport and paper inequalities in the declared observation. The actual unconditional upper bound for the signed resonances has not been obtained.
