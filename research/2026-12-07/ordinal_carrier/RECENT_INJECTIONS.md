# How far into the past must the same-prime residual reach?

**Source result.** For every fixed β>1/2 (take β<1), the prime-specific part of the unresolved BBP residual can be restricted to the last O(B^β) physical clocks and to a denominator O(B^β). All older same-prime history can be put on the carrier side while preserving a positive-rate obstruction at logarithmic real resolution. This holds separately for 5, 37 and 73 on the same stride-four physical clocks. It also holds after any prescribed fixed number of older carrier readings at most choices of their lags. The word budget may depend on β and the number of readings. The other-prime part still includes its full history. The result localizes one possible source of information and gives a test that also admits purely joint explanations.

## Move the old component exactly, including at resets

Use the original U_n, lag d=16 and source forcing r(n) of [DC-01/02](../../2026-12-06/interferentia_deep_carrier/CONVOLUTION.md). Keep its shell-frozen deep threshold and its original three low readouts. Add cuts at intervals of width W=ceil(B^β) starting at B, and at every octave containing an address divisible by p^{J_p}, for each of the three primes, where J_p=ceil(log_p W). Include B, the original cuts, and the extension through 2B+d. Take t(k) to be the **last reset through clock k**, including injections at k. All identities below use the circle and are independent of the choice of representatives.

For one chosen prime set

    L_p(k)=16^{k−t(k)} ρ_p(U_{t(k)}),      f_p(k)=ρ_p(U_k)−L_p(k).
    Ahat_n=L_p(n+d)−L_p(n),                j_n=f_p(n+d)−f_p(n),
    z_n=D_n−ρ_p(D_n),                      D_n=U_{n+d}−U_n.

Then D_n=Ahat_n+j_n+z_n modulo one at **every** shell start. By the finite recurrence f_p(k) is the sum of 16^{k−i}ρ_p(r(i)) over t(k)<i≤k. Any new tap with denominator divisible by p^{J_p} has already triggered a reset and cannot occur in that open-left sum. Hence the denominator of f_p(k), and of the fresh term j_n, divides p^{J_p−1}<W for W>1. All its contributing times lie in (n−W,n+d]. The equality includes starts crossing a high-valuation injection because each endpoint uses its own reset. The old shallow history and the deep state at the reset are both retained in L_p. This extends the [parallel old/fresh source calculation](../../2026-12-06/interferentia_ordinal_strands/fresh_probe.js).

At a start whose return stays in one refined interval with left endpoint t,

    Ahat_n=(16^d−1)16^{n−t}ρ_p(U_t).

The difference from the original deep carrier is the same rotation of the old *shallow* p-state. This shallow fraction has denominator dividing p^{K_p(B)−ell_p}, with K_p(k)=floor(log_p(8k)) and ell_p=floor(θ log_p B), by DC-02. In the numerator at conductor p^{K_p(n)} the difference therefore vanishes mod p^{ell_p}. The new carrier retains exactly the original low readout on each good interval. Its numerator valuation is the same bounded ν_p as the deep carrier once ell_p exceeds the source-specific loss bound. The new observable can have jumps at resets; those returns are kept in the finite law and charged their full mass in the analytic comparison.

## Cost of the additional cuts

Condition on the original three local readouts and fixed address M=36, adding the refined interval label and giving cut starts singleton labels. There are O(B^θ+B^{1−β}) intervals because a p^{J_p} hit is spaced on the scale W up to fixed constants. Inside each interval the observation classes still comprise at most O(B^{3θ}) progressions with the same step and low periods as before. For every character frequency h with p^{K_p(B)−ell_p} not dividing h, the per-progression complete/incomplete bound for Ahat is O(√B log B) exactly as in DC-03/04: its full unit numerator changed, its valuation and multiplying unit did not. Normalize and add clipped progression endpoints. The average absolute conditional Fourier coefficient is

    O((B^{4θ−1/2}+B^{1/2+3θ−β}) log B).

Bad singleton returns cost O_d((B^θ+B^{1−β})/B), within this bound. The estimate is uniform over the three primes. No hypothesis on the statistical distribution of the old shallow offset is needed.

For the original DC-06 precision q=(16⁴)^floor(log_{16⁴}(B)/16), retain θ=1/16. To get the one-word, two-time or three-time product-bin estimates, the extra progression term above costs at most q^w (log B)^w for w=1,2,3 respectively. Thus it tends to zero polynomially up to log factors when β>(11+w)/16. This gives the respective reset thresholds 3/4, 13/16 and 7/8 at the original resolution. Use the same frequency truncations and lag ranges as [the unrefined proofs](PRIME_LAG_SCREEN.md). Window-edge error for a proposed lag span B^τ is O((B^τ+d)(B^θ+B^{1−β})/B), which vanishes at the respective lag ranges. Off those edges the old-to-new window is a single rotation, and its local labels are reconstructed from the initial refined label.

