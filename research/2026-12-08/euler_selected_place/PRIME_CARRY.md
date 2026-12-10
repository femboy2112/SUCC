# Which prime factors of the return denominator survive a real BBP clock?

Use the genuine zero-seeded completed phase z_n={16ⁿπ/16}, lag h≥1, and Q_h=16ʰ−1. The map z↦16z on the circle has fixed points of its hth iterate precisely at J/Q_h. Write J=round(Q_h z_n), u=Q_h z_n−J, and retain J modulo Q_h. Thus u is the signed centered representative of z_{n+h}−z_n. The selected irrational phases never meet a rounding tie. At a tie on a comparison orbit use floor(x+1/2) throughout.

## A prime factorization and its coupled clocks

For every finite h, Q_h=∏_{e|h} Φ_e(16). For an odd prime p, put e_p=ord_p(16). Its valuation in Q_h is zero unless e_p divides h, and otherwise equals v_p(16^{e_p}−1)+v_p(h/e_p). This follows by expanding the e_p-block power around one. Raising an odd-prime unit congruent to 1 modulo p to an exponent prime to p preserves its depth, and raising to p adds one. This is a finite product of integers with exact prime support.

Clock release events have a measurable dependence. In a full multiple of the least common multiple of e_p and e_r, the fraction of lag clocks releasing both p and r equals 1/lcm(e_p,e_r). Dividing by the product of their separate fractions gives gcd(e_p,e_r). Equivalently, for real w>1 under the normalized arithmetic clock law h^{−w}/ζ(w), the joint probability is lcm(e_p,e_r)^{−w}. The ratio now equals gcd(e_p,e_r)^w. Both calculations follow by counting multiples. For a finite odd conductor H one gets the exact Dirichlet series

    Σ_{h≥1} gcd(H,Q_h)/hʷ = ζ(w) Σ_{d|H} φ(d)/ord_d(16)ʷ,

with order modulo one set to one. Expand the gcd as Σ_{d|H, d|Q_h}φ(d). These correlations arise even for a generic choice of the initial phase. They identify why replacing selected carries by independently sampled prime factors changes the observation.

In particular e_37=e_73=9, whereas e_43=7, and both v_37(Q_9) and v_73(Q_9) equal one. At lag nine both decimal-reversed primes are available simultaneously. Their survival in the reduced *selected* rational J/Q_9 depends on J. Over the genuine completed clocks 1≤n≤8192 at lag nine, the number with neither prime canceled, only 37 canceled, only 73 canceled, and both canceled was respectively 7854, 240, 94, and 4. The first joint cancellation is n=996. This is cancellation in the periodic-address fraction; identities involving a different historical power-cancellation observable need a map between the two.

## The same return denominator records causal prime turnover

Take the next genuine observation at the same lag. Its periodic address and centered residual satisfy

    c = round(16u),        J' ≡ 16J + c (mod Q_h),        v=16u−c.

