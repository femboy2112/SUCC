# PRINCIPIA APERTURAE CRITICAE
## Mean-killing Pascal contrast, signed Euler moment, and native Oily conductor sewing

2026-12-23. Additive research child of TRIANGULI PASCALIANI #1007,
remote head 0e6ce051a076cf819a2efb3cfc7e5ee375782c96,
tree 43e8bb50778aac7695b4677cc305d67704610b35.
Independent SUCC energy inequality remains OPEN. No nontrivial
zero positions used as construction inputs. External-status convention
in [RH_HANDOFF](../../../docs/RH_HANDOFF.md) retained; no external proof
imported or replayed. No merge, release, or historical source edits.

## 0. Live frontier and contract

Strongest faithful reading: construct a signed difference of lawful
adjacent Pascal apertures which removes the common chronological
mode without removing the arithmetic poles, keep the missing signed
history and any finite boundary terms, and derive a global cancellation
statement where justified. Do not confuse its first signed moment or
fine-scale cancellation with the critical quadratic target.

- [TP-01--05](../principia_trianguli_pascaliani/PASCAL.md): exact prefix
  GCD, divisor-birth tensor, original reciprocal finite-beta moments,
  proportional apertures, adjacent transfer, sublinear aperture defect.
- [CO-01--06](../principia_completionis_ordinalis/COMPLETION.md):
  complete LCM discrepancy, xi/Gamma/pole identity, energy growth
  and factorial normalization's eta blindness. Fake-six and matched
  reflection factors with explicit conductor difference remain.
- [BE-02/03](../principia_bernoulli_euler/BERNOULLI.md) and
  [FORMARUM](../principia_formarum_mobilium/MOBILIUM.md): preserve folded/transverse sectors and their signed
  complement; neither BBP Green theorem is identified with this
  separate prime L² form.
- [OILY beta source §3](../../2026-10-26/OILY_MACARONI_SOURCE_BRIDGE.md):
  original finite beta family, log moment and golden reference;
  actual BBP Gamma(2) limit is different.
