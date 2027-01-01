# PRINCIPIA RIGIDITATIS COMMUNIS

## Native bipolar dual-shadow transport and quantitative diagonal rigidity

2026-12-31 · Additive child of PRINCIPIA CONVERGENTIAE ADELICAE,
#1226, 5fbbb1aba2558c025339b51bcd8f748ef0d5d69e.

**Verdict.** Fixed-origin common-mode diagonal rigidity holds for
positive rational shadows with finite denominator. The native
valuation tape demands an exponentially increasing denominator of
any *bounded* real rational shadow. The two actual primitive
rails supply an explicit denominator certificate, and there are
exact compatible rational shadows of increasing denominator.
This is a new obstruction and not a proof that the real common-mode
has a fixed rational diagonal realization. Collatz, cycle exclusion,
physical ER=EPR and OT-08 remain open.

### RC-01 — The common mode is a dual causal transport

Fix a positive odd natural address x on the N-encoded J*0 rail.
Retain the raw accelerated map, including the raw steady state 1,
separately from the stopped payment clock. Let
\(x_0=x\), \(x_{i+1}=(3x_i+1)/2^{a_i}\), \(a_i=v_2(3x_i+1)\).
Use the exact Gamma carry \(C_i\), \(P_i=2^{A_i}\),
\(A_i=\sum_{j<i}a_j\), \(H_i=3^i\), \(Q_i=P_i/H_i\),
\(S_i=C_i/H_i=\frac13\sum_{j<i}Q_j\), \(W_i=Q_ix_i=x+S_i\).
No clock is resampled.

Consider the opposite affine arrow
\[
 z_{i+1}=(3z_i-1)/2^{a_i},\qquad z_0=z.
\]
It is a real shadow on the same word; only when its own valuation
agrees is it a native rational minus-arrow itinerary. Direct
composition gives
\[
 Q_i z_i=z-S_i,\qquad Q_i(x_i+z_i)=x+z.
\]
Thus \(z>S_n\) is necessary and sufficient for strict real
positivity throughout a finite n-letter itinerary, since \(S_i\)
increases. The invariant is the common mode of the bipolar pair;
the carry cancels only in the transported sum, not in either
individual trajectory. These formulas are compatible with
concatenation via the exact Gamma scale/carry cocycle.

On a hypothetical infinite nonrepeat positive origin, use AC-04
(parent ADMITTANTIAE): \(W_i<2^{40}x\), \(S_i\uparrow S_\infty\)
finite and \(Q_i\to0\). The full real positive shadow cone is
\([S_\infty,\infty)\), with minimal shadow
\[
 z_i^*=\frac{S_\infty-S_i}{Q_i}
       =\frac13\sum_{j\ge0}Q_{i+j}/Q_i>1.
\]
All letters are >=1, so the geometric lower bound is 1; equality
would require every future letter to be 1. That infinite word
has unique 2-adic source -1, not a positive odd integer:
\(x_{i+k}+1=(3/2)^k(x_i+1)\) would require arbitrarily deep
divisibility of \(x_i+1\). Moreover
\[
 z_i/x_i=(z-S_i)/W_i\longrightarrow
 (z-S_\infty)/W_\infty.
\]
Hence the minimal real shadow is the unique asymptotically
sublinear positive shadow on such a trajectory. Its threshold
is the actual native Gamma history, not a fitted constant.

### RC-02 — Exact valuation locking and the diagonal price

For an odd 2-adic rational \(z=p/q\) in lowest terms (p,q odd,
q>0), the actual minus-arrow valuations agree with the n-letter
plus word iff
\[
 p+qx\equiv0\pmod {2P_n}.
\]
Necessity: if every shadow state is odd 2-adically, the common
sum at clock n is even; multiply by \(Q_n\).
Sufficiency: compare with the exact signed shadow \(-x_i\).
At clock i the deviation is \((x+z)/Q_i\) of valuation at least
\(A_n+1-A_i\ge a_i+1\) for i<n, so it cannot change the
valuation of \(3(-x_i)-1\). Inductively the prescribed word is
the actual one. For n=0 the criterion is just odd 2-adic input.
Positivity is a separate condition; it is not implied by the
congruence.

For a fixed positive z its valuation lock is therefore
\(A_n+1\le v_2(x+z)\). The infinite native cylinder is the
singleton -x in Q2 since \(A_n\ge n\).
**No positive rational can have both the full native minus
valuation tape and the positive real shadow property**, regardless
of whether the plus trajectory merges or escapes. This is the
diagonal rigidity theorem, not a claim that such a common rational
exists.

