# FD-11–12 — Concurrent frontier crosswalk: Gandalf, the Ring and the rescue clock

Read-only concurrent additions observed while publishing FD-01–10:
- #888 advanced from a548169f7d7f0e63eb6a922feba18f73f3c60275 to [213bdbe9722253bc55766dfb93ade98cb15deb7b](https://github.com/femboy2112/SUCC/tree/213bdbe9722253bc55766dfb93ade98cb15deb7b/research/2026-12-11/principia_tempestivitatis), adding the 10-file TEMPESTIVITATIS packet, no overlapping paths. Read README, INTERVENTION (TE-01–03), COLLATZ (TE-04–06), HORIZON (TE-07–08).
- [#889 ANULI, 6f23b7a849c7c05c8167bed4018bc7b25865b7d7](https://github.com/femboy2112/SUCC/tree/6f23b7a849c7c05c8167bed4018bc7b25865b7d7/research/2026-12-11/principia_anuli), README and relevant CORE/COLLATZ/HORIZON statements: Bell/Weyl joint commuting algebra, mirror-vs-matched readout, tree portrait covariance and conjectured decay, Diophantine synchronization horizon. Donor proofs not independently certified. AN-02 is a coherent basis/instrument model; FD-01/02 is classical outcome coding, not a protocol for restoring a physically dephased Bell state. Same source identity/availability firewall applies to both. AN-04's portrait bias conjecture is not the survivor characteristic function of FD6.

No sibling merge or rebase: #890's original FD-01–10 was committed on the pinned earlier #888. At observation #890 was mergeable, with nine added paths and a common ancestor at a548169. This additive follow-up preserves those executed bytes and records the newly arrived results. Review #887/#888/#889/#890 together without duplicating or promoting claims.

## FD-11. Fault-tolerant threshold decision costs full residue discrimination (PROVED LOCAL)

Let the candidate interval be W>=2 consecutive integers, code C(q) from FD-01, and let g be any target predicate on the interval. If g is nonconstant, define its cross-class distance

    d_g = min { Hamming(C(q), C(q')) : g(q)!=g(q') }.

Uniform classification in the presence of <=t arbitrary errors and <=e erasures is possible exactly when d_g>2t+e. Proof: if all candidates within the allowed transcript's fault ball have the same label, return that label; the actual source lies in the ball. Two oppositely labeled candidates in one ball must differ in at most 2t+e coordinates. Conversely if d_g<=2t+e, take a minimizing cross-class pair, erase up to e of their differing coordinates, split remaining differences into two sets of size <=t, and choose the respective symbols on each. The same transcript permits different labels. This criterion is exact even if recovering the full state is unnecessary. If g constant the label is known without probes.

For a nontrivial threshold g(q)=1_{q>=a+c} on the interval [a,a+W-1], 1<=c<W, every possible positive difference D<=W-1 occurs across the threshold: choose the lower index j in

    max(0,c-D) <= j <= min(c-1,W-1-D).

The interval is nonempty since c and D are each between 1 and W-1. Hamming distance depends only on the difference (the number of M_i not dividing D). Hence d_g equals the FULL code distance d of FD-01. The exact same product criterion FD1 is necessary and sufficient for worst-case threshold classification with faults/erasures. This strengthens TE-03's noiseless modular-price theorem; a direct independently authenticated threshold bit is a different instrument and requires only one bit. For a particular transcript, classification may be possible before full recovery: check all compatible candidates share the same label, do not assert failure solely because a uniform guarantee is unavailable.

For Collatz with known word and legal seed progression x=x0+2Aq, strict descent is a monotone threshold (A-B)x>C when A>B; if it straddles the aperture, FD11 applies. This gives a precise intervention condition: a predicate is safe relative to the currently calibrated bank budget iff its cross-class distance beats 2t+e for ALL possible outcomes, or the specific transcript already separates labels. It is not a stopping-time proof of eventual descent. Combine with TE-01's latest-safe viability only after timing and possible successor states are independently calibrated.

## FD-12. Variance-rail rescue clock inherits the exact ternary information geometry (PROVED LOCAL)

Use the variance rail from CONVOLUTIONIS CN-03/04, V_ell=(4^ell-1)/3 for ell>=0. For unequal nonnegative integer ell,ell', v_3(V_ell - V_ell') = v_3(ell-ell') by LTE: for n>0, v_3(4^n-1)=1+v_3(n) (binomial expansion at exponent coprime to 3, followed by cubing). Hence ell→V_ell mod3^q is a permutation of Z/3^q for every q, compatible with all quotient maps; equality mod3^q of input iff equality of output. No independent random variable is introduced.

For any fixed legal nonempty valuation word w of length m with A=2^K,B=3^m,C as in FD4, define the rescue residue ell_w modB by

    V_{ell_w} = Y_m(w)=A^{-1} C mod B.

This is uniquely defined. In TE-06 one can lift ell_w to some ell>=m by adding multiples of B. Let y=V_ell and x=(Ay-C)/B. Congruence gives integer x, oddness follows from A even, C odd, B odd. Also C/A<=sum_{i=1}^m 3^{i-1}/2^i=(3/2)^m-1, and (4^m-1)/3>(3/2)^m-1 for every m>=1 (induction, or compare the summands (4^{j+1}-4^j)/3=4^j with (3/2)^j/2). Thus x>0; the exact cylinder theorem CNJ-06 gives w as its actual first m accelerated valuations. The next valuation is 2ell, with endpoint 1. Every positive sufficiently large lift of ell_w yields such a terminating seed, not a forced rescue of the original selected integer.

At every q<=m the two random variables Y_m mod3^q and ell_w mod3^q are bijective relabelings under ANY word law. Their entropy, max atom and collision power agree exactly. Also averaged primitive Fourier power agrees, by FD6b using the equal collision powers at q and q-1; individual character amplitudes need not agree because the isometry is nonlinear in additive characters. Within a fixed protected skeleton the last differing gate gives v3(ell_w-ell_w')=m-e_last, so the same reverse gate visibility holds for this rescue clock. In particular FD6's exponential endpoint max-atom/mean primitive-power theorem transfers with the SAME constants to the rescue residue under Q_{m,s} (and FD7's reweighting bound transfers too). This is an exact connection between the survivor reference, inverse variance rail, and the arithmetic intervention clock.

There is a useful hostile control: for every finite D_m, choose one positive terminating rescue lift for each word and give that seed the Q_{m,s} weight. Different words yield distinct seeds because actual deterministic journals are unique. This is a finite ensemble of genuinely terminating integer trajectories that exhibits precisely the FD6/FD7 survivor-prefix phase behavior before its final step. Even exponentially small endpoint average power cannot decide the infinite fate of an arbitrary seed. One cannot change an actual source to its rescuable alias, or use a sequence of growing rescue lifts to infer a fixed positive orbit. Extra odd-prime anchors may exclude the simple one-step rescue class; no arbitrary-anchor guarantee is claimed here.

## Validation and review

Executed local Python standard-library command python concurrent_probe.py:

    {'rescue max-atom and primitive-power invariance': 45, 'rescue quotient isometries': 45, 'terminating deficient-word lifts': 789, 'threshold distance cuts': 2340}

The probe exhaustively checks threshold cut distances on 3 modulus sets and widths 2..40, finite ternary rail bijections and quotient compatibility to m=9, and literal positive integer trajectories of all deficient words through length 9 followed by their one-step rescue. It separately computes weighted endpoint/rescue histograms and the integer numerator of the primitive-power identity. The tested script Git blob is 0cfdab2a08ac034481afdd3f7249b4c1c6ab8d05; SHA-256 a79710687b3f76f66ffb01e19f9cfa92b83a45637471d789eacf12b1788787bc. No external review, full checkout, root suite or hosted CI claimed. 

FD-11 and FD-12 are additional PROVED LOCAL paper deductions with these finite exact checks. Fault-bound acquisition, actual selected source and eventual descent remain OPEN. This supplement is additive; the original nine-file packet and validation remain unchanged. The next meaningful discriminators are (a) a uniform survivor-conditioned nonresonant phase count, not just the frequency mean, (b) a short-box source selection estimate compatible with real fixed seed and the actual affine legality, (c) native BBP guard intervals with verified acquisition and signed TARGET PS. No claim of universal Collatz, π normality, RH or physical gravity. 
