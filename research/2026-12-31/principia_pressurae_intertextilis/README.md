# PRINCIPIA PRESSURAE INTERTEXTILIS

## Fixed-origin Gamma pressure as the normalized causal geodesic

2026-12-31 · exact additive child of #1225
(`76f9ac644b524d111ffbafa1d94d11c92dc1d984`).
Sibling inputs: #1223 ADMITTANTIAE, #1221 IMPEDANTIAE, #1226
CONVERGENTIAE ADELICAE, pinned in SOURCE_BLOBS.txt. Sibling
theorems are used at their declared scope, not merged into
this stack or promoted to new results.

**Question.** Can an actual fixed-origin Collatz trajectory sustain
adaptive rotation indefinitely without exhausting its native Gamma
pressure? Leah's proposed mechanism is computational completeness of the
integer carrier: the integers trace the geodesic on which the operation
works. We find an exact native three-place chord geometry and derive its
weighted chiral and Riemann–Zappa transport. The real geodesic is
rectifiable on *hypothetical* infinite nonrepeat; that is compatible
with infinitely many shrinking steps. Computational closure by itself
does not establish existence of such a trajectory, uniform lower
pressure, or a diagonal equality of different completions.

We distinguish raw continued trajectory (including 1→1) from the
stopped active carrier. All marks, origin, affine carries, primitive
edge/cofactor records, signed PP drivers, four live chiral forms,
steady sector and source/target RZ report indicators are retained.

## PI-01 — Normalize the continuous intertwiner in its actual moving frame

Let x be a fixed positive odd integer, x₀=x,
xᵢ₊₁=(3xᵢ+1)/2^{aᵢ}, aᵢ=v₂(3xᵢ+1).
Put Aᵢ=Σ_{t<i}aₜ, Pᵢ=2^{Aᵢ}, Hᵢ=3^i, C₀=0.
Native Gamma has

\[
 C_{i+1}=3C_i+P_i,\qquad P_i x_i=H_i x+C_i.
\]

The J*0 source has one N-encoded origin and an occurrence-specific
clock; the word cylinder does not change the origin. Parent IC's
moving Chebyshev circle is Zᵢ=e(Θᵢ), e(t)=exp(2πit),
Θᵢ=ηPᵢxᵢ, with full winding recorded. Its exact operation is
Θᵢ₊₁=3Θᵢ+ηPᵢ, Zᵢ₊₁=e(ηPᵢ)Zᵢ³. η may be any real
constant; our exact probes use rational η=p/m. Do **not** divide
a phase modulo 1 by 3^i; the lifted winding is essential.

Define the native moving slope reciprocal and pressure coordinate
\[
 Q_i=P_i/H_i,\qquad W_i=\Theta_i/(\eta H_i)=Q_i x_i
       =x+C_i/H_i \quad (\eta\ne0).
\]
Equivalently define W directly if η=0. The normalized twist is
\[
 p_i=Q_i/3>0,\qquad W_{i+1}=W_i+p_i,\qquad
 Q_{i+1}=\frac{2^{a_i}}3Q_i .
\]
The circle Uᵢ=e(ηWᵢ) obeys Uᵢ₊₁=e(ηpᵢ)Uᵢ.
The continuous moving-frame degree-three action has become a
translation in the unwrapped chart. No independent random twist or
externally supplied clock has appeared. The scalar native pressure
through clock n is
\[
 L_n=\sum_{i<n}p_i=W_n-x=C_n/3^n .
\]
Admittantiae uses ΣQᵢ=3Lₙ. We retain that convention when comparing.
The path made of consecutive closed intervals [Wᵢ,Wᵢ₊₁]
has length Lₙ equal to its chord, a real oriented geodesic. Its
angular lift has length |η|Lₙ in turns (2π|η|Lₙ radians);
the projected circle need not be globally shortest. This is
a geometric representation of the exact discrete clock, not a
new continuous-time Collatz dynamics or a physical dimension.

## PI-02 — The actual integer chord remembers all three places

For clocks i<j, h=j−i, let G_{i:j} be Gamma for the **actual**
local letter word, with carry c_{i:j} and total exponent Aⱼ−Aᵢ.
Then composition of Gamma gives
\[
 D_{ij}:=W_j-W_i=Q_i c_{i:j}/3^h
      =2^{A_i}c_{i:j}/3^j .
\]
Here
\[
 c_{i:j}=\sum_{t=i}^{j-1}3^{j-1-t}2^{A_t-A_i}>0.
\]
Exactly the first summand is odd; exactly the last summand
is nonzero modulo 3. Thus c is coprime to 6, not an
undetermined measure or phase. With |p|ₚ=1/p,
\[
 v_2(D_{ij})=A_i,\qquad v_3(D_{ij})=-j,\qquad
 \boxed{|D_{ij}|_\infty |D_{ij}|_2 |D_{ij}|_3=c_{i:j}.}
\]
At other primes the valuations are those of c, so all remaining
local norms multiply to 1/c by ordinary integer factorization.
The sign for the reversed chord is explicitly reversed. This
is a native three-place product, not a replacement for the
rational full product formula. With clocks and total exponent,
the integer carry recovers the whole valuation word by parent
MC decoder (the final letter requires the total exponent).
No claim that the scalar c alone encodes the last letter.

