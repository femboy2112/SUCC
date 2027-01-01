# PRINCIPIA REALIZATIONIS DEFECTUS (RD)
## Virtual fourth-pole differential, selected relative Gamma echo and critical-horizon defect packing

2026-12-31. Additive sequel to CLAUSURAE SPECTRALIS #1220.
**Genuine exact selected-pair and moving-scale class-exhaustion
theorems; OT-08 and normality are still open.** The principal advance
is that the real counterpart of the exact prime-witness cost is
measured on actual pairs at a critical echo horizon, not inferred
from a conductor alone.

### 1. Virtual completion is a signed arithmetic constraint (RD-01)

At one-based force clock n>=1 use the authentic signed taps
$$
r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
\quad U_n=16U_{n-1}+r(n),\quad U_0=0.
$$
The pole coefficients 4,-2,-1,-1 have zero sum. In particular, once
the first three coefficients are fixed, neutrality fixes the fourth
at -1. All four rational poles are genuine, with distinct locations;
"virtual" specifies its operational completion role, not an absent
analytic pole, an arbitrary omitted coordinate, or a fourth
independent source. There are two compatible realizations:

$$
-\frac2{8n-4}-\frac1{8n-2}
=-\frac{3n-1}{(2n-1)(4n-1)},
\qquad
r(n)=\frac6{(8n-7)(8n-4)}
+\frac4{(8n-7)(8n-3)}
+\frac5{(8n-7)(8n-2)}.
$$

Each even-pole tap separately has 2-adic valuation -1. Add 1/2
to each of those taps to move it to the odd-denominator ring;
the paired contribution is the two resulting rational values minus
1. In any nonempty original marked Gamma window at radix 16 the
same half-gauge applies to the accumulated second and fourth lanes:
previous half-denominator terms become 2-integral after multiplication
by 16, the last term is of valuation -1, and the merger has odd
denominator. Thus the two gauges sum to the paired lane plus 1
at every step. They leave no independent parity source. The unwrapped
integer is retained, not erased. The five maps (four original lanes
and paired readout) commute with linear Gamma convolution and its
inverse on the fixed marked path; J*0 evaluation at 16 retains the
full unfurled multiplication journal.

At n=1, r(1)=47/15. The separate residues of 15 times the four
taps in Q/Z are (0,1/2,0,1/2), closing to zero and yielding unwrapped
winding 47. This recovers the actual CL first-clock interior alias.
It does not imply all phase defects are parity artifacts.

### 2. Actual pair echo, not a fabricated edit (RD-02)

For an original state clock n, define the marked H-force displacement
$$
G_{n,H}=U_{n+H}-16^H U_n=\sum_{t=1}^H16^{H-t}r(n+t).
$$
This local displacement does not reset U_n. For two selected start
clocks n,m let
$$
E_H(n,m)=G_{m,H}-G_{n,H},\qquad
d_0=\{U_m\}-\{U_n\},\quad d_H=\{U_{m+H}\}-\{U_{n+H}\}.
$$
These are signed real differences of the displayed circle
representatives, not arbitrary nearest representatives. With the
actual integer winding K,
$$
\boxed{d_H-16^H d_0=E_H(n,m)+K.}
$$
This is the exact realization of the relative forced Gamma defect
on two actual source positions. In Fourier mode k (integer),
$$
e(k d_H)=e(k16^H d_0)e(kE_H(n,m)),\qquad e(x)=\exp(2\pi i x).
$$
All phases are tied to the original-zero source. No edit or independent
sampled numerator enters the identity. Deforming the original chronology
is one possible cause of a defect, but this formula needs no such
realization assumption. The completion tail and its exact cancellation
are accounted for separately in section 7.

### 3. Cross-window prime witnesses and the selected CRT packing lemma (RD-03)

Let H=O(log B) (the proof also works for a fixed polylogarithmic cap),
n,m in a comparable shell [B,C B] with C>=2 fixed. Use CL-03 on
the first window of H marks n+1,...,n+H. At density-one starts, all
4H poles have distinct witnesses p>y_B,
$$
y_B=\exp(\log B/(\log\log B)^2),\qquad \operatorname{ord}_p(16)>H.
$$
The bad-start bound is
$B\exp[-(\log\log B)^2+O(\log\log B)]$ on each dyadic shell,
and remains o(B) on any fixed comparable shell by a finite union.
No assertion of global prime birth is made.

