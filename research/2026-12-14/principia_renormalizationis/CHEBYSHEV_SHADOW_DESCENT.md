# PRINCIPIA DESCENSUS CHEBYSHEVII — source-height gap and shadow descent
## RN-68–74 | 2026-12-14 | PROVED LOCAL; universal source descent OPEN

Continuation of [RN-61–67](CHEBYSHEV_BOUNDARY_CAPTURE.md),
[RN-55–60](CYCLOTOMIC_BOUNDARY_RESOLUTION.md) and
[RN-46–54](ADELIC_BOUNDARY.md). Read AGENTS.md and the Main XXX
roadmap, [DG-122–127](../../2026-12-12/principia_diagonalis/CYCLOTOMIC_FELLOWSHIP.md)
(especially the inherited parity-cylinder distance and rational
shadow identity), [DG-128–134](../../2026-12-12/principia_diagonalis/CYCLOTOMIC_DECODER_RINGS.md)
and [RN-06](README.md) / [root witnesses](TERNARY_ROOTS.md).
This is the actual chronological phase, not the log-height FM
phase or a reference random orbit. We strengthen the prior
spectral-capture criterion into a constant HEIGHT-WEIGHTED gap and
a separate strict descent criterion for near misses. No new proof
of parity conjugacy, no priority claim, no physical interpretation.

### RN-68 — exact orientation-selected parity proximity

Let T be the shortened Collatz map on odd-denominator rationals,
T(x)=x/2 for even numerator, (3x+1)/2 otherwise. Positive integers
remain positive. Use the chronological binary phase theta(x)
and x_phase(x)=cos(2 pi theta(x)). For any positive integer u,
select the first-entry layer-one reference

    q(u)=4      if u is even;   theta(q)=1/6;
    q(u)=1/3    if u is odd;    theta(q)=5/6.

The two reference phases are conjugate, with the same Chebyshev
real node x_phase=1/2. The odd reference is fractional. The
orientation (actual parity) selects the correct candidate, rather
than arbitrarily taking the integral representative.

If u=4 then q=u and the first-entry test is exactly zero.
For u!=4 define

    r=v2(u-4)      if u even,
    r=v2(3u-1)     if u odd.

Both are finite and >=1. This is exactly the number of shared
initial chronological parity bits of u and q. Proof: while a
pair shares the next parity e, its difference is multiplied by
3^e/2, so its 2-adic valuation falls by one. After r steps the
difference is an odd 2-adic unit, and the next parities differ.
Since q is in Z[1/3], the factor 3 in the odd formula changes
no 2-adic valuation. This is the inherited parity-cylinder
isometry with this specific forced choice of reference.

Write delta=|theta(u)-theta(q)| in the same half circle, not
a wrapped/unoriented difference. The candidate's residual phase
after r>=1 ticks is 1/3 or 2/3 because it has entered the cycle.
The first r bits coincide but the next differs. Both are inside
the same length-2^-r binary cylinder, one on either side of
its midpoint, and the candidate is one-sixth of a cylinder
from the midpoint and at most two-thirds from an endpoint.
Consequently

    2^-r/6 <= delta <= (2/3)2^-r.                        (1)

This is a two-sided real phase estimate, stronger than one
sided finite-prefix capture, with constants fixed by the
terminal 01/10 geometry. It makes no termination assumption
for u: positive integer phase is defined, and is non-dyadic
since an eventually constant tape would decode to 0 or -1.

### RN-69 — constant height-weighted Chebyshev gap

Let E(u)=|2 x_phase(u)-1| be the layer-one residual. On the
chosen half circle define angle alpha in [0,pi] by folding
through cosine, so alpha_*=pi/3, |alpha-alpha_*|=2 pi delta.
The trigonometric identity

    E=4 sin((alpha+alpha_*)/2) |sin((alpha-alpha_*)/2)|

holds there; the first sine is >=1/2. The second is >=
|alpha-alpha_*|/pi by the elementary sine chord bound.
The global Lipschitz bound for 2cos alpha is 2, hence

    4 delta <= E <= 4 pi delta.

Together with (1),

    (2/3) 2^-r <= E(u) <= (8 pi/3)2^-r.                 (2)

Thus the Chebyshev residual is quantitatively equivalent to
the 2-adic distance to the ORIENTATION-SELECTED reference.
It measures the exact length of an authentic shadow, not
the physical distance between real arithmetic integers.

