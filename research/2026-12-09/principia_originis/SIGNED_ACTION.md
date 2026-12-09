# OR-04–06 — signed primordial action, single-defect cancellation, and sharp cooling law

Use OR-02/03 and actual R_n at N=2B+1. Let e(x)=exp(2pi i x). Fix h!=0 and take B>|h| sufficiently large, so p in P_B never divides h. Define the actual changed-seed raw Weyl mean
    W_h(k)=(1/B) sum_(n=B+1)^(2B) e(h R_n+h16^n s(k)).
Its difference from the completed 15-times orbit mean is O_h(B^-2), uniformly in k, by the original positive tail. W_h(0) is the literal selected raw mean. The 15-times normality criterion transports to the original pi base-16 normality by the inherited invariant-law argument. No selected upper bound is assumed.

## OR-04. The exact signed generating action

Under OR-PARTITION the independent allowed coordinates have weights 1 at zero and t at each k_p!=0,f_p. At frequency a coprime to p their unnormalized characteristic is
    1+t sum_(k!=0,f_p) e(a k/p)=1-t-t e(a f_p/p).
At p|a it is 1+(p-2)t instead. The normalized signed Weyl insertion is therefore
    E_t W_h = (1/(B Z_B(t))) sum_(n=B+1)^(2B) e(h R_n)
                       prod_(p in P_B)[1-t-t e(h16^n f_p/p)].       (OR-SIGNED)
This exact finite formula couples the source's prebirth selection, its retarded terminal charge f_p and the subsequent signed winding. It follows directly from the common-source phase and finite character orthogonality, not from assumed temporal independence. For two-time signed insertions use a=h(16^n-16^l) in the same local formula, including the resonant case. More generally any collection of signed frequencies at arbitrary clocks yields a_p=sum_j h_j 16^j modulo p and source phase e(sum h_j R_j). This is an all-order finite coherent characteristic of the declared weighted path experiment, not a new physical action or independent source histories.

One can also realize OR-SIGNED by inserting the OR-03 commuting pullback admission filters in the HO-05 fixed-grid path action, retaining its actual source translations, then applying the terminal projector and the signed readout. At t=0 it is exactly the selected path, not the limit of a replaced source. A uniform nonzero-temperature vacuum would change the observation and may erase the selected phase.

## OR-05. One-defect suppression with every other prime held fixed

For any nonempty fixed support S subset P_B condition the allowed Gibbs law on precisely those k_p being nonzero. For p in S, k_p is uniform on the p-2 residues excluding 0 and f_p; choices on different p are independent. In fact freeze ALL other charges to arbitrary allowed values and randomize only this p: the following bound remains valid, with all the other phases absorbed into deterministic coefficients of modulus one.

The local characteristic at a nonzero frequency mod p is -(1+e(a f_p/p))/(p-2), of modulus <=2/(p-2), and at zero frequency it is 1. Since p does not divide h, for every clock n the frequency h16^n is nonzero mod p. Therefore
    |E(W_h | S)| <= 2/(p-2).
For a two-clock lag d, the corresponding frequency vanishes precisely if ord_p(16)|d. Let T_p=ord_p(16). Expanding the square with actual chronological endpoints and retaining possible complex signs gives
    E(|W_h|^2 | S)
       <= 1/B + (2/B^2) sum_(j>=1)(B-j T_p)_+ + 2/(p-2)
       <= 1/B + 1/T_p + 2/(p-2).
The last inequality follows by bounding the sum of decreasing nonnegative triangular weights by its integral B^2/(2T_p). No cancellation of the resonant terms is assumed. Thus, uniformly over ALL nonempty support sets and frozen other charge values,
    |E(W_h | S)| <= delta_B:=2/(p_min-2)=O(1/B),
    E(|W_h|^2 | S) <= sigma_B^2:=1/B+1/T_min+2/(p_min-2)=O(B^-gamma).       (OR-ONE)
This is a quantitative one-coordinate result in the actual old-prime bank, with exact terminal q, all other primary histories (at primes distinct from p) and native elapsed binary registers from the already-active regime preserved. It randomizes the VALUE of the one inadmissible primordial p-charge; it does not assert that every individual nonzero defect gives small W. Before that prime's birth this comparison is deliberately different from the literal history. This is not a source-selected cancellation theorem.

The order cutoff is useful but not essential to qualitative suppression: even without it T_p>=log(p+1)/log16 because p|16^T-1, so the same calculation gives O(1/log B). For a finite B the exact bank can be empty; use the exact T_min and trivial bounds rather than asserting asymptotic rate numerically.