For i<j<k,
\[
 D_{ik}=D_{ij}+D_{jk},\quad
 |D_{ik}|_2=|D_{ij}|_2=2^{-A_i},\quad
 |D_{ik}|_3=|D_{jk}|_3=3^k.
\]
The two ultrametric maxima are forced by strict valuation
ordering, not statistical independence. The path gives nested
dyadic balls 0+2^{Aᵢ}Z₂, a ray in the rooted dyadic residue
tree (length in discrete tree edges Aⱼ−Aᵢ), not a connected
metric geodesic in Q₂. For i≥1 xᵢ coprime to 3, hence
|Wᵢ|₃=3^i; the same chart diverges in Q₃.
Integer c is the exact coupling of real displacement, dyadic
depth and ternary clock. With pᵢ≥(2/3)^{i-j0}p_{j0}
for i≥j0, the minimum h-step chord is
\[
 c_{i:j}\ge3^h-2^h,\quad
 D_{ij}\ge Q_i(1-(2/3)^h).
\]
In a rectifiable infinite path D_{i,∞}≥Qᵢ. This is a lower
bound at each actual clock, not a divergent pressure lower bound.

## PI-03 — Primitive admittance makes the geodesic rectifiable, conditionally

The independently pinned AC-01–04 proof supplies a uniform
bound on **consecutive distinct** source windows. For heights
[2^j,2^{j+1}), m=floor(j/5), k=3m, classify k-letter
words by A≤5m. Complete exact integer cylinders occupy fraction
\[
 p_m=2^{-5m}\sum_{h=3m}^{5m}\binom{5m}{h}
 \le\beta^m,\quad \beta=1024/1125 .
\]
High words have target ≤2^{j+1}α^m+ρ^m−1,
α=27/32, ρ=27/8. They are coprime to 6 for k>0.
Distinct actual sources whose future k steps remain inside
the same window have distinct targets. Charge the last k
sources as roof, not free future observations. Thus the
number Nⱼ in the shell is at most
\[
 2^j\beta^m+(2/3)2^j\alpha^m+\rho^m/3+1+3m.
\]
Summing five-shell groups with s=31/16,t=1/32,c=27/256 gives
\[
 K_M=\frac{5\beta^M}{1-\beta}
 +\frac{10\alpha^M}{3(1-\alpha)}
 +\frac{sc^M}{3(1-c)}+\frac{st^M}{1-t}
 +3st^M\left(\frac M{1-t}+\frac t{(1-t)^2}\right).
\]
If all window sources are ≥2^{5M}, Σ 1/xᵢ≤K_M.
In particular K₀=171954853/2150997<80. The exact
inequality is inherited and independently rederived above;
its rational constant and finite cylinder census are independently
implemented here. This is not an independence assumption on valuations.

Using the native identity
\[
 W_n/x=\prod_{i<n}(1+1/(3x_i))<2^{40}
\]
for distinct source prefixes (log gain ≤K₀/3<80/3<40 log 2),
we get Lₙ<x(2^{40}−1). The primitive two-clock maximum
℘ᵢ of complementary unit cofactors obeys
(xᵢ−1)/8≤℘ᵢ≤3(xᵢ+1)/4 by CP;
for xᵢ≥3, xᵢ/12≤℘ᵢ≤xᵢ; at 1 raw ℘ᵢ=1.
With Yᵢ=1/℘ᵢ the actual sampled geodesic speed satisfies
\[
 (x/36)Y_i\le p_i<(2^{40}x/3)Y_i .
\]
The proof uses native source and next target, not simply a
small cofactor. A terminal boundary is recorded separately.
On hypothetical nonrepeat, ΣYᵢ≤12K₀, Σpᵢ finite,
Wᵢ→W∞>x, Qᵢ→0 and xᵢ→∞. AC shell decay also gives
ΣQᵢ^b,ΣYᵢ^b finite for b>39/40.
The explicit tail upper bound is
Σ_{i≥j}pᵢ≤2^{40}x K_M/3 if *all* tail states
are ≥2^{5M}. No claim that a future minimum is known.
Primitive expenditure and normalized primitive pressure are
different: ℘ᵢ grows with xᵢ whereas Qᵢ℘ᵢ is bounded
above and below by positive origin-dependent constants.

