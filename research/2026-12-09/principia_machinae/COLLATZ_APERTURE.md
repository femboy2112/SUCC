# MACHINAE I — Collatz branch transport and self-budgeting BBP observation plates

Research-only child of #776 (56bd916ebc413a18219ec13f8fa0a537597983e0). #775 (73d33fc6791a02431100fbd28e3c38bedbdc6e09) is a read-only sibling. Use #767 TC-01/02, #768 CV-01, #774 DA-01–05 and #776 AP-01–05. Main at recovery was a050f794e65363fd52d619068240e853390bd98a. No changes to original forcing, seed or canonical frontier.

The author asks whether the product 2^m 3^(k-1) has a Collatz interpretation and whether successive arithmetic observation plates can adapt to their own history. Here there is an exact affine branch transport and a proved selected conditional-energy transition. This does not identify the BBP recurrence with Collatz, prove positive-integer Collatz convergence, or prove pi normality.

## MC-01. Binary-to-ternary branch return

Use the shortened Collatz map T(n)=n/2 for even n, (3n+1)/2 for odd n, on nonnegative integers (and its usual 2-adic extension). If epsilon_i=T^i(n) mod 2, i=0,...,m-1, let s=sum epsilon_i. Composition gives
    T^m(n)=(3^s n+c_epsilon)/2^m.
