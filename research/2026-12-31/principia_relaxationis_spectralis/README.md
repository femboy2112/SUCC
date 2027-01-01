# PRINCIPIA RELAXATIONIS SPECTRALIS
## Compulsory relaxation, vacuum-subtracted Gamma, and the excitation budget
2026-12-31 · additive child of #1210, commit 5893431fd228323e4c68fe383da916928e975858.

**Thesis.** The fixed point 1 is already steady. Its length-matched
normalized origin coefficient decays, not the integer itself. Against
this exact reference every actual branch obeys a driven relaxation
equation. Continuing to evade the fixed point is not free: nontrivial
vacuum runs have a finite exact arithmetic lifetime, and surviving
trajectories have compulsory centered recharge. A sufficient upper bound
on excitation would compel merger. The missing upper bound is exposed,
not assumed. This is arithmetic EHHS research, not a physical ER=EPR
or a Collatz proof.

### RS-01 — The authentic source and reference

Use the positive odd integers and the actual accelerated map
\[
 a_i=\nu_2(3x_i+1),\quad x_{i+1}=(3x_i+1)/2^{a_i}.
\]
One clock is one odd-to-odd arrow. Mark each event by the N-encoded J*0
rail (natural addresses from the inherited PP implementation); labels
stay chronological even when values or projected residues coincide.
Read the parent source through `lag_one`, not a fabricated word.
The complete absolute Gamma frame at clock n is
\[
 P_n=2^{A_n},\ H_n=3^n,\ A_n=\sum_{i<n}a_i,\qquad
 P_nx_n=H_nx_0+C_n.
\]
Here C_0=0 and C_{i+1}=3C_i+P_i. The absolute half-correction
B_n=(H_n+C_n-P_n)/2 gives the exact centered equation
\[
 P_n(x_n-1)=H_n(x_0-1)+2B_n.
\]
This is the inherited signed raw Gamma frame, including all carry, not
the separate BBP pole source. On the fixed source x=1, all a=2,
P=4^n, H=3^n, C=4^n-3^n, B=0. Put q=3/4:
\[
 H_n/P_n=q^n,\quad C_n/P_n=1-q^n.
\]
The normalized origin memory dies exponentially; the raw inhomogeneity
increases and the actual state stays exactly 1. Removing C or cutting
the chronological tape at a merger would break the source identity.

### RS-02 — Native vacuum Duhamel equation

Define the nonnegative even integer gap e_i=x_i-1. Subtract the
fixed-point arrow, without removing its source:
\[
 2^{a_i} e_{i+1}=3e_i+4-2^{a_i}.
\]
The length-matched drive is determined by the actual arrow:
\[
 f_i=e_{i+1}-q e_i=(1-2^{a_i-2})x_{i+1},\qquad
 e_{i+1}=q e_i+f_i.
\]
For a=1 the drive is positive (half of an odd integer), a=2 gives
zero, a>=3 negative. It is not an arbitrarily chosen noise process.
The exact solution retaining every sign and clock is
\[
 e_n=q^n e_0+\sum_{i=0}^{n-1}q^{n-1-i}f_i.
\]
The two representations agree exactly:
\[
 \sum_{i<n}q^{n-1-i}f_i=(H_n/P_n-q^n)e_0+2B_n/P_n.
\]
Thus the relative memory and forcing together, not the memory alone,
give the state. Rebase at any intermediate clock m by passing e_m and
the marked suffix of drives; the affine maps compose as
(q^k,c')∘(q^m,c)=(q^{m+k},q^k c+c'). This is a functor from actual
finite chronology (path composition) to affine endomorphisms of Q.
The universal property here is ordinary free-path extension:
the arrow assignments determine a unique composition-preserving map;
it neither makes arbitrary rational paths native nor discards their
source marks. The parent inverse affine fibre still retains origin
information and index wallet. No bounded future decoder is inferred.

### RS-03 — Exact vacuum-run lifetime and escape branch