- Live sister PR [#966 MANGOLDTIANAE](https://github.com/femboy2112/SUCC/pull/966),
  directly fetched at 0dbc701b573584945c75aeee614155e3e86c1479,
  tree db58a2e3a759ab46206f4a6b7875e1c3a63c26d0. Read its
  [manuscript](https://github.com/femboy2112/SUCC/blob/0dbc701b573584945c75aeee614155e3e86c1479/research/2026-12-17/principia_rigiditatis_mangoldtianae/MANUSCRIPT.md)
  §§1--3: Pascal LCM, genuine odd prime births, H_N bounding
  width and raw conductor K_N, literal carry recurrence; the paper
  explicitly does NOT infer ideal-angle cancellation from subgroup
  averaging. The present packet uses these exact source identities,
  not the projected trace as a surrogate for arithmetic energy.
- #966 also contains sister
  [DUALITATIS CAUSALIS DU-01/02](https://github.com/femboy2112/SUCC/blob/0dbc701b573584945c75aeee614155e3e86c1479/research/2026-12-17/principia_dualitatis_causalis/MANUSCRIPT.md),
  exact common Oily measure and virtual reservoir, Pascal flux and
  factorial decoder. We derive its finite truncation correction
  and test it with the original four rational poles.
- Remote main 58fc90ef24ef75d0dd070b023979db06a1524b5d inspected;
  not an ancestor of this stack. No unrelated consolidation merged.
  Sister sources are pinned read-only rather than copied onto main.

Classical inputs: [DLMF 25.2](https://dlmf.nist.gov/25.2) Laurent
expansion of zeta at 1, [25.4](https://dlmf.nist.gov/25.4) completion,
[25.16](https://dlmf.nist.gov/25.16) Chebyshev identities,
[5.12](https://dlmf.nist.gov/5.12) beta integral; classical PNT with
remainder O(x exp(-c sqrt(log x))) (e.g. Elkies,
[Math 259 notes](https://people.math.harvard.edu/~elkies/M259.02/pnt.pdf)).
Only symbolic classical inputs, no evaluations at known zero coordinates.
No novelty claim for these inputs or elementary identities.

## AC-01. Exact mean-killing transverse source [PROVED LOCAL]

Let psi(x)=log L_floor(x), R(x)=psi(x)-x for x>=1 and both zero
before 1. Use TP-04's S_r and R_r=sum_(m<=r) R(x/m).
For integer q>=2 define

    T_q(x)=R_1(x)-q(R_q(x)-R_(q-1)(x))
          =R(x)-qR(x/q).

In particular T_2=3R_1-2R_2; these are authentic adjacent
proportional Pascal apertures, not a manufactured independent pair.
For x>=q this is exactly log L_floor(x)-q log L_floor(x/q),
and there is no linear chronological term. Before q, the origin
contribution is -x on 1<=x<q compared with the raw contrast
psi(x)-q psi(x/q). Retain it: omitting it changes the zeroth
and first signed moments. Both full row histories and the
complete divisor-birth tensor remain available via TP-01/02.

For finite X>=1 the EXACT entire transform is

    U_q,X(s)=W_X(s)-q^(1-s)W_(X/q)(s),

where W_Y=0 for Y<1, and W_X is CO-03's finite transform
with the mandatory psi(X)X^(-s) endpoint.
Initially Re s>1, then meromorphic continuation,

    U_q(s)=(1-q^(1-s)) W(s),
    W(s)=-zeta'(s)/(s zeta(s))-1/(s-1).

The exact conductor-one completed formula is

    W(s)=-xi'(s)/(s xi(s))+1/s²-1/s-log(pi)/(2s)+Psi_G(s/2)/(2s),
    xi(s)=s(s-1)pi^(-s/2)Gamma(s/2)zeta(s)/2.

Multiply every term by 1-q^(1-s); no dropped Gamma, trivial
zero or pole contributions. Its zeros are on Re s=1, so the
chronological mean-killing factor cannot erase a nontrivial
zeta-zero pole in 0<Re s<1. At rho of multiplicity m, residue
is -m(1-q^(1-rho))/rho, absolute value >=
m(q^(1-Re rho)-1)/|rho|. No zero position is a construction mark.

For q=2, the factorial response C(x) of CO-05 is the sum over
m>=1 of the RAW contrast at x/m (finite at each x).
Thus factorial smoothing introduces a further zeta(s) factor
after this transverse contrast. It is this extra factor, not
the mean-killing q multiplier, that cancels the nontrivial
zero poles. The finite boundary origin is explicit in U_q;
the raw transform differs by integral_1^q x^(-s)dx.
Do not treat the prime-log response or signed energy as the
signed completed Weil form.

## AC-02. Unconditional signed cancellation and the Oily Euler jet [PROVED]

For X>=1 put Y=max(1,X/q). Changing variable u=x/q in the
second term gives the exact finite boundary identities

    integral_1^X T_q(x) dx/x² = integral_Y^X R(u) du/u²,       (1)
    integral_1^X T_q(x)log x dx/x²
       = integral_Y^X R(u)log u du/u²
          -log q integral_1^Y R(u) du/u².                     (2)

No positivity or oscillatory average is substituted. The classical
PNT R=o(x) makes (1) tend to zero for fixed q; the classical
quantitative PNT above guarantees absolute integrability of
R(x)(log x)^j/x² for every nonnegative integer j (put t=log x;
integral t^j exp(-c sqrt t) converges). It also pays the
shifted T_q integrals, so (2)'s boundary term vanishes.

Write zeta(s)=1/(s-1)+gamma+O(s-1), gamma Euler's constant.
Then W(1)=-1-gamma by its analytic formula, and the quantitative
PNT justifies reaching s=1 through the integral. Consequently

    integral_1^infty T_q(x) dx/x² = 0,
    integral_1^infty T_q(x)log x dx/x² = (1+gamma)log q.       (3)

This is an actual global SIGNED cancellation and signed first
jet, not a proof of the critical quadratic energy estimate.
It uses the already-classical PNT, not a new proof thereof.
Higher logarithmic moments are obtained by differentiating
U_q(s) at 1 from the right, using the same integrability;
not asserted separately as an energy result.

From authentic OILY finite beta law M_m(z), E log X_m=log m-H_m
-> -gamma. Thus the SAME classical finite part appears as

    (1/log q) integral T_q(x)log x dx/x² -1
         = gamma = -lim_m E log X_m.

The original reciprocal Pascal moments (TP-03) determine source
counts, and this signed chronological contrast exhibits their
Oily finite part. No golden root inserted into the prime source;
lambda-gamma depends on the declared golden reference and is
not the required transverse positivity. The finite probes certify
(1),(2) as INTERVAL overlap identities at several exact cutoffs,
not the numerical limit (3).

If a fake source adds weight w at integer d, R changes by
w 1_(x>=d), W(1) changes by w/d, and the first moment in (3)
changes by -w log(q)/d; zero signed moment survives.
The fake-six mark is detected by the exact finite prefix and
the signed first-moment amplitude. Two opposite mutations
w at d and -e w/d at e!=d can hide this single moment but
not the full source. Thus one calibrated moment alone does
not certify authenticity or RH. Matched reflection factors
from CO-06 continue to have their poles after the q contrast
because it is nonvanishing in the open strip.

## AC-03. Boundary-paid anti-causal inverse and critical coercivity [PROVED]

For 0<sigma<1 put

    E_sigma(X)=integral_1^X |R(x)|² x^(-1-2sigma)dx,
    A_q,sigma(X)=integral_1^X |T_q(x)|² x^(-1-2sigma)dx.

On each finite interval use f_sigma(t)=exp(-sigma*t)R(exp t),
zero for t<0. Then T_q is transported by I-b S_log q,
b=q^(1-sigma)>1. Unlike TP-04's contractive inverse, simply
using a backward Neumann series here is illegal (its coefficients
grow). The actual finite signed Gram identity is

    A_q,sigma(X)=E_sigma(X)+b² E_sigma(X/q)
       -2q integral_q^X R(x)R(x/q)x^(-1-2sigma)dx,            (4)

with zero terms for X<q. The cross term is signed and retained
(in log time it is -2b <f,Sf>). Do not subtract infinite norms.

The exact finite FUTURE inverse is

    R(x)=-sum_(j=1)^J q^(-j) T_q(q^j x)+q^(-J) R(q^J x).     (5)

The last term is the unknown future carry, not a lawful finite
measurement. PNT R=o(x) implies it tends to zero for every
fixed x. Quantitative PNT gives a uniform bound over any
fixed 1<=x<=X by C x exp(-c sqrt(log(q^J x))); in finite
weighted norm it is bounded by C exp(-c sqrt(J log q))
times (integral_1^X x^(1-2sigma)dx)^1/2. This is a valid
cutoff error only with that declared classical input. At
finite X, J evaluating q^J X requires those later marks;
no past-only oracle or freely reselected history is granted.

If A_q,sigma(infinity)<infinity, each term in (5) has
L² norm <=q^{j(sigma-1)} sqrt(A_q,sigma(infinity)) by
substitution. Their norms form a convergent geometric sum.
The resulting L² series agrees a.e. with the pointwise
PNT-selected limit (subsequence or absolute L² summation).
Conversely E_sigma finite makes T_q square-integrable by
triangle inequality and zero-origin shift. Thus in extended
real sense on this native PNT source,

    (q^(1-sigma)-1)^2 E_sigma(infinity)
       <= A_q,sigma(infinity)
       <= (1+q^(1-sigma))^2 E_sigma(infinity).                (6)

These constants are valid for 0<sigma<1; the lower bound is
obtained ONLY after paying the future boundary, not a finite
causal coercivity assertion. On finite X (4) and (5) are
the correct exact statements. At sigma>=1 this inverse
bound is not claimed; for sigma>=1 native R already has finite
energy by quantitative PNT (the sigma=1 integrability uses
the error, not a geometric inverse).

Since CO-04 established the RH-equivalent criterion, the
missing target is the square-integrability of this actual
mean-free signed transverse aperture for all 1/2<sigma<1.
The reduction is exact, not new information about the zeros.

Hostile model R(x)=a x on x>=1, zero before origin, a!=0:
T_q=0 for x>=q, finite A for every sigma, yet E diverges
for sigma<=1. Same for R=x g(log_q x) with nonzero bounded
periodic g. This proves why the future boundary/chronological
mean cannot be silently thrown away. Two incommensurable
dilations still share the linear mode. Native PNT excludes
these models without assuming RH.

## AC-04. Sister #966: exact transverse *damping-envelope* ratio [PROVED]

Let psi_o(x)=psi(x)-floor(log_2 x)log 2 for x>=1;
R_o=psi_o-x, zero at preorigin. Then R-R_o=O(log(2x)),
a fully known square-integrable complement at EVERY sigma>0.
The same is true of its q contrasts by triangle inequality.
No prime 2 rail is illicitly removed from the energy.

The directly inspected #966 native conductor is
H_N=lcm(3,odd(L_(2N-1))), for N>=1; for N>=2 it is
odd(L_(2N-1)). The prime-depth innovations and Farhi identity
are the same source as TP-01 (not an independently sampled
prime process). The sister raw common denominator carrier
K_N=odd(L_(8N-3)) contains the actual literal BBP U_N
denominator, and H_N divides K_N. We use the literal forces
r_N and U_0=0,U_N=16 U_(N-1)+r_N. Define
C_N=floor(H_N U_N)/H_N, c_N=H_N(U_N-C_N), width D_N=1/H_N.
Then 0<=c_N<1, and for N>=2,

    c_N={16 (H_N/H_(N-1)) c_(N-1)+H_N r_N},
    0<=U_N-C_N<D_N.

Both the actual normalized sawtooth and the width are recorded.
This does not infer literal BBP phase convergence from width
damping. The raw denominator is a sufficient lattice, not
necessarily the exact reduced denominator.

For N>=2 let x=4N-1 (so floor(x/2)=2N-1). Then

    A_N=log(H_(2N)/H_N²)
       =log(D_N²/D_(2N))
       =R_o(x)-2R_o(x/2),

    T_2(4N-1)=A_N+(2-floor(log_2(4N-1)))log 2.               (7)

The second identity is exact, including the dyadic carry,
since floor log2(x/2)=floor log2 x-1. This relates the two
actual Oily reconstruction envelopes, not their normalized
sawtooth phases. H_N appears in the native sister packet;
the genuine odd rail has no missing prime labels.

On each cell from 4N-1 to 4N+3 the raw T_2 changes by at most
a fixed number of prime-power log jumps, O(log(2N)).
Thus the difference between T_2 and the step reading in (7)
is in weighted L² for sigma>0. The weight on the cell is
uniformly comparable to N^(-1-2sigma); initial finite region
contributes finitely. Together with (6),

    RH iff for every 1/2<sigma<1,
         sum_(N>=2) |log(H_(2N)/H_N²)|²/N^(1+2sigma)<infty.  (8)

This is a criterion expressed entirely in the ACTUAL sister
source lattice, not an inference that its shrinking widths
individually are enough. Those widths already shrink
unconditionally. Their signed two-scale ratio is the
distinct observable carrying the unsolved discrepancy.

There is an actual signed cancellation on each dyadic ladder,
without assuming RH. For any fixed N>=2 and finite J,

    sum_(j=0)^(J-1) 2^(-j-1) A_(2^j N)
       =2^(-J) log H_(2^J N)-log H_N.

This is exact telescoping; the PNT gives the signed limit
2N-log H_N, including the constant shift x=2M-1.
Quantitative PNT plus the known dyadic rail ensures absolute
summability of the series at any fixed N, since
2^-j A_(2^j N)=O_N(exp(-c' sqrt(j+1))) plus O_N(j 2^-j).
No uniform square-sum across all N follows. The receipts
check the exact exponentiated finite product with integer/
rational arithmetic as well as the full BBP carry recurrence.

## AC-05. Unconditional short-scale energy discharge [PROVED]

For fixed q>=2 and x>=q, T_q is a step function with actual
prime-power jumps from psi(x) and q psi(x/q).
On every integer square-root aperture I_j=[j²,(j+1)²),
j²>=q, let t_j=T_q(j²). At any x in I_j,

    |T_q(x)-t_j| <= (4j+2+q) log((j+1)²).

Indeed each increment psi(v)-psi(u) over v>=u>=1 is a sum
over at most floor(v)-floor(u) <= v-u+1 integers,
each Lambda(n)<=log v. For the first term with integer origin
j², count <=2j+1; for the second multiply the floor
difference by q, <=2j+1+q. All initial cells are finite.
Hence for sigma>1/2

    integral_1^infty |T_q(x)-t_floor(sqrt x)|²
                        x^(-1-2sigma) dx < infinity.        (9)

The cofinal error tail from Y>=q+1 is bounded by
O_(q,sigma)(Y^(1-2sigma) log²(2Y)), by integrating
x^(-2sigma) log²(2x). The constant can be taken from the
explicit cell bound; no statistical prime-square-root law
is assumed. This unconditionally discharges the short-scale
component, with a genuinely critical-plus-epsilon summable
error. It does NOT bound the remaining coherent block means.

More canonically for finite cutoff project T_q onto weighted
cell constants in L²(x^(-1-2sigma)dx), using the mean on
each full cell or the final partial cell. By the exact
conditional-projection identity the residual has zero
weighted mean on each cell and

    A_q,sigma(X)=||projected T_q||²+||residual||².

The residual is no larger than the sample-based error (9),
so it is uniformly bounded and cofinally convergent, with the
same summable tail on full cells. This is the genuinely
unconditional within-cell transverse cancellation; it is
a scalar chronology analogue of the prior sister fold/detail
split, not a Weil or BBP Green identity.

Equivalently the missing RH criterion reduces to the sparse
square-index series

    sum_j |T_q(j²)|² j^(-1-4sigma)<infinity

for every 1/2<sigma<1. Because the sample residual is paid,
the weighted norm of the sample step equals the sum with cell
mass int_(j²)^{(j+1)²} x^(-1-2sigma)dx comparable to
j^(-1-4sigma). The finitely many initial cells and the
future boundary (6) are retained. No assertion of statistical
independence of these coarse samples is made. This is an
actual scale reduction, not a solution of the coherent sum.

## AC-06. Sister DU: finite Oily virtual flux with the full unknown carry [PROVED]

DU-01 has positive source mu (pushforward under x=t^8 of
P(t)dt, P=4-2t³-t⁴-t⁵). Its moments m_l=r(l+1), and
nu=mu/(16-x). Define the FINITE virtual law

    dnu_J=(sum_(j=1)^J 16^-j x^(j-1)) dmu,
    T_(n,J)=int x^n dnu_J=sum_(j=1)^J 16^-j r(n+j).

Then precisely

    (16-x)dnu_J=(1-(x/16)^J)dmu.

For B_(L,k) Bernstein cells write A_(L,k)=int B dmu,
V^J_(L,k)=int B dnu_J. Degree coarsening and the DU flux give

    A_(L,k)=16 (L+1-k)/(L+1) V^J_(L+1,k)
           +15 (k+1)/(L+1) V^J_(L+1,k+1)+E^J_(L,k),

where the actual omitted flux is

    E^J_(L,k)=16^-J int x^J B_(L,k)(x) dmu,
    0<E^J_(L,k)<=16^-J A_(L,k).

Proof: multiply the ordinary Bernstein identity by 16 and
subtract x B_(L,k); the forgotten term is precisely the
finite geometric remainder above. Every integral here is
a finite signed binomial difference of the literal four
rational forces; the positivity is on the aggregate measure.
The exact receipt retains the two virtual terms and residual
per cell, plus the four signed force source. Replacing J by
infinity is not a finite measurement and must not erase the
upper spectral or chronological complement.
This exponential bound is a genuine source reconstruction
error, not evidence of arithmetic T_q quadratic cancellation,
consistent with sister #966's explicit literal-embedding caveat.

## AC-07. Frontier, adversarial gates and next lamp

Primary object: complete Pascal prime birth tensor and authentic
signed mean-killing T_q, with sister H_N reconstruction width
as a separate exact observable. Outcome needed: the coarse
square-index quadratic series in AC-05 for every critical-plus
half-density sigma. The mean-zero signed law (3), exact reciprocal
Oily moment, pole visibility (AC-01), paid fine energy (AC-05)
and exponential virtual carry (AC-06) do NOT supply it.

Dependency-cut instruments: (1) signed aperture Mellin jet and
actual boundary telescoping (chosen; disclosed global signed law,
not quadratic proof); (2) future inverse and common mean
counterexample (different failure mode from TP's past-only
invertible sum); (3) odd-conductor width and sparse square-scale
coarse reconstruction (sister source, reduces fine sector);
(4) prior completed Weil pin (distinct form, no identification).
Smallest discriminating probes: exact signed finite endpoint
identity, known fake-six and balanced finite mutations, preserve
origin, correlated prime-only reweight and matched non-Euler
reflection factor (CO-06), linear/log-periodic mode, literal vs
projected sister conductor. Fail = any identity, interval
enclosure or source check fails. Overlapping enclosures are
not evidence of global cancellation. True cofinal bound must
control the coarse component without using RH as input.
Future raw source tail remains unmeasured, while the quantified
PNT carry and DU finite flux are paid under their own types.
RH PROVED BY THIS PACKET: NO.
