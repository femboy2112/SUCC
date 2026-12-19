# PRINCIPIA TRANSPORTUS INTERFERENTIAE
## Native rank current, oriented seam stress and the BBP activation frontier
2026-12-16. Draft PR #934, local parent a339c7b2726d340c7e796a86673ddfa88801a089;
authenticated remote parent 9b628577eef2a99110c28e2faad6883200e85537,
identical tree 65dc68e20ac6a0d5429124dd735e420648ef3d65.
Read-only donors: [canonical TARGET PS](../../../docs/principia/PROOF_SPINE.md),
LC-04–08, DI-04/05, and [OBJECTIVITATIS VI–VII](https://github.com/femboy2112/SUCC/tree/b80f9994628d516ad526d6f60eb47f75947f5eaf/research/2026-12-15/principia_objectivitatis)
(OB-44–47 and OB-58). PA anchor rigidity and RM stress transport motivate
the analogy but are not premises of a normality theorem. Local proofs
below distinguish directly injected *work* and *rank innovation* from
the total inherited phase stress. **The latter remains OPEN.**

### Scope and acceptance test
Use b=16, literal zero-seeded U_n=b U_(n-1)+r(n),
r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).
Write x_n={U_n}, completed z_n={b^n*pi/16}, positive tail T_n=z_n-x_n
modulo 1; T_n=O(n^-2). Let H_n=lcm(3,odd integers<=2n-1), H_0=1,
a_n={H_n x_n}/H_n, v_n=x_n-a_n=k_n/H_n. The genuine cofactor kick
q_n=r(n)+b a_(n-1)-a_n gives v_n={b v_(n-1)+q_n}. It differs from the
P/Q-selected gamma kick only by the inherited first-clock integer.
Nested H refinement embeds every old residue k as (H_new/H_old)k:
the represented phase is unchanged. A conductor birth is not a
randomization of that phase. No donor is edited. Source authentication
is inherited, not a consequence of our rank statistics.

At B and j=0,...,B-1 let mu_j be the equally weighted cloud of
B states at clocks B+j,...,2B+j-1. For integer m>=1 use mu_(j,m)
for pushforward by multiplication by m on the circle. This is one
declared resolution chart, not an independent random cut.

Pass: derive the signed native transport with seam, rank and source
terms retained, bound a nontrivial source component subextensively,
and independently compare direct vs swept integer pair instruments.
Ultimate pass (NOT achieved): prove total selected S_(B,B,1)=o(B)
without stochastic replacement, or equivalently TARGET PS.
Fail any inferred total-stress bound on same-force wrong origins
or finite-prefix altered forcing. Ambiguous: finite small stress,
marginal phase mixing, or new equivalent criterion with no bound.

## IT-01 — Green shrinkwrapping in the ranked phase frame (PROVED LOCAL)
For a finite cloud of N equal weights let t_i in [0,1), K(t)={t}²-{t}+1/6,
J(mu)=N^-2 sum_(i,j) K(t_j-t_i). By the Bernoulli Fourier identity this
is the SUCC inverse-Hamiltonian norm squared, with weights 1/(2pi²h²)
for h!=0. Sort positions t_(i), choose midpoints s_i=(i-1/2)/N,
and put bar t=mean_i t_i. Direct expansion of K gives

    J=1/6+2 Var(t) - N^-2 sum_(i,j)|t_i-t_j|
     =1/(6N²)+(2/N)sum_i (t_(i)-bar t+1/2-s_i)².              (1)

Indeed sum |t_i-t_j|=2 sum_i(2i-N-1)t_(i) and
Var(s)=(1-N^-2)/12. This is a finite Hilbert identity, no claim
that a clock trajectory minimizes it.

For tie multiplicities c_g and midranks R_i=#(t_j<t_i)+c_g/2, define
rho_i=t_i-bar t+1/2-R_i/N. Averaging (1) within each tied group and
splitting its exact within-group rank variance gives

    J=2 E rho² + F, F=sum_g c_g³/(6N³), E rho=0.             (2)

Here F is the tie floor, not a statistical entropy. rho_i is
intrinsically circle-oriented: with symmetric derivative
k(t)=2{t}-1+1_{{t}=0}, one has rho_j=(2N)^-1 sum_i k(t_j-t_i),
so |rho_j|<=1/2. The formula works at every tie and cut; no arbitrary
tie-breaking enters the field. The strictly positive floor
F>=1/(6N²) is sharp on a uniform N-grid.

