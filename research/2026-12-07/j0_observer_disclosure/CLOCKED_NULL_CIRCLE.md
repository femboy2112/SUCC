# A complete turn from one deterministic run of the edited BBP register

There is an explicit experiment on the allowed BBP row gains that measures an entire circle in the limit. It uses three readings of a retained correction register. It needs neither a sample of random masks nor an assumption about the digits of π. All coordinates below are rational at finite clocks.

**Program.** Fix any sufficiently late first shell. In shell B=16ᴶ use eligible original gates of spacing dⱼ, where dⱼ=o(B); the earlier dⱼ=ceil(√J) is one example. Set D=dⱼ ceil(12J/dⱼ). Fire the gates at the multiples of D in [2B,4B]. Keep every other gate zero. Take J large enough that D≤B/32. The same program may be run on every subsequent shell. Its spacings tend to infinity, its density tends to zero, and any prescribed finite initial authentic history can precede it.

Write P(k) for the product of the four true addresses (8k+j) and p(k)=P(k)Σⱼ cⱼ/(8k+j)=960k²+1208k+376. A fired gate subtracts the dyadic row pulse p(k)/16^(10J) from the authentic injection. This is the existing positive common row multiplication 1−P(k)/16^(10J), which preserves all four addresses, their signed ratios and every finite odd-prime principal part. The actual raw radix register of the positive correction through row n, in phase units at n, is

    Rₙ = Σ_{k fired, k≤n} 16^(n−k−10J(k)) p(k).

It can be maintained causally by multiplying by 16 and adding the current dyadic pulse. Let Xₙ be the raw twin through n in the same time units. At a comparison clock n keep Xₙ and read Yⱼ(n)=Xₙ+Rₙ₊ⱼ modulo one for j=1,2,3. All three become accessible after three further ticks in a single run. [Four-lane pulse and registers](../scalar_twins/SPARSE_NORMALIZATION.md)

**Single-run circle theorem.** At each fired gate k measure at n=k+8J−5. The two differences of these three observations satisfy

    Aₖ=Y₂−Y₁={T(k)},       Cₖ=Y₃−Y₁=17Aₖ (mod 1),
    T(k)=15 p(k)/(65536 B²).

All earlier gates in this shell are at least 12J clocks before k. They contribute integers at n, since a pulse at l has expired by l+10J(l). Gates in preceding shells ended before B/4 and have likewise expired for large J. The next gate exceeds n+3, so modulo one Rₙ₊ⱼ=16ʲRₙ for j=1,2,3. Subtract the common Xₙ. This gives Aₖ=240 Rₙ and Cₖ=4080 Rₙ=17Aₖ. Substituting the surviving pulse at k yields T(k) as displayed. There is no fractional-part error in these raw identities.

On [2B,4B] the derivative T′(k)=15(1920k+1208)/(65536B²) is positive and less than 2/B. The first sampled T is below one and the last above two for sufficiently large J: T(2B)→57600/65536, T(4B)→230400/65536 and the endpoint rounding costs at most 2D/B. Every adjacent step is less than 2D/B. Thus the first port becomes a net of the full phase circle of mesh at most 2D/B in the one turn from 1 to 2. Every reading lands exactly on the embedded closed curve Γ={(t,17t):t∈T}. Its Hausdorff distance from the finite observed set is at most 34D/B in the maximum circular metric. The order D/B is sharp for this one-reading-per-fired-gate protocol: O(B/D) points cannot cover their entire first coordinate circle with smaller order of error. Projecting the two observed differences by (17,−1) is identically zero for every finite sample. Reading only this projection loses the observed turn.

If the observer instead uses completed phases, the earlier register argument still cancels the common twin. The future correction beyond n is O(B⁻⁸) in circle units uniformly, since each unscaled pulse is O(k⁻⁸) and its future radial weights decay geometrically. The completed points remain on Γ by the exact radix law and form nets of the same asymptotic order. Freezing the numerator p(k) at any one value throughout the shell makes the raw (A,C) a single point for that shell. The monotone quadratic dependence of the combined four BBP lanes supplies the sweep.

**A geometric π measurement.** The finite raw readings in the turn 1<T(k)<2 give rational nodes t=T(k)−1 in [0,1]. Insert the two calibrated chart endpoints 0,1. Their maximum gap is at most 2D/B. The sample turn can be identified from the wrap of the first phase followed by its next wrap, since the positive steps are smaller than one. On each node interval evaluate f(t)=4/(1+t²) at its two endpoints. Summing the lower and upper rectangles gives an interval containing π with width at most

    max_gap · (f(0)−f(1)) ≤ 4D/B.

The integral equals π because f is four times the derivative of arctangent on one quarter-turn in the corresponding rational Cayley arc. Directed rounding of both trial heights to a mesh of 1/Q widens the interval by at most 2/Q. Thus the computation can use a common rational denominator and a known stopping rule. A tighter enclosure uses the measured Cayley increments themselves. For consecutive nodes a,b put h=(b−a)/(1+ab). The arctangent difference formula gives arctan b−arctan a=arctan h, with the real branches fixed by 0≤a<b≤1. Therefore π=4Σ arctan h. The rational alternating bounds h−h³/3≤arctan h≤h−h³/3+h⁵/5 give an enclosure of width at most (4/5)max_gap⁴, since h≤b−a and Σh≤1. Directed rounding each of the local contributions to a common denominator Q widens this by at most 3 times the number of intervals divided by Q. The bound uses additional model knowledge about the calibrated arc. It measures what those same readings support at fourth order.

The genuine baseline phase and the number π appear in none of the pulse choices or measured differences. The same experiment on a zero baseline gives the identical geometric π reading. Identifying the genuine baseline with π instead uses the four BBP weights and their original completed series; their base-16 normality remains open.

This experiment infers a dense circle in the completion of the *declared phase coordinate*. Each finite raw observation is dyadic and belongs to a finite cyclic grid. Equality of the two null readings alone, without the three delayed ports, source program, orientation, seam and calibrated Cayley chart, is insufficient for the enclosure. The [parameter-calibration experiment](TRIAL_DISCRIMINATION.md) addresses how the null combination can be identified if the slope is unknown. [Independent register replay, frozen-source control and π enclosures](clocked_null_circle.py) · [Receipt](clocked_null_circle_receipt.json)
