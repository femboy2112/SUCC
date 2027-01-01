# PRINCIPIA MACHINAE CAUSALIS
## Exact causal pinball suspension, four chiral forms, and primitive compensation
2026-12-31 · exact additive child of #1217, 30b20b392c8250ad31f81af66939dc8355a3553a.

Author's load-bearing intuition: Collatz is a causal J*0 pinball
machine, with homogeneous rails and energized/discharge bumpers;
three observable rail classes may require four forms on causal
completion. Deserialize that geometry with the full signed Gamma,
Ping-Pong, primitive pair and Riemann–Zappa source. Two distinct
fourfold constructions are proved below. No fourth independent
physical dimension is inferred. The return map to discharge
is partial, not assumed to exist on every fixed source.

## MC-01 — Three local regions and exact homogeneous block engine

On positive odd x, let T(x)=(3x+1)/2^a, a=v2(3x+1).
Keep x=1 as absorbing steady marker S (actual odd arrow a=2
continues). For other x, partition:
- A: x≡3 mod4, a=1, growth on x+1;
- V: x≡1 mod8, a=2, relaxation on x-1;
- D: x≡5 mod8, a>=3, variable discharge.
These exhaust the positive odd live states. "Rail" is defined
by a genuinely realized branch, not an ensemble.

**Maximal A block:** x=2^p B-1, B odd, p=v2(x+1)>=2,
k=p-1. For i<=k, x_i=2^{p-i}3^i B-1; exactly k
a=1 arrows take x to z=2*3^k B-1. Next p_z=1.
Writing t=v2(3^k B-1), the new b_z=v2(z-1)=1+t.
If t=1, exit D; if t>=2, exit V.
This is the precise author rail B*2^{k+1}-1 -> 2B*3^k-1;
the one exponent offset is the retained final binary unit.

**Maximal V block:** x=1+2^b U, U odd, b>=3,
l=floor((b-1)/2). Exactly l a=2 arrows take x to
z=1+2^{b-2l}3^l U. If b odd the exit is A (b_z=1);
if even it is D (b_z=2). Both rail macro formulas are
proved by repeated application of the parent homogeneous
laws and checking exact exit depth.

**D step:** x=1+4U, U positive odd; a=2+v2(3U+1),
T(x)=(3U+1)/2^{v2(3U+1)}. The target may be A,V,D
or the terminal marker S. D is a single raw odd arrow,
not an assumed monotone primitive step.

Every nontrivial homogeneous block is finite, with exact
duration known from the actual starting state. The macro
engine applies the entire block or D arrow. At S retain
the original raw continued source but stop derived active
budget lanes. Concatenate maximal blocks and preserve
each raw clock and original occurrence marker. A finite
window may cut a block: preserve the predicted full
duration and actual partial observed word separately.
This is a suspension of the block map, with positive
integer roof duration, not a relabeling of raw time.

## MC-02 — Four forms: precise interpretation of the causal intertwiner

There are exactly four possible **homogeneous block exits**:
AV, AD, VA, VD. All four realized by actual native witnesses
7->17, 3->5, 9->7, 17->13, respectively.
No AA or VV at the end of a *maximal* nontrivial block.
In particular a label required to specify both initial
homogeneous sector and outgoing sector must distinguish
four possibilities; a three-label encoding alone cannot
give both. D has its own branching and terminal marker;
the four exits are not the entire state graph.

A second, particularly natural fourfold refinement is
**local chiral form**, retaining the output ternary rail:
| Form | Native sector | Letter | Active target ternary rail |
|---|---|---|---|
| A | x≡3 mod4 | a=1 | x+1 |
| V | x≡1 mod8, x>1 | a=2 | x-1 |
| D+ | x≡5 mod8 | odd a>=3 | x+1 |
| D- | x≡5 mod8 | even a>=4 | x-1 |

Proof: y=(3x+1)/2^a≡(-1)^a mod3. Exactly one
centered rail has positive ternary depth for y>1.
At y=1 retain the minus zero marker, not a finite
ternary valuation. The parity of a selects the sign,
as in #1217 signed cancellation. A and V already fix
parity; D does not. Thus this partition is the **coarsest
refinement of the three local classes determining the
active ternary sign on all live arrows**. All four occur
with live witnesses x=3,9,13,69. The zero marker is a
boundary condition, not another live form.