## IT-02 — exact mixed covariance, seam work and relative bound (PROVED LOCAL)
Apply real shifts f_i with max f-min f<1; common translation is immaterial.
Let t_i'={t_i+f_i}, delta=f_j-f_i, u={t_j-t_i}. The piecewise quadratic
Green identity is

    K(u+delta)-K(u)= k(u)*delta + delta² - L(u,delta),
    L(0,delta)=|delta|,
    L(u,delta)=2 max(0,-u-delta,u+delta-1) (0<u<1).            (3)

Directly expand on either side of the integer seam; the derivative
at the corner is the symmetric value zero. Thus L>=0 and, exactly,

    W=J(mu')-J(mu)
      =4 Cov(f,rho)+2 Var(f)-mathcal L,
    mathcal L=(2/N²)sum_(i<j)L(u_ij,f_j-f_i).                (4)

Use oddness of k to get the covariance; the quadratic pair mean is
2 Var(f). This is the native mixed stress term, not a postulated
physical stress tensor. It is sensitive to the retained pairing of
source impulse f and observed rank, not their separate marginals.

Cauchy-Schwarz and (2) give
|4 Cov(f,rho)|<=2 sqrt(2) sigma_f sqrt(J-F). Discarding nonnegative
L and applying also the reverse shift proves

    |sqrt(J'-1/(6N²))-sqrt(J-1/(6N²))| <= sqrt(2) sigma_f.     (5)

This is a rank-adaptive stability estimate for equal-weight clouds
through seam crossings, much sharper near a uniform cloud than a
generic absolute Lipschitz bound. For larger variations subdivide
the shift into sufficiently small segments and sum (5); no
differentiability at crossings is needed. It does not imply contraction
of the radix shift (which moves energy between bands).

## IT-03 — conserved signed rank current (PROVED LOCAL)
For u in [0,1), define the oriented **half-winding**

    omega(u,delta)=floor(u+delta)
                  - (1_{{u+delta}=0}-1_{u=0})/2.

Then k(u+delta)-k(u)=2delta-2omega. Reversing the ordered pair reverses
omega, including ties. Exactly,

    rho'_j-rho_j=f_j-bar f - N^-1 sum_i omega_ij.              (6)

The divergence has sum zero and is computed from actual pair crossings.
If f_j<f_i chronologically, omega_ij<=0. At a strict downward crossing
it is -1, except a departure from a tie costs -1/2; an arrival at a
tie costs -1/2. With no crossing/contact it is zero.
Since each rho is in [-1/2,1/2],

    E |rho'-rho|² <= E |rho'-rho|
     <= E |f-bar f| + (2/N²)sum_(i<j)|omega_ij|.              (7)

This is a phase-preserving continuity equation at the level of the
actual rank field. To include the homogeneous radix step itself,
write A_i=floor(b t_i), T_i={b t_i} and use R_i^T for the midranks
of T_i. Its exact rank routing defect is

    chi_i=A_i-bar A+(b-1)/2-(b R_i-R_i^T)/N,
    rho_i^T=b rho_i-chi_i.                                   (6a)

Subtract the two centered midrank formulas to prove the identity.
Applying the source kick afterwards gives the complete vector law

    rho_i^next=b rho_i-chi_i+f_i-bar f-N^-1 sum_h omega_hi.    (6b)

For the homogeneous step the primitive Green stress takes the exact
form

    J(mu)-b^-2 J(T_*mu)
       =(4/b)E(rho chi)-(2/b²)E(chi²)+F-b^-2 F_T.            (6c)

Thus the missing bulk is an authenticated **digit/rank routing
covariance**, not the seam current alone. Neither separate digit
counts nor a rank-blind forcing bound determine this covariance.
Equations (6a)–(6c) are algebraic on every finite equal-weight
cloud including ties. It resolves both seam *work* (distance past the
seam) and seam *current* (topological crossings). Neither is obtained
from magnitudes alone. The latter can be large for small shifts near
many ties, so (7) is not a generic small-kick L² contraction.

## IT-04 — literal forcing orders the activation; refractory seam lemma (PROVED LOCAL)
The source admits the exact positive split
r(n)=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)], s=8n-7.
For real t>=2 differentiate to obtain

    15/(32 t³) <= -r'(t) <= 15/(4 t³).
    r(t)=15/(64t²)+O(t^-3).

