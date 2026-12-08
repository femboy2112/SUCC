# A persistent defect forces a positive rate of shared information at fine resolution

Form the [two rational readouts](DIAGONAL_DRIFT.md) y_k={Y_k} and i_k={Y_(k+1)−16Y_k}. Their construction uses the four original moment lanes at the literal seed. Let μ be any weak subsequential limit of their joint empirical measures on B≤k<2B, B→∞. Write (Y,I) for a pair with law μ. Randomness in this definition represents sampling a clock in the limiting observer law. Let X={15Y+I}, with law ν. Its observed orbit tracks the original 15·16^kπ/16 with vanishing circle error. For digit resolution L≥1 let Q_L(x)=⌊16^L{x}⌋ and use Shannon entropy and mutual information in nats.

**Theorem.** On every such limit exactly one of the following holds.

- If ν is Haar, μ is independent Haar on both coordinates. The two finite readings have zero mutual information at every L.
- If ν differs from Haar, its base-16 digit entropy rate h(ν) is strictly below log 16, and

      liminf_{L→∞} I(Q_L(Y);Q_L(I))/L ≥ log 16−h(ν)>0.

In the second case the unquantized pair has infinite mutual information. Thus base-16 normality of π is equivalent to independence of these *two explicitly computable rational readings* on every limiting shell law. An equivalent weaker-looking test asks that each such law have sublinear mutual information growth in the digit resolution. This is a proved dichotomy on these observer laws; determining which alternative the zero seed realizes remains open. Uniformity of the I marginal follows from the [real drift theorem](DIAGONAL_DRIFT.md). In particular a finite upper bound on the unquantized mutual information on every limiting law would already force its exact vanishing on every such law.

## Dynamics and proof of the Haar branch

The second marginal is Haar and ‖i_(k+1)−i_k‖→0 by the absolute drift expansion. Also y_(k+1)={16y_k+i_k} exactly. Uniform continuity of a circle test and the two endpoints of a shell therefore give invariance under S(y,i)=(16y+i,i). The map (y,i)↦(x,i)=(15y+i,i) transports this to (x,i)↦(16x,i). In particular ν is invariant under multiplication by 16.

Suppose ν is Haar. Condition the transported law on i. Its conditional x laws are invariant under multiplication by 16 almost everywhere and their average is Haar. Because Haar is ergodic for this map, it is an extreme invariant probability, so these laws equal Haar almost everywhere. For a direct verification of this step, Birkhoff averages of a countable dense set of continuous tests equal their Haar mean on a full Haar set. Almost every conditional measure gives this same set mass one, and invariance and dominated convergence identify all its test integrals. The transported joint law is therefore Haar squared.

The transport is a Lipschitz, fifteen-to-one torus endomorphism. It sends two-dimensional null sets to null sets, hence μ is absolutely continuous since its pushforward is Haar squared. Equivalently check this first on compact null sets and use regularity. Conditional y laws given i are now absolutely continuous and invariant under y↦16y+i almost everywhere. Iterating the Fourier invariance identity and applying Riemann–Lebesgue shows that each nonconstant coefficient vanishes. These conditional laws are Haar as well. This proves μ is the product. Conversely independent Y,I make X uniform since I is Haar.

## The rate and the repeated Fourier witness

Set s=16^L. Compute A=(15Q_L(Y)+Q_L(I)) mod s from the two readings. If their marginals were sampled independently, A would be exactly uniform since Q_L(I) is. Under μ the data processing inequality for relative entropy yields

    I(Q_L(Y);Q_L(I)) ≥ log s − H(A)
                    ≥ L log 16 − H(Q_L(X)) − log 16.

For the second inequality Q_L(X)=A+J mod s, where J=⌊15{sY}+{sI}⌋ ranges from zero to fifteen. Giving both Q_L(X) and this carry recovers A. For the invariant ν the digits defined by the half-open intervals are stationary; H(Q_L(X))/L tends to their entropy rate by subadditivity. This also covers measures with endpoint atoms using the canonical half-open convention. If ν differs from Haar then for some finite m its m-digit distribution differs from uniform. Subadditivity gives h(ν)≤H(Q_m(X))/m<log16. Dividing the finite inequality by L gives the result, and monotonicity of mutual information under quantization proves the infinite-resolution assertion.

A persistent Fourier mode gives an explicit rate. If |ν̂(h)|≥a>0 for a nonzero integer h, take m with 16^m>4π|h|/a. Replacing x by its left cell endpoint costs at most 2π|h|/16^m<a/2, and the uniform finite-grid Fourier sum is zero. Thus the m-digit law is at total variation distance at least a/4 from uniform. Pinsker gives log16−h(ν)≥a²/(8m). Invariance gives ν̂(16^j h)=ν̂(h) for every j≥0. On the rational pair these coefficients are correlations of the observables exp(2πi·15·16^j hY) and exp(2πi·16^j hI), whose second factor has mean zero. This proves both persistence of the ladder and a rate of shared information. The proof does not count repeated modes as independent bits.

## A control with uniform individual readings and maximal slope

Keep the same forcing and shift the homogeneous seed by −π/16, along with the approximant by the same constant. Then y'_k={−e_k} and i_k is unchanged. Since e_k is uniformly distributed and i_k−15e_k→0 on the circle, the limiting law is Y uniform, I={−15Y}. Both individual readings look uniform. For s=16^L≥16, each Y cell gives exactly fifteen equally likely I cells: if sY=j+u with 0≤u<1, then Q_L(I)=−15j−⌈15u⌉ mod s almost everywhere. Consequently their mutual information is L log16−log15. The projected law X is a point mass and the bound has the correct slope log16. The control uses a changed seed; its translated y'_k need not be rational. The two readouts in the theorem are rational at the original seed.

These conclusions concern refinement of the limiting observer law. Estimating mutual information at ever finer resolution on one fixed finite sample can spuriously produce large values through sparse counts. On limits with atoms, use the half-open quantizations of the limiting law as defined; a continuous partition or a boundary-null translate is needed to infer cell counts by weak convergence alone.
