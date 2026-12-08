# FW-01–03 — Defects proliferate into distinct primitive radix ladders

Parent #738, 98c1b1fca7a2feb0ba2dba4e49330ba8fe9f09df. Read-only parallel #737 GLOBAL_FRAME and OBJECTIVE_CLOCK at a43bfa0a0cbfa4f59dd09ba7737ace36e800978a. The author's question is whether a persistent defect must recur in genuinely distinct frequency directions, not merely a repeated copy of one mode. Preserve the literal original four poles, zero seed, positive tail and #738's symmetric signed commutator. Here "primitive" means not divisible by the whole radix beta, not necessarily coprime to beta and not a prime number.

## FW-01. A positive density of distinct primitive resonance roots

Let beta>=2 be an integer, T(s)=beta s mod 1, mu a T-invariant probability on the circle, e(x)=exp(2 pi i x), c(h)=int e(hs)dmu. Stationarity implies c(beta^j h)=c(h). Suppose c(h)!=0. Conjugate if necessary and strip all powers of beta from h to obtain h0>0 with beta not dividing h0 and |c(h0)|=epsilon>0. Put f(s)=e(h0 s). The Koopman operator U f=f∘T is an isometry on L2(mu). By the classical mean ergodic theorem, the Cesaro mean of U^r f converges in L2 to the orthogonal projection P f onto the invariant subspace. In particular

    lim_(R->infty) (1/R) sum_(r=1)^R c(h0(beta^r-1))
        = <P f,f> = ||P f||² >= |c(h0)|² = epsilon².  (FW-1)

Use the inner product linear in the first entry. The limit is real even though individual summands can be complex. The constant function belongs to the invariant subspace. Classical reference: von Neumann mean ergodic theorem (contraction/isometry form); https://www.math.purdue.edu/~kdatchev/546/meanergodic.pdf .

The real parts are at most 1. Comparing those below epsilon²/2 with the rest proves

    liminf_(R->infty) R^-1 #{1<=r<=R:
                 Re c(h0(beta^r-1))>=epsilon²/2}
        >= epsilon²/(2-epsilon²)>0.                  (FW-2)

For each r the root k_r=h0(beta^r-1) is positive and distinct, and beta does not divide k_r because gcd(beta,beta^r-1)=1. Their beta^a ladders are pairwise disjoint. Thus one nonzero mode forces infinitely many DIFFERENT primitive rays, each with a uniformly positive real coefficient on this positive-density subfamily. This is stronger than c(beta^a h)=c(h). No statistical independence of these modes follows.

For a common stationary macrotime/output law of #737, retain the #738 positive weight w(u)=1-cos(2 pi xi(u)), xi(u)=-1/(8u²), u in [1,2]. Its values lie in [w_*,2] with w_*=1-cos(pi/20)>0. It is invariant since macrotime is fixed in the limit. Put c_w(k)=int w(u)e(ks)dnu. The same Cesaro limit in the weighted Hilbert space equals int w|P f|²>=w_* epsilon², because bounded positive weights give equivalent L2 norms and the unweighted and weighted Cesaro limits coincide. The weighted real parts are at most 2. Hence the positive-density conclusion holds for Re c_w(k_r)>=w_* epsilon²/2, with lower density at least (w_* epsilon²/2)/(2-w_* epsilon²/2). All these coefficients are on the SAME actual limiting global law and are limits of C_B at their respective fixed frequencies. If the source is nonnormal choose that law along the original witnessing shells. No rank-dependent change of law is used.

## FW-02. Finite actual-shell amplification: quadratically many strong modes

Use #738 GO-01–04 literally: beta=16^4, d=16, N=|I_B|~B/4, ell=4 floor(log_beta(B²)), Q=16^ell<=B², w_n=1-cos(2 pi xi_(B,n)), S_n^*=R_(n+ell), and

    W_B^*(h)=E_B e(h S_n^*),
    C_B(h)=E_B w_n e(h Q D^P_n).

The first is the authentic completed return, the latter the symmetric signed difference of three source charts. Inherit #738 GO-3/4 and the uniform slow weight variation. If pi is nonnormal there are fixed h0>0, beta not dividing h0, epsilon>0 and unbounded B with |W_B^*(h0)|>=epsilon. Reducing an arbitrary witness to its primitive root is justified by a FIXED number of exact radix shifts and O(1/N) endpoint cost, and by reducing epsilon if necessary. Fix any 0<kappa<1 and take K=floor((kappa/3) log_beta B); eventually 2<=K<=N. By GO-4,

    (2/K²) sum_(r=1)^(K-1) (K-r) Re C_B(h0(beta^r-1))
       >= gamma := w_* epsilon²/4

