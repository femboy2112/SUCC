# The 2 and 3 places are uniquely selected by integral reflection multiplicity

Let S be a nonempty finite **set of distinct ordinary primes**, and remove precisely those local factors: ζ_S(s)=ζ(s)∏_(p∈S)(1−p^(−s)), meromorphically continued. Every operation below takes place on the continued functions; the original infinite prime product only needs its convergent domain. The zeta reflection formula at s=−1 reads ζ(−1)=−ζ(2)/(2π²). Consequently

    ζ_S(−1) = −M_S ζ_S(2)/(2π²),
    M_S = ∏_(p∈S) (1−p)/(1−p⁻²) = (−1)^|S| ∏_(p∈S) p²/(p+1).

**Theorem.** M_S is an integer if and only if S={2,3}. Then M_S=3. If all primes in S are odd, the numerator is odd but at least one denominator factor is even. Thus 2 must be included. Its p+1=3 forces 3 into the numerator, hence into S. Now p+1=4 from prime 3 consumes the entire numerator's 2². Any further prime is odd and introduces another even factor, which cannot be paid. Conversely (−4/3)(−9/4)=3.

This is a uniqueness result for a specified arithmetic choice. In particular

    ζ_{2,3}(−1)=−1/6,      ζ_{2,3}(2)=π²/9,
    π² = −(3/2) ζ_{2,3}(2)/ζ_{2,3}(−1).

