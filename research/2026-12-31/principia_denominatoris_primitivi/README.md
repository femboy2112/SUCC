# PRINCIPIA DENOMINATORIS PRIMITIVI

## Native cyclic denominator capacity, inverse integer suffix, and primitive impedance

2026-12-31 · Additive child of #1229 PRINCIPIA RIGIDITATIS COMMUNIS,
2058479baa73e29681a3fd62f06a6a2d4261fa5e.

**Verdict:** The full bipolar denominator module has exact order \(3^n\)
at each raw clock. Its new trit is determined by already-paid Gamma
history. Its cancellation credit is a literal inverse-integer decoding
horizon, not an assumed resource. Every nonzero denominator eventually
dominates the native two-clock primitive cofactor expenditure, with an
explicit fixed-origin exponential gap. This does *not* imply the
denominator capacity must be funded by that expenditure. The raw
steady loop and exact finite shadows refute several such shortcuts.
A source-normalized full-pole price recovers the existing Gamma pressure
dichotomy exactly; it does not prove Collatz or physical ER=EPR.

## DP-01 — The native denominator carrier is cyclic and triples

Fix a positive odd N-address x and actual accelerated Collatz
\(x_{i+1}=(3x_i+1)/2^{a_i}\), \(a_i=v_2(3x_i+1)\).
Use \(P_i=2^{A_i}, H_i=3^i, C_i\) the entire Gamma carry,
\(Q_i=P_i/H_i,\ W_i=Q_ix_i=x+C_i/H_i\).
Raw 1 continues; active stopping is separately carried by the parents.
Define the exact centered numerators
\[
 N_i^\sigma=P_i(x_i+\sigma),\quad
 L_i^\sigma=N_i^\sigma/H_i,\quad \sigma=\pm1.
\]
Their fractional residues live in
\[
 \mathcal D_i=(H_i^{-1}\mathbb Z)/\mathbb Z
 \simeq \mathbb Z/H_i\mathbb Z,
 \quad r_i^\sigma=N_i^\sigma\bmod H_i.
\]
Here the order of the residue is precisely the reduced denominator
\(d_i^\sigma=H_i/\gcd(H_i,N_i^\sigma)=H_i/\gcd(H_i,x_i+\sigma)\).
The zero minus rail has order one, weight zero; its zero flag is retained.
Since \(N_i^+-N_i^-=2P_i\) is coprime to 3, the two residues
generate all of \(\mathcal D_i\). In fact at least one has full order
\(H_i\), and for i>=1 exactly one is a unit modulo 3. Thus the
minimal additive subgroup containing both fractions modulo one has
order
\[
 \boxed{D_i=\operatorname{lcm}(d_i^-,d_i^+)=3^i.}
\]
The equality also holds at i=0 with the trivial group.

The canonical inclusion \(\mathcal D_i\hookrightarrow \mathcal D_{i+1}\)
of the actual fractions corresponds to multiplication by 3 in
residue coordinates. Its quotient is cyclic of size 3:
\[
 0\to \mathbb Z/H_i\to \mathbb Z/(3H_i)\to
 \mathbb Z/3\to0.
\]
This is an exact sequence of finite additive groups, not a tensor
factorization or entanglement statement. The colimit under the inclusions
is the group of 3-primary fractions modulo one; no infinite computation
is executed by forming it.

The actual two-pole extension is not inclusion alone. The exact
signed carry from the native Gamma arrow gives
\[
 \begin{aligned}
 N_{i+1}^-&=3N_i^-+P_i(4-2^{a_i}),\\
 N_{i+1}^+&=3N_i^++P_i(2^{a_i}-2).
 \end{aligned}
\]
Let \(c_-(a)=4-2^a,c_+(a)=2^a-2\). Reducing modulo \(3H_i\)
gives the complete residue transition using only the previous
residues, paid \(P_i\), and actual letter \(a_i\). The new quotient
trits (mod 3) are
\[
 (r_{i+1}^-,r_{i+1}^+)\bmod3=
 \begin{cases}
 (2P_i\bmod3,0),&a_i\text{ odd},\\
 (0,2P_i\bmod3),&a_i\text{ even}.
 \end{cases}
\]
Thus the newly revealed trit is fixed by the letter parity and
cumulative binary valuation parity; it is not an independent
input after the full word is known. All higher residue digits are
also computed by the exact extension above. This does not equate
group order with Shannon entropy or imply a constant bit/storage
cost for explicit representations. It distinguishes inherited
computability from purchased independent information.

