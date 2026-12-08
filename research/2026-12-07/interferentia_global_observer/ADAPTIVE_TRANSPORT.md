# GO-01–03 — Subjective frame changes and the global replay ledger

Pinned parent #736 at 38fb978de39d8108cdc5d1a7e80c6a98cafa7c2d. Read-only donors: #669 JOG-03/05 objective gluing, #522 HS-01/04 actual history and coarse reinjection, #628 RFO-01–03 source-labelled observation/transition, #734 RZ-01, #708 MP-01, #723 LD-04–08 and #736 SW-04–09. The author's proposal is that an embedded subjective observer can change its future projection as it observes, and a global observer can distinguish intrinsic arithmetic defects from observation-induced ones. We give a precise mathematical realization for the actual BBP null-chart family. This is not a physical claim that passive measurement changes pi.

## GO-01. An adaptive chart has an additional connection term

Use b=16, the literal P,Z polynomials and original zero-seeded rational recurrences from SW-04. In particular I(P)=pi/16, I(Z)=0 and the backward binary anchors vanish. Put D^W_n=U^W_(n+d)-U^W_n, d=16. A fixed chart W=P+mu Z has rational parameter mu and retains the period and anchor, but its reciprocal jet J'_W(1)=-mu, so it is not the fully normalized canonical source unless mu=0.

For an arbitrary rational schedule (mu_n), define the subjective chart state
    V_n=U^P_n+mu_n U^Z_n.
Direct subtraction of the two original affine recurrences proves
    V_(n+1)=b V_n+r_P(n+1)+mu_(n+1)r_Z(n+1)
                         +b(mu_(n+1)-mu_n)U^Z_n.      (GO-1)
The last term is the frame-change connection. It is not a new source pole and must not be dropped when representing the same authentic path in changing frames. For a naive switched recurrence with the same initial chart state but without this term, the exact unwrapped difference after L steps is the Green convolution of the omitted connection terms with the actual powers of b. This follows by subtracting the recurrences. A fixed mu gives zero connection identically. If the observer really omits the term and changes the actual transition law, it is a different source experiment, not a faithful evaluation of the original BBP computation.

There are two different return ports:
    Y_n=D^P_n+mu_n D^Z_n                    (frozen chart at n),
    V_(n+d)-V_n=Y_n+(mu_(n+d)-mu_n)U^Z_(n+d).
The extra endpoint term in the true moving-chart return is not negligible at every moving frequency. Indeed U^Z_n=-T^Z_n=1/(8n)+O(n^-2) from the known null density g(1)=-1, whereas D^Z_n=O_d(n^-2). The latter is the smaller return-scale quantity. The frozen return obeys
    Y_(n+1)=b Y_n+f_P(n+1)+mu_(n+1)f_Z(n+1)
                  +b(mu_(n+1)-mu_n)D^Z_n,
    f_W(n+1)=r_W(n+d+1)-r_W(n+1).
For a delay ell, Q=b^ell, K^W_(n,ell) as in SW-04, exact expansion also gives
    Y_(n+ell)=Q Y_n+K^P_(n,ell)+mu_n K^Z_(n,ell)
                      +(mu_(n+ell)-mu_n)D^Z_(n+ell). (GO-2)
These identities require no independence or smallness hypothesis on the policy.

All observers can be transported to the identical original clock by subtracting mu_n U^Z_n from V_n (or the frozen return counterpart) before computing a common statistic. Pairwise frame changes add and telescope. There is no independent evidence just because two gauges agree after this transport. Compare the distinction in #628 between source-labelled interventions, retained readouts and a mere posterior update.

## GO-02. Bounded adaptive null gauges can prescribe the subjective distribution

Use the actual shell I_B, delay ell_B, Q_B and null marker xi_n=B^2 D^Z_n/d from SW-04. On sufficiently late shells
    -1/7 <= xi_n <= -1/40,
    B^2/16^4 < Q_B <= B^2.
Write a_n=frac(Q_B D^P_n). For ANY specified rational target t_n in [0,1), take the rational policy
    j*_n=(t_n-a_n)/xi_n,  mu_n=j*_n B^2/(d Q_B).