A witness (p,e) of the first window is **reused** by the partner
window if p divides any of its four H raw denominators; otherwise
it is exclusive across both windows. The first window already has
a unique marked pole with p-adic valuation -e; in the second,
there is no p denominator at any mark if exclusive. Gamma weights
are powers of 16, p-units. Therefore
$$
v_p(E_H(n,m))=-e
$$
for each exclusive witness; product P of these prime powers divides
the reduced denominator of E_H. This is exact valuation of the
actual relative source correction, not of a counterfactual edit.

**Selected partner reuse count.** Put
$$
q_B=\lfloor \log(CB)/\log y_B\rfloor+1=O((\log\log B)^2).
$$
For each fixed first-window witness p, reuse means at least one
congruence $8(m+t)+s\equiv0\pmod p$ with
1<=t<=H, $s\in\{-7,-4,-3,-2\}$. These give at most 4H residue
classes for m. If q_B distinct witness primes are reused, choose
those primes in at most (4H)^q_B ways and assign one compatible
residue for each in at most (4H)^q_B ways. CRT modulus exceeds
y_B^q_B>CB, so each combined residue has at most one integer m
inside [B,CB]. Thus, at every good start n,
$$
\boxed{\#\{m:\text{at least }q_B\text{ witnesses reused}\}
\le (4H)^{2q_B}=B^{o(1)}.}
$$
If 4H<q_B the set is empty; at a logarithmic critical H,
q_B=o(H). This is a literal per-start bound even after conditioning
on arbitrary selected pair labels. In contrast, a density-one
statement on all ordered pairs would not suffice for selected
Talisman charges at polynomial resolution. The CRT multiplicity
bound, not an independence heuristic, removes this quantifier issue.

For all remaining partners, at least 4H-q_B+1 witnessed poles are
exclusive. By RD-02,
$$
P\mid\operatorname{lcm}(\operatorname{den}d_0,
                               \operatorname{den}d_H),\qquad
P>y_B^{4H-q_B}.
$$
For mode k use P/gcd(P,k) dividing
lcm(den(k d_0),den(k d_H)); the loss in log conductor is at most
log |k|. When H is comparable to log B and |k|<=B^a for fixed
a<2, all but subpower many partners at each good start have
two-time conductor cost at least
$\exp[\Omega((\log B)^2/(\log\log B)^2)]$.
Equivalently no two polynomial-denominator rational corrections
can simultaneously close both actual phase gaps exactly at that mode.
A correction that closes a rational phase gap modulo integers
has its full reduced denominator, so this is a genuine price for
any exact repair. Arbitrary real approximations need not pay it.

### 4. Neutral fourth pole determines the real critical echo (RD-04)

The signed four-pole kernel is
$$
r(n)=\int_0^1 x^{8n-8}P(x)\,dx,\qquad
P(x)=4-2x^3-x^4-x^5=(1-x)Q(x),
\quad Q(x)=4+4x+4x^2+2x^3+x^4.
$$
For 0<=x<=1, 15x^4<=Q(x)<=15 and
8x^7(1-x)<=1-x^8<=8(1-x). Thus the actual source drop satisfies
$$
\frac{240}{(8n+4)(8n+5)(8n+6)}
\le r(n)-r(n+1)
\le\frac{240}{(8n-7)(8n-6)(8n-5)}.
$$
Use the integral of x^a(1-x)^2 and the given polynomial. This is
the positive derivative induced by residue neutrality; no prime
distribution assumption. Also $0<r(n)\le15/[(8n-7)(8n-6)]$.

Fix B>=2, C>=2 and a nonzero integer Fourier mode k with
1<=|k|<=B^2. Take H to be the least positive integer with
$$
B^2\le |k|16^H\le16 B^2.
$$
Then H<=B and, for k polynomial bounded by B^a, a<2, H~log B
up to fixed constants. For n,m in [B,CB], write the positive-mode
echo e_n(m)=|k| E_H(n,m). Each step in m decreases it, with
$$
\frac{c_C}{B}\le e_n(m)-e_n(m+1)\le\frac{1}{2B},
\quad c_C=\frac{15}{(8(C+1)+6)^3}.
$$
Proof: every force clock m+t is >=B+1 and <=(C+1)B. Use the
drop inequalities and the geometric sum (16^H-1)/15,
$|k|(16^H-1)\ge(15/16)B^2$ and <=16 B^2. The principal lags
therefore have explicit sign, with
$$
\boxed{c_C |m-n|/B \le |kE_H(n,m)|<1/4,\qquad
\operatorname{sign}(E_H(n,m))=-\operatorname{sign}(m-n).}
$$
The no-wrap upper bound uses positivity of G and
$|k|G_{n,H}<|k|(16^H-1)/(64 B^2)\le1/4$.
It holds uniformly even at the first finite scales of this domain.
In particular the actual Fourier phasor discrepancy relative to the
homogeneous Gamma transport is
$$
|e(k d_H)-e(k16^H d_0)|=2|\sin(\pi kE_H)|
\ge 4c_C |m-n|/B .
$$
This is a real approximate rigidity theorem at the declared critical
horizon, not a claim that conductor height controls archimedean gap.

