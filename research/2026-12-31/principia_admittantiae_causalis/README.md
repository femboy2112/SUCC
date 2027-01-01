# PRINCIPIA ADMITTANTIAE CAUSALIS

## Injective Gamma compression, finite fixed-origin pressure, and primitive admittance

2026-12-31 · Exact additive child of #1221,
03636bd68bbe5a28c1a453319f208546e112c71c.

**Load-bearing question:** can the already exhausted N-encoded source
force enough intrinsic primitive admittance to recharge Gamma indefinitely?
We derive a stronger adaptive *upper* bound using injectivity of future
images on a distinct trajectory, a two-rail admittance identity, a finite
real carry iff nonrepeat criterion, and a moving-origin counterfamily
to a universal post-exhaustion lower rebound. No global Collatz proof,
Turing universality, physical ER=EPR or priority/novelty claim.

All states are positive odd integers in the accelerated native Collatz
carrier, \(T(x)=(3x+1)/2^a\), \(a=v_2(3x+1)\).
Raw state 1 continues; stopped active conventions from #1217--1221
are unchanged. Gamma, PP, original occurrence/pair marks and signed
currents are retained. A "distinct window" is a sequence of consecutive
raw source states with no repetitions *inside the window*. It need not
be a full trajectory or have any certified future beyond its last state.

## AC-01 — Native finite-word compression: count the integer aperture,
not a statistical trajectory

For any finite valuation word \(w=(a_0,\ldots,a_{k-1})\), put
\(A=\sum a_i\), \(P=2^A\), \(H=3^k\) and parent Gamma carry C.
The exact word cylinder is one odd residue modulo \(2^{A+1}\).
The cylinders of different length-k words are disjoint and cover
positive odds (no probabilistic assumptions on the actual orbit).

Fix a nonnegative dyadic shell index j, \(X=2^{j+1}\), and
\(m=\lfloor j/5\rfloor\), \(k=3m\).
Define low valuation words by \(A\le5m\). Since \(5m\le j\),
every low cylinder is counted in the entire odd integer aperture
\(1\le x<X\) with exact multiplicity \(X/2^{A+1}\).
For m=0 the sole empty word is low.
For m>0 the total low fraction of odd states is
\[
 p_m=\sum_{a=3m}^{5m}\binom{a-1}{3m-1}2^{-a}
 =2^{-5m}\sum_{h=3m}^{5m}\binom{5m}{h}.
\]
The first equality counts positive compositions of a into 3m
letters. The second follows by matching the 3m-th success to
position a in a length-5m binary string: a fixed such string has
\(\binom{a-1}{3m-1}\) prefixes and \(2^{5m-a}\) suffixes.
This is a counting identity on the integer aperture, not an
assertion of random valuations along a particular path.

With \(z=3/4\), use \(1_{A\le5m}\le z^{A-5m}\) and the
nonnegative geometric word sum:
\[
 p_m\le z^{-5m}
       \left(\sum_{a\ge1}2^{-a}z^a\right)^{3m}
 =\left(\frac{1024}{1125}\right)^m=\beta^m.
\]
Thus at most \(Xp_m/2\) actual path sources can be low, provided
the sources are distinct. All positive integer and chronology
constraints remain intact; no fixed source is replaced by the
aperture to infer probabilities about it.

For a high word \(A>5m\), the exact affine target is
\[
 T^k(x)=3^kx/2^A+C/2^A
 \le X\alpha^m+\rho^m-1,\qquad
 \alpha=27/32,\quad\rho=27/8.
\]
Indeed \(C/P=\sum_{h=1}^{k}3^{h-1}/2^{a_{k-h}+\cdots+a_{k-1}}
 \le(3/2)^k-1\), by all letters >=1. For k>0 every target
is coprime to 6, regardless of its source, by the native odd map.
For real Y>=0, at most \(Y/3+1\) positive coprime-to-six integers
lie at or below Y; exact count implemented by quotient/remainder.
For m=0 there are no high words.

## AC-02 — Injectivity of future images on one distinct trajectory

For a distinct finite window \(x_0,\ldots,x_{N-1}\), whenever
\(i+k<N\), the realized \(T^k(x_i)=x_{i+k}\) are distinct.
Consequently high source states in the integer aperture cannot
share one of the compressed outputs. Drop the last k window sources
from the target count; charge at most k separately even if they
fall inside the shell. This is an explicit chronology roof,
not assumed knowledge of their future. No positivity or distinctness
of the future beyond the window is needed.