Then |j*_n|<=40, |mu_n|<=40*16^4/d, and
    H_n=frac(Q_B Y_n)=frac(a_n+j*_n xi_n)=t_n.         (GO-3)
For every fixed target record this supplies a finite source-derived intervention, including a locked tape or an exactly evenly spaced finite mesh. It needs the actual phase a_n or an equally informative calculation of it; it is deliberately feedback-dependent, not an independent source probe. At each individual clock the chosen coefficient refers to a whole-history fixed-chart comparison. If interpreted as a varying state schedule, GO-1/2 must be used. This is not a claim of one alternate infinite canonical four-pole execution.

The ordinary unwrapped chart differences are O(1/B) for states and O(1/B^2) for frozen returns because mu_n is bounded and the null path is known. Nevertheless the delayed circle difference can be order one. This gives the specific critical-resolution mechanism asked for in the author's intuition. A bounded parameter variation can manufacture a subjective lock even if the original is normal, or a uniform-looking subjective mesh even if it is not. Neither apparent verdict identifies the original.

For a fixed integer q>=2 put k=ceil(log2 q) and choose the nearest j_n to j*_n in 2^-k Z, with a deterministic tie rule. Since the endpoints +/-40 belong to that grid, |j_n|<=40, and
    dist_circle(H_n,t_n) <= |xi_n| 2^-k/2 <= 1/(14q).
This uses a bounded finite action alphabet of size at most 80*2^k+1. The global original delayed raw phase S_n=frac(D^P_(n+ell_B)) is recovered EXACTLY by
    S_n=frac(H_n-j_n xi_n+K^P_(n,ell_B)).              (GO-4)
The quantized policy still obeys this identity. The original O(B^-1) future forcing correction is explicitly retained, as are any switching terms if a chronological chart state is maintained. Dropping the correction or using the moving-state return in place of Y_n can generate a false report. A physical claim of observer backreaction would need a separately calibrated physical interaction law; the exact result here concerns mathematical representation and observation policy.

## GO-03. The local lock consumes the source information, rather than destroying it

Set the target t_n=0 in GO-02. Use q=beta^r, beta=16^4 (the stride-four radix), or any q>=2 for the finite identities. The lock lies within 1/(14q) of zero, so its q-bin label occupies at most the two seam bins and has entropy <=1 bit. Write
    A=floor(q a_n), J=2^k j_n, Z_q=floor(128q xi_n),
    G_q=(Z_q, any additional side labels).
Entropies in this note are under the uniform finite sample of actual clock records, in bits. The retained marker approximation xi'=Z_q/(128q) has error <1/(128q) and is still negative with |xi'|>=1/40.

Given J,G_q, one has |a_n+j_n xi'| <= (1/14+40/128)/q <1/q. Hence at most three adjacent possible A bins (a conservative circular count). Conversely given A,G_q, approximate the unrounded j*_n by -(A/q)/xi'. The difference is bounded by
    40/q+1600/(128q)=52.5/q,
and rounding adds at most 1/(2q). Since 2^-k>1/(2q), at most 256 possible grid choices J remain. The same support bounds hold with further conditioning. Therefore exactly at finite sample size
    H(A|G_q)-log2(3) <= H(J|G_q) <= H(A|G_q)+8.      (GO-5)
This uses only support cardinalities; no distribution assumption about pi. The support bound can be vacuous on very small shells because the marker cells themselves can already identify a clock. Such singleton cases are retained in the receipt.

The global stationary interpretation of this identity is proved in OBJECTIVE_CLOCK.md: with fixed word resolution taken after a shell-limit joining, and marker precision increasing with that word resolution, the source entropy rate conditioned on the global clock equals the unconditional source entropy rate. GO-5 then implies that the locking policy's conditional rate equals that source rate. Under normality, essentially the whole 16-bit-per-stride-four-word information is stored in the policy choices, although the observer reports near-zero entropy. Under nonnormality an intrinsic deficit may also be present. This is a precise observation-induced defect/capacity accounting, not a universal algorithmic or physical information conservation law.

The actual finite switching and bounded locking policies were executed on the original P,Z rational histories. See VALIDATION.md for exact counts, scope and the occupancy limitations. No selected normality estimate follows from constructing either type of subjective report.