For finite words with fixed Gamma, the denominator residues are
identical for every source in its cylinder: a source translated by
\(2P_n k\) translates the endpoint at clock i<=n by
\(2(P_n/P_i)H_i k\), which disappears mod \(H_i\) after multiplying
by \(P_i\). The original absolute source and primitive cofactors
do not disappear in the full object. Even distinct words can give
the same residues: the actual one-letter paths 3->5 (a=1) and
13->5 (a=3) have the same terminal denominator pair and residues,
but different Gamma and normalized primitive price. The quotient
trit does not decode the full letter.

## DP-02 — Cancellation credit equals actual inverse integer horizon

For any nonzero odd integer terminal t, execute the exact opposite
arrow backwards under the already-paid word:
\[
 z_n=t,\qquad z_i=(2^{a_i}z_{i+1}+1)/3.
\]
These are odd 2-adic rationals throughout (and positive for t>0).
If \(z_{i+1}=p/3^e\) is reduced with e>0, then
\(2^{a_i}p+3^e\) is coprime 3, so the reduced denominator of
\(z_i\) is exactly \(3^{e+1}\). When e=0, the new denominator is
either one or three. Thus the inverse integer steps form exactly
one initial suffix of the reversed tape; after the first fractional
step each following reverse step necessarily triples the denominator.
There is no later compensation in this inverse direction.

Write \(\ell_n(t)\) for the number of consecutive integer steps
from the terminal, before the first fraction (n if none).
Telescoping the reverse word yields
\[
 z_0=(C_n+P_nt)/H_n,\qquad
 \boxed{d_n(t)=3^{n-\ell_n(t)},\
 \ell_n(t)=\min(n,v_3(x_n+t)).}
\]
The second expression holds when \(x_n+t\ne0\), since
\(C_n+P_nt=P_n(x_n+t)-H_nx\). If the latter centered rail is
zero, the full shadow is \(-x_i\), all reverse steps integer, and
\(\ell_n(t)=n\). The t=-1 anchor is signed, not a positive dual
trajectory. The t=3 anchor fails integrality on the first reverse
step: \(d_n(3)=3^n\) exactly (also at n=0 by convention).

For the two primitive anchors t=±1 set \(c_i^\sigma=\ell_i(\sigma)\)
and \(\delta_i^\sigma=i-c_i^\sigma\). These are integer counts of
the freely realized reverse suffix and the remaining fractional
clock debt, respectively. Both are zero at i=0. Their exact forward
change is
\[
 \delta_{i+1}^\sigma-\delta_i^\sigma
 =1+c_i^\sigma-c_{i+1}^\sigma.
\]
A forward change may be negative, zero or positive; the inverse
no-recovery result does not assert forward monotonicity of each
individual denominator. The bipolar counts satisfy
\[
 \min(c_i^-,c_i^+)=0,\quad
 d_i^-d_i^+=3^{2i-c_i^--c_i^+}.
\]
Preserve the signed zero credit as full length, not a valuation
of zero. For a nonzero rail the elementary bound
\(x_i+1\le(3/2)^i(x+1)\) gives
\(d_i^\sigma\ge2^i/(x+1)\). Thus
\[
 \delta_i^\sigma\ge i\log_3 2-\log_3(x+1).
\]
Asymptotically at least \(\log_3 2\) of the trits remain fractional
on each nonzero rail, and one pole retains all i trits. A nonzero
rail can have d=1 only for \(2^i\le x+1\). This is a finite
source-dependent exhaustion of *full integer suffix coverage*,
not exhaustion of the full denominator module.

Moving-origin hostile family \(x=2^{k+1}-1\): exactly the first
k letters are 1, \(x_i+1=2^{k+1-i}3^i\) for i<=k. The plus
anchor stays integer throughout all these prefixes while the
other denominator is full. Hence no origin-independent clock
bound on this coverage is possible. Root 1: minus rail is zero
and reverse integer credit i, plus denominator \(3^i\), raw
module still triples forever.

## DP-03 — Quantify the primitive-relative denominator gap

Use the native two-clock primitive maximum \(\Pi_i\) of the unit
cofactors of both \(x_i\pm1\) and \(x_{i+1}\pm1\), with its
paid one-arrow lookahead. Inherited CP/AC proves
\[
 (x_i-1)/8\le\Pi_i\le3(x_i+1)/4,\quad
 x_i/12\le\Pi_i\le x_i,\quad Y_i=1/\Pi_i.
\]
The second inequality extends to the root (\(\Pi_i=1\)).
Define the price observable on nonzero poles
\[
 R_i^\sigma=\frac{\Pi_i}{d_i^\sigma}
            = \frac{1/d_i^\sigma}{Y_i},
\]
and set it to zero on the marked zero rail. This is the ratio of
denominator admittance to the already defined primitive admittance;
no assumption about an actual resource purchase.

