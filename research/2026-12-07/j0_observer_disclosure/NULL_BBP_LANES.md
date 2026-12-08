# The missing third lane selects a quarter-turn in a family of zero periods

The classical BBP zero relation retains a radial path. Its two endpoint readings coincide. Keeping two low-order coefficients of that path still permits a continuum of angular displacements. In the quadratic model below **one additional zero in the reconstructed source is equivalent to the quarter-turn and to the genuine BBP period**. The model includes an explicit choice of angular readout, a terminal zero, and a scale. Each premise can be checked before measuring the period.

## Which zero is being observed?

Write D=16−t⁸, Z=8−8t−4t²−8t³−2t⁴−2t⁵+t⁶, and K=Z/D. On 0≤t≤1,

    K = ½ (log F)′,     F(t)=(2−t²)/(t²−2t+2),     F(0)=F(1)=1.

Thus ∫K=0, while the first three Taylor coefficients of K are 1/2, −1/2, −1/4. The first and second degrees here correspond to original monomial addresses j=2 and j=3, respectively. The null identity and the standard radial/angular primitive of π are inherited. The inverse problem here withholds the original four π weights. [Classical null and rational-period quotient](../../2026-12-06/interferentia_path_first/PATHS.md) · [Original quadratic atoms and primitive](../../2026-10-26/FOUR_POLE_ATOMIC_SUBSTRATE.md) · [Barsky, Muñoz and Pérez-Marco, Acta Arithmetica 198](https://doi.org/10.4064/aa200619-28-9)

Declare the following candidate radial traces, with real coefficients. Let q(t)=c+bt+at² be a positive quadratic of negative discriminant, and use

    F(t)=1+t(1−t)/q(t),     K(t)=F′(t)/(2F(t)).

The numerator and denominator of F have degree at most two. Conversely every nonconstant ratio of such polynomials with equal unit values at 0 and 1 has this expression wherever F−1 is positive in the open interval and its reduced denominator is quadratic with a conjugate pole pair. The rational subclass supplies arithmetic examples. Retaining two positive endpoints alone does not prescribe this candidate space or its clock coordinate.

The first two reported coefficients K(0)=1/2 and [t]K=−1/2 force F=1+t+0t²+O(t³), by F′=2KF. Dividing t(1−t) by F−1 then sets c=1 and b=−1. The whole remaining family is

    q_a(t)=1−t+at²,     N_a(t)=1+(a−1)t²,
    F_a=N_a/q_a,         a>1/4.

Both factors are positive on the whole interval and F_a(0)=F_a(1)=1. The third coefficient of K_a is (1−3a)/2, since F_a=1+t−at³+O(t⁴). Its observed value −1/4 determines a=1/2. Merely retaining the first two coefficients leaves *every* parameter in the displayed interval feasible.

## Recover the circle and the forcing from that one parameter

Let z be the upper-half-plane zero of q_a. The normalized Cayley map C(t)=[(t−z)/(t−conjugate(z))]/[(−z)/(−conjugate(z))] has C(0)=1. Its lifted angle starts at zero and increases with derivative 2ω_a(t), where

    u=√(4a−1),        ω_a(t)=u/(2q_a(t)).

This follows by logarithmic differentiation of the rational map. Selecting the upper pole and the direction 0→1 fixes the orientation. The conjugate choice reverses it. In the generic quadratic case q=c+bt+at² the half-angle swept from 0 to 1 has sine and cosine proportional to √(4ac−b²) and 2c+b, respectively. Indeed the upper pole has coordinates (−b/(2a), √(4ac−b²)/(2a)); take the cross and dot products of its two vectors to the endpoints. In the present family 2c+b=1. Hence the full turn along the Cayley image is θ_a=2 arctan u, with 0<θ_a<π.

Make the readout a real linear combination of ω_a and the measured radial differential K_a. Impose a terminal null H(1)=0 and calibrate H(0)=4 to fix the scale. These two readings have a unique solution because K_a(0)=1/2, K_a(1)=−1/(2a), and ω_a is positive at both endpoints. Combining the fractions gives

    H_a = (4/u)ω_a+4K_a = 2/q_a+4K_a
        = 4(1−t)/(N_a q_a).

The first three Taylor coefficients of H_a are 4, 0, 4(1−2a). Consequently the following conditions are equivalent within this model:

1. The source coefficient at monomial address j=3 vanishes.
2. The radial coefficient at the same address is −1/4.
3. The circle makes exactly a quarter-turn, with C(1)=i.
4. The completed H_a period equals π.
5. The entire rational forcing kernel equals 16(4−2t³−t⁴−t⁵)/(16−t⁸).

For the period equivalence, closed radial transport drops out on the constant test. Integration gives ∫H_a=4 arctan(u)/u, which decreases strictly from 4 to 0 as u ranges from zero to infinity. Strict decrease follows also from arctan(u)/u=∫₀¹ (1+u²v²)⁻¹dv. At u=1 the quarter-circle gives π. For the last equivalence substitute a=1/2 and factor 16−t⁸, or multiply the two rational functions out. Expanding by geometric blocks then gives the original clock injections ∫₀¹t⁸ᵏ(4−2t³−t⁴−t⁵)dt and the original four lane weights. Neither π nor its digits enter the recovery of a. Before a is fixed, these are monomial addresses of the competing kernels; an eight-term radix return for all competitors has not been assumed.

At the selected point, the angular summand 2/q begins (2,2,1) and the radial summand 4K begins (2,−2,−1). The absent lanes 2 and 3 in the original BBP numerator record exact cancellations at their respective positions. Lane 2 cancels for every a in the comparison family. In fact coefficient [t²]H_a equals 8a cos θ_a. This scalar null crosses through zero precisely at a right angle. Choosing a rational a slightly to either side preserves the exact zero radial period, the two low-order radial taps, H(0)=4, H(1)=0, and four distinct poles; the turn and the completed period change. The circumference requires calibrating scale and counting the chosen turn. Reflection preserves its unsigned size.

## The same discriminator appears in the pole clocks

The two denominator factors q_a and N_a have distinct poles for a≠1. Indeed N_a−q_a=t(1−t), and neither 0 nor 1 is a zero of either factor. All four survive the numerator. The conjugate roots of q_a have a common radius r_q=1/√a by their product. The opposite roots of N_a have radius r_N=1/√|1−a|. In the component 1/4<a<1 containing the true source this gives the exact equality

    [t²]H_a = 4(r_N⁻²−r_q⁻²) = 8a cos θ_a.

For all admissible a≠1, a single common radius for the four poles is possible exactly at a=1/2. A scalar return Mᵐ=λI of the minimal autonomous coefficient generator forces equal radii because its four eigenvalues are the reciprocals of those poles. At a=1/2 the poles are ±√2 and 1±i, and their reciprocal eighth powers all equal 1/16. Their ratios include a primitive eighth root of unity. Distinct simple modes therefore give the exact minimal return m=8 and scalar λ=1/16. At a=1 the numerator factor N_a becomes constant, giving only two poles and a different rank. Within this quadratic-null reconstruction family, any finite scalar return *at rank four*, even with the length and scale withheld, forces the original BBP kernel and its period. The authenticated order-eight decomposition at the selected point is inherited from the quadratic-atom note above.

## Three rational trials when only the radial trace is readable

Alternatively allow queries of F(t) at interior rational parameters, with the equal endpoint records free. Compute q(t)=t(1−t)/(F(t)−1) from each report. Three distinct inputs recover q by interpolation. For the genuine trace, the inputs 1/4,1/2,3/4 yield F=31/25, 7/5, 23/17. They recover q=1−t+t²/2 without a derivative, π digits, or numerical angle fitting. This is a specified radial readout. Observing only the completed integral supplies no such interior queries.

**Two exact trials cannot force even the quarter-turn in the broad quadratic class.** On the authentic transcript let x,y be the queried positions, repeating a position if necessary. Replace q by q_ε=q+ε(t−x)(t−y) with a sufficiently small rational ε. The readings at x,y and the two endpoints are unchanged. This applies to deterministic adaptive rules because they see the same answers. Strict positivity, negative discriminant and 2c+b>0 persist. In this neighbourhood the quarter-turn condition is

    4ac−b²=(2c+b)²,    equivalently   2ac−2c²−2bc−b²=0.

This nondegenerate homogeneous conic contains no projective line. Its symmetric matrix in coordinates (a,b,c) has determinant 1. The perturbation and q are linearly independent because one has real roots and the other does not. Thus at most two points of their line are solutions. Arbitrarily small rational ε break the angle. Once the low-order radial taps have separately been supplied, one additional interior F reading already determines the remaining a. These costs name the available instruments in each experiment.

**Finite precision.** Within the unrestricted real model all fixed finite trial lists admit different-angle rivals arbitrarily close in their reports. A denominator restriction on q changes that conclusion. At the three quarter-grid inputs a uniform discrepancy δ in the three recovered q-readings bounds the differences of a,b,c by 32δ, 32δ and 7δ respectively. These are the absolute coefficient sums of their Lagrange interpolation formulas. If the competitor coefficients have a common positive integer denominator at most H, any coefficient differing from the authentic (1/2,−1,1) differs by at least 1/(2H). Thus δ<1/(64H) forces exact recovery. Around the authentic F-readings an absolute error ε≤3/32 gives δ≤(32/3)ε, since F−1≥3/16 on the three selected points and q≤1 there. These are differences between compatible candidate traces; for intervals of radius ε use their full diameter when comparing two candidates. For a matching lower order, take even H and q+1/H. It has denominator at most H, changes the turn, and changes every F-reading on [0,1] by at most 1/H since q≥1/2. Resolving this authentic rational certificate under the declared height bound therefore costs log₂ H+O(1) bits of absolute precision.

**Scope.** Fixing the *entire* original eight-lane denominator, rational coefficients and an exact zero total already imposes the stronger one-dimensional null-space conclusion of PF-02. Under those premises one nonzero scale reading fixes the null relation. The three-trial lower bound concerns observers whose quadratic pole locations remain free. The pole reconstruction, the forced right angle and the coefficient cancellations concern the construction of π. A quantitative saving on its genuine radix-orbit Fourier means remains open. [Exact polynomial, query, height and wrong-phase probes](null_bbp_lanes.py)
