# PRINCIPIA TRANSPORTATIONIS MANTISSAE

## Fixed-origin mantissa Gamma, compulsory ternary-depth compensation, and exact return-language obstruction

2026-12-31 · exact additive child of #1242
(8b151fca8f86c8af3bb187bd870f91310a5faadc).
Use CV's signed two-pole rank machine, CT's carrier permutation
and dyadic/ternary rank apertures, IT finite phaseful Borwein forms,
native Gamma/primitive admittance, and PI-03 pressure theorem.
No prior source record replaced.

The source x is an odd primal J*0 atom, x=2r+1. Return section:
a positive pole followed by its positive burst, neutral switch,
negative burst, and neutral return. Each burst may be empty.
This is an authentic finite return map even at the root, where
the raw neutral pair is retained. We prove exact mantissa transport,
conditional real compensation and a compulsory compensation gate
for large new ternary depth. Universal fixed-origin real compensation
is not asserted; finite itinerary freedom and an exact fixed-point
repeat defect identify why that inference is not available.

## TM-01 — Exact return and native mantissa Gamma

Let h=v2(x+1)≥1, u=(x+1)/2^h positive odd, so

    x=2^h u−1, r+1=2^(h−1)u.

CV gives positive burst k=h−1, negative burst ℓ=g−1 with

    g=v2(3^h u−1)≥1.

