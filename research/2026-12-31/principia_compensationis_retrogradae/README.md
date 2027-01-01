# PRINCIPIA COMPENSATIONIS RETROGRADAE

## Native bipolar inverse-integer credit overlap, resonance, and the Bernoulli spectral bridge

2026-12-31 · Exact additive child of #1231 PRINCIPIA DENOMINATORIS
PRIMITIVI, 5817371397cb8ec82babe1f61e963d25243765b6.

**Verdict.** The causal redistribution of the integer suffix credit is
exactly governed by a pole-dependent valuation distance. Genuine shared
clock length is bounded by the 3-depth of the incoming binary valuation
minus a threshold; large new integer accessibility at resonance is not
the same as large transfer. On distinct trajectories the primitive-weighted
credit variation, chronological traffic and exponential overlap charge
have finite explicit budgets. With zero masking, the variation
distinguishes eventual nontrivial cycles from nonrepeat and merger
into 1, but does not decide which occurs. The inverse-square lag sum
and a constructed open-path Green operator on an actual accessible
clock interval recover an exact finite Bernoulli correction, giving
a precise comparison with \(-2\zeta(-1)=\zeta(2)/\pi^2\).
No proof of Collatz, physical ER=EPR, EHHS, RH or OT-08.

## CR-01 — Rebase the terminal shadow rather than assume credit moves intact

Fix the positive odd N-encoded J*0 origin x. Write
\(x_{i+1}=(3x_i+1)/2^{a_i}\), \(a_i=v_2(3x_i+1)\).
Gamma scales \(P_i=2^{A_i}, H_i=3^i,Q_i=P_i/H_i\),
carry \(C_i\), \(Q_ix_i=x+C_i/H_i\).
The raw clock continues at 1; preserve the separate stopped/active
histories and all signed pole, pair and source markers.

For terminal odd integer t at clock i the reversed subtractive
shadow is \(z_j=(2^{a_j}z_{j+1}+1)/3\).
By DP-02 its consecutive inverse integer suffix length is
\[
 \ell_i(t)=\min(i,v_3(C_i+P_it)).
\]
Use the convention \(\ell_i(t)=i\) when the numerator is zero;
never evaluate a valuation of zero. Equivalently this is
\(\min(i,v_3(x_i+t))\) when that rail is nonzero, since
\(P_i(x_i+t)-(C_i+P_it)=H_ix\). The formula is for capped
depth, not equality of uncapped valuations. This keeps the
absolute source and the zero rail separately marked.

At i>=1 exactly one active anchor eta in \(\{-1,1\}\) has
positive formal credit \(c=\ell_i(\eta)\); \(\eta=-x_i\bmod3\)
as an odd sign, since \(x_i\) is a 3-unit. At i=0 both credits
are zero and no old anchor is selected. On arrow a, the new
selected sign is \(\sigma=+1\) if a odd, -1 if a even. The
other terminal sign fails integrality immediately. To extend
the new selected shadow one integer clock backwards, use
\[
 \boxed{t'=(1+\sigma2^a)/3,\quad
 c'=\ell_{i+1}(\sigma)=1+\ell_i(t').}
