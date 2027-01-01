# PRINCIPIA CONVERGENTIAE TERNARIAE

## The virtual-pole convolutional ledger, finite source-clock horizon, and exact primitive-cap merger alternative

2026-12-31 · exact additive child of #1238
(b5b8dea0a3291fed7c741e1562a118f10692a16c).
Uses Intertextionis Ternariae (IT), its universal dyadic
permutation, phaseful ternary Borwein forms, Geodaeticae
rank budget, native primitive compensation (CP), and
Pressurae Intertextilis (PI). No prior record rewritten.

Leah's proposed insight: because the primal J*0 atoms are
x=2z+1, the Collatz signal itself may be a virtual-pole
ledger recording the causal walk through the integer rail.
We recover that interpretation exactly as a signed rank
Gamma cocycle plus a coherent inverse system of carrier
windows. We obtain three finite horizons: a linear
observation horizon for any prescribed clock count, a
source-rank exhaustion horizon, and an exact finite
primitive-cap first-root/exit/cycle horizon. The last
becomes a stopping horizon under a specified cap and
cycle-exclusion certificate. No proof of a uniform
source-computable stopping cap is claimed.

## CT-01 — Coherent dyadic carrier windows

Let U(y)=y/2 for even y, (3y+1)/2 for odd y, on positive
integers. Accelerated odd clocks are the return to odd
states. U is used to prove equivalence and in validation;
no U evaluation is used to construct our finite windows.

For finite length L, IT proved the permutation

    h_L(S)=Σ_{i=0}^{m−1}3^(−i)2^e_i mod 2^L,

where S={e_0<...<e_(m−1)} is any subset of [0,L).
Use exact h(S) in Z[1/3] before modular reduction.
For a source x the ledger is the unique subset satisfying

    h_L(S_L) ≡ −3x (mod 2^L).

The maps are coherent: restriction of S_L to [0,j)
has exactly the residue h_L(S_L) modulo 2^j, since later
terms vanish. Thus the inverse window permutations
commute with truncation, including L=0. They determine
one binary sequence for each x and extend to a bijection
between Z_2 and binary sequences with the product topology
(the inverse limit of finite bijections, with multiplication
by −3 an automorphism). This is a topological conjugacy
to the binary shift, as shown next; not a natural-number
termination theorem. The dyadic topology does not impose
real positivity or finite termination on arbitrary
2-adic sources.

Let m be the count in S_L, and let C=Σ3^(m−1−i)2^e_i
(C=0 when empty), P=2^L,H=3^m. The exact outgoing
integer residual is

    D_L = (H(−3x)−3C)/P = −3 y_L.

At every prefix this is an integer divisible by 3.
If the next bit is b=0, D'=D/2; if b=1, D'=(3D−3)/2.
The corresponding integrality forces parity D≡b mod2.
Starting at D_0=−3x, the resulting y_L is exactly U^L(x),
with positive integral states; each bit is therefore the
authentic parity event. The subset was obtained by a
source-only table lookup, not by simulating U.

For adjacent windows S (L bits,m terms) and T (M bits),
concatenation gives

    h(S ⊔ (L+T)) = h(S)+2^L 3^(−m) h(T).

The residual D_L is the necessary argument of the next
window. Hence we can build arbitrary finite prefixes with
a bounded-size reusable table and exact signed carries;
local normalization is neither a reduction of the full
integer to a finite alphabet nor an erasure of history.
In Gamma coordinates the composition is
(PP',HH',H'C+PC'). The outgoing residual values, integer
scales, normalized carry, masks, offsets and marks are
retained in the implementation.

## CT-02 — Linear finite clock construction (no terminal oracle)

For positive odd x, let x_i be the accelerated odd states
and A_i the accumulated valuations, A_0=0. Each odd step
satisfies 2^a_i x_(i+1)=3x_i+1≤4x_i.
Multiplication telescopes:

    2^A_n x_n ≤ 4^n x,
    A_n ≤ 2n+floor(log2 x).

Thus the exact source-computable aperture

    L(x,n) = bitlength(x)+2n

contains every odd event through A_n, inclusive.
One static ledger at this length determines the first n
accelerated valuation letters by consecutive differences
of positions. Reconstruct all states from their prefix
Gamma quotients, not from forward calls. This is
a linear *microclock* horizon for a prescribed n, not a
bound on n itself. It does not need knowledge of
whether the path has reached 1. Once root is reached the
unmodified ledger continues the raw (1,0) parity pattern.

Every actual infinite odd-clock ledger has the exact
2-adic identity

    −3x = Σ_{i≥0} 3^(−i) 2^A_i  in Z_2.

A terminal word with first root at A_n has a root tail:
the root template's sum is Σ(4/3)^j=−3 in Z_2.
Thus the full source code is

    −3x = h(S_prefix) − 3·2^A_n/3^n,

