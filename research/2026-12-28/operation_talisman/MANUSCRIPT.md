# OPERATION TALISMAN — overlapping prime-window affine carry coercivity

Intake: Ascensio IV, main
`52ae61d28721afcf42dc6316aaab008d1ef2da91`. Maintainer's 2026-12-28 intuition:
prime/arithmetic structure is recursively affine; the invariant is the
common reality, and disagreements arise when finite frame deformations
drop coupling information. We recover an exact realization on one BBP
chronology. No physical identification and no π-normality claim.
[Active strategy and stopping rule](../../../docs/ascensio/OPERATION_TALISMAN.md).

**Authority.** OT-01–07 are paper deductions under their declared domains,
with inherited elementary/classical inputs explicitly named. OT-08 is
OPEN. No claim of scholarly priority or new formal verification. Finite
replay [implementation](../../../observational_succ/talisman_overlap.py)
and [tests](../../../tests/test_talisman_overlap.py) are separate evidence.

## OT-01 — same-source frames are affine; a removed prime is not a new source

Use the literal four-tap prefix
$$
r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),\quad
U_0=0,\quad U_n=16U_{n-1}+r(n).
$$
The combined two even-denominator taps have odd denominator; the historical
conductor uses the **reduced forcing**, retaining the four taps in the record.
By the BBP identity $x_n=\{U_n\}$ and
$z_n=\{16^n\pi/16\}$ differ by the positive tail
$T_n<1/(8n+1)^2$ (source passport). The U's are unwrapped.

For $p=8u+1$ prime, $p\ge17$, the first allowed multiple of $p$ in the
four denominator lanes is $p$ at $n=u+1$, with coefficient 4. The next is
$4p$ at $n=4u+1$ (multiples 2 and 3 have residues absent from the lanes).
No $p^2$ occurs before this second contact, and the first numerator is a
unit at $p$. Hence on $I_p=[u+1,4u]\cap\mathbb Z$,

$$
A_p(n)=\frac{4\cdot16^{n-u-1}}p,\qquad U_n-A_p(n)
\quad\text{is }p\text{-integral}.
$$

This is the authentic first window of SCE-04/05, not a generic Euler
coordinate. In any nonempty finite prime bank $\mathcal P$ of these
primes, let $I=\cap_p I_p=[a,b]\cap\mathbb Z$ and $N=b-a+1$. For a subset
$S\subset\mathcal P$, define $A_S(n)=\sum_{p\in S}A_p(n)$ and
$C_S(n)=U_n-A_S(n)$. On each occurrence $n$ the frame is $(S,A_S,C_S)$.
Transitions $S\to T$ act by the signed translation
$C_T=C_S+A_S-A_T$. Their composition telescopes, identities and inverses
are literal, and the complete source $A_S+C_S$ is invariant. On every
interior step $n\to n+1$ in $I$, $A_S(n+1)=16A_S(n)$ and
$C_S(n+1)=16 C_S(n)+r(n+1)$. The square of a frame transition with that
chronological arrow commutes. In particular the frame groupoid acts over
the actual occurrence category; there are no arrows identifying different
source epochs on coincident observations alone. Erasing a winding or
reducing a report is not necessarily a faithful realization. This is the
typed special case of Ascensio AG-1–3 and AO-1, not a claim that arbitrary
real/adic maps are isometries or that arithmetic is physical GR.

## OT-02 — the bank-wide affine overflow (PROVED LOCAL)

Set
$$
D=\operatorname{lcm}_{1\le j\le b}\operatorname{den}r(j),\quad
Q=\prod_{p\in\mathcal P}p,\quad L=D/Q.
$$
For every bank prime the unique first tap gives $v_p(D)=1$; thus $L$ is
integer and $(Q,L)=1$. $D$ is the historical, not last-state reduced,
conductor. Do **not** replace it with the chronological H-cofactor of
LC-04. All $Z_n=D U_n$ are exact integers. Euclidean division gives
$$
Z_n=Q z_n^*+b_n,\quad 0\le b_n<Q,\qquad
z_n^*=L w_n+c_n,\quad 0\le c_n<L.
$$
Here $z_n^*$ is an *unwrapped integer quotient*, not the completed phase
$z_n$ in OT-01. $w_n=\lfloor U_n\rfloor$ and
$x_n=(c_n+b_n/Q)/L$. This gives a marked bijective chart for the integer
$Z_n$, retaining both high quotients and complete signed winding.

