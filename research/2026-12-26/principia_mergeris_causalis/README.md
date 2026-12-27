# PRINCIPIA MERGERIS CAUSALIS

## A finite inverse bank for arbitrarily long growth runs

**Question.** Can a smaller positive odd source land at the same selected
endpoint, even when that endpoint is larger than the original seed?
Fix the maximum *extra* length L of the alternative path, with no cap on
exponents. A positive answer at any cut excludes a least counterexample.
Here we solve the fixed-L problem symbolically throughout the initial
growth run, including its surviving first exit for long runs. We also
obtain a restriction on later near-crossings in [CROSSING.md](CROSSING.md).
Universal coverage is open.

Throughout, x is positive odd. One **accelerated** letter a means
T(x)=(3x+1)/2^a with a=v₂(3x+1). At 1 allow the loop 2 when comparing
paths. On the shortened clock of #1110 a whole return with ranks r,t is
the binary word of r ones and t zeros. On our clock the very same
return reads (1 repeated r−1 times, t+1). We write repeated letters
with superscripts. Negative arguments below are formal arithmetic
controls. Only positive forward paths certify exclusion.

### MC-1. All cut lengths and the exact residual [PROVED LOCAL]

For a word w of length n, start (P,H,C)=(1,1,0) and append a via
(P,H,C) ← (2^a P,3H,3C+P). Then P y=H x+C. In odd indices m=(x−1)/2,
t=(y−1)/2 the PP-02 rectangle is

    U = ((P−C−H)/2) H⁻¹ mod P,       2W+1 = (H(2U+1)+C)/P,
    m = Pq+U,                         t = Hq+W.

Indeed the congruence enforces odd output, and reading from the last
letter backwards gives the exact inverse (2^a y−1)/3 at every step.
At a unit output its permitted a have the parity determined modulo 3.
The inverse is positive odd, and its valuation is exact because y is
odd. The same induction gives the entire positive odd output lattice
P y=C modulo H. Thus 0≤W<H, since otherwise subtracting 2H leaves
a positive image with nonpositive source. An empty word is allowed.

For an alternative v of length j≤n+L define P',H',U',W' independently.
The complete criterion is

    t ≡ W' (mod H'),        P' floor(t/H')+U' < m.

At q=0 this reduces to the question's W and U, even when j>n.
No sign or slope comparison at large quotient substitutes for this
integer test. If two distinct sources share prefix w₀ then
v₂(x−x')>sum(w₀), with equality to sum(w₀)+min(a,a') at the first
unequal letters, by subtracting their odd-step equations. Hence no
strictly smaller source can copy the entire history through exhaustion.
The verifier records both marks, both quotients and the common prefix.

There is a complete finite search at each cut, with no exponent cap.
A source z≤x−2 implies T^i(z)+1≤(3/2)^i(x−1) by one-step comparison.
While reading a candidate inverse path with d steps of budget left,
the next predecessor is therefore at most floor((3/2)^(d−1)(x−1))−1.
Try every positive odd inverse in that range, reject multiples of three
as outputs, and test every intermediate vertex (including the initial
endpoint) for strict saving. Induction proves completeness. Time can
be exponential. This includes every compatible one-branch rewrite of
RC-03 whose length fits the budget, without a preferred cut.

For every infinite positive-letter sequence let U_n,W_n be its marks.
The **exact residual at lag L** consists of sequences with U_n eventually
constant M>0 and, for every n≥0, every alternative through depth n+L
failing the criterion at m=M. Binary cylinders nest and P≥2^n, so
stabilization is necessary and sufficient for an ordinary nonnegative
index. The empty alternative excludes W_n=0 after exhaustion, and cuts
after arbitrary renewals remain in the test. Absence of this residual
for fixed L is equivalent to Collatz by strong induction (termination
itself gives an empty alternative). Its emptiness is **not** proved.
Formal 1^∞ has U_n=2^n−1 and does not qualify. A strategy that only
considers a bounded number of cuts is weaker still.