For u even, u!=4, we have 2^r<=|u-4|<=u (including u=2).
For u odd, 2^r<=3u-1<3u. Multiplying the lower bound
in (2) gives a universal constant gap:

    u E(u) >= 2/3   if u even and u!=4;
    u E(u) >= 2/9   if u odd.

Consequently, with no height-aperture or ring-degree constant,

    u |2 x_phase(u)-1| < 2/9    IMPLIES u=4.              (3)

The inequality is sufficient, not claimed sharp. It is an
exact calibration on the positive integer carrier; it fails
if one evaluates the fractional reference as a positive
integer or drops the height factor.

Apply to a fixed actual seed n and u=T^(m-1)(n). Chebyshev
doubling gives E(u)=|P_m(x_phase(n))|. Thus

    T^(m-1)(n) |P_m(x_phase(n))| < 2/9

certifies the original source entered the positive cycle
exactly at shortened time m (via 4->2). For n>2 already
positive, reaching the cycle must pass 4: the only other
localized inverse of 1 is 1/3, and the integer odd inverse
of 2 is 1 already on the cycle. Therefore the infimum of
this height-weighted residual over m>=1 is zero iff n
reaches 1; otherwise it is >=2/9. This is an equivalence,
not a global bound showing the infimum is zero. The
threshold is uniform only after retaining the actual
unbounded height u, not a uniform unweighted spectral gap.

### RN-70 — near misses have exact arithmetic shadow transport

For u!=4 write

    u=4+2^r k            (even),
    u=(1+2^r k)/3        (odd),

where k is an odd integer. If r>=2 then k>=1 (positive
u; in the even case a negative k would give u<=0).
The two reference histories have s odd activations in
their first r shortened ticks:

    s=floor((r-1)/2)   for 4, r>=1;
    s=1+floor(r/2)     for 1/3, r>=1.

The marked common parity prefix has slope 3^s/2^r. Hence
with t=T^r(q) in {1,2},

    T^r(u)=t+3^floor((r-1)/2) k     (even),
    T^r(u)=t+3^floor(r/2) k         (odd).                (4)

Here t for the odd reference is 1 at odd r, 2 at even r.
The nonzero integer discrepancy is EXACT, so it is not
a capture certificate at tick r. But it can be a genuine
strict descent certificate:

* Even u: r>=2 implies T^r(u)<u, since 3^floor((r-1)/2)
  <2^r and t<=2<4.
* Odd u: T^r(u)<u whenever
  (2^r-3^(floor(r/2)+1)) k>3t-1.
  This is automatic at r=5 and all r>=7. Check r=7:
  128-81=47>2; r=8:256-243=13>5; adding two to r
  scales the first power by four and the second by three,
  increasing the positive difference. At r=5 the difference
  is 5>2. The universal threshold r>=7 cannot be reduced
  to r>=6: u=107 has r=6, k=5, and T^6(u)=137>107.

From (2) the simple sufficient **unweighted** threshold

    E(u)<1/96

forces either exact capture (u=4) or r>=7, so there is a
finite strict LOWER-THAN-u actual chronological state.
This is weaker than termination but stronger than merely
requiring an exact spectral zero. Do not confuse local
descent of u with descent below the initial source n.

### RN-71 — the compression exponent and source-below gate

For r>=2 equation (4) gives the uniform bound

    T^r(u) <= 2+3u (sqrt(3)/2)^r.

Indeed k<=u/2^r for the even reference and k<3u/2^r
for the odd. Both exponents in (4) are <=r/2. Define

    gamma = 1-(log_2 3)/2 >0.

Then (sqrt(3)/2)^r=(2^-r)^gamma. This is a precise
arithmetic role for the binary/ternary compression exponent:
each bit of terminal-shadow agreement reduces the upper
real growth factor by 2^-gamma, with an additive endpoint
cost. From (2), 2^-r <= (3/2)E(u). Therefore

    T^r(u) <= 2+3u ((3/2) E(u))^gamma.                  (5)

For fixed source n>2 let u=T^j(n)>0. If u!=4, r>=2 and

    (n-2)^2 4^r > 9u² 3^r,                              (6)

then T^(j+r)(n)<n, a finite actual-source descent certificate.
This integer-only condition has no log/trig rounding. An
equivalent sufficient (not necessary) residual aperture
is E(u)<(2/3)*((n-2)/(3u))^(1/gamma), together with
r>=2 (enforce E(u)<1/96 if desired). This criterion pays
for the chronological growth from n to u rather than
silently using u as the original source.

