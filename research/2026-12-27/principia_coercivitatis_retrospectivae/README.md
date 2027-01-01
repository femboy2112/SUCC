# PRINCIPIA COERCIVITATIS RETROSPECTIVAE
## Complete finite waiting-time certificates, quaternary discharge, totient jets and Gamma/zeta obstruction signatures

Research-only child of PRINCIPIA RATIFICATIONIS RETROSPECTIVAE (#1139,
fb8e77472973e054a968cf3d548f0579e06d6884). Ascensio main remains
52ae61d28721afcf42dc6316aaab008d1ef2da91. User's b*2^a-1 maximal rail
and 4j+1 decomposition are explicitly retained. This is an exact
finite advance and a global dependency cut, not a Collatz proof.

## Hole contract

Domain: positive odd x=2m+1, m>=0, accelerated T(x)=oddpart(3x+1),
root x=1. In index notation S(m)=(T(2m+1)-1)/2.
All arrows in a history follow this map; co-terminal relations are
identifications after lawful paths, not extra forward edges.

For m>0 let W(m) be the least n>=1 with S^n(m)=S^b(z) for some
0<=z<m and 0<=b<=n, or infinity. Target: W(m)<infinity for every
m>0. Current verdict: OPEN. This is equivalent to Collatz, since
root arrival gives a witness b=0, and strict descent of source via
co-terminal relations gives induction. No novelty claimed merely
for the equivalence. The actual progress is complete finite
witness optimization without arbitrary alternate-valuation caps,
exact lower bounds on W, a complete one-step quaternary inverse
cut, and an explicit Gamma coercivity/resolvent formulation.
A sufficient missing estimate is a source-dependent bound on the
positive Gamma-filtered survival tape growing in time one degree
less than the full survivor tape. Neither finite report inversion
nor analytic continuation establishes this bound. It excludes both
cycle and divergence if proved. Counterprobes: all-1 rails, arbitrary
b, the missing third discharge branch, source-dependent long waits,
integer 3x+5 fixed points, source/word/terminal mutations. Fresh
holdout B=4096 beyond the earlier B=1000 receipt.
The next lamp is a bound on repeated rank debt from the same
source across successive rail discharges (not a per-window reset).
See claims ledger for scopes.

## 1. Complete maximal rail and its exact discharge

Each positive odd x is uniquely x=b*2^a-1, b odd positive, a>=1,
a=v2(x+1). Under the a_i=1 branch, T(x)+1=3(x+1)/2.
For 0<=j<=a-1,

    T^j(x)=b*2^(a-j)*3^j-1.

At j<a-1 the current x+1 remains divisible by 4, giving valuation
v2(3x+1)=1; at j=a-1 the current x+1 has v2=1, so the next
valuation is >=2. Exactly a-1 successive 1 valuations occur.
The coefficient b is invariant on this rail. The terminal rail
state y=2b*3^(a-1)-1 satisfies y=4j+1. The exact discharge is

    d=b*3^a-1, r=v2(d)>=1,
    A=v2(3y+1)=1+r, T(y)=d/2^r.

This holds even for root a=b=1, where the rail has length zero.
For fixed a, arbitrary r>=1 occurs on appropriate odd b:
b*3^a == 1+2^r (mod 2^(r+1)); inversion of the odd 3^a is legal.
This is not a bound on b for a fixed source.

The partition of 4j+1 is exhaustive:
- j=2k: x=8k+1, T(x)=6k+1 (valuation 2).
- j=4k+3: x=16k+13, T(x)=6k+5 (valuation 3).
- j=4k+1: x=16k+5, T(x)=oddpart(3k+1) (valuation >=4).

The last two branches have the stronger *co-terminal* identity

    T(4j+1)=T(j), j odd.

It is not a forward edge x->j. Example 13 and 3 both reach 5.
The third branch is essential: 5 and 1 both reach 1.
Thus the user's suggested 4(4k+3)+1 -> 4k+3 is lawful in the
retrospective quotient, even though not a literal successor.
For j even there is no odd source j, and that shortcut is invalid.