### MC-2. Negative shadow factorization [PROVED]

Write x+1=2^r c with c odd. Select any growth cut 1^n (0≤n<r),
endpoint y=(3/2)^n(x+1)−1. We allow n=0, an ancestor test.
Define B(L)=floor(log₂((3/2)^L)), computed by integer bit length.

Suppose a right path of length n+ℓ, 0≤ℓ≤L, succeeds. Split it as
entry u of length ℓ followed by v of length n. Let z be the intermediate
positive odd state. With b=sum(v)−n≥0,

    z = 2^b(x+1)−h,            h=(2^(n+b)+C_v)/3^n.

Indeed substitute y in the inverse affine formula. Thus h is an odd
integer, the magnitude of the formal inverse of −1. Reading backwards
through the j-th letter a sends magnitude k to (2^a k+1)/3. At each
stage the result is a positive odd integer: subtract the formal inverse
from the authentic inverse. Their difference at depth i is the integer
2^(sum of last i letters) (3/2)^(n−i)(x+1)/2^i,
an even integer since r>n. Equivalently the latter equals
2^(sum of last i letters−n) 3^(n−i)(x+1). Each reverse step is at most
2^(a−1) k, so 1≤h≤2^b and z≥2^b x. A shorter right length j<n cannot
work either: apply the same argument to just the last j letters of
the left path, starting at T^(n−j)(x)>x. A right path of length n
cannot work. Hence ℓ≥1. Since z+1≤(3/2)^ℓ(x−1),

    2^b < (3/2)^ℓ,        0≤b≤B(ℓ).

Follow h forward by k→(3k−1)/2^a with its exact valuation until its
first hit of 1 at time s. All remaining letters must be 1. When k≥3,
the next k is at least (4/3) k / 2^(a−1). Therefore
h(4/3)^s≤2^b. For b>0 this gives s<3b as (4/3)^3>2. For b=0
we have h=1 and s=0. Thus all possible negative shadows have a
finite enumeration independent of n, including a test rejecting
negative cycles that never hit 1. No conjecture about negative orbits
is used.

Conversely choose such a shadow of exact excess b, s≤n, pad it by
n−s ones, then test u by the exact inverse criterion at z. The padded
word maps z to y by the affine identity, and the inverse lattice
guarantees all valuations. This is a positive merger certified by
literal replay, with no inference of dynamics from an unattained pole.

### MC-3. Exact eventual ternary table and first-exit rigidity [PROVED]

For a uniform table impose the explicit height condition

    x > (3/2)^L (3^L+1).

For an entry u of length ℓ and exponent sum D, set k=2^(D+b).
The right source is (2^D z−C_u)/3^ℓ. The entry normalized carry
C_u/2^D≤(3/2)^ℓ−1 follows by iterating the formal map from zero with
all exponents ≥1. If k>3^ℓ, a saving would force

    x < k (3/2)^ℓ / (k−3^ℓ) ≤ (3^ℓ+1)(3/2)^ℓ,

using z≥2^b x. Equality k=3^ℓ is impossible for ℓ≥1. For k<3^ℓ
every compatible candidate wins since k(x+1)<3^ℓ x. Thus enumerate
D+b≤floor(log₂ 3^ℓ), with **no imposed valuation cutoff**, and test

    x ≡ 2^(−b) (2^(−D) C_u+h)−1  (mod 3^ℓ).

Every surviving row is an entire arithmetic progression restricted
by the chosen binary cut. For n≥3B(L), every tail fits. The union
of winning ternary residues is then independent of n and x apart
from the indicated congruence. For shorter n simply discard s>n.
Below the stated height, MC-1 is exact.