### A shorter interval at the original word budget

At θ=1/16 the sufficient exponents at the original q improve to β>21/32, 23/32, 25/32 for w=1,2,3, respectively. On each refined plateau and fixed raw address, a bounded weight chosen from the three low labels is periodic of period P_low≤O(B^{3/16}). Its normalized discrete Fourier coefficients have absolute sum ≤√P_low by Parseval. Write v for the valuation at p of the combined frequency of the w time readings. At p^v≤B^{3/16}, before splitting by low labels the principal-unit orbit has period comparable to B/p^v. Intersect the plateau with intervals of length O(B^{13/16}) if necessary. The modulated estimate in DC-03 bounds each time-Fourier mode by O(√(B/p^v) log B), because the interval has length at most a constant times the orbit period. At p^v≥B^{3/16} use the original P_low separate progressions and the frequency-reduced square-root cost O(√(B/p^v) log B) on each. Its conductor exceeds the progression's constant-orbit threshold by the lag-screen congruence. Either case costs O(B^{1/2+3/32} log B) per interval. The number of analytic pieces is O(B^{1/16}+B^{1−β}+B^{3/16}). Normalization and quantization now require β>(19+2w)/32; the extra analytic splitting term tends to zero even for w=3. The largest true observation window B^{2/3} remains shorter than the permitted reset age in the w=3 regime. The refined-interval label may be retained; disclosing the exact age in that interval as well would disclose the physical clock.

## Arbitrarily close to the square-root scale

Fix an integer w≥1 counting all observed carrier words, including the present. If β is close to 1/2 choose a shorter growing word and a shallower growing local measurement than the DC-06 numerical schedule. One explicit choice is

    θ=c=min((β−1/2)/(2(w+3)), 1/(16w(w+1))),   s=(w+1)c,
    b=16⁴,    L=floor(c log_b B),   q=b^L,      R=floor(B^{1/3}).

Take w−1 increasing stride offsets from [1,R] and also observe at offset zero. The latest word is the target. For w=1 there are no old offsets to select. For w≥2 the fraction of excluded tuples is O(B^{w s−1/3}), which tends to zero. To see this, enumerate nonzero character vectors |h_i|≤B^s and exclude a tuple if Σ h_i b^{r_i} vanishes mod p^{K_p(B)−ell_p}, taking r_0=0. A lone nonzero constant coefficient cannot vanish. Otherwise hold all offsets except one with a nonzero coefficient fixed. Dividing out its valuation leaves at most one possible value of the free offset in [1,R], since the modular period is ≫B^{1−θ−s}>R by the same prime-power lifting in the lag proof. Count O(B^{w s} R^{w−2}) excluded tuples per prime and take the finite union over primes. The total number of increasing tuples is comparable to R^{w−1} at fixed w.

Use the w-dimensional Erdős–Turán–Koksma bound inside each starting observation cell, then average. The joint q-bin total variation cost is at most a constant depending on w times

    B^{w c} [ B^{-s} + (log B)^{w+1}(B^{4θ−1/2}+B^{1/2+3θ−β}) ]
       + O((R+d)(B^θ+B^{1−β})/B).

All powers are strictly negative under the displayed choice. This gives polynomial convergence to independently uniform q-bins jointly with the actual intervening local transcript. The constants need not remain uniform when w changes. For a strictly past observer keep completed old records only. For a fixed number of separated offsets there are still a positive fraction of all tuples with every required old measurement closed by n. Thus one can approach the exponent 1/2 from above while retaining a positive coefficient in L against log B at each specified β and w. The boundary β=1/2 is unresolved by these estimates.

## Did the fresh same-prime injections supply the information?

Let A,J,Z be the q-bins of Ahat,j,z. Write W₀ for the retained local transcript and the allowed old carrier readings. The conditional law of A given W₀ is exponentially close in L, on average, to uniform. The raw sum of three bins has a carry in {0,1,2}; completion of the actual return adds at most one circular bin eventually. Use the five shifts −1,0,1,2,3 in the atypical-word test. Shuffle **A independently of the pair (J,Z) inside W₀**. This keeps the actual marginal dependence of the two residual channels. The translated-word count in [CS-01](CONDITIONAL_SHUFFLE.md) again gives shuffled mass ≤K exp(−κL) for every fixed tested word and tolerance. On a nonnormal subsequence the common atypical completed-word event has genuine mass ≥a, and for any κ'<κ a fraction ≥a−o(1) of starts has total log likelihood T≥κ'L at all three primes. The lag and low-information selection arguments in [the adaptive-lag proof](ADAPTIVE_LAGS.md) still apply with (J,Z) as one marked residual object.

