# PRINCIPIA IMPEDANTIAE CAUSALIS

## Fixed-origin arithmetic impedance, source-completion and adaptive Gamma pressure

2026-12-31 · Exact additive child of #1219,
65c4f57268de24c6a67b4e493d39aa81ac2ee457.

**Author's hypothesis:** the recursive Collatz form is computationally
complete relative to its integer carrier, so perhaps the pinball can
change resonance indefinitely. We establish finite-language completeness,
distinguish inverse-limit and positive-integer completion, and derive
adaptive (not merely repeated-motif) constraints on fixed-origin escape.
"Impedance" denotes an exact arithmetic ratio, not physical impedance,
quantum entropy, or an assumed positive energy budget.

All paths use the N-encoded J*0 carrier with exact event addresses,
positive odd states, raw accelerated odd step \(T(x)=(3x+1)/2^a\),
\(a=v_2(3x+1)\). State 1 is a raw steady arrow, retained; stopped
active charge excludes the merger arrow and subsequent steady arrows,
as in #1217–1219. No source changes inside a fixed-origin claim.

## IC-01 — Finite computational completeness vs completion

Let \(w=(a_0,\ldots,a_{n-1})\) be *any* finite word of positive
valuation letters. The parent Gamma compiler gives \(P=2^{A_n}\),
\(H=3^n\), \(C=\sum_{j<n}3^{n-1-j}2^{A_j}\), where
\(A_j=\sum_{i<j}a_i\). Exact native admissibility is
\[
 x\equiv r_w=(P-C)H^{-1}\pmod{2P},\qquad 1\le r_w<2P.
\]
Every finite word therefore has infinitely many positive odd integer
origins \(r_w+2Pk\), \(k\ge0\). This is **finite valuation-language
surjectivity**, even with arbitrary adaptive choices, provided the
origin may change. It is not a Turing universality theorem, arbitrary
state reachability from one origin, or infinite positive-integer
path completeness.

For the empty word take \(P=H=1,C=0,r_0=1,M_0=2\).
Along any infinite word the moduli \(M_i=2P_i\) increase without
bound and the residues are compatible. Thus
\[
 r_{i+1}=r_i+M_i d_i,\quad
 0\le d_i<2^{a_i},\qquad M_{i+1}=2^{a_i}M_i .
\]
This follows by reducing the longer exact cylinder into the shorter
one. The inverse limit defines a unique *odd 2-adic* source, not
necessarily a positive integer. Valuation on this source is
understood via the exact finite-prefix cylinder law.

**Positive-carrier completion criterion.** An infinite word has
a positive integer source iff its canonical least positive residues
\(r_i\) are eventually constant. Equivalently all but finitely many
mixed-radix source digits \(d_i\) vanish, or the monotone sequence
\(r_i\) is bounded. Necessity: at fixed \(x>0\), once \(M_i>x\),
the least representative is \(x\). Sufficiency: the eventual constant
source satisfies every prefix congruence and hence every finite
word. Uniqueness follows from \(M_i\to\infty\). This recovers the
integer carrier without treating 2-adic compactness as a theorem
about positive integers.

**Fixed-source digit exhaustion.** For genuine fixed source \(x\)
let \(q_i=(x-r_i)/M_i=\lfloor x/M_i\rfloor\). Exactly
\[
 q_i=d_i+2^{a_i}q_{i+1}.
\]
The residual quotient begins at \((x-1)/2\), and is zero as soon
as \(2P_i>x\). Because \(A_i\ge i\), a logarithmic number of
arrows suffices to identify the source in a bounded integer aperture.
No new independent source digits are paid after this point; however
computing its next letter can still require work as the state changes.
A source identifier is not a uniform bounded-cost future decoder
nor a primitive exposure cap.

### Hostile completion controls

All-ones words have \(r_n=2^{n+1}-1\), hence no positive integer
source for the infinite word (the 2-adic source is -1).
All-twos have \(r_n=1\), the genuine steady source.
More strongly, at step i (one-based), choose a letter from {3,4}
if i is a power of two, otherwise {1,2}; exclude the actual next
letter of the current canonical positive representative. Each
choice exists. The new compatible residue must be strictly larger,
because it cannot be the old representative. This constructs an
infinite bounded-alphabet aperiodic changing-resonance word with all
finite prefixes native-realizable, but no fixed positive integer
source. Aperiodicity follows from the unbounded gaps between the
infinitely many high letters at powers of two. This rejects the
implication from finite computational completeness to fixed-source
infinite freedom, even for adaptive words. Not a Collatz counterexample.

