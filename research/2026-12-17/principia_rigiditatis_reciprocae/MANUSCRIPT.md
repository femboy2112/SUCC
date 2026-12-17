# PRINCIPIA RIGIDITATIS RECIPROCAE
## One-sided Green observer, reciprocal conjugate wave, and complete CUCC sewing

2026-12-17. Additive child of AQ #942 at
`d52d05b47463a18d33d3b968a3b6dfae871cc7a3`.
Read-only PC/CM/CRST sibling #934 at
`40399ba01bef99de29768ad782bfd904f44a6bfa`.
No sibling integration or alteration of imported source. The source
marks, chronological vs angular limits, complex conjugation,
and actual arithmetic refinements are distinguished throughout.
No zeta-zero positions used.

**Steelman:** natural-number observer sees one orientation of the
signed arithmetic carrier; its reciprocal observer carries the
other. Their Green budgets should be 1/12 and 1/12, with the CUCC
budget 1/6. The native wave should repair the relative orientation
and the actual BBP radix transport should preserve reciprocal sewing.
Challenge whether the two scalar weights uniquely select a complex
wave operator, whether a fixed sign sector survives a genuine
refinement, and whether asymptotic seam closure proves actual mixing.

**Verdict:** exact half-spectrum trace, conjugate-linear wave
isometry, reciprocal-complex kernel and joint Hodge split; exact
one-sided literal BBP seam bound including a persistent-lock
counterexample; actual odd-conductor affine reflection and
antiunitary sewing, sign-alias counting and new affine Green
trace compression 1/d (NOT the chronological pullback's 1/d²).
The one-sided budget is genuine, but absolute action calibration,
selected common-mode rigidity, native RH, RH→BBP, Collatz closure
and physical EHHS/string theory remain open.

## RS-01 — Reciprocal Green sectors and amplitudes (PROVED LOCAL)

On H_C=L²_0(T), e_n(x)=exp(2pi i n x), n!=0,
P=-i partial_x, H=P²/2, G=H^-1. Let P_+,P_- project onto the
positive/negative n subspaces H_+, H_-; G_±=G restricted to each.
The actual normalization is the AQ half-Laplacian, unit circumference;
neither signs nor their quantum-mechanical meanings have been
identified with arbitrary source reports.

    G|±n>=(2pi² n²)^-1 |±n>, n>=1.
    Tr G_+=Tr G_-=zeta(2)/(2pi²)=1/12.
    Tr G=1/6.

The numerical equality 1/12=-zeta(-1) uses analytic continuation
(DLMF 25.6), not ordinary summation of n. It does not fix hbar.
Let G be rescaled by any kappa>0: budgets scale by kappa while
the normalized phases, orientations and reciprocal wave are unchanged.

The specified Green feature kets are
    |S(x)>=sum_(n>=1) exp(+2pi i n x)/(sqrt(2)pi n)|+n>,
    |F(x)>=sum_(n>=1) exp(-2pi i n x)/(sqrt(2)pi n)|-n>.
Both converge in norm; their squared norms are exactly 1/12.
Define R|+n>=|-n> extended complex-linearly, K_+ coefficient
conjugation on H_+, and C=R K_+ (antiunitary H_+→H_-).
Then
    C|S(x)>=|F(x)>,  C G_+ C^-1=G_-,
    R|S(x)>=|F(-x)>.                                      (RS-WAVE)

For the explicit marked coordinate pair x,y, define the linear
unitary W_(y,x)=R exp[-2pi i(x+y) N] on H_+ with N|+n>=n|+n>.
W_(y,x)|S(x)>=|F(y)>. This is a relative, path-dependent wave
correction, not one fixed complex-linear operator for all x=y.
Indeed a bounded complex-linear W satisfying W S(x)=F(x) for
every x would, by integration against exp(-2pi i m x), give
W|+m>/(sqrt(2)pi m)=0 for every m>=1, impossible for an
isometry. A fixed antiunitary is exactly the common-coordinate
conjugation. Equivalently C is a *linear unitary* on the conjugate
source Hilbert space overline(H_+); retain that type in all sewing.

For the AQ log-wave L=log N, the same result holds with sign
oriented amplitudes exp(-it log n) on + and exp(+iu log n) on −.
C matches u=t, and linear correction R exp[i(u+t)L] matches
the declared time pair. In physical-angle coordinates C P C^-1=-P
with C anti-linear; for log magnitude C L C^-1=L and
C exp(-itL) C^-1=exp(+itL). Do not confuse spatial reflection
with time reversal or exchange a linear operator for conjugation.

**Identifiability.** Require a linear unitary W:H_+→H_- to
intertwine |P| (simple spectrum on each sign) or G_+,G_-.
Then W|+n>=exp(i alpha_n)|-n>; trace equality by itself
does not even fix this marked mode identification. If we also
prescribe the common anchor S(0)→F(0), every nonzero coefficient
fixes alpha_n=0 mod 2pi, so W=R. If instead only a finite
anchor support is observed, phases on the other modes remain
free. With an independently authenticated multiplicative phase
constraint alpha_(mn)=alpha_m+alpha_n mod 2pi, prime values
determine the composite phases (unique factorization); without
it, they do not. Composite n=4 and n=6 have nonzero weights,
prime-only projections lose them even if RH holds.
A diagonal phase flip of n=2 preserves all norm/trace/metric
data and violates the fully specified anchor. Exact rational
coefficient control in probe.py. Thus full marks or a specified
phase connection, not 1/12, select the transform.

## RS-02 — One-sided kernels, real information, and 1/6 sewing (PROVED LOCAL)

The one-sided overlap is
    K_+(x,y)=<S(x)|S(y)>
           =(1/(2pi²)) sum_(n>=1) exp(2pi in(y-x))/n².
K_-(x,y)=overline(K_+(x,y)). The full signed kernel is
    K_C=K_++K_-=B_2({y-x}).
Proof: real Fourier series of B_2(r)=r²-r+1/6, e.g.
integration twice by parts gives nonzero coefficient
1/(2pi² n²), constant coefficient zero. Equivalently DLMF 24.8.
The imaginary oriented half-kernel cancels under full real
sewing, not within a single half. It is not identically zero:
otherwise its positive-only nonzero Fourier coefficients would
contradict the reality condition. This is why complex conjugation
is not expendable. Pointwise diagonal K_+=K_-=1/12, K_C=1/6.
For the log-spectrum overlap instead,
    C_+(t)=Tr G_+ exp(-itL)=zeta(2+it)/(2pi²)
          =(1/12) phi(t), phi(t)=zeta(2+it)/zeta(2).
    C_-(t)=overline(C_+(t))   (when its oriented clock is +itL).
The oriented joint trace is 2 Re C_+; the *same-sign* log clock
on both sectors gives 2 C_+ as in AQ-05, not the oriented sum.
No analytic continuation into the critical strip used for these
trace-class operators.

For any finite real signed measure mu on T define
    S_mu=int S(x) dmu, F_mu=int F(x) dmu.
Continuity and bounded norm justify the vector integrals.
F_mu=C S_mu and
    ||S_mu⊕F_mu||² = 2||S_mu||².
The full inverse-Green information deficit of a real probability
measure (constant mode already excluded) is twice its
one-sided deficit. It vanishes iff mu is Haar by Fourier
uniqueness (all nonzero Fourier coefficients vanish); the
normalized unit one-sided feature has energy 12||S_mu||²,
equal to 6||S_mu⊕F_mu||². The negative half is redundant for
real measures but not arbitrary complex inputs: the coefficient
sequence with only a negative component lies in the kernel
of positive projection. Equality here is information recovery,
not two independent sources or phase averaging.

For arbitrary matched-coordinate realified pair (s,f) define
    m=(s+C^-1 f)/sqrt(2), d=(s-C^-1 f)/sqrt(2).
Then exact Pythagoras gives
    ||s||²+||f||² = ||m||²+||d||²,
    ||d||²=(1/2)||s-C^-1 f||²,
    2 Re<s|C^-1 f>=||s||²+||C^-1 f||²-||s-C^-1 f||².    (RS-SEW)
If f=C s and ||s||²=1/12, the complete matched amplitude
has ||m||²=1/6, d=0; a *normalized* graph lift (s,C s)/sqrt2
preserves norm and must not be counted twice. For a fixed
linear calibrated W, the corresponding complex graph projections
are P_match=(I+J_W)/2 and P_diff=(I-J_W)/2 on H_+⊕H_-,
J_W=[0,W*;W,0]. With W G_+ W*=G_-, G commutes with J_W;
each graph has Green trace 1/12. This follows from conjugating
G by the matched/differential unitary to diag(G_+,G_+).
The full Green operator is not a rank-one coherent matched
density and projecting to a graph discards half its trace.
For antiunitary C the graph split is on the underlying real
space or the conjugate-source typed space: do not assert a
complex graph projection on the original complex sum.
No scalar 1/12 multiplication can be part of a unitary W;
it belongs to the Green measure, not the phase or its modulus.

## RS-03 — Actual authentic BBP seam law and locked common mode (PROVED LOCAL)

Use the literal zero-seeded P,Q recurrences of HNR-01, WBT-02/03c
and AS-05, with U^W_n=16U^W_(n-1)+r_W(n). WBT-03c proves the
complementary completion values coincide; delta_n=U^P_n-U^Q_n
is the negative signed future forcing tail
    delta_n=-sum_(j>=1)16^-j (r_P-r_Q)(n+j).
The HNR-01 signed seven-pole numerator coefficient absolute
sum is 33/2; each denominator 8m-8+j>=4m for m>=2,j>=1.
Therefore for all n>=1 the literal source gives the concrete
    |delta_n| <= (33/8)/(15(n+1)) = 11/[40(n+1)].      (RS-NULL)
No fit. Fraction tests of both genuine recurrences to clock 80.

For point coordinates x,y put r={x-y}, d=min(r,1-r).
Their one-sided distance is exact:
    ||S(x)-S(y)||² = 1/6-B_2(r)=r(1-r)=d(1-d).
On the signed doubled carrier this is 2d(1-d).
Thus at actual phase x_n={U^P_n}, y_n={U^Q_n},
    ||F(y_n)-C S(x_n)||² <= 11/[40(n+1)].
Exact phase correction at each point is an *oriented circular*
rotation: F(y_n)= exp[-2pi i (y_n-x_n)N_-] C S(x_n).
Here N_- is magnitude on the negative labels, not signed P.
Unwrapped delta_n is retained as a separate mark; the phase
itself only sees it mod 1. No expansion in small real shift
inside the unbounded generator was needed; the distance is
Holder-1/2 rather than generally differentiable at x=y.

For a doubling shell B<=n<2B, let s_B=B^-1 sum S(x_n),
f_B=B^-1 sum F(y_n), and define m_B,d_B by RS-SEW.
By Hilbert Jensen,
    ||s_B-C^-1 f_B||² <= B^-1 sum d_n(1-d_n)
                       <= 11/[40(B+1)],
    ||d_B||² <= 11/[80(B+1)].                           (RS-SHELL)
The complete shell Green energy is
||m_B||²+||d_B||²=||s_B||²+||f_B||².
The one-sided P norm tends to zero iff base-16 pi normality
(AQ/AS and Weyl). Since ||s_B-C^-1 f_B||→0,
    pi normal in base 16 iff ||m_B||²→0.
This sharpens the distinction: the anti-matched sector
is already unconditionally controlled, only the matched
common sector can carry the remaining selected obstruction.
It is a reformulation with explicit reciprocal sewing,
not a new proof of selected decay.

**Hostile control, fixed infinite history.** Preserve both
zero roots and any prescribed finite authentic prefix N0.
At n>N0 change both forces by e_n=j_n/g_n, g_n=lcm(3,2n−1),
with j_n a centered residue representative which moves the
prospective altered P phase to the nearest point to 0 on
the translated g_n grid. A unique tie convention can be fixed;
|j_n|<=g_n/2, dist(P'_n, Z)<=1/(2g_n). The entire signed
P−Q null remains literal, denominators stay within the common
source lattice, and Q'_n also tends to 0 mod 1 by RS-NULL.
Consequently s'_B→S(0), f'_B→F(0), d'_B→0, but
    ||m'_B||²→1/6.
In particular the stronger inference "one-sided reciprocal
sewing/vanishing differential action implies normality" is
refuted even with native zero seed, lattice, null and arbitrary
authentic prefix. This control violates the literal force
passport and need not satisfy subcubic AS action (AS-07
already has a stronger small-action mutant). It uses no
substitute pi digits. The exact probe fixes prefix 8, runs 80
clocks and evaluates four literal/mutant shells using rational
Bernoulli sums (no trig approximations). The reported integer
thousandths are exact floors, not asymptotic evidence.

## RS-04 — Finite one-sided budgets and the self-reciprocal mode (PROVED LOCAL)

Use PC's finite chronological cycle C_K with normalized Haar and
its declared angular metric H_K=(K²/2)D*D, D=I-U. AQ-06 gives
C_K=(1-K^-2)/6 (C_1=0). For odd K sign is unambiguous on
nonzero Fourier labels: h=1..(K−1)/2 and their negatives.
Reflection is spectral and positive/negative traces equal:
    C_K^+=C_K^-=(1-K^-2)/12.
For even K the self-conjugate Nyquist label K/2 is nonzero,
has eigenvalue 2K² under H_K, and contributes N_K=1/(2K²).
For odd K set N_K=0. Therefore uniformly
    C_K^+=C_K^-=(C_K-N_K)/2,
    2 C_K^+ + N_K=C_K.                                 (RS-HALF)
Assigning the Nyquist mode to both sides double counts it.
Even K=2 has no strict +/- sector. The BBP common conductor
H_n is always odd so its finite reciprocal split is exact.
The full PC LCM chronology is even after the first birth,
requiring the self-reciprocal sector. It vanishes under the
angular metric limit, not because it is arithmetically erased.

For K|M, M=dK, PC chronological pullback J maps h→dh,
preserves strict sign (and inherited Nyquist), and
    J* G_M J=d^-2 G_K on the centered sector.
Hence per side
    C_M^+ = d^-2 C_K^+ + (1-d^-2)/12
             - (N_M-d^-2 N_K)/2.
For odd K,M this is exactly one-sided fixed point 1/12;
the full paired sum gives AQ-RENO fixed point 1/6.
At genuine strict prime births d=p the contribution is
(1-p^-2)/12 on odd chains; a new even Nyquist term is separately
priced where required. This is normalized angular compliance,
not an asserted physical energy budget or a prime-only spectrum.

## RS-05 — Authentic affine reflection and sign-alias obstruction (PROVED LOCAL)

Now change maps: AS common-null fiber uses K=H_(n-1), M=H_n,
d=M/K odd, c=M j_n/g_n integer; AQ-02's actual affine isometry
    S|k>=|[16 d k+c]_M>.
This is NOT the PC pullback J. The real address-basis conjugation
C_K (complex conjugates coefficients in the address basis)
is antiunitary, sends Fourier |h;K> to |-h;K>, and
    C_M S = S C_K.
Define oriented address reflection R_(K,a)|k>=|[2a-k]_K>,
with arithmetic anchor a. Its pushed anchor b=16da+c mod M gives
    R_(M,b) S = S R_(K,a).
Proof: both sides send k to [16d(2a-k)+c]_M.
If one fixes both anchors at zero despite c≠0, residual shift
-2c remains: R_(M,0)S=U_M^(-2c)S R_(K,0).
Thus native reflection (linear anchored) and conjugation
(anti-linear) are preserved even across strict births.

But strict positive/negative orientation is NOT globally
intertwined by S. Fourier states normalized in counting basis:
    |h;K>=K^-1/2 sum_k exp(2pi i h k/K)|k>.
Direct finite geometric sum yields exact overlap
    <ell;M|S|h;K>= d^-1/2 exp(-2pi i ell c/M)
                           1_(16 ell=h mod K).         (RS-ALIAS)
For h!=0, let ell0∈{1,...,K−1} solve 16 ell0=h mod K.
All aliases ell=ell0+jK, j=0..d−1, are nonzero; their
weights are 1/d. For d=2q+1 the positive alias count is
    q + 1_(ell0 < K/2),
and negative count is q + 1_(ell0 > K/2). Conjugation
pairs this distribution for -h. Every genuine d>=3
splits any inherited nonzero mode across both canonical signs,
and at d=1 the inverse radix charge can flip a canonical sign.
Example in actual conductors: at clock 8, K=M=45045,
h=22522>0 in signed convention, ell0=40822 (negative signed
representative); 16ell0=h mod K. Thus demanding strict
P_+^M S=S P_+^K is REFUTED. Probe records native examples,
independent direct congruence enumeration on modest banks,
and exact signed count at large genuine conductors.
Reciprocal partner is retained by genuine C and transported
anchor/charge; a fixed sign split is only a choice of chart.
The spectral sign selection cannot be silently identified with
the semantic SUCC/FUCC separation at every BBP radix step.

## RS-06 — New affine Green compression law (PROVED LOCAL)

The cyclic evaluation Green function from AQ-06 is
    g_K(r)=C_K-r(K-r)/K², 0<=r<K,
and the address orthonormal matrix of G_K=H_K^+ has
entries g_K(k-l)/K (zero constant mode).
For K=1 put G_1=0. On arithmetic affine S, evaluate
    <k|S* G_M S|l> = g_M([16d(k-l)]_M)/M
                   = [g_K([16(k-l)]_K)+C_M-C_K]/M.
The offset c cancels exactly. Let A_16|k>=|[16k]_K>;
it is a permutation on the genuine odd K. Let Q_0 project
on the uniform constant vector at K. We obtain **the exact
operator identity**
    S* G_M S = (1/d) A_16* G_K A_16
                        + ((C_M-C_K)/d) Q_0.          (RS-COMP)
On centered source histories the last term vanishes. On
the constant source it is a genuine coset-alias correction,
not a centered inherited mode. Note distinction from
PC's J*G_M J=d^-2 G_K. The first identity depends on the
actual affine isometry, not equality of endpoint periods.

Independent Fourier bearing: by RS-ALIAS, centered eigenlabel h
has compressed value
    (1/d) sum_(j=0)^(d-1) [2M² sin²(pi(ell0+jK)/M)]^-1
      = [2d K² sin²(pi ell0/K)]^-1.
The csc² identity follows by logarithmically differentiating
the elementary sine-product identity
sin(d x) = constant × prod_(j=0)^(d−1) sin(x+pi j/d).
This agrees with RS-COMP: A_16 acts on Fourier by inverse
charge, not by naively retaining h.

Let Pi_old=S(I-Q_0)S*, image of centered old modes at M.
It commutes with address-basis conjugation, annihilates the
uniform new mode, but need not commute with G_M.
Trace price is still exactly
    Tr(Pi_old G_M)=C_K/d.
Use positive split G_M^1/2 Pi_old G_M^1/2 and its complement
(they sum to G_M); their traces are C_K/d and
    C_M-C_K/d = (1-d^-1)/6 + (d-1)/(6d²K²).
Both are conjugation-invariant, hence their canonical +/- traces
are equal on odd M (each is half the above). This is an exact
native affine *response trace* sewing:
    C_M^+ = C_K^+/d +
              (1-d^-1)/12 + (d-1)/(12 d²K²).
It tracks inherited/other trace weight even with sign aliases,
not a claim that the old subspace is a reducing spectral block.
For a genuine odd birth d=p, positive reciprocal weight
is conserved by this decomposition but inherited response
is suppressed by 1/p, not by PC angular pullback 1/p².
Both flows yield the same total limiting 1/12 under the same
chosen final angular metric; the intermediate distribution
distinguishes the two maps. At d=1 it reduces to a mode
permutation. The fixed 1/12 and exact compensation do NOT
make the actual BBP refinement pure one-sided transport.
This is a new useful source-faithful distinction for subsequent
CM exposure comparison, not a proof of normality or a
physical action quantum.

## RS-07 — Boundaries and next falsification

Steelman: the authentic complementary wave really should
retain all history information and sew into a coherent common
observer. The present results give exact transport, conjugate
pairing, normalized Green mass, differential closure, and
source-faithful affine compliance flow. The common-mode
compensator still must include endpoint integer winding and
the actual source-derived action/exposure map. Even perfect
reciprocal matching can coexist with maximal common stress,
as the literal-prefix lock construction shows.

Next tests: track a transported reciprocal orientation/bundle
under genuine BBP conductor births instead of identifying the
canonical +/- generators at every step. Compare affine
compression to PC chronological embedding and CM W exposure
on the SAME marked source grid, explicitly pricing the
constant-alias and terminal binary winding sectors. A successful
selected-rigidity theorem requires an independent bound on
the literal common m_B mode (with preserved winding and
appropriate all-history action), not just on d_B. A finite
common-lock history or a free phase/metric change with equal
sewing is a negative outcome for any asserted coverage or
uniqueness; ambiguous cases retain raw controls. No equality
of the Q/CUCC quadratic form with Weil positivity asserted.

| ID | State | Boundary |
|---|---|---|
| RS-01 | PROVED LOCAL | One-sided 1/12 and reciprocal antiunitary; linear corrected transport for marked coordinate pair, uniqueness only with marks and full anchor; fixed linear same-coordinate wave refuted. |
| RS-02 | PROVED LOCAL | One-sided conjugate kernel, full real B2 and 1/6, exact matched/differential split for declared typed Hilbert model; no fictitious independent source; signed/normalized trace distinction. |
| RS-03 | PROVED LOCAL / stronger inference REFUTED | Explicit literal BBP null bound, one-sided seam, matched-sector target. Infinite fixed-prefix common-edit lock has zero asymptotic differential energy and maximal common energy. |
| RS-04 | PROVED LOCAL | Odd/even sign trace including Nyquist, PC pullback birth flow and fixed-point normalization, independent of RH. |
| RS-05 | PROVED LOCAL / fixed sign intertwiner REFUTED | Actual affine anchored reflection and conjugation, exact Fourier aliasing and sign leakage at genuine births. |
| RS-06 | PROVED LOCAL | Actual affine 1/d compressed Green law plus constant-alias correction; trace sewing in positive form, distinct from PC 1/d². |
| RS-07 | OPEN | Authentic AS/CM common-sector/winding selection, energy/action calibration, native RH, RH→BBP, Collatz, physical EHHS/ER=EPR. |

### Provenance and triangulation

- [AQ](../principia_quanti_causalis/MANUSCRIPT.md), [AS](../principia_actionis_stressus/MANUSCRIPT.md), [HNR](../principia_fibri_nullius/MANUSCRIPT.md), [WBT](../principia_transportus_weil_bbp/MANUSCRIPT.md), [TEX](../principia_texturae_arithmeticae/MANUSCRIPT.md).
- Read-only pinned sibling [PC](https://github.com/femboy2112/SUCC/blob/40399ba01bef99de29768ad782bfd904f44a6bfa/research/2026-12-17/principia_periodi_causalis/MANUSCRIPT.md), [CM](https://github.com/femboy2112/SUCC/blob/40399ba01bef99de29768ad782bfd904f44a6bfa/research/2026-12-17/principia_metricae_causalis/MANUSCRIPT.md).
- Classical identities [DLMF 24.8 Fourier series](https://dlmf.nist.gov/24.8), [25.6 integer zeta](https://dlmf.nist.gov/25.6), [25.2 Euler product](https://dlmf.nist.gov/25.2). No novelty claim for Hilbert projections, conjugation, Fourier/Bernoulli kernel or csc² product. Research contribution is the typed native combination, exact literal BBP seam, affine sign and Green compression discrimination.
- Independent bearings: direct finite address Green matrix vs Fourier aliases/sine-product; exact recurrence/Bernoulli calculation vs analytic tail bound; sign-algebra vs real measure geometry. Shared definitions are not independent witnesses to universal hypotheses.