Let \(N_j\) be the number of source states of the window in
\([2^j,2^{j+1})\). AC-01 bounds even the number in the entire
integer aperture below X. Thus
\[
 N_j\le 2^j p_m+\#\{y\le X\alpha^m+\rho^m-1:(y,6)=1\}+3m,
\]
with high count zero for m=0. In particular,
\[
 N_j\le 2^j\beta^m+\tfrac23 2^j\alpha^m+
          \rho^m/3+1+3m. \tag{1}
\]
The same upper bound holds for all source states below X by
the identical counting argument. On an infinite nonrepeat one
can omit the boundary entirely. The proof is of an exact
deterministic sparsity restriction, not equidistribution.

Since \(\beta^8<1/2\) and \(\alpha^8<1/2\), (1) gives
\[
 \#\{i:x_i\le X\}=O(X^{39/40})
\]
uniformly over distinct windows and X>=1 (enlarge X to its
next dyadic aperture, use
\(\lfloor\lfloor j/5\rfloor/8\rfloor=\lfloor j/40\rfloor\);
the additive \(\rho^m<2^{2m}\) and 3m are smaller order).
No optimization or claim that 39/40 is the best exponent.
Independent mixed sources can collide (e.g. 3 and 13 both map
to 5); applying injectivity of this proof to such a mixture is
invalid. This is exactly the fixed-trajectory discrimination
missing from mere finite word completeness.

## AC-03 — Uniform finite reciprocal-height budget, even for adaptive motifs

Group shells \(j=5m+r,\ 0\le r<5\).
Equation (1) gives
\[
 \sum_{i}1/x_i\le\sum_j N_j/2^j
 \le \sum_{m\ge0}\sum_{r=0}^4
 \left[\beta^m+\tfrac23\alpha^m+
 \tfrac13(27/256)^m2^{-r}+(1+3m)32^{-m}2^{-r}\right].
\]
All terms nonnegative, so this holds for every finite distinct
consecutive source window, including a single terminal 1.
Put \(s=31/16=\sum_{r=0}^4 2^{-r}\), \(t=1/32\), \(c=27/256\).
The geometric sums evaluate exactly to
\[
 K=\frac5{1-\beta}+\frac{10/3}{1-\alpha}
    +\frac{s}{3(1-c)}+\frac{s}{1-t}+\frac{3st}{(1-t)^2}
 =\frac{171954853}{2150997}<80.
\]
Therefore
\[
 \boxed{\sum_{\text{distinct native window}}1/x_i\le K<80.}
\]
This is uniform in the source, duration, adaptive valuation
changes and initial height. It uses *only* finite native
word cylinders, future injectivity inside a certified distinct
window, and an explicit paid boundary. No assumption of
eventual convergence, independent sampling, density theorem,
or global ability to predict distinctness.

A window whose every state is at least \(2^{5M}\) has the
sharper exact tail cap
\[
 K_M=\frac{5\beta^M}{1-\beta}+\frac{10\alpha^M}{3(1-\alpha)}
 +\frac{s c^M}{3(1-c)}+\frac{s t^M}{1-t}
 +3s t^M\left(\frac{M}{1-t}+\frac{t}{(1-t)^2}\right).
\]
It tends to zero as M→∞. On infinite nonrepeat, the
minimum remaining state tends to infinity by distinctness.
This does not claim that future minimum is known from current
state. The count exponent also implies \(\sum_i x_i^{-p}\)
finite for every real \(p>39/40\), by dyadic shell comparison.

## AC-04 — From n^(1/9) upper mass to total finite Gamma pressure

Retain the absolute Gamma coordinate \(Q_i=P_i/H_i\), where
\(P_i=2^{\sum_{j<i}a_j}\), \(H_i=3^i\). On a fixed-origin
trajectory define \(W_i=Q_i x_i\), so \(W_0=x\).
The native arithmetic identity is
\[
 W_{i+1}=W_i+Q_i/3,\quad
 W_n=x+\tfrac13\sum_{i<n}Q_i,\quad
 \frac{W_n}{x}=G_n=\prod_{i<n}(1+1/(3x_i)).
\]
For a distinct source prefix, AC-03 implies
\[
 \log G_n\le \frac13\sum_{i<n}1/x_i\le K/3<80/3.
\]
Since \(\log2>2/3\), \(G_n<2^{40}\). Thus
\[
 \boxed{\sum_{i<n}Q_i<3x(2^{40}-1).} \tag{2}
\]
All constants derived, deliberately coarse. This is a uniform
fixed-origin bound on *normalized* Gamma carry for arbitrarily
long distinct source prefixes, stronger than the n^(1/9) bound
of IC-04b; not a bound on raw primitive exposure.

