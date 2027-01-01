# PRINCIPIA EXHAUSTIONIS CONGRUENTIARUM
## Native long-lag cylinder factorization, late-fiber exhaustion and the fixed-origin obstruction

Talisman round 23; direct child of RO (#1187). The proof target remains
the authentic original-zero BBP tape. No replacement of the source,
randomization of the actual observer, erasure of signed taps or
unpaid reset is authorized. OT-08 remains OPEN.

**Inherited data.** Write
```
r(n) = 4/(8n-7) - 2/(8n-4) - 1/(8n-3) - 1/(8n-2)
     = (120n²-89n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)]
U_0=0, U_n=16 U_(n-1)+r(n)
D_n=lcm_{j<=n} denom(r(j)), a_n=D_n U_n
T(n)=sum_{j>=1} 16^-j r(n+j), X_n=U_n+T(n)=16^(n-1) pi.
```
The BBP identity is inherited. D_n is odd, a_n is UNWRAPPED.
On epoch [B,2B), B=2^m, L=2^floor(9m/20),
K=C0 2^ceil(2m/5), fixed positive C0, M=16^h least such power
>=2K. Thus M~B^(2/5), L~B^(9/20), L/M~B^(1/20)
(with bounded rounding factors). At n, Q_n=floor(M U_n),
R_n=M a_n-D_n Q_n, w_n=Q_n mod M. RO-02 gives the exact
lag congruence retaining the ordered force segment:
```
F_(n,d)=sum_{j=1..d} 16^(d-j) r(n+j)
Q_(n+d)-Q_n=(16^d-1)Q_n+floor(16^d R_n/D_n+M F_(n,d)).
```
Its divisibility by M is precisely w_n=w_(n+d).
For H=O(log B), the ordered long pair census Z_B, normalized
by M/(BL), must be B^o(1) (RO-R). Diagonal and short contribution
is at most M(1+2H)/L=o(1). RO-R is equivalent to CC-R and
suffices for RC-06/CP-03/OT-08, not automatically necessary for OT-08.

### EC-01 (PROVED) — separated readout factorization, no erased affine carry

For any real offsets b_j, at distinct ages t_j>=0, define
f_j(x)=floor(M(16^t_j x+b_j)) mod M, x in R/Z.
The offsets can be entire raw native U_(B+t_j), or any
translated Gamma segment. Assume t_(j+1)-t_j >= h.
Then the joint readout pushes normalized Haar to the uniform
product on (Z/M)^v, EXACTLY, for any prescribed label tuple.

Proof. At the earliest clock, push Haar under x->16^t_1 x.
Each prescribed earliest label occupies one circular interval of
length 1/M, shifted by b_1. The product of all subsequent label
indicators, as a function of this new phase, has period
16^-(t_2-t_1). The earlier interval consists of an integer number
16^(t_2-t_1)/M of these periods, even when it crosses the seam.
Integrating the product over the interval multiplies its full-circle
mean by 1/M. Iterate. Half-open endpoints have zero Haar weight;
they will be counted exactly in the finite arithmetic projection below.
No offset is removed from the observation. No independence asserted
for overlapping clocks: at M=256, ages 0,1, zero offsets, the label
tuple (0,255) is impossible. Tested as a mutation.

Let G=(V,E) be any undirected equality graph on these separated
clocks (loops and repeated edges harmless). Joint edge equalities
are precisely the pullback of the diagonals; each connected
component has one free label, hence
```
P(all edge equalities) = M^(-(v-c(G))) = M^(-rank G).     (EC-1)
```
Cycles do not pay an additional rank. The family is projective:
restriction to subsets deletes coordinates, and a union of edge
constraints corresponds to intersection of their diagonal pullbacks.
The universal construction is the equalizer of the endpoint maps
on the product readout, not a claim that all reports have one
witnessed original-zero history. This is a native measurable
factorization of the observer algebra without an independence
assumption. It is not a functor to Langlands representations.

### EC-02 (PROVED) — exact finite congruence census and localized discrepancy

At B choose ANY E|D_B, S=D_B/E (odd), and coset z=z0 mod E
of historical offsets. With phase x=z/D_B there are S points
x=z0/D_B+j/S modulo 1. Give each its own unwrapped entry
U_B+x and transport EXACTLY by native Gamma.
The later unwrapped state is U_(B+t)+16^t x; substitute
this in RO-5, not a new independently sampled orbit.

For a finite set of readouts, partition [0,1) by 0, 1 and
every internal solution M(16^t x+b_t) in Z. On each half-open
atom [a,b) all words, all graph events, and all occupancies
are constant, including at its left endpoint. With
sigma=(z0/D_B) mod (1/S), the exact number of candidates
in that atom is
```
N_[a,b) = ceil(S(b-sigma))-ceil(S(a-sigma)).
```
This is an exact integer congruence sieve (no quadrature).
For any Boolean event, sum over the accepted atoms; absolute
error between normalized count and Haar probability is at most
number of atoms/S. Endpoint conventions are essential; the
implementation enumerates atoms for small calibrated cases,
and uses analytic bounds rather than pretending to enumerate
the astronomically large native cylinder partition.

**Cell rebasing.** Start any cell at age i. Since gcd(S,16)=1,
16^i permutes the grid indices modulo S and transports the shift
to a new grid shift. Local ages are now 0,...,L-1, with the actual
raw offsets still present. The number of atoms for all L clocks
is at most A_L=1+M(16^L-1)/15. This uses only the local readout
length, NOT the total epoch age. Uniform in the coset, offsets,
cell location and event. For the full epoch can union-bound any
cell event with error at most (B/L) A_L/S. No cross-cell
independence on a finite fiber is being smuggled in.

In particular on any separated graph within a cell the exact
congruence proportion differs from M^-rank by <= A_L/S.
More sharply use its own first-to-last span and count only its
readout cuts. Quantitative local-to-global realization on a
single S-grid, not a count of possible independent prime reports.

### EC-03 (PROVED) — exponential rarity of excessive long-lag congestion

Partition each chronological cell by local ages modulo h.
There are at most h classes, each containing at most
s=ceil(L/h) clocks separated by h. Fix a bin w. Its occupancy
in a class >=t implies some t-element subset all take label w.
EC-01 + union bound gives at most binom(s,t)/M^t, zero if t>s.
Apply to every cell, class and bin. Define
```
t = max(1,ceil(4s/M))
p_B = min(1,(B/L) h M binom(s,t) / M^t)
q_B = M h(t-1)/L
delta_B(S) = (B/L) A_L/S.
```
If no bad occupancy event occurs, each bin of each whole
cell has <=h(t-1) visits. With N_(J,w) the actual raw word
counts, sum_w N_(J,w)^2 <= h(t-1)L. Consequently
```
P_grid[ M/(BL) sum_(J,w) N_(J,w)^2 > q_B ]
   <= min(1, p_B+delta_B(S)).                          (EC-2)
```
In particular this holds for the smaller normalized ordered
long-lag count. q_B <=4+O(h/L) (use t-1<4s/M and hs<=L+h).
For the asymptotic atlas s/M ~ B^(1/20)/log B -> infinity.
Since binom(s,t)<= (e s/t)^t, p_B <= polynomial(B) (e/4)^t
= exp(-Omega(B^(1/20)/log B)). For any fixed delta>0 and
log S >= (log 16+delta)L, delta_B(S) <= exp(-Omega(L)).
Thus an O(1) long-lag charge holds for all but a superpolynomially
small fraction of EVERY such congruence fiber. This is stronger
than a second/fourth moment at a fixed aperture and works all the
way down the refinement tower until the LOCAL reserve test fails.
The actual finite threshold can be vacuous: for modest B, M>L
and t=1, p_B=1. Do not interpret it as a finite concentration
certificate or fit exponents to the measured epochs.

Native specialization: the inherited TR-04/CO-05 PNT-AP reserve
with b=floor(B/8), Q supported on the Talisman 1 mod 8 bank, and
P the product of ALL p=5 mod 8 in (7B,8B], gives
E=lcm(Q,D_b,P), log S >=(3+o(1))B.
All late leading p-primary anchors and bank/early residues are
thus fixed in the selected coset. In EC-2 the localized
discrepancy is exp(-(3+o(1))B) since L=o(B). Even larger E
is permitted whenever the displayed finite S condition holds.
No unproved prime distribution in shrinking intervals used.
For exact finite S use the symbolic bound, not an asymptotic
estimate. For Haar alone take one fixed initial real translation y,
so the phase at B is 16^B y and Haar stays Haar. The dyadic
exceptional probabilities are summable; Borel-Cantelli yields
almost-every-origin exhaustion, not the distinguished zero point.

### EC-03b (PROVED) — exact long-lag expectation and global variance decay

Assume H>=h, H<L, and let F=M/(BL)*Z_B (both ordered
orientations). Each unordered long edge has Haar collision
probability exactly 1/M. The number of such edges is
N=(B/L)(L-H-1)(L-H)/2, so
```
mu = E_Haar F = (L-H-1)(L-H)/L² -> 1.              (EC-3)
|E_grid F - mu| <= M A_L / S.
```
For the finite estimate rebase each cell, use its common
partition discrepancy for the nonnegative cell charge
bounded by L²; sum the cells with their declared
normalization. In particular no useless finite occupancy
threshold is needed to get the exact mean law.

For two distinct unordered edges whose distinct endpoints
are h-separated, the combined graph has rank two, even if
they share one vertex. Their indicators have zero covariance.
For an upper bound, mark all pairs of edges with some endpoints
at distance <h (including equal); for each first edge the
second edge has at most 2(2h-1)(L-1) choices, by the two
endpoints, nearby clocks and the within-cell incident edges.
This overcounts all possible nonzero covariance, including
the variance diagonal. Each covariance is <=1/M since the
marginals are 1/M. With N<=BL/2 and the factor (2M/(BL))²,
```
Var_Haar(F) <= 8 M h / B.                           (EC-4)
```
For h=1 all distinct edges really are pairwise independent,
so the exact variance is (2M/(BL))² N (1/M)(1-1/M).
For h>1 use the explicit upper bound, not pairwise independence
at overlapping clocks.

To transport the entire variance (not just its cell mean)
use the full epoch atom bound A_B=1+M(16^B-1)/15.
Since (F-mu)²<=M² on every atom, the exact grid comparison
gives
```
E_grid[(F-mu)²] <= 8Mh/B + M² A_B/S.                (EC-5)
```
This step DOES pay the whole epoch: do not use the shorter
local discrepancy for a nonlinear cross-cell event.
For the CO-05 anchored grid log S >= (3+o(1))B > B log16,
the last term decays exponentially. Thus F tends to one
in conditional L², uniformly in each anchored coset, at
rate O(B^-3/5 log B) in squared deviation; by Chebyshev,
deviations B^-gamma are rare for every gamma<3/10.
At sufficiently refined smaller fibers EC-2 and EC-3 still
apply when S dominates the local mesh, even when EC-5 is
unavailable. All conclusions are conditioned distributions,
not evaluation at the actual section.

In both fresh finite epochs L=32,H=2, mu=435/512 =
0.849609375, regardless of affine shifts. The authentic
finite long charges lie below but near that exact expectation;
the hostile lock lies at M*mu=435/2. This is an exact
benchmark, not a fitted normality prediction.

### EC-04 (PROVED / REFUTED) — same-force exact maximal raw lock, all seam carries

For the above native coarse/late-anchored fiber, construct
x=j/S (nonzero mod 1) such that
```
0 < X_B+x-k <= eps_B := r(2B)/(64*16^(B-1))
```
for an integer k. For large B, r(2B)~15/(256 B²), and eps_B >> 1/S by CO-05. More directly
take any rational enclosure of X_B of width <=eps_B/4 and
round its lower endpoint to k+eps_B/2 on the S-grid; if
the offset is zero, move one grid unit. For 8/S<=eps_B,
the whole shifted interval remains strictly positive and
<=eps_B. Such a bracket is obtained from the positive
native tail at descendant age B+8 (or refined); proof uses
the explicit force bound, not digits of pi as free inputs.

For n=B,...,2B-1,
```
0 < 16^(n-B)(X_B+x-k) <= r(2B)/64
T(n) >= r(n+1)/16 >= r(2B)/16
U'_n - 16^(n-B)k = 16^(n-B)(X_B+x-k)-T(n).
```
Since T(n)<=r(B+1)/15 and M T(n)=o(1), the last line is
strictly in (-1/M,0). Hence every raw word is M-1. Every
completed word is 0, with completion quotient carry precisely
+1 at EACH clock. The complete raw word-square charge is M,
and the long-lag charge is M*(1-O((1+H)/L)), divergent at
order B^(2/5). This is an explicit maximal-congestion control,
not just a large spectral amplitude. It preserves all EXACT
later force steps and every anchored congruence but changes
the B-entry; a genuine original-zero Gamma history cannot
reach that entry. It also preserves the integer/odd marks
relative to its declared offset, not the original full winding.

Same-force comparison on a single cell needs only local
reserve S >> 16^L times a polynomial: rebasing permutes the
grid, so the same rounding works at that cell. Such a local
lock is not a global counterexample; its maximum normalized
contribution is M L/B = O(B^-3/20), which tends to zero.
This supplies an explicit limit to upgrading any one-cell
obstruction into global RO-R failure.

There are in fact many such locks: the set of X_B+x modulo 1
in [eps_B/4,eps_B/2) has length eps_B/4. Its exact grid
count differs from S eps_B/4 by at most one (and exclude at
most one zero offset). Thus in the coarse anchored native fiber
at least S eps_B/4-2 points have full raw charge M and all
completion seams +1. The exceptional fraction is at least
eps_B/4-2/S, exponentially small in B but nonzero. This places
a quantitative lower boundary on any attempted uniform
evaluation bound built only from the grid and local anchors.

EC-2 and EC-04 coexist: the anchors are compatible with
both extremely rare maximal congestion and overwhelmingly
good candidates. The original-zero point is one member,
not a probability distribution. Uniform pointwise exhaustion
from these premises is REFUTED. Counting tiny exceptional
sets does not select the authentic source.

### EC-05 (PROVED) — actual-source long-lag residual marks and ridge transport

For a native pair a=n, b=n+d in a cell, let V=U_b-U_a.
If w_a=w_b, write V=J+e where J=(Q_b-Q_a)/M is the
actual signed integer winding, e=(R_b/D_b-R_a/D_a)/M,
|e|<1/M. No nearest-word approximation. If two consecutive
clocks have equal words at the same lag, then
```
e_(a+1)=16 e_a + r(b+1)-r(a+1) + 16 J_a-J_(a+1).
```
When 17/M+|r(b+1)-r(a+1)|<1, the integer difference is
zero. The native force is strictly decreasing (inherited
analytic bound). Thus along a contiguous ridge of matches,
J_(a+1)=16 J_a and e_(a+1)=16 e_a+g_a with g_a<0.
With A(n,d)=T(n)-T(n+d)>0 the recurrence gives
e_(a+j)-A(a+j,d)=16^j(e_a-A(a,d)). A ridge of R
consecutive matches forces
```
|e_a - A(a,d)| < 16^(-(R-1)) (1/M + A(a+R-1,d)).
```
This is a new fixed-origin signed tail cage, with actual
integer winding at its center; a collision run cannot freely
rechoose its winding. It need not exclude intermittent returns.

A fresh prime p=8r-3, a<r<=b, p>8a-2 and p>4b is absent
from D_a and occurs ONLY in the third signed lane before b
(because all denominators <=8b-2<2p, and the other residues
mod 8 exclude p). v_p(D_b)=1. Direct native Gamma gives
```
p V = -16^(b-r) mod p, nonzero.
p M e = -M*16^(b-r) mod p (on a matching word).
```
The residue holds for M V-(Q_b-Q_a) even without a match:
it is exactly the fractional remainder gap R_b/D_b-R_a/D_a.
Every such marked pair has nonzero exact residual, despite
possibly equal words. We therefore obtain the actual-source
congruence restriction on every available fresh prime in a
lag segment, with its sign and emission time. CRT may combine
these residues but cannot replace the real interval with an
equality test. In particular one cannot infer absence of raw
word collisions merely from primitive p-nonreturn. The native
holdout records actual collisions that pass this sieve, rather
than treating the sieve as a proof of the remaining bound.

### EC-06 (OPEN) — fixed-origin exceptional-cylinder escape

The remaining gate is now a precise hitting/selection problem.
In each epoch form the bad cylinder set of EC-2 on the
anchored historical grid, or the sharper exact bad set for a
chosen charge threshold via EC-02. Prove that the distinguished
zero-offset section has normalized long-lag congestion B^o(1),
using its *entire native inverse carry*, not a generic phase,
a different coset or a chosen representative. Equivalently
show RO-R directly; it suffices, but is stronger, to show the
section avoids the EC-2 bad set eventually. EC-05 provides
a genuine native signed source obstruction for ridges and
fresh-prime residuals, not yet a density bound on intermittent
collisions. EC-03 is a theorem about conditional distributions;
it is not an authentic-point equidistribution theorem.

Next discriminator: derive a deterministic transversality
bound between the fixed rational four-pole partial-sum numerator
and the small set of high-rank return cylinders, or a source
specific incidence estimate across many cells at once.
Require quantitative cancellation with unwrapped Gamma and the
completion seam retained, and test it against EC-04 AND the
globally zero-origin RO flat-force control. A proof that only
uses class sizes, source jets or local prime nonreturn fails
these controls. No statement about normality is promoted.

See LANGlands.md for the external comparison and its separate
semantic bridge debt; no external claimed theorem is a premise
of EC-01–06.
