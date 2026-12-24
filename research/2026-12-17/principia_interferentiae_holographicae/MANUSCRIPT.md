# PRINCIPIA INTERFERENTIAE HOLOGRAPHICAE
## Phase-selective arithmetic scattering, exact holographic charge resolution and selected bright-current decay

2026-12-17. Additive child of [AR #950](../principia_rank_adelici/MANUSCRIPT.md)
at 5a91c8e6d0b138489f58c1fa89d724ce808029c6.
Depends on VA #949, PL #948, PA #947, AQ and AS.
No imported or core material modified. **Full literal selected signed
action/normality remains OPEN.**

**Steelman.** Carrier-first causal information transport should admit a
phase-selective channel with a complementary informational record.
The same causal history produces both the phase and the label on which
it is observed. We construct an exact bridge instrument by coherently
summing actual two-clock Weyl characters, retaining their original
anchors and winding. We prove a uniform, SELECTED bound on bright
transmission at arithmetic resolution finer than B^-2, and exact
Pascal localization of its centered reference field. This is a new
selected interference-current estimate, not the full signed action
required by PL-07. A source-passport mutant passes the bright bound
while failing the original macroscopic action criterion. Therefore a
claim that filtering alone proves normality is refuted.

## HI-01 — Native causal-information path vertices (PROVED LOCAL)

Use VA-01: H_n=lcm(3,1,3,...,2n-1), b=16, d_n=H_n/H_(n-1),
D_n=16^n H_n, C_n=floor(H_n U_n)/H_n, a_n=U_n-C_n,
X_n=H_n C_n, c_n=H_n(C_n-16 C_(n-1)), lambda_n=H_n/g_n.
The exact reversible sewing is

    V_n |x,j,l> = |[16 d_n x+c_n+lambda_n j+H_n l]_(D_n)>,

for x mod D_(n-1), 0<=j<d_n, 0<=l<16. The canonical source
path is the j=l=0 mark of the zero root. The full P/Q null,
anchor and winding are retained, as in VA. The integer-lift register
is not a random replacement for the selected chronological winding.

Normalize Fourier kets |chi_u^(D)> = D^-1/2 sum_x e(ux/D)|x>,
where e(t)=exp(2 pi i t). Summing x over the actual old conductor gives

    <chi_v^(D_n)|V_n|chi_u^(D_(n-1)),j,l>
      = 1_(v=u mod D_(n-1)) (16d_n)^(-1/2)
           e(-v(c_n+lambda_n j+H_n l)/D_n).                 (HI-V)

The delta is the exact inherited-charge law. The complex logarithm
of a nonzero vertex can be written, modulo 2 pi i,

    dI_n = (1/2)log(16d_n)
           + 2 pi i v(c_n+lambda_n j+H_n l)/D_n.

This is a logarithmic path-amplitude differential, not Shannon
entropy of a unique path, a physical Lagrangian or a metric.
Inserting Fourier resolutions at each V_n and each actual measured
operator yields the finite path integral as a sum of products of
HI-V and the measurement matrix elements. The source passport
fixes j=l=0; summing over other labels instead changes the input.

For the marked folded phase z_n={C_(n+1)/16}, a measurement
e(h s z_n) on the full state at n+1 multiplies its address X_(n+1)
by e(hs X_(n+1)/(16 H_(n+1))). Its character jump is
hs 16^n mod D_(n+1), not an independent spectral variable.
The two-clock insertion with opposite orientation at m+1
therefore yields exactly

    W_(n,m,s,t)=e(s z_n-t z_m)=e(theta).

For alternate common-null labels y of AR-01, use the exact
marked affine offset c_n(y)=c_n+H_n e_n, where e_n is the
common force edit at that clock. The AR j_p/p tape is not
assumed to be the restricted VA digit j/g_n; its unwrapped
carry is retained by this offset. The same vertex derivation
and identical insertion give W(y)=e(theta(y)), where

    theta(y)=s z_n-t z_m+(s16^(n-B)-t16^(m-B))y/M mod1.

Here y=0 is literal; every y retains actual null and anchors,
but nonzero y alters the force passport. All theta(y) are rational on
the actual terminal lifted conductor D_(2B), since 16 H_(n+1)
and M divide D_(2B). Every rational center f of denominator
<=B also belongs to this conductor. Fix that conductor, and
write theta(y)-f=A(y)/D_(2B) modulo one.
AQ's exact Weyl phase e(h A/D_(2B)) is the loop with address
A and integer probe charge h. No additional dynamics or
unrelated random phase appears.

## HI-02 — Phase-selective Weyl bridge (PROVED LOCAL)

Choose K=16^q with 0<=q<=2B (or any K<=D_(2B) for the
finite identity). K is an aperture of the genuine lifted charge
register. Choice of a coherent aperture is a declared observational
instrument, NOT a derived physical horizon or a change to source.
Introduce a charge register |Omega_K>=K^-1/2 sum_(h=0)^(K-1)|h>.
On the AR common-null label Hilbert space, W_f multiplies by
e(theta(y)-f). Controlled repeated Weyl loops implement the unitary

    U_f=sum_h |h><h| tensor W_f^h.

Take the Fourier output register |chi_r^(K)>. The exact Kraus
amplitudes (bridge channels) are

    B_r = <chi_r|U_f|Omega_K>
        = K^-1 sum_(h=0)^(K-1) e(-rh/K) W_f^h.              (HI-B)

Thus at a selected mark y the probability weight is exactly
Phi_K(theta(y)-f-r/K), where

    Phi_K(x)=|K^-1 sum_(h=0)^(K-1)e(hx)|²
            <= min(1,(4 K² ||x||²)^(-1)),

with Phi_K(0)=1 and ||x|| circular distance to Z.
In particular the zero-charge bright bridge transmits with unit
weight exactly when the repeated characters are phase-aligned
(theta=f for K>=2). It is not a postulate about all histories.

Orthogonality of the K-point Fourier basis proves

    sum_r B_r^* B_r=I,
    S_f|psi> = sum_r |r> tensor B_r|psi>,
    S_f^* S_f=I.                                         (HI-BUDGET)

The bright channel B_0 and dark record R=sum_(r!=0)|r> tensor B_r
satisfy B_0^*B_0+R^*R=I. The full output is reversible on
its image; the dark sector alone is not necessarily thermal,
uniform or inaccessible to the objective carrier. Its recovery
is immediate by applying inverse register Fourier and controlled
unitary on the full output. A single bright projection does not
preserve every input state. On the whole output, a label observable
F conjugates to the retained copy F, because every B_r is diagonal:

    sum_r B_r^* F B_r=F.                                  (HI-FAITHFUL)

This is the precise accounting of a relational scattering measurement.
It precludes erasing geometric bias by simply ignoring dark channels.

## HI-03 — Exact holographic Pascal screen (PROVED LOCAL)

For a distinct time-cut pair, put M=prod_(B<p<=2B-1)p as AR,
g=gcd(M,s-t16^(m-n)) for n<=m, and M_act=M/g.
For reverse orientation exchange the clocks and cuts. On each
active prime the slope is a unit. Averaging over any S of active
CRT labels samples an exact translated grid of size M_S=prod_S p,
even with all other labels frozen, including the literal mark.
Since

    Phi_K(x)=K^-2 sum_(|h|<K)(K-|h|)e(h x),

if M_S>=K every nonzero h is killed by the average and

    P_S Phi_K(theta-f)=1/K                               (HI-HAAR)

exactly, uniformly in f and the frozen labels. On the uniform
reference ket of the full label bank this is also the exact
bright squared norm, since the gate is diagonal. The full
isometry preserves norms, not every projected vacuum. In particular
AR-ORDER implies M_act=exp(B+o(B)) uniformly for distinct
time-cut pairs, so for polynomial K the reference bright
probability is precisely 1/K (not merely an upper bound).

Let A be the active bank. The centered bright multiplication
field Phi_K-1/K has ANOVA components only with complements S
such that M_S<K. For K<B³, any three active prime averages
annihilate it exactly; hence on the active bank its only possible
nonzero orders are |A|, |A|-1, |A|-2. Dependence on inactive
primes is identically trivial. This is exact high-order
holographic localization, not pointwise cancellation of those
last three orders. Same-clock same-cut pairs instead have
no active slope and are literal diagonal terms.

There is also a pointwise stronger version of AR-03/04b for
the original signed observables (independent of K). Define
Delta_A=prod_(p in A)(I-P_p). For rank F=mean R_n use the
full P_B. For folded kernel L(theta)=1/4-||theta|| use its
active pair bank A. Expansion by inclusion-exclusion and
the exact grid rank and odd Bernoulli multiplication laws give

    ||F-Delta_(P_B) F||_infty
       <= prod_(p in P_B)(1+1/p)-1 = O(1/log B),

    ||L(theta)-Delta_A L(theta)||_infty
       <= (1/4)(prod_(p in A)(1+1/p²)-1)
       = O(1/(B log B)).                                (HI-TOP)

For the macroscopic signed historical action apply the second
bound pair by pair with its own A, then sum true normalized
exposure. The result is uniform pointwise O(1/(B log B)),
including at y=0. This is a FULL-active-order reduction,
not just a fixed-fraction cutoff. It cannot discard inactive
primes by pretending that every pair has the same full order.

## HI-04 — Selected bright-current decay (PROVED LOCAL)

Put I_B=[B,2B), cuts E={1,2,4,8}, Q=floor(B^(3/4)), and let F_Q
be all reduced rational centers with denominator <=Q on the
circle. In fact the following is uniform in the origin of the
label y of AR, including y=0. No average over y is used. Let
K be any allowed aperture. Then

    (1/B²) sum_(n,m in I_B,s,t in E)
       max_(f in F_Q) Phi_K(s z_n(y)-t z_m(y)-f)
       = O(1/log B + min(1,(B²/K)^(2/3))).                (HI-SELECT)

In particular K/B² -> infinity yields vanishing selected
bright current. A concrete native radix aperture is the least
power of 16 >= B² (log B)² (changing logs by equivalent
integer bit lengths also works). For large B it is <B³,
divides D_(2B), and gives O(1/log B). This controls even a
pair-dependent choice of rational center, not just one
fixed center. The same bound applies to any time-pair mask
by positivity.

Proof, strengthening the PL-05 refractory argument to a
variable aperture and a larger bank. The common AR edits
occur by B and preserve the anchors; all subsequent
two-clock additive drift terms are exactly those of the
literal history. With kappa=15/64, the positive star pole
split gives r(u)=kappa/u²+O(u^-3); conductor growth makes
q(u)=r(u)+O(exp(-c u)). PL-01 gives

    theta_(n+1,m+1)(y) = 16 theta_(n,m)(y)+delta_(n,m) mod1,
    delta_(n,m)=(kappa/16)(s/(n+2)²-t/(m+2)²)+O(B^-3).

Thus uniformly in y, delta=O(B^-2). Put
R_(n,m)=s(m+2)²-t(n+2)². Let

    alpha=max(C log B/B, (B²/K)^(2/3)),

for an absolute sufficiently large C. If alpha>=1 use
the trivial bound 16; otherwise exclude |R|<=alpha B²
(at most O(alpha B²+B) ordered pairs per cut). Indeed in
m the slope is >=2B, and a band of width 2 alpha B²
contains O(alpha B+1) integers for each n. On any
diagonal advance of length L=floor((log_16 B)/4),
R changes by O(B L), less than alpha B²/2 by C.
Outside the initial ridge each subsequent delta before
that advance has the SAME sign and magnitude at least
c0 alpha/B², with c0 absolute positive, after paying
the O(B^-3) error. Choose rho=c0 alpha/(64 B²).

Suppose theta starts within rho of f in F_Q. After
1<=j<=L steps, the wrapped phase has the lift

    16^j f + 16^j error + sum_(l=0)^(j-1)16^(j-1-l) delta_l.

Apart from the center the total lift is O(B^(-7/4)).
Since 16^j f remains in F_Q and distinct centers differ
by at least Q^-2 >= B^(-3/2), a second hit to ANY center
must use 16^j f. But the same-sign first drift term is
at least 16^(j-1)c0 alpha/B², while the initial error
is <=16^j rho. Their difference exceeds rho. Therefore
no second hit can occur within L steps. Along every fixed
lag and cut choice, nonexcluded hits are separated by
L+1; at most O(B/log B+1) occur. Including the ridge,
the normalized number of pairs within rho of ANY f is
O(alpha+1/log B).

Off this contact set, the Fejer envelope gives max_f
Phi_K(theta-f)<=min(1,1/(4K² rho²)). By the choice
alpha>= (B²/K)^(2/3), this bound is O((B²/K)^(2/3)).
Adding the contact bound proves HI-SELECT. Constants
are absolute for the declared four cuts; finite small B
can be absorbed. The argument is for the actual folded
anchor phase and uses the sign-sensitive drift, not random
phase or independence assumptions. Diagonal pairs are
included in the excluded ridge, not silently removed.

As a corollary, for any mask and any choice of f in F_Q
per pair, the signed macroscopic BRIGHT action obeys

    |B^-3 sum_(n,m,s,t) (2B-max(n,m))
            L(theta(y)) Phi_K(theta(y)-f)| = O(1/log B)

at the stated aperture, in particular at the selected
literal mark. In fact the sum of absolute contributions
obeys the same bound. This is a selected cancellation
bound for the transmitted interference CURRENT, not
for the unfiltered PL-A. It is compatible with the exact
Pascal localization HI-HAAR, not a transfer from Haar.

## HI-05 — Susskind-shaped relational encoding (PROVED finite analogue)

Let T be any authenticated input subspace of dimension d,
and retain the entire output of HI-BUDGET. The normalized
Choi ket of the isometry S_f|_T is

    |J_S> = d^-1/2 sum_(a=1)^d |a> tensor S_f|a>.

This is an explicitly prepared Choi probe of the map, not
a claim that the literal BBP address ket itself has this entropy.
Its reduced state on the reference is exactly I_T/d by
S_f^* S_f=I; the Schmidt coefficients are all 1/sqrt(d).
The reference has entropy log d, and the transpose trick

    (A^T tensor I)|J_S> = (I tensor S_f A S_f^*)|J_S>

for all operators A on T is an exact entanglement-to-
intertwining identity. The shared encoding determines
the transmission map (recover S from the coefficients
of |J_S>); the complementary record is part of the
image, not destroyed. This finite algebraic ER/EPR-shaped
analogy does not establish a Lorentzian geometry, a
geodesic, physical heat, a black-hole entropy law or
traversable spacetime. Entanglement alone does not imply
a channel that sends an unknown state between boundaries.

For physical context see Maldacena & Susskind, *Cool
horizons for entangled black holes* (2013),
https://arxiv.org/abs/1306.0533, and Gao, Jafferis & Wall,
*Traversable Wormholes via a Double Trace Deformation*
(2016/2017), https://arxiv.org/abs/1608.05687.
The first proposes an ER/EPR correspondence; the second
requires a specific boundary interaction/backreaction
to achieve traversability. No such gravitational result
is invoked in HI-01–04.

## HI-06 — Crucible: selected dark information and source debt

(PROVED obstruction; selected full action OPEN.) AR-06
already supplies a horizon-dependent exact common-null
zero-seed mark y_B with canonical anchors intact and
a positive limiting normalized historical action
liminf A_B(y_B)/B³ >= 4/[3(log 16)³]. It changes at least
one common force and is forbidden by the literal force
passport. HI-04 holds uniformly for these very same
marks: all their post-B drifts are the literal ones.
Therefore the selected BRIGHT action converges to zero
even on histories whose full action has positive liminf.
For the full action take f=0, and split the summands
into Phi_K and (1-Phi_K) weights. HI-SELECT bounds
the first, whereas the second necessarily retains
macroscopic bias on the AR-06 histories. This refutes
inferring full selected cancellation from the bridge
transmission bound even with exact null and anchor.

The control is not a counterexample to pi normality:
it violates the authentic local positive-force gate.
However, the gate only singles out the literal y=0
and the whole unwrapped marked word (AS-08); it does
not quantitatively price the remaining dark signed sum.
HI-FAITHFUL means that a faithful complete bridge
cannot by mere change of representation remove that
expectation. Likewise, a rank-one bright phase channel
cannot transport arbitrary independent input states
without extra record dimensions. Fourier-uniform
amplitudes alone do not imply unbiased real ranks.

**Next arrow.** Use the authentic zero-mark FORCE
sequence to prove a signed bound for the dark channel
of PL-A, equivalently for its full active-order
differential by HI-TOP. A successful source-sensitive
estimate must distinguish the AR-06 history and the
fixed TR-06 envelope mutant. A phase-instrument
normalization or a postselected vacuum replacement
is not that estimate. No claim of selected full
normality, RH, Collatz, physical EHHS or ER=EPR proof.

**Ledger:** HI-01,02,03,04,05 proved in stated finite/
asymptotic arithmetic model; HI-06 obstruction proved.
Bright selected cancellation proved, full selected
signed-action cancellation OPEN. Exact tests and
conservative finite receipts in VALIDATION.md.
