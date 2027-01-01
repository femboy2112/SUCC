# PRINCIPIA FACTORIZATIONIS EXISTENTIALIS
## Multiplicative Gamma square roots, hyperbolic gauges and native Hermitian lag fibers

2026-12-28 · OPERATION TALISMAN round 11 · additive research only.
Direct parent [CRESCENTIAE PASCALIANAE #1175](https://github.com/femboy2112/SUCC/pull/1175),
commit 397d7cb41947419b1c2f44277ecd179fb9c8ff4a.
[Claims](CLAIMS.md) · [Validation](VALIDATION.md).

## Author's question and fixed target

Leah: J*0 reality encoding J=j²=A×B for different integer encodings
of reality; also J=j²=A²-B². Seek a native multiplicative-Hermitian
intertwiner and long-lag cancellation rigidity, retaining all carry.

**Steelman:** factor the positive integer Dirichlet encoding using
its own Gamma logarithm. This defines an exact positive divisor
kernel on each integer, including each realized positive chronological
lag. Lift the identical native carried pair mark into that fiber.
The pullback is a Hilbert isometry, with a signed difference-of-squared
norm realization in a hyperbolic gauge. A native Talisman clock phase
on the product lag is a bilinear root-of-unity matrix, not the
product of two additive characters. This gives an exact finite
intertwiner and a source-sensitive norm criterion, not a gratuitous
equality of multiplicative and Hermitian squares.

Fixed target: literal zero-origin U_n, four signed BBP taps, full
good-prime bank, all sufficiently large X, N common starts of order X,
d=floor((2/5)log_16 X), M=16^d, actual CH/MT raw/completed carry.
Use CP mass-weighted pair score (not merely raw Rényi-2); retain
diagonal, short and heavy-return lag exceptions with their paid bounds.
OT-08 remains OPEN unless a selected long-lag limit is proved.
No claim of physical field, RH, Collatz or pi normality.

## FE-01 — Square roots and complementary factors (PROVED LOCAL)

In the coefficientwise finite-cut completion of the free positive
integer multiplicative monoid, delta_a star delta_b=delta_(ab).
Unit is delta_1; additive delta_0 and scalar zero remain distinct.
Let J=sum_(n>=1) delta_n and L=log_star J (LE-01).
For rational or real shape s, define
    G_s=exp_star(sL), G_s star G_t=G_(s+t).
Coefficients d_s(n)=prod_(p^v||n) (s)_v/v! from LE.
All formal operations use locally finite divisor convolution and
augmentation-one series; no divergent analytic summation is needed.
Hence
    j=G_(1/2), j star j=J,
    G_alpha star G_(1-alpha)=J.                  (FE-01a)
At p^k, d_(1/2)(p^k)=binom(2k,k)/4^k. The identity is an actual
Vandermonde on prime valuation splits; at each n the ordered
factor journal records a,b and both exponent vectors. For 0<=alpha<=1,
    w_alpha(a,b|n)=d_alpha(a)d_(1-alpha)(b), ab=n
is nonnegative and sums to 1. On p^v the valuation split has mass
(alpha)_k(1-alpha)_(v-k)/(k!(v-k)!) for 0<=k<=v.
This is the exact discrete beta-binomial form at total shape 1
(the symmetric case is the discrete arcsine law), not a probability
assumption on the selected digits. For n=1, unit fiber (1,1) only.
At alpha=0,1 one rail is the unit and all nontrivial split weight
is in the other rail. Outside this range retain signed algebraic
weights, not probabilities. Neither splitting nor equal coefficients
identifies the two ordered factor marks.

For a multi-cut with positive shapes s_i summing to 1, the ordered
fiber prod a_i=n has weight prod d_(s_i)(a_i). Associativity and
the Gamma addition law give compatibility under merging adjacent
factors. This is a projectively consistent finite decomposition
of the INTEGER reference, not a law for chronological reobservations.

For sigma>1, analytic characters n^(-s) are homomorphisms of the
positive multiplication monoid. Under the continuous Euler log,
sum d_alpha(n)n^(-s)=exp(alpha log zeta(s)).
For nonnegative alpha, normalize by zeta(sigma)^alpha:
nu_(alpha,sigma)(n)=d_alpha(n)n^(-sigma)/zeta(sigma)^alpha,
a probability. The product of independent integer variables with
the alpha and 1-alpha laws has nu_(1,sigma), by FE-01a. Given n,
the conditional ordered factors have exactly w_alpha above.
This is a declared Gibbs reference on integers; not a sampling
assumption for actual BBP observations. At sigma=1 the full Euler
normalization diverges (LE-04 returning-sector limit stays separate).

## FE-02 — The difference of squares and its entire gauge family (PROVED)

In the commutative Dirichlet algebra, J is a unit. For ANY unit U set
    A=(U+J star U^(-1))/2,
    B=(U-J star U^(-1))/2.
Then (A+B) star (A-B)=J and A star A-B star B=J.
Conversely any A,B satisfying that equation have A+B and A-B units,
and this parameterization with U=A+B recovers them.

In the augmentation-one branch choose U=j star exp_star H:
    A=j star cosh_star H, B=j star sinh_star H.
For H=tL, alpha=1/2+t, beta=1/2-t,
    A=(G_alpha+G_beta)/2, B=(G_alpha-G_beta)/2.
Thus exactly
    A²=(G_(2alpha)+2J+G_(2beta))/4,
    B²=(G_(2alpha)-2J+G_(2beta))/4.               (FE-02a)
Here squares are Dirichlet convolutions, not pointwise squared
coefficients, not absolute values. A arbitrary unit gauge can be
signed; the following positive-leg statement is for t in [-1/2,1/2].
d_s(n) increases with nonnegative s (factorwise), so B(a) has a
common sign for all a, and A(a)>=|B(a)|. For EACH ordered factor pair,
    A(a) A(b)-B(a) B(b)
       = [w_alpha(a,b|n)+w_alpha(b,a|n)]/2 >=0. (FE-02b)
Both legs are nonnegative before subtraction, including endpoints.
Their difference is the symmetric divisor probability. Retain the
two oriented forward/reverse probability rails separately as well.
Summing gives a genuine difference of positive budgets with net 1.

### A paid hyperbolic gauge debt

For strictly positive alpha,beta, let q=floor(log_2 N),
R=(max(alpha,beta)/min(alpha,beta))^q,
rho=(R-1)/(R+1). For every 1<=a<=N,
    |B(a)|/A(a)<=rho.
Indeed for alpha>=beta each factor (alpha+i)/(beta+i) is between
1 and alpha/beta, and there are Omega(a)<=q valuation factors;
the ratio bound follows, or invert if alpha<beta.
Thus pointwise B(a)B(b)<=rho² A(a)A(b), and for ab=n<=N,
    0<=sum B(a)B(b) <= rho²/(1-rho²).           (FE-02c)
For t_N=o(1/log N), log R=O(|t_N|log N)->0, so this is o(1),
uniform over every positive lag. E.g. a rational t_N=1/[4(1+q)^2]
gives O(1/log² N). On CP's bounded child-pair score, the sum
of absolute base pair masses on positive lags is <=1; consequently
the negative gauge leg changes the *average* signed lag score by at
most (m-1)rho²/(1-rho²), uniformly per level, not an unbounded
unpaid carry. The signed negative leg is still logged. This pays
near-symmetric gauge perturbation, NOT the selected signed sum.
Fixed nonzero t need not have small gauge debt.

## FE-03 — The actual multiplicative-Hermitian intertwiner (PROVED)

Let a discrete base measure mu(n)>=0 on a positive integer cut
(or the Gibbs reference FE-01) and put joint measure
    pi(a,b)=mu(ab) w_alpha(a,b|ab).
The product map m(a,b)=ab pushes pi to mu. Define pullback
S_alpha f(a,b)=f(ab) in the weighted L² spaces; then
    S_alpha* S_alpha=I,
    S_alpha* g(n)=sum_(ab=n) w_alpha(a,b|n) g(a,b).
Proof by finite sums (or monotone convergence for nonnegative
infinite norms), not independence or equality of bases.
For any bounded multiplier f, S_alpha M_f = M_(f composed m) S_alpha.
For multiplicative characters chi, chi(ab)=chi(a)chi(b);
for arbitrary arithmetic f their full pullback remains valid but
does NOT split into two independent marginals. The map is an
isometry onto the subspace of fiber-constant functions; most
factor-fiber observables are orthogonal to that subspace. This
is a genuine categorical/Hilbert intertwiner under multiplication.

Under the same mu, define S_+f=f(ab) into weights mu(ab)A(a)A(b),
and S_-f into weights mu(ab)B(a)B(b). Equation FE-02b implies
    ||S_+ f||²-||S_- f||²=||f||²,
    S_+* S_+ - S_-* S_- = I.                     (FE-03a)
These may be semidefinite weighted spaces; quotient zero weights.
On finite cuts the operator equation is everywhere defined; on an infinite
measure restrict the two squared norms and quadratic-form identity to
the common finite-norm domain, not infinity minus infinity.
Both leg norms and original fiber marks retained. The same proof
applies if the base mark also carries n, parent address, child
phase, or arbitrary chronological/source data and the factorization
splits its positive lag h only. It preserves the full Hermitian
pair functional by linearity, not just norm of a scalar f.
The unit/zero distinction matters: h=0 self pairs are paid
separately; negative lags are the conjugate orientation of
positive lags, not negative inputs to the positive monoid.

### Analytic polarization is not the algebraic difference of squares

At sigma>1 the analytic value of G_s is exp(s log zeta(z)).
Write log zeta(z)=ell+i theta on its Euler branch. Then
    A(z)²-B(z)²=zeta(z),
    |A(z)|²-|B(z)|²=Re(G_alpha(z) conjugate(G_beta(z)))
                   =|zeta(z)| cos((alpha-beta)theta).   (FE-03b)
This is the Hermitian cross term, not zeta itself. A declared
phase transport recovers |zeta| from the complex cross product
by multiplying by exp(-i(alpha-beta)theta). General hyperbolic
shapes can make the undressed real form negative, even though
the algebraic product is nonzero. The derivative of theta at the positive real axis in the imaginary
direction is nonzero by the absolutely
convergent Euler log, so suitable real t produce any relative
phase. No identification with physical indefinite metric or
nontrivial zeros. The exact norm statement FE-03a is on the
factorized measure, not an arbitrary analytic Hermitian value.

## FE-04 — Native paired lag lift, all carry preserved (PROVED LOCAL)

Use CP-04 actual occurrence marks on one fixed raw prefix chart
or separately MT's completed overlap chart. At depth j parent W,
child E, count a_w. For h>0 form the exact nonnegative child-phase
coefficient array
    c_j(h,e)=(2/N) sum_(n,n+h in I:
          W(n)=W(n+h), E(n+h)-E(n)=e mod m) 1/a_(W(n)).
Save all raw counts by (h,parent size,child difference) and
ordered occurrences. This orientation fixes the sign of the
phase. With omega primitive m=16,
    L_j(h)=sum_(ell=1..m-1) sum_e c_j(h,e) omega^(ell e)
          =m c_j(h,0)-sum_e c_j(h,e).
The sum is real, by paired roots. Diagonal D_j and CP-05
short/high-return exception ledger remain distinct.

Let G be the low-return long-lag set after paying CP-05. On each
actual pair h in G attach EXACTLY the divisor fiber ab=h with
weight w_alpha(a,b|h); carry both factors and the SAME native
source marks, not an independent pair of draws. Then
    T_j=sum_(h in G)L_j(h)
       =sum_(a,b:ab in G) w_alpha(a,b|ab) L_j(ab).       (FE-04a)
This is a lawful multiplicative-Hermitian intertwiner on the
native marked lag census: the child root functional is pulled
back along multiplication, while the factor weights sum to one.
Also T_j= T_j^+ - T_j^- using FE-02b and both orientations.
All moments and signed scores are invariant under the normalized
factor lift (and symmetric gauge difference); factor split alone
cannot force cancellation, because every transported functional
constant on a fiber has the original expectation. Its utility
is that it exposes a bilinear coordinate system on actual lags.

Actual native scaled states D=LQ and paid h obey
    Z_(n+h)-Z_n=(16^h-1)Z_n+D sum_(i=1..h)16^(h-i)sum_a tap_(n+i,a),
with candidate residual and entry G_-1 retained. Mixed lift
(J,C,B) from CP-06 preserves winding, complement and primary.
Native port labels b_p(n) are nonzero, and their ratio is
    b_p(n+h)/b_p(n) = 16^h mod p.
For r_p=ord_p(16), the map cyclic ratio -> exponent h mod r_p
is the group isomorphism of the cyclic subgroup generated by 16
with Z/r_p. Compose with a primitive r_p-th root xi to get a
declared character xi^h. On the lag factor fiber h=ab,
    xi^h=xi^(ab).                                 (FE-04b)
This is BILINEAR in the factor residues. It is not xi^a xi^b.
All residues, including nonunits, are admitted; product residue
zero corresponds to a returning port, not deletion of the lag.
Actual prime ratio is authenticated on the native overlap before
dephasing. The underlying full integer h, a,b, endpoint states,
signed forces, raw vs completed threshold and origin impulse remain
in the ledger. No assertion that the child phase equals the port phase.

## FE-05 — Native bilinear root transport and an exact rank restriction (PROVED)

Fix a native port order r, primitive xi_r, and factor shape alpha.
For each cell u,v in Z/r define the child-difference coefficients
    C_j(u,v;e)=sum_(ab in G, a=u mod r,b=v mod r)
                        w_alpha(a,b|ab)c_j(ab,e).
Keep both oriented and both hyperbolic leg coefficient arrays.
Define signed root trace lambda_uv=m C_j(u,v;0)-sum_e C_j(u,v;e).
The dephased matrix is D_uv=lambda_uv xi_r^(-uv), where -uv is
the actual inverse phase from the native port ratio and child
difference is an independently retained coordinate.
Then with K_uv=xi_r^(uv),
    T_j=sum_(u,v) K_uv D_uv.                      (FE-05a)
One can instead keep the separate child modes
D^(ell)_uv=xi_r^(-uv) sum_e C_j(u,v;e) omega^(ell e)
and sum ell. Code uses the exact root-summed coefficient to
avoid spurious numerical complex cancellation. Cell dephasing
and restoration exponents add to zero exactly, including
nonunits. No phase is inferred from co-occurrence alone.

The finite Fourier matrix K satisfies K K*=r I on the entire
residue ring, not just units; rows have inner product a
geometric sum, so ||K||op=sqrt(r). At frequency k, rows
coalesce iff r divides k(u-v), Gram blocks of size gcd(k,r);
||K_k||op=sqrt(r gcd(k,r)). We use primitive frequency 1.
For any D, trace/SVD duality bounds |sum K_uv D_uv| by
sqrt(r)||D||_* (transpose/conjugation do not change singular
values). For rank k, ||D||_*<=sqrt(k)||D||_F by Cauchy-Schwarz.

Crucially there is an actual arithmetic rank cap. Every lifted
factor pair has ab<=N-1, so at least one of a,b is <=H=floor sqrt(N-1).
All occupied cells lie in the union of at most H residue rows and
at most H residue columns. Split D into the rows in that set
and the remaining cells in the column set. Ranks <=H and <=H;
dephasing preserves this support. If R,C active rows and columns,
    k<=k0=min(r,R,C,2H).
No probabilistic independence or fitted separability needed.
As |D_uv|=|lambda_uv|, the exact rational bound is
    |T_j|² <= r k0 sum_(u,v) lambda_uv².          (FE-05b)
This works separately for the oriented and symmetric lifted
matrix (the plus-minus difference). Take the minimum of their
bounds, or among declared native ports and factor gauges;
score T_j is unchanged. The emitted finite certificate checks
the inequality using rational squares only. This is stronger
than the arbitrary full-rank r bound when the hyperbola cap is
active, not a guarantee of small Frobenius norm.

Consequently a sufficient source-specific rigidity condition is
    (1/d) sum_j min_(p,alpha,oriented/symmetric)
                 r_p k0(j,p,alpha) sum lambda_(j,p,alpha;uv)^2 ->0.
By Cauchy-Schwarz and FE-05b the average |T_j| then vanishes.
CP-05 paid diagonal/exception terms and CP-03 equivalence
would discharge OT-08. More sharply the original signed
average T_j ->0 is itself equivalent after paying those terms.
The Frobenius/rank criterion is sufficient, not necessary.
No asymptotic control on these actual source-conditioned cells
has been proved. A useful target is cancellation BEFORE
aggregation in a cell, not just a rank bound or number of factors.

## FE-06 — What can and cannot cancel; hostile calibration (PROVED)

For a completely separable complex dephased rectangle
D_uv=x_u y_v, the Fourier estimate is
    |sum xi^(uv) x_u y_v|<=sqrt(r)||x||_2||y||_2.
For a tracked residual R_uv, add sum |R_uv| as an explicit error.
If uniform real x=y=1/r, the contraction is exactly 1/r
(at frequency k it is gcd(k,r)/r), by summing full clock cycles.
Nonuniform/selected occupation cannot be substituted by this
complete rectangular product. A phase-aligned D_uv=xi^(-uv)/r²
has uniform magnitude marginals but contraction exactly 1.

A still sharper countercontrol uses only u=1 and v=1..r-1,
so every supported clock is nonreturning and matrix rank is 1.
An untwisted constant row 1/(r-1) has contraction -1/(r-1).
The aligned row xi^(-v)/(r-1) has contraction 1, exact.
Thus nonreturn, small rank, and balanced magnitude within
that row do NOT suffice; phase coherence with the child
observable is the missing source restriction. This is an
abstract Fourier comparator, not a substituted BBP tape.
Its squared Frobenius norm is 1/(r-1), and FE-05b pays correctly.

The native historical wrong-entry lock and activated seam
carry the same forward forces and same Talisman port ratio.
Their pair-root scores are computed on their own actual full
histories, not reused from the literal one. The origin G_-1
impulse distinguishes them; a factorization of lag alone
cannot authenticate the source. No assertion that these
specific finite controls necessarily have bad asymptotics.
Conversely a cancelled factor gauge coefficient does not
delete the raw pair, carry, boundary or the opposite phase.

## FE-07 — Verdict and next lamp

Exact native achievements: integer constitutive square root
and arbitrary unit hyperbolic gauges, positive conditional
divisor factors, explicit Hermitian isometric pullback and
difference-of-squared norm, uniform near-symmetric gauge cost,
native paired long-lag transport with genuine relative phase
from the Talisman port ratio, and the hyperbola-derived
rank/Frobenius bound on the dephased source-conditioned cells.
All CP mass weighting and exception accounting preserved.
The isometry is faithful to the same base mark; it cannot
manufacture cancellation from an algebraic factorization.

**OPEN:** selected source-sensitive decay of the actual
bilinear lag cells or their equivalent signed contraction.
The box/rank estimates are a concrete sufficient discriminator
rather than a solution of OT-08. Next attack: prove that the
authentic zero-origin, carried Gamma kernel cannot sustain
phase alignment in enough divisor-residue cells on the
low-return long-lag set. Distinguish actual cell occupation from
complete product rectangles; use the literal/wrong-entry and
seam controls. No main merge, physical interpretation,
RH, Collatz or pi normality proof.