For e>0 write e=2^b u, u odd, b>=1. Since 3x+1=4+3e,
a=2 iff b>=3. On a=2, e'=3e/4 and the dyadic depth falls by 2,
ternary depth rises by 1. Induction gives the **maximal** length of
an uninterrupted vacuum run before a non-vacuum letter:
\[
 t=\lfloor(b-1)/2\rfloor,\qquad
 e_{\rm exit}=3^t2^{b-2t}u.
\]
If b is odd, the next a=1 and the following gap is 3^{t+1}u+1.
If b is even, let v=v2(3^{t+1}u+1); the next a=2+v and
the following gap is (3^{t+1}u+1)/2^v-1. This follows by inserting
the respective remaining factor 2 or 4 into 4+3e. In particular
the next letter is not 2, and the exit can merge only on the
second type. At e=0 no finite valuation b is assigned: it is
the exact steady point with no exit. The run is a transfer of
two units of dyadic depth into one ternary depth per clock; this
is a native 2/3 clock, not a stochastic switching rule.

For any fixed seed x>1, indefinite zero forcing is impossible.
Conversely for each finite n and aperture 2^d 3^c (d,c>=1),
\[
 x_0=1+2^{2n+d+1}3^c
\]
has n vacuum letters, positive gap throughout, and every gap
through n is zero modulo that aperture. Its vacuum-anchored and
pair RZ reports are identical to the steady history on this
window. It retains a nonzero terminal integer and zero centered
recharge on this interval. Hence a uniform finite observation
length or finite aperture cannot certify merger from silence.
No contradiction with the fixed-origin finite lifetime: these
aliases change the starting integer as the requested window grows.

### RS-04 — Bipolar Ping-Pong recharge, not a postulated energy