At a genuine record define T=log[P(A|J,Z,W₀)/P(A|W₀)], s_J=log[P(A|J,W₀)/P(A|W₀)] and s_Z analogously. Its two conditional increments are T−s_J and T−s_Z. Since

    T = max(s_J,s_Z) + min(T−s_J,T−s_Z),

on each such record at least one of the following holds: the fresh p-channel alone gives ≥T/2, the other-prime channel alone gives ≥T/2, or **both** conditional gains after the other channel is known give ≥T/2. These possibilities may overlap. The last alternative explicitly retains synergy. Two equally informative independent direct shares show the 1/2 cannot increase for arbitrary instruments. On averaging, the corresponding chain rule is I(A;J,Z|W₀)=I(A;Z|W₀)+I(A;J|Z,W₀). The authentic source question is which joint conditional likelihoods survive on the atypical output times.

A finite rival illustrates why a strict conductor gap alone cannot exclude synergy. Let P and D be powers of p with pD dividing P and D≫q. Draw a uniformly on the numerators congruent to 1 mod p at denominator P, take T independently uniform modulo D, and put j=−T/D mod 1. At another prime denominator K≫q put z=ceil(K{T/D−a})/K mod 1. The sum a+j+z has fractional part <1/K, so its entire measured word is zero. The p-carrier has exact conductor P and the fresh p-term has conductor at most D. The two p-terms are independent. The law of z is exactly independent of T because the carrier coset is invariant under translation by 1/D. Given a, the phase before rounding to K is a rotated D-grid. Each q-bin of z has conditional probability 1/q+O(1/D+1/K), uniformly in a, by counting grid points and accounting for endpoint rounding. Thus each individual channel has vanishing relative deviation in these bins as q/D+q/K→0, even though together they force a constant output. This rival preserves denominator types and a precision gap; determining the joint likelihood on the original path requires the actual injections.

## One residual shared by all three prime carriers

The finalized parallel [quartic strand theorem, OS-01–04](../../2026-12-06/interferentia_ordinal_strands/STRANDS.md) proves a different joint high-real-bin estimate, including absorption of each old shallow p-state. Its [OS-05–08](../../2026-12-06/interferentia_ordinal_strands/ORDINAL.md) already gives a positive mean information rate for **one common residual** conditioned on the other two contemporaneous carrier words. The source-specific consequence below localizes that common residual, keeps every cut, and identifies a shared set of individual high-likelihood times.

Use its actual θ=5/24, q=(16⁴)^floor(log_{16⁴}(B)/1024), natural plateau starts and address. Every natural plateau has length O(B^{19/24}), since any octave containing a multiple of T_p=p^{K_p(B)−ell_p+1} is a cut, including silent lanes. Apply the endpoint-reset formula on just these natural plateaus, with the same t(k) for all three primes. At every start each j_p has age O(B^{19/24}) and denominator dividing T_p/p=O(B^{19/24}). Put z_out=D_n−Σ_p ρ_p(D_n). This gives the exact common residual Σ_p j_p+z_out, with the p-sum over 5,37,73. On all good starts the three reset carriers are precisely the ones in OS-04. OS-03 yields the joint conditional total-variation error O(B^{−5/1024} log³ B); arbitrary changes on the cut starts cost O_d(B^{5/24−1}). Both errors decay exponentially in L=log_{16⁴} q.

For each i give the observer Λ and the *other two current carrier bins*. The target carrier bin A_i remains conditionally uniform up to twice the preceding error in averaged total variation. Hold the four residual bins (j_5,j_37,j_73,z_out) together in the conditional shuffle. A sum of seven input bins has carry 0,…,6 and completion moves the result by at most one more bin. The same translated-word test, with shifts −1,…,7, gives an exponentially rare shuffled event for every i. Therefore along a nonnormal subsequence a common positive fraction of actual times would have a large genuine record likelihood at **each** i, relative to the corresponding shuffle of this *same four-channel residual*. In the fresh/other split above one may take J to be the vector of the three recent-injection bins and Z to be the outside-prime bin. Conditioning on the other two carriers is paid for by the joint quartic theorem. This paragraph uses its slower word budget and has no additional old-word or near-square-root-window claim.

**Evidence and boundary.** The [source replay](reset_source_probe.py) compares both endpoint resets, direct recent injections and a full arithmetic decomposition. The [typed synergy control](conductor_synergy.py) counts a locked finite model with both prime types. All asymptotic rate statements above are paper deductions from the original low-mantissa/arithmetic completion bounds. The square-root cutoff is an achieved sufficient range; no optimality or proof of normality follows.