The upper bound uses s>=4t; the lower uses s+offset<=8t and
(2s+d)/(s²(s+d)²)>=2/(s+d)³. For each fixed integer k, H_B grows
at least as c_k (2B-1)^k, by taking maximal powers of k distinct odd
primes <=2B-1 (power zero allowed). No PNT needed for this bound.
Consequently |q_n-r(n)|<=(b+1)/H_(n-1). For n in the cone
B<=n<n+ell<=3B-2, 1<=ell<B, both raw and cofactor have strictly
negative kick difference for all sufficiently large B:

    a_(n,ell)=m(q_(n+1)-q_(n+ell+1))>0,
    a_(n,ell)<= A_(B,ell,m)
       :=m[(15/4)ell/B³+2(b+1)/H_B].                         (8)

For raw drop the final term. For cofactor positivity use the lower
derivative bound and take k>=4. This is a native force-order
result; generic small signed perturbations need not satisfy it.

Put D_(n,ell)={m(v_(n+ell)-v_n)} (or raw x).
Then D_(n+1,ell)={b D_(n,ell)-a_(n,ell)}.
A downward seam event occurs when {b D_(n,ell)}<a_(n,ell).
If 0<a<=A<1 and such an event occurs, the next state is 1-e
with 0<e<=A. Until b e+a reaches 1, its next state is again
1-e' with e'=b e+a and the pair cannot have another downward
crossing. Define R(A) as the largest integer R>=0 with
A(1+b+...+b^R)<1. It follows that the next R steps cannot have
a seam event. In an interval of L clocks at most
1+floor((L-1)/(R+1)) events occur.
An arrival at an exact seam without crossing (t=a) is followed
by a strict crossing at the next step because a_next>0; there
is at most one unmatched arrival at the end of a run. Half-winding
counts over that run are bounded by twice the strict-event bound
plus one. These statements are independent of the initial phase;
the source sign, not a probability hypothesis, is load-bearing.
Oscillatory signed shear permits arbitrarily frequent repeated
crossings with arbitrarily small A: take a lower crossing by -a,
then +b a returns exactly to zero, then -a again. Thus an absolute
smallness bound alone cannot justify the refractory estimate.

## IT-05 — cofinal subextensive injected work AND rank innovation (PROVED LOCAL)
At B use all B sliding windows j as declared above. Apply IT-02/03
to p_i={b m v_i} and f_i=m q_(i+1) (or raw source). Set

    J_(j,m)=J(mu_(j,m)),
    W_(j,m)=J_(j+1,m)-J_(j,bm),
    P_(j,m)=J_(j,m)-b^-2 J_(j,bm) >=0.

The last inequality is Fourier projection onto b-nondivisible
m-scaled modes, using the kernel K(t)-b^-2 K(bt) on the scaled circle.
For depth B the total primitive stress satisfies the EXACT forced
transport law

    S_(B,B,m)=sum_(j<B) P_(j,m)
       =(1-b^-2)sum_(j<B) J_(j,m)
          +b^-2(J_(0,m)-J_(B,m)+sum_(j<B) W_(j,m)).          (9)

An unordered pair n,n+ell is counted w_B(n,n+ell)<=B times,
where w_B counts the windows containing both, as in OB-58.
For a fixed lag there are <=2B possible starts. By (8), for
1<=m<=B^(2-epsilon) with any fixed epsilon>0, R>=
epsilon log_b B-O(1) uniformly for all lags. The total seam
work bound from (3) is therefore

    sum_j mathcal L_j <= (4/B) sum_(ell<B)
       A_(B,ell,m) [1+2B/(R(A_(B,ell,m))+1)]
       = O_epsilon(m/(B log B)).                            (10)

Here each loss <=2a, and the sum of A over lags is O(m/B).
Likewise the normalized absolute rank-crossing current summed across
all windows is O_epsilon(B/log B), by (6) and the half-winding
event-count bound, with no factor A needed. The direct drift term
in (7) summed across windows is O(m/B), so we have a genuine
unconditional-in-the-model source-sensitive subextensive estimate:

    sum_(j<B) E_i |rho'_ij-rho_ij|²
       = O_epsilon(B/log B + m/B) = o(B)                    (11)

uniformly for that range of m. rho here is the rank field **before
and after JUST the source kick**, after radix multiplication.
This is not the total P or J. It measures the whole rank
innovation, including discontinuities at reordering contacts.

For the Green work, |rho|<=1/2 and sigma_f=O(m/B²) give

    sum_j |W_(j,m)| =
       O(m/B + m²/B³ + m/(B log B)) = o(B).                  (12)