Subscripts here mean deletion of both Euler factors as defined above. Multiplying by the finite factor does not interpret 1+2+⋯ as an ordinarily convergent sum. [DLMF reflection formula](https://dlmf.nist.gov/25.4) · [Euler products](https://dlmf.nist.gov/27.4) · [Genuine BBP square and signed-gate control](SUCCESSOR_BASEL.md)

## An observer for which this integrality rule is necessary and sufficient

Set N=∏_(p∈S)p and let two successor counters traverse all N² ordered pairs of residues modulo N. By CRT a pair has a vector v_p in F_p² at each place. At every p where v_p is nonzero, the observed vector fixes its direction [v_p] in the projective line P¹(F_p). Require a *deterministic total output* in ∏P¹(F_p) that preserves each already fixed direction, and require equal fiber sizes across all output labels. The choice permits a named coordinate frame and tie rule when a component vanishes.

There are p+1 directions at p since the p²−1 nonzero vectors occur in blocks of p−1 nonzero scalar multiples. The common fiber count for any balanced rule must therefore be N²/∏(p+1)=|M_S|. This proves necessity of the theorem's integrality condition for the proposed observer. It remains to verify existence under the local information requirement.

At {2,3} there are 36 input vectors and 3×4=12 output directions. Label the rows over F₂ by 0,1,2 and columns over F₃ by 0,1,2,3 in a declared frame. Each cell has two vectors whose directions were fully specified. Exactly one additional state per cell will balance it.

- If only the F₂ vector is nonzero, keep its row i and choose column i.
- If only the F₃ vector is nonzero in column j<3, choose the two rows other than j, once each for the two different nonzero vectors on that line. In column three, choose rows zero and one.
- Assign the joint zero to (2,3).

These cases fill each cell exactly once. Thus there is a deterministic total completion respecting all existing local direction information with three states per label. A pair of place-local rules alone cannot be balanced: the F₂ marginal would have to send four equiprobable vectors to three equiprobable outputs and the F₃ marginal nine to four. Also, no deterministic total completion is equivariant for the full GL₂(F₂)×GL₂(F₃) action. The joint zero is fixed by the group and the output product has no common fixed point, by transitivity in each factor. A frame or auxiliary choice at an undetermined direction is material. As a one-dimensional implementation the n-th successor can enumerate ((⌊n/N⌋ mod N), n mod N); one complete N²-clock cycle visits all input pairs. This balanced finite observable does not establish how a named BBP trajectory populates any of its labels.

**Exactly how much coordination is forced.** Write V₂,V₃ for the independent uniform input vectors and L₂,L₃ for the two chosen lines. For every deterministic balanced completion respecting the nonzero vectors,

    I(L₂; V₃ | V₂)=(log 3)/4,     I(L₃; V₂ | V₃)=(log 4)/9,

in nats per joint observation. Indeed the outputs are deterministic given both vectors. Given a nonzero local vector its direction is fixed. At V₂=0 the nine remaining inputs must place three more observations in each row to reach twelve per row. At V₃=0 the four remaining inputs must place one observation in each column to reach nine per column. Their probabilities are respectively 1/4 and 1/9. This proves the conditional information formulas. Each full output label retains exactly three possible input states, so adding a three-valued within-fiber index makes the finite code bijective.

There are exactly 1,152 balanced completions with labelled frames. Choose the joint-zero cell (12 choices). Two ternary-only inputs in each column fill two of its three spare slots. Its remaining spare is filled either by the joint zero in its named column or by one of the three binary-only rows, in bijection with the other columns (3! choices). The two ternary-only inputs can be interchanged in each column (2⁴ choices). This counts 12·3!·2⁴ maps. The entropy rates above belong to every such tie rule.

## Does the choice persist when additional arithmetic becomes visible?

At level k read both vectors modulo 2^k and 3^k, and ask for their **first projective directions** in P¹(F₂) and P¹(F₃). For a vector nonzero mod p^k, divide its common p-power out first and reduce mod p to get its known direction. The zero vector still has no direction at this resolution.

A balanced total completion preserving the known directions exists for each k≥1. Each binary direction has A=(4^k−1)/3 nonzero vectors and each ternary direction B=(9^k−1)/4; this follows by lifting primitive vectors through each possible common p-depth. For a fully determined cell there are AB inputs. Write A=4a+1 and B=3b+2, which holds because 4^k≡0 mod4 and 9^k≡0 mod3. In each binary-only row assign a inputs to each of four columns; in each ternary-only column assign b to each of three rows. The leftovers are precisely one input in each row, two per column, and one joint zero. The level-one construction fills the remaining cell deficits.

**Refinement obstruction.** No total rule at level k can always keep its chosen direction at level k+1 and respect every newly revealed direction. Lift a local zero in two ways, by p^k(1,0) and p^k(0,1), keeping the other-place input fixed. The finer observations force distinct projective lines on the old copy of P¹(F_p). Frame selection at level k cannot remove this obstruction.

There is an exact price under independent, uniformly sampled CRT digits. On v_p=0 mod p^k, the first nonzero layer in the as-yet-unseen local digits has a uniform projective direction, independent of the existing two-place observation. A total output therefore guesses wrong there with conditional probability p/(p+1). Else its direction is exact. Thus at depth k the two marginal disagreement probabilities are (2/3)4^(−k) and (3/4)9^(−k). Given that both local components are null, the two future lines are independent and uniform. The probability of at least one eventual disagreement is consequently

    1−[1−(2/3)4^(−k)][1−(3/4)9^(−k)],

which is 17/72 at the first level. This is a probability for the full two-place CRT sampling law. Its two null frequencies have not been proved to be the corresponding frequencies on a selected BBP digit orbit.

A coherent partial observer may instead report an unresolved direction at each zero component and wait at that place. If T counts joint refinement levels until both first directions are known, then Pr(T>k)=4^(−k)+9^(−k)−36^(−k) and E[T]=1+1/3+1/8−1/35=1201/840. Already fixed directions persist. Termination is almost sure for the stated law, and the all-zero local vector never supplies a direction at that place. Thus an eventually correct partial procedure and an immediately total balanced procedure have different commitments, with a measurable finite cost.

## When a repeated local factor is allowed

If the observer repeats prime labels a,b,c times at 2,3,5, respectively, the absolute reflection multiplier becomes

    2^(2a−2b−c) 3^(2b−a−c) 5^(2c).

Repetition treats a local factor as a separately counted observation; it changes the squarefree Euler-deletion protocol. To realize 2·5^k with c>0 requires a=2c+1, b=(3c+1)/2 and k=2c, so c must be odd. Conversely all such c work. The first realization is 50 with counts (3,2,1), and the exponents are exactly k≡2 modulo 4. This convention answers a visibly different question from the first natural address 10 of the elementary sequence 2·5^k with k≥1. Counting through 3 supplies that successor address; recognizing or retaining it as a prime requires an observation rule.

[Exact selector and controls](reflection_selector.py) · [Receipt](reflection_selector_receipt.json)