## IC-02 — Native incremental and cumulative impedance

For a positive odd trajectory \(x_0=x,x_1,\ldots\), define
the incremental response \(\eta_i=1/(3x_i)\), with reciprocal
\(Z_i=3x_i\). It is the exact relative contribution of the
integer +1 to the \(3x_i\) affine forcing:
\[
 x_{i+1}=3\,2^{-a_i}x_i(1+\eta_i).
\]
Let \(G_n=\prod_{i<n}(1+\eta_i)\) and define the cumulative
normalized impedance \(\mathfrak Z_n=G_n^{-1}\).
Then exactly, including steady raw history,
\[
 G_n=\frac{P_nx_n}{H_nx}=1+\frac{C_n}{H_nx},
 \qquad
 \frac{C_n}{H_n}=\frac13\sum_{i<n}\frac{P_i}{H_i}.
\]
The last identity follows by dividing \(C_{i+1}=3C_i+P_i\)
by \(H_{i+1}=3H_i\). The signed centered PP force and its
vacuum subtraction remain in the inherited source. This new
relative affine response does not substitute for either signed force.

In the all-live prefix of length n let \(R=R_-+R_+\) be total
bipolar recharge, b,p the binary rail depths, and
\(V_i=x_i^2/2^{b_i+p_i}\) the parent's stripped product. Then
the inherited native product identity is
\[
 2^R V_n/V_0=3^{2n}G_n^2,\qquad
 \boxed{\mathfrak Z_n^2=3^{2n}2^{-R}V_0/V_n}.
\]
This couples the same impedance to the signed PP/Gamma carrier.
Primitive cofactor ratio, raw/stopped exposure and ternary loss
remain separately recorded; no signed telescoping ratio is
promoted to a positive recharge budget. The square form is
exact rational. Raw steady G grows at 1; stopped active response
is zero there. The two conventions must remain distinct.

## IC-03 — Adaptive rank coercivity, no fixed motif hypothesis

For any window of m distinct positive odd live source states
with minimum \(2L+1\ge3\), sort to obtain
\(x_{(j)}\ge2(L+j)+1\), \(j=0,\ldots,m-1\).
The one-clock inequality
\[
 6\log(1+1/(3x))<2/x<\log((x+1)/(x-1))
\]
follows from \(\log(1+u)<u\) and
\(\log((1+t)/(1-t))=\int_{-t}^{t}(1+v)^{-1}dv>2t\)
for \(0<t<1\) (pair \(v,-v\)). Consequently
\[
 \boxed{G_m^6<\prod_i\frac{x_i+1}{x_i-1}
       \le\frac{L+m}{L}.}
\]
Here G is computed from the window; the product bound telescopes
on the minimal distinct odd states. No valuation distribution,
density model, Markov assumption, fixed motif, or monotone
trajectory enters the proof.

Apply this to a prefix of a hypothetical infinite nonrepeating
fixed-origin trajectory (all states >1, since 1 recurs).
Taking L=1 weakens the bound to
\[
 x_n^6 2^{6A_n}<x^6 3^{6n}(n+1).
\]
The local-window version gives compulsory descent if
\(2^{6A_m}L\ge3^{6m}(L+m)\), and impossible admissibility if
the archimedean bound would force \(x_m<1\).
Since \(x_n\ge3\), necessarily
\[
 A_n\le n\log_2 3+\frac16\log_2(n+1)+\log_2(x/3).
\]
In particular \(\limsup A_n/n\le\log_2 3\) on escape.
Adaptive high-discharge windows must be funded by earlier height.
Bounds apply to distinct source windows, not multiplicity.
The strict inequality yields a cycle screen: any nontrivial
cycle of least period m, minimum \(2L+1\), must obey
\[
 2^{A_m}>3^m,\qquad
 L<\frac{3^{6m}m}{2^{6A_m}-3^{6m}}.
\]
The first follows from positive +1 carry at equal endpoints.
This necessary screen does not exclude all cycles.

## IC-04 — Fixed-origin Gamma pressure and density-one suppression