The first identity uses the nearest-integer choice, the congruence follows by multiplying Q_h z_n=J+u by 16, and v is the centered next return. All carries obey −8≤c≤8. As long as c=0, the reduced denominator Q_h/gcd(J,Q_h) and the least period of the rational address are preserved. If c≠0, the old and new canceled factors G=gcd(J,Q_h), G'=gcd(J',Q_h) obey

    gcd(G,G') divides |c|.

Consequently every previously canceled prime above 7 returns to the reduced denominator at its full exponent when a nonzero carry intervenes. For a unit carry the two canceled factors are coprime. A prime above 7 dividing G is a perfect detector of whether that particular next carry vanishes: it divides G' exactly in that case. Other primes may newly cancel on the same step. At h=9 in the stated finite sweep, 317 nonzero departures had at least one of 37,73 previously canceled, and every one of those canceled primes reentered at that departure.

When |u| is small the first nonzero carry is at step t=min{j≥1 : 16ʲ|u|≥1/2} on the irrational source. Before then the rounded address follows its unforced multiplicative orbit. The boundary digit word W=floor(16ʰ z_n) gives J=W+round(z_{n+h}−z_n), including the oriented wrap. The small denominator and short-period tests for J/Q_h answer different questions. For example, the rational phase 1/5 has period one, although Q_1=15. For d|h, its period divides d precisely when Q_h/Q_d divides J. This determines the primitive period by testing divisors of h without factoring the large integer Q_h.

An exact sieve extends this identification to neighborhoods. For 0<ε<1/2, s|h, write I_s=1_{‖Q_h x‖≤ε, least period of round(Q_h x)/Q_h equals s}. Then

    I_s(x) = Σ_{e|s} μ(s/e) 1_{‖Q_e x‖≤ε Q_e/Q_h}.

Indeed a nearest h-alias lies on the e-grid exactly when its numerator is divisible by Q_h/Q_e. Both tests use the same physical radius ε/Q_h. Möbius inversion in the integer period gives the displayed formula, which remains valid on the inclusive endpoints. A separate sieve for gcd(J,Q_h)=1 sums over divisors d of Q_h the terms μ(d) 1_{‖(Q_h/d)x‖≤ε/d}. Thus an “atomic” periodic orbit and a coprime numerator give distinct exact sieves. The actual [SP2 tube](https://github.com/femboy2112/SUCC/blob/0fef4c27bd0191354959e0fa30a7808a6897d35f/research/2026-12-08/chronological_tent/TRACKING_CENSUS.md) also includes a clock-dependent forcing and cofactor correction. Its certified hits supply the following completed gaps.

| Selected clock pair | Primitive period | Prior canceled gcd | First departure after | Signed carry | New canceled gcd |
| --- | ---: | ---: | ---: | ---: | ---: |
| 451, 597 | 146 | 15 | 5 | +1 | 1 |
| 810, 1119 | 309 | 5 | 6 | −1 | 1 |
| 1669, 2739 | 1070 | 1 | 7 | +1 | 1 |
| 1675, 2527 | 852 | 1 | 7 | −3 | 13 |

All four have full lag period. The last introduces a new cancellation at 13 on a carry of −3. These four isolated returns give no asymptotic period or prime distribution.

## Exactly where one unit of phase enters the signed normality criterion

Let K(u)=16(1−16|u|)₊−1 for the centered u. Since 16u=c+v, the identity

    (K(u)+1)/16 =
       1_{c=0}(1−|v|) + 1_{c=1}(−v)₊ + 1_{c=−1}(v)₊

holds on every genuine clock. This follows by evaluating (1−|c+v|)₊ with |v|≤1/2. For |c|≥2 the positive tent vanishes. In the |c|=1 part it records only the next residual pointing back across the integer boundary. A carry changing the prime content by more complicated jumps may be detectable in the arithmetic while contributing baseline −1 to this particular signed observable. Every positive unit-carry contribution comes from a transition with coprime canceled factors.

Iterating the centered recurrence unfolds v into the next k integer carries with remainder of absolute value at most 1/(2·16ᵏ). Consequently the expression for K computed from c and those k later signed carries has a uniform error at most 8·16^(−k) per ordered pair. This is an integer-word version of the fixed-width test, valid at any seed and on the genuine far mask. If the ordered zero, +1 and −1 contributions on the right are summed and divided by B², denote their total by A_B. The Main XXVII signed criterion on the true source is exactly limsup A_B≤1/16: indeed the completed signed mean is 16A_B−|S_B|/B², the far proportion tends to one, and cofactor transport costs o(1). With A_{B,k} computed from finite carry words, the same condition is limsup_{k→∞} limsup_{B→∞} A_{B,k}≤1/16. The uniform truncation justifies the order of limits; each A_{B,k} has error ≤1/(2·16ᵏ).

For uniform centered return u, the three contributions integrate to 3/64, 1/128, and 1/128 respectively. On each central branch du=dv/16, so the calculation integrates 1−|v|, (−v)₊ and (v)₊ over [−1/2,1/2]. Their sum is 1/16. No distribution for the selected u is assumed. The observer can now ask for an upper bound on these three specified arithmetic weights, using the original numerator and its signed exits. The exact update and the clock-divisibility coincidences alone do not establish such a bound.

**Finite controls.** The independent native four-lane floor enclosure uses nearest-integer agreement at both endpoints, including the sign of the first departure. A complete-period test distinguishes correlated and coprime prime clocks. Small exhaustive models verify 4,086 period-sieve evaluations. On B=73,173,451 the genuine PS mask supplied respectively 2,192, 13,617, and 95,872 unordered far pairs. Their signed carry reconstruction on completed gaps, normalized by B² and counted both ways, lies respectively in [−0.016144814,−0.016144813], [−0.025295272,−0.025295271], and [0.009042346,0.009042347]. Each was checked against the direct completed tent. The counting and identities concern the actual source; global frequency control and base-16 normality remain open. [Probe](periodic_carry.py) · [Receipt](periodic_carry_receipt.json)