At a logarithmic horizon chosen merely for the aperture,
16^H=M, and for |k|<=M~B^(2/5), the same echo has uniform bound
O(M^2/B^2)=o(1). Exact primitive conductor rigidity is compatible
with real silence there. The neutral source dictates a different
critical horizon $H\approx\log_{16}(B^2/|k|)$.

**Fourth-pole mutation.** If the fourth pole is deleted rather than
coupled, the resulting nonnative force is
$r^\flat(n)=r(n)+1/(8n-2)$, with half-denominator obstruction
and order 1/n instead of order 1/n^2. At n=B,m=2B the extra
decrement per force clock is at least 1/(48B) (H<=B). Therefore
on the native critical horizon
$$
|kE^\flat_H(B,2B)|\ge B/768
$$
while the authentic signal stays <1/4. The two terms have the same
sign, so no cancellation in this lower bound. This demonstrates
why the virtual pole is load-bearing for the no-wrap real
clock: it changes the critical scaling, not only the parity.

### 5. Critical-horizon target-bank packing and class exhaustion (RD-05)

The critical echo as a function of partner m lies in (-1/4,1/4)
and is strictly decreasing with successive spacing at least c_C/B.
For any prescribed circular target a (allowed to depend on n,B,k
and the fixed source, not on partner m), and radius 0<=eps<=1/2,
its circular eps-neighborhood intersects that range in at most two
intervals of length at most 2eps each. Hence
$$
\#\{m\in[B,CB]: \|kE_H(n,m)-a\|_{\mathbb R/\mathbb Z}\le\epsilon\}
\le2(1+\lfloor2\epsilon B/c_C\rfloor).
$$
For a bank of K targets use the union bound. At eps=A/M with
fixed A, normalized same-cell charge of such partners is O_C,A(K)
for Talisman N comparable to B. This holds even if the target
bank is chosen from the actual initial clock and historical source;
conditioning on any selected labels only decreases the count.
A partner-specific target is NOT permitted, and a subpower target
bank for the full hot population is not currently derived.

There is a new concrete reduction at the pinned scale. On the
actual common window I_X of the good prime bank, N is comparable
to X (all port windows overlap over [5X/32+O(1), X/2+O(1)] when
nonempty); take B=floor(X/8), C=6 for sufficiently large X.
M_X=16^floor((2/5)log_16 X), M comparable to B^(2/5).
Each ordered selected same-cell pair has weight
$\sum_{p:L_p\nmid (m-n)}\log p\le W$.
Use the exact prescribed charge, restricted to any pair class S:
$$
\chi_X^S(n)=\frac{M_X}{NW}\sum_{m\in I_X:j_m=j_n, (n,m)\in S}
\sum_{p:L_p\nmid(m-n)}\log p.
$$
No ensemble averaging or integer weights in this deduction.

* **Bad-start / high witness reuse:** at bad starts (o(N) by CL)
  use 0<=chi<=M. At good starts the heavy-reuse count is B^{o(1)}
  by CRT and the charge <= M B^{o(1)}/N=o(1).
* **Cheap two-time repair:** for any fixed D, pairs with
  lcm(den(kd_0),den(kd_H))<=B^D lie in the preceding exceptional
  class for all sufficiently large B. Polynomial modes k up to
  M are allowed. This is a two-time exact cost, not absence of
  approximate rational repairs.
* **Echo-compatible class:** couples whose actual relative echo
  lies in at most M^{o(1)} allowed target arcs of radius A/M at
  each start. The preceding packing bound gives chi<=M^{o(1)}.
  In particular the homogeneous Fourier echo target zero is paid.
  For zero target this includes a relative lag restriction O(B/M);
  the packing theorem is stronger in allowing arbitrary shifted
  per-start target banks. This is not a bound on all hot cells.