On infinite nonrepeat the real mass \(\sum Q_i\) is finite,
\(W_i\) has a finite positive limit \(W_\infty\in[x,2^{40}x]\)
and \(Q_i=W_i/x_i\to0\) pointwise, not just in density.
In particular
\[
 A_i-i\log_2 3\longrightarrow-\infty .
\]
For any \(p>39/40\), \(\sum Q_i^p<\infty\).
For any \(0<\gamma<40/39\), choose \(p>39/40\) with
\(\gamma p\le1\). The set \(Q_i\ge i^{-\gamma}\) has
density zero: in a tail i>=M, among i<=n each such event
contributes at least \(n^{-\gamma p}\) to the finite p-mass,
so their proportion is bounded by the vanishing p-mass tail
times \(n^{\gamma p-1}\le1\). Consequently a density-one
deficit beyond \(\gamma\log_2 i\) holds for every such gamma.
No claim of a uniform pointwise rate. The explicit conditional
tail bound also gives \(\sum_{\text{tail}}Q_i\le2^{40}x K_M\)
if *all* tail states are at least \(2^{5M}\).

### AC-04b — Real/2-adic carry dichotomy

For every infinite native positive odd trajectory, \(Q_i\)
is rational with odd denominator and \(v_2(Q_i)=A_i\ge i\).
The series \(\sum Q_i/3\) is thus always convergent 2-adically,
with value \(-x\) by \(W_n=Q_nx_n\to0\) in that completion.

In the real completion the same series is convergent iff the
trajectory is nonrepeating. Sufficiency is (2). Necessity:
a repeated state implies an eventual odd cycle. Over any
cycle, its positive Gamma carry gives \(P y=H y+C\), C>0,
hence \(P/H>1\); the Q factors grow geometrically once the
cycle repeats, including the steady state 1. This gives an
exact convergence criterion on raw Gamma, not an algorithm
for deciding it. The real value on a hypothetical escape is
positive, while the 2-adic value is -x; these are different
completions and not a demonstrated diagonal rational
identification or contradiction. No illicit interchange of
real and 2-adic limits.

## AC-05 — Native primitive admittance and dual normalized rails

Let \(\mathcal P_i\) be the inherited two-clock maximum of
the unit cofactors of \(x_i\pm1\) and \(x_{i+1}\pm1\).
Parent CP proves \((x_i-1)/8\le\mathcal P_i\le3(x_i+1)/4\).
Define the raw primitive admittance \(Y_i=1/\mathcal P_i\);
for a live state x_i>=3,
\[
 \frac{x_i}{12}\le\mathcal P_i\le x_i,\quad
 \frac{1}{x_i}\le Y_i\le \frac{12}{x_i}.
\]
Raw terminal pair_max=1, so the upper reciprocal bound also
holds at 1. Individual unit cofactors may stay small and
cannot replace the pair maximum. On any distinct native window
\(\sum Y_i\le12K<960\). On fixed-origin nonrepeat,
\[
 \frac{x}{12}\,Y_i\le Q_i\le 2^{40}xY_i,\qquad
 \boxed{x/12\le Q_i\mathcal P_i<2^{40}x.}
\]
This is a lower bound on *normalized primitive exposure per
clock*, not on Q alone. Both Q and Y are summable, whereas their
reciprocal scale (primitive expenditure) diverges. The bound
comes from the actual opposite-rail PP geometry, not a finite
residue guess.

Write the native rails exactly as
\(x_i-1=2^{b_i}3^{d_i}u_i\),
\(x_i+1=2^{p_i}3^{q_i}v_i\), with zero marker at 1.
Normalize each by the same Q:
\[
 L_i^\pm=Q_i(x_i\pm1),\quad
 L_i^++L_i^-=2W_i,\quad L_i^+-L_i^-=2Q_i.
\]
Each signed rail increment is exactly
\[
 L_{i+1}^\pm-L_i^\pm=Q_i/3\pm(Q_{i+1}-Q_i).
\]
Thus on nonrepeat the normalized two rails coalesce to the same
finite positive \(W_\infty\), with finite total variation
by \(\sum Q_i<\infty\) and \(\sum|Q_{i+1}-Q_i|\le2\sum Q_i\).
This is *normalized* coalescence; it neither implies merger nor
identifies the physical EHHS. Primitive exposure can instead
grow without bound: prior quadratic lower floor still holds.
The raw binary/ternary loss and signed PP/Gamma carrier
are retained; derived admittance is not a replacement.

