# NC-01–03 — Cycle completion, two-place sign dichotomy and denominator debt

## NC-01. Exact trivial-signature subtraction (PROVED LOCAL)

Let x_0 be a positive odd integer. Use the actual accelerated steps x_i=(3x_(i-1)+1)/2^a_i, a_i=v2(3x_(i-1)+1)>=1, with x=1 fixed (a=2 forever). Let K_0=C_0=0, K_i=K_(i-1)+a_i, C_i=3C_(i-1)+2^K_(i-1). Iterating gives
    2^K_m x_m = 3^m x_0+C_m.
For d_i=x_i-1,
    2^a_i d_i = 3 d_(i-1) -(2^a_i-4).
The signed inhomogeneous defect vanishes exactly at a_i=2. The normalized (pulled-back) cumulative defect is
    D_m = sum_(i=1..m) (2^a_i-4) 2^K_(i-1)/3^i
        = (x_0-1) - 2^K_m d_m/3^m.
Consequently the exact cycle-completed seed is
    xi_m=(2^K_m-C_m)/3^m = 1+D_m,
    x_0-xi_m=2^K_m (x_m-1)/3^m.                      (NC1)
One can compute xi_m from the recorded word alone by backwards composition from 1 using x=(2^a y-1)/3. In Z_2 each such inverse maps odd states to odd states and has precisely the desired valuation a; the all-2 infinite tail is uniquely the state 1, since a run of length k forces x-1 divisible by 2^(2k+1). Thus xi_m is the unique 2-adic odd seed realizing that finite word followed immediately by the infinite trivial signature. It is a rational with denominator dividing 3^m, not in general an admissible positive integer. It can even be negative. The actual source is still x_0 and must not be replaced by this counterfactual lift.

For every actual word, v2(x_0-xi_m)>=K_m+1 (infinite when difference is zero), because x_m odd and 3 odd. As K_m>=m, xi_m->x_0 2-adically for EVERY positive odd source trajectory, no termination premise. This is exact binary recovery, not real convergence.

If xi_m is a positive integer, it is itself an actual terminating representative of the word's odd cylinder by the inverse legality and positivity of forward integer iteration. Any other odd seed with the word differs by 2^(K_m+1) times an integer (the exact word cylinder, as in SO-05). Its endpoint then differs from 1 by 2*3^m times that integer. Hence xi_m is the least positive legal representative if it is a positive integer. This is distinct from TE-06's ability to append a different rescue valuation to every finite word.

## NC-02. Sharp real separation and extended-limit theorem (PROVED LOCAL)

The exact positive product ledger is
    P_m=2^K_m x_m/3^m
       =x_0+S_m,   S_m=sum_(i=1..m) 2^K_(i-1)/3^i.
The last equality follows from C_m/3^m, or by one-step telescoping. Also P_m=x_0 product_(i=0..m-1) (1+1/(3x_i)), so P_m increases strictly.

Every accelerated output is coprime to 3 (3x+1=1 mod3, 2 is a unit), and odd. Thus for m>=1 a nonterminal output x_m is at least 5. From (NC1),
    x_0-xi_m = (1-1/x_m) P_m
             > (4/5) x_0                 if x_m != 1,
and is zero exactly at x_m=1. The constant 4/5 is sharp uniformly: for odd a tending to infinity, x_0=(5*2^a-1)/3 is positive odd and has one accelerated output 5 with valuation a. Its gap/x_0=4*2^a/(5*2^a-1) decreases to 4/5. At m=0 one would only have the weaker nonterminal ratio >=2/3 (x_0=3 possible); do not use 4/5 there.

Thus xi_m>x_0/5 at any m>=1 is a sufficient exact termination certificate, and then xi_m=x_0. A real approximation error smaller than this gap can be used to certify equality with a separately authenticated actual word, not with a synthetic candidate word. The certificate is not claimed faster than iterating the word.

