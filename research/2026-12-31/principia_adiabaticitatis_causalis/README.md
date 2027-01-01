# PRINCIPIA ADIABATICITATIS CAUSALIS
## Compulsory binary exit, quantized fixed-origin renewal, primitive depletion

Direct parent PRINCIPIA REFLEXIONIS CAUSALIS (#1239,
f63c2550a4f910b5c52cc7e945a03a4a2227cb05).
Read HOLE_CONTRACT.md. Native positive odd N-encoded J*0:
\(x_{k+1}=(3x_k+1)/2^{a_k}\), \(a_k=v_2(3x_k+1)\).
All paid Gamma words, primitive rails, formal zero/terminal masks,
Ping-Pong, RC shift/head/reflection certificates, and before/after marked
Riemann–Zappa parent trees retained. No stochastic model, negative orbit
assumption, return-existence assumption, or assertion that Collatz is proved.

### AD-01 — signed denominator frontier and primitive factor (PROVED)

For a **positive live RR revelation** at source clock i, let
\(\sigma_i=(-1)^{a_i+1}\), \(t_i=(1+\sigma_i2^{a_i})/3\), old credit
\(c_i\), newly unlocked U_i>0, \(R_i=(x_i+t_i)/3^{c_i}>0\).
Let \(A_k=\sum_{r<k} a_r\), \(Q_k=2^{A_k}/3^k\),
\(W_k=Q_k x_k=x_0+\sum_{r<k}Q_r/3\).
TR-04 and RC-08 give
\[
 F_i=Q_i3^{c_i}R_i=Q_{i+1}(x_{i+1}+\sigma_i)
 =W_{i+1}+\sigma_iQ_{i+1}.
\]
The selected target rail \(z_i=x_{i+1}+\sigma_i>0\) has primitive
decomposition \(z_i=2^{p_i}3^{h_i}u_i\), p_i>=1, h_i>=1, u_i coprime
to 6. In fact \(3(x_i+t_i)=2^{a_i}z_i\), so h_i=1+c_i+v3(R_i).
Define the **signed** normalized denominator index and cumulative binary
index
\[
 b_i=A_{i+1}+p_i,\qquad d_i=i+1-h_i,\qquad
 F_i=2^{b_i}3^{-d_i}u_i.
\]
The reduced denominator of F_i is \(3^{(d_i)_+}\). RR caps at clock i give
\(i-c_i-U_i=(d_i)_+\), exactly the TR accessible frontier, including the
early capped and uncapped cases. No clipping of signed d_i in factor
or quotient. Raw growth \(x_{i+1}+1\le(3/2)^{i+1}(x_0+1)\) by direct
induction on odd arrows proves
\[
 3^{d_i}\ge \frac{2^{i+1}}{x_0+1}.
\]
Indeed \(3^{h_i}\le z_i\le x_{i+1}+1\). Thus for any fixed positive
origin, d_i eventually positive, grows at least linearly in i, and
retreat of signed d and actual frontier coincide after that finite
clock. The inequality is universal for paid live events, not based on
distinctness or empirical growth rates.

### AD-02 — binary exit forbids homogeneous live renewal (PROVED)

This closes the zero-shift loophole, rather than assuming nonzero Gamma
carry. Between **any** two positive live revelations at i<j, compare the
actual next rail to the fixed signed algebraic reference
\(p=-\sigma_i\), with fixed exact letter
\[
 \lambda=\begin{cases}1&p=-1,\\2&p=1.\end{cases}
\]
The reference is only an algebraic comparator: \(3p+1=2^\lambda p\).
At each raw clock k starting at i+1 put \(D_k=v_2(x_k-p)\).
From \(3x_k+1=2^\lambda p+3(x_k-p)\):

* If D_k>lambda, the actual letter is lambda and
  \(x_{k+1}-p=3(x_k-p)/2^\lambda\); D_{k+1}=D_k-lambda.
* If D_k<lambda, the actual letter is D_k, strictly below lambda.
* If D_k=lambda, cancellation makes the actual letter strictly above lambda.