This is an exact answer to the four-form intuition:
three geometrical source sectors, four chiral source forms
when the ternary destination must be specified. It is not
an independent fourth state coordinate. Full x already
determines a, both rails and every future arithmetic arrow.
Even the four form labels do not close the map: 69 and 101
both D-, a=4, b=2, d=0, but exit D and A respectively.
The primitive and chronological lift must remain.

A finite 4x4 block transition census on the declared forms
is computed with the actual pending/terminal boundaries
separate. Counts are exact empirical events, not a Markov
transition law, transfer probability or physical Hilbert
dimension. The next chronological construction makes
the "intertwiner" more precise.

## MC-03 — Native Gamma order codec and noncommutation

For a valuation word w=(a_0,...,a_{n-1}) of positive
integers define A_i=sum_{j<i} a_j, P=2^{A_n}, H=3^n,
\[
 C_w=\sum_{i=0}^{n-1}3^{n-1-i}2^{A_i}.
\]
Empty word has H=P=1,C=0. The affine action on the exact
word domain is x↦(Hx+C)/P. Each genuine forward
arrow contributes the raw +1, never drops the carry.
Parent Gamma recurrence C'=3C+P, P'=2^a P, H'=3H
proves the formula. For first w then v,
\[
 (P,H,C)_{wv}=(P_wP_v,H_w H_v,H_v C_w+P_w C_v).
\]
This associative semidirect composition is a functor of
marked finite actual paths into upper-triangular affine
maps. Identity is empty, local frame domains recorded.
One cannot compose arbitrary positive rational arrows
and call them authentic: use the exact domain below.
The three integer coordinates P,H,C suffice to encode
the affine word; no new independent matrix entry is
required. The order-carry C is the noncommutative
intertwiner missing from an abelian count of contacts.

**Lossless absolute Gamma word codec.** If n>=2,
\[
 C_w=3^{n-1}+2^{a_0}C_{\mathrm{suffix}},
 \qquad C_{\mathrm{suffix}}\text{ odd}.
\]
Consequently a_0=v2(C_w-3^{n-1}); divide by 2^{a_0}
and repeat with n-1. The final one-letter suffix has C=1,
and its last letter is remaining A_n.
Thus (n,A_n,C) uniquely reconstructs every valuation
letter, including order. P determines A_n, H determines n.
C alone without n and A_n is not asserted sufficient.
Malformed suffix/negative carry/insufficient clock budget
rejected. This is an absolute affine-carry codec, distinct
from earlier exact paid signed-difference Gamma codec.

**Exact word cylinder:**
\[
 x\equiv (P-C)H^{-1}\pmod{2P}.
\]
The inverse exists since H odd, the residue is odd
(C odd for nonempty word). For empty word the residue
is 1 mod2. Necessity follows from odd terminal
(Hx+C)/P. Sufficiency induct on n: for n>=2,
C=3^{n-1}+2^{a_0}C_{suffix}, suffix C odd;
reducing final congruence modulo 2^{a_0+1}
gives exact v2(3x+1)=a_0. Its odd positive target obeys
the suffix congruence after dividing by 2^{a_0}.
For n=1 the final congruence is directly exact
valuation. This is necessary and sufficient for every
positive odd x in the class, no future oracle.

**Order commutator:** swap adjacent a,b at position i,
prefix valuation A_i, word length n:
\[
 C_{...a,b...}-C_{...b,a...}
 =3^{n-2-i}2^{A_i}(2^a-2^b).
\]
All other terms identical. Consequently ascending
valuation order minimizes C for a fixed multiset, and
descending maximizes it, by adjacent exchange (strict
for a≠b). Same counts do not identify the completed
affine path. Different words have different domains;
do not claim both apply at one actual seed.

Native maximal block examples:
- AV: 7->11->17->13, word (1,1,2), H=27,P=16,C=19.
- VA: 9->7->11->17, word (2,1,1), H=27,P=16,C=29.
Same counts of A/V/D, same length/total dyadic valuation
and affine slope, different C and domains.
For homogeneous A length k, V length l, let alpha=(3/2)^k,
beta=(3/4)^l. Rational affine commutator:
F_V∘F_A-F_A∘F_V=2(alpha-1)(beta-1). This is the
declared order-sensitive signed transport; evaluations
on the above actual distinct legal source cylinders
anchor it. It does not make counts + a new real dimension
a universal SUCC axiom.