Substitute IC-02 into IC-03 with \(Q_i=P_i/H_i\) and the same
fixed positive origin:
\[
 \left(1+\frac{\sum_{i<n}Q_i}{3x}\right)^6<n+1.
\]
Hence for any nonrepeating live prefix
\[
 \boxed{\sum_{i<n}Q_i<3x((n+1)^{1/6}-1).}
\]
The bound is adaptive, source-sensitive and retains chronological
Gamma carry. No cancellation: each Q is positive. It places
a sublinear upper envelope on this normalized recharge coordinate,
not on raw primitive expense. At each threshold \(\epsilon>0\),
the count of clocks i<n with \(Q_i\ge\epsilon\) is at most
\(3x((n+1)^{1/6}-1)/\epsilon\). Thus on hypothetical infinite
nonrepeat, Q tends to zero in natural density. For any
\(0<\gamma<5/6\), take \(\epsilon=n^{-\gamma}\):
the exceptional set with \(Q_i\ge i^{-\gamma}\) (i>=1)
has density zero. Equivalently on a density-one set,
\[
 A_i-i\log_2 3<-\gamma\log_2 i.
\]
This is stronger than the mean valuation upper bound: a
density-one growing deficit in cumulative dyadic depth relative
to the ternary clock. It remains a necessary condition of
escape, not a contradiction. Moving-source families can satisfy
their own source-dependent envelopes. Implementation uses exact
rational mass and sixth-power census inequality, not approximate
roots or logs.

### IC-04b — Sharp two-rail adelic rank improvement

After its first odd arrow, every actual state is coprime to 6:
\(x_{i+1}\equiv(-1)^{a_i}\pmod3\), and is odd. Thus separate
the distinct live source window into the two actual classes
\(x\equiv-1,+1\pmod6\). At most its initial source is divisible
by 3; keep its exact gain \(g_0=1+1/(3x_0)\) if that exception
occurs, otherwise \(g_0=1\). For each nonempty class let \(b_\sigma\)
be its minimum and \(m_\sigma\) its count. Sorted states are at
least \(b_\sigma+6j\) (this is the actual chiral source rank,
not randomly populated cells). The one-clock bound
\[
 18\log(1+1/(3x))<6/x<\log((x+3)/(x-3)),\quad x>3
\]
gives by the step-six telescope
\[
 G_n^{18}\le g_0^{18}
 \prod_{\sigma=\pm1}
 \left(1+\frac{6m_\sigma}{b_\sigma-3}\right).
\]
Empty classes contribute one; equality is allowed for the
isolated initial exception only. Since \(b_-\ge5,b_+\ge7\),
\[
 G_n^{18}\le g_0^{18}(1+3m_-)(1+\tfrac32m_+)
 \le g_0^{18}(1+3n)^2.
\]
In particular the full adaptive fixed-origin Gamma pressure sharpens to
\[
 \boxed{\sum_{i<n}Q_i\le3x\big[g_0(1+3n)^{1/9}-1\big].}
\]
So the density-one deficit holds for **every** \(0<\gamma<8/9\),
not just \(5/6\), by the same threshold census. The exact
uncollapsed class bound further distinguishes chiral imbalance;
if one class has bounded count, the exponent improves to 1/18
up to a fixed multiplicative constant. This is an upper envelope,
not a lower bound or a claim of global optimality of the exponent.

The class-sensitive complementary area and susceptibility are also
exactly bounded. For each class:
\[
 \sum (x_i-1)\ge m_\sigma(b_\sigma-1)+3m_\sigma(m_\sigma-1),
\quad
 \sum \eta_i^2<\frac1{54}
 \left(\frac1{b_\sigma-3}-\frac1{b_\sigma-3+6m_\sigma}\right).
\]
The latter follows from \(1/(9x^2)<1/(9(x-3)(x+3))\).
Keep the exceptional first state's actual area and response,
and multiply the area lower envelope by 1/8 for primitive exposure.
This imposes the exact 2/3-coupled rank restriction regardless of
how many times the computational resonance changes.

## IC-05 — Dual susceptibility and primitive pressure

