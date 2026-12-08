# HB-04–07 — Authentic mixed-place predecessor defect and a signed collision target

The positive direction is to measure the actual primitive inverse-seam defect, with the shared future occupancy subtracted. This uses #740 FW-04/05 and #739 CARRY_CUT (77f7f11a5c38d697d1b44409bfb8c81d3dc6d272) as donors, but the statistic below is different: it does not condition on the complete physical clock, and it tests a signed centered branch collision rather than the uncentered conditional residue collision BF-8. Use the every-tick raw register in parallel #741 SINGLE_RESIDUE_ENERGY (5a629e0e50b5da87720dfe67ab8cb5cd7078d75c), to retain the small alphabet b=16 and avoid the large moving delay multiplier. No change of seed, forcing, or normality verdict.

## HB-04. A separating primary port on the literal rational source

Write
    U_0=0, U_n=16 U_(n-1)+r(n),
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    x_n=frac(U_(n+1)), B<=n<2B.
The inherited positive moment formula gives circular distance to z_n=frac(16^n pi) of O(n^-2). Both U_n and x_n are 2-integral rational numbers: the reduced denominator of r(n) is odd, as seen from its exact form
    r(n)=(120 n²-89 n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)].
The identity follows by ordinary common-denominator algebra and was checked at the first 255 clocks by a separate four-tap Fraction recurrence. No independent sampling of 2-adic and real coordinates.

At an arbitrary r-digit cut m=16^r, define
    y={m x_n}, A=floor(m x_n).
Since m x_n is divisible by m in Z_2, we get
    A=[-y]_m.                                        (HB-3)
The brackets mean rational reduction mod m with inversion of the odd denominator. This exact decoder is not the identification of real and 2-adic digit orders. The real future y alone in a coarse real bin loses A; the same rational future evaluated at the binary place recovers A exactly. In particular for the one-step cut b=16, put y_n={b x_n}, a_n=floor(b x_n)=[-y_n]_b. This is the raw multiplicative projection at one clock, NOT automatically the next raw state: x_(n+1)={y_n+r(n+2)}. Retain that distinction. Formula HB-3 holds regardless of raw/completed bin seam differences. It is a finite source-specific analogue of the reversible archive of HB-01.

For exact finite calculation use any common odd L divisible by the odd lane denominators through the last clock. With x_n=X/L and 0<=X<L, Euclidean division
    b X=a_n L+Y, 0<=Y<L
gives y_n=Y/L and a_n=[-Y L^(-1)]_b. Two such future fractions y_n=Y_n/L_n, y_m=Y_m/L_m with possibly reduced distinct odd denominators have identical branch labels precisely if
    Y_n L_m-Y_m L_n=0 mod b.
Only the signed cross-products of the original rational histories and real future bin comparisons are needed. No floating-point phase estimate in the statistic.

## HB-05. Exact primitive seam excess after subtracting the observed future

For any q>=1 retain the future bin v_n=floor(q y_n), and the predecessor a_n. Define counts
    N_(a,v)=#{n in [B,2B): a_n=a, v_n=v},
    N_v=sum_a N_(a,v).
The genuine uniform inverse seam reference at this resolution retains the ACTUAL future marginal N_v/B and assigns it equally to each predecessor branch. This is not independent reseeding or substitution of a Haar future. Define
    E_B(q)= (q/B²) sum_v [ b sum_a N_(a,v)²-N_v² ]
          = bq sum_(a,v) (N_(a,v)/B-N_v/(bB))² >=0.   (HB-4)
All terms are exact rational. Equivalently it is sum_v q (N_v/B)² times chi-square of the conditional predecessor law against uniform (zero term for empty v). The shared future density and branch imbalance are distinct. The unconditional future law need not be uniform for the observed branch statistic to vanish.

The exact signed source expression, using HB-3, is
    E_B(q)=q/B² sum_(n,m in [B,2B))
                  1_{floor(q y_n)=floor(q y_m)}
                  (b 1_{[y_n]_b=[y_m]_b}-1).          (HB-5)
Thus the diagonal contributes exactly q(b-1)/B, and pairs reaching the same future cell but DIFFERENT binary branch pay a negative term. This is a genuinely centered quantity, not an upper estimate of all unsigned collisions. The pair kernel may be negative, while the sum is nonnegative. Its positive signed spectrum is isolated by the predecessor Fourier transform below.