In particular at m=1 the total direct energetic work is O(1/B),
its nonlinear seam part O(1/(B log B)). If sum_j J_(j,bm)
is bounded, (4) improves the covariance bound to O(m/B^(3/2))
using Cauchy-Schwarz across j, without assuming each cloud uniform.
These bounds locate exactly what local source work can and cannot
supply: an extensive persistent mode resides in the inherited
phase field, not in cumulative late-shell kicks. The zero root
is essential for selecting the field. Same-forcing wrong origins
still obey the local transport, so (9)–(12) alone cannot prove
normality.

**Source-derived variance constant.** For the cofactor or raw
q and m=1 the Riemann-sum limit is
    B³ sum_(j<B) Var_(i in I_j)(q_(i+1))
       -> (15/64)² / 3 * [log(4096/729)-61/36].              (13)
Indeed scale B² q_(i+1)->(15/64) t^-2 uniformly on the cone;
on [a,a+1], Var(t^-2)=(a^-3-(a+1)^-3)/3
-1/[a²(a+1)²]=1/[3a³(a+1)³]. Integrate a from 1 to 2.
Partial fractions of 1/[a³(a+1)³] are
6/a-3/a²+1/a³-6/(a+1)-3/(a+1)²-1/(a+1)³.
Thus the quadratic work in (4) is paid at order B^-3 with
an explicit positive source coefficient, independently of phases.

**Variance-adaptive completion transport.** Apply (5) to corrections
m T_i or m a_i in each window. Minkowski on the B-vector of root
excesses sqrt(J_(j,m)-1/(6B²)) gives
    | ||root excess of raw||_2 - ||root excess of completed||_2 |
        = O(m B^-3/2);
and cofactor-to-raw error O(m sqrt(B)/H_B).
The bounds hold for any integer m by (5); at fixed m the energy
error improves to O(B^-3/2) if the aggregate reference/selected
energy being compared is bounded. In general O(m/B + m²/B³).
This is a variance-aware transport, not a proof that aggregate
selected energy is bounded. Applying it also to bm transfers
the primitive stress. OB-58 maps the m=1 selected S to the
triangular cofactor target.

## IT-06 — prime births eliminate macroscopic exact rank collisions (PROVED LOCAL; classical PNT-AP for limit)
This theorem concerns the **raw rational** phase (not the cofactor
floor). For n<l<=2n in a window, let p>8n be a prime p=1 mod 4
at a marked pole p=8t-7 or p=8t-3 for n<t<=l.
Such p>4l. In the entire original past through l the pole
denominator p occurs exactly once, because 2p>8l, and its
numerator is 4 or -1. Before t it never appears. The odd p
valuation of U_l-U_n is therefore -1, as b=16 is a unit,
and the earlier terms have p-integral denominators. Modulo one
does not change it. For any rational seed s with reduced den(s),
the same holds in U_l(s)-U_n(s) at each such p not dividing den(s).
After scaling by integer m, every such p not dividing m remains
in the reduced denominator. Thus equality of the two scaled
phases requires

    product_(fresh p=1 mod4) p divides m*den(s).              (14)

For the actual zero seed and m a radix power, no fresh prime
can be hidden. More generally discard primes dividing m.
Partition each window at actual remaining births (either pole).
Every equal-phase class is contained in a single birth block.
If block lengths are L_i, M=max L_i, IT-01 yields

    F_(j,m) <= sum_i L_i³/(6 B³) <= M²/(6B²).                (15)