on all sufficiently large witnessing shells. Indeed the left of GO-4 is eventually >=w_*epsilon²/2 and the diagonal bar w/K and paid error together are eventually <=w_*epsilon²/4. The error is O(K/B+|h0| beta^K/B)=o(1). This uses a growing K in exactly the range proved in GO-4, not an exchange of uncontrolled limits.

Write tau=gamma/2. All real coefficients are <=2, the total nonnegative lag weights sum to <1, and each is <=2/K. If J_B is the set of r with Re C_B(k_r)>=tau, then

    gamma <= tau+4 |J_B|/K,
    |J_B| >= gamma K/8.                               (FW-3)

Next transport each of these root coefficients along the actual radix ladder. For 0<=a<K, exact S^*_(n+4a)=beta^a S_n^*, boundary shift and GO-2/3 give

    |C_B(beta^a k_r)-C_B(k_r)|
     <= 4a/N+2 pi a/B
            +4 pi d (beta^a+1)|k_r| Q/B³.            (FW-4)

The bound is uniform on 1<=r<K, 0<=a<K: its last term is O_(h0,d)(beta^(2K)/B)=o(1). Therefore for every r in J_B all K transported frequencies have Re C_B>=tau/2=gamma/4 eventually. They are distinct by primitiveness and each is <=h0 beta^(2K)<=B^kappa eventually. This proves on the SAME witnessing shells the actual-source lower bound

    #{1<=h<=floor(B^kappa): Re C_B(h)>=gamma/4}
          >= gamma K²/8,
    sum_(1<=h<=floor(B^kappa)) |C_B(h)|²
          >= gamma³ K²/128.                           (FW-5)

In particular nonnormality implies order (log B)^2 many genuinely strong signed modes in a paid growing frequency range, not just a nonzero repeated fixed ray. These are conditional lower bounds on the selected BBP arithmetic, not measurements of an actual nonnormality witness. For every fixed kappa in (0,1), an all-shell upper bound o((log B)^2) for this particular squared commutator band would imply normality. A bound merely O(log B) would suffice as well. Neither upper bound is proved. This gate is not claimed stronger than earlier subpower Fejer or HARMONICA sufficient criteria; its new feature is the count of distinct, uniformly strong primitive and translated signed modes, rather than an energy lower bound alone. The proof does not need a new estimate on the trial/clock axes of #737 GO-10a.

## FW-03. The spectral blow-up is mathematically real, but it is not a contradiction

Let mu be any T-invariant probability. If c(h)!=0, invariance already rules out a density in L1 by the Riemann-Lebesgue lemma. More precisely the Lebesgue decomposition is mu=a Haar+(1-a)nu_s, where nu_s is singular (if a<1). Indeed multiplication by beta maps both absolutely continuous and singular finite measures to the corresponding type, so both components are invariant. The absolutely continuous invariant probability is Haar by Riemann-Lebesgue. A nonzero mode therefore lives in a singular component, not necessarily an atom. This does not require mu to be ergodic.

For comparison with prior SUCC entropy/Fejer gates, take q=beta^L, probabilities p_j of its canonical half-open bins, and D_L=log q-H(p) (nats). By stationarity the entropy rate h_mu exists, and D_L/L->Delta=log beta-h_mu. For a non-Haar invariant law Delta>0, since maximal entropy implies each finite digit word uniform. With H=floor(q/2) and the normalized nonnegative Fejer kernel F_H, for two points in the same q-bin we have F_H(x-y)>=4H/pi², by |sin(pi H t)|>=2H|t| on |t|<=1/q. Consequently

    1+sum_(0<|h|<H)(1-|h|/H)|c(h)|²
       = int F_H(x-y)dmu(x)dmu(y)
       >= (4H/pi²) sum p_j²
       >= (4H/(pi² q)) exp(D_L).

The last inequality is the entropy-versus-collision inequality (Jensen). Thus the total stationary spectral energy grows at least q^(Delta/log beta-o(1)). The primitive root energy up to H is at least the unweighted nonzero energy divided by 1+log_beta H, since each frequency is uniquely beta^a times a primitive root. This is a complementary stationary power-growth consequence of the old digit-deficit machinery, not a new finite selected estimate. It does not give a lower bound on the amplitude of every root; FW-01 gives a different uniform-amplitude proliferation result.

There is no contradiction in this blow-up: probability measures can be singular and their Fourier energy unbounded. Even a periodic rational orbit obeys FW-1/2 and the energy growth. A proof must exclude the corresponding singularity or energy for the AUTHENTIC source, rather than invoke finite total probability or conservation of information as a finite L2 spectral budget. The coherent-lock law passes the earlier single-h trial/clock bound and has maximal proliferation. No proof of selected cancellation or normality is claimed.