## MC-04 — Exact A-section return map and growth selector

Start at A, x=2^{k+1}B-1, k>=1,B odd. The A exit
z=2*3^k B-1. Set
\[
 t=\nu_2(3^kB-1),\quad l=\lfloor t/2\rfloor,
 \quad c=(3^kB-1)/2^t\text{ odd}.
\]
If t=1, l=0 and A ends at D immediately. If t>=2,
the following V block has length l. Complete A then
V (when l>0) counter:
\[
 y=1+2^{1+t-2l}3^l c.
\]
If t even, y in A; if t odd, y in D. This is an exact
return-to-A-or-hit-D map with no iterative search for
the block boundary. It retains the odd carry c and the
proven source constraint, not just the gain factors.
For A return l>=1, write new p'=v2(y+1) and
B'=(y+1)/2^{p'}, k'=p'-1. Then
\[
 2^{k'}B'=1+3^l c.
\]
Since k>=1, c prime to 3; since last letter a=2,
y≡1 mod3 and B' prime to 3. When start was also
an A return from V, B likewise prime to 3. This
is a native two-switch primitive recursion, not a
claimed contraction of its odd mantissa.

**Complete cylinder of return forms.** Given k>=1,
l>=1 and exit A take t=2l, exit D take t=2l+1.
For l=0 only exit D with t=1. The exact allowed
odd mantissas satisfy
\[
 B\equiv 3^{-k}(1+2^t)\pmod{2^{t+1}}.
\]
3 is invertible, every positive representative yields
the specified actual complete macro word (1^k,2^l)
and exit sector. This covers every A start by its
unique k,t; finite changing-source witnesses arbitrarily
large k,l. No independent probabilistic mixing assumed.

**Exact return growth selector.** Let H=3^{k+l},
P=2^{k+2l}, alpha=(3/2)^k,beta=(3/4)^l.
Then
\[
 y=\alpha\beta(x+1)-2\beta+1,
 \quad y-x=(\alpha\beta-1)(x+1)+2(1-\beta).
\]
The affine carry C=H-2^{k+1}3^l+P is positive
from the raw Gamma sum (also when l=0).
If H>P then y>x. If H<P, y-x<2 because the
first term is negative and beta>0. Both x,y odd,
so y<=x. H=P never for a nonempty positive word.
Thus **y>x iff 3^{k+l}>2^{k+2l}**.
No smooth approximation needed. Strict descent not
guaranteed in non-growing regime: equality is a
cycle candidate and must not be numerically rounded
away. Actual A return examples:
27->31 (k=l=1, growth), 107->91 (k=1,l=2, descent).
No universal monotonic potential over this section.
If a nonrepeating orbit eventually avoids D, it must
keep returning to A via complete V blocks, and must have
infinitely many growing A returns. Otherwise odd
endpoints eventually nonincreasing, bounded, repeated.
If all sufficiently late A returns non-growing, they
eventually become constant, hence periodic; not proof
that such a nontrivial periodic orbit is impossible.

## MC-05 — Exact discharge first return, proper partial domain

From an actual D source execute its single arrow and then
complete A/V blocks until next D or S. After first D,
any intervening nonterminal homogeneous blocks alternate
by MC-02. Define a partial first return to D with
absorbing S outcome, or explicit "pending" for finite
block cap. Roof is actual odd clocks, composed Gamma
and primitive history preserved. Cannot claim total
first-return existence without excluding infinite D
avoidance. Examples 5->1; 13->5 discharge-to-discharge;
29->11->17->13 returns after three raw turns.

**No uniform finite first-return cap across starting D.**
For k,l,m>=1 prescribe word (1^k,2^l)^m followed
by an extra 1. MC-03 gives a positive odd source y,
choose another representative of its power-of-two
cylinder if needed to make y not divisible by 3.
If y≡1 mod3 choose a=4, else a=3, and set
x=(2^a y-1)/3. This is positive odd D, exact T(x)=y.
All m intervening complete A/V pairs have verified
exits (extra 1 pays last V completion), no D contact.
The pending cap 1+2m blocks has exact duration
1+m(k+l), target A. Increases m on moving origins;
does not give an actual infinite D-avoiding fixed source.

**Exact repetition lifetime of any nonempty motif.**
For G=(P,H,C) with total dyadic A>0, set signed
D_x=(P-H)x-C. Since P even, H,C odd, D_x even.
The rational fixed point is C/(P-H) (P-H nonzero).
After m motif repetitions, formal target satisfies
\[
 (P-H)x_m=C+H^m D_x/P^m.
\]
For actual odd integer target, necessity
2^{m A+1}|D_x: integer gives P^m|D_x by coprimality,
then odd terminal parity forces D_x/P^m even.
Conversely this divisibility makes the formal
numerator at length m motif integral and odd
(the affine denominator P^m; equivalently apply
fixed-point relation, using that composition
carry is integer, P-H odd and coprime to P).
MC-03 full word cylinder then proves actual word
admissibility. Therefore if D_x≠0 the exact maximum
is floor((v2(D_x)-1)/A). If D_x=0, x is the actual
positive odd fixed point of that motif; the word
cylinder verifies true repetition and T^n(x)=x.
P>H is then necessary by C>0. This does not exclude
nontrivial cycles. For D_x≠0 and m repeats,
\[
 x\ge\frac{2^{mA+1}-C}{|P-H|}.
\]
This absolute source-growth lower envelope exposes the
cost of varying-origin long exact motifs. Infinite
repetition of a growing motif is impossible from fixed
positive source; adaptive changing motifs remain open.
This is a precise fixed-motif exhaustion, not general
chronological rigidity.

## MC-06 — Cumulative primitive compensation on actual blocks

From parent CP-04/05, for live arrow define
r_-=a+b'-b, r_+=a+p'-p,
s_-=d+1-d', s_+=q+1-q',
rho_-=2^a(y-1)/(3(x-1)), rho_+=2^a(y+1)/(3(x+1)).
U=uv is joint primitive product. Complete raw signed
rho product:
\[
 \rho_-\rho_+=2^{r_-+r_+}3^{-(s_-+s_+)} U'/U.
\]
Each all-live finite block has sums R_±,S_±, product
Pi of signed correction ratios and U'/U; their exact
cocycle:
\[
 U'/U=\Pi\,2^{-(R_-+R_+)}3^{S_-+S_+}.
\]
On A homogeneous own plus ratio is 1, r_+=s_+=0;
on V own minus ratio is 1, r_-=s_-=0. The opposite
rail, or discharge, retains mandatory compensation.
On consecutive blocks U endpoints cancel in the
product, R,S add, Pi multiply. For a whole live
prefix R_-+R_+>=2N+3-(b0+p0), including both
common-minimum PP and skew. A->V->A return with
k,l and next k'=p'-1 has b=b'=1:
R_-=k+2l, R_+=2l+k'. After V return
plus ternary depth zero; if source also from V,
S_+=k+l. All signed primitive changes remain,
not a monotone magnitude: parent 7->11->17
primitive product 1->5->1. A signed coboundary
is not a bounded positive recharge budget.

**Exact integrated exposure from the actual excursion
geometry.** For any complete or truncated homogeneous
block x->y of raw duration m, define area
L=sum_{i<m}(x_i-1).
Geometric sums give
\[
 L_A=2(y-x)-2m,\quad L_V=4(x-y),\quad
 L_D=x-1,\quad L_S=0.
\]
For A, iterate x_i+1=(3/2)^i(x+1) and subtract 2
per clock; V follows from x_i-1=(3/4)^i(x-1).
D singleton, S actual steady. Parent sharp primitive
P(x)=max of full unit cofactors at x and Tx obeys
8P(x)>=x-1. Hence for every finite native history
\[
 8\sum_{i<N}P(x_i)\ge
 2\sum_{A}(y-x)+4\sum_V(x-y)+\sum_D(x-1)-2N_A .
\]
All sums count actual blocks and last partial block
with raw duration; N_A counts raw energized clocks.
This is an integrated primitive-exposure floor derived
from the complete excursion lengths, not signed net
displacement alone. In particular even if overall
displacement cancels, repeated bounces still pay
positive primitive exposure. No upper supply bound
follows. For entire all-live prefix derived stopped
budget equals raw; first merging edge retains its
full raw P and signed K but stops both active derived
charge streams, postterminal raw P remains 1. Do not
erase raw steady events or divide by zero.
For hypothetical nonrepeat, x_i->infinity and P_i->infinity
by parent coercivity, so every sufficiently late block's
raw-duration-weighted primitive exposure per clock
is arbitrarily large. A proved fixed-source mean cap
would exclude escape. A strict cap below the parent
survivor floor 512 would force merger, but neither
such cap nor nontrivial cycle exclusion derived here.

## MC-07 — Marked Riemann–Zappa intertwiner between clocks

Raw time indexes i=0..N-1 on a fixed native arrow
cohort, absolute J*0 marks inherited unchanged.
Associate each arrow with its block index B(i) and
chiral form. Parent joint_zappa reports both rail
depths and primitive residues before/after, full
marginal/joint equality, signed lag, original
aperture pair and chronology exclusion.
For ordered pair i≠j retain h=j-i and g=B(j)-B(i).
For each lane L in minus, plus, joint, signed
current J_{ij}=I'_{ij}-I_{ij}. Exact raw temporal
Dirichlet polynomial at integer s=0,1,2:
\[
 \mathcal J(s)=\sum_{i\ne j}J_{ij}/|h|^s
 =\mathcal J_{\rm within}(s)+
  \mathcal J_{\rm cross}(s).
\]
If an observer counts cross-block lags instead,
\[
 \mathcal J_{\rm coarse}(s)=\sum_{g\ne0}J_{ij}/|g|^s,
\quad
 \Delta_{\rm roof}(s)=\sum_{g\ne0}J_{ij}
 (|h|^{-s}-|g|^{-s}),
\]
\[
 \boxed{\mathcal J=
 \mathcal J_{\rm within}+\mathcal J_{\rm coarse}
 +\Delta_{\rm roof}.}
\]
Thus a change of causal clock needs an order/duration
intertwiner: retain within-block signals and the exact
signed roof correction. At s=0 cross correction is
zero but within pairs may still matter; at higher s
cannot simply replace raw lags by block-index lags.
Chronological abs(h)=1 exclusion is separately retained
within and cross (not abs(g)=1). Signed type-pair
spectra over four live chiral forms and explicit S
boundary also sum exactly to the original current.
This is a finite exact additive change of clock,
not a theorem equating RZ to physical EPR or gravity.

Use CP-08 exact native finite cofactor/depth aliases:
on the same fixed finite window obtain different
actual origin and unbounded primitive magnitudes with
identical valuation word, complete/partial block
partition, raw Gamma affine coefficients, chiral
matrix, finite reports and clock-adjusted RZ spectra.
The raw initial and terminal integers and all signed
carry remain distinguishable. This refutes a uniform
fixed finite report determining full primitive
exposure (not fixed-origin exhaustion itself).

## MC-08 — Research verdict and next probe

The "pinball" is now a native exact return system:
three local rail sectors, four homogeneous exits and
four live chiral output forms, partial discharge first
return, authenticated integer roof and noncommuting
Gamma word codec. The fourth form is required for
the stated ternary-orientation observation, not an
extra independent universal physical dimension.
Three exact Gamma affine coordinates already encode
the full word. The intertwiners are operational:
absolute ordered carry C and the raw/block lag debt.

The primitive compensation theorem controls integrated
exposure by excursion length and precisely preserves
cumulative signed prime/cofactor transfers. The
remaining fixed-origin question is whether adaptive
A/V/D return paths can sustain this positive cost.
Single-motif repetition lifetime is exact; no uniform
D-return cap across changing sources. Need an
independently derived bound on cumulative recharge
or primitive exposure for ONE fixed source or a
genuinely source-sensitive return-block exclusion.
Try comparing consecutive AV return ratios and
the exact source congruence for changing k,l,
keeping the full primitive mantissa and signed D
resonance. For cycles, use actual integer affine
fixed-point necessary condition and separate cycle
exclusion, not "periodicity is already 1."
Hostile controls: growth and descent returns, long
finite D avoidance, exact motif repetition, chiral
report aliases and parent authentic delayed pulses.
No global Collatz, RZ-R/RO-R/OT-08, physical ER=EPR,
spacetime dimension or gravitational dynamics proved.