Start c_0=0; c_(i+1)=3^epsilon_i c_i + epsilon_i 2^i. This is exact by induction. Each length-m parity history corresponds to exactly one residue r_epsilon modulo 2^m. Proof by induction: within the branch n=r+2^m z, T^m(n)=T^m(r)+3^s z. Because 3^s is odd, the next parity selects exactly one of the two lifts of r modulo 2^(m+1). Thus every binary parity word occurs exactly once modulo 2^m. This is the finite form of the classical Bernstein–Lagarias conjugacy to the binary shift, not a new priority claim (D. Bernstein and J. Lagarias, The 3x+1 conjugacy map, Canadian J. Math. 48 (1996), https://websites.umich.edu/~lagarias/doc/bernstein.pdf).

With branch history retained the map is an exact bijection between the integer cylinders:
    r_epsilon+2^m Z  <->  T^m(r_epsilon)+3^s Z.
On nonnegative inputs restrict z to the appropriate nonnegative half-line. In finite quotients, for u>=0, the pair consisting of epsilon and n mod 3^u is equivalent to the pair epsilon and T^m(n) mod 3^(s+u). Indeed the latter recovers z mod 3^u by subtracting T^m(r_epsilon) and dividing by 3^s. Reconstruct n modulo J=2^m 3^u. The branch history is indispensable; distinct histories may yield the same output.

For the affine multiplier a=3^s/2^m, normalized local absolute values are |a|_infty=3^s/2^m, |a|_2=2^m, |a|_3=3^-s. Their product is 1. The ratio |a|_2/|a|_3=2^m3^s is exactly the arithmetic form of the BBP clock aperture when u=s. These are different instruments (local dilation versus residue label size); the identification is the common exact prime-exponent expression. Neither product-formula conservation nor an average contracting real branch proves a selected orbit contracts. The parity-word ensemble below is over initial clock residues, not over successive iterates of one Collatz seed.

## MC-02. Source-authenticated adaptive clock

Keep b=16, R_n=15 U_n, original four signed lane recurrence and zero seed, N=2B+1. Write R_N=a/q reduced, Q0=3^e||q, c=[3^e R_N]_(3^e). TC-01 gives Q0 asymp B with actual orientation. Set X_t=[c b^-t]_(Q0)/Q0, t=1,...,B, and n=N-t. By CV-01 the actual binary reading R_n mod 2^m is an invertible relabeling of n mod 2^m for m<=4(B+1). By LTE, b has order 3^u modulo 3^(u+1), so observing the low u+1 digits of the actual unit numerator [c b^-t]_(Q0) is equivalent to n mod 3^u whenever 0<=u<=e-1. This is precisely DA-01. The first ternary digit fixes orientation, not a new clock bit.

At fixed m read the Collatz parity history of n through its authenticated binary residue. If its Hamming weight is s, read u=min(s,e-1) informative ternary digits in addition. The joint label is the parity word plus the indicated low u+1 digits of the actual ternary charge. Each label cell is exactly one residue class modulo J_epsilon=2^m3^u intersected with 1..B (using t or n consistently). Its ternary depth is genuinely adaptive. By MC-01 the pair is also equivalent to the parity history plus the output residue T^m(n) mod 3^(s+u). No randomness or substitution of the primary numerator is used.

For uniform sampling of the actual B clocks write
    D_ad(B,m)=sum_lambda (N_lambda/B) E(law(X_t|lambda)),
where E is the full Green energy relative to Haar, with point capacity 1/6. For a fixed period J define D_J identically using t mod J. Inherit the uniform DA-ENERGY bound
    D_J <= J/(3B) + 2 sqrt(Q0/3^v3(J))(1+log Q0)/(3B) + 8*3^v3(J)/Q0
when 1<=J<=B/2; for larger J the point cap suffices. In particular D_J << J/B+log(2B)/sqrt(B), uniformly for the actual Q0 asymp B. The elementary proof in DA-03 uses conductor collapse of actual pair differences, not independent clocks.

If J_epsilon>=B then every such cell is a singleton, so its conditional energy is exactly 1/6. For any integer cutoff r>=0, the contribution from parity histories with s<=r is at most D_(2^m 3^min(r,e-1)). This follows because that set of histories is a union of binary classes and the common finer period refines every one of its adaptive cells. Conditional mean-square energy increases under refinement by Jensen (VF-02). The set remains a union of cells under the finer observation, so the restricted sum is bounded by its full nonnegative energy. If r<0 the contribution is zero.

## MC-03. Sharp adaptive transition

Suppose m=m_B->infinity, m<=4(B+1), and put
    s_*=(log B-m log 2)/log 3,
    z_B=(s_*-m/2)/(sqrt(m)/2).
If z_B->z in the extended real line then
    D_ad(B,m)->(1-Phi(z))/6,                             (MC-TRANSITION)
where Phi is the standard normal CDF (Phi(-infty)=0, Phi(+infty)=1). Hence for unbounded m tending to infinity, D_ad->0 iff z_B->+infty. Bounded m is harmless separately. The critical depth is log B/(log 2+log 3/2). This is a selected conditional-energy theorem, NOT a claim about the full digit distribution.

Proof. If 2^m>=B, all binary labels are singletons. Otherwise the law of n mod 2^m differs in TV from uniform by <=2^m/(4B) (exact formula from DA-01); in any case every event of binary residues has empirical probability at most 2 times its uniform probability for 2^m<=B. Under uniform residues the parity word is uniform by MC-01, so s has the exact Bin(m,1/2) law. For finite z we have m~log B/(log2+log3/2), hence 2^m/B->0. Also if z_B->+infty this last ratio tends to zero. The cap e-1 does not affect whether J_epsilon>=B once m grows: 2^m3^(e-1)>B eventually by the selected Q0 asymp B. Thus s>=ceil(s_*) saturates the clock. Take r=min(m,floor(s_*-m^(1/4))) and apply MC-02 on the good histories if r>=0. Their finer period satisfies J/B<=3^-m^(1/4) and their total energy tends to zero. For finite z the intermediate strip r<s<ceil(s_*) has probability tending to zero by the binomial CLT (width o(sqrt m)), while the saturated set has mass tending to 1-Phi(z). For z=+infty Chebyshev gives good mass tending to one. For z=-infty either binary labels already saturate or the nonsaturated event has mass at most twice its vanishing binomial mass by Chebyshev. Use the point cap on all unclassified histories. This proves the formula, including the endpoints. If z_B does not tend to +infty, take a subsequence bounded above and then a convergent extended-real subsequence; the formula gives a positive limiting energy. At z=0 the limit is 1/12, from half the branches saturating at point capacity 1/6. This numerical equality with -zeta(-1) is entirely explained by the declared capacity and binomial median, not a zeta functional equation or physical invariant.

## MC-04. A recursive stopping plate with an exact entropy budget

Let C_B->infinity with C_B log C_B=o(B). Start J=1, m=s=0. Acquire one more parity bit of n; multiply J by 2 for a zero bit and by 6 for a one bit, reading one extra informative ternary digit in the latter case. Stop at the first J>=C_B. Then C_B<=J<6C_B. For large B no ternary-depth cap is reached because 3^s<=J<<Q0. Binary depth at most ceil(log_2 C_B) is within the authenticated range. The stopping decision depends only on the retained parity history; its terminal leaves are disjoint residue cells of the indicated periods. One can reconstruct every earlier plate label from the final leaf, and recover the input cylinder by MC-01. This is a recursive observation policy, not a dynamical law for R_n.

For a fixed terminal depth m, the interval [C_B,6C_B) permits at most two integer s because log_3 6<2. Thus there are O(log C_B) possible period types. Restrict to one type: the corresponding terminal histories are a union of whole classes of that fixed period, so their energy contribution is <=D_J. Summing the uniform DA bound proves
    D_stop << log C_B (C_B/B + log(2B)/sqrt B) ->0.      (MC-STOP)
This pays the true adaptive label projection, including correlations between the choice and the observations. E.g. C_B=B/(log B)^2 acquires nearly log B nats of clock information without conditional saturation.

Each nonempty leaf of period J has N_lambda=B/J+O(1) uniformly. Since J<=6C_B=o(B), the transcript entropy is
    H(label)=sum_lambda (N_lambda/B) log(B/N_lambda)
            = E log J + O(C_B/B)
            = log C_B+O(1).
No extra hidden bit of branch choice is assumed free: the whole transcript is a deterministic function of the terminal label, with all intermediate parity bits and ternary refinements retained. If additional observations/choices are made charge their joint information as in AP-03. The number of cells is O(C_B) also by their minimum visit count. Under uniform residues modulo 2^ceil(log_2 C_B), the parity bits of n are independent fair bits as a counting theorem. The TV cost for actual B clocks is O(C_B/B). The law of large numbers for the increasing sum m log2+s log3 then proves that the stopping depth divided by log C_B tends in empirical probability to 1/(log2+log3/2). One direct proof evaluates the binomial sums at the two deterministic depths (1 +/- epsilon) log C_B/(log2+log3/2); crossing earlier/later is a vanishing event. This concerns the ensemble of clock histories, not a selected infinite Collatz path.

## MC-05. Paid selected projection and the remaining complement

Let A_h(t)=exp(2 pi i h X_t) and F_h(t)=exp(2 pi i h w^(3)/16^t) with the actual complementary terminal word from TC-01. The source Weyl mean satisfies W_B(h)=E_t A_h F_h+O_h(log B/B). For any of the adaptive partitions above, use its orthogonal conditional expectation Pi. The full Green Fourier identity implies
    ||Pi A_h||_2^2 <= pi^2 h^2 D_ad
(and the same for D_stop). Thus the removed signed contribution |E A_h Pi F_h|<=pi |h| sqrt(D) by Cauchy–Schwarz and ||F_h||=1. In every subcritical regime proved in MC-03/04,
    W_B(h)=E A_h (I-Pi)F_h+o(1).                       (MC-PAID)
This is a genuinely paid adaptive projection on the literal source. It improves the fixed common-period aperture of DA-05 without assuming the complement mixes or treating the chosen branch as independent of the clock. At the critical or saturated regimes the estimate does not certify removal of this term. A singleton-label hostile control gives maximal conditional energy even for a perfectly uniform reference sequence. The remaining signed overlap can be large: the compatible changed terminal words and same-forcing seeds in TC-03 and #773 IF-04 pass all label identities while locking the full phase. The actual signed cancellation remains OPEN. PLATES.md gives a distinct, certified finite-difference continuation, in which one may choose further banks and strides on each history leaf.

Classical references: Bernstein–Lagarias above; the elementary binomial central limit theorem and the weak law are the only new asymptotic probabilistic inputs, applied to the proven uniform finite clock ensemble. No imported result about the behavior of positive Collatz orbits is assumed. Reproducibility and claim ledger in README.md.