For any finite measure lambda on T let R_b be FW-04's uniform inverse lift and T_b multiplication. The finite empirical defect eta=lambda-R_b (T_b)_*lambda is defined even WITHOUT invariance. Its Fourier coefficients are exactly lambda's at b-nondivisible frequencies and zero at b-divisible frequencies, by the branch average and forward Fourier transport. On the intervals [(a q+v)/(bq),(a q+v+1)/(bq)) its signed masses are N_(a,v)/B-N_v/(bB) for the empirical lambda. Thus HB-4 is the exact coarse quadratic norm of eta, with no assumption of a smooth density. In a stationary limit this is precisely the defect eta_b of #740, but coarse norm and weak limit must be treated separately.

There is another exact diagnostic: let J_q(lambda)=q sum_v lambda([v/q,(v+1)/q))². Then E_B(q)=J_(bq)(lambda)-J_q((T_b)_*lambda). For the completed z_n law, T_b shifts the chronological shell by one tick. The two q-bin histograms differ by one removed and one added observation. Their energy difference is <=2q/B, so the completed E_B(q) equals J_(bq)(lambda)-J_q(lambda)+error <=2q/B in magnitude. For q=b^k these differences telescope across depth with cumulative O(b^k/B) error. This is a discrete energy flux between adjacent observer resolutions, not an assertion of nonnegative instantaneous physical flux. The exact endpoint formula and completed interval bin comparisons are calibrated. For RAW rational states, do not substitute this shift identity without paying r and possible seams; HB-4/5 already apply exactly.

## HB-06. Every primitive sparse-frequency bank lives in the centered branch spectrum

Define for h=1,...,b-1 the twisted future-bin coefficients
    c_(h,v)=B^-1 sum_a N_(a,v) e(h a/b), e(t)=exp(2 pi i t),
    E_(B,h)(q)=q sum_v |c_(h,v)|².
Finite character orthogonality gives E_B(q)=sum_(h=1)^(b-1) E_(B,h)(q). This holds for arbitrary actual nonnegative weights too (replace counts by weighted sums with the declared normalization); the executed integer-count tests use exact cyclotomic reduction for power-of-two moduli.

For k=h+b l, with l an arbitrary integer, the actual raw Fourier average V_B(k)=B^-1 sum e(k x_n) obeys
    |V_B(h+b l)-sum_v c_(h,v)e((l+h/b)v/q)| <= 2 pi |h+b l|/(bq).
Proof: x_n=(a_n+y_n)/b exactly, and y_n differs from v_n/q by <1/q. This uses a continuous character, not equality of raw and completed bins. Multiplication of the vector c_(h,v) by the unit twist e(hv/(bq)) followed by the ordinary q-point DFT has exact Parseval norm E_(B,h). For a bank K of frequencies all congruent to h mod b, with distinct l mod q and H=max |k|, Euclidean triangle inequality therefore gives
    (sum_(k in K)|V_B(k)|²)^(1/2)
         <= E_(B,h)(q)^(1/2)+2 pi H sqrt(|K|)/(bq).   (HB-6)
This is the paid transport from sparse signed global modes to one primitive branch port. The finite observer's choice of real bin scale is explicit.

Now use #741 SINGLE_RESIDUE_ENERGY's stronger polynomial proliferation result (instead of duplicating #740's logarithmic-square bound). If pi is not normal, by the original Weyl/shell equivalence and radix shifts there are a fixed primitive nonzero integer h0 (b does not divide h0), epsilon in (0,1], and an unbounded shell subsequence with |mean e(h0 z_n)|>=epsilon. Its signed-digit bank is
    K_l={h0(1+b sum_(i=0)^(l-2) epsilon_i b^i): epsilon_i in {-1,0,1}}.
The bank has 3^(l-1) distinct elements, all in the same nonzero residue h=h0 mod b, and H=O_h0(b^l). The cited paper's lower bound, in natural logs, is
    sum_(k in K_l) |V_B(k)|² >= exp(l(13 epsilon²/24-o(1)))
whenever l->infinity and b^l<=B on the witnessing shells.

