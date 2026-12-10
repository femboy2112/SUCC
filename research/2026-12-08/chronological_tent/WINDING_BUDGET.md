# How many real winding bits select the chronological numerator?

Use the every-tick register U_n=16U_(n−1)+r(n) of Main XXVII. At the entrance B to a shell write

    U_B = I + a + k/H,     I=floor U_B,    H=H_B odd,
    0 ≤ a < 1/H,           0 ≤ k < H.

LC-04 authenticates the small rational remainder a and the cofactor grid H from the finite history. Here a is held fixed. Its evaluation and the measurement of the real winding residue are charged as inputs. All these rationals are 2-integral. The integer I and the canonical real numerator k encode different parts of the same state.

**Exact recovery.** Let r≥0 be a number of bits, with ceil(r/4)≤B. From the last ceil(r/4) original injections one can compute u=U_B mod 2^r for every 2-integral initial seed. Indeed all earlier history enters multiplied by 16^ceil(r/4). Odd rational denominators are inverted modulo 2^r. If an observer also measures I mod 2^r, its entire list of compatible numerators is

    k ≡ H(u − I − a)   (mod 2^r),       0 ≤ k < H.

At r=ceil(log₂ H) there is one candidate on the authentic path. The required number of recent injections is asymptotic to B/(2 ln 2), since log H=(2+o(1))B. The winding bits themselves do not follow from the binary evaluation of U_B. Inferring them from that evaluation would drop one of the needed inputs. The list length at smaller r differs from H/2^r by at most one.

**Every listed numerator is realizable if the zero seed is withheld.** Fix any listed q and arbitrary K≥0. Let d be an integer such that

    dH + (q−k) ≡ 0 (mod 2^(4B+K)).

Such a d exists because H is odd. One may take d≡0 modulo 2^r already, since r≤4B and q≡k modulo 2^r. Set the initial seed change to s=(dH+q−k)/(16^B H). This rational has odd reduced denominator dividing H and v₂(s)≥K, with v₂(0)=∞. Run the same forcing from the beginning. Exactly at B its state is I+d+a+q/H: it has the same measured winding residue, same remainder and the nominated numerator. At all later clocks a_n is identical because H divides H_n and the state change is 16^(n−B)(d+(q−k)/H). The LC affine carry c_n is unchanged at n>B. Every even-step order-j difference of the initial-seed perturbation at time n is exactly 16^n(255)^j s. Thus any predeclared finite collection of binary signatures at any clocks or orders can be retained by taking K large enough. This assertion is about finite precision, including preserving each finite nonzero observed valuation; knowing a rational to *all* binary precisions would specify it. If the entire real winding I must instead be held fixed, d=0 is forced; the difference of two such canonical numerators cannot absorb an arbitrary binary precision.

**How much future tracking can those same bits conceal?** At time B the candidate's completed phase is z_B+(q−k)/H mod 1. In canonical order, q steps by 2^r, and all consecutive circular phase gaps, including the wrap, are ≤2·2^r/H whenever 2^r≤H. For any target phase there is an admissible candidate within 2^r/H. More quantitatively any circular arc of length w contains at least wH/2^r−O(1) candidates, with an absolute endpoint constant, by splitting at the single cut. This is a deterministic grid count, conditional on the same measured r-bit winding label.

Let r/B→σ≥0, W=1+floor(log₂ B), and fix

    0 < λ < min(1,(2−σ ln 2)/ln 16).

Choose the arc of completed phases with distance ≤B⁻⁴16^(−floor(λB)) from zero. For large B it contains exponentially many distinct listed numerators. For each such candidate the first floor(λB) completed readings lie within B⁻⁴ of zero. Any pair in this interval therefore has completed gap ≤2B⁻⁴. Its oriented cofactor gap t satisfies

    ‖t−g_(n,h)‖ ≤ 2B⁻⁴ + H_B⁻¹ + h/(10B⁴) ≤ h/(W B³)

eventually, by SP2, uniformly for h≥1. At least (λ²−o(1))B² ordered far pairs track the moving tube. Those pairs contribute 15−o(1) each to the fixed tent; every other pair contributes at least −1. Hence the normalized far sum for each such realization is at least 16λ²−1−o(1). This lower bound is positive whenever λ>1/4. Even after preserving r/B→σ with σ<2/ln 2−1 (about 1.885 bits per shell clock), the data allow positive signed occupation and macroscopic tracking. The alternative seed can depend on B. The construction supplies no fixed alternative that shadows every shell.

The quantity log₁₆ H has two operational readings. Approximately this many recent genuine kicks suffice for binary recovery when paired with the winding residue. With an unresolved numerator the same grid size guarantees approximately log₁₆ H−r/4 future ticks of arbitrary target tracking, with a logarithmic allowance for the polynomial observation width. This is a guarantee for the grid, not an upper bound on the accidentally attainable length for one specific target. The zero-seeded chronological path picks one numerator in that grid. Its repeated statistical location is the remaining arithmetic question.

[Parent LC-04](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) · [Parent TF signatures](../../2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md) · [Parent SP2](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md) · [Exact checks](winding_budget.py)