The final odd endpoint x' and new chart (j,w) are

    x'=(3^h u−1)/2^g,  j=v2(x'+1),  w=(x'+1)/2^j.

The signed words and period are
+ repeated h−1, 0, − repeated g−1, 0;
microclock width h+g and h accelerated clocks with
a=(1,...,1,g+1), h−1 copies of 1.

The exact carry transport is

    2^(g+j) w = 3^h u + (2^g−1).

Thus mantissa Gamma (P_m,H_m,C_m) is
(2^(g+j), 3^h, 2^g−1). Original Gamma at this same
physical return is (2^(h+g), 3^h, 3^h−2^h):
2^(h+g)x'=3^h x+3^h−2^h.
Both are positive carries. Neither can be omitted.

This is a boundary gauge, not a second trajectory. If
Q_i=P_i/H_i is original cumulative clock scale and
J_i=mantissa cumulative scale, with initial h_0,

    J_i=2^(h_i−h_0)Q_i,
    J_i u_i=Q_i(x_i+1)/2^h_0,
    R_i=Q_i(x_i−1)/2=2^(h_0−1)J_i u_i−Q_i.

At each return the mantle coordinate B_i=J_i u_i increases
by exactly L_i=J_i(2^g−1)/3^h>0. The signed rank drive is
2^(h_0−1)L_i−(Q_(i+1)−Q_i).
This is the complete boundary-frame correction. It recovers
CV's activation minus discharge at every return. The positive
mantissa carry alone is not a rank-increase theorem, nor does
a decreasing integer rank mean the mantissa has decreased.

## TM-02 — Exact real compensation gate, native contraction

Write θ=Q_(i+1)/Q_i=2^(h+g)/3^h. At unit start scale the
activation, discharge and net signed rank change are

    G=1−(2/3)^(h−1),
    D=(2/3)^h(2^(g−1)−1),
    δ=G−D=1−θ/2−(2/3)^(h−1)/3.

Define c(h) as the least g≥1 satisfying

    2^(h+g)+2^h ≥ 2·3^h.

A return compensates its own real activation iff
δ≤0 iff g≥c(h). We have 1≤c(h)≤h: take g=h and use
4^h+2^h≥2·3^h, equality at h=1; for h≥3 already 4^h>2·3^h,
and h=2 is elementary. At h=1 every return compensates.

Every compensated return has θ≥2−(2/3)^h≥4/3.
Since R_(i+1)≤R_i, the actual rank contracts:

    r'≤(3/4)r.

Consequently if every return from some fixed chart compensates
until merger, the merger occurs by the least n with
3^n r<4^n (n=0 if r=0). This conditional logarithmic horizon
is exact as an inequality; no hypothesis that the actual
future satisfies it is hidden.

For failed compensation δ>0, θ<2−(2/3)^h<2. Exact transport
also gives

    w/u = (2^(h−j)/θ)(1+(2^g−1)/(3^h u)).

So on a failed return any decrease of binary depth j<h
forces strict mantissa growth w>u, with the stronger
w/u>2^(h−j−1). The failure has a precise tradeoff between
new observer depth and real mantissa size.

For example u=1, any odd h≥3 (varying positive origin
x=2^h−1) has g=1, j=1, w=(3^h+1)/4, and fails to
compensate. Proof: for odd h, 3^h≡3 mod8, so
v2(3^h−1)=1 and v2(3^h+1)=2. Collapse of dyadic depth
forces exponential mantle amplification even from primitive
mantissa 1. This is a moving-origin family, not an escape
orbit. The following h=1 return necessarily compensates.

## TM-03 — Ternary capacity debt and compulsory real compensation

Let d=v3(u), d'=v3(w), and C_m=2^g−1. Since division
by 2 does not alter ternary order,

    d'=v3(3^h u+C_m).

Put a=h+d, b=v3(C_m), m=min(a,b). Then

    d'=m+v3(3^h u/3^m+C_m/3^m).

The final increment is zero if a≠b; it is a genuine
signed-free additive resonance at equality, not a discarded
cofactor. All normalized terms, increment, and endpoint depth
are recorded. Exact order of C_m:

    b=0 (g odd); b=1+v3(g) (g even).

For the latter use 2^g=4^(g/2), with
v3(4^n−1)=1+v3(n) by the binomial lift from 4=1+3
(cubing increases order once; exponent coprime to 3
preserves the order). Equivalently, for any d_0≥1,

    3^d_0 | (2^g−1) iff 2·3^(d_0−1) | g.

Here modulo 3 gives the even constraint and the lift
gives the exact order. If d'>0, 3^min(h,d') divides both
3^h u and 2^(g+j)w. Therefore

    g is a multiple of 2·3^(min(h,d')−1).

If that lower bound is at least c(h), real compensation is
COMPULSORY and rank contracts by at least 3/4.
In particular d'≥h always forces compensation; this does
not require a statement about the next mantissa's origin
or about independent residues.

Conversely, a failed return has g<c(h)≤h. For h=1
there are no failed returns. For h≥2 we have
b<h (since g<h and 1+v3(g)<h when g even).
As a=h+d≥h, there is no resonance:

    d' = 0 (g odd), or 1+v3(g) (g even), strictly <h.

The new plus-rail primitive is p'=w/3^d', so it equals w
for odd g, and p'≥2w/(3g) for even g. The factor 2 uses
g even. In terms of native initial pair bound M_i,
x_i−1≤8M_i implies h≤floor(log2(8M_i+2)).
All actual primitive rails, initial M_i and endpoint
cofactors are preserved by the independent Gamma tape.

This is a genuinely compulsory local capacity tradeoff:
an uncompensated return cannot freely bury new mantle size
in the ternary prime depth. Enough new ternary depth forces
real discharge. The bound saturates at depth h, however.
For fixed h,g,j, if b<h every compatible u gives d'=b.
If b≥h, any d'≥h is constructible with the same dyadic
transition: choose u in its dyadic cylinder and additionally

    u ≡ 3^(d'−h)−C_m/3^h  (mod 3^(d'−h+1)).

The moduli are coprime and the CRT has positive odd lifts.
Thus arbitrarily deep resonance at fixed g is possible
across changing origins. It is incorrect to infer that
each extra ternary digit beyond h requires fresh extra
dyadic expenditure. These resonance controls are already
compensating, not nonterminal counterexamples to Collatz.

## TM-04 — Full transition and ternary target aperture

For any triple (h,g,j) of positive integers, the source
mantissa u has exactly one odd congruence class

    μ=(P_m−C_m)H_m^(−1) mod 2P_m.

Indeed P_m w=H_m u+C_m, and w odd iff this congruence holds.
For every positive odd u in it, w is positive odd and
3^h u−1=2^g(2^j w−1) proves exact g and next j.
Both return and target chart are forced; no spurious
fractional word. The canonical target is

    ν=(H_m μ+C_m)/P_m,  1≤ν<2H_m, ν odd.

The last bound follows μ<2P_m, C_m<P_m, so ν<2H_m+1.
The full aperture transport is

    u=μ+2P_m a,   w=ν+2H_m a,  a≥0.

For coherent finite consecutive triples, compose
P'=P1P2, H'=H1H2, C'=H2 C1+P1 C2. The fixed-source
cylinder is again the unique class
μ=(P'−C')H'^(-1) mod2P'. Endpoint integrality and oddness
force each intermediate chart, not just the last quotient:
reduce full congruence modulo 2P1, use P2 even, C2 odd,
H2 odd to get H1u+C1≡P1 mod2P1, divide, then induct.
Every finite coherent word therefore has positive
integer witnesses (indeed all positive odd lifts of μ).
At composition the canonical target ν<2H' follows
inductively: the first target of the total canonical
source lies below 2H1 P2; expressing it as the second
canonical source plus 2P2 a' gives a'<H1. Its target
lies below 2H2 H1. All target/source lifts are kept.

At a fixed origin u_0 over i returns, define the canonical
μ_i,ν_i from the cumulative mantle Gamma. Then

    u_0=μ_i+2P_i a_i,  u_i=ν_i+2H_i a_i.

The canonical source residues are coherent and nondecreasing;
the new lift purchase is μ_(i+1)−μ_i≥0.
In mantle rank coordinates the shared quotient again equals
the actual IT ternary aperture:

    (u_0−1)/2=(μ_i−1)/2+P_i a_i,
    (u_i−1)/2=(ν_i−1)/2+H_i a_i.

The phaseful ternary atom at depth log_3 H_i is 1 iff
a_i=0. Because each g+j≥2, P_i≥4^i; hence mantissa source
rank exhausts by ceil(bitlength((u_0−1)/2)/2) returns.
It leaves the canonical mantle residual and all original
Gamma carry. It is not a terminal horizon.

In exact receipts, 27 and 871 both exhaust their mantle
source lift at return 1, but attain root at returns 17 and
27 respectively. Their prescribed return horizons correspond
to the already known accelerated 41 and 65 clocks, not
newly forecast stopping times.

## TM-05 — Coherent language, ensemble mass, and fixed-origin boundary

For fixed initial h and odd mantle u with Haar residue measure,
the triple cylinder has conditional mass 2^(-(g+j)).
On this cylinder the output mantle is ν+2H a; the odd
multiplier H maps the lift a bijectively on Z_2. Thus
the output odd mantle is Haar conditional on that label.
Finite sequences factor exactly; summing both geometric
distributions gives 1 (the missing infinite valuation
hyperplanes have measure zero). For Haar odd source x the
initial h distribution is also 2^(-h), with conditional
odd mantle Haar. In this ENSEMBLE ONLY, h_i,g_i are
independent geometrics on the positive integers via the
coherent cylinders. No real positive-integer behavior
is inferred from Haar almost-everywhere claims.

Exact ensemble real-compensation mass is

    p=Σ_(h≥1) 2^(1−h−c(h)).

Truncation at h=24 with a rational tail enclosure gives
367986062773/549755813888 ≤ p ≤
367986095541/549755813888 (approximately 0.66936275).
The fraction of n labels all uncompensated in this ensemble
is (1−p)^n. This is not a deterministic source lifetime
or a bound on the set of all positive-integer exceptions.

In fact choose h=j=2, g=1 for bad and g=2 for good.
Every finite string of either label is realized by a
positive source using the cylinder construction, with
all residuals retained. There is no uniform finite bound
on the next compensated return based solely on a finite
local label language. The relevant nested source residues
must stabilize at one fixed positive source. Inverse-limit
compatibility alone is insufficient.

## TM-06 — Fixed-origin repeat horizon and exit from the simplest bad rail

For any nonempty chart-closed finite motif (same initial and
final h), let (P,H,C) be its exact mantle Gamma, a=v2(P).
At initial odd mantle u define fixed-point defect

    Δ=(P−H)u−C.

A whole motif is admissible iff 2P divides Δ.
At each repetition f(u)=(Hu+C)/P,

    Δ(f(u))=(H/P)Δ(u).

If Δ≠0, the exact number of consecutive copies is

    max(0, floor((v2(Δ)−1)/a)).

This follows from odd H and the endpoint odd condition;
the full intermediate word is forced by TM-04. No
valuation of a Collatz orbit is used. If Δ=0, the motif
is an actual positive cyclic fixed point in the chart,
not an unresolved node budget. For P≤H positive u and
positive C make Δ<0, so this cyclic case is impossible.
P>H requires the exact positive-integer divisibility
check; no general nonroot cycle exclusion.

A particularly nice compulsory exit is the smallest
bad return chart h=j=2,g=1:

    u'=(9u+1)/8,  u'+1=(9/8)(u+1).

If b=v2(u+1), exactly m=floor((b−1)/3) complete copies
can occur from that fixed u. The endpoint has
v=u_m=9^m(u+1)/8^m−1 and depth
b'=v2(v+1)=b−3m in {1,2,3}. The next return is forced:

| b' | next action |
|---|---|
| 1 | g≥2, compensated |
| 2 | g=1, uncompensated, but j=1 (next always-compensating chart) |
| 3 | g=1, uncompensated, but j≥3 (deeper chart) |

Proof by v=−1+2^b' m_odd, and v2(9v−1) and
v2(9v+1) determining respectively g and j+g in the
g=1 cases. Thus a fixed source cannot remain indefinitely
in the simplest uncompensating rail; after its exact
finite lifetime compensation or changed depth is forced.
It cannot settle the deeper chart regime. In any
hypothetical eventual all-bad itinerary, h=1 is forbidden
and h≥3 must occur infinitely often. Arbitrarily long
finite runs are realized by u=2^(3n+1)−1 (changing sources).

## TM-07 — Fixed-origin global real criterion and remaining proof

For a fixed return i, let the net signed transport to
return j be S_(i,j)=Σ_(i≤k<j) Q_k δ_k=R_j−R_i.
A finite negative pair is not a global proof; the exact
rank at the current origin and carry gauge must be retained.

If the root is attained, the tail of R is 0, hence for
every fixed i the limiting signed transport is −R_i≤0.
If a non-root cycle occurs, R_j→+∞ by positive Gamma
cycle carry and Q growth. If a hypothetical infinite
nonrepeat occurs, CT and PI-03's inherited harmonic
shell theorem give the strictly positive suffix
defect from CV-05:

    R_∞−R_i=Q_i+D_(i,∞)≥Q_i>0,

where D_(i,∞) here denotes raw discharge of the suffix
at the original source scale, not just reduced negative
mass. Return times give a cofinal subsequence of the
odd clocks, since each chart return uses finite h/g.

Consequently finite root merger is equivalent to
existence of some fixed i with liminf_(j→∞) S_(i,j)≤0,
or equivalently arbitrarily late return prefixes from
that same i with S_(i,j)≤0. On every root-free path in
these conditional cases a fixed return i eventually
has only strictly positive cumulative suffix transport.
The test is not whether individual compensated returns
recur infinitely often, but whether they overcome the
net activation from a fixed reference. Eventual all
compensated returns guarantee finite merger by TM-02;
root-free trajectories must have infinitely many failed
returns. Mere Haar frequency is insufficient because of
the changing Q scale and fixed-origin source condition.

For 27, through its 17 exact returns: 8 compensated,
9 failed, signed net −13. For 871, through its 27 exact
returns: 14 compensated, 13 failed, signed net −435.
These are exact finite observations (including terminal
cancellation), not a compensation-class bias theorem.
The full signed gauge, source/target mantle aperture,
primitive rails, torsion-depth resonance, raw micro
charges, original Gamma and phaseful J*0 forms are kept.

The native progress is a compulsory real compensation
gate for sufficient ternary replenishment, a precise
failure-to-compensation transport across charts, and
a repeat lifetime paid from a fixed source's dyadic
defect. The remaining load-bearing problem is to force
a cumulative nonpositive transport from one fixed
return, or to rule out a root-free path satisfying
all the real, dyadic and ternary constraints above.
This is not established by the finite word cylinders or
the fixed-point repeat cut. No claim of universal
Collatz proof, global stopping bound, or BBP endpoint.