equivalent to CB's P=Hx+C. The terminal inverse constraint
and the forward-equivalent finite window algorithm meet
at this exact boundary. Root merger iff the raw
parity tail eventually agrees with the alternating root
template: agreement for all future positions implies
the residual is −3 by injectivity, hence the state is 1.
That iff has no uniform finite lookahead without a bound
on the residual (CT-05).

## CT-03 — The primal rank is the signed virtual-pole ledger

x=2z+1, x_i=2t_i+1. At accelerated depth i, set
P_i=2^A_i,H_i=3^i,C_i as usual and define

    D_i=(C_i+H_i−P_i)/2,  d_a=2−2^(a−1).

The rank Gamma equation is exact:

    P_i t_i = H_i z+D_i,
    D_(i+1)=3D_i+P_i d_a,
    D_i = Σ_{j<i}3^(i−1−j)2^A_j d_(a_j).

This is the signed convolutional signal on the primal
J*0 rank rail. The local virtual drive d_a is +1 for
a=1, zero for a=2, and negative for a≥3, with chirality
retained by the full a. It is not an independent coordinate:
it is a determined cocycle, with composition
D(uv)=H_v D(u)+P_u D(v). This follows directly by
substituting the rank affine maps. In normalized coordinates
Q_i=P_i/H_i, λ_i=D_i/H_i,

    λ_(i+1)−λ_i=Q_i d_a/3,
    R_i^−=Q_i t_i=z+λ_i,
    R_i^+=Q_i(t_i+1)=R_i^−+Q_i,
    B_i=2R_i^−=x−1+2λ_i.

The discrepancy between the actual integer state and its
canonical aperture is the GO shared quotient q_i:

    z=ρ_i+P_i q_i,  t_i=σ_i+H_i q_i.

The IT ternary atom at depth i equals 1 iff q_i=0.
Since q_i=floor(z/P_i), q_i=0 once A_i≥bitlength(z).
In particular at most bitlength(z) accelerated clocks
suffice for source-rank exhaustion (root has depth zero).
This is unconditional and finite. It leaves the entire
canonical residual σ_i and all future signed drives.
The extra condition σ_i=0 is root merger.

The native purchase 2P_i(q_i mod2^a_i) and the signed
budget increment 2Q_i d_a/3 are distinct. The former
telescopes to x−1 after source exhaustion; the latter
does not have to be monotone or stop then.
For x=27, q_i vanishes at accelerated clock 3, but first
root occurs at clock 41. Both exact values are obtained
from the static ledger. Source quantization alone does
not force terminal completeness.

## CT-04 — Native primitive admittance from the two residuals;
## the real/dyadic convergence split

For t_i>0 write t_i=2^b 3^d u with gcd(u,6)=1.
Then R_i^−=2^(A_i+b)3^(d−i)u, so exactly

    R_i^− |R_i^−|_2 |R_i^−|_3 = u.

The same formula for t_i+1 supplies the complementary
primitive cofactor of x_i+1. The factor 2 converting
rank to odd rails cancels in the product; at zero the
primitive value is defined as zero, not a valuation.
With both residuals at clocks i,i+1, the maximum of
the four products is precisely CP's pair maximum M_i.
Hence Y_i=1/M_i and E_i=B_i Y_i are genuinely native
observables of the retained signed rank signal. This is
a three-place product (not a full unweighted adele norm).
The exact real residual, valuations and norms are
serialized in every ledger state.

A crucial distinction appears:

    λ_i = −z+Q_i t_i → −z in Q_2

on EVERY raw trajectory, because v_2(Q_i)≥i and
t_i is an integer. Equivalently the signed convolutional
series of local rank drives always converges to the
terminal value in the dyadic place. No real terminal
merger follows from that equality.

The real place has three possibilities:

1. Root attained: λ_i=−z from that clock onward (a=2).
2. Eventual non-root cycle: λ_i→+∞, because over a cycle
   P/H>1 by Gamma's positive C=(P−H)y; Q grows
   geometrically and t_i≥1 eventually.
3. Infinite nonrepeat: by PI-03's inherited exact harmonic
   shell theorem, W_i=Q_i x_i→W∞>x and Q_i→0.
   Therefore λ_i=(W_i−Q_i−x+1)/2 tends to
   (W∞−x+1)/2>1/2. Moreover absolute real convergence
   follows from ΣQ_i<∞ and
   |Q_i d_a/3|≤2Q_i/3+Q_(i+1)/2.

The nonrepeat conclusion uses PI-03, not an assumption
that a nonrepeat path exists. These three cases exhaust
positive deterministic trajectories. Diagonal real/dyadic
convergence to the same finite terminal value is thus
equivalent to merger. It does not prove diagonal
convergence. A real positive finite excursion of λ is
not escape evidence: x=27 overshoots zero and ultimately
reaches −13. Exact phaseful ternary forms for source and
targets are also retained; scalar integral value 1 alone
does not distinguish these cases.

## CT-05 — A finite root discriminator from exact primitive admittance

