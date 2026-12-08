# Exactly when the next trial exposes a compartment boundary

A single window of width one digit, tested at finitely many origins, already has a precise observation law. It supplies a constructive version of the proposed “rival slips into the next observation” quantifiers.

**Stationary trial theorem.** Fix an integer b≥2 and a probability measure invariant under x↦bx mod 1. Use half-open digit cells and the terminating expansion at radix endpoints. At depth m≥1 take all K=b^m possible origins k/K and count mass in the circular window [k/K,k/K+1/b). Then all these reports equal 1/b if and only if every m-digit word has probability b^(-m).

Proof. Write p_k for the mass of the kth cell of width 1/K and W_k for the window mass. Adjacent reports satisfy the exact boundary identity

    W_(k+1)−W_k = p_(k+K/b)−p_k                     (indices modulo K).

Flatness thus means p_(av) is constant as the first digit a varies with the suffix v held fixed. The mean of the reports is 1/b, since every cell occurs in K/b windows. By invariance, summing over a gives the (m−1)-word probability p_v. Therefore p_(av)=p_v/b. Summing over the final letter in this identity passes it to words of length m−1, and iteration gives p_(av)=b^(-m). Uniform words conversely give flat reports. In a nonstationary finite sample the boundary identity remains exact; stationarity in the word-uniformity implication must be justified. The criterion applies directly to a full periodic orbit or to a stationary subsequential law of the authentic clock.

**A rival at every finite stage, with a guaranteed next-stage detection.** Take a cyclic de Bruijn word of order m, which visits every m-word once in M=b^m clocks. Repeating it gives a rational point and its invariant periodic orbit measure. It passes all trials at every depth up to m. At depth m+1, every suffix v of length m still occurs once and has only one realized predecessor. The b counts of the cells av are a cyclic one-hot vector. Its adjacent differences include exactly one +1 and one −1, including when b=2. Across the finer grid of bM origins, **exactly 2M** adjacent reports differ, each by 1/M. At least M of the bM origins themselves differ from 1/b by at least 1/M: each nonzero adjacent difference has a discrepant endpoint, and any endpoint belongs to at most two such pairs. Thus at least 1/b of the finer trials expose a discrepancy at the stated precision, for every m.

The rational point has denominator dividing h=b^M−1, so its hth Fourier coefficient is exactly one at every clock and b does not divide h. Its stationary digit entropy rate is zero. As m tends to infinity, these orbit laws nevertheless converge weakly to Haar because each fixed word becomes exactly uniform. Consequently every finite observer here admits an explicit maximally predictable rival. There is no single stationary nonnormal rival passing every level. The witness frequency, the identity of the rival and the needed count precision can change with m. This realizes the difference between “for every observer depth there exists a rival” and “there exists a rival for every depth.”

**Finite trial realization of the continuum test.** For any finite or infinite circle probability law ν let A=b²∫(ν([t,t+1/b))−1/b)²dt. For any K divisible by b let A_K be this same normalized square averaged over the K equally spaced origins, with any common origin offset. Then

    |A_K−A| ≤ b²/K.

The grid mean of window occupancy is exactly 1/b, since groups of b equally weighted origins separated by 1/b tile the circle. In the quadratic term any pair of sample points is jointly covered over an arc of origins of length (1/b−‖x−y‖)₊, with zero-length overlap in the endpoint case. A K-point uniform grid counts a half-open arc to within 1/K of its length. Integrate this bound under the product of ν with itself. For b=2 the antipodal boundary still has empty overlap under the half-open convention. Thus along doubling BBP shells, *any* trial budget K_j divisible by 16 with K_j→∞ suffices for the equivalence A_(K_j)→0 iff π is hexadecimal normal. It can grow arbitrarily slowly. Each budget uses all K_j named origins on the same B=2^j shell. This does not assume that sampling a single changing origin at each clock implements the same observation.

[Cyclic word construction and signed boundary counts](finite_trials.py) · [Exact receipt](finite_trials_receipt.json) · [Underlying full-shell equivalence](ARC_DISCREPANCY.md)
