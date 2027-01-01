# PRINCIPIA HOLOGRAPHIAE ARITHMETICAE

## Native arithmetic boundary reconstruction and observer-relative origin transport

2026-12-28 — fifteenth Talisman round; continuation of AE-01–07 (#1179).
Leah's hypothesis: inherited origin can remain resonant in the carrier
after it passes beyond the distinctions of an advancing finite observer.
We distinguish full boundary reconstruction, quotient reconstruction,
and the actual observable product. The last requires a quantitative
estimate, not an assertion that information vanishes. OT-08 OPEN.

### HA-01 — The Bernoulli–zeta boundary of the integer J functional (PROVED)

Use the RC typed additive encoding, i.e. the locally finite integer
carrier with weights and a declared evaluation, not the scalar equality
J times literal zero. For a >= 0 and s>0 put

    J_a(s) = sum_{j>=a} exp(-sj) = exp(-as)/(1-exp(-s)),
    s J_a(s) = s exp((1-a)s)/(exp(s)-1)
             = sum_{r>=0} B_r(1-a) s^r/r!.

This is the exponential realization of the unit suffix J*0 (a integer);
extend the boundary evaluation to real a>0 in the analytic expression.
Reflection by replacing s by -s gives B_r(1-a)=(-1)^r B_r(a).
For a>0 and Re z>1, integration of exp(-(a+j)s) against
s^(z-1) gives Gamma(z) zeta(z,a). Split the integral at 1;
subtract the convergent local Laurent series to any finite order
and continue the remaining integral. At z=-k the corresponding
coefficient B_{k+1}(1-a)/(k+1)! contributes the simple pole;
Gamma(z) has residue (-1)^k/k! from Gamma(z+1)=z Gamma(z)
and Gamma(1)=1. Dividing gives

    boundary_k(a) = zeta(-k,a) = -B_{k+1}(a)/(k+1).

At a=0 the same polynomial is the formal inclusive-zero boundary,
not a literal Hurwitz zeta at a forbidden argument. The generating
series gives B_r(x+1)-B_r(x)=r x^(r-1); telescope, with 0^0=1:

    sum_{a<=j<b} j^k = boundary_k(a)-boundary_k(b).

Thus a finite interval is a difference of two boundary evaluations.
No assignment of an ordinary value to a divergent positive sum,
no identification with the Euler product, and no assumption that
negative zeta values alone encode arbitrary marked histories.
RL Bernoulli Green trace and IR Euler–Mascheroni balanced pole seam
are compatible but distinct evaluators.

### HA-02 — Complete marked boundary, cut naturality and Gamma transport (PROVED)

The object is a known finite interval of h labels, with signed rational
weights w_j. Its germ F(s)=sum_j w_j exp(-sj) has derivatives
(-1)^k F^(k)(0)=m_k=sum_j w_j j^k. In the binomial basis

    beta_k=sum_{j>=k} binom(j,k)w_j,
    w_j=sum_{k>=j} (-1)^(k-j)binom(k,j) beta_k.

The basis transform from the first h power moments is invertible
(triangular polynomial basis, nonzero diagonal 1/k!); inversion
follows from binom(l,k)binom(k,j)=binom(l,j)binom(l-j,k-j).
Equivalently the boundary map is an isomorphism of finite rational
vector spaces; degree d truncation is the universal linear quotient
by its kernel, with rank min(d+1,h). Vandermonde independence proves
rank. Distinct finite supports or unknown extents require a different
identification problem. This is an operational finite report, not
a physical holographic entropy theorem.

Translation by q acts by

    m'_k=sum_{r<=k} binom(k,r) q^(k-r) m_r.

The maps compose by the binomial theorem. Restriction needs the
paid removed interval, not simply the retained moments. Actual RC
Gamma lift is U_{n+1}=16 U_n+r(n+1), with four separate signed
lanes in monomial indexing r_l(n)=c_l/(8n+a_l+1) so
r(n+1)=sum_l r_l(n). With w_(j,l)=16^(-j-1)r_l(n+j),

    U_{n+h}=16^h(U_n+sum_l m_(0,l)).
    m_new(k,l)=16^c sum_{r<=k}binom(k,r)(-c)^(k-r)
                        (m_(r,l)-m_prefix(r,l)), 0<=c<=h.

The restricted tail is then rebased by -c. Conversely invert the
translation and add the prefix; the scaling composes at successive
cuts, giving the paid cut groupoid and its linear moment functor.
Concatenation uses the same weighted translation, exact cocycle law.
The complete four-lane report therefore recovers the unwrapped
entry from the actual endpoint by subtracting the bridge and dividing
by 16^h. Keep primary residues, complementary carry, winding,
initial impulse and every signed lane. A finite report plus a
wrapped endpoint need not recover the unwrapped origin. HA-01
supplies the unweighted moment kernels, not an assumption all marks
are unit weights.

### HA-03 — Exact native boundary fiber and radix blindness (PROVED)

At a finite Talisman conductor D=QL, Q odd, take a compatible
primary residue r in [0,Q), and unknown raw entry residue
z=r+Qj, 0<=j<L. The paid h-step lift has endpoint
y=(16^h z+F) mod D, F the EXACT scaled integer forcing.
Let g=gcd(16^h,L). The endpoint image is a lattice modulo D of
stride Qg and least representative c=(16^h r+F) mod Qg.
Each point has exactly g preimages. For a depth-d raw radix word
M=16^d and bin w in [0,M), endpoints lie in

    lo=ceil(wD/M), hi=ceil((w+1)D/M) (exclusive).
    count=g*(floor((hi-1-c)/(Qg))-floor((lo-1-c)/(Qg))).
    |count-L/M|<=g.

Proof: solve the linear congruence on Z/L, then count lattice points;
the half-open bin may be empty. Thus exact phase and exact word
are different reports. Native four-tap forcing has odd denominator:
the two even taps combine as
-2/(8n+4)-1/(8n+6)=-(3n+2)/((2n+1)(4n+3)).
With the two remaining odd taps, its reduced denominator is odd;
the historical conductor and odd primary clocks retain odd D.
Consequently g=1, so exact phase recovers the origin **residue**
on that finite conductor, even though a depth-d word can hide roughly
L/M candidates. This proves neither a posterior probability nor a
selected escape law. Integer winding needs the unwrapped lift,
and completed words require actual RC/MT tail and thresholds,
not the raw word formula. Declared primary labels and any collision
are carried, no projection reinterpreted as CRT independence.

### HA-04 — Hidden historical carry persists, and may reappear (PROVED / REFUTATION)

For d>=0, the signed Prouhet history w_j=(-1)^popcount(j) for
0<=j<2^(d+1) has

    sum_j w_j exp(-sj)=prod_{i=0}^d (1-exp(-2^i s)).

The zero at s=0 has order exactly d+1. All reported moments
through d vanish; the next does not. Yet its base-16 positional sum
sum_j 16^(H-1-j)w_j=16^(H-1)prod_i(1-16^(-2^i)) is nonzero,
H=2^(d+1). This is a signed synthetic J control, not actual BBP
forcing. Against the zero history, finite quotient agreement
does not imply arithmetic agreement or immunity to later measurement.

Worse, take unit phases w=z equal to those signs on one such block.
Both are invisible to the polynomial report, but wz=1 at every
label. The implication "both disappear from the observer => product
disappears" is REFUTED. The product can down-convert a hidden
frequency. It is not legitimate to replace P(wz) by Pw Pz for an
arbitrary linear projection. The correct global formula, with
normalized complex inner product, linear in its first argument, is

    mean(wz)=<Pw,P conjugate(z)>+
             <(I-P)w,(I-P)conjugate(z)>,

for a real orthogonal projection P. Preserve both terms.

### HA-05 — Observer boundary aligned with the authentic birth field (PROVED)

Use AE/RC T(x) = integral_0^1 y^(8x) P(y)/(16-y^8) dy,
e(v)=exp(2 pi i v). Here P is the original BBP numerator polynomial,
not the projection. On chronological starts n=B,...,B+N-1,
1<=N<=B, common local age t and raw inherited phase w_k(n)
=e(k 16^t U_n), relative birth phase z_k(n)=e(k16^t T(n)),
the exact completed phase is their product. Actual amplitude
A_k=mean(w_k z_k). All inputs refer to one paid native continuation,
not independently sampled clocks.

Declare the following *particular* finite observer: partition starts
into length ell blocks (pay last partial block), keep power moments
through degree two of each complex phase. On a block of l starts,
q=min(3,l), report m_a=sum_{j<l} j^a phase(j) for 0<=a<q.
The exact Gram matrix is the HA-01 boundary difference

    G_ab=boundary_(a+b)(0)-boundary_(a+b)(l).

Vandermonde rank makes G positive definite. Orthogonal projection
P_ell onto local polynomials is recovered from m as G^(-1)m.
Across contiguous blocks rank R=sum_blocks min(3,l). The projection
energy is (1/N) sum m*G^(-1)m. All kernel energy is separately
retained via Pythagoras. This report is a declared bounded
resolution instrument, not the only allowable observer or its
assumed free computational power. Its kernel is exactly the
indistinguishability space for this linear report.

There is a native reason the hidden product can be controlled:
the birth phase is smooth. RC positive integrand obeys
0<=P(y)/(16-y^8)<=1-y<=-log y. Differentiation under the integral
for x>=B gives, for all m>=0,

    |T^(m)(x)|<=8^m (m+1)!/(8x+1)^(m+2)
              <=(m+1)!/(64 B^(m+2)).

Using 2 pi<8, C=16^t/B^2 and a=kC, the chain rule gives

    |z_k'''(x)| <= (3a+9a^2/16+a^3/64)/B^3.

Taylor approximation at the first chronological label on each block,
and optimality of the orthogonal projection, yield

    ||(I-P_ell)z_k||^2 <= D_k
      = min(1, [(ell-1)^3 (3a+9a^2/16+a^3/64)/(6B^3)]^2).

A common bound is valid for the shorter last block. Norms are
normalized by N. Set H_k=||P_ell w_k||^2 and G_k=||P_ell z_k||^2.
Conjugation commutes with P_ell. HA-04, triangle and
Cauchy–Schwarz give

    |A_k| <= sqrt(H_k G_k)+sqrt((1-H_k)(1-G_k)),
    |A_k|^2 <= 2[H_k G_k+(1-H_k)(1-G_k)]
             <= 2 H_k+2 D_k.

This is an observable-pressure separation inequality, not an
assumption of decoherence. Large hidden inherited energy may survive
while contributing negligibly to this product whenever the birth
phase lies close to the observer's report space and H_k is small.
It also allows large authentic H_k or rapidly varying birth phases
to sustain coherence. In particular finite memory alone is not
a guarantee that the corridor escapes observation.

### HA-06 — Growing-aperture rigidity and the remaining selected gate

Take comparable N~B and K~B^(2/5) (the parent aperture scale),
t=floor((41/20)log_16 B), ell=floor(B^(9/20)).
Then C~B^(1/20), max a=O(B^(9/20)), ell=o(B). Sum the Taylor
bounds: the squared factor ell^6/B^6=O(B^(-33/10)),
and sum (a+a^2+a^3)^2=O(C^6 K^7)=O(B^(31/10))
for large B. Thus sum_{k<=K} D_k=O(B^(-1/5)).
We obtain the unconditional inequality

    sum_{k<=K}|A_k|^2 <= 2 sum_{k<=K} H_k + O(B^(-1/5)).

This is an alternative sufficient gate for AE/RC/CP OT-08:

    (HA-R) sum_{k<=K} ||P_ell e(k16^t U_n)||^2 <= M^{o(1)}

with prescribed CP radix aperture M~K and authentic fixed source,
uniform on parent-admissible comparable paid windows. HA-R OPEN.
The sufficient raw/completed Fourier criterion of RC-06 is used,
not replaced by a claim that moments alone prove normality.
The chronological shift t=O(log B) costs at most 2t/N per
unit amplitude when aligning a fixed window, hence squared
summed debt O(B^(-8/5)log^2 B); RC's prior squared completion
debt O(B^(-14/5)) remains paid if transitioning to raw Fourier.
Terminal Gamma/MT cut marks and every unmatched endpoint stay
in the ledger.

There is an exact dual comparator. For distinct primary labels b_n
mod Q, twist the same unit weights w_k by e(s b_n/Q).
Over s in the full primary dual, character orthogonality makes
the covariance the identity. Hence

    (1/Q) sum_s ||P_ell(w_k e(s b_n/Q))||^2 = R/N.

If labels collide, covariance is a direct sum of rank-one
unit-weight blocks with operator norm max fiber multiplicity m.
The average is <=min(1,mR/N). With distinct labels, the same twist
used for all k has average sum H_k=KR/N=O(B^(-1/20)).
Markov bounds the fraction of twists with total report energy
larger than a declared threshold. This shows a finite rank
resolution law, independent of any random-phase assumption.
It DOES NOT select s=0. The zero twist may be exceptional;
AE's finite same-force wrong-entry lock and HA-04 provide controls.
It would be circular to infer authentic HA-R from the full dual
average or the bound on rank, or to treat finite resolution as
an independently derived resource law.

### HA-07 — Certified finite observer reports (PROVED calibration, OBSERVED controls)

The IR rational phase table supplies a calibrated component error;
AE interval quantization adds <=8k err to each component. Hence
the normalized vector error is <=eta=2 eps. Contractivity implies
a squared projection norm error at most eta(2+eta), since the
true unit phase has norm 1. Exact rational Gram inverses then
give rigorous energy intervals, clipping only to [0,1] for each
unit harmonic. Preserve full moment vectors, coefficients, residual
bounds, actual completed and relative energies, all native raw
and tail marks. Use both upper and lower projection estimates
in HA-05; independently bracket the actual phase energy. The
certificate checks only compatibility of the bounds (a lower
actual value must not exceed the upper rigorous estimate).

The probe uses fresh pure scales and native windows, explicit
Prouhet/product controls, even conductor countermodels and
same-forcing origin and seam adversaries. See VALIDATION.md and
RECEIPT.json. The compact digest is reproducible, not itself an
inverse boundary; --full is the explicit raw-mark output path.
No finite experiment closes HA-R.

## Verdict and next falsification

The finite observer's reported origin is a quotient of a fully
recoverable marked finite boundary. It can cease to distinguish
nonzero histories with exact arithmetic memory. But disappearance
of two separate reports does not imply disappearance of their
product. Smooth native birth transport makes this distinction
quantitative and reduces pressure control to authentic projected
origin energy. The next decisive probe is a source-conditioned
polynomial-moment estimate uniform in the same paid chronological
windows, or a constructive sequence of authentic violating
windows; compare against explicit wrong-entry lock and complete
dual trace before attempting promotion. No proof of pi normality,
no observer-independent decoherence claim, no physical holographic
principle asserted.