For each of these classes separately
$$
\frac1{N\log M}\sum_{n\in I_X}\log(1+\chi_X^S(n))\to0.
$$
Use limsup and log(1+x+y)<=log(1+x)+log(1+y) for nonnegative parts.
Therefore OT-08 is equivalent to the same gate on the remaining
selected pairs after removing these proved-negligible log-charge
classes, for any fixed cheap cap, fixed mode or deterministic allowed
polynomial mode sequence, and subpower per-start target bank.
The residual has large exact two-time conductor cost and echo
outside the permitted target arcs. No assumption all actual
persistent Fourier defects arise from clock edits is needed.
This is a legitimate selected-class exhaustion, NOT a proof that
the residual is small. The cheap price may overlap prior Talisman
bank pressure; we do not claim a new global collision bound.

### 6. Riemann-Zappa exact primitive Fourier realization (RD-06)

Use the native dyadic low-bit labels w_n=floor(M {U_n}) in Z/M,
M=2^d (repository M is a power of 16). At primitive binary level j
and one marked pair with integer difference delta=w_m-w_n,
$$
\sum_{\substack{0\le a<2^j\\a\ \mathrm{odd}}}
e(a\delta/2^j)
=2^j1_{2^j\mid\delta}-2^{j-1}1_{2^{j-1}\mid\delta}.
$$
The signed primitive root sum is exactly the inherited shell
coefficient shell_weight(first_split,j,d). This follows by
subtracting the even-character geometric sum from all characters.
It is +2^(j-1) for a surviving pair, -2^(j-1) at its first
split, and zero beyond it. No approximate complex arithmetic is
needed. Absolute variation counts separately. For any actual
selected pair partition all signed currents and absolute variations
are linear sums on those marked pair classes; retain (lag, residue
difference, class) histograms in both raw/descendant views,
including signed split/merger marks. For a fixed Fourier mode
h=k M/2^j on a quantized phase, the difference from the true
character is at most 2 pi |h|/M; for h comparable to M this
need not be small. The cyclotomic identity is discrete exact,
not a substitute for the continuous selected Fourier form.

For N comparable to B and a class with O(K B/M) partners
per start, using |shell_weight|<=2^(j-1) bounds its total
absolute normalized shell contribution summed over levels by
O(K) (use geometric sum, normalization 2/N^2 on unordered forward
pairs, or 1/N^2 on ordered pairs). On good starts the rare
high-reuse class contributes at most O(M B^{o(1)}/N)=o(1)
across all levels. Bad starts remain explicit; only the log charge
gate controls them without an aggregate second-moment assumption.
The archive stores exact finite raw/completed common-mark shell
partitions and the full-bank raw-to-descendant frame current, not
a fabricated population comparison.

### 7. Completion, residual and honest next lamp (RD-07)

For the authentic tail T_n,
$$
16^H T_n=G_{n,H}+T_{n+H}.
$$
Subtract the identities at m,n:
$$
16^H(T_m-T_n)-E_H(n,m)=T_{m+H}-T_{n+H}.
$$
The source-derived tail intervals verify this identity at both
outward rational endpoints using aligned depths. The completed
phase therefore has zero forced echo: the actual tail compensates
the raw signal. This is not a low-conductor rational clock edit.
For raw selected pairs at the critical horizon there is a
deterministic order-one defect for macroscopic lags; a selected
near return at the descendant can still be realized by the original
amplified relative phase d_0 canceling the source echo in Q/Z.
In particular same-bin initial and descendant labels do NOT
imply that their homogeneous high-frequency transport lies near
zero. The inherited numerator may align with a large echo.
At short horizons the real echo can approach zero while the
exclusive prime denominator grows, another decisive adverse control.

**Next lamp:** bound the simultaneous source-selected incidence
$\|k16^H d_0+kE_H(n,m)\|$ in the high-conductor, outside-target
residual, on the actual M_X common window. A sufficient new
statement would restrict concentrated hot partners to subpower
per-start predicted echo arcs or show their complementary charge
is sublog independently. That is a source-sensitive cancellation
problem: need expose the authentic historical numerator's correlation
with the monotone echo, not replace either by independent samples.
The new packing and CRT lemmas pay genuine subfamilies, but the
residual contains real selected pairs (finite receipt). We have
not obtained the necessary selected upper estimate. Preserve
the weaker weighted Weyl equivalence from CL-07; it remains an
equivalence to qualitative normality, not the stronger OT-08 gate.
No RH or physical interpretation is asserted.