For $n,n+1\in I$, $Q\mid D r(n+1)$, since no bank prime has another
denominator tap. With $f_n=Lr(n+1)\in\mathbb Z$ and
$\kappa_n=\lfloor 16b_n/Q\rfloor\in\{0,\ldots,15\}$,
$$
b_{n+1}=16b_n-Q\kappa_n,\qquad
z^*_{n+1}=16z^*_n+f_n+\kappa_n,\qquad
c_{n+1}=[16 c_n+f_n+\kappa_n]_L.
$$
Thus the pure bank clock is a finite affine rail; its overflow is precisely
the term that must be paid by the complementary quotient. If the radix
chronology is integrated or inverted by the order-one Gamma triangular
operator of AO-2, the **two** inhomogeneous inputs $f$ and $\kappa$ must
travel with the actual left/right boundary. The open estimate is not
supplied by that invertible triangular transform.

In the additive CRT frame $A=Q A_{\mathcal P}(n)\in\mathbb Z$,
$E=L C_{\mathcal P}(n)\in\mathbb Z$ (all bank poles removed), the chart
change is
$$
b_n=[LA]_Q,\qquad z_n^*=E+\lfloor LA/Q\rfloor.
$$
This is an exact (marked) affine shear plus integer carry, verified by
$Z_n=LA+QE$. In particular the apparent size of the local bank in the
real fraction is **at most $1/L$ in the mixed quotient chart**; it is not
a free real innovation of amplitude $1/p$ in that chart. The additive
frame has the latter primary phases with the missing coupling restored
by the displayed carry. Dropping $\lfloor LA/Q\rfloor$, $w_n$, or
$\kappa_n$ is a different report. This precise distinction is the
finite arithmetic reading of the author's frame-deformation intuition.

## OT-03 — shared returned pair, literal numerator (PROVED LOCAL)

For $a\le n<m\le b$, $h=m-n$, $R=[D(U_m-U_n)]_D$ and
$R=Q s+d$ with $0\le d<Q$, $0\le s<L$. From OT-02,
$$
d=[(16^h-1)b_n]_Q,
\quad
s=\left[(16^h-1)c_n+
 \left\lfloor\frac{(16^h-1)b_n}{Q}\right\rfloor+
 \sum_{i=n}^{m-1}16^{m-i-1} f_i\right]_L.
$$
This follows by unrolling $Z_{i+1}=16Z_i+Q f_i$; note that the high
quotient of $(16^h-1)b_n$ pays every overflow within the cut. It is not
the same as summing independently chosen low residues. Denominators
$v_p(D)=1$ and $A_p(n)$ imply
$$
 p\mid\operatorname{den}(U_m-U_n)
\iff p\nmid R \iff L_p\nmid h,
\quad L_p=\operatorname{ord}_p(16).
$$
The same criterion holds for any representative modulo integers, including
a centered real gap. For a removed single-port frame $C_{\{q\}}$ the
identical denominator predicate survives at all $p\ne q$; only $q$ is
removed. Thus all per-port complements record the **same** pair's
remaining bank, not separate independent debts. The full-bank complement
is coprime to $Q$ but the high quotient of the shear retains its coupling.

If $x_n,x_m$ land in the same real cell of width $1/M$, their centered
gap has absolute value $<1/M$. Therefore $s/L$ lies at circular
distance $<1/M+1/L$ from 0. Conversely determined pair remainders
certify the exact bin/distance test when both endpoints' phases are
available; a small pair distance alone is not a same-bin assertion.
This gives the explicit remaining crowded quotient, not a uniform
distribution of that quotient.

## OT-04 — denominator and fiber coercivity on the actual overlap (PROVED LOCAL)