A repeated state forces eventual periodicity. Any cycle has
positive carry C with (P−H)y=C>0, so P/H>1. Raw
Q mass then diverges, even at the root. This gives the exact
raw dichotomy: finite real pressure iff infinite nonrepeat.
Stopped finite pressure at merger is a different convention.
Dyadically Wᵢ→0 on *every* raw path and Σpᵢ=−x in Q₂.
The real/2-adic pair on escape is (W∞,0), not a diagonal
rational. Q₃ divergence and p-adic nonconvergence at p≥5
for the pressure series follow from v₃(pᵢ)=−i−1 and
unit increments at other primes. No full adèle limit.

## PI-04 — Exact chiral pressure transport (not an unweighted letter frequency)

Write Lᵢ^±=Qᵢ(xᵢ±1). The two centered Chebyshev rotations
give exactly
\[
 \Delta L_i^+=p_i(2^{a_i}-2),\quad
 \Delta L_i^-=p_i(4-2^{a_i}),\quad
 Q_i-Q_{i+1}=p_i(3-2^{a_i}).
\]
Plus drive vanishes on A, minus drive on V (also steady S),
both are nonzero on D±. The two D orientations remain
parities of a≥3; the ternary sign does not specify its magnitude.
In a finite window [m,n), let M_F=Σ_{i in F}pᵢ for form F,
and B_F=Σ_{i in F}pᵢ(2^{aᵢ}−3) for F=D+,D−.
Then
\[
 \boxed{M_A-M_V-M_S-B_{D+}-B_{D-}=Q_m-Q_n.}
\]
This is the signed charge budget, not a declaration that the
three other forms are independent coordinates. The terminal S
must not be folded into V. Since A is exactly the decrease
sector, total variation of Q on that window is
2M_A+Q_n−Q_m. The plus rail monotone increment sums to
L_{m:n}+Q_n−Q_m; the minus rail retains its signed counterdrive.

On hypothetical infinite nonrepeat there is no S, endpoint
Q∞=0, all signed series are absolutely convergent (for
2^a pᵢ=Qᵢ₊₁). For length L=Σ_{i≥m}pᵢ,
\[
 M_A=Q_m+M_V+B_{D+}+B_{D-},\quad
 L=Q_m+\sum_{i≥m}p_i(2^{a_i}-2).
\]
This includes every carry, including arbitrary adaptive high
letters. Under the probability measure on clocks μᵢ=pᵢ/L
(not on an ensemble of origins),
\[
 \mathbb E_\mu(2^a)=3-Q_m/L,\quad
 2\mu(A)=1+Q_m/L+\sum_{D\pm}(2^{a_i}-4)\mu_i.
\]
So pressure-weighted A strictly dominates half the mass.
This does not specify raw time density or forbid arbitrary
rotation in the unnormalized original moving cubic phase.
Normalized rotation Uᵢ converges on nonrepeat; for any fixed
η its Cesàro mean tends to the limit of modulus one. This
is the opposite of asymptotic cancellation for that normalized
phase alone. Distinguish it from Zᵢ=e(η3^iWᵢ) and from
selected BBP Fourier decay.

## PI-05 — Riemann–Zappa on the native geodesic, with transport debt

Use parent MC block_zappa, derived from joint_zappa and its
raw marked base. At each ordered off-diagonal pair (i,j)
keep the original minus, plus and joint binary report
indicators I,I′ and J=I′−I, signed raw lag h=j−i,
block lag g, chiral block forms, lag-one exclusion
and source/target occurrence marks. Define three derived
positive weights (where D may be signed in the record):
\[
 u_p=p_i p_j,\quad u_Y=Y_iY_j,\quad u_c=p_i p_j|D_{ij}|.
\]
Define corresponding v weights by advancing both clocks.
D′−D=pⱼ−pᵢ, exact from the same source, no fitted angle.
Compute final target Y by an explicit one-arrow lookahead,
retaining its raw primitive/PP edge. On each lane,
\[
 \boxed{vI'-uI=uJ+(v-u)I'.}
\]
Retain both current and weight transport, not only uJ.
Apply to raw clocks, signed lag buckets, within/cross,
excluded and within/cross excluded at s=0,1,2 with
|h|^{-s}. For g≠0 coarse weights |g|^{-s} require the
exact raw-minus-coarse roof debt. Diagonal separately
recorded: I=I′=1, J=0, weight transport may be nonzero;
the pointwise chord weight is zero. The original off-diagonal
RZ and its exclusions are not altered. Do not equate these
weighted spectra with unweighted spectra or each other.