Repeat the quaternary cut Q(x)=(x-1)/4 whenever v2(3x+1)>=3.
Each reduces the valuation by 2 and preserves the same forward
terminal. For A=v2(3y+1), let h=floor((A-1)/2), A_min=A-2h in {1,2}.
The unique smallest positive odd immediate ancestor of T(y) is

    y_min=(2^A_min T(y)-1)/3
         =(y-(4^h-1)/3)/4^h.

Proof: any odd positive predecessor of the same odd d' must satisfy
3u+1=2^v d'; integrality requires a fixed parity of v modulo 2
(since d' is a unit mod 3), and u strictly grows with v. Minimal
positive v of the correct parity equals A_min. The displayed
formula also follows by iterating the affine quaternary map.

For the original rail source x=b*2^a-1, the end-of-rail witness
y_min<x is equivalent to

    b*3^a-1 < 4^h (3*b*2^(a-1)-1).

It compares original source, not just the enlarged rail endpoint.
When true, the marked a-step rail+discharge and the one-turn
alternative certify the strict source relation, with W(x)<=a.
No claim that this inequality holds at every rail discharge:
e.g. a large valuation-one run and shallow discharge can defeat it.
Code uses native PP replay plus exact signed Talisman seam.

## 2. Maximal-growth waiting-time obstruction

For all positive odd u,

    T(u)+1 <= (3/2)(u+1),

with equality precisely valuation 1. Proof: T(u) <= (3u+1)/2;
equality iff exact valuation 1. By induction any legal path
of length j from u is bounded by (3/2)^j(u+1)-1. Hence for
x=b*2^a-1 and n<=a-1, the source x saturates this envelope.
Every smaller positive odd v<x and every b'<=n has

    T^b'(v)+1 <= (3/2)^b'(v+1) < (3/2)^n(x+1)
               = T^n(x)+1.

No smaller-source co-terminal certificate of alternate depth <=n
exists on this rail, regardless of valuation cap, ports or Gamma
shape. Thus W(m)>=a for m=(x-1)/2>0. For window B>=1,

    max_(1<=m<=B) W(m) >= floor(log2(B+1))+1,

using m=2^k-1. Source-independent waiting ceiling is refuted,
not pointwise finiteness. Same argument covers the whole b-family.

Exact necessary endpoint deficit: for n>=1 define
D_n=3^n(x+1)-2^n(T^n(x)+1). D_n>=0, and any smaller-source
co-terminal witness with alternate length <=n requires
D_n>=2*3^n, because v<=x-2. This is necessary, not sufficient.
It is zero along the entire maximal rail. A fresh discriminating
obligation is linking consecutive discharges to original-source
deficit, without rebasing the source bound after every rail.

## 3. Complete finite waiting-time algorithm

At a fixed source bound B (indices), every possible smaller source
is within [0,B], so no artificial cap on alternative valuations is
needed. Independently, a backwards search with target odd y at
time j, and sources bounded by 2B+1, need only consider

    2^v*y <= 3*floor((2B+2)*3^(j-1)/2^(j-1))-2.

Test v>=1, divisibility of (2^v*y-1) by 3, positivity and oddness,
and recurse. All legal predecessors are covered: the previous
source has the indicated maximal-growth upper bound. This prunes
impossible candidate paths without assuming global termination.
Retain the valuation word; run literal replay. No arbitrary
valuation cap is selected.

For all m<=B simultaneously one can instead stream exact forward
histories of every source 0..B, *including states outside B*.
At chronological layer n, let the endpoint bank store the least
source z which has visited each endpoint y at some depth b<=n,
keeping its actual path and b. Update the bank on the whole layer
before testing current endpoints; a hit iff z<m. Hence the first
hit computes exactly W(m) if W(m)<=cap, otherwise censors it.
All co-terminal certificates are native PP words and independent
zero signed Talisman seam plus full literal replay. This differs
from the old arbitrary bounded inverse word bank; the time cap
remains explicit. Only one actually used certificate per first hit
is retained. Unresolved means censored, not a counterexample.

### Optimal triangular cost

Choosing just a first-hit relation can connect to an unresolved
smaller source. Keep all legal co-terminal possibilities instead,
in source-increasing dynamic programming. Starting p(0)=0, for m
choose the minimum over earlier **certified** z, all 1<=a<=cap,
0<=b<=a, S^a(m)=S^b(z), of

    p(m)=a+max(0,p(z)-b).

If empty, leave m unresolved. The bank for each y,b keeps the
smallest residual max(0,p(z)-b) from a certified source, plus z,
word. This is sufficient because the future cost is a plus that
residual. By induction the algorithm is complete for this bounded
triangular grammar, not for arbitrary cycles in a presentation.
It chooses the minimal certified exponent using the full bank.

Moreover every p(m) returned by this optimization equals the
actual first odd-step hitting time of root. Induct: p(z) exact
by lower-source induction. If common terminal y is nonroot,
remaining time equals p(z)-b and gives the exact time from m.
If y is root, actual time <=a, and direct root certificate at
that earlier time is available because a<=cap. Thus the minimum
cannot overestimate or underestimate. The root remains fixed.
Every reported optimal power is checked by literal arrival AND
nonarrival one turn earlier. Source-relative Laurent annihilation
follows from these certificates, with no graph-boundary erasure.
Unbounded cofinality remains the missing theorem.

## 4. Native Gamma waiting-time coercivity

Use censored first-witness survival u_j=1 if j<W(m), else 0.
For positive integer shape s and native causal Gamma at rho=1,

    (G_s u)_N = sum_{j=0}^N binom(N-j+s-1,s-1) u_j
              = binom(N+s,s) - 1_{W<=N} binom(N-W+s,s).

Derive by finite telescoping binomial identity. If W is still
unobserved through N the complete expression is the first binomial,
not evidence of W=infinity. The same formula holds if W=infinity.
When finite W<=N,

    0 <= (G_s u)_N / binom(N+s,s) <= s W/(N+1),

by 1-product(1-W/(N+i)) <= sum W/(N+i), i=1..s.
Before the first witness ratio exactly 1. This quantifies the
cost of persistent chronological survival on a common basis.
Rational native finite Gamma order remains invertible, but we use
integer s here to obtain polynomial exact inequalities.

**Conditional coercivity:** If independently from the source
geometry one establishes for fixed m some finite K(m) and s>=1

    (G_s u)_N <= K(m) (N+1)^(s-1)  for every N>=0,

then before W, binom(N+s,s)>=(N+1)^s/s!, so N+1<=s!*K(m).
Thus W(m)<=floor(s!*K(m)). (Apply to N=W-1 if finite, or any
larger N if infinite.) A finite K for every m proves cofinal
annihilation via source descent. Conversely finite W gives such
a bound (from the previous ratio or direct sum), so the existence
of K is equivalent in strength; deriving it independently is the
load-bearing new lamp, not obtained by algebraic Gamma inversion.
In particular one cannot estimate K from already observed halting
records and promote it to a universal causal bound.

## 5. Totient signs and algebraic classification

The alternating jet sign is literally an order-two Ramanujan sum.
For q>=1 and integer n let c_q(n)=sum_(1<=h<=q,gcd(h,q)=1)
exp(2*pi*i*h*n/q). Inclusion-exclusion using the Moebius function
gives c_q(n)=sum_(d|gcd(q,n)) d*mu(q/d); equivalently for
g=gcd(q,n), c_q(n)=mu(q/g)*phi(q)/phi(q/g).
The equivalence follows by factoring over prime powers (both
sides multiplicative in q); at p^r the sum is phi(p^r) if
p^r|n, -p^(r-1) if v_p(n)=r-1, else zero.
In particular

    (-1)^(k-j) = c_2(k-j)
               = 2*1_{2|(k-j)} - 1.

Thus the native retrospective jets admit a totient formulation
without changing their coefficients, valuations, or carry.
Higher q are different readouts, not automatically equivalent.

Let R=Z[t,t^-1], O be #1139 root-relative localization, and
consider R[e_m]. There are precisely three cyclic module types:

    eventual root:     0;
    eventual nonroot period d: R/(t^d-1);
    injective nonroot forward orbit: R.

Proof: any non-root repeated state produces eventual periodicity.
A Laurent relation can be multiplied to a polynomial and pushed
far enough forward in M. For injective orbits the shifted basis
vectors are distinct, hence no nonzero polynomial kills them.
For eventual period d, the coefficients combine in d disjoint
residue classes after transient; the relation vanishes iff the
remainder mod t^d-1 vanishes. For root the generator dies.
This is classification, not proof the nonroot types are absent.
Periodic rank d is sum_(q|d) phi(q) via primitive-root partition;
over Q/C, t^d-1 splits into cyclotomic pieces. Infinite free
R has no annihilator and is not a periodic spectrum. Finite
complex shift observations cannot replace this faithful module.

## 6. Where Gamma and zeta actually hide

Choose a mathematical return readout on the cyclic module:
zero if root class zero; otherwise chi(n)=1 if t^n[e_m]=[e_m],
else zero (n>=1). In periodic case chi(n)=1_{d|n}; for injective
survivor no positive n returns. This is a colimit-level readout;
an unobserved equality of classes is not an acquired finite port.

For Re(s)>1 the Dirichlet return readout is

    Z_return(s)=sum_(n>=1) chi(n)/n^s
               = d^(-s) zeta(s) (nonroot period d)
               = 0 (root or injective escape).

Equivalently, for u>0 the return heat kernel is
sum chi(n)e^(-nu)=1/(exp(d*u)-1) in periodic case. Termwise
integration for Re(s)>1, justified by absolute convergence and
the Gamma integral, gives

    integral_0^infty u^(s-1)/(exp(d*u)-1) du
        = Gamma(s) d^(-s) zeta(s).

No analytic continuation is needed. The divergent arm is
not detected by returns alone. An independent *survival* readout
uses 1_{S^n(m)!=0}, n>=1. Its Dirichlet series is finite for
root arrival, zeta(s) for either persistent arm. As s->1+,
(s-1) times this series tends to 0 or 1, respectively (integral
comparison of sum n^-s with integral_1^infty x^-s).
This is a precise pole criterion, not an independent proof of
termination; it encodes the unknown infinite survival predicate.
These are not Euler products for a new Collatz L-function or a
claim about zeta's complex zero positions.

**Adversarial integer control.** Accelerated 3x+5 on odd positive
integers fixes both 1 and 5. Relative to root 1 the genuine
integer x=5 supports R/(t-1), return zeta(s) and the exact
Gamma*zeta heat integral. Gamma(n)=(n-1)! at positive n,
and zeta(n) finite for n>=2. Analytic continuation of a function
does not change the carrier's integer source. Hence the proposed
inference "Gamma/zeta inside a counterexample implies not an
integer" is refuted as a general structural argument. A genuine
Collatz-specific arithmetic estimate must distinguish that
control while respecting +1 carry. No nonroot Collatz example
asserted here.

## 7. Finite exact receipts

The predecessor search needs no chosen valuation limit; the complete
bank needs only source and chronological depth limits. At B=1000,
cap=12 there are exactly 970 first-hit sources (old exponent-capped
bank found 954); optimal triangular certification gives 914 roots
versus 589 using only the selected first/minimum-source relations.
At B=4096 cap=12, 3973 first-hit sources and 3758 optimal certified
roots. At cap=60 all 4096 have first-hit certificates (largest
wait 51), and actual maximum odd-step arrival time 96. These are
finite local records, not a numerical verification record.
The receipt and tests contain independent literal replay and the
inverse bank is contrasted against exhaustive small source runs.

The next dependency cut is a **source-relative estimate on repeated
maximal rail + quaternary discharge episodes** strong enough to
supply the Gamma survival coefficient bound, or prove that some
finite episode has a valid original-source strict co-terminal cut.
Do not reset the original source, forget marks, mistake a shortest
immediate inverse for a shortest multi-turn inverse, or promote a
finite spectral signature to global coercivity.