No statistical or randomness hypothesis. Put $\ell=\min_{p}L_p$ and
$W=\log Q>0$. Uniform occurrence sampling on the $N$ actual times is the
only law. Let $H$ starts (fraction $\alpha=H/N>0$) occupy a list of $K$
real cells at resolution $M$. Let $E_J$ be all **ordered** pairs of those
starts in the same cell, including self-pairs. With cell sizes $s_j$,
Cauchy gives $|E_J|=\sum s_j^2\ge H^2/K$. Set
$$
Q_{nm}=\prod_{p:L_p\nmid(m-n)}p.
$$
On diagonal this is 1. For each fixed $n$, at most $\lceil N/L_p\rceil$
possible partners have identical $p$-label (just residue class $n\bmod L_p$).
Restricting to a cell or a hot subset only reduces that count. Consequently,
$$
\frac{1}{|E_J|\,\log Q}\sum_{(n,m)\in E_J}\log Q_{nm}
\ \ge\ 1-\frac{K\lceil N/\ell\rceil}{H}
\ \ge\ 1-\frac{K}{\alpha}(1/\ell+1/N).
$$
Each charge is a genuine factor of the exact denominator by OT-03.
Markov: the fraction of these pairs for which
$Q_{nm}< Q^{1-\theta}$ is at most
$K(1/\ell+1/N)/(\alpha\theta)$ for $0<\theta<1$.
This includes all diagonal and overlap accounting. Removing one prime
subtracts at most $\log p$ from the certified logarithmic charge of that
same pair; subtracting separate frame debts from a finite source budget
without eliminating overlap would falsely multiply evidence. For the
full-bank product, it is the raw gap that has the certified divisor,
not the bank-free complementary gap's denominator.

There is a parallel conditional fiber statement. For any subset of $H$
starts (even adaptively chosen), the full finite $p$-label has atoms
of mass at most $\lceil N/L_p\rceil/H$. Conditional on membership in the
hot subset, entropy $H(B_p)$ is at least
$\log(H/\lceil N/L_p\rceil)$. If the real cell label has at most $K$ values,
then the conditional Shannon entropy obeys
$$
H(B_p\mid J)\ge\log\frac{H}{K\lceil N/L_p\rceil}.
$$
Use max-atom entropy and $H(B_p\mid J)\ge H(B_p)-H(J)$. A negative
lower bound is harmless. The analogous bound for the full bank may use
the lcm of its orders, since equal bank labels occur precisely on that
period. Never sum these individual conditional entropies as though
independent: the joint information cannot exceed $\log N$.

## OT-05 — clipped logarithmic charge and selected sparse-list debt (PROVED LOCAL)

Use any positive port weights $w_p$ (e.g. $\log p$, or exact integer
weights in a receipt). Write $W=\sum w_p$, $j_n=\lfloor Mx_n\rfloor$ and
$m_j=\#\{n\in I:j_n=j\}$, $P_j=m_j/N$. Define the per-start degree
$\lambda_n=M m_{j_n}/N$ and charge
$$
\chi_n=\frac{M}{NW}\sum_{m:j_m=j_n}\sum_{p:L_p\nmid(m-n)}w_p.
$$
Because the same-bin, same-port multiplicity at each start is at most
$\lceil N/L_p\rceil$, **uniformly, on this actual sample**,
$$
0\le\lambda_n-\chi_n\le\delta
 := M\lceil N/\ell\rceil/N\le M(1/\ell+1/N).
$$
For $\log p$ weights, $\chi_n$ is exactly the bank-denominator log charge
of OT-04. Its arithmetic calculation is a histogram over $(j,n\bmod L_p)$,
not a sampled Galois mean. Bounded-degree logarithmic renormalization
also matters: $\log(1+\cdot)$ is 1-Lipschitz on the nonnegative reals.
Put $\mathcal B=N^{-1}\sum_n\log(1+\chi_n)$ and
$D_{\rm KL}=\sum_{j:P_j>0} P_j\log(M P_j)$.
Then
$$
 D_{\rm KL}-\delta\le\mathcal B\le D_{\rm KL}+\log2.