**Extended real limit.** For any positive odd x_0, xi_m converges in the extended real line. If the trajectory reaches 1, xi_m=x_0 thereafter. Otherwise no x_i=1. If any state repeats, the positive orbit is eventually periodic, bounded, and P_m tends to infinity since the repeated product of (1+1/(3x_i)) is >1. By the gap formula xi_m->-infinity. If no state repeats, x_m->infinity by discreteness of the positive integers. Then P_m is monotone, either tends to infinity (again xi_m->-infinity) or converges to x_0+S_infinity finite. In the latter case
    xi_m=x_0-(1-1/x_m)P_m -> -S_infinity <= -1/3.
The first summand of S is 1/3; in an infinite nonterminating path all other summands positive, so the limit is strictly negative. This is a complete conditional-case classification without assuming either counterexample exists. In particular, for each actual positive odd seed,
    termination <=> lim_R xi_m=x_0
                <=> limsup_R xi_m>0
                <=> infinitely many positive xi_m.
A finite positive or negative xi_m below the real gap threshold does not decide future behavior. The finite probes contain 6,427 positive and 17,276 negative nonterminal completions from seeds that eventually reach 1. Negative intermediate normalization is not a divergence detector. All-ones valuation word (a=1 always) has negative 2-adic seed -1; finite prefixes have genuine positive realizations (TE-06), so 2-adic normal-form recovery alone cannot force positivity of the real limit. No real/p-adic equality theorem is assumed.

**General rational-domain control.** The odd 2-adic rational seed x=1/5 is fixed by the accelerated branch a=3 (3/5+1=8/5). Its cycle completions are xi_m=1/5+(4/5)(8/3)^m. Thus xi_m->1/5 in Z_2 but xi_m->+infinity in R. This is an explicit counterexample to a place-transfer rule for arbitrary odd 2-adic rationals; it is not a positive-integer Collatz counterexample. The positive-integer infinite place-agreement claim remains equivalent to Collatz.

## NC-03. Exact ternary normalization debt (PROVED LOCAL)

For x_m!=1, the reduced denominator of xi_m equals that of x_0-xi_m:
    den(xi_m)=3^max(0,m-v3(x_m-1)).
For x_m=1, den=1. This is exact by (NC1), since 2^K_m a 3-unit and x_0 integral. Every accelerated step has x_i+1 <=(3/2)(x_(i-1)+1), so
    0<x_m-1 < (3/2)^m (x_0+1)        if x_m!=1.
Because 3^v3(x_m-1) <= x_m-1, the denominator satisfies
    den(xi_m) >= 3^m / 3^v3(x_m-1)
              > 2^m/(x_0+1)              (nonterminal).
Thus any hypothetical infinite nonterminating positive orbit must create exponentially growing ternary denominator debt despite improving binary recovery. In a hypothetical nontrivial cycle v3(x_m-1) is bounded, so den=3^(m-O(1)); in a divergent path the universal lower rate above still holds. No physical energy law is inferred.

Consequences, exact per actual seed:
- Termination iff den(xi_m) stays bounded along any unbounded sequence of depths (existence of such a subsequence suffices).
- If 2^m>=x_0+1 and xi_m is an integer, the trajectory has reached 1. Equivalently if x_m=1 mod 3^m at that depth (with the actual odd positive endpoint), it is 1.
- In the nonterminating case log_3 den(xi_m) > m log_3 2 - log_3(x_0+1). This is a quantitative obstruction to any proposed bounded ternary normalization resource. The theorem does not give a uniform upper bound, and postulating such a bound would assume an equivalent termination property.

The same finite inverse-completion computation has 2-adic closeness and an obligatory real gap / ternary denominator debt in the hypothetical nonterminal cases. This is the source-conditioned mathematical version of null-return calibration; exact restoration of a projected register is not proof of actual return. A source-specific upper bound contradicting the denominator debt is a sufficient new proof target. No such upper bound obtained.