If every positive odd ternary root had some actual prefix
satisfying either capture or (6), with strict descent to
a smaller POSITIVE INTEGER (not necessarily root), would
that prove Collatz? A direct strong induction over ALL
positive integer sources would suffice if the gate were
proved for all nontrivial sources, but a root-only gate
to a smaller ternary unit is NOT enough by itself: its
root representative may be larger. Retain RN-20's
root-only induction guard. The safe global targets are:
(a) this actual-source gate for every positive n>2;
(b) it plus a justified smaller root common-future
certificate for each root; or (c) exact capture for
every root. Each remains OPEN. This distinction avoids
smuggling a root-to-unit reduction into a root-only
height induction.

### RN-72 — hostile controls with actual sources, not just phase tapes

**Arbitrarily precise false closure on the root lane.** For any
r>=2 choose odd k in 1..17 solving 2^r k=-1 mod9, possible
because 2 is a unit and every class has an odd representative
in that range. Then u=(1+2^r k)/3 is positive odd divisible by
3, v2(3u-1)=r. By (2) its unweighted residual tends to zero
along the family, despite NO capture at that ring. By (3)
height-weighted gap persists; by (4) strong local descent
occurs for r>=7. These controls do not assume the eventual
fate of arbitrary members. They have no claim to falsify
Collatz.

**Unbounded wait for the deep-aperture event.** For any even
k>=4 the positive ternary root n=2^k-1 has
T^j(n)=3^j 2^(k-j)-1 for 0<=j<=k-3. Each is -1 mod8,
so v2(3 T^j(n)-1)=2; the deep near-miss gate never fires
there and E>=1/6 by (2). This recovers the Mersenne
obstruction (RN-06/21) in the actual Chebyshev coordinate.
No uniform bounded waiting time for this gate is possible.

**Actual 27/31 test.** Both encounter u=2308 with r=8
(after shortened clocks 46 and 43 respectively); the
eight-step shadow lands at 244. This is strict local
descent, but 244>27 and 244>31, so it is NOT an
initial-source descent certificate. Their later literal
arrival at 4 is certified by full replay, not by the
earlier near miss. This directly separates local
descent, source-below descent, and capture.

### RN-73 — aperture reference counts, and the transfer obstruction

At binary aperture b, for each parity class e and r in
1..b, the congruence u=4 mod2^r (even) or 3u=1 mod2^r
(odd) selects exactly 2^(b-r) of the 2^(b-1) residues:
there is one odd/even residue class at resolution r.
Thus under a declared Haar-on-parity reference,
Pr(deep agreement >=r)=2^(1-r). The exact point u=4
has Haar mass zero. This is an arithmetic cylinder count,
not the law of the forward orbit of a fixed n. No
transfer from this resource count to actual gate
recurrence is proved. RN-72 explicitly defeats a
uniform bounded-time source recurrence claim.

The global selected-source research target is therefore
a joint **growth/deep-agreement** estimate, not separate
marginal spectral equidistribution. An arbitrary deep
near-miss can be defeated by a sufficiently high u/n;
a source-height bound or a marked common-future descent
must pay that amplification. Exact expression (6)
provides the correct discriminating observable to test.

### RN-74 — verdict / handoff

SURVIVES (PROVED LOCAL): orientation-specific layer-one
Chebyshev residual is bi-comparable to binary distance;
the actual height-weighted residual has a constant gap;
a deep false shadow yields a strict chronological
contraction with exponent gamma and explicit source-below
gate. REFUTED: unweighted arbitrarily small residual
implies equality, r>=6 always descends, or bounded
waiting and local-only descent imply original-source
coverage (RN-72 literal controls). Do not infer a
global source theorem from reference occurrence counts
or an equivalence written in the phase chart.

Next work: prove selected positive source growth versus
the actual r-depth satisfies (6) at some finite prefix,
or use the other validated common-future gates with
strict smaller compatible sources. Keep source height,
three clocks, and affine replay attached. The charge
transfer is now a quantified target with rejectable
controls, not an unexplained appeal to coherence.

Run python3 cheb_shadow_descent_probe.py; see
CHEBYSHEV_SHADOW_RECEIPT.md. Global Collatz remains OPEN.