\]
The rebased integer \(t'\) need not equal either old sign.
It is determined by the actual new valuation letter, so this
decoding does not require any independent input.
The forward credit update is therefore not a two-state
conserved transfer rule by itself; the terminal anchor changes.

Set \(b_+=1,b_-=2\). The distance between the rebased and old
anchor has the exact 3-valuation
\[
 \boxed{r=v_3(t'-\eta)=v_3(a-b_\eta)}
 \quad(a\ne b_\eta);
 \qquad t'=\eta \iff a=b_\eta .
\]
Use r=infinity only as a symbolic identity case (None in code).
Proof: multiply the difference by 3 to obtain
\(1+\sigma2^a-3\eta\). If eta=+1, this is
\(\sigma2^a-2\); if eta=-1 it is \(\sigma2^a+4\).
Factor out respectively 2 or 4 and use
\(v_3(2^k-(-1)^k)=1+v_3(k)\) for k>0. This elementary identity
follows by writing \((-2)^k-1\), extracting the part of k
coprime to 3 by the geometric sum, and noting that cubing a
number congruent to 1 mod 3 raises the valuation of its
difference from 1 by exactly one. The case a=1, eta=-1
uses the direct difference 2 and depth zero. The equality
case is exactly a=1 on plus or a=2 on minus, the homogeneous
A or V rail (including raw zero at 1).

## CR-02 — The exact ultrametric overlap law and chronological traffic

Write \(l=\ell_i(t')=c'-1\). The two affine numerators for old
and rebased anchors differ by \(P_i(t'-\eta)\), whose 3-depth
is r. By the elementary unequal-valuation rule, after truncating
at i:

- identity case t'=eta: l=c;
- r<c: l=r (retirement);
- r>c: l=c (retention, also when c=i);
- r=c: l>=c, with strict increase possible only if c<i
  (resonance; if c=i it is capped).

This uses the complete integer numerator in the equality case
and does NOT assume the cancellation residual vanishes.
Consequently
\[
 \boxed{\min(c,l)=\min(c,r)}
\]
with the identity convention. This is a theorem about the
complete already-paid word, not a fitted statistic.

The old accessible clock interval is
\(I=[i-c,i)\cap\mathbb Z\); the new is
\(I'=[i+1-c',i+1)\cap\mathbb Z\).
Define the actual shared paid clock count
\(O=|I\cap I'|=\min(c,l)\).
For i=0 set O=0 and no prior anchor.
The newly included latest clock i is always present in the
formal new suffix. The additionally unlocked older clocks
are \(U=|(I'\setminus I)\setminus\{i\}|=l-O\), and retired
clocks are \(E=|I\setminus I'|=c-O\).
Hence
\[
 \boxed{c'-c=1+U-E,\quad UE=0.}
\]
Strict unlocking U>0 is possible precisely within the
resonance case (it is not guaranteed there).
Forward net debt obeys the previous DP equation
\((i+1-c')-(i-c)=E-U\).
Same-pole homogeneous a=1 or 2 gives \(O=c,U=E=0\).
A low-letter nonhomogeneous rebase can retire large credit.

On shared clocks the two backwards shadows need not have
equal integer values. At a backward distance j from clock i
their exact signed difference is
\[
 \frac{2^{A_i-A_{i-j}}}{3^j}(t'-\eta).
\]
Both values are integers on j<=O and agree iff the anchor
difference is zero. Retain every such original clock and
both integer values; a cross-pole overlap is shared
integer *accessibility*, not identical states transported
without change. This is the operational refinement of the
previous word “redistribution.”

If eta differs from sigma they are different poles, so
identity t'=eta is impossible. Whenever O>=1,
\[
 3^O\mid(a-b_\eta),\quad 3^O\le |a-b_\eta|,
 \qquad O\le\log_3(a+2).
\]
In fact a-b_eta>=3^O in this case. For small a=1,2,3 no
nonzero cross-pole shared clocks occur. Deep joint integer
accessibility across poles requires an exponentially large
valuation letter in its shared depth. It does not require
an equally large *new* suffix credit, which may be revealed
by resonance instead. Since \(a\le\log_2(3x_i+1)\), cross
overlap is at most logarithmic in the valuation and doubly
logarithmic in the state (explicit formula above).
The same valuation-distance limit applies to nonhomogeneous
same-pole overlap; the homogeneous identity is exempt.

An immediate reset control: if a is divisible by 3,
the rebased anchor \(t'\) is divisible by 3 (reduce
\(1+\sigma2^a\) modulo 9). At i>=1, \(x_i\) is a unit
modulo 3, so \(\ell_i(t')=0\) and \(c'=1\).
At i=0 the residual credit is also zero by the clock cap.

## CR-03 — Hostile resonance and true versus apparent transfer

For any k>=3 construct terminal \(y=1+2\cdot3^k\)
and last letter a=4. Its integer predecessor is
\(p=5+32\cdot3^{k-1}\), positive odd, coprime 3, minus
valuation fixed by y. Then \(v_3(p+1)=1\), while y-1
has depth k. Choose k-1 further positive odd predecessors
of p, avoiding multiples of 3. For any odd 3-unit terminal
greater than 1 such a predecessor exists: 2 generates the
units modulo 9; of the three exponents in 1..6 of the
required parity, exactly one gives \(2^a y=1\bmod9\);
the other two give integer predecessors coprime to 3.
Oddness and positivity hold, and each constructed plus
arrow has the exact valuation because its output is odd.
Thus the whole actual word has length k, old credit 1,
new credit k, r=1, O=1, E=0, U=k-2, on opposite poles.

For same-pole hostile comparison take y=\(2\cdot3^k-1\)
and a=7, predecessor \(256\cdot3^{k-1}-43\), with
\(v_3(p+1)=1\). The same construction yields
old plus credit 1, new plus credit k, shared 1, unlock
k-2, no cross transfer. Both moving-origin families prove
that high new credit is not large paid overlap, and can
occur with a fixed bounded letter. For k=32 the opposite
case has 1 carried clock, 30 formerly inaccessible clocks
unlocked, and one new latest clock. No claim that a fixed
source realizes infinitely many such resonances.

Homogeneous hostile control x=\(2^{k+1}-1\) begins with k
letters 1, all plus credits build by one and all prior
integer clocks remain accessible. Raw root 1 continually builds
formal minus credit i, entirely on the zero rail. Its zero
marker is not removed, but its live credit is zero.

Same-word finite report aliases preserve the entire capped
credit chronology, rebased anchors, clock overlaps and signed
reverse witness values. They need not preserve primitive
admittance or the original source, so a word-only credit
observation cannot by itself identify the source.

## CR-04 — Live bipolar balance and explicit fixed-origin budgets

At each cut keep the formal credit, but define the live vector
\(g_i^\sigma=c_i^\sigma\) on nonzero rails and zero on the
zero rail. This is an arithmetic zero mask, not a physical
statement. Set \(O_L=O\) when both old and new formal selected
rails are nonzero, otherwise zero. The same-pole retained
credit is \(O_L\) when signs agree. The cross overlap is
\(T_i=O_L\) when signs differ, zero otherwise. Let
\[
 B_i=\|g_{i+1}\|_1-O_L,\quad D_i=\|g_i\|_1-O_L.
\]
Birth and retirement here are counts of accessible clocks
rather than independent bits of new information. At merger
the zero rail's formal credit is preserved, not charged as
live. The exact vector balance is
\[
 g_{i+1}-g_i=B_i e_\sigma-D_i e_\eta+
             T_i(e_\sigma-e_\eta).
\]
At i=0 the old credit is zero and the undefined old term
is zero. Distinguish amount variation and marked clock
traffic:
\[
 V_i=\|g_{i+1}-g_i\|_1,\quad J_i=B_i+D_i+2T_i,\quad
 0\le V_i\le J_i\le\|g_i\|_1+\|g_{i+1}\|_1.
\]
They are deliberately not equated, because e.g. retirement
and the inclusion of one latest clock can cancel in amounts.

A natural exponential cross-overlap charge is
\(F_i=3^{T_i}-1\). On nonzero cross-overlap edges
\(3^{T_i}\le|a_i-b_\eta|\) by CR-02; in all cases
\(F_i\le a_i\). This is a bound on already-realized
integer overlap in units of the letter, not a proof of
funding by a physical reservoir.

Use native primitive max \(\Pi_i\) and admittance
\(Y_i=1/\Pi_i\), with the explicit paid lookahead from
DP/AC. For j=floor(log2 x_i), positivity and
\(x_{i+1}+1\le(3/2)(x_i+1)\) give
\[
 \|g_i\|_1\le j+1,\quad \|g_{i+1}\|_1\le j+2,\quad
 V_i,J_i,F_i\le2j+3.
\]
(For F use \(2^{a_i}\le3x_i+1<2^{j+3}\).)
Also \(Y_i\le12/x_i\). To derive an explicit finite
fixed-origin sum bound, use inherited AC-03 distinct
shell bound. Write \(m=\lfloor j/5\rfloor\),
\(\beta=1024/1125,\alpha=27/32,r=27/256,t=1/32\).
For a finite distinct native source window, shell cap
divided by \(2^j\) is at most
\[
 \beta^m+\frac23\alpha^m+\frac13r^m+(1+3m)t^m.
\]
This follows directly from the parent major:
\(2^j\beta^m+(2/3)2^j\alpha^m+(27/8)^m/3+1+3m\).
Since \(2j+3\le10m+11\), the following explicit bound
applies when all source states are >=\(2^{5M}\):
\[
 K^{\log}_M=5\sum_{m\ge M}(10m+11)
 [\beta^m+\tfrac23\alpha^m+\tfrac13 r^m+(1+3m)t^m].
\]
All terms are geometric polynomial moments, exactly rational
and evaluated by retrograde_tail(M); \(K^{\log}_M\to0\).
In particular each of the three nonnegative sums obeys
\[
 \boxed{\sum Y_i V_i,\ \sum Y_i J_i,\ \sum Y_i F_i
           \ \le12K^{\log}_M}
\]
on such a distinct window. Indeed the actual next state need
not remain within the window, because the local growth bound
is paid on the outgoing arrow. On a distinct fixed-origin
prefix AC-04 also gives \(Q_i\le2^{40}x/x_i\), hence the
corresponding three Gamma-weighted sums bounded by
\(2^{40}x K^{\log}_M\). On hypothetical infinite nonrepeat,
the tail minimum tends to infinity, so the same tail caps
hold conditionally and tend to zero. No assertion that the
future minimum is known from a finite state.

This gives a distributional bound without random valuation
assumptions: for any k>=1, the sum of Y_i over edges with
T_i>=k in such a distinct window is at most
\(12K^{\log}_M/(3^k-1)\); same with Gamma and the corresponding
prefactor. This controls weighted cross-overlap mass, not
unweighted clock count. A summable admittance can weight
infinitely many transfers.

**Exact variation dichotomy.** On any genuine positive odd
raw trajectory,
\[
 \sum_iY_i V_i<\infty
 \iff
 \text{nonrepeat or eventual root 1}.
\]
On nonrepeat this follows from the distinct-window bound.
On eventual 1, the finite active prefix contributes finite
mass and subsequent live variation is exactly zero. If a
state repeats, determinism gives an eventual cycle. Any
nontrivial cycle consists of states >1 and must contain an
a=1 arrow because all a>=2 strictly decrease such states.
On each occurrence of that arrow the plus credit increases
by one if already on plus; if switching from minus the
vector changes by at least one. This holds for truncated
credits too. The recurring source has fixed Y>0, hence the
nonnegative variation sum diverges. The same equivalence
holds for J (J>=V and same finite bounds/zero root) and
for Gamma-weighted V,J, since the cycle Gamma period
factor exceeds one by its positive carry. F is not claimed
to satisfy the same equivalence; no necessity of nonzero
cross overlap in every nontrivial cycle was established.
This is an exact discriminator, not proof that nontrivial
cycles exist, or that native variation is always finite.

## CR-05 — Marked credit-admittance Riemann–Zappa

Attach \(w_i^\sigma=Y_i g_i^\sigma\) to the actual raw
chronological states. Use the full parent DP relative price,
denominator residue screen, signed primitive and original
Ping-Pong pair events. With raw ordered pair i!=j denote
\(u=w_i^\sigma w_j^\tau,\ v=w_{i+1}^\sigma w_{j+1}^\tau\).
For existing report indicator I and I' the exact current is
\[
 vI'-uI=u(I'-I)+(v-u)I'.
\]
The first term freezes credit weights, the second carries
the transport of the credit and primitive price. Store both
signed, absolute, within/cross, exclusion, coarse/roof and
unweighted parent terms at the original marks. The previous
capacity-residue screen remains in the parent as a different
observable. Each pair references both actual credit
transitions, including the witness values on overlap clocks.

On nonrepeat or eventual 1 the credit weights are summable
by CR-04 bounds (already \(g_i\le j+1\)). Therefore ordered
pair spectra of absolute frozen and actual-motion currents
are absolutely convergent for every real lag exponent s>=0
by products of the corresponding sums. Code evaluates
integer s=0,1,2 exactly. Raw root controls are zero in
this live channel, with prior formal zero-rail history intact.
We do not infer an absolute RZ divergence criterion for
all nontrivial cycles from the single-clock variation test:
pair report projections could hide motion.

## CR-06 — The zeta(-1) / zeta(2) bridge on accessible clock paths

The actual interval of m shared live paid clocks has a
canonical linear adjacency of consecutive clock positions.
Choose the **unit-weight open path Laplacian** \(L_m\) on
these m positions (no invented wraparound; m vertices
chosen at letter positions, not m+1 boundary states).
This comparison operator is a spectral construction on
the marked clock interval, not a physical Hamiltonian
uniquely forced by the integer dynamics.

The unweighted unordered inverse-square clock-lag RZ of that
interval is
\[
 Z_m=\sum_{h=1}^{m-1}(m-h)h^{-2},\quad Z_0=Z_1=0.
\]
Thus exactly
\[
 Z_{m+1}-Z_m=\sum_{h=1}^m h^{-2},\qquad
 Z_{m+1}-2Z_m+Z_{m-1}=m^{-2}\quad(m\ge1).
\]
This is an analytic lag comparison, not a replacement for
the actual report-dependent RZ above.

Let \(D_{ij}=|i-j|\), \(J=I-\mathbf1\mathbf1^\top/m\).
The zero-mean inverse (Moore–Penrose pseudoinverse)
\(G_m=-JDJ/2\) satisfies \(L_mG_m=J\) and \(G_m\mathbf1=0\).
This is checked by taking second differences of |i-j| on
the interior, and the one-sided differences at endpoints;
\(L_mD=-2I+(e_1+e_m)\mathbf1^\top\) for m>=2, so
multiplication by J cancels the endpoint term. The m=1
case is zero. Thus the exact trace of \(G_m\) is
\[
 \frac{1}{m}\sum_{i<j}|i-j|
 =\frac{1}{m}\sum_{h=1}^{m-1}h(m-h)
 =\frac{m^2-1}{6}.
\]
Choose the explicitly declared continuum normalization
\(m^2 L_m\) (spacing 1/m, no physical length assumed).
Then the finite identity is
\[
 \boxed{\operatorname{Tr}'(m^2L_m)^{-1}
    =\frac{1}{m^3}\sum_{h=1}^{m-1}h(m-h)
    =\frac16\left(1-\frac1{m^2}\right).}
\]
The prime excludes the constant zero mode. Empty path
has trace zero by separate convention.
The inverse-square spectrum on the same open path can
also be computed directly: the cosine eigenvectors at
positions j+1/2 have nonconstant eigenvalues
\(4m^2\sin^2(\pi k/(2m))\), k=1,...,m-1 (substitute
in interior and endpoints). For fixed k, these tend to
\(\pi^2 k^2\) as m grows. The termwise bound by \(1/(4k^2)\)
from the chord bound on sine proves convergence of the
traces by dominated summation. Hence
\[
 \lim_{m\to\infty}\operatorname{Tr}'(m^2 L_m)^{-1}
 =\frac{\zeta(2)}{\pi^2}=\frac16.
\]
This same Bernoulli boundary coefficient can be seen in the
positive lag first moment under Abel regularization:
\[
 \sum_{h\ge1}h e^{-\epsilon h}
 =\frac{e^{-\epsilon}}{(1-e^{-\epsilon})^2}
 =\epsilon^{-2}-\frac1{12}+O(\epsilon^2).
\]
The finite part is the classical analytic continuation
\(\zeta(-1)=-1/12\), not an ordinary sum of positive integers.
For completeness, the Mellin representation
\(\Gamma(s)\zeta(s)=\int_0^\infty t^{s-1}/(e^t-1)\,dt\)
for Re s>1 continues by subtracting the Taylor expansion
\(t^{-1}-1/2+t/12+O(t^3)\) near zero. The pole at s=-1
has residue 1/12 whereas Gamma has residue -1 by its
recurrence; hence the stated value. Therefore the chosen
open-path comparison has the **exact finite zeta relation**
\[
 \operatorname{Tr}'(m^2L_m)^{-1}
 =\left(1-\frac1{m^2}\right)\frac{\zeta(2)}{\pi^2}
 =-2\left(1-\frac1{m^2}\right)\zeta(-1).
\]
The factor and finite-size correction follow from actual
integer clock ordering and the declared unit Laplacian
normalization, not from replacing a divergent sum by a
negative number of clocks. All of these finite spectra
are realizable on an actual m-clock overlap: use a sufficiently
long homogeneous moving-origin family from CR-03. No
assertion that a single positive fixed origin has unbounded
live overlap or that physical spectral completion is the
same as this selected path operator. In particular neither
zeta value forces Collatz stopping. An alternative adjacency,
weights, boundary convention or scale can change the
comparison; the exact open-path result is what is proved.

## CR-07 — Next obstruction

The exact valuation distance constrains **carried** integer
accessibility. It does not bound newly unlocked earlier
clocks at resonance using the last letter alone, as the
a=4 and a=7 fixed-letter moving-source countermodels show.
The source-sensitive next problem is to locate a bound
or recurrence on the actual *equality-case cancellation
residual* that prevents indefinite fixed-origin renewal,
while allowing already-paid finite resonances and the
root zero control. Coupling the prior primitive cofactor
admittance and signed Gamma carry to that residual is a
specific next probe. No proof of uniform fixed-origin
nontrivial cycle exclusion, escape exclusion or necessity
of diagonal rational completion yet follows. Finite
weighted budgets do not imply finite unweighted chronology.

TLICA: native contact with full integer valuations, sourced
clock and group marks; integer suffix and overlap resolved
within finite word; actual source distinguished from
same-word witnesses by primitive absolute data. Unbounded
fixed-origin resonant renewal pathway open, selected
spectral bridge does not repair it. No quantum or physical
claim inferred from the spectral trace.

New source observational_succ/talisman_retrograde_compensation.py,
natural marks 56–57. Full parents retained. The exact
receipt hashes each record, and probe.py --full streams
every native event and rational witness deterministically.
