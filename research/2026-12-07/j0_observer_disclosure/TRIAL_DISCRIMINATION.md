# Which trial maps are forced by a null response?

The [paired BBP scalar construction](../scalar_twins/PAIRED_NORMAL_STREAMS.md) writes a fixed baseline as α=X+Z and observes phases on T=ℝ/ℤ. Put s={16ⁿα}, r={16ⁿZ}. Reading X at n and the correction at n+ℓ gives Yℓ=s+(16^ℓ−1)r modulo one. The formula holds on every tape, at finite clock n. The normality and limiting-law statements below use one of the successful common tapes in that construction.

## One edit identifies the cancellation direction at fixed output precision

The observer tests integer pairs (u,v), |u|,|v|≤H, on the declared ports Y₁ and Y₂. The response is S=uY₁+vY₂. A passive zero on an unedited source whose baseline is zero accepts every pair. A controlled change of r at fixed s changes S by 15(u+17v) times the change of r. The cancellation direction therefore has primitive generators ±(17,−1). Orientation and scale need calibration. Selecting the generator with positive first coefficient yields 17Y₁−Y₂=16s, exactly the genuine next phase.

This direction can be learned with a bounded bank of physical clock readings of **one** permitted BBP row edit. On an annulus 16ᴶ≤k<16ᴶ⁺¹ choose an eligible even k. The signed displacement when its bit is switched from zero to one has positive correction numerator

    p(k)=960k²+1208k+376=8(120k²+151k+47).

The term in parentheses is odd. The positive correction changes by p(k)16^(−k−10J), the twin by its negative. All other gates, future choices and the baseline remain the same. At m ticks before expiry, n=k+10J−m, the correction response δₘ on the circle is p(k)/16ᵐ and has exact additive order qₘ=2^(4m−3). Use m=1,…,K with K≤10J, keeping the observations after the gate has been set. These are paired control/intervention comparisons. The control state itself need not be known. [Original row program](../scalar_twins/SPARSE_NORMALIZATION.md)

**Sharp terminal-window theorem.** For integer H≥8, every candidate with u+17v≠0 produces a response of circular size at least 1/16 on at least one of the K ticks if and only if

    2^(4K−3) > 18H.

The true relations give zero on every tick. An instrument measuring the signed aggregate response with worst-case circular error strictly less than 1/32 can classify at the threshold 1/32. This accuracy applies to the difference after forming the trial. If each of the four separate phase readings is noisy by at most ε, the elementary bound 2(|u|+|v|)ε applies instead. A fixed output precision for a direct arithmetic contrast is a different instrument from fixed precision on the input ports.

For the proof set w=u+17v. Then |w|≤18H. For w≠0, increasing the scale m until 4m−3 first exceeds the exponent of two in w leaves a reduced response with denominator 2, 4, 8 or 16. Its circular distance to zero is at least 1/16. The displayed condition guarantees this m≤K. Conversely, the integers u+17v fill the full interval [−18H,18H] when H≥8. Intervals centered at 17v have width 2H and consecutive centers differ by 17, so the integer ranges have no gaps. If q_K≤18H, choose a bounded pair with w=q_K. Its response vanishes on every measured clock because each qₘ divides q_K. Upon admitting the genuine primitive vector to the hypothesis class (H≥17), the only surviving nonzero primitive line is uniquely identified. For H=17, three ticks cover the whole 35-by-35 trial bank. On the specific even gate k=65546 the two-tick bank admits 36 false maps. A single finite bank permits false parameters of sufficiently large height. The threshold prices this consecutive terminal window; other schedules or sources of information have a different cost.

## The exact ambiguity after any collection of lagged readings

Consider the full phase space (s,r)∈T² when asking what follows from the readings alone. Additional model knowledge such as an externally supplied α can shrink the fiber. Let L contain at least two distinct nonnegative lags. Set a=min L, g=gcd{ℓ−a : ℓ∈L}, d=16ᵃ−1 and D=16ᵃ(16ᵍ−1). The greatest common divisor of the integer differences (16^ℓ−1)−d is D, by the Euclidean identity for powers minus one. All changes of state preserving every Yℓ are exactly

    (Δs,Δr)=(−d·j/D, j/D) mod 1,      0≤j<D.