Thus at the first mismatch clock \(\ell\ge i+1\),
\(D_\ell=\min(a_\ell,\lambda)\) and
\[
 \boxed{b_i=A_\ell+\min(a_\ell,\lambda).}
\]
The next live event j has \(a_j\ge b_\eta+3^{c_j}\ge4\), by RR equality
resonance and exact letter threshold. It cannot have letter lambda,
so the exit exists at or before j; both references and all intervening
matched clocks are recorded. If exit before j, then
\(b_i=A_\ell+\min(a_\ell,\lambda)\le A_{\ell+1}\le A_j\).
If exit at j, \(b_i\le A_j+2\). The later target rail is positive even,
so \(b_j=A_{j+1}+p_j\ge A_j+a_j+1\). Hence
\[
 \boxed{b_j-b_i\ge a_j-1\ge 3^{c_j}\ge3.}
\]
This is a **strict native cumulative binary advance for every live
renewal**, across either old selected sign. No assumption of a
hypothetical nonrepeat, small spectral shift, or density is required.
Neither early terminal 1 nor zero residual is a live event.
In particular \(F_j\ne F_i\). The TR homogeneous formal carry case
\(K=0\) cannot occur between two positive live revelations:
\[
 v_2(K_{ij})=b_i-A_i,\quad K_{ij}\ne0.
\]
Proof: \(F_j-F_i=Q_i K_{ij}/H_{ij}\); the difference's binary valuation
is exactly b_i by strict inequality, and H is a power of 3. This is
an additional source-sensitive exact valuation on the signed carry.
The general algebraic homogeneous comparison of TR remains lawful
outside this live-live domain. There is no deletion of a formal zero
or negative reference. The exit certificate is independently testable
from raw letters.

### AD-03 — reduced rational renewal quantum (PROVED)

For successive live events let \(B=b_j-b_i\), \(D=d_j-d_i\),
\(g=\gcd(u_i,u_j)\). AD-02 gives B>=3. Reducing the exact gain as a
positive rational, unique factorization yields
\[
 \boxed{
 \frac{F_j}{F_i}=1+\rho_{ij}=
 \frac{N}{L}=
 \frac{2^B3^{(-D)_+}(u_j/g)}
 {3^{(D)_+}(u_i/g)}
 },\quad \gcd(N,L)=1.
\]
Use L for the reduced **renewal denominator**, not the progression
stride of RC or the source-specific primitive row variable. N is even,
L odd. Thus N-L is odd and nonzero; exact signed relative shift
\(\rho_{ij}=(N-L)/L\) is never zero. In particular
\[
 |\rho_{ij}|\ge1/L,\quad
 |\log(F_j/F_i)|\ge\frac{|N-L|}{\max(N,L)}\ge\frac1{L+1}.
\]
For N>=L+1 use \(\log(1+t)\ge t/(1+t)\) for positive t; for N<L use
\(-\log(1-t)\ge t\). The final lower bound follows by monotonicity in
positive integral numerator gap. Define renewal quantum q_ij=1/(L+1)
and signed quantum sign(rho)*q. Retain the stronger exact rational bound,
N-L, common primitive factor and both valuations; q is not a probability
or a magnitude substituted into the native F. This is a discrete
obstruction to continuing bounded-denominator renewal, not simply an
inequality about real small shifts. AD-02 excludes even the zero-price
bypass that would exist for arbitrary affine pairs.

### AD-04 — fixed-origin harmonic tail quantizes renewal (PROVED)

For a live link i→j, both targets x_{i+1}, x_{j+1} are at least 3.
Writing \(F_i=W_{i+1}(1+\sigma_i/x_{i+1})\) gives
\[
 \log(F_j/F_i)=
 \sum_{k=i+1}^{j}\log(1+1/(3x_k))
 +\log(1+\sigma_j/x_{j+1})
 -\log(1+\sigma_i/x_{i+1}).
\]
Here W_{k+1}/W_k=1+1/(3x_k) exactly. The signed endpoint difference
is essential. Since \(|\log(1\pm1/y)|\le 1/(y-1)\le3/(2y)\) for
y>=3, every link has the rational upper bound
\[
 |\log(F_j/F_i)|\le
 H_{ij}=\frac13\sum_{k=i+1}^{j}\frac1{x_k}
 +\frac32(1/x_{i+1}+1/x_{j+1}).
\]
H_ij here denotes a harmonic cost, not the Gamma H. This is sharper than
the global RC-08 relative bound; uses no numerical log calculations.
For a consecutive paid raw window [s,t], select **only links with
both target clocks and entire interval inside it**. Interior sums are
disjoint and each endpoint appears at most twice:
\[
 \sum q_{ij}\le\sum\frac{|N-L|}{\max(N,L)}
 \le \sum H_{ij}\le\frac{10}{3}\sum_{k=s}^t1/x_k .
\]
Crossing incoming/outgoing links are explicitly marked; not billed to
the high tail. If the raw window is distinct and all states >=32^m, AC
native_window and harmonic_tail(m) give
\[
 \boxed{\sum_{\rm links} \frac1{L_{ij}+1}
       \le \frac{10}{3}\mathcal H(m)},\qquad
 \mathcal H(m)=\texttt{harmonic_tail}(m)\longrightarrow0.
\]
The exact AC expression is inherited (geometric decay), \(\mathcal H(0)<80\).
No same-orbit probability inferred. On an infinite nonrepeat, positive
integer distinctness means every sufficiently late raw window is high;
take suprema of finite partial sums. In particular:
* Uniform count of nonzero renewal links with L<=L* in a distinct high
  window is at most \((L_*+1)(10/3)\mathcal H(m)\).