For comparison to the fixed reference use c=min(a,2) and
\[
 K=(4-2^c)-(2^a-2^c)x',\qquad 2^c e'=3e+K.
\]
On a live edge e,e'>0, set b=v2(e), d=v3(e), and primed
depths for e'. Strip both primes: e=2^b3^d u, e'=2^{b'}3^{d'}u'.
Define the signed multiplicative correction and its clocks:
\[
 \rho=\frac{2^a e'}{3e}
 =1+\frac{4-2^a}{3e}=2^r3^{-s}u'/u,\qquad
 r=a+b'-b,\quad s=d+1-d'.
\]
The PP common-minimum correction uses c instead of a, so
\[
 r=r_{PP}+(a-2)_+,\qquad r_{PP}=c+b'-b.
\]
Keep the skew separately. The charge is a combinatorial dyadic
valuation, not a physical energy or number of newly read oracle
bits. The signed ternary loss s need not be nonnegative.
For a=2 there is no recharge and s=0. For a=1, b=1, r=b'>=1;
for a>=3, b=2, r=b'+a-2>=2. Odd a gives d'=0 because
3x+1=2^a x' implies x'≡2^{-a} mod 3. Thus every positive
non-vacuum live edge replenishes the centered dyadic clock;
r_PP>=0 as well. The primitive cofactor is retained and can
be essential; neither prime by itself is a substitute.

For every N-clock all-live interval, exact telescope:
\[
 R_N=\sum r_i=A_N+b_N-b_0\ge N+1-b_0,
 \qquad S_N=\sum s_i=N+d_0-d_N.
\]
The product of all rho terms is P_N e_N/(H_N e_0).
These are compulsory recharge inequalities, with a precise
source boundary. If a fixed source has a valid global budget
R_N<=B on all-live prefixes, merger occurs by B+b_0 clocks
(integer budget; floor for real budget). More generally if
liminf R_N/N<1 on a hypothetical never-merging history,
that history is impossible. Sublinear recharge would suffice.
No such upper bound is established here. A terminal merging
edge has rho=0 and is recorded separately, with its signed K,
rather than assigning a valuation or primitive cofactor to zero.
After merger the fixed-point source still advances. Actual
lag-one PP is a different reference; preserve its raw edges,
not merely the fixed-1 comparison.

### RS-05 — Actual PP transverse relaxation and spectral transfer

Let delta_i=e_i-e_{i+1}=x_i-x_{i+1}, and g_i=f_i-f_{i+1}.
Then delta_{i+1}=q delta_i+g_i. In the actual lag-one PP common
minimum c=min(a_i,a_{i+1}), parent K_i satisfies
2^c delta_{i+1}=3 delta_i+K_i, yielding precisely
\[
 g_i=(3/2^c-q)\delta_i+K_i/2^c.
\]
This tests native g against the independently represented PP
signed edge, including surplus valuations; the data do not
substitute the vacuum comparison for the lag-one comparison.

For any finite real recurrence v_{i+1}=q v_i+h_i, all boundary
values present, expand squares and telescope:
\[
 \sum_{i<N}h_i^2=(1-q)^2\sum_{i<N}v_i^2
 +q\sum_{i<N}(v_{i+1}-v_i)^2+(1-q)(v_N^2-v_0^2).
\]
Reverse triangle plus telescope also gives
\[
 \sum_{i<N}|h_i|\ge(1-q)\sum_{i<N}|v_i|+|v_N|-|v_0|.
\]
No positivity of the finite endpoint term is assumed.
For state and lag-one signals independently, exact polynomial
coefficients (N terms plus boundary):
\[
 V_N(z)=\sum_{i<N}v_i z^i,\quad H_N(z)=\sum_{i<N}h_i z^i,
 \quad (1-qz)V_N(z)=v_0-v_Nz^N+zH_N(z)=W_N(z).
\]
The H_N polynomial here is a drive, not the absolute Gamma H_n.
On the unit circle,
\[
 |W_N|^2=(1+q^2-q(z+z^{-1}))|V_N|^2,
 \quad \frac{16}{49}|W_N|^2\le |V_N|^2\le16|W_N|^2.
\]
It is the boundary-adjusted W that is filtered; the bare drive
is different. Exact Laurent autocorrelations are checked rather
than floating spectral bins. This is a causal stable pole (in
the transfer variable z at 4/3), not a hypothesis about zeta
zeros, spacetime or quantum thermality. General lag m:
v_i=e_{i+m}-e_i and h_i=f_{i+m}-f_i obey the same identity on
their full finite domain. Multiply by m^{-s} for any integer s
and sum all lags: quadratic drive, state, gradient and
boundary ledgers satisfy the identical weighted equality.
All signed values and weights are replayable. This weighted
lag energy is not the RZ collision Dirichlet current.

### RS-06 — Riemann–Zappa on the fixed chronological aperture

For every marked pair i≠j within the same window and aperture
Q=2^d3^c, subtracting the vacuum preserves current collision
classes, but gives an exact next-arrow kernel:
\[
 \Delta_{ij}=e_i-e_j,\quad F_{ij}=f_i-f_j,\quad
 4\Delta'_{ij}=3\Delta_{ij}+4F_{ij}.
\]
The next reports coincide iff Q divides Delta', equivalently
4Q divides 3Delta+4F. Count checked ordered pairs, distinguishing
mergers (0→1), splits (1→0) and neutral events, then retain
signed lags, all events, exclusions |i-j|=1, and remaining
currents using parent report_motion/time_dirichlet. Do not mix
the |i-j|=1 temporal lag with modular pair equality. One can
attach the vacuum as an exact zero reference and compare its
single anchor instead of just within-cohort degeneracy. This
does not evade the aperture alias in RS-03. The original marked
EHHS geometry still uses its full signed purity and cut data;
this is the native equation feeding that data, not an independent
metric or a modification of the previously constructed quantum
state. No joint physical source map or fresh EPR factors derived.

### RS-07 — Sharp compulsory relaxation criteria

Summing the driven equation:
\[
 \sum_{i<N}f_i=\tfrac14\sum_{i<N}e_i+e_N-e_0.
\]
For any actual orbit that never repeats, determinism plus
discreteness imply x_i tends to infinity: a bounded set contains
only finitely many distinct integers and is visited finitely
often. Its Cesaro mean gap diverges, as does the signed mean
drive, since e_N>=0. Conversely every eventual periodic orbit
has bounded gaps, drives, and transverse drives. Thus **finite
liminf signed mean drive is equivalent to eventual periodicity**,
not yet to convergence to 1. For the transverse lane,
|delta_i|>=e_i/4: a=1 gives |delta|=(x+1)/2, every other
letter gives delta_i>=e_i/4. The inequalities in RS-05 then
imply divergence to +infinity of mean |g|, mean g^2, and mean
f^2 on any nonperiodic orbit. Finite liminf of any one is
likewise equivalent to eventual periodicity. If sum |f_i| or
sum f_i^2 is finite, f_i eventually vanishes by its nonzero
half-integer minimum; RS-03 forces merger. No conjectural
statistical independence is used.

**Certified finite basin threshold.** Let every positive odd
integer <=H be independently certified to reach 1. Put
G=H+1 for odd H and H for even H, the minimum possible gap
outside that basin. For any never-merging trajectory every
e_i>=G. Telescope/energy estimates therefore force:
\[
 \liminf\bar f_N\ge G/4,\quad
 \liminf\overline{f^2}_N\ge G^2/16,\quad
 \liminf\overline{|g|}_N\ge G/16,\quad
 \liminf\overline{g^2}_N\ge G^2/256.
\]
Initial finite boundary debt divided by N vanishes; terminal
bounds may be dropped only in the lower-bound direction.
Strict violation of any floor is sufficient for merger;
once merger occurs all four averages tend to zero. These are
necessary floors for every possible counterexample, including
nontrivial cycles. Infinite nonperiodic orbits in fact diverge
in all four means as above. Finite basin H=4095 is certified by
2048 exact arrow traces, max 87 odd steps, cap 256. Its four
floors are 1024, 1048576, 256, 65536. The bound is an explicit
audited finite choice, not a claimed largest basin.

Finite certificate, no limit needed:
\[
 4(\sum_{i<N}f_i+e_0-e_N)<NG
 \quad\Longrightarrow\quad \min_{i<N}e_i<G
 \quad\Longrightarrow\quad \text{eventual merger}.
\]
The exact mean is an observable of the full paid signed tape
with endpoints, not a fresh source. Dropping -e_N gives a
weaker sufficient condition requiring only initial gap and sum.
A certificate failure is not a nonconvergence certificate.
E.g. seed 703 is already in the basin but fails at lengths
12 and 32 due to large excursions. Holdout 12345/32 has mean
29617/16 with first basin state at clock 5; 99991/128 has mean
258789/64 with first basin state at clock 4. Recheck each
actual arrow and the entire terminating basin table on use.
These are exact, finite sufficient tests, not predictive
bounds without purchasing observations or computing the tape.

### RS-08 — Compulsory positive kicks

The authentic multiplicative ledger gives
\[
 \prod_{i<N}(3+1/x_i)=2^{A_N}x_N/x_0.
\]
If k_N counts letters a=1 (positive drives), then A_N>=2N-k_N.
Taking logs and using x_N>=1 gives
\[
 k_N\ge 2N-\sum_{i<N}\log_2(3+1/x_i)-\log_2 x_0.
\]
For a never-repeating orbit x_i→infinity, its lower limiting
positive-kick fraction is at least 2-log_2(3). For any
nonmerging orbit outside the certified basin it is at least
2-log_2(3+1/(G+1)). This is a necessary kick density,
independently of the recharge telescope; not a uniform upper
bound or a probabilistic valuation law. The code verifies
the exact rational product and integer count, not rounded logs.

### RS-09 — Research verdict and next load-bearing probe

The proved geometry has stable reference memory and exact native
branch-driven disturbance. For a fixed nontrivial integer
zero drive cannot persist indefinitely. For never-merging
orbits, positive dyadic replenishment is compulsory at least
linearly in cumulative live clocks; mean spectral/transverse
excitation also has explicit lower floors. The opposite
inequality is the open problem: derive from one fixed origin
J*0, signed Gamma, full PP plus RZ chronology (without replacing
the origin or buying independent positive information) a
uniform upper bound below one of the floors, or sublinear
centered recharge. For a mere bound on mean excitation, a
separate nontrivial-cycle exclusion is necessary. Next:
derive a signed telescope/coercive Lyapunov functional on the
complete marked bipolar source that cannot be replenished
at this rate. Explicitly distinguish inherited arithmetic
depth from purchased observation digits; the parent finite
wallet does not impose a budget on the actual centered r.
Probe against long silent aliases, authentic delayed PP pulses,
3/27/703 and hard longer trajectories, comparing raw and
normalized signs and initial/terminal debt. A source-independent
decay-envelope counterexample is not a fixed-origin proof.
No RZ-R/RO-R/OT-08, pi normality, Collatz, gravity or physical
ER=EPR closure is promoted.

See [claims](CLAIMS.md), [provenance](PROVENANCE.md),
[validation](VALIDATION.md), and [compact receipt](RECEIPT.json).
The --full replay reconstructs every source tape, event, frame,
signed coefficient, primitive cofactor, pair mark, lag and
terminating basin trace; the compact receipt does not replace
this reconstruction.