For finite n abbreviate P,H,C,y as \(P_n,H_n,C_n,x_n\).
All positive rational shadows satisfying both conditions are
exactly
\[
 z=\frac{2Pk-qx}{q},\qquad
 z_n=\frac{2Hk-qy}{q}>0,\qquad k,q\ge1,\ q\ {\rm odd},\ (k,q)=1.
\]
The congruence gives the parameterization, reducedness is
equivalent since P is a power of 2 and q odd, and terminal
positivity gives positivity throughout. Thus
\[
 q(x+z)=2Pk,\qquad
 q\ge \frac{2P}{x+B}\quad(0<z\le B),
 \qquad n+1\le\log_2(q(x+B)).
\]
This is an exact source-sensitive denominator/clock tradeoff,
with full numerator carry. Its local-product form is
\[
 q|x+z|_\infty|x+z|_2=k/2^{v_2(k)}\ge1.
\]
No absolute scale can be discarded. Complementing the canonical
source and target fibers of CA-01 supplies the positive integer
minus companion \((2P-r,2H-s)\), namely k equal to one plus the
common fiber rank. After rank exhaustion it is \(2P-x,2H-y\).
It lives on the negative of the original signed word, not a
second positive plus trajectory.

### RC-03 — The primitive denominator observable is exact

Reverse the word from an arbitrary nonzero odd integer terminal t:
\[
 z^{(t)}_{0,n}=S_n+Q_nt=(C+Pt)/H,\qquad
 d_n(t)=H/\gcd(H,y+t).
\]
Reversing \(z_i=(2^{a_i}z_{i+1}+1)/3\) keeps all states odd
2-adically and forces the exact valuations. For positive t all
states are positive. Reduction uses \(C+Pt=P(y+t)-Hx\), with
P coprime H. The t=-1 anchor is signed, not necessarily positive.

For the two native primitive rails \(L_n^\pm=Q_n(y\pm1)\),
the anchor is exactly \(L_n^\pm-x\), so its denominator is
\[
 d^\pm_n=3^{\max(n-v_3(y\pm1),0)}
 \quad (y\pm1\ne0).
\]
The zero rail y=1, minus sign, is represented separately:
zero common mode, anchor -x, denominator 1, spectral weight 0.
For nonzero \(y\pm1=2^b3^c u\), with the entire primitive
cofactor u saved,
\[
 d_n^\pm L_n^\pm = 2^{A_n+b}3^{\max(c-n,0)}u.
\]
Because the two endpoints differ by 2, at least one is a
3-adic unit, hence \(\max(d_n^-,d_n^+)=3^n\) for n>=1.
The terminal t=3 always has denominator \(3^n\): \(x_n\)
is coprime to 3 for n>=1. These denominators are not invented
information; they are extracted from the retained primitive
factorization of the actual two rails.

The elementary inequality \(x_{i+1}+1\le(3/2)(x_i+1)\)
gives, for *each nonzero rail*, unconditionally,
\[
 d_n^\pm\ge 3^n/(y\pm1)\ge 2^n/(x+1).
\]
This includes raw steady and nontrivial repeated histories;
denominator growth alone cannot exclude escape. On a distinct
prefix \(W_n<2^{40}x\) and \(L_n^\pm\le 2W_n\). On infinite
nonrepeat the t=1 and t=3 shadow sources converge in R to
\(S_\infty\) and in Q2 to -x (the valuation congruence) with
denominators tending to infinity. The t=1 sources are
nondecreasing because
\(S_{n+1}+Q_{n+1}-S_n-Q_n=Q_n(2^{a_n}-2)/3\ge0\).
On nonrepeat they lie strictly below \(S_\infty\), by RC-01.
This is a constructive simultaneous two-place approximation,
not diagonal equality of the distinct limits.

### RC-04 — Sharp finite pricing and failure of continuation

The obstruction in RC-02 is asymptotically sharp in order.
Let \(U=2H/y=2P/W_n\). Choose the largest positive integer
q coprime to 6 strictly below U, when it exists, and k=1.
The gap \(0<U-q\le4\); this yields a positive exact shadow
with common incomplete local product \(1/q\) and price 1
(the numerator of \(x+z=2P/q\) has no odd factors).
The error from the finite real threshold is
\[
 e=z-S_n=W_n(U-q)/q>0.
\]
For U>=8, \(q\ge U/2\), hence \(e\le4W_n^2/P\).
A cap B is respected exactly when \(q\ge2P/(x+B)\);
failure in this k=1 slice is not failure of the full lattice.

