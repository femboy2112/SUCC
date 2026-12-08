# ET-05–07 — moving Pascal mirror, paid scalar restoration, and a critical causal window

Read-only antecedents #272 PI_PASCAL_REAL_KERNEL at 6e8fa8b77886b13f1f533ed8083fd88c849d14b3 and #440 PROOFS at 7833a238012bb8e70ff363a3bcf6d60354ecb795. These already prove the positive difference moments, origin Pascal extrusion, base-15 shadow and an alternating exact period series. Credit those results. The new combination here is the normalized history map ET-1/2, the lane differential chart, and a sharp fixed-grade moving-anchor window of the genuine local state. #729 parallel tape operator and positive composition work read as donor, not merged.

## ET-05. Universal normalized integer tape and the scalar injections

Let Delta be forward difference in the source clock. Retain the exact source r(n), n>=1. For k>=0,
    Delta^k (1/(a_n+x_i))
       = (-8)^k k! / prod_(j=0)^k(a_n+x_i+8j).
This follows by induction, subtracting reciprocal products at consecutive starts. Set d_(n,k)=(-1)^k Delta^k r(n). From #272/#440 the actual positive integral is
    d_(n,k)=int_0^1 t^(8(n-1)) (1-t^8)^k P(t)dt,
    P(t)=4-2t^3-t^4-t^5=(1-t)(4+4t+4t^2+2t^3+t^4).
In particular all d_(n,k)>0 and the two-axis history has
    d_(n,k)=d_(n+1,k)+d_(n,k+1).
The recurrence is exact positive Pascal splitting. Its shape is universal for Hausdorff moments; its scalar values here are selected by the literal four taps. Positivity is not real Weyl cancellation.

Restart the exact Green computation at the ORIGINAL state U_(n-1), then L further clocks. Newton's finite formula gives
    r(n+s)=sum_(k=0)^s binom(s,k) Delta^k r(n).
Define the universal normalized integer array
    C_(L,k)=sum_(s=k)^(L-1) 16^(L-1-s) binom(s,k)
with C_(L,k)=0 if k>=L and C_(L+1,k)=16 C_(L,k)+binom(L,k). Its zero grade is (16^L-1)/15. Then
    U_(n+L-1)=16^L U_(n-1)+sum_(k<L) C_(L,k) Delta^k r(n). (ET-7)
This is the original #440 Pascal triangle translated to an arbitrary paid anchor; exact event weights become signed grade injections into a single integer tape. The finite lower triangular map from the L jets to the L future inhomogeneous states has diagonal 1, so it is invertible. Omitting some grades changes the observer; the finite graph is not an independent source of entropy. The infinite kernel normalization
    sum_(s>=k)16^(-s-1)binom(s,k)=15^(-k-1)
follows from the ordinary binomial generating series. Consequently the known #440 base-15 identity at any anchor is
    T_(n-1)=sum_(k>=0) Delta^k r(n)/15^(k+1),
where T_(n-1)=sum_(s>=0)16^(-s-1)r(n+s). This uses absolute convergence (d_(n,k)<=r(n)), or the positive integral and 1/(16-t^8)=1/[15+(1-t^8)]. In particular at n=1 it recovers pi/16. The signs and factor 15 are required. This does not prove normality in base 15 or base 16; the earlier work explicitly warns against a statistical cross-base inference.

## ET-06. Exact signed truncation budget at a moving clock

Keep only grades 0,...,K-1 in ET-7, K>=1, and keep the genuine initial anchor U_(n-1). Let the resulting state be U~_(n,L,K), using all grades if L<=K. Put epsilon_(n,L,K)=U_(n+L-1)-U~. For s>=K and v in [0,1], Taylor expansion of (1-v)^s about v=0 through degree K-1 has remainder of sign (-1)^K and magnitude <=binom(s,K)v^K. This follows from Taylor's integral remainder, since the K-th derivative is (-1)^K K! binom(s,K)(1-v)^(s-K). If s<K the remainder is zero. Apply with v=1-t^8 and integrate against the actual positive source weight. The finite weighted sum gives
    0<=(-1)^K epsilon_(n,L,K)
       <= 16^L d_(n,K)/15^(K+1).                     (ET-8)
