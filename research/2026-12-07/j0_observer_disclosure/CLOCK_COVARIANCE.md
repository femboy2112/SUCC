# Why a continuous trial map acquires integer weights

The trial-and-error experiment can begin with an unknown continuous function. Assume that its output is a phase and that measuring after a radix update agrees with updating the measurement. These are hypotheses about the declared instrument. They imply a discrete set of possible weights.

## On the full observation torus

Use the circular distance in turns and the maximum of the coordinate distances on T². For continuous F:T²→T, suppose the clock discrepancy satisfies

    supᵧ ||F(16y)−16F(y)|| ≤ ε < 1/2.

There are integers u,v and a phase c with 15c=0 such that

    supᵧ ||F(y)−(u y₁+v y₂+c)|| ≤ ε/15.

When F(0)=0 one has c=0. In particular exact clock covariance forces integer weights even if the observer initially allows all nonlinear continuous functions. The 15 possible offsets without origin calibration are genuine exact alternatives.

**Proof.** Lift the map from ℝ² to ℝ along the covering ℝ→T. Integer translates along each coordinate change this real lift by constant integers u,v, by continuity. Write the lift as u y₁+v y₂+p(y) with p bounded and periodic. The continuous real function p(16y)−16p(y) is within ε of some integer everywhere. The integer is a single k by connectedness and ε<1/2. Put c=−k/15. Then P=p−c satisfies |P(16y)−16P(y)|≤ε. Iterate backward in the equation for the value at y: boundedness of P gives |P(y)|≤Σⱼ≥₁16⁻ʲε=ε/15. For F(0)=0 take the lift zero there; then k=0. The constant 1/15 is attained among unanchored maps by a sufficiently small constant readout. [Covering-space lifting criterion, Hatcher §1.3](https://math.uchicago.edu/~farb/algtop2023/Hatcher.pdf)

If F is known to be L-Lipschitz, |u|,|v|≤L by the variation along each coordinate circle. A known η-net of the full torus on which the measured clock discrepancy is bounded by ε₀ certifies ε≤ε₀+32Lη by two Lipschitz estimates. Rational probe states on a full torus model can realize any rational desired port pair y. Take r=(y₂−y₁)/240, s=y₁−15r using any rational representatives. Availability of those interventions on a physical source is a separate observation hypothesis.

Combine this bound with the [even BBP gate experiment](TRIAL_DISCRIMINATION.md). Suppose the induced ε is below 1/2, H≥max(17,ceil L), and choose its terminal window with 2^(4K−3)>18H. Each control/edit difference of F lies within 2ε/15 of the exact difference for its winding (u,v); c cancels. If the error of a direct contrast is at most δ and 2ε/15+δ<1/32, the threshold 1/32 distinguishes precisely whether u+17v=0. If the experiment establishes this null and the calibrated winding is nonzero primitive, the only surviving slopes are ±(17,−1). One chosen orientation selects the genuine next phase, uniformly up to ε/15 after calibrating the origin. Without the primitive, scale or orientation data, the zero readout, multiples and sign reversal can all survive. Without continuity, for example, the function equal to y₁ for rational y₁ and zero otherwise commutes with multiplication by 16 and violates the affine conclusion. Without a Lipschitz bound a finite calibration grid can miss a continuous bump supported away from all sampled locations and their one-step images.

## On the actual support, without assuming that π is dense

Let μ be any prefix limit of the genuine phases on a successful tape of the [paired construction](../scalar_twins/PAIRED_NORMAL_STREAMS.md), and E=supp μ. In the observable coordinates t=Y₁ and z=17Y₁−Y₂, the limiting measure is Haar×μ. Thus the support of these actual measurements is T×E. Both coordinates advance by multiplication by 16. E is forward invariant.

**Fiber theorem.** Any continuous F:T×E→T satisfying F(16t,16z)=16F(t,z) on this support has exactly the form

    F(t,z)=d(z)t+b(z).

The function d:E→ℤ is locally constant and d(16z)=d(z). The function b:E→T is continuous and b(16z)=16b(z). Conversely every such choice meets the clock law. Thus the observable circle direction forces an integer winding even when the genuine phase has a restricted or disconnected support. If F extends continuously to the ambient torus, d is constant, since all these coordinate circles are homotopic there. A topologically transitive base also forces d constant by continuity and invariance.

For the proof set b(z)=F(0,z), then lift each based circle map t↦F(t,z)−b(z) to H_z:ℝ→ℝ with H_z(0)=0. Let d(z)=H_z(1). Uniform closeness of nearby circle maps gives a homotopy by shortest arcs, so d is locally constant. The lifted genuine clock relation holds with equality since both sides at t=0 vanish. It gives H_{16z}(16t)=16H_z(t) and hence d(16z)=d(z). The periodic remainders H_z(t)−d(z)t are uniformly bounded: the based maps are equicontinuous by compactness, and a fixed subdivision of [0,1] into intervals of image diameter <1/4 bounds the variation of a lift between each interval's initial point and every point in it. Degree is bounded by the same finite subdivision. Iterate the exact lifted relation n times and divide the periodic remainder at 16ⁿt by 16ⁿ to obtain H_z(t)=d(z)t.

There is also finite-error control. If ||F(16t,16z)−16F(t,z)||≤ε<1/4 on T×E, the based maps satisfy the doubled bound 2ε<1/2. On each circle, H_{16z}(16t)−16H_z(t) starts at zero and lies within 2ε of an integer, hence its absolute value is at most 2ε throughout the real line. Boundedness forces the same degree invariance. Iterating gives ||F(t,z)−b(z)−d(z)t||≤2ε/15. The remaining function b has clock discrepancy at most ε. This second statement only spends coverage of the actual support. A single zero-baseline run can have E={0}. On two disjoint invariant base components the allowed integer windings can differ, as the probe exhibits. In particular no uniform distribution claim for the unknown source μ follows from a circle in every fiber. [Exact controls and mutations](clock_covariance.py) · [Receipt](clock_covariance_receipt.json)