* Each link entirely in that window satisfies
  \(L+1\ge3/(10\mathcal H(m))\). Therefore if a hypothetical nonrepeat has
  infinitely many live events, their renewal denominators **must escape
  to infinity**. All such links nonzero by AD-02; no homogeneous loophole.
* An actual RC finite-head exception has |rho|>=1/2 because R_i>=3.
  Then the stronger rational lower bound \(|N-L|/\max(N,L)\ge1/3\).
  Hence head count <=10 \(\mathcal H(m)\); in the full distinct prefix
  **strictly fewer than 800** head exceptions, improving RC's loose cap.
* If source reduced primitive \(u_i/g\le U_*\) and ternary advance
  \(D\le D_*\) (D* a nonnegative integer), then L<=U*3^D*.
  Only finitely many such bounded-cap renewals are possible on a
  nonrepeat, with the explicit count above.
* In particular if primitive cofactors remain bounded on an infinite
  live sequence, \(D=d_j-d_i\to+\infty\) on consecutive links, and
  the live-event density among raw clocks tends to zero. For any fixed
  A>0, eventually every such link advances d by at least A;
  telescoping and d_i<=i bound event count divided by i by 1/A
  asymptotically, and A is arbitrary. This does not say that every
  nonrepeat must have bounded primitive cofactor or positive renewal density.

These statements exclude bounded-denominator *continuing live renewal*,
not nonrepeat itself. Even on an eventual 1 trajectory distinct windows
are finite and formal zero/steady clocks are not charged.
A nontrivial recurring cycle violates the distinct-window hypothesis;
no cycle exclusion inferred.

### AD-05 — actual retreat forces primitive depletion and recharge (PROVED)

Suppose the actual nonnegative ternary frontier retreats by m>0.
Then signed d_j-d_i is strictly negative; let \(r=d_i-d_j\ge m>0\)
(early cap can make strict inequality). AD-02 ensures B>=3, so
\[
 L=u_i/g,\qquad
 \boxed{\frac{u_j}{u_i}=\frac{1+\rho_{ij}}{2^B3^r}.}
\]
The same denominator formula holds for all nonpositive signed advances
including a stall. Hence at a retreat, quantized renewal cannot be paid by a
new denominator extension or a loss of cumulative 2-adic depth.
An infinite sequence of actual retreats on one hypothetical nonrepeat
requires \(u_i/g\to\infty\) along those links and
\(\sum_{\rm retreats}1/(u_i/g+1)\le (10/3)\mathcal H(0)\).
No fixed primitive capacity can fund indefinitely many retreats.
At every sufficiently late actual retreat, |rho|<1/2 by RC-08 or AD-04;
then
\[
 u_j/u_i<\frac{3/2}{2^B3^r}
       \le1/16.
\]
The non-strict version holds at |rho|=1/2. Higher c_j increases B at
least 3^c_j. This is a compulsory multiplicative primitive cofactor
depletion; primitive charge is not a fixed per-event unit.
For any set of retreat links in a paid distinct window,
\[
 \prod_{\rm retreats}\frac{u_i}{u_j}
 =\frac{2^{\sum B}3^{\sum r}}{\prod_{\rm retreats}(1+\rho)}.
\]
With C=(10/3) sum 1/x on that window, the log gain of any subset in
absolute value is bounded by C, so primitive depletion is at least
\(2^{\sum B}3^{\sum r}e^{-C}\). Over the consecutive chain, the products
of primitive ratios telescope to u_last/u_first>=1/u_first.
Hence the complementary links must furnish total primitive log gain at
least
\[
 \sum_{\rm retreats} B\log2+\sum_{\rm retreats}r\log3-C-\log u_{\rm first}.
\]
The positive variation of complement is no smaller. In particular
infinitely many retreats demand unbounded primitive replenishment on
other links. This proves a nonfree recharge law, not an upper bound on
that replenishment. All products stored exactly as rational numbers,
not approximated logs.

**Exact witness.** RC's negative carry at origin
268932414164392776572772172233326412733, clocks 106→108, has
b_i=198,b_j=211,d_i=104,d_j=103,g=1. Thus
\[
 u_i=24576u_j+1,\quad
 u_i=27945668296266040207506579457,\quad
 u_j=1137112153982179370422631,\quad
 \rho=-1/u_i .
\]
N-L=-1: it saturates the discrete relative-shift lower bound, with
thirteen binary levels advanced and one ternary level consumed.
The actual frontier retrograde 104→103, original-clock price at 103,
RC formal rank-zero pole and actual nonzero cell 2 all remain nested.