Pressure/admittance products are uniformly comparable on
distinct live prefixes by PI-03; signed differences need not
be. On hypothetical nonrepeat all pair channels absolutely
summable already at s=0 (and all s≥0). Let L be the full
geodesic length. Since |D|≤L and Σp=L,
Σ_{i≠j}|u_c J|≤L³ and Σ|v_c I′−u_c I|≤2L³;
similarly ≤L²,2L² for pressure and ≤(ΣY)²,2(ΣY)²
for admittance. For transport use Σ|v−u|≤Σ(u+v),
bounded by twice the respective power. Tails vanish by
absolute convergence, not necessarily by phase cancellation.
Ordered symmetric indicators paired with signed antisymmetric
chords would cancel by construction. We keep the signed
orientation separately and use positive real distance for
the geodesic weighting to avoid mistaking such a null for
spectral rigidity.

## PI-06 — The continuum chord energy and its exact finite carry

The continuous reference integral over the actual joined
pressure intervals is
\[
 \int_{W_0}^{W_n}\int_{W_0}^{W_n}|s-t|\,ds\,dt=L_n^3/3 .
\]
Partition it by Iᵢ=[Wᵢ,Wᵢ₊₁], length pᵢ.
On i<j the distance is t−s. Its average is precisely
Dᵢⱼ+(pⱼ−pᵢ)/2. On a diagonal square the integral is pᵢ³/3.
Therefore
\[
 \boxed{\frac{L_n^3}{3}=
 2\sum_{i<j}p_ip_j D_{ij}
 +\sum_{i<j}p_ip_j(p_j-p_i)
 +\frac13\sum_i p_i^3.}
\]
The left-endpoint RZ chord weight, the intra-interval
transport correction, and the diagonal are all necessary.
For n=1 the two off-diagonal terms vanish while the
continuum energy is nonzero. For the unit root the report
current vanishes but weight transport need not.
The same identity for any subwindow follows by translation.
Absolute convergence on nonrepeat permits the increasing
length limit with L∞³/3. This scalar is the **unmasked**
all-pairs reference energy, not the actual selected-report
correlation. It is exact from subdivision alone; its
universality is no proof of RZ mixing. The selected reports
and their masks are separate data in PI-05.

## PI-07 — What integer computational completeness does and does not pay

The step is total on positive odds. Its image lies among odds
coprime to 3 (and every such odd y has an inverse positive
odd x=(2^a y−1)/3 for suitable parity and sufficiently large a).
It is not surjective onto the entire positive odd carrier.
The stronger true finite completeness is the exact cylinder
theorem: every finite positive valuation word is realized
by a nonempty odd residue class modulo 2^{A+1}. This is
a finite language theorem, not Turing completeness or
arbitrary adaptive control along one fixed integer.

For a prescribed finite word, shifting the source by a
multiple d of its cylinder modulus gives Wᵢ′−Wᵢ=d.
Q, every chord, geodesic energy, each centered increment
and unmasked pressure transport coincide, while primitive Y,
source mark and relative gain can differ. Our alias control
tests this using the same exact word at two positive origins.

The inherited CA sparse-language mutant supplies an especially
sharp falsifier of the inference from finite completeness:
at one-based powers of two choose a∈{2,3} differing from the
current canonical source's next valuation, and a=1 elsewhere.
All finite prefixes are realized; their canonical positive
odd source representatives are nondecreasing and strictly
increase at every marker. No one positive integer can
realize the whole word. Yet Aᵢ≤i+2(floor(log₂i)+1),
Qᵢ≤4i²(2/3)^i, so real pressure is finite, the word's
Gamma recurrence is exact, and the 2-adic source converges.
No actual fixed positive origin is obtained. The second CA
control has fixed apparent integer source and near-constant
real W plus exact static congruences, but violates
Wᵢ₊₁−Wᵢ=pᵢ; in the tests its step is >4Qᵢ/3.
Both controls remain inadmissible as actual escape paths.
All finite words may act, but selecting one trajectory is
an additional chronological constraint.

**Frontier.** The integers are the exact domain of the
operation and supply the geodesic chart intrinsically. The
four-pole carry geometry can permit an unlimited number of
clocks at finite total pressure *if* actual nonrepeat exists.
This is a conditional necessary property, not proof that any
fixed origin realizes it. To exclude nonrepeat one needs
a source-sensitive dynamical restriction inconsistent with
finite pressure, or an actual forced common-mode diagonal
compatibility (CA-08), not just closure, rectifiability,
a complete finite valuation language, or vanishing tails
of derived weighted currents. To establish existence one
would need one fixed positive integer with an infinite
nonrepeat chronological certificate. General nontrivial
cycle exclusion is separate. No Collatz, RH, selected
normality, RO-R or OT-08 endpoint promoted.

See CLAIMS.md for disclosure status; VALIDATION.md and
RECEIPT.json for exact finite controls. Source pinning explicitly
distinguishes sibling stacks from this packet's parent.