From \(d_i^\sigma\ge H_i/(x_i+\sigma)\) and the raw elementary
growth bound (valid also on all cycles), derive unconditionally
\[
 \boxed{R_i^\sigma\le \tfrac34(x+1)^2(3/4)^i,\quad
 \sum_{i\ge N}R_i^\sigma\le 3(x+1)^2(3/4)^N.}
\]
Equivalently the *denominator demand relative to primitive
expenditure* on any nonzero pole exceeds
\(\frac{4}{3(x+1)^2}(4/3)^i\). Not only is d large; it
outruns the actual primitive cofactors at fixed source.

The full pole yields a sharper price, independent of which sign
is selected:
\[
 R_i^{\rm full}=\min_{\sigma:\,L_i^\sigma\ne0}R_i^\sigma
   =\Pi_i/H_i\le\tfrac34(x+1)2^{-i}.
\]
For i>=1 with both rails nonzero,
\(3^{c^-+c^+}\le x_i+1\). Hence the joint price satisfies
\[
 R_i^-R_i^+\le \tfrac9{16}(x+1)^3(3/8)^i
\]
(and trivially if one is zero, or i=0). This joint estimate
uses the *shared* ternary cancellation constraint, stronger than
multiplying two generic \((3/4)^i\) bounds.

For any positive rational compatible shadow \(z\le B\) from RC-02,
its reduced denominator q must satisfy \(q\ge2P_i/(x+B)\).
Therefore
\[
 \boxed{\Pi_i/q\le \Pi_i(x+B)/(2P_i)
      \le \tfrac38(x+1)(x+B)(3/4)^i.}
\]
No shadow existence is asserted by this implication. In particular
for every finite source-dependent B and constant K, eventually
no shadow with \(z\le B\) and \(q\le K\Pi_i\) can match the full
tape. The corresponding general polynomial budget obeys
\[
 \frac{\Pi_i^p}{q}\le
 \tfrac12 (x+B)[\tfrac34(x+1)]^p
 [(3/2)^p/2]^i,\quad p\ge0.
\]
Thus every fixed p below \(\log 2/\log(3/2)\) is obstructed.
For the full pole replace q by \(H_i=3^i\) and the threshold
is \(\log 3/\log(3/2)\). These are sufficient thresholds from
elementary growth bounds, not claimed optimal for fixed nonrepeat
or as a physical complexity exponent.

**Boundary:** this does not prove the native process has budget
\(K\Pi_i\), or any such polynomial. In fact terminal 3 reverse
anchors exactly realize q=H on every prefix for every raw origin.
On every distinct prefix AC-04 gives \(W_i<2^{40}x\) so
\(z^{(3)}_0=C_i/H_i+3Q_i\le(4\cdot2^{40}-1)x\).
A single source-dependent real cap therefore contains *all*
these finite exact positive witnesses, with exponential
denominator and no additional independent input beyond the paid
word. Any proposal that a bounded real cap alone bounds their
denominators, or that primitive expenditure pays for them with
linear capacity, is false as a model of arbitrary long distinct
prefixes if claimed without further hypotheses. On the actual
raw root, denominator/primitive ratio divergence is unconditional,
although the positive real cap cannot hold forever there
(RC/AC). No existence of an infinite nonrepeat trajectory is asserted.

## DP-04 — Source-normalized full pole retains the exact pressure dichotomy

The low price itself cannot discriminate escape from repetition
(it decays exponentially even at 1). Restoring the original
binary Gamma scale, with no arbitrary fitted normalization, gives
\[
 \boxed{P_i R_i^{\rm full}=Q_i\Pi_i.}
\]
On a distinct prefix \(x/12\le P_i R_i^{\rm full}<2^{40}x\)
by AC-04/05 and the primitive estimate. On hypothetical infinite
nonrepeat this uniform bound holds indefinitely. If any state is
repeated the deterministic map is eventually periodic; over its
period the exact positive carry implies \(P/H>1\), so \(Q_i\Pi_i\)
diverges to infinity (Pi>=1). Consequently boundedness of the
source-normalized full-pole observable is equivalent to infinite
nonrepeat. This is the already-established Gamma pressure
dichotomy now recovered from exact denominators plus authentic
primitive admittance and binary source transport, not a proof
that either behavior must occur. At root 1 price is \(3^{-i}\)
and restored price \((4/3)^i\).

