# Exact observer information and a two–three rigidity test for the selected source

Use the rational registers from [#758](https://github.com/femboy2112/SUCC/blob/54341a59a9de6c85453c936c9d4425e6b32cd351/research/2026-12-08/opposed_green_reflection/OBSERVER_INFORMATION.md). On any weak limit of doubling shells of their pair (Y,I) modulo one, I is Haar and the law μ is invariant under (y,i)↦(16y+i,i). Consequently (X,I), with X={15Y+I}, is invariant under (x,i)↦(16x,i). The projected marginal ν on X is the shell limit of the genuine completed orbit 15·16ⁿπ/16 at the same clocks. Haar at all these limits is equivalent to base-16 normality of π, as proved in #758. Multiplication by d modulo one is denoted T_d below. All information quantities concern limiting laws, with natural logarithms.

## The observer's rate is an equality even before testing tripling

Set s=16ᴸ, Q_L(x)=⌊s{x}⌋, H_L=H(Q_LX), h=lim H_L/L, D_L=H_L−Lh. Stationarity of ν under T₁₆ gives this limit by subadditivity. The canonical half-open cells cover endpoint atoms. For every L one has

    L(log16−h)−D_L−log16 ≤ I(Q_LY ; Q_LI) ≤ L(log16−h)+log16.

Consequently the two readouts share exactly log16−h nats per additional hexadecimal place in the limit. Both marginals have Shannon information dimension one. Their joint Shannon dimension, with logarithmic scale L log16, is 1+h/log16. These statements hold on *every* genuine shell limit independently of tripling invariance.

To prove the upper bound, condition on any finite partition C of the static variable I. For m successive blocks of L digits, (T₁₆,id) invariance and the entropy chain rule give

    H_(mL)−H(C) ≤ H(Q_(mL)X | C) ≤ m H(Q_LX | C).

First send m→∞ with L,C fixed. Hence H(Q_LX | C)≥Lh, including C=Q_LI. The carry J=⌊15{sY}+{sI}⌋ takes values 0,…,15, with Q_LX=15Q_LY+Q_LI+J modulo s. This recovers X's bin from the pair and the carry, so H(Q_LY|Q_LI)≥Lh−log16. For the lower bound, apply relative entropy under the map (a,b)↦15a+b mod s. Under independent marginals its output is uniform because Q_LI is uniform, while under the true law its output is determined by Q_LX,J. The resulting bound is log s−H_L−log16 as in #758.

For the marginal Y, the preceding block estimate bounds I(Q_LX;Q_LI) by D_L. Under independent marginals Q_LX−Q_LI is uniform; under the true coupling it is 15Q_LY+J modulo s. The same finite data-processing inequality gives H(Q_LY)≥log s−D_L−log16. Since D_L/L→0, this proves the marginal and joint dimensions. A biased or singular full-dimensional marginal can occur in general; this conclusion determines Shannon scaling.

## What maximally shuffling by 16 and 3 would actually require

Add the separately testable hypothesis (T₃)_*ν=ν. It concerns the projected selected orbit; the joint law need not be invariant under tripling. Let θ be the mass of the Haar component in the joint-ergodic decomposition for T₁₆ and T₃. Rudolph's theorem applies because 16 and 3 are relatively prime. On every joint-ergodic component either the measure is Haar or its T₁₆ entropy vanishes. [Rudolph, Ergodic Theory and Dynamical Systems 10 (1990), 395–406](https://doi.org/10.1017/S0143385700005629)

It follows that ν=θm+(1−θ)ν₀, with m Haar and h(ν₀)=0 if θ<1. One justification for averaging the component entropies uses the same block argument above with the invariant component label as the static variable. For any finite coarsening of that label the conditional L-block entropy is ≥Lh. Refine the labels at fixed L; then send L→∞ and use bounded convergence for the component block entropies divided by L. Concavity gives the opposite inequality. This proves entropy affinity here and hence h(ν)=θ log16. It permits an arbitrary mixture of components. Merely proving positive average entropy would allow 0<θ<1.

There are two further operational consequences. Write C_X(L)=Σ_w ν(w)² over length-L hexadecimal cells; similarly C_pair(L) sums squares of probabilities of joint L-by-L readouts. These are repeat probabilities of two independent draws of a clock from the limiting law, not assertions about independent ticks along a trajectory.

1. **Dimension gap.** If θ<1 then C_X(L)≥(1−θ)² exp(−H_L(ν₀)), by Jensen's inequality for the order-two entropy. Thus −log C_X(L)/(L log16)→0. Since the I marginal is uniform, C_pair(L)≤1/s. For any fixed X bin at most 16s joint bins can feed it: for each of s values of Q_LY there are at most sixteen allowed Q_LI. Cauchy–Schwarz applied to their contributions within that X bin, then summing bins, gives C_X(L)≤16s C_pair(L). Splitting a joint bin across X bins only decreases the sum of squares of its split masses. Hence the limiting joint collision dimension is exactly one. If θ=1 the Haar branch in #758 gives μ=m×m and the two collision dimensions are respectively one and two. Thus a positive limsup collision exponent on X, or a limsup exponent above one on the pair, already selects Haar under the stated tripling hypothesis.

2. **A fixed list budget measures the whole defect.** For any 0<η<1 let F_L(η) be the mass of the most likely ⌊s^η⌋ projected words. Then F_L(η)→1−θ. For ν₀ the per-symbol expected surprisal H_L(ν₀)/L tends to zero. Markov's inequality shows that its words of probability at least s^(−η/2) carry mass tending to one and number at most s^(η/2). Include these in the list. Any list under the budget captures at most θs^(η−1) of the Haar component. These bounds prove the limit, including θ=0,1. Under tripling invariance the observer mutual information per digit, divided by log16, is exactly this same limiting fraction 1−θ.

For example, one may choose η=1/2 once. Proving that no list of 4ᴸ projected words captures a persistent positive mass on any limiting law, together with tripling invariance on every such law, suffices for normality. This list test admits exponentially nonuniform digit laws by itself. A fair iid source using only digits 0 and 1 has collision exponent 1/4, satisfies the positive-exponent test, and its support in [0,1/15] is moved outside itself by tripling. For the list test at η=1/2 use instead eight equally likely digits 0,…,7, whose exponentially many words defeat that budget while giving a non-Haar law. Its failure of tripling invariance also follows directly from Rudolph and its positive entropy. At the other pole, δ₀ is invariant under both maps and has zero collision exponent. The mixture (m+δ₀)/2 is common invariant with positive Shannon entropy and collision exponent zero. The original homogeneous locked-seed control realizes X=0 with the same rational innovations, as in #758. These laws distinguish the new obligations. No classification of all invariant zero-entropy measures is assumed.

## An exact rational scalar tests the tripling obligation

Take raw phases x_n={15U_n(1)} on clocks B≤n<2B from the literal recurrence, and their empirical law m_B. They are within O(B⁻²) in circle distance of the corresponding completed phases. Let b(t)=B₂({t})=1/6−{t}(1−{t}), and evaluate the rational statistic

    D₃(B)=B⁻² Σ_{n,l} [b(3x_n−3x_l)+b(x_n−x_l)−2b(3x_n−x_l)].

The Fourier series of b gives exactly Σ_{h≠0} |m̂_B(3h)−m̂_B(h)|²/(2π² h²). Thus D₃≥0, and along any weak shell limit its limit vanishes if and only if ν is tripling invariant. The raw-to-completed change is at most 16 times the maximum phase displacement by Lipschitz continuity. There is also a finite spectral estimate

    |m̂_B(3ʲh)−m̂_B(h)| ≤ π |h|(3ʲ−1) √D₃(B)/2,

by combining the two ±h harmonic terms and telescoping over the ternary ladder. This lets a finite observer measure the strength and range of repeated modes. Here b(0)=−2ζ(−1) is the normalization of the Green kernel; adding any constant leaves this signed mass-zero test unchanged. [Bernoulli Fourier series](https://dlmf.nist.gov/24.8)

The probe computes D₃ on original rational phases by signed weighted rank sums and independently by ordered pairs on small shells. A uniform 5-point grid is unchanged by tripling, whereas a single fixed T₁₆ point at 1/5 gives D₃=12/25. For the completed source this latter law is realized by the shifted seed 1/75−π/16 (since X uses the multiplier 15). The first appearance of denominator 10 under a decimal observation convention supplies no tripling-invariance identity. The point 1/10 goes to 3/5 after one radix-16 tick and to 3/10 after a ternary tick. These maps commute while their individual pushforward laws differ.

**Open arithmetic step.** Both the actual D₃(B)→0 and positive collision exponent at each genuine shell limit remain unproved. Resolution L is taken on the limiting law; a comparison at one moving radius or a finite table of small defects cannot substitute for the ordered limits. When reading empirical quantized words, use partitions with limit-null boundaries or control their boundary mass; the signed continuous scalar has no such caveat.