Now let n=r−1≥1 and take the first exit t=1, i.e. append 2.
The formal endpoint of −1 becomes −1/2. Any nonempty right path
ends with an even a≥2 because the actual terminal is 1 modulo 3.
In the shadow calculation the first backward magnitude is
(2^(a−1)+1)/3≤2^(a−2). For each subsequent backward step the
previous integer argument applies: at depth i≥1 the difference
is 2^(sum of last i letters−r−1) 3^(r−i)(x+1), even for i≤r.
For the final r right letters v use b=sum(v)−r−1. Again
z=2^b(x+1)−h≥2^b x, b≤B(ℓ). A shorter nonempty right path
is impossible by applying the same argument after omitting the
initial left ones. The empty path fails as y+1≥(9/8)(x+1).
If the last a>2, all n preceding shadow inputs exceed 1 (the
negative magnitude map fixes 1), so h(4/3)^n≤2^b. For
n≥3B(L) this is impossible. Hence a=2, and removing the shared
last step proves **exact equality** of fixed-lag successes before
and after this exit. This argument requires no height threshold.

The other first exits t≥2 with r≥2 admit the smaller source
(x−1)/2 following 1^(r−2),2,t−1 to the same endpoint, since
3^r c≡1 mod 4 and 3^(r−1)c≡3 mod 4. If r=1 and x>1, direct
descent already works.

### MC-4. An excluded family and a family that defeats every fixed lag [PROVED]

For x≡592 mod 729 and x≡3 mod 4 use

    x' = (512x−569)/729
       → [1,1,1,1,2,1] 4x+1 → [3] T(x).

The entry has P=128,H=729,C=697. The shadow h=3 takes letter 3
to 1, with b=2. The congruence gives a positive odd x'<x, and
3(4x+1)+1=4(3x+1) proves the last seam. Both paths can continue
identically forever. In particular take x=2^r−1, r≡279 mod 486,
r>0. The modular checks 2^279≡593, 2^486≡1 mod 729 suffice.
These have t=1, grow at every 1 cut, and at cut n=r−1 satisfy
q=0, U=2^(r−1)−1, W=3^(r−1)−1. The complete right path uses
six extra letters, with W'=W and U'<U. These prefixes survive
the finite #1108 PP-05 cover (their first 14 letters are 1).
The lag-six table contains no ancestor row here and no winning
lag-five row. This also beats every single-branch optimizer at
the initial cut of these Mersennes (RC-03). For L=6 the complete
stabilized table excludes 335 ancestor residues and precisely two
more, 273 and 592 mod 729, by negative shadows.

Conversely **x≡1 mod 3^L precludes a saving** at any growth cut or
the t=1 exit with r≥2, for any lag ≤L, even below the table threshold.
In the above factorization z≡z₀=2^(b+1)−h mod 3^ℓ and
2^b≤z₀<2^(b+1). The inverse u at z₀ is a positive odd integer p.
At z the source is p+λ(x−1), λ=2^(D+b)/3^ℓ. If p≥3 then
λ≥2^b p/z₀>1. If p=1 then z₀=1 by deterministic root dynamics,
b=0 and λ=(4/3)^ℓ≥1. Both cases contradict strict saving.
For example r=1+2·3^L gives x=2^r−1 in this class, by binomial
lifting of 4, with r odd and t=1. Every fixed-lag strategy restricted
to the initial run and its first exit therefore fails, even one
that rechecks every earlier cut. This does **not** rule out a
uniform lag for arbitrarily late cuts, or a successful adaptive lag.

**Next test.** After the first exit the left formal value is −1/2.
Append a specified second return, reduce its signed dyadic image,
and bound the time for reverse alternatives to regain odd integrality.
Test the classes r=1+2·3^L first. If a putative bounded-lag bank
fails there, exhibit the missed terminal and candidate in MC-1
before proposing a global lift. A second unrestricted return may
have unbounded signed carry, so MC-3 alone does not justify such a lift.

See [VALIDATION.md](VALIDATION.md) for pinned dependencies and reproduction.
