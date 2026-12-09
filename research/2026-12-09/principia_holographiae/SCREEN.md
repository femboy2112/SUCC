# HG-04–06 — exact holographic fibers of the authentic arithmetic carrier

Use parent #783 HO-05–12 and original source R_n=15U_n, R_0=0, b=16. This is a finite modular observation model on the actual terminal denominator, not a change to the original recurrence. Global reality is the omitted primary objects; the screen is a function of them and of the retained observer/talisman records.

## HG-04. Retained screen and exact inverse

Fix N=2B+1, R_N=a/q in lowest terms, q odd. Split q=QE with coprime positive factors Q,E, with Q the actual extracted bank of complete prime powers (including the deepest 3,5 for the asymptotic statement). Set S=b^B, K=b^N. Denote
    c=[a E^-1]_Q, u=[a Q^-1]_E, v=[a q^-1]_K,
    z=(a-cE-uQ)/q, w=[v-u E^-1]_S.
Use residue zero for modulus 1. Then R_N=z+c/Q+u/E; z integer. The inherited HO-VERTEX is
    P(t)=[c b^-t]_Q/Q, F(t)=[w]_(b^t)/b^t, Z(t)={P(t)+F(t)}
        = {(z+c/Q)/b^t},
    R_N/b^t=Z(t)+(u/E)/b^t mod 1, 1<=t<=B.
The exact screen is (c,v,w) or equivalently (c,v,[z]_S), because w=[z+c Q^-1]_S. In fact the grouped B-digit reading floor(S Z(B)) is [z]_S exactly. The screen determines all grouped Z(t), but does not include the full rational omitted fraction. Inverting the screen gives
    u=[E(v-w)]_S mod S.                              (HG-SCREEN)
This characterizes precisely the hidden coordinate's accessible residue on this instrument. Full elapsed binary precision K was retained deliberately; it is more than the S precision needed for the grouped suffix.

For comparison, let all possible u in [0,E) vary with c,v fixed and q the fixed ambient denominator. For any prescribed u, CRT gives a unique numerator class modulo qK, since its value mod q is [cE+uQ]_q and mod K is [qv]_K. All grouped observations depend only on the residue class of u modulo S. Unrestricted u fibers have cardinalities floor(E/S) or ceil(E/S) exactly; if E<S, at most one hidden charge per attainable screen. The observer's toolkit can sometimes be injective; loss of information is not a universal assumption. Uniform reference fiber entropy is the logarithm of its actual cardinality. The literal source itself is a single distinguished state.

## HG-05. Exact-denominator unit fiber theorem

Require the terminal denominator to remain EXACTLY q, not merely divide its common envelope. The actual c is a Q-unit. Hence the allowable u are precisely the E-units in [0,E). Fix a screen, i.e. a residue s modulo S given by HG-SCREEN. Its exact number of distinct hidden states is
    F_s = sum_(0<=u<E) 1_(u=s mod S) 1_(gcd(u,E)=1).
Since E is odd, for each divisor d|E, the simultaneous congruences u=s mod S and u=0 mod d select one class mod Sd. Its interval count differs from E/(Sd) by at most one. By Moebius inclusion-exclusion,
    F_s = phi(E)/S + O(2^omega(E)),                    (HG-UNIT)
uniformly in s, with absolute error <=2^omega(E). This elementary finite result does not assume generic random residues.

For the literal terminal conductor, inherited PF-05 (research/2026-11-04/frobenius_prime_saturation/PROOFS.md) gives log q=(6+o(1))N=(12+o(1))B; multiplication of U by 15 changes log denominator by O(1). The actual envelope D_N=lcm of reduced forcing denominators is supported on powers <=8N. If Q extracts m=O(log log B) primes, then log Q<=m log(8N)=o(B), log E=(12+o(1))B. Prime-power counting gives omega(E)=O(B/log B). Since every prime is odd,
    log phi(E)=log E+sum_(p|E)log(1-1/p)=log E+O(omega(E)).
Thus phi(E)/S=exp((12-log16+o(1))B), whereas 2^omega(E)=exp(o(B)). All S screens are attainable for large B and uniformly
    log F_s=(12-log16+o(1))B.                          (HG-VOLUME)
This is an explicit exponential hidden-state count even at an exact reduced denominator and fixed full binary register. If uniform over units, the screen law approaches uniform in TV by the error bound S*2^omega(E)/phi(E)=exp(-(12-log16+o(1))B). Conditional hidden reference entropy is (12-log16+o(1))B. This is a reference ensemble law, not a selected numerator distribution or a physical area law. It in fact highlights why such an ensemble is insufficient for the original problem.

## HG-06. Same-forcing comparison histories and precise limitation

For each allowed u' in the same screen fiber take the representative a' in [0,qK) with
    a'=[cE+u'Q]_q mod q, a'=qv mod K.
The CRT conditions are consistent and unique. Then a'/q has exact reduced denominator q and the seed perturbation
    s'=(a'-a)/(q b^N)
has denominator dividing q because a'-a is divisible by K=b^N. The changed history R'_n=R_n+b^n s' has exactly the same forcing at all clocks. Its common state denominator envelope through N, including the seed, equals the original D_N: all state denominators divide D_N and the forcing differences recover the original forcing denominators. At terminal N it retains c,v,w and hence every grouped Z(t); its omitted charge u' is a different actual reality coordinate. It does not retain the literal zero seed unless a'=a. The exact full terminal suffix differs by (u'-u)/(E b^t) modulo 1, so its character changes by O_h(b^-t). These are near-identical late-shell continuous readouts, not exact equality of full real phases or of all true completed pi digits.

The global source authentication (all four lanes and literal seed) distinguishes these alternatives. The theorem proves failure of identifiability only under the DECLARED screen, not impossibility of learning the authentic source. For each B and chosen u' the comparison seed is shell-dependent; no common alternative infinite orbit with identical all-scale screens is asserted.

The independent JS and Python oracles construct distinct u' units and replay exact terminal CRT, full elapsed binary register and same grouped phases on actual shells; see VALIDATION. For B=1024, the finite lower/upper fiber-count bound log/B rounds to 9.1746333, not the asymptotic 12-log16=9.2274113. No extrapolation from these finite values is used. This is an explicit instance of the user's distinction: R is the actual omitted arithmetic state, the observer's screen only records its mod-S imprint. If additional exact primary coordinates are observed they can be moved from E to Q; this shrinks the reality fiber without deleting the underlying objects. The next section proves a quantitative aperture for additional COARSE primary readings rather than assuming unrestricted extra knowledge is free.