### Raw/stopped fate test

A merger into 1 has finite active-stop admittance and infinite
raw Gamma mass. A nontrivial cycle has infinite active-stop
admittance and infinite raw Gamma mass (positive periodic
primitive terms). Infinite nonrepeat has finite active-stop
admittance and finite raw Gamma mass. Thus the pair of series
again distinguishes the three fates, not a decision procedure.

## AC-06 — Counterfamily to a universal zero-digit rebound

Let \(r\ge1,\ k=2^r,\ x=2^{k+1}-1\). The first k letters
are exactly 1, by parent maximal A block, and its target is
\(y=2\cdot3^k-1\). At clock k the source quotient is exhausted:
\(2P_k=2^{k+1}>x\), \(r_k=x\); at the previous clock the
quotient was one. Since k is even, \(v_2(3^k-1)=2+r\):
base k=2, factor by successive squaring; each additional
factor \(3^{2^t}+1\equiv2\bmod8\) contributes exactly one.
Hence \(v_2(y-1)=3+r\) and the following maximal neutral
block has \(\ell=\lfloor(r+2)/2\rfloor\) complete a=2 clocks.
All its source digits are zero; all states are live.
By exact Gamma composition
\[
 Q_{k+j}=(2/3)^k(4/3)^j,\quad 0\le j<\ell,
\quad
 \sum_{j<\ell}Q_{k+j}
   =3(2/3)^k[(4/3)^\ell-1].
\]
As r→∞, length tends to infinity while its entire normalized
mass tends to zero (exponential in 2^r dominates exponential
in r). For any prescribed finite length and positive threshold
there is a genuine integer origin with an exhausted source and
a longer live neutral block paying less total Q than that
threshold. Refutes uniform positive post-exhaustion rebound
or universal per-clock lower bound over varying origins.
Does not construct an infinite nonrepeat fixed positive source,
nor refute every source-dependent lower bound. No future tape
or artificially inserted J rail.

## AC-07 — Riemann–Zappa admittance weighting and exact current debt

In the inherited marked pair record write before and after
indicators \(I,I'\) on minus, plus and joint report lanes,
raw signed lag h, block lag g, current \(J=I'-I\).
Use primitive weights \(u=Y_iY_j,\ v=Y_{i+1}Y_{j+1}\).
The product rule is exact:
\[
 vI'-uI=uJ+(v-u)I'.
\]
For the last target Y, compute and retain one explicit additional
native edge; no free target oracle or lost carry. All inherited
Gamma, PP, relative +1 response-weighted RZ, original marks, raw
lags/exclusions, source and target products and primitive current
transport/roof debts are retained. Raw and stopped admittance kept
separate. Derived weighted pair sum is not the original RZ.

Since \(|J|\le1\),
\[
 \sum_{i\ne j}|uJ|\le(\sum_iY_i)^2,\quad
 \sum_{i\ne j}|vI'-uI|\le(\sum_iY_i)^2+(\sum_iY_{i+1})^2.
\]
On infinite nonrepeat each sum of Y is finite and bounded by
960. Thus **absolute summability already at s=0**, and at
every real s>=0 by domination of \(|h|^{-s}\). This strengthens
the preceding conditional s>=2 result; the same argument now
holds for its inherited eta response weights since
\(\sum\eta_i\le K/3\). Tail contributions (one or both indices
late) vanish by ordinary absolute convergence. No unweighted
RZ, selected Fourier coherence, RH, physical ER=EPR conclusion.

The matched-report source alias control retains identical
valuation word and exact Gamma (and indeed identical Q mass),
while distinct native heights yield different primitive
admittance and normalized gain \(G_n\). This distinguishes
source-normalized forcing from source state. Original finite
report is not an oracle for either full primitive or admittance.

## AC-08 — Precise remaining rigidity hole

A hypothetical escaping trajectory would require finite real
Gamma mass, 2-adic carry -x, summable primitive admittance,
coalescing normalized opposite rails, yet ever-increasing raw
arithmetic height and infinite primitive expenditure. No proved
contradiction between those requirements here. The lower pressure
target is now especially sharp: derive *divergence* of normalized
Q mass for every nonmerging fixed positive origin, or derive an
independent incompatible intrinsic integer-completion condition.
This would exclude nonrepeat using AC-04. General nontrivial
cycle exclusion still separate. A universal lower rebound after
zero source digits is already refuted by AC-06; any survivor of
the lower-pressure program must be sensitive to the fixed
origin and its entire native chronology.

