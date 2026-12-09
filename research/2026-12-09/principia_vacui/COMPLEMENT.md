# VA-05–07 — exact recursive conductor excision on the selected complement

Read-only donors: #767 TC-01–03 (82174cf3), #773 IF-03/04 (29c33f82), #774 DA-01–05 (b6227d68), with original four lanes and zero seed. These are new sufficient reductions, not a completed estimate. The cutoff of a CRT character by a multiplicative finite difference is distinct from VA-01's prime-value mask.

## VA-05. Two plates erase the selected ternary port but preserve binary depth

Let N=2B+1, R_N=15U_N=a0/q reduced. The source-authenticated q is odd, Q0=3^e exactly divides q, c=[a0*(q/Q0)^-1]_(Q0), S=16^B. Write Q_p=p^e_p and c_p=[a0*(q/Q_p)^-1]_(Q_p). The actual complementary no-floor word is

    w=[a0 q^-1 - sum_(p!=3) c_p Q_p^-1]_S

where the last inverses are modulo S. Keep each charge separate (grouping them without pricing its integer carry would change w). Fix h!=0, let a=e-v_3(h)>=2, Q=3^a, and write e(z)=exp(2 pi i z). For 1<=t<=B put

    Z(t)=A(t)F(t),
    A(t)=e(h c [16^-t]_(Q0)/Q0),
    F(t)=e(h w/16^t).

By TC-01 and DA-05 the actual completed 15-times Weyl coefficient W_B(h)=mean_t Z(t)+O_h(log B/B); moment chart incurs its inherited extra O_h(B^-1/4). Q is Theta_h(B).

For d>0 define the phase derivative delta_d Z(t)=Z(t+d) conjugate(Z(t)). For d,e'>0 with t+d+e'<=B, the two successive derivatives are

    delta_e' delta_d Z(t)
      = Z(t+d+e') conj Z(t+d) conj Z(t+e') Z(t).

