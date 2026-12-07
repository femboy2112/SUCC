# A zero difference between two rational trials selects the BBP period

Work in the [quadratic model recovered from two radial coefficients](NULL_BBP_LANES.md). The observer can query its radial amplitude Fₐ(t) on the normalized four-lane clock 0<t<1. The source parameter a>1/4 is unknown. The angular/radial readout and its two endpoint calibrations are as specified there. The following protocol uses no measured angles, derivatives or π digits.

**One comparison.** Run the source at t=1/2 and t=2/3. Then

    Fₐ(2/3)−Fₐ(1/2) = (1−2a)/[(a+2)(4a+3)].

Its vanishing is equivalent to a=1/2, to the vanishing BBP coefficient at address 3, to a quarter-turn of the recovered angular path and to the authentic kernel. The sign on either side also agrees with the sign of the period difference from π, since the period decreases with a. At the authentic value both readings are 7/5. Their [signed companion readings](TWO_COORDINATE_CIRCLE.md) are +1/5 and −1/5. The instrument can report just one equality bit for this particular selection question. Both endpoints t=0,1 already agree for every candidate and supply no such discrimination.

![Two BBP trials agree at a radial value of 7/5. Their signed companions place them on opposite sides of the arc.](two-trial-circle.svg)

On 1/3≤a≤1 with rational denominator at most H, every different a has |1−2a|≥1/H. Its contrast therefore has magnitude at least 1/(21H). A total contrast error strictly below 1/(42H) suffices for classification using threshold 1/(42H). Conversely a=1/2+1/H for even H gives an alternative of the allowed height with contrast O(1/H). Absolute precision of order 1/H is necessary for this two-trial comparison in that rational bank. For unrestricted real a, every fixed positive measurement tolerance permits alternatives.

**Why these clocks?** Introduce positive odds x=t/(1−t) and use the same letter Fₐ(x) in this coordinate. Then

    Fₐ(x) = 1 + x/(1+x+a x²),
    Fₐ(y)−Fₐ(x) = (y−x)(1−axy)/[(1+x+a x²)(1+y+a y²)].

The two inverse branches of a radial observation are x and 1/(ax). The genuine a=1/2 gives the earlier [BBP reflection](../../2026-12-06/interferentia_reflected_half_density/REFLECTION.md) in the form x↔2/x. Deciding which reflection survives without assuming the genuine numerator is the inverse problem solved here. For x=1 and y=2 the coordinate values are exactly 1/2 and 2/3. Knowledge of those *absolute* trial locations is evidence. With only the fact that the odds doubled, any a permits an equal pair by choosing x=1/√(2a).

**Learning arbitrary rational candidates.** Suppose the original model allows a known ordered bank of M positive rational parameters greater than 1/4. For a pivot c choose distinct x,y in positive rational odds with x<y and xy=1/c (take x sufficiently small and set y=1/(cx)). The sign of the measured contrast is the sign of c−a. Thus rational queries implement comparison search for the parameter. In the exact sign-only comparison model the optimal worst-case cost, allowing a known singleton to be reported without another query, is ceil(log₂(M+1))−1 trials of this paired kind. With zero comparisons at most one candidate is identified. A further nontrivial comparison can finish one exact pivot and leave two ordered branches; capacity follows the recurrence C_d=2C_(d−1)+1 and a balanced choice attains it. One observed finite-precision tie on an unbounded class has a different interpretation.

## The same recurrence can run for every candidate

Let b>1 be a rational clock multiplier and set xₙ=bⁿx₀ for unknown positive x₀. Strip the radial reading to Tₙ=1/(Fₐ(xₙ)−1)−1. Then

    Tₙ=uₙ+vₙ,      uₙ=a xₙ,      vₙ=1/xₙ,
    Tₙ₊₂=(b+b⁻¹)Tₙ₊₁−Tₙ,       uₙvₙ=a.

The recurrence coefficients and its two propagation rates b and 1/b are identical across every candidate. Magnitude information from two consecutive readings yields the invariant

    a = [(Tₙ₊₁−b⁻¹Tₙ)(bTₙ−Tₙ₊₁)]/(b−b⁻¹)².

This formula tolerates an unknown choice of the starting clock. Indeed the two factors divided by b−b⁻¹ are uₙ,vₙ, respectively. One reading T>0 leaves all a with 1/4<a≤T²/4 feasible by the quadratic equation for x, whenever that interval is nonempty. A reversal exchanges u and v, leaving their product unchanged. If two consecutive readings coincide, a=bT²/(b+1)². Thus even with an unmarked starting clock, equality **plus its common measured value** distinguishes the candidate: with b=2 and F=7/5 this again yields a=1/2. These odds-clock operations occur along the rational path. The base-16 digit clock multiplying the completed arithmetic phase is a distinct operation.

**Scope.** Knowing the permitted dynamics, the signal being compared and its calibrated clock is what makes a relational zero informative. If another quadratic parameter or a general four-lane perturbation is admitted outside this model, a matching pair alone does not establish the source or its period. Independently measuring the genuine digit distribution is a further problem. [Clock-independent invariant, trial bank and false-null controls](two_trial_null.py)

## What even infinitely many sign comparisons cannot determine

Broaden the model to all positive quadratics q(t)=c+bt+at² of negative discriminant, with F(t)=1+t(1−t)/q(t). Retain the same odds clock but withhold the two local Taylor calibrations. Then

    1/(F(x)−1) = c/x+B+D x,       B=2c+b,     D=a+b+c.

Here c,D>0 and 4cD−B²>0. Comparing F(x) and F(y) at x<y reveals exactly the sign of c−Dxy. Consequently the *entire* exact ordering over all positive rational clock pairs fixes only c/D. If two ratios differ, density supplies a rational product between them; if they agree, every ordering and coincidence agrees. Even an unlimited adaptive sign-query experiment leaves the additive level B and an amplitude scale unresolved.

For example set c=1 and D=1/2 while varying 0<B<√2. Every one of these sources passes every sign comparison of the genuine BBP radial trace, including the 1/2-versus-2/3 test. Yet the half-angle of the reconstructed phase has cosine B/(2√(cD)), by the two pole-to-endpoint vectors in the [angle proof](NULL_BBP_LANES.md). Hence the admissible turns range over (0,π). Rational parameters already give a dense set of different turns. The broader grammar makes the evidence debt explicit.

One ratio of *amplitudes* can now resolve the angle even if a common gain on F−1 is unknown. After the tie at odds 1 and 2 gives D=c/2, compare the radial excesses at odds 1 and 3 (lane clocks 1/2 and 3/4). Their ratio is

    (F(1)−1)/(F(3)−1) = (B+11c/6)/(B+3c/2)

with F in this display evaluated in the odds coordinate. The authentic ratio equals 17/15. Cross multiplication gives B=c, forcing the quarter-turn independently of c. An absolute excess reading, such as F(1)−1=2/5, also fixes c=1 and recovers the actual radial trace. In this broader model three interior clock positions therefore suffice, and the proof shows exactly which one of their comparisons needs amplitude information. A sign-only observer and an amplitude observer can agree on every ordinal comparison while only the latter identifies the angle.