For odd x and bit length L, the root template
{0,2,4,...}∩[0,L) agrees with S_L(x) iff x≡1 (mod 2^L)
by the permutation. A root-looking finite prefix alone
cannot certify root: x=1+2^L is a counterexample for
every L. More explicitly x=1+2^(2m+1) has m consecutive
accelerated letters 2, with endpoint 1+2·3^m>1.
This is a moving-origin adversarial family, not a
nonterminating fixed origin.

CP's native primitive theorem is

    (x_i−1)/8 ≤ M_i ≤ 3(x_i+1)/4.

If M_i≤K, a known finite local cap, then x_i−1≤8K.
Choose L_K=bitlength(8K), so 2^L_K>8K.
The root template agrees over that aperture iff x_i=1.
Equivalently a positive lower bound Y_i≥1/K supplies
an exact finite terminal discriminator; neither residue
precision alone nor admittance alone is used as a
stopping-time prediction. The cap is a hypothesis about
the authentic pair, not a finite reported cofactor residue.

## CT-06 — Exact finite carry-merger horizon under a primitive cap

For integral K≥1, all non-root sources with M_i≤K lie
among the 4K odd atoms 3,...,8K+1. Construct the complete
finite graph with vertices 1,3,...,8K+1 and absorbing
root. Each other vertex's one odd-clock edge is recovered
from CT-02 with n=1. Compute M from both residuals; keep
the edge iff M≤K. A target beyond the roof cannot
continue under the cap. Treat a failed cap as an exit,
NOT as a failed Collatz trajectory.

Determinism and the pigeonhole principle now force one
of three outcomes within at most 4K accepted transitions:
root, cap exit (at a source at that clock), or a repeat.
A repeat is an actual cycle, not an artificial finite
residue loop: vertices are full integers and edges have
exact Gamma coefficients. This statement does not
require checking a horizon by a forward orbit query.

More sharply let H_K be the maximum over the entire
finite graph of the number of accepted edges to the
first such boundary, counting the closing repeat edge.
It is explicitly computable from source-independent
finite carrier tables and satisfies H_K≤4K.
If the graph has no non-root cycle and the actual
trajectory stays within M≤K through its first boundary,
then its stopping clock is at most H_K.
This is the finite carry-merger horizon with the cap
and cycle certificate made explicit.

In fact for a fixed origin the least cap for a ROOT
outcome equals its maximum actual primitive pair maximum
before first root, if it reaches root. Root outcomes are
monotone under enlarging K. If an origin has a genuine
non-root cycle, sufficiently large caps give CYCLE.
If it never repeats, every finite K gives CAP_EXIT
(including immediately at origins outside the roof).
Thus the family of finite graphs is an exact inductive
coverage test, with no assertion that a bounded cap
works for every origin. A source-computable global cap
plus root-free-cycle exclusion would settle the original
target. None is provided by the finite source code.

Results (entire graph, not sampled states):
K=729: 402 ROOT, 2515 CAP_EXIT, 0 CYCLE, H_K=39;
27 exits at clock 26, current state 1079.
K=1025: 905 ROOT, 3196 CAP_EXIT, 0 CYCLE, H_K=57;
27 reaches root at clock 41. Its exact peak M=1025
refutes even the naive cap K=x²=729. K=2048:
1725 ROOT, 6468 CAP_EXIT, 0 CYCLE, H_K=61.
No universal extrapolation from these finite graphs.

## CT-07 — Dependency cut and next lamp

The new object is not another terminal coefficient
search: it constructs the entire coherent, arbitrary
finite source signal from universal windows and exposes
its residual in all three places. It recovers IT's
certificate at a true root boundary and also constructs
valid nonterminal signals. Rival claims and controls:
(1) finite source-rank exhaustion implies stopping:
refuted by 7 and 27; (2) finite root pattern implies root:
refuted by x=1+2^L; (3) dyadic terminal convergence
implies finite merger: the dyadic identity holds without
a real terminal hypothesis, so cannot alone establish
the required place identification; (4) finite primitive
budget at most x²: refuted by 27; (5) authentic finite
cap plus no cycle forces finite merger: proved CT-06.

Alternative routes retained: (a) pure terminal ternary
carry search (exact, no new global leverage); (b) cycle
enumeration over primitive caps (exact finite controls,
no uniform cap); (c) signed real/dyadic residual
diagonalization (chosen, different observable and ambient
completion, decisive on the three outcome types).
The new frame dominates for exact prefix construction and
bounded primitive horizons, not for proving Collatz.
The next verdict-changing theorem is a native
source-sensitive inequality preventing the residual
R_i^− from sustaining the positive real limit of CT-04
while the dyadic ledger closes, or a finite computable
primitive roof with a matching cycle exclusion. No
rebranding of the missing universal statement as a
proved horizon. The fixed-origin real/dyadic convergence
defect is the precise remaining obstruction.