On the ternary phase its exponent is h*c*[16^-(t+d+e')]_(Q0) times (1-16^d)(1-16^e') / Q0 modulo one. On the complementary phase it is h*w*(1-16^d)(1-16^e')/16^(t+d+e') exactly modulo one.

LTE yields v_3(16^d-1)=1+v_3(d). Choose L=3^ceil((a-2)/2). For every d,e' positive multiples of L, the sum of these two valuations is >=a, so

    delta_e' delta_d Z(t)
       = e(h w (16^d-1)(16^e'-1)/16^(t+d+e')).       (VA-CUT)

The ternary phase is EXACTLY unity, with no independence assumption, no random c, no period completion, and no removal of any actual BBP charge from w. Meanwhile both difference factors are ODD, so the 2-adic valuation of the frequency multiplier is precisely v_2(h). At the latest denominator 16^(t+d+e') the reduced binary conductor of the complement is unchanged by the extra odd multipliers. This is exact phase transport, not energy dissipation. L=O_h(sqrt B), and two mesoscopic cuts suffice.

Mutation control: when L>1, choosing L/3 for both gaps fails to erase the ternary component (twice 1+v_3(L/3) is <a). The genuine nonzero ternary charge makes the failure visible for every valid t.

## VA-06. A signed complementary-only fourth-moment bound

Let H>=2, M=B+2(H-1)L and w_j=2(H-j)/H^2 for 1<=j<H. Extend Z by zero on the cyclic ambient clock Z/M, identifying the B consecutive genuine clocks. Use shift set U={0,L,...,(H-1)L}. For j,k>=1 define signed complementary rectangles

    C_jk = B^-1 sum_{t=1}^{B-(j+k)L}
       e(h*w*(16^(jL)-1)*(16^(kL)-1)/16^(t+(j+k)L)),

an empty sum being zero. Define R_B(h)=sum_jk w_j w_k Re C_jk and
    D_diag=1/H^2+(2/H)sum_j w_j max(0,1-jL/B)
       <= 2/H-1/H^2.

THEOREM (finite): |mean_B Z|^4 <= (M/B)^3 (D_diag+R_B(h)).

Proof: write m=mean_M Z. Translation invariance and Cauchy-Schwarz give |m|^2 <= E_{d1,d2 in U} E_t Z(t+d1)conj Z(t+d2). Jensen squares this into the mean of the squared absolute correlations. Shift-average each correlation independently over e1,e2 in U, then Cauchy-Schwarz again and expand. This yields |m|^4 <= E_{d1,d2,e1,e2,t} Z(t+d1+e1)conj Z(t+d1+e2)conj Z(t+d2+e1)Z(t+d2+e2). Each diagonal case counts the overlap of two supports exactly, producing (B/M)D_diag. Off-diagonal absolute differences jL,kL have probabilities w_j,w_k. The two orientations of each difference are equally weighted, producing the real part of the signed rectangle, not an absolute Fourier-loss sum. Because M-B=2(H-1)L, no quadruple of nonzero vertices can cross the ambient gap: its span is at most M-B and the gap between support endpoints via the complement is M-B+1. After translation the summation is the genuine incomplete interval of VA-CUT. The off-diagonal term is therefore (B/M)R_B(h). Since m=(B/M)mean_B Z the displayed bound follows.

Choose H=floor(B^1/4), for sufficiently large B. Then H->infty, HL=o(B), M/B->1, D_diag->0. Thus a sufficient selected estimate is R_B(h)->0 for every fixed nonzero h. Conversely, if a subsequence has |W_B(h)|>=eta>0, then liminf of the signed complementary-only rectangles along it is >=eta^4. This is a different target from DA-RESIDUAL: the explicit ternary phase is completely gone, not merely projected or averaged. The cost is a fourth moment and growing, highly structured odd frequencies. No independent sampling of complementary digits permitted. The full projected norm need not vanish.

Hostile control: the TC-03 changed complement w_lock=[c Q0^-1]_S gives Z(t)=e(h*c/(Q0*16^t)), exactly by inverse reciprocity, so mean_B Z->1 and R_B(h)->1 with the stated H. It passes VA-CUT but fails the desired cancellation. IF-04 same-forcing seed aliases provide compatible locks. A second warning: w=0 makes all complementary rectangles positive even when the original ternary mean vanishes. Thus R_B->0 is sufficient, not necessary for original cancellation. The authentic zero-seed selected w is indispensable. Neither VA-05 nor the finite bound pays the signed rectangle target.

## VA-07. Recursive fixed-bank prime-power phase excision

For any fixed finite set P of r odd primes, extract their genuine Q_p=p^a_p reduced conductors for a fixed h and their actual charges via the same TC-01/IFX-01 transport; let w^(P) be the authentic complement. Pick integer k>r. Let D=lcm_{p in P} ord_p(16), and
    L=D product_{p in P} p^max(0,ceil(a_p/k)-v_p(16^D-1)).
LTE gives k*v_p(16^L-1)>=a_p at every selected port, even when p divides D. Also Q_p<=8N, so L=O_(P,k)(B^(r/k)). For any k positive lags d_i divisible by L, the k-fold multiplicative derivative has exponent at the latest time multiplied by product_i(1-16^d_i). All chosen odd-primary phases are exactly killed, with binary valuation unchanged. The finite cubical analogue of VA-06 follows by iterating the same Jensen/shift-CS argument k times, using ambient M=B+k(H-1)L, difference weights w_j, diagonal mass <=k/H, and the signed average of the genuine complementary 2^k-vertex phase. Specifically |mean_B Z|^(2^k) <= (M/B)^(2^k-1) (k/H + weighted signed real cube average), with each cube sum normalized by B and no wrap across the ambient gap. For fixed k>r choose H->infty with HL=o(B). This is a source-preserving finite-order phase aperture, not a uniform growing-bank theorem. A growing k incurs a 2^k power loss and needs new quantitative control.

## Verdict and next probe

VA-01–07: disclosed as algebraic/analytic deductions under stated hypotheses; no independent human referee or Lean formalization. VA-02/03 are exact RH reformulations; VA-04 is a restricted-GRH reformulation; their stability estimates are OPEN. VA-05 exact cancellation and VA-06 finite CS inequality are proved, the selected signed asymptotic remains OPEN. VA-07 is a fixed-order finite algebra and CS induction, not an established large-bank estimate. The next attack is on R_B(h) using the zero seed, exact denominator envelopes, actual complement prime-only forcing contributions, and the selected odd multiplier. Keep signed correlations and chronology; compare lock, zero-complement, wrong-stride and matched non-Euler controls. A bound uniform only for changed/random words cannot certify the selected source. No implication from restricted GRH or the plate-energy criterion to pi normality has been established.

Validation: probe.js uses a single common-denominator integer recurrence, exact CRT reconstruction, exact modular rectangle assertions, mutation and lock tests; receipt.json records exact counts and diagnostic floating data. A separate locally executed Python Fraction implementation used per-clock rational reduction, direct factor extraction and Fraction phases: 44 cases, 107732 exact rectangles, B=32..1000 including non-dyadic holdouts and h=1,-2,3,9. Its git blob d389fb5ea406c87154df4b017bc0b17e042752eb and sha256 c89db93ce3ca5ddd9026f48b68faff4a6c4f2a8df0f9297073da6e9d13f7ceb1 are preserved; python oracle attached. JS independently checks counts and selected matching diagnostics. The finite floating bounds can be vacuous (>1); they do not constitute certified asymptotics. No full checkout/root suite, provenance replay, Lean, CI or independent agent/human review performed in this session. All new files are isolated from existing modules.