For completeness the underlying Riesz argument uses f(x)=Re(zeta e(h0 x)) with mean >=epsilon, t=epsilon/2, P_l=prod_(i<l)(1+t f(b^i x)), A=1+t²/2. Jensen plus the chord lower bound to log(1+t f) gives mean_B P_l >= exp(l g-O(l²/B)), g=0.5 log(1-t²)+epsilon atanh(t). Telescoping P_l-1 from its earliest factor and shifting each starting clock back to the original shell costs O(t l²(1+t)^l/B). The resulting pairings have one factor e(h0 x) and the remaining signed-digit product P_j(bx); their spectrum is in K_l. By dissociation, its squared Haar coefficient norm is A^j (in P_j² even signed digits up to magnitude 2 cannot cancel the largest nonzero digit). Cauchy–Schwarz bounds the telescoping sum by t l A^(l/2) sqrt(sum_K |W_B|²). Since 2g-log A>=13 epsilon²/24, the claimed gain follows, with l polynomial in log B and b^l<=B. The actual raw-state correction costs O(H sqrt(|K_l|)/B²) in vector norm by the positive original tail. This recounts the imported proof in the present indexing; no new independence hypothesis.

Take any q=q_B->infinity with q<=B, and l=floor(0.5 log_b q). Eventually the bank's l-frequency indices in HB-6 are distinct mod q because H=O(sqrt q)=o(q). The binning norm error is
    O_h0(q^(-1/2+log_b(3)/4))=o(1).
Together with the actual #741 lower bound this proves on the SAME hypothetical nonnormality shells
    E_B(q_B) >= E_(B,h)(q_B)
              >= q_B^(13 epsilon²/(48 log b)-o(1)).  (HB-7)
The outer q schedule is fixed independently of the unknown witness. No asymptotic claim follows from the finite count probes.

## HB-07. The remaining source-specific upper estimate, with nearby pairs removed

Choose q_B=floor(sqrt B). The diagonal cost 15q_B/B tends to zero. HB-7 proves the sufficient gate
    log(1+E_B(floor(sqrt B)))/log B ->0
    implies pi normal in base16.                       (TARGET HB)
In particular a bounded branch excess suffices. This is a source-selected upper bound on a centered real/adic collision statistic, not a necessary moving-resolution condition for every normal number. It is not asserted to be weaker than all earlier HARMONICA, BF or #741 gates. Its useful feature is exact removal of shared future occupancy and the one-step binary predecessor decoder: the unknown part is a specified signed interaction on the original rational source, not a freely chosen entropy model.

For R=floor(B^(1/4)), isolate pairs with |n-m|<=R. Their contribution in absolute value (including diagonal) is at most (b-1)q_B(2R+1)/B=O(B^-1/4). Therefore write
    S_B=sum_(B<=n<m<2B, m-n>R)
          1_{floor(q_B y_n)=floor(q_B y_m)}
          (16 1_{[y_n]_16=[y_m]_16}-1),
    E_B(q_B)=2 q_B S_B/B²+O(B^-1/4).
A sufficient actual arithmetic result is the ONE-SIDED signed upper estimate S_B<=B^(3/2+o(1)) on all shells. This identifies exactly which cross-block pairs require cancellation. Replacing the sign by an absolute value would lose the point of the subtraction; a strong unsigned collision bound would be a separate stronger route.

This is the best focused attack proposed here: use the literal four denominator lanes, complementary CRT tacks, fresh-prime partitions and the carry ledger to compare the SAME-FUTURE pairs with matching vs nonmatching binary predecessor residues. The same rational y is used at both places; treating them as independently uniform is forbidden. No signed off-diagonal upper bound is obtained by the present calculations. Hostile locks and biased iid on the same topology show why ambient reversibility, full support, or a small boundary's metric diameter cannot establish TARGET HB.

Ledger: HB-04 exact rational decoder, HB-05 exact finite signed statistic/energy flux, HB-06–07 paper deductions from the named #741 sparse lower bound and elementary Fourier transport. The new upper bound is OPEN. No proof of pi normality, R0 or RH. The choice of every-tick raw state deliberately drops the moving delayed chart to use the cheaper direct source projection. Its fixed-mode verdict is the same original normality question, not a new source. All topology/physics statements are scoped to HORIZON.md.