For L>K the sign is strict. The exact positive beta bound (or 1-t^8<=8(1-t), P(t)<=15(1-t)) implies
    d_(n,K)<=15*8^K*(K+1)!/(8n-7)^(K+2).
Thus for FIXED K, error goes to zero uniformly for integer L<= (K+2-eta) log_16 n, for any fixed 0<eta<K+2, and is O_K(n^-eta). The bound applies to unwrapped states, so also to circle distance. An anchored finite-difference mirror can therefore transport all these finite windows without retaining the higher grade injections. The initial anchor is still the authentic global state, not computed from normalized support alone.

## ET-07. The first omitted scalar grade reappears at a sharp advancing window

For fixed K and n->infinity the endpoint beta asymptotic already recorded in #272 gives
    d_(n,K) ~ 15 (K+1)!/(64 n^(K+2)).
One proof: substitute u=t^8, use P(t)~15(1-t), 1-t^8~8(1-t) at t=1, and the fixed-order beta integral ratio. In particular d_(n,K+1)/d_(n,K)->0.

For fixed s>=K, the exact finite Newton remainder divided by Delta^K r(n) tends to binom(s,K): its subsequent fixed terms are O(d_(n,K+1)), and the first term has that coefficient. The Taylor bound of ET-06 dominates the absolute ratio by binom(s,K), and sum 16^(-s-1)binom(s,K) converges. Thus by dominated convergence for the weighted sum, for ANY L=L(n)->infinity,
    epsilon_(n,L,K) ~ (-1)^K [ (K+1)!/(64*15^K) ]
                               16^L/n^(K+2).          (ET-9)
This is the sharp unwrapped error of this declared moving-anchor observer with K fixed. It holds for any growing L (no unlicensed uniformity in K). In particular Lcrit=(K+2) log_16 n is its local causal threshold up to O_K(1) clock offset. For K=1 take L=ceil(3 log_16 n). The error is negative and its absolute magnitude has liminf at least 1/480 and limsup at most 1/30. Because this interval lies strictly within (0,1/2), the discrepancy survives on the real circle as well, rather than merely in an unwrapped integer. This is a genuine original-source example of virtual deletion of a differential grade producing a later model defect. The source and seed are unchanged; only the approximation U~ has omitted known scalar injections. No law of information destruction is needed.

The new threshold is NOT the old Oily–Macaroni threshold (which truncates the source integral at the origin and has a different grade cost). Here the anchor at n-1 and the clock-local Pascal expansion are load-bearing. No claim of a computational lower bound for every possible observer or proof of pi normality follows.

## Source-selected next step

ET-1/2 exhibits a genuine normalized-versus-weighted history connection. ET-3 retains a rank-one Sylvester source; ET-6 and ET-7 isolate signed lane/time differential grades. The remaining selected signed estimate of #726/723 is not paid by these identities. Even exact support equivalence plus bounded local correction error leaves the unknown authentic starting phase of each moving block. The normalized twin is locked after merge, but its restored output is the original pi computation. Comparing its normality with that of the original as though weighting were an innocuous bounded coordinate gauge would be invalid: (ET-5) and (ET-9) show why.

Next probe: constrain the ACTUAL signed correlations of the reinsertion terms with the retained block anchor, using their explicit lane Newton and time Pascal forms and the existing prime-address cofactor/solenoid history. Test whether a rank-coherent cancellation of the differential correction can be established on whole natural shells, not just logarithmic anchored windows. Retain the exact compensating phasor in #726's common frame and the original selected source. No source-specific residual upper bound, R0, pi normality or RH is proved.

