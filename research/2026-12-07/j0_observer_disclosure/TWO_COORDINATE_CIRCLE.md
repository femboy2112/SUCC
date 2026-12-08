# An interior trial turns the BBP zero relation into a circle test

The radial signal F returns to one at both ends of the original path. What additional object should the observer retain? In the [calibrated quadratic trial family](NULL_BBP_LANES.md), the missing second coordinate can be read directly from the radial signal and its rate of change.

Use a>1/4, q=1−t+at², F=[1+(a−1)t²]/q, and take 0≤t≤1. Record the companion

    G=q F′.

It is a clock-dependent measurement. On an interior trial q=t(1−t)/(F−1), so this protocol uses t, F and its local derivative. It does not require an angle, π, a fitted radius, or advance knowledge of the candidate parameter. The calibration of the clock matters. G takes opposite signs on the outgoing and returning branches of the same radial excursion.

**Exact defect theorem.** At every parameter value and every clock,

    F²+G²−2 = 2(1−2a)(F−1)².

To derive it, solve the quadratic relation of F and t in its original data,

    [1+a(F−1)]t²−Ft+(F−1)=0.

Differentiating gives qF′=F−2[1+a(F−1)]t. Its square is the quadratic discriminant F²−4[1+a(F−1)]·(F−1). Rearrangement yields the identity. Both endpoints give F=1 and G=±1 for every candidate. The measured square radius is two and its first derivative vanishes at both ends, even for candidates whose interior path is an ellipse. The defect becomes visible at the second order. In particular the second derivative of F²+G² at zero equals 4(1−2a), exactly the missing source coefficient at address 3. The zero first derivative and the signed second response are observable at the radial origin, distinct from the neutral Cayley endpoint at t=1.

For every interior t, F>1. **One measured equality F²+G²=2 at any such trial forces a=1/2**, and hence that equality at every clock. More generally, the ratio 2(F²+G²−2)/(F−1)² recovers the signed coefficient at the missing third address. At t=1/2 the authentic measured pair is (7/5,1/5); its squared length is 50/25. At the same trial a=1 gives (4/3,0) and squared length 16/9, though the two endpoints and their zero first radial-energy derivatives are identical. For a full-rank four-pole rival, a=3/4 gives (15/11,1/11) and squared length 226/121. A single reading F also identifies a after the two radial coefficients are known; using G supplies an intrinsic circle-fit test with its own hostile control.

At the selected a=1/2, G=(t²−4t+2)/(t²−2t+2). Direct substitution recovers the earlier oriented Cayley path:

    (F−iG)/(1+i) = [1+i(t−1)]/[1−i(t−1)].

The input t=1 is neutral. The two real coordinates now construct the circle inside the source computation. Its normalized path runs from −i to 1; reversing the signed coordinate changes orientation. With the source's terminal zero and scale H(0)=4 as detailed in the [forcing derivation](NULL_BBP_LANES.md), the angular contribution yields the genuine BBP period. The quadratic identity holds before this integration. [Earlier forward construction from the lanes](../../2026-12-06/interferentia_complementary_conductor/GEOMETRY.md)

## Reading only the largest excursion

One can discard clock labels after acquiring the radial path and still distinguish the candidate by its maximum. The numerator of F′ times q² is 1−2t+(1−a)t². Its unique zero in (0,1) is t*=1/(1+√a), giving

    max F = 1 + 1/(1+2√a).

Thus the squared radial maximum equals two exactly for the authentic candidate. At a=1/2 it is attained only at the irrational clock 2−√2. Every rational trial individually gives F²<2, yet the entire rational dense trial bank has supremum two. An exact certificate in this particular model is 2q²−(1−t²/2)²=(t²−4t+2)²/4. The other side of the inference matters: a bounded list of approximate radial readings without model restrictions does not prove its supremum. The fixed point 2−√2 already occurs in the [previous reflection analysis](../../2026-12-06/interferentia_reflected_half_density/REFLECTION.md); the criterion here selects its radial profile among the trial families.

## What freely remapping the axes conceals

Every candidate satisfies the conic equation

    G²+(4a−1)[F−(4a−2)/(4a−1)]² = 4a/(4a−1).

If the observer can translate and stretch the F-axis separately for each trial, *all* candidates can be drawn as circles. Keeping the same measured pair (F,G), origin and unit across candidates turns the fit into a discriminator. Requiring constant squared radius then selects a=1/2. Even outside the quadratic model an arbitrary circle-valued rival could be spliced in between finitely sampled clocks. Source grammar, timing and normalization are evidence in this deduction.

[Fraction-exact held-out parameters, endpoint tangency, circle identity and frame mutation](circle_defect.py) · [Sensitivity in the original lane coordinates](NATIVE_SENSITIVITY.md)