Finite report aliases retain all denominator residues and orders
when their words agree, but the absolute pair_max and ratio need
not agree. Along one word cylinder the endpoint is unbounded
across origins and \(\Pi_i\ge(x_i-1)/8\) there, hence the
primitive-relative ratio for the full pole is unbounded across
moving origins, unlike its fixed-origin cap. Preserve both views.

## DP-05 — Riemann–Zappa refinement by native denominator residue

Carry every original raw Ping-Pong pair, sign pole and report
collision; keep all unweighted, primitive, signed and
inverse-denominator parent spectra. Replace neither the reports
nor the chronological marks. For an ordered pair i!=j and
signs sigma,tau, set \(u=R_i^\sigma R_j^\tau\),
\(v=R_{i+1}^\sigma R_{j+1}^\tau\).
For original indicator I before, I' after, the exact weighted
motion is \(vI'-uI=u(I'-I)+(v-u)I'\). The second term is
primitive-relative denominator transport. Retain frozen,
transport, absolute, excluded, within/cross and coarse/roof
terms at lag exponents s=0,1,2. Absolute convergence of the
raw ordered pair series with \(|i-j|^{-s}\) holds for every
real s>=0 by DP-03 (including actual-motion sums);
the exact finite implementation handles the stated integers.

A further, distinct report uses the additive group inclusion:
for *nonzero* rails, \(K_{ij}^{\sigma\tau}=1\) iff their
fractions agree modulo one. Test exactly by
\[
 r_i^\sigma H_j=r_j^\tau H_i.
\]
Zero rails have a separate marker and contribute no price.
In any common modulus \(H_N\), the finite average of the
characters of that group on the difference is exactly this
equality indicator: the geometric sum is zero for nonidentity,
one at identity. No quantum states or physical Fourier apparatus
are implied. It refines the existing report, not its replacement.

Equal residues have equal orders d. For i<j a nonzero match
implies
\[
 2^j\le(x+1)d\le(x+1)3^i.
\]
Every fixed denominator residue on a nonzero rail therefore
has a finite return horizon (even on periodic trajectories).
In particular two full-order poles at distinct clocks cannot
match, because their orders are \(H_i\ne H_j\). This resolves
computational chronology even if the original observer sees
the same report on each clock. It is not state recurrence
exclusion: at raw 1 every original report may coincide while
all nonzero plus poles have distinct orders.

For the additional screen compute \(uIK\) and \(vI'K'\) before
and after. Keep the removed values \(uI(1-K)\) and
\(vI'(1-K')\), and their signed motion separately so
original = screened + removed exactly at every lag. The
raw-1 off-diagonal screened sum is zero, the inherited
raw report history is still present. This is a lawful finite
denominator clock discriminator, not a proof of quantum
decoherence or of the diagonal equality of real/Q2 completions.

## DP-06 — Obstruction and next decisive probe

DP-01 establishes the supply of denominator group capacity is
unbounded at *every* raw origin, even 1. DP-02 shows exactly how
much terminal integer accessibility is lost forward and how the
already-paid word reconstructs it in reverse. DP-03 establishes
a load gap rather than proves a physical or intrinsic payment
limit. The previously certified finite rational shadows,
deterministic trit extension, moving-origin family, root and
same-word/projected aliases prevent us from identifying capacity
with either fresh entropy or cofactor magnitude.

The unresolved issue is fixed-source common-mode compatibility:
why would a hypothetical infinite nonrepeat require a bounded
diagonal realization, or violate some *different* native
constraint not satisfied by these exact rank-zero finite
witnesses? Neither the linear primitive threshold nor the new
denominator spectrum is sufficient. Look for a constraint on
the **chronological placement of the inverse-integer suffix
credit**, coupled to source rank and the signed compensation
corrections, rather than the growing group order itself.
A valid result must distinguish actual infinite escape from
the raw root and must tolerate these exact finite price-one
shadows. No Collatz, general cycle, OT-08 or EHHS/physical
ER=EPR proof is asserted.

TLICA: direct contact with full Gamma/primitive source; finite
inverse and quotient status determined; distinct word aliases
and the zero-rail mask disclose source-map limits; complement
identification remains open. No inference of truth from
spectral amplitude/coherence.

Code: observational_succ/talisman_primitive_denominator.py.
Natural mark namespaces 54–55. Probe.py emits deterministic
compact receipt and --full emits streaming exact JSONL of
all original histories, residue transitions, inverse shadows
and marked pair data. Run from repo root with PYTHONPATH=.