$$
Indeed $N^{-1}\sum_n\log\lambda_n=D_{\rm KL}$ and
$$
0\le\sum_{j:P_j>0}P_j\log(1+1/(MP_j))
\le\log(1+\#\{j:P_j>0\}/M)\le\log2
$$
by Jensen. This is exact finite entropic accounting, not an upper estimate
from the sign of a covariance. If a list of $K$ cells captures $\alpha$
mass, grouping the KL divergence on membership/nonmembership gives
$$
\mathcal B\ge\alpha\log(M/K)-h_2(\alpha)-\delta.
$$
The two-cell KL identity follows from the chain rule or log-sum inequality;
the discarded complement term $-(1-\alpha)\log(1-K/M)$ is nonnegative.
In particular $K\le M^{1-\eta}$ with persistent $\alpha>0$ incurs at
least $\alpha\eta\log M-\log2-\delta$ mean log carry charge.

For general empirical laws the sparse-list avoidance condition for every
fixed $0<\eta<1$ is equivalent to $D_{\rm KL}/\log M\to0$ as $M\to\infty$.
Forward: hot cells $P_j>M^{-1+\eta}$ have cardinal at most $M^{1-\eta}$;
if their mass is $o(1)$, then $H(P)\ge(1-o(1))(1-\eta)\log M$, and let
$\eta\downarrow0$. Reverse: the last two-cell bound. This is exactly why
rare concentration can be trimmed rather than requiring an excessive
untrimmed L2 bound. A hot set can vary with $X$; no shift-invariance of
that selected subset is asserted.

## OT-06 — actual quotient repulsion and the matched lock (PROVED LOCAL)

The lower charge cannot by itself yield an upper budget. To separate what
uses the exact source, apply the positive split and derivative bounds
already proved in [SP1](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md):
for $t\ge2$, $15/(32t^3)\le-r'(t)\le15/(4t^3)$. Fix $h\in[1,N)$
and suppose $c_{n+h}=c_n$. Use a real lift of the signed quotient gap with
initial value 0. While both times stay in the overlap it obeys
$$
d_{s+1}=16d_s+r(n+h+s+1)-r(n+s+1)
 +(\kappa_{n+h+s}-\kappa_{n+s})/L.
$$
By the explicit overflow range, if
$15h/(32(b+1)^3)>15/L$, each force is strictly negative and has absolute
value at most $A_h=15h/(4a^3)+15/L$. Thus
$0<-d_s\le A_h(16^s-1)/15$ for $s\ge1$. For
$1\le s\le\lfloor\log_{16}(1/A_h)\rfloor$ the lift stays within
$(-1/15,0)$, so **no exact quotient contact recurs at that lag**. Count
contact starts by this separation. The derivation is the carried
mixed-quotient counterpart of SP1, whose raw-state tiny-tip method is
credited. On late banks in OT-07, $L$ grows exponentially and
$A_h=O(h/X^3)$, so the number of contacts at a specified lag is
$O(N/\log X+1)$. This does not control $1/M_X$-scale visits, which
are much wider and need not be exact quotient coincidences.

**Hostile finite control, not BBP.** Keep the same $D,Q,L$, actual bank
$b_n$, $\kappa_n$, and time labels on the overlap, but use comparison
quotient with $\widetilde c_n=L-2$ for all $n$. Start with the actual
winding at entry, replace only the complementary quotient, and evolve
the *unwrapped* comparison equation with
$$
\widetilde f_n=30-\kappa_n,\quad
\widetilde r(n+1)=(30-\kappa_n)/L>0.
$$
Then $16(L-2)+30\equiv L-2\pmod L$, so every phase lies in
$[1-2/L,1-1/L)$, hence in the last cell when $L>2M$. Every bank
label and denominator-part charge still holds. The forcing is tiny positive
and altered; the entry anchor is altered. It is not an alternative literal
source. On the late bank $L\gg X^3$, literal $f_n=Lr(n+1)>30$ by the
positive split, so this lock fails **every** interior force equation and
also the repulsion test. Another wrong-entry control uses literal future
forces after an engineered exact quotient collision; repulsion still
holds there, so repulsion does not authenticate the original entry or
prove the larger scale. The script solves $15c+f_n+\kappa_n\equiv0
\pmod L$ when the gcd allows and tests the subsequent horizon; it
does not pretend that the original source had this collision.

This countermodel separates the exact lower charge from statistical
coercivity. Even near-full bank denominator height and tiny positive force
are insufficient. The actual source has vast complement height; no
independently justified upper expenditure limit was obtained. Do not
import Collatz fixed-integer reserve bounds as an upper BBP budget.

## OT-07 — fixed-scale all-clock implication (PROVED CONDITIONAL)

Choose the full good-prime bank $\mathcal P_X$ and aperture as in the
[pinned campaign](../../../docs/ascensio/OPERATION_TALISMAN.md). The
classical PNT in the fixed progression $1\pmod8$ and SCE-06 give
$O(X/\log^3 X)$ bad primes (divide
$\prod_{j\le\sqrt{X}/\log(X/2)}(16^j-1)$ into distinct bad-prime
factors on a dyadic shell). Thus good primes in every fixed relative
subinterval exist eventually. In particular $p_{\min}=X+o(X)$,
$p_{\max}=5X/4+o(X)$, and the overlap has
$a=5X/32+o(X)$, $b=X/2+o(X)$, $N=11X/32+o(X)$.
Its bank log product is $\sim X/16$ by PNT-AP and the same excluded mass.
Primes $q\equiv1\pmod8$ in $[X/4,X/2]$ are outside the bank and their
first taps already belong to the historical $D$; hence $\log L\gg X$.
Here $\ell>\min_p \sqrt p/\log p\gg\sqrt X/\log X$.
Since $M_X\asymp X^{2/5}$, $\delta=O(X^{-1/10}\log X)=o(1)$.

For a hot cell list of size $K\le M_X^{1-\eta}$ and fraction
$\alpha\ge\alpha_0>0$, OT-04 therefore forces all but
$O_{\alpha_0,\theta}(X^{-1/10-2\eta/5}\log X)$ of its ordered same-cell
pairs to retain a denominator divisor at least $Q^{1-\theta}$.
The single-port conditional entropy bound is at least
$(1/10+2\eta/5)\log X-O(\log\log X)$ on that subset. These lower
bounds are genuine selected-source requirements, not a contradiction:
even non-hot pairs can carry full denominators.

Assume OT-08: $\mathcal B_X=o(\log M_X)$ on **all large integer X**.
OT-05 then gives $H(P_X)=\log M_X-o(\log M_X)$, including the rare
hotspot allowance. Put $d=\log_{16}M_X$. The true completed phase
$z_n$ differs by $0<T_n<1/M_X$ eventually. Its cell label is either
the same as that of $x_n$ or the next cyclic cell. Conversely each
destination had at most two possible cell predecessors. Hence
$H(P_X^{\rm true})\ge H(P_X)-\log2$ by the entropy chain rule
(no seam/boundary assumption). This recovers the carry-safe transport
of SCE-04 and the trimmed theorem without reweighting the original starts.

Fix $k\ge1$. Split each full true $d$-word into $q=\lfloor d/k\rfloor$
consecutive $k$-words and a remainder. At each internal offset the
empirical $k$-word law differs from the full overlap's initial $k$-word
law in TV by at most $d/N$, since shifts change only the ends. Entropy
continuity on the fixed $16^k$ alphabet and subadditivity give
$$
H(P_X^{\rm true})\le q H(P_{X,k}^{\rm true})
 +(d-qk)\log16+q\,o(1).
$$
Therefore $H(P_{X,k}^{\rm true})\to k\log16$ and every fixed word
frequency approaches $16^{-k}$ on the common windows. This uses the
entire chronology including the $d-1$ future digits, not stationarity of
a trimmed subset. For a bounded centered true $k$-word indicator,
let $S(T)$ sum its values for $1\le n\le T$. Pick $X=2T$. The
right endpoint is $T+o(T)$ and the left is $5T/16+o(T)$. Thus
$S(T)-S(\lfloor5T/16\rfloor)=o(T)$. Taking a limsup of
$|S(T)|/T$ gives at most $5/16$ times itself, hence zero. This proves
base-16 normality of $\pi/16$ and π (one-digit shift), and base 2.
It proves neither decimal nor absolute normality. This coverage proof
replaces the many-prime window-selection issue by one fixed common bank.

The moving-scale premise is stronger than qualitative normality on general
sequences: the SCE-03 repeated-de-Bruijn stages of length $16^{j^2}$
and periods $16^j$ give a normal word. Along a subsequence of $X$ with
the whole common window deep in a single such stage and $X$ comparable
to its length (possible by the endpoint asymptotics), only $16^j$
different $d\asymp j^2$-words occur, forcing an entropy rate deficit.
This pays the novelty tax for the prescribed schedule, not a claim that
the selected arithmetic upper bound is an easier theorem.

## OT-08 — precise remaining hole (OPEN)

Prove $\mathcal B_X=o(\log M_X)$, or an independently justified
upper budget that implies it. OT-05 makes this a charge representation
of predetermined-scale entropy, not a proof of the upper bound.
The next sought source-specific lemma is a packing/renewal bound for
high multiplicity coarse quotient fibers in OT-03, using both actual
integer $z^*$ and the signed chronological input $f$ and $\kappa$.
If it only controls tiny tip contacts in OT-06 or is already equivalent
to the target, preserve its scope and do not promote status. The frame
identity is a mathematical constraint surface, not a claim of physical
Lorentz invariance; prime windows overlap on the **same** source and
are not independent witness trials.

## Claim ledger and provenance

| ID | Verdict | Principal inputs / guard | Next discriminator |
|---|---|---|---|
| OT-01 | PROVED LOCAL | SCE-04/05, AG-1–3/AO-1; same occurrence only | apply an actual frame switch then reverse; detect dropped winding |
| OT-02 | PROVED LOCAL | historical conductor, AO-2 Gamma, source passport | drop overflow and check chronology; no free prime innovation |
| OT-03 | PROVED LOCAL | exact unrolled recurrence, prime order | direct rational pair denominator vs residue, signs and wrapping |
| OT-04 | PROVED LOCAL | Cauchy, exact multiplicity, all ordered pairs | count an engineered hot fiber; compare common instead of independent budgets |
| OT-05 | PROVED LOCAL | KL grouping and Jensen | exact charge histograms, rare hotspot vs complete lock |
| OT-06 | PROVED LOCAL; matched lock REFUTES bank-only inference | SP1 bounds, explicitly altered force and entry | exact-contact control under literal future, changed overflow and source mutation |
| OT-07 | PROVED CONDITIONAL, implication only | SCE-02/03/06, trimmed entropy, named PNT-AP | verify endpoint coverage; growing-scale source premise unpaid |
| OT-08 | OPEN | no upper charge budget | derive nonbirth return packing at the declared moving width |

Pinned donor files (unchanged): [SCE](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-10-24/PI_SOURCE_COLLISION_ENTROPY.md),
[trimmed entropy](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-10-24/PI_TRIMMED_JOINT_ENTROPY.md),
[source passport](../../../docs/principia/SOURCE_PASSPORT.md),
[proof spine](../../../docs/principia/PROOF_SPINE.md),
[SP1–3](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md),
[Ascensio observers](../../../docs/ascensio/OBSERVERS.md).
Original source implementation `observational_succ/duck_bbp.py`
(blob `34cb7b64f6975e05586ec220a4655961a8e7b636`).
No archived theorem, origin identifier, generated registry, or historical
validation receipt modified. New claims have local path-qualified IDs.

## Reproduce

From a full checkout:

~~~sh
PYTHONPATH=. python research/2026-12-28/operation_talisman/probe.py
python -m unittest discover -s tests -p 'test_talisman_overlap.py' -v
sha256sum -c research/2026-12-28/operation_talisman/SHA256SUMS
~~~

The finite receipt uses conservative integer-certifiable good banks at
$X=1024,8192$, includes an off-schedule aperture as a calibration only,
and retains exact counts, weights, gaps and unwrapped state digests.
Only descriptive logs are floating. This is not a fit, normality test at
infinite resolution, or empirical proof of OT-08. The full asymptotic
bank is defined in OT-07, not by the conservative finite selector.