### AD-06 — local renewal bottleneck and moving-origin obstruction (PROVED)

Let \(\ell=j-i\), \(x_{\min}=\min_{i+1\le k\le j+1}x_k\).
AD-04 gives \(H_{ij}\le (\ell/3+3)/x_{\min}\), hence
\[
 \boxed{x_{\min}\le(\ell/3+3)(L+1),\quad
 \ell\ge3x_{\min}/(L+1)-9.}
\]
For a stall or signed retreat \(d_j\le d_i\), L=u_i/g and L+1<=2L.
With AD-01 local selected rail z_i, this yields the load-bearing
primitive/descent bottleneck
\[
 \frac{x_{\min}}{x_{i+1}+\sigma_i}
 \le\frac{2(\ell/3+3)}{g 2^{p_i}3^{h_i}} .
\]
Thus a high local binary/ternary depth at a bounded-gap retrograde
renewal needs a correspondingly deep minimum along the actual paid
block, or a longer gap; relative quietness alone is not free.
The inequalities are exact, no probabilistic arrival law. They do not
exclude sparse links with large cofactors and arbitrarily long gaps.

To refute a stronger uniform lower bound on |rho| from just event
shape, fix a paid n-word w and lift the origin by
\(\Delta x=2P_n k\), k positive. The entire exact paid word survives,
since state differences are \(\Delta x H_i/P_i\), multiples of
\(2\cdot3^i\). Valuations capped at i and outgoing interval credit
are unchanged. Choose nonterminal live window (a formal zero may
become live under a moving origin; those are not claimed equivalent).
All local anchors and signed K remain fixed, all selected F values
shift by the same \(\Delta x\), so
\[
 \rho'=\frac{F_j-F_i}{F_i+\Delta x}\longrightarrow0
\]
with exactly the same old-clock retreat and paid word. This is an
explicit **moving-origin** countermodel to an origin-uniform positive
shift gap, not a fixed-origin exceptional orbit. The reduced renewal
denominator correspondingly escapes; quantum bound is not contradicted.
The alias probe authenticates full live/cap interval marks, old/new
signs, and original carry; both native histories retained.

### AD-07 — quantum Riemann–Zappa with full chronology (PROVED)

For every incoming live link ending at source clock j, place q and
sign(rho)*q in two separate channels at the selected new sign.
First live event has no incoming link. Root/terminal/null stay null.
Retain the native RC event tree and source marks, then perform exact
ordered-pair products on before and after clocks, all four sign pairs,
three inherited projections and lag powers 0,1,2.
For old/new product u,v, report equalities I,J, lag h nonzero,
frozen \(u(J-I)/|h|^s\), transport \((v-u)J/|h|^s\),
motion \((vJ-uI)/|h|^s\); store native exclusion, within/cross,
coarse lag, and signed roof debt so raw = within + coarse + debt.
All exact pair identities and l1-product absolute bounds checked.
On a hypothetical nonrepeat, each quantum channel has finite l1 mass
by AD-04; thus every marked ordered-pair sum is absolutely convergent
at s=0,1,2. A both-endpoints high-window tail is bounded by the
square of its AD-04 budget; one crossing chronology link must be
paid separately. No scalar Fourier invariant or physical entanglement
claim. Existing signed Gamma and original-clock-price channels
are preserved, not replaced with this nonnegative quantum or sign.

### Verdict and next dependency cut

AD-01–07 are genuine exact local and conditional tail proof steps.
The load-bearing advances are strict live binary exit (no homogeneous
bypass), factorized quantized renewal denominator escape with a vanishing
high-window bound, and compulsory primitive depletion/recharge at actual
retrograde renewals. The bounded-denominator renewal model is ruled out
on a hypothetical nonrepeat, but growing primitive cofactors and/or
forward ternary extensions are not. The fixed-source small-shift regime
is therefore rigorously narrowed rather than declared impossible.

Next lamp: derive an intrinsic bound on upward primitive replenishment
from the native balanced binary/ternary carrier and Ping-Pong. In
particular positive event density with unbounded primitive capacity,
and sparse high-capacity renewal, remain live obstructions. Need a
source-sensitive constraint on cofactor supply that defeats the moving
origin aliases without supposing recurrence. No full nonlinear
conjugacy, Collatz proof, nontrivial cycle exclusion, RH/OT-08 or physical
ER=EPR.