On arbitrarily long distinct prefixes of fixed x,
\(W_n\in[x,2^{40}x]\) and P>=2^n. Therefore U grows,
the cap \(B=S_n+1\) eventually holds, \(q=\Theta(P)\),
and \(e\to0\). Nevertheless the terminal value
\[
 z_n=e/Q_n\le4W_n^2H/P^2
        \le4(2^{40}x)^2(3/4)^n
\]
eventually lies below 1/3; the next real minus arrow must
be negative, for **any** next valuation. This refutes the
inference from arbitrarily long, threshold-approaching
positive rational shadows to a single positive rational
infinite shadow; these approximate witnesses change with n.

Actual finite example: x=27, n=24, q=1179246497,
\(z_n=899/1179246497\). All 24 native valuations agree,
all states are positive, the price is one, yet \(3z_n-1<0\).
The positive integer companion is 34359738341.
The example does not assert that 27 escapes; it ultimately
merges. Distinguish finite positivity, valuation compatibility,
primitive price and extendability as separate observables.

### RC-05 — Denominator-weighted Riemann–Zappa

Define \(w_i^\sigma=1/d_i^\sigma\) on nonzero rail, zero
on zero rail, including i=0 with the same convention.
RC-03 gives \(w_i^\sigma\le(x+1)2^{-i}\) and an unconditional
tail bound \(\sum_{i\ge N}w_i^\sigma\le2(x+1)2^{-N}\).
Attach these weights to the existing full Ping-Pong pair marks,
not to a newly sampled chronology. For a raw lag h≠0,
let I,I' be an original before/after report collision
(two channels and joint), J=I'-I, and
\(u=w_i^\sigma w_j^\tau,\ v=w_{i+1}^\sigma w_{j+1}^\tau\).
Then
\[
 (vI'-uI)/|h|^s=(uJ+(v-u)I')/|h|^s .
\]
The first piece freezes the original weights; the second is
the exact denominator transport term. Retain signed and
absolute currents, the original exclusions (not silently
dropped), within/cross split, coarse-lag plus roof debt, and
all four ordered sign channels. Parent unweighted, primitive
and signed spectra remain in the event object. For every real
s>=0, the absolute frozen and actual-motion sums converge over
ordered distinct raw pairs, by the product of the summable
weights and the corresponding shifted weights. Finite exact
implementation evaluates s=0,1,2 only.

**Null control:** at x=1 the plus weight is exactly \(3^{-i}\),
minus weight zero. Thus this convergent spectral channel
is already present on the trivial raw loop. It is not a
detector of nonrepeat or a proof of diagonal closure.
Furthermore finite aliases from the inherited report-collision
constructor have the same word, Gamma, reports, shadow
sources, anchor denominators and these spectra, but different
absolute origin and primitive admittance. The original source
mark is never quotient out. This is why a spectral denominator
decay statement is not an origin identification theorem.

### RC-06 — The remaining bridge, and verdict-changing probes

The diagonal singleton of the 2-adic minus world is -x.
The minimal real shadow on nonrepeat would be \(S_\infty>0\).
The existence/uniqueness statements live in different
completions. A simultaneous rational approximation does not
identify the limits; finite positive rational witnesses have
unbounded denominator. Even rationality of \(S_\infty\) as a
real number would not prove equality with the Q2 embedding.
No arbitrary diagonal rationality or bounded-denominator
condition is assumed of the actual trajectory.

The next genuinely load-bearing step is to derive a
source-sensitive common-mode constraint from *native* primitive
admittance and chronological transport which forbids this
two-place split on nonrepeat. It must not forbid the
steady-state denominator growth or the exact finite aliases
merely by fiat. Candidate: a fixed-source pressure on the
primitive denominator relative to the original absolute
cofactor, separately on each pole, with a decoder preserving
the source rank and signed chronology. A proof forcing bounded
denominators for exact positive compatible shadows would
contradict RC-02; a proof that the shadows are necessary for
an infinite nonrepeat must also be supplied. Probe against
RC-04's price-one finite shadows and the root control.
If a purported condition is already satisfied by both,
it is not a discriminator without an additional mechanism.

TLICA: contact with exact native Gamma and PP events;
finite compatibility fully decided; infinite real/2-adic
identification pathway open; source maps retain absolute
origin (aliases expose loss when projected); denominator
probe available, no inferred mechanism from spectral coherence.
No physical EHHS or quantum interpretation is certified.

Implementation: observational_succ/talisman_common_mode_rigidity.py.
Exact Fraction arithmetic, natural mark namespaces 52–53.
Run probe.py for a deterministic receipt; --full emits every
word, origin, marked parent history and exact pair event with
full rational values. Compact receipt retains digest of these
unabridged objects, and selected exact denominator data.
All earlier carry remains accessible via the parent objects
and the pinned source tree.