For the same rank window the primitive pair maximum
\(\mathcal P_i\ge(x_i-1)/8\) from parent CP gives
\[
 8\sum_{i<m}\mathcal P_i\ge m(2L+m-1).
\]
For a nonrepeating fixed origin this gives at least quadratic
raw/stopped live exposure independently of valuation distribution.
The incremental response has a complementary rank bound
\[
 \sum_{i<m}\eta_i^2
 <\frac1{36}\left(\frac1L-\frac1{L+m}\right).
\]
Indeed \(1/(9x_i^2)<1/(9(x_i-1)(x_i+1))\) and the sum on
the minimal odd lattice telescopes. Thus for infinite nonrepeat
\(\sum_i\eta_i^2\le1/36\), with vanishing late-tail capacity
as the minimum remaining state tends to infinity. The unweighted
primitive exposure is infinite; finite susceptibility does not
pay for it. No assertion that the first power of eta is summable.
These complementary channels are not equivalent physical energies.

On a deterministic trajectory a repeated state implies eventual
periodicity. Merger into 1 makes stopped response and stopped
primitive exposure zero thereafter; their sums are finite.
A nontrivial cycle gives infinite stopped squared susceptibility
and infinite primitive exposure because both have strictly positive
periodic terms. Infinite nonrepeat has finite stopped squared
susceptibility and infinite primitive exposure by rank. The pair
of series finiteness tests distinguishes the three abstract fates
exactly; no algorithm decides the infinite tests here.
Raw steady susceptibility diverges at 1; do not treat it as
a nontrivial cycle.

## IC-06 — Riemann–Zappa weighted contact and transport debt

Preserve the parent marked pair record \(I_{ij},I'_{ij}\) of
minus, plus and joint report equalities, raw signed lag \(h=j-i\),
block lag g, current \(J=I'-I\), and original lag-one exclusion.
Define weights \(u=\eta_i\eta_j\), \(v=\eta_{i+1}\eta_{j+1}\)
at the same original occurrence pair. Exact product rule:
\[
 vI'-uI=uJ+(v-u)I'.
\]
We return the frozen-weight signed current and compulsory weight
transport debt. Before/after terms, marginal/joint lanes,
raw/within/cross/coarse-lag roof debt for the frozen current,
original lag-one exclusions and parent events are retained.
Weighting is a derived channel, not replacing RZ or inserting
a new independent J rail.

For every lane and raw s=2, using \(2uv\le u^2+v^2\) for the
two response amplitudes and \(\sum_{h=1}^\infty h^{-2}\le2\),
\[
 \sum_{i\ne j}\frac{|\eta_i\eta_j J_{ij}|}{|i-j|^2}
 \le4\sum_i\eta_i^2 .
\]
Similarly full moved-motion absolute sum is bounded by
\(4(\sum_i\eta_i^2+\sum_i\eta_{i+1}^2)\), by bounding the two
nonnegative endpoint products separately. These bounds hold for
any finite cohort, duplicate or steady included. On a nonrepeating
positive orbit rank implies absolute summability of these weighted
marked spectra; within a tail of states >=2L+1 the frozen bound
is at most \(1/(9L)\), and analogous target bound applies.
Absolute convergence of the nonnegative majorant also gives
vanishing total contributions from pairs with one or both indices
outside growing finite cohorts. No unweighted RZ or selected
Fourier coherence conclusion follows. The argument covers s=2
(and s>=2 by domination), not s=1. No analytic continuation,
RH or physical Hilbert entanglement claim.

## IC-07 — Discriminating probes and remaining obstruction

Finite matched-depth/primitive-residue aliases are native source
controls: #1217's lifted source has the same Gamma word,
four-form history and finite report sequence; changing source
height changes eta, normalized response and rank pressure.
The weighted observable deliberately requires the full native
integer, not merely finite report. For fixed source the digit
quotient vanishes long before new exciting transitions cease;
this rejects "source digit exhaustion = merger." See exact
receipts, CLAIMS.md and VALIDATION.md.

**Unpaid boundary:** Excluding escape needs a native lower
pressure on Q (or a raw finite primitive budget) incompatible
with IC-04 sublinear mass and IC-05 quadratic exposure.
Neither finite computational completeness, positive-carrier
membership, nor finite susceptibility alone provides it.
Cycle exclusion needs a general period obstruction beyond the
screen. Next: couple exact zero source-digit tails to opposite-rail
primitive cofactors to derive a *positive* lower pressure for the
normalized Q over arbitrary adaptive tails, or refute such pressure.
The missing result must be source-sensitive, not assumed equidistribution.

