# Which future digits of the two rational BBP paths already equidistribute?

Write q=16 and let B≤k<2B range over genuine integer clocks. Use [#758's zero-seeded four-lane readouts](https://github.com/femboy2112/SUCC/blob/54341a59a9de6c85453c936c9d4425e6b32cd351/research/2026-12-08/opposed_green_reflection/DIAGONAL_DRIFT.md) and [#761's scalar paths](https://github.com/femboy2112/SUCC/blob/dea76c7754b8c3da4869f2fd80805b5ef2457fe0/research/2026-12-08/interferentia_ternary_shuffle/SCALAR_SHUFFLE.md):

    X_k=Y_(k+1)−Y_k,   I_k=Y_(k+1)−qY_k,
    a_k=qX_k,            z_k=qX_k+10 I_k.

Every a_k,z_k is rational. For a real reading v, its next N positions starting at depth L are the circle points {q^(L+s)v}, 0≤s<N. Let D_N(L,v) be their star discrepancy, namely sup over 0≤t≤1 of the absolute difference between their frequency in [0,t) and t. This is a within-reading observation; the outer average below ranges over authentic source clocks.

**Two growing-window theorems.**

- For the shuffled scalar z_k, choose 0<κ<1/4, L=0 and N=⌊κ log_q B⌋. Then B⁻¹Σ_k D_N(0,z_k)≪_κ log(2N)N^(−1/4).
- For the ordinary scalar a_k, choose 1/4<α<β<1/2. Put L=⌊α log_q B⌋ and N=⌊β log_q B⌋−L. Then B⁻¹Σ_k D_N(L,a_k)≪_(α,β) log(2N)N^(−1/4).

Thus the selected rationals in both comparisons have provably uniform finite future words on a density-one proportion of growing clocks, at their respective depths. Precisely, for any fixed ε>0 and for every base-q cylinder of length at most (1/4−ε)log_q N with positive length, the maximum relative frequency error tends to zero in shell probability. This follows from the discrepancy bound for intervals (at most twice the star discrepancy) and Markov's inequality. The result is uniform in the choice of the word. Every one of the individual rational readings remains eventually periodic when followed to infinite depth.

**Clock mechanism and scale.** Put b=15π/16, e_k=q^k(π/16−P_k), with C>0 as in #758. On the real line one has

    a_k = q^(k+1)b − q(e_(k+1)−e_k),
    z_k = q^(k+1)b + 176e_k−26e_(k+1).

The absolute asymptotics in #758 give the following applicable real drifts:

    a_k = q^(k+1)b + G(k) + O(k^(−1/2)),  G(x)=−12 C x^(−1/4),
    z_k = q^(k+1)b + F(k) + O(k^(−1/4)),  F(x)=150 C x^(3/4) − 150π/64.

For a_k the difference e_(k+1)−e_k has leading (3C/4)k^(−1/4) by the signed lane expansion through its k^(−1/4) term with O(k^(−1/2)) remainder. Consequently at all depths r≤(1/4−ε)log_q B the ordinary rational reading q^r a_k stays within O(B^(−ε)) of the genuine real-circle phase q^(k+1+r)b. The ordinary theorem above starts beyond the scale where this shadowing estimate tends to zero. At depths log_q(B)/4+O(1) the leading real displacement is of order one; it can wind around the circle thereafter. This is a crossover for the proved real approximation, without any claim that a fraction of digits must change before or after a particular clock.

**Finite Gram estimate.** The same proof works on both paths. Write v_k=q^(k+1)b+D(k)+O(B^(−τ)), using D=F or G and τ=1/4 or 1/2. Denote the relevant power in D(x) by γ=3/4 or −1/4. Fix 1≤h≤N, and put V_N(k)=N⁻¹Σ_(s<N)e(hq^(L+s)v_k), e(t)=exp(2πit). Expanding the square at lag d≥1 and initial rung s<N−d gives the shell average of

    e(l q^(L+s) v_k),       l=h(q^d−1).

Make the integer substitution j=k+s. The contribution of the unknown real digit sequence is now e(l q^(L+j+1)b), the same unit vector for every s at fixed d. Returning all shifted shells to the single interval B≤j<2B has absolute cost ≤2N/B per normalized mean. The phase error costs O(N q^(L+N) B^(−τ)). The remaining test against the common unit vector is the conjugate of the unit function

    e(−l q^(L+s) D(j−s)).

For distinct s>t the Gram entry of these test vectors has phase up to sign l q^L [q^s D(j−s)−q^t D(j−t)]. Its first derivative on the shell has magnitude comparable to K B^(γ−1), K=l q^L(q^s−q^t), and is monotone. Indeed in the first and second derivatives the larger term has coefficient ≥q times the smaller and the ratio of the two shifted powers is 1+O(N/B), uniformly. The constant in F does not affect these derivatives. Both derivatives have constant nonzero sign for large B. The first derivative has magnitude <1/2 eventually in the two stated ranges: K≤N q^(L+N), and the exponents give κ−1/4<0 and β−5/4<0 respectively. The first derivative estimate (telescope by the consecutive exponential differences with their monotone small increments) consequently bounds each normalized off-diagonal magnitude by O(B^(−γ)/K). In the shuffled case K≥1, giving O(B^(−3/4)). In the ordinary case K≫B^α, giving O(B^(1/4−α)). These estimates retain the actual scalar weights and do not use a distribution for b.

For a bank of n=N−d such tests with off-diagonals bounded by η, their Gram matrix has norm ≤1+(n−1)η. For the arbitrary common unit vector the sum of absolute correlations is at most √[n(1+(n−1)η)]≤√n+n√η. Summing over d in the square gives uniformly in h≤N

    B⁻¹ Σ_k |V_N(k)|²
       ≪ 1/√N + √η + N/B + N q^(L+N) B^(−τ).

In both regimes all terms after the first are polynomially small in B up to logarithms. Cauchy–Schwarz and the ordinary Erdős–Turán inequality with frequency cutoff H=N give the claimed star discrepancy estimate. [First derivative proof on the original clock](https://github.com/femboy2112/SUCC/blob/54341a59a9de6c85453c936c9d4425e6b32cd351/research/2026-12-08/opposed_green_reflection/DIAGONAL_DRIFT.md) · [Theorem F.3, Erdős–Turán inequality](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf)

**A test before the crossover would settle the real question.** Fix 0<κ<1/4, N=⌊κ log_q B⌋. Then π is base-16 normal if and only if B⁻¹Σ_k D_N(0,a_k)→0. For the easy implication, closeness to the genuine q-orbit on all these rungs transfers the character means with o(1) error. Time reindexing by s≤N replaces the averaged physical length-N character mean by its original shell average at cost ≤2N/B. Vanishing of the mean star discrepancy implies cancellation for each fixed character, for instance by bounded variation. Conversely normality makes the physical orbit generic for Haar. For each fixed block length M the continuous character means of M steps have limiting mean absolute value at most 1/√M on growing shells, by Haar orthogonality. Decompose the N steps into blocks of length M (a remainder costs O(M/N)), and shift each starting shell by at most N with error O(N/B). Then let B and M tend to infinity in this order. For each fixed h the ordinary readings inherit vanishing mean absolute character means by early-window shadowing. For the discrepancy use Erdős–Turán at any fixed cutoff H, then send H→∞. Thus bringing the ordinary-path estimate across the 1/4 threshold would be sufficient. The later-window proof breaks there at its explicit Gram factor B^(1/4−α); one cannot continue its bound across that boundary just by increasing the precision of a calculation.

**Hostile control.** Set the physical coefficient b to zero in the drift model v_k=q^(k+1)b−12C k^(−1/4); the late-window proof still applies, since it pays only a norm bound for the physical vector. In every early window its readings tend uniformly to zero. This control preserves the stated analytic form of the first drift while changing the physical coefficient and the exact rational source. It excludes a proof of π-normality from the late dephasing estimate alone.

[Finite source replay and synthetic controls](shuffle_windows.py) · [Receipt](shuffle_windows_receipt.json)