Indeed all difference readings agree exactly when DΔr=0. The first reading then fixes Δs. Consequently all possible authentic phases form a translate of the cyclic subgroup of order

    N = D/gcd(D,d) = 16ᵃ (16ᵍ−1)/(16^gcd(a,g)−1).

For a=0 use gcd(0,g)=g, so N=1. The quotient coordinate Ns is observable by integer weights. Bézout combinations of the reading differences yield Dr, so use N Yₐ−(Nd/D)(Dr)=Ns. Conversely any observable independent of r must be constant on these N aliases. No future deterministic time record of the same labeled ports splits states with identical exact present readings, since Yℓ at later clocks is just radix multiplication of its present value. However, the target phase itself can lose its ambiguity. At h clocks later precisely N/gcd(N,16ʰ) phase aliases survive. All vanish exactly when g divides a and h≥a. L={1,2} gives N=16, whereas L={1,3} gives N=272 and retains 17 aliases forever after one tick. Adding lag 2 removes this persistent odd factor. A single positive lag alone leaves a full circle of possible s, since its coefficient on r is nonzero. These are measurement-space results on the stated torus. The family of sparse BBP correction programs has restricted support and need not realize every kernel point.

There is also an exact distinction between finite bins and full readings for {1,2}. If only the first M hexadecimal digits of both Y₁ and Y₂ are read, the closure of the compatible set of next genuine phases is a closed circular arc of length min(1,18·16^(−M)); for length 1 it is the whole circle. The two-dimensional map to (Y₁,Y₂) is onto (its integer determinant is 240). Thus every pair in the reported bin rectangle is admissible, and its affine image under (17,−1) has exactly the stated length. One digit at each port leaves the entire next-phase circle possible; two digits reduce the arc to 9/128 of a turn. With half-open bins an extreme of the smaller arc can be missing, which is why the statement uses closures. Subsequent consecutive readings of the same ports append digits. Finite data can also be approximated by a finite periodic rival: for any finite horizon and positive phase tolerance, approximate (s,r) by points with the same arbitrarily large odd common denominator, finer than the tolerance divided by the largest propagated coefficient. Multiplication by 16 permutes that grid. The approximation claim concerns positive tolerances; an exact symbolic model hypothesis can contain stronger data.

## What the observer actually sees on the null fiber

In every limiting prefix law of a successful common program, s has an invariant law μ and r is Haar independent of s. For the pair measured at lags 1,2 let t=s+15r. Conditional on s, t is uniform, so t is independent of s. The complete limiting observation law can therefore be generated as

    z ∼ μ,   t ∼ uniform T independently,   report (t,17t−z).

Here z=16s has law μ by invariance. Conditional on z, the pair occupies an entire circle of slope 17 with uniform parameter t. In particular at the zero baseline the synchronized source is identically zero, both delayed readouts are normal and their pair fills exactly the embedded circle {(t,17t):t∈T}. The finite intervention identifies the integer slope. The uniformity is paid for by the nonconstant BBP row program; an idle zero source with zero correction stays at one point. The zero readout coexists with either outcome depending on these retained dynamics.

A single delayed port also yields a calibrated geometric measurement of π. Its normality, together with the rational observable f(t)=4/(1+t²) on the representatives 0≤t<1, gives

    lim (1/N) Σ_{n<N} f(Y₁(n)) = ∫₀¹ 4/(1+t²) dt = π.

The average follows from equidistribution since f has just a seam discontinuity on the circle. The integral is four times the arctangent change along a quarter-turn. The formula uses the chart, the unit interval and a proven sampling law. This geometric π reading works even with a zero baseline, whereas 17Y₁−Y₂ reads the actual arithmetic baseline and vanishes identically in that example. On a genuine π baseline, its unknown digit law remains in this synchronized coordinate. [Exact controls](trial_discrimination.py) · [Receipt](trial_discrimination_receipt.json)