## OR-06. Sharp selection-strength transition and origin susceptibility

Put P0(t)=1/Z_B(t), the exact no-defect probability. Conditional on any nonempty support, OR-ONE applies. Thus
    |E_t W_h-P0 W_h(0)| <= (1-P0) delta_B,
    0 <= E_t |W_h|^2 - P0 |W_h(0)|^2 <= (1-P0) sigma_B^2.      (OR-MIX)
More strongly couple the complex random variable W_h to W_h(0) on empty support and 0 otherwise. The expected absolute coupling error is <=(1-P0) sigma_B, by Cauchy-Schwarz. The law of W_h therefore lies within that Wasserstein-1 distance of
    P0 delta_(W_h(0))+(1-P0) delta_0.
This is a calibrated approximation to the actual reference observation law. It holds uniformly in the declared beta>=0, without assuming anything about W_h(0).

Using S_B=sum(p-2) in OR-BANK, the critical inverse selection strength is
    beta_c(B)=log S_B = 2 log B - log log B + log(39/2)+o(1).
If beta=beta_c+s for fixed real s, put t=e^-s/S_B. Then max_p (p-2)t=O(log B/B)->0, sum_p (p-2)t=e^-s. Expanding log(1+x), with error bounded by sum x^2=o(1), gives
    P0 -> exp(-e^-s).
The independent defect indicators have probabilities (p-2)t/[1+(p-2)t]. Their generating function is prod_p [1+prob_p(z-1)], so the same expansion proves that their total count tends in distribution to Poisson(e^-s) (equivalently use its characteristic function). If beta-beta_c->+infinity, sum (p-2)t->0 and P0->1. If beta-beta_c->-infinity with beta>=0, Z_B>=1+S_B t->infinity, so P0->0. The finite causal prior with no terminal postselection has the same limit because its total rejection probability is O(1/log B).

The transition is a sharp REFERENCE selection law. A hot or only moderately cooled prior can give vanishing signed means for every deterministic source, including a hostile nonnormal one. At hard cooling the actual selected value survives. Thus neither a small per-prime error rate nor a positive uniform gap in the simple defect Hamiltonian implies selected normality. At criticality the mean response carries an explicit fraction exp(-e^-s) of the selected amplitude, with a vanishing remainder; no assumption that the actual amplitude itself has a limit is needed.

Define the right derivative at t=0 of the exact finite normalized insertion, holding the original source, bank, and calibration fixed. Differentiating the finite partition over support sets gives
    (1/S_B) d/dt E_t W_h |_(0)
       = sum_p ((p-2)/S_B) E(W_h | only p defective) - W_h(0).
Similarly
    (1/S_B) d/dt E_t |W_h|^2 |_(0)
       = sum_p ((p-2)/S_B) E(|W_h|^2 | only p defective) - |W_h(0)|^2.
Therefore the first normalized susceptibility equals -W_h(0)+O(1/B), and the second equals -|W_h(0)|^2+O(B^-gamma), with the latter error nonnegative. The insertion derivative can alternatively be computed from OR-SIGNED and its two-time version; no numerically differenced tiny t is required. This gives a precise action-based inverse obstruction: persistent selected bias forces a nonvanishing normalized response to softening the primordial activation constraints. It is an equivalent selected gate, not independent evidence or an upper estimate on that response. Proving its vanishing from the actual source's retarded charge algebra, without substituting a reference Gibbs law for the selected state, is OPEN.

Hostile controls: all same-forcing seeds preserve the chronological source increments; an altered seed can lock the completed orbit. The one-defect estimates use only the unit absolute values of the frozen coefficients and are true for that hostile source-phase tape too. The hard admission test distinguishes the actual zero seed from a primordial defect, but its enforced uniqueness is not a proof that the selected winding is uniformly distributed. No finite computation of the reference phase transition proves the missing bound.

Prior work: #790 NU-11 and #791 APX establish stronger exponentially concentrated bulk reference ensembles; this packet does NOT claim to improve their large-deviation rate. Its new content is conditioning down to a SINGLE random primordial prime with other charges fixed, causal origin projector derivation, exact source-dependent signed partition, sharp cooling and susceptibility identities. It also differs from #779/781 retained-port rotation averages: here the perturbation is an actual same-forcing seed defect at a formerly unactivated prime, with an exact terminal-denominator constraint and a specified prebirth violation.
