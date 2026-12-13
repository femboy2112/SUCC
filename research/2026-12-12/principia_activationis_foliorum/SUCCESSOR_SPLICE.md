# AF-07 — The successor-splice horizon, even on certified leaf inputs

Follow-up to AF-01–06. PROVED LOCAL. This is an obstruction to ONE class of possible certificate transformers, not to an arbitrary total constructive successor proof. Use accelerated odd Collatz C and the sufficient leaf lane n=12j+3 of FOLIORUM.

## 1. A logarithmic lower bound on splicing two successive leaf certificates

For every integer L>=1 put K=2L+3 and

    n_L=11*2^K-1.

Since K is odd, n_L=0 mod3 and n_L=3 mod4; both n_L and n_L+12 are in the single sufficient leaf lane. Then

    {C^i(n_L):0<=i<=L} intersect {C^j(n_L+12):0<=j<=L} = empty.

Proof: more generally choose n+1 divisible by 2^K with n+1>18*2^(2L+2). The first L accelerated steps of n have a=1, so

    C^i(n)=-1+(3/2)^i(n+1), 0<=i<=L.

The integer 11 has known actual accelerated path 11->17->13->5->1, then 1 forever; its valuation word is 1,2,3,4,2,2,... . Write y_j=C^j(11), A_j=sum of its first j valuations (A_0=0). For j<=L, y_j<=17 and A_j<=2L+2. Because n+12=11+(n+1), and n+1 is divisible by 2^K with K>A_L, the finite binary cylinder theorem for the accelerated word gives

    C^j(n+12)=y_j+ (3^j/2^A_j)(n+1).

Alternatively prove directly by induction that at step j the difference is divisible by 2^(K-A_j), hence the next valuation agrees whenever K>A_(j+1).

Equality of any two states in these prefixes would require

    [(3/2)^i-3^j/2^A_j]*(n+1)=y_j+1.

If slopes equal, RHS is positive and equality is impossible. Otherwise the absolute difference of slopes is at least 2^(-max(i,A_j))>=2^(-2L-2), by their common dyadic denominator and integral numerators. Since y_j+1<=18, equality forces n+1<=18*2^(2L+2), contradiction. For n_L the strict inequality holds because n_L+1=22*2^(2L+2).

This explicit family has log2(n_L+1)=2L+log2(88); hence a bounded-prefix common-future rewrite from a leaf to its successor by 12 cannot have uniformly bounded depth, and on these inputs must inspect at least one forward prefix beyond a length proportional to log2(n_L). This is a bound on shared-future splicing, not on arbitrary certificate complexity or on first stopping times of all inputs. Termination of n_L itself is not used or asserted.

## 2. The obstruction survives when the earlier seed already has an explicit finite certificate

For every L>=1 choose the same K=2L+3, put e=5*3^(K-1),

    q=(2^e+1)/3^K,  n=2^K q-1.

The elementary odd-exponent LTE identity gives v3(2^e+1)=K. Moreover (2^(3^(K-1))+1)/3^K=1 mod3: induct using z^3+1=(z+1)(z²-z+1) and z²-z+1=3 mod9 for z=-1 mod3. Multiplication of the exponent by 5 then multiplies the normalized quotient modulo3 by 5=-1 mod3 (geometric alternating factor evaluated at z=-1), so q=2 mod3 and q is odd positive. Thus n=3 mod12 and n+1>18*2^(2L+2) (q>9 for K>=5).

There are exactly K-1 initial a=1 steps, ending at 2*3^(K-1)q-1, whose next numerator is

    3*(2*3^(K-1)q-1)+1 = 2*(3^K q-1)=2^(e+1).

This is an explicit terminating earlier seed, with complete certificate (1 repeated K-1 times, e+1). The same protected-prefix calculation proves that its successor by 12 cannot splice into its first L accelerated states within L steps of either trajectory. This does NOT assert that the successor is nonterminating, nor that its eventual certificate cannot be constructed by other means. It shows that a general successor-on-certificates strategy must be allowed to use depth depending on the input, or a genuinely different proof transformation.

## Validation and scope

successor_probe.js: exact V8/BigInt replay, explicit family L=1..256, actual affine transitions compared with literal C, all pairwise-prefix disjointness via set intersection; explicit terminating predecessors for L=1..3; additional Gamma finite-tail checks for odd b<=99. Raw output and remote blob receipt in VALIDATION.md. Infinite quantifiers are established by the proof, not finite extrapolation. No full native suite or independent referee. AF-C1 remains OPEN. No universal Collatz proof.
