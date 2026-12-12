# RS-05–06 — The source does not return exactly; isolate the signed mode

## RS-05. An unused high-prime bank detects every distinct within-cycle source phase (PROVED LOCAL; fixed-progression PNT imported)

Work at the RS-04 five-bank **scalar** schedule, T=8R=O(B^(5/11)), so T²=o(B). Fix a nonzero real Weyl frequency h and fixed native character multipliers l_p. Write x_n={U_n}, and the literal complement
    g_n=e(h U_n - sum_p l_p y_p(n)),   e(t)=exp(2 pi i t).

For every fixed small eta>0 and sufficiently large B there exists a prime q=1 mod8 in (8B,8(1+eta)B-7] with ord_q(16)>T. Indeed PNT in the fixed progression gives asymptotically a positive constant times B/log B primes in this interval. Primes there of order <=T divide product_(k<=T)(16^k-1), whose logarithm is O(T²). Each such prime contributes at least log(8B), so at most O(T²/log B)=o(B/log B) are bad. For B large q is outside the five fixed primes and q does not divide h. Choose the earliest qualifying birth t=(q+7)/8 in (B,2B); the fixed-eta result implies t-B=o(B). No effective numerical onset or prime-gap rate claimed.

The literal q-birth occurs at the first pole 8t-7=q with coefficient 4. Through 2B-1 all denominators <16B<2q and there is no other q occurrence in any lane; q²>16B. Hence q U_n is q-integral, and for n>=t,
    q U_n mod q=4*16^(n-t) mod q.
For any distinct n,m after t with |m-n|<T, the residues differ by the order certificate. The native terms y_p have denominators powers of the five other primes, so multiplying their difference by q gives zero modq. Therefore
    q [h(U_m-U_n)-sum_p l_p(y_p(m)-y_p(n))] mod q != 0.
This proves the bracket is NOT an integer, and g_m!=g_n. It is an exact arithmetic distinction, not a macroscopic lower bound on the real circular distance. It survives removal of any additional independently declared phase compensation with q-integral phase differences (but not arbitrary removal of the true q source mark).

All full T-cycles after t and their conditioned n mod8 subcycles have this injectivity for every distinct pair of clocks. At most (t-B)+T=o(B) clocks of the full cycles lie in cycles not wholly after t, in addition to the already flagged remainder mass o(B). For every nonzero within-subcycle grid translation a, on all these good subcycles
    g_C(d+a) conjugate(g_C(d)) != 1
for every d. Thus a demand for *exact* relative echo closure on all distinct retained source-clock comparisons is too strong for the original arithmetic source, even though work-register reset is always possible in the declared finite reversible model. This theorem does not assert a nonzero limiting average real chord or refute asymptotic whiting out. The modulus of a rational denominator can grow; nonzero exact phase may be arbitrarily small. It is especially incorrect to identify exact q-primary separation with a fixed real phase gap.

Because g_C is injective, the exact complement label determines D on each good C. For uniform N in G the conditional information in the **full exact** complement obeys
    I(D;g_N | C,N in G) >= (1-o(1)) log R,
and always <=log R. The finite q-primary residue already suffices on good subcycles. This proves that increasingly complete source identification can retain all within-cycle arithmetic information despite local product whitening. It does not bound mutual information at a fixed coarse real readout, and does not imply a large fixed Fourier coefficient. Contrast DE-06's quantized sufficient MI criterion; full exact conditional independence is not a reasonable necessary condition for normality. Preserve the order of limits.

Finite independent controls in echo_probe.py use smaller two-bank cycles of 15 clocks (j_3=j_5=2) for direct Fraction access to real source phases; choose q>8B, q=1 mod8, ord_q(16)>15. They verify 1650 actual nonreturn differences on the after-birth complete cycles in B=128,256,512,1024. The asymptotic five-bank theorem above is analytical, not an extrapolation of this smaller experiment.

## RS-06. A narrower mode-resolved echo, and calibrated actual-source results (PROVED LOCAL identity and conditional criterion)

RS-02's total Dirichlet energy includes all Fourier modes of the complement. A genuine whitened output need not make the complement itself nearly constant. The sharp comparison is the selected mode ghat_C(-l), not the whole phase function. For any shift a with lambda_l>0, consider f_C(d)=g_C(d+a)-g_C(d). Its Fourier projection onto chi_(-l) has squared norm exactly
    ||P_(-l) f_C||²=lambda_l |F_C|².
This is just the declared character translation eigenvalue, not a claim that the full echo vector tends to zero. If per-cycle filtered power tends to zero on average, then selected cancellation follows. More precisely, on the orthogonal sum over C with weights its actual mass, let k(C,d)=conjugate(gamma_C) chi_(-l)(d) (equivalently pair f with the target A, using conjugate-linear first inner product). Choose the unit vector k so that <k,f>=E_C gamma_C E_d chi_l f_C, with <.,.> conjugate-linear first argument; the displayed k satisfies this. Then
    |<k,f>|²=lambda_l |E_C F_C|².
Thus the *coherently aggregated* rank-one filtered return is equivalent to cancellation on accepted clocks, and, since epsilon->0, to the actual full-shell fixed-h condition. This is an instrument/identity, not an estimate of the coefficient. A proof of normality needs every fixed primitive h and the source/tail transport; no free physical projection or speedup assumed. It permits large non-target phase currents and cancellation between cycle labels. Keep phase orientation, source version, rejected mass and independent calibration.

For the genuine completed source z_n={U_n+T_n}, fixed h, |W_B^raw(h)-W_B^completed(h)| <= 2 pi |h|/(8B+1)^2 from the original tail bound. Thus a source-derived cofinal calibrated filtered or stronger unfiltered echo bound for all required fixed h would imply normality by the existing Weyl/shell criterion. No such new upper decay is proved here.

**Actual finite calibration.** The separate local Python echo_probe.py reconstructs exact Fraction raw U_n mod1 through n=2048. It forms only actual complete 3/5 cycles with 15 distinct normalized pairs, retains excluded fraction, chooses h=l_3=l_5=1 and additive digit translation a=(1,0), lambda=3. It computes certified component intervals for e(phase) using a rational mesh of size 2^18, independent Machin bounds on pi, degree-31 Taylor remainder <=4^32/32!, rational output rounding 2^-24. Per-component error at most 7843017578381/256000000000000000; exact rational intervals are in echo_receipt.json. On retained actual clocks:

| B | retained | unfiltered D(a) (approx midpoint) | selected Weyl power (approx midpoint) |
|---:|---:|---:|---:|
|128|90|1.80917|0.0197415|
|256|165|1.93242|0.0155307|
|512|450|2.03545|0.0018284|
|1024|975|2.00993|0.0020141|

In all four cases the exact upper bound on selected power is below the exact lower bound on D/3. The locked control x_n=0 with identical native labels gives g=conjugate(A), D=3, selected power 1 exactly. The independent phase evaluation encloses the locked D. These observations do not establish any asymptotic trend; they show the large slack of the unfiltered return criterion on actual small shells and confirm the exact local source distinction. The probe is a calibration on the smaller two-bank grid, not a completed five-bank real estimate.

The correct next attack is to use source supports/prime-birth chronology to control the **specific signed selected coefficient** in the five-bank (or other authentic) echo, while keeping exact high-prime source marks and permitting phase information at finer scales. Subtract a separately calibrated observer reference at the operator level; do not define it to remove the actual complement. Prove a source-specific bound which fails the q=7 rational-completion shadow from RT-06/RS-04, not just clean work and uniform local marginals. This is a precise implementation of the author's proposed null-vacuum contract, with its present boundary exposed.