The prime number theorem for fixed modulus 4 (see J.-H. Evertse,
[Chapter 7](https://pub.math.leidenuniv.nl/~evertsejh/ant16-7.pdf))
implies uniformly that every fixed-proportion interval of the
range [8B,24B] contains Theta(B/log B) primes in class 1 mod4
for sufficiently large B. Removing the O(1) prime factors of
any polynomially bounded m from that range leaves M=o(B)
uniformly over the cone. For a fixed rational seed or even
log den(s)=o(B), removed primes from the seed are o(B/log B);
same conclusion. Hence for the authentic raw trajectory at
all polynomially bounded m,

    sum_(j<B) F_(j,m)=o(B).                                  (16)

This pays the entire exact-collision multiplicity component of
rank geometry. It does NOT pay near collisions or displacement
of distinct phases from a uniform grid. E.g. arbitrary distinct
points in a small arc have F=1/(6B²) but J near 1/6. A rational
wrong origin whose denominator has many fresh primes is not
covered by the height premise. Equation (14) is a finite
adelic anchor obstruction; no lower bound at fixed real width
follows merely from a large denominator.

From (2), (9) and (12), at m=1 the remaining source-selected target
can now be expressed as the **pure rank displacement** condition
    sum_(j<B) E_i rho_(j,i)^2=o(B)                            (17)
on the raw clouds. Rank rho_(j,i) in (17) is BEFORE the radix
push and is not the rank change in (11). This equivalence uses
(16), transport to completed phases, and inherited OB-45/58
and TARGET PS. It is an unpaid inequality, not a proof.

## IT-07 — exact near-linear sliding stress sweep and hostile root (PROVED LOCAL algorithm)
Use a common integer conductor D for the finite cofactor cone,
write phases X_i/D, X_i in [0,D). Coordinate-compress all X_i and
maintain count and integer sum Fenwick trees; also maintain
N, sum X, sum X², ordered absolute-distance numerator A.
Insertion changes A by 2 sum |new-X|, obtained from rank prefix
counts/sums; deletion reverses it. Formula (1) gives J exactly
as numerator
    N²D²+12(N sum X²-(sum X)²)-6D A
over 6N²D². Maintain a separate tree for bX mod D.

For the triangular kernel, query counts and sums in the two
radius-D/b intervals at X with periodic copies, evaluating
D-b*d_int exactly. Insertion adds twice the cross sum plus D;
deletion subtracts twice the inclusive cross sum minus D.
These three sweeps compute all B length-B windows and OB-58's
G_0 exactly in O(B log B) tree operations, O(B) rank storage,
excluding integer-bit costs and common conductor construction.
No B³ explicit pair enumeration or floating bins needed.
At finite B the integers may have O(B) or more bits; the
algorithm is not claimed near-linear in bit complexity.
Direct Fraction pair oracle, independent positive-pole
recurrence and ties/seams/mutations calibrate the implementation.

Hostile control: at terminal clock L>=3B choose exact rational
seed s=-b^-L U_L(0). For n<=L the same raw force gives
U_n(s)=-sum_(t=n+1)^L b^(n-t)r(t). Hence its circle phases are
within r(B+1)/15=O(B^-2) of zero through the cone. Its primitive
stress per depth tends to (1-b^-2)/6, not zero. It obeys all
source-force local transport and monotonicity estimates (IT-04/05),
but lacks the literal zero anchor.
This is the decisive countermodel to inferring (17) from
(11)–(12). Even exact root and finite literal prefix plus an
arbitrarily small single later edit cannot be used as a proxy
for exact all-clock source contact: a finite rational target
phase can be reached by a bounded phase correction delayed
K clocks and injected with magnitude <=b^-K/2 at its earlier
clock, keeping the other kicks exactly literal. This is the
inherited OB soft-action obstruction, not a new selected result.
Finite observed small stresses in probe.json are diagnostics;
they do not exclude later atypical apertures.

## Ledger and next discriminating probe

| ID | Verdict | Boundary |
|---|---|---|
| IT-01 | PROVED LOCAL | exact ranked Green geometry and tie floor |
| IT-02/03 | PROVED LOCAL | source/rank covariance, nonnegative seam work, relative norm stability and signed rank current |
| IT-04 | PROVED LOCAL | refractory crossings from strictly oriented actual lag shear; oscillatory mutation refutes sign-free inference |
| IT-05 | PROVED LOCAL | subextensive directly injected rank innovation and Green work, growing scale; exact variance constant; inheritance separate |
| IT-06 | PROVED LOCAL; cofinal limit imports PNT-AP | fresh prime product divides mutation denominator/scale if exact tie; tie floor paid, proximity not paid |
| IT-07 | PROVED LOCAL algorithm and countermodel | exact sliding-window sweep, same force wrong root locks |
| total source-selected subextensive stress | OPEN | authentic rank displacement (17) / TARGET PS not estimated |

**Next mountain.** The ranked phase cloud responds almost coherently
to each late local source kick, while radix multiplication reorders
it through inherited information. Exact missing cross-stress:
derive a constraint on the rank displacement *before* the radix
push using the complementary P/Q carries and newly born prime
ports, not merely their injective denominator marks. Test a
phase-preserving rank block interchange that keeps birth labels,
source magnitude, signed current and root, but varies the retained
P/Q cross phase. Pass must imply a nontrivial upper bound on
(17) at the literal source with the existing wrong-root and
soft-action locks failing, not merely improve a reference expectation.
Use the new O(B log B)-operation sweep for fresh large apertures
and predeclared off-diagonal block/current contrasts. This is a
pathway gap, not certification that no theorem exists. No
mathematical priority claim outside this dossier. π normality,
R1/R0, RH and Collatz remain OPEN.
