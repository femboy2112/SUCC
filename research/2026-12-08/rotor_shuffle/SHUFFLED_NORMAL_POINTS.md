# The shuffled limiting law gives full mass to normal numbers

In [TS-06, #761](https://github.com/femboy2112/SUCC/blob/dea76c7754b8c3da4869f2fd80805b5ef2457fe0/research/2026-12-08/interferentia_ternary_shuffle/SCALAR_SHUFFLE.md), the authentic pair consists of X=15Y+I and the innovation I. On every limiting joint shell law the map (X,I)↦(16X,I) preserves the law, and I is circle Haar. The two scalar path readings on the limit therefore have the laws ν of X and ρ of X+10I. The line below deals with the *support in the measure-theoretic sense* of these laws: for example a singular law can have full topological support.

Fix an integer q≥2, any nonzero integer c, and replace (16,10) with (q,c). Let m be circle Haar, e(t)=exp(2πit), T(x)=qx mod 1, and let N_q be the set of points normal in base q. Equivalently every nonzero character has vanishing mean along the forward T-orbit of such a point. Assume (X,I)↦(qX,I) preserves the joint law and I is Haar. All conclusions apply to every genuine limiting law with the original labels (16,10).

**Theorem.** ρ(N_q)=1. Furthermore, writing θ=ν(N_q), the largest common submeasure of ν and ρ is exactly θm. The total variation distance, with probabilities normalized to distance at most one, is

    sup_E |ν(E)−ρ(E)| = 1−θ.

In particular the absolutely continuous part of ν relative to ρ is exactly θm. On the original limiting law it suffices to prove the qualitative one-sided property ν≪ρ. On a non-Haar ergodic ν the two readings are mutually singular. The result needs neither ergodicity of ν nor positive entropy.

**Genuine finite Bessel budget.** Take conditional laws ν_i of X given I=i. They are T-invariant for m-almost every i by testing the joint invariance against a countable dense family of circle functions and arbitrary bounded functions of i. Put g_h(i)=∫e(hx)dν_i(x). Then g_(q^s h)=g_h and |g_h|≤1. For h≠0, the moments of ρ along its q-ladder are Fourier coefficients of g_h at distinct nonzero frequencies −chq^s. Including the zero coefficient gives

    |ν̂(h)|² + Σ_(s≥0)|ρ̂(q^s h)|² ≤ ∥g_h∥₂² ≤1.

In rotor units E(λ)=Σ_(h≠0)|λ̂(h)|²/(2π²h²), every path pair consequently satisfies E(ν)+Σ_(s≥0)E((T^s)_*ρ)≤1/6. The positive sum proves that the dilated shuffled laws converge weakly to Haar along the *whole* ladder. The law ρ itself can already have a nonzero Fourier coefficient. For example choose Haar I and let ν_i put weight p(i)=(1+cos(2πc q^j i))/2 at 0 and weight 1−p(i) on the uniform circle grid of any odd prime order coprime to q and not dividing q^j. Conditional stationarity holds. The ν̂(q^j) value is 1/2 and ρ̂(q^j)=1/4. Here j can be prescribed arbitrarily large when q^j≥1.

**Two-time proof of almost sure normality.** For a point z write W_N(h;z)=N⁻¹Σ_(r<N)e(hq^r z). Expand its squared modulus under ρ. At lag d≥1 and starting rung s<N−d the off-diagonal coefficient is ρ̂(q^s l_d), where l_d=h(q^d−1)≠0. The Bessel budget for the fixed l_d followed by Cauchy–Schwarz bounds the sum of its magnitudes over s by √(N−d). Thus

    ∫ |W_N(h;z)|² dρ(z) ≤ 1/N + (2/N²) Σ_(d=1)^(N−1) √(N−d)
                            ≤ 1/N + 4/(3√N).

At N=j³ these bounds are summable in j. Chebyshev and the first Borel–Cantelli lemma give W_(j³)→0 almost surely, on one full-measure set for all integer h≠0. Between adjacent cubes the relative gap tends to zero; bounded summands interpolate the whole sequence. The Weyl criterion gives ρ(N_q)=1. This argument estimates correlations at different readings of the same orbit. Convergence of the one-time marginals alone would leave that step open.

**Identification of the common mass.** N_q is invariant under T and T⁻¹ as a set. For almost every i, ν_i restricted to N_q is θ(i)m, θ(i)=ν_i(N_q). Indeed it is invariant, and averaging any continuous test in time gives its Haar integral pointwise on N_q. Dominated convergence gives equality of measures. The measure from these normal X values contributes θm to ν and also θm to ρ, since translation by ci preserves Haar. The other part of ν is carried on N_qᶜ; the other part of ρ is carried on N_q by the theorem. These remaining measures are mutually singular. This proves the common-mass and variation formulas. In particular a probability bound on a single event class monitoring nonnormal behavior might transfer the result, even if direct equality of the two laws is hard.

**Information dimension of the shuffled coordinate.** Let Q_L be the first L base-q digits, H_L(ν)=H(Q_L X), and h=lim H_L(ν)/L, using natural logarithms. For every finite partition C of I, block entropy and joint invariance give

    H_(mL)(ν)−H(C) ≤ H(Q_(mL)X | C) ≤ m H(Q_L X | C).

Let m grow and refine C to obtain H(Q_L X|I)≥Lh. Hence I(Q_L X;I)≤H_L(ν)−Lh=o(L). Under the product of the separate laws, Q_L X+Q_L(cI) mod q^L is uniform because cI is Haar. The data-processing inequality for relative entropy gives its true entropy at least L log q−[H_L(ν)−Lh]. One binary carry recovers Q_L(X+cI) from this sum, so

    L log q−[H_L(ν)−Lh]−log 2 ≤ H(Q_L(X+cI)) ≤ L log q.

Thus ρ has full Shannon information dimension on all surviving shell laws. This is a statement at fixed limiting law; it makes no assumption of a density for ρ.

**Finite-resolution controls.** For X uniform on a q-coprime grid of denominator Q and independent Haar I, ν is purely periodic, ρ=m, and the two laws have total variation one. The signed inverse-rotor energy is exactly 1/(6Q²) and tends to zero as Q grows across these *different* examples. Therefore the common-mass formula has no uniform modulus in this energy over all possible stationary inputs. Conversely a mixture of this grid with Haar in weights 1−θ and θ has variation 1−θ and energy (1−θ)²/(6Q²). The proof is Fourier projection onto Q-divisible modes. Every actual finite rational observation is eventually periodic and hence outside N_q. Its law can still converge weakly to a measure giving N_q full mass. In [the finite clock theorem](SHUFFLED_CLOCK_WINDOWS.md) a growing finite digit test substitutes for that discontinuous set.
