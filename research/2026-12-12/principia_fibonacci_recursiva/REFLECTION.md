# PRINCIPIA REFLECTIONIS — the semantic orientation bit, self-dual arithmetic square and completed zeta

2026-12-12 (America/New_York). Additive continuation of FR-01–11 on draft PR #916, pinned predecessor e2ffad6c5020b9d6301bf5713f791a0b96f76a44, Main XXIX 4f36fefefd779962d8dd1f76a36e103bd8972408. Author cue: derive the coupling of the recursive natural Dirichlet sum and cyclotomic Gamma, with s <-> 1-s as "1 semantic bit of information."

## Passport, acceptance boundary and provenance

Read AGENTS.md and FR-09 in GAMMA_TRANSPORT.md, the earlier TATE_CENTRAL_REFLECTION_DIODE.md (TRD-03,04), docs/principia/SOURCE_PASSPORT.md; inherited FR-01's natural tree and FR-05's Cassini mode transport, with their existing proofs. No edits to canonical source data, old theorem IDs, archival files, main, siblings or workflows. The target is a *constructive recovery of the known completed zeta*, not a new discovery of the functional equation, or an RH proof. Classical Fourier/Gaussian/Mellin and Euler-product ingredients are standard. Known-result recovery references, checked in this round: NIST DLMF 20.10.2 (theta Mellin transform, https://dlmf.nist.gov/20.10.E2), 25.4.3–4 (xi definition and reflection, https://dlmf.nist.gov/25.4), 25.2.4 (Laurent expansion, https://dlmf.nist.gov/25.2.E4). The finite square construction below derives the theta transformation without assuming it, Poisson summation or zeta reflection. The normalization is selected within a specified Gaussian and lattice family, not deduced from all possible arithmetic without premises. Previous Tate work already used the actual completed zeta; this packet supplies a finite, cofinal Fourier construction tied to FR's denominators and makes the orientation quotient and source firewall explicit. Mathematical priority of this assembly is UNVERIFIED. No physical quantum/gravity inference or nontrivial-zero input.

## FR-12 — the orientation bit is a precise quotient, not a sufficient source law (PROVED LOCAL)

Set z=s-1/2 and u=z². The reflection involution R:s->1-s sends z->-z, so u is a complete invariant of its two-point orbits (singleton at z=0). Given u!=0 and a local square-root section, one bit chooses the lift z=+/-sqrt(u). There is no globally continuous choice on the punctured complex plane: winding u once around zero exchanges lifts. This is a cardinality/covering statement, not an assertion that a selected distribution carries one bit of Shannon entropy; conditional entropy reaches log 2 only for equal orientation probabilities. At the fixed point no bit is needed. If an entire function xi satisfies the reflection, its centered Taylor series contains only even powers and hence xi(s)=X((s-1/2)²) for an entire X. The quotient does not by itself prescribe X or its zeros.

For the reciprocal clock define Bf(t)=t^-1/2 f(1/t), t>0. Then B²=I, and the Mellin transform M_s(f)=∫ f(t)t^(s/2)dt/t obeys M_s(Bf)=M_(1-s)(f) where both integrals converge, by u=1/t. Thus the reciprocal orientation is a two-element action, while the half-density is additional quantitative structure. In the centered coordinate x=(log t)/2, e^(x/2)f(e^(2x)) transforms by x->-x. The theta kernel itself has nonintegrable ends, so one cannot apply this formal Mellin calculation before accounting for the zero mode. FR-15 below retains both boundary poles.

## FR-13 — the square is Fourier-self-dual; the Fibonacci turn lifts to a quaternion group (PROVED LOCAL)

Let q>=2, N=q², G=Z/N, and normalize the Fourier transform F by F|n>=q^-1 Σ_(k mod N) exp(-2π i nk/N)|k>. Orthogonality of finite roots gives F†F=I, F²=J with J|n>=|-n>, and F⁴=I. The subgroup H=qZ/N of size q has annihilator H^perp=H: exp(-2π i (qj)k/N)=1 for every j iff q|k. Thus F1_H=1_H, or equivalently F|C>=|C> for |C>=q^-1/2 Σ_j|qj>. In a cyclic group of size N, the annihilator of a subgroup of size q has size N/q; self-annihilation requires N=q². This specifies one-dimensional arithmetic square geometry, not a physical area law.

For any vector f the exact finite identity is

    Σ_(j mod q) f(qj)=Σ_(l mod q) (F f)(ql).

Both sides are the pairing with the self-dual comb. This works for any q, not only Fibonacci.

**Lift of the previous quarter-turn.** In FR-05, p=F_j, q=F_(j+1) with j even; r0=-p^-1 mod q satisfies r0²=-1 mod q. Restrict to odd q (infinitely many j even by Fibonacci parity period 3). Since gcd(2r0,q)=1, there is exactly one lift r=r0+q k mod q², with

    k=-[(r0²+1)/q] (2r0)^-1 mod q,

for the canonical integer r0. Direct expansion gives r²=-1 mod q² and r^-1=-r. If q is even, no root of -1 modulo q² exists because a square mod 4 is 0 or 1. Do not assert the lift at those apertures.

Let P_r|n>=|rn mod N>. It restricts to the FR-05 action on H (r qh=q(r0 h mod q)). Direct Fourier matrix entries give F P_r=P_(r^-1) F. Thus

    F²=P_r²=J,   F P_r=J P_r F.

J is central and J²=I. For odd q>2 this realizes the quaternion group Q8 faithfully: J!=I, the four permutations P_r^a are distinct, and no F P_r^a is a permutation (all its matrix entries have nonzero modulus 1/q). On J=+I sector F,P_r are commuting involutions; on J=-I they anticommute and both square to -I. Both preserve the comb; P_r need not preserve a chosen Gaussian sample at fixed q. The lifted quarter-turn and F² have the same central reflection on the finite carrier. The *Mellin* reflection is instead the inversion of a scale clock with its half-density, proved by taking the even Gaussian limit below; it is not the J=-1 eigenspace or a claim that F=P_r. The quaternion representation is an exact mathematical operator algebra, not physical spin/entanglement. A non-Fibonacci q such as 17 also admits a root of -1, so the construction is not unique to Fibonacci. Fibonacci supplies a native cofinal subsequence and the actual FR-05 restriction.

## FR-14 — derive the theta inversion from the finite square, with controlled Fourier limit (PROVED LOCAL; classical Poisson theorem recovered)

For real t>0 define the q-periodic smooth function

    g_q(t;x)=exp[-t q² sin²(π x/q)/π].

Sample f_q(t;n)=g_q(t;n/q), n mod N. In the centered representative range |x|<=q/2, sin(π|x|/q)>=2|x|/q gives

    0<g_q(t;x)<=exp(-4t x²/π).

Pointwise on bounded x, g_q(t;x)->exp(-π t x²). Define the primal finite heat trace A_q(t)=Σ_(j mod q) g_q(t;j). Dominated convergence over centered integer representatives gives A_q(t)->theta(t)=Σ_(n in Z) exp(-π t n²). Precisely, if S is cyclic successor on G, the eigenvalues of L=2I-S-S† are 4 sin²(π n/N). The generator q² L/(4π), restricted to the span of Fourier characters n=qj, has the eigenvalues in A_q. This is the chosen positive spectral scale; no physical units inferred.

For fixed integer l, the finite Fourier coefficient on the reciprocal subgroup is

    (F f_q)(ql)=(1/q) Σ_(n mod N) g_q(t;n/q) exp(-2π i l n/q).

On the expanding centered interval it is a mesh-1/q Riemann sum converging to the Fourier integral of exp(-π t x²) at l. Justification: uniform convergence on compact x plus Gaussian tail domination for the samples; the tail is bounded by the integral of a decreasing Gaussian plus one mesh term. The Fourier Gaussian integral can be derived without Poisson: differentiating in l and integrating by parts gives I'(l)=-2π l I(l)/t, I(0)=t^-1/2 (standard Gaussian integral via polar coordinates). Hence the coefficient limit is t^-1/2 exp(-π l²/t).

Passing the limit through the growing reciprocal subgroup requires a uniform summable bound; fixed-mode convergence alone is not enough. Set h=1/q. The first two x-derivatives of g_q on the centered interval obey

    |g'_q| <= 2πt |x| exp(-4t x²/π),
    |g''_q| <= [(2πt)² x²+2πt] exp(-4t x²/π).

Integrating the second over a period gives ||g''_q||_1 <= C_t, with c=4t/π and C_t=(2πt)² sqrt(π)/(2c^(3/2))+2πt sqrt(π/c). By two finite differences and periodicity, Σ_(n mod N)|Δ² f_q(n)|<=h ||g''_q||_1 (write the second difference as a double integral, use that the h-intervals tile one period). In the Fourier basis Δ² contributes a factor of absolute value |1-exp(2π i l/q)|². For nonzero centered l, this is at least 16l²/q². Therefore

    |(F f_q)(ql)| <= C_t/(16 l²).

The l=0 coefficient is uniformly bounded by the Gaussian sum/integral comparison. These bounds are uniform in t on compact positive intervals. Extend coefficients by zero off the centered q range and use dominated convergence. The exact finite comb identity FR-13 now yields

    theta(t)=t^-1/2 theta(1/t).

This is the classical Jacobi theta inversion obtained from the finite arithmetic square, not assumed as an external functional equation. Finite A_q itself is NOT invariant under reciprocal scale with this factor: as t->0 it tends to q, whereas t^-1/2 A_q(1/t) is unbounded. The finite exact law concerns F f_q, not replacing it by a finite t-reciprocal trace.

The coefficient π is calibrated: for the family theta_a(t)=Σ exp(-a t n²), the same Gaussian Fourier argument gives theta_a(t)=sqrt(π/(a t)) theta_(π²/a)(1/t). Keeping the unit integer lattice, Fourier character exp(-2π i xy) and requiring scalar inversion with prefactor t^-1/2 forces a=π (compare t->0). Thus the normalization is forced within the one-parameter Gaussian family by the chosen unit Fourier lattice; it is not selected from arbitrary kernels by a single semantic bit. In d dimensions with a self-dual lattice and product Gaussian, the weight becomes t^-d/2 and the Mellin reflection becomes s->d-s, another control on why the fixed point here is 1/2.

## FR-15 — native coupling of Gamma and the natural Dirichlet sum; the two boundary terms (PROVED LOCAL; classical zeta FE recovered)

For Re s>1, absolute convergence justifies integrating the nonconstant heat modes:

    Lambda(s)=(1/2)∫_0^∞ (theta(t)-1)t^(s/2) dt/t
             =π^-s/2 Gamma(s/2) Σ_(n>=1)n^-s.

Indeed each integral is (π n²)^-s/2 Gamma(s/2) by the substitution u=π n²t and the ordinary Gamma integral. This couples Gamma and zeta by a *single heat spectrum*, not by fitting unrelated analytic factors. The positive integer sum is exactly FR-01's anchored natural tree: ζ(s)=1+Σ_(finite words from 2) n_w^-s. The same ordered Gamma function is recovered by FR-09's half-root product (with argument s/2). In the absolute convergence domain it also equals the original Euler product by prime factorization, without raw prime reflection product continuation or replacing the source by a different Dirichlet series. No zero information is used.

For finite A_q, write a_q(n)=q² sin²(π n/q)/π, and d_q(n)=sqrt(a_q(n)/π)=(q/π)|sin(π n/q)|. For Re s>0,

    (1/2)∫_0^∞(A_q(t)-1)t^(s/2)dt/t
      =π^-s/2 Gamma(s/2) Z_q(s),    Z_q(s)=(1/2)Σ_(n mod q, n!=0) d_q(n)^-s.

For Re s>1, d_q(n)>=2|n|/π in centered representatives, so Z_q(s)->ζ(s) locally uniformly, and FR-09 permits replacing Gamma(s/2) by the cofinal ordered half-root product in this limit. An even q has a single Nyquist endpoint, not a double-counted pair. This finite spectral sum is not the literal finite tree sum; both recover the same genuine natural spectrum in the limit. For fixed Re s=σ>1, |d_q(n)-|n||<=π²|n|³/(6q²); derivative comparison and the missing tail give errors O_s(q^(1-σ)) for 1<σ<3, O_s(q^-2 log q) at σ=3, O_s(q^-2) for σ>3. Uniform versions use the minimum real part on compact sets. Thus Gamma has an independently available ordered-root approximation, while its occurrence in the Mellin transform is fixed by the native heat eigenvalues.

Now split the continuum integral at t=1. On (0,1) apply the derived inversion and subtract the original unit vacuum:

    theta(t)-1=t^-1/2(theta(1/t)-1)+t^-1/2-1.

Change t->1/t in the first term. The last two terms integrate (initially Re s>1) to 1/(s-1)-1/s. Therefore

    Lambda(s)=1/(s-1)-1/s
       +(1/2)∫_1^∞ (theta(t)-1)[t^(s/2)+t^((1-s)/2)]dt/t.

The remaining integral is entire by exponential decay at infinity on any compact s-domain. This is the meromorphic continuation, with residues +1 at s=1 and -1 at s=0, and Lambda(s)=Lambda(1-s). The two pole terms are forced by the actual single vacuum mode, not arbitrary integration constants. Multiplication by s(s-1)/2 gives the entire function

    xi(s)=1/2 + [s(s-1)/4]∫_1^∞(theta(t)-1)[t^(s/2)+t^((1-s)/2)]dt/t.

Thus xi(s)=xi(1-s), xi(0)=xi(1)=1/2, recovering the classical completed zeta of DLMF 25.4.4. The two Mellin weights differ by orientation reversal of the half-density-normalized clock. The bit describes their exchange, but the symmetric pair's amplitude, source, half-density and pole subtraction are independent load-bearing premises.

## FR-16 — entire, exactly reflection-symmetric finite completions and explicit cofinal error (PROVED LOCAL)

Define xi_q(s) by the folded FR-15 formula with theta(t) replaced by A_q(t) on t>=1 and with the same 1/2 vacuum normalization. Then xi_q is entire, exactly xi_q(1-s)=xi_q(s), xi_q(0)=xi_q(1)=1/2. This finite symmetry is imposed by the folded expression *after* deriving continuum inversion, not asserted of the unfolded finite heat trace. It is not identical to the finite full Mellin product in FR-15.

For |n|<=q/2, use 0<=y²-sin² y<=y⁴/3 for |y|<=π/2, from |y-sin y|<=|y|³/6. Therefore

    0<=π n²-a_q(n)<=π³ n⁴/(3q²).
    
The difference of heat factors is at most t times that difference times exp(-4t n²/π). Missing integer representatives have |n|>=q/2, so their heat sum is bounded by (4/q²) Σ n² exp(-πt n²) over all integers. This yields, for every t>0,

    |A_q(t)-theta(t)| <= q^-2 [
       (2π³t/3) Σ_(n>=1) n⁴ exp(-4t n²/π)
       +8 Σ_(n>=1) n² exp(-πt n²)].

For t>=1 the bracket is integrable against any fixed polynomial weight in t with dt/t. Inserting into FR-15 proves xi_q(s)->xi(s) locally uniformly on C with O_K(q^-2) error, with the displayed integral providing an explicit constant for each compact K. All derivatives converge locally at the same order by Cauchy's formula. This is a cofinal sequence of entire completions on Fibonacci apertures (other q work too). For practical computation, termwise integration gives the finite incomplete-Gamma formula

    xi_q(s)=1/2+[s(s-1)/4]Σ_(n!=0 mod q)
      [ a_q(n)^(-s/2) Gamma(s/2,a_q(n))
        +a_q(n)^(-(1-s)/2) Gamma((1-s)/2,a_q(n)) ],

where the upper incomplete Gamma uses integration from a_q(n)>0 to infinity. The proof of convergence precedes the numerical checks; no empirical fit establishes the claimed order.

## FR-17 — the centered kernel, Oily boundary and exact missing zero condition (PROVED LOCAL)

Let z=s-1/2, t=exp(2x), and for x>=0 put f(x)=exp(x/2)(theta(exp(2x))-1). The folded integral becomes

    xi(1/2+z)=1/2+(z²-1/4)∫_0^∞ f(x) cosh(zx) dx.

Differentiating the derived theta inversion at t=1 gives theta'(1)=-theta(1)/4, so f'(0)=-1/2 exactly. The zero-mode-free f decays superexponentially with all its derivatives at +infinity. Integrating by parts twice therefore yields

    xi(1/2+z)=∫_0^∞ K(x) cosh(zx) dx,  K=f''-f/4
           =2 exp(x/2) Σ_(n>=1) (4 a_n²-6 a_n) exp(-a_n),
    a_n=π n² exp(2x).

Every summand is positive for x>=0 since a_n>=π>3/2. This recovers the classical positive xi kernel with its exact vacuum contact: the boundary derivative contributes precisely 1/2 and cancels the separate constant upon integration by parts. This is a positive real kernel, NOT completed Weil positivity or a proof of the location of complex zeros.

The centered quotient is X(u)=Σ_(k>=0) μ_(2k) u^k/(2k)!, μ_(2k)=∫ K(x)x^(2k)dx>0. All these coefficients are positive; X is entire by the already proved even expansion. In standard RH language, the remaining zero condition is that every zero of X lies on the negative real axis (u=0 is excluded by positivity). The reflection bit does not prove this. Even a positive kernel, reflection and correct endpoint normalization are insufficient: the function

    F(z)=(2+cosh z)/[2(2+cosh(1/2))]

is the bilateral transform of a positive symmetric finite measure, has positive centered coefficients, satisfies F(+/-1/2)=1/2, and has zeros z=+/-arcosh(2)+(2m+1)π i off the imaginary axis. Multiplying by exp(c z²) for c>0 and renormalizing preserves these zeros and gives a smooth positive Gaussian-convolved measure. These are hostile non-Euler controls, not counterexamples to RH itself.

**The original Euler–Mascheroni contact.** Use the standard Laurent expansion ζ(s)=1/(s-1)+γ+O(s-1) and Γ(1/2)=sqrt π, ψ(1/2)=-γ-2log2 (e.g. Gamma duplication). Then

    FP_(s=1) Lambda(s)=(γ-log(4π))/2,
    xi'(1)=(γ+2-log(4π))/4,   xi'(0)=-xi'(1).

These are exact boundary derivatives of the genuine completed source. They recover the Oily constant from the boundary:

    Ω=λ-γ=λ+2-log(4π)-4 xi'(1).

FR-09 independently supplies γ as the normalized cotangent slope of the ordered cyclotomic Gamma approximation. The standard value/derivative of zeta at zero follows by reflection and Γ(s/2)π^-s/2=2/s-γ-logπ+O(s): ζ(0)=-1/2, ζ'(0)=-(1/2)log(2π). This verifies the orientation-independent analytic completion and the proper source normalization without fitting an integration constant. TRD-03's central Gamma/digamma contact is an earlier independent project seam; these are boundary contacts, not a claim that they prove RH.

## FR-18 — source firewall, Fellowship roles and the next discriminator

One bit does not determine a function on its orbit space. For example replacing xi(s) by xi(s)[1-s(s-1)/2] preserves reflection and both endpoint values but adds zeros at -1,2; the original Dirichlet/Euler source is broken. Likewise adding ε t^-1/4 exp(-t-1/t) to theta(t) keeps theta(t)=t^-1/2 theta(1/t) and leaves both asymptotic vacuum terms unchanged, while changing its Mellin transform and original integer spectral trace. A wrong lattice scale, e.g. theta(2t), also fails the correct unit-lattice inversion; deleting the odd natural labels gives a sublattice trace rather than the actual source. These controls separate reflection, half-density calibration, and genuine natural/Euler source. The exact result is that the declared square Fourier carrier, Gaussian scale, complete natural enumeration and vacuum normalization recover the already-known xi and its symmetry. Gamma and zeta are coupled by Mellin heat transport rather than a guessed equality between two data sets. The golden and non-golden q families both recover the same completion; the Fibonacci-specific gain is the lift and quaternion representation, not necessity of golden numbers for zeta's existence.

Fellowship: Frodo enumerates the actual rooted natural labels/heat spectrum; Sam retains zero mode, q, lattice scale, Fourier sign, oriented root product and integer/prime provenance; Smeagol proposes the reciprocal readout; Gandalf checks exact finite comb, summable transport, half-density and the two pole residues; CUCC compares both orientations on the same source. Gollum is any reflection-compatible fake spectrum or multiplier that preserves the bit while changing the source. Next discriminator for RH is an inequality or root-location certificate for the *actual* centered entire X, or the genuine completed Weil form with original prime-power data and negative controls. Positivity of K, the quaternion algebra, and finite xi approximant convergence do not pay that debt. Likewise no selected BBP or Collatz result follows. No nontrivial zero positions used.

## Validation receipt (exact vs numerical)

Three executable files added in this round:
- reflection_probe.mjs executed in tool isolate: 10 q clocks, 33,550 exact subgroup-character exponent configurations (374 comb-support cases), 33,379 reflection-index checks. Direct double-precision DFT smoke checks at seven q and five t values each verified comb equality (maximum observed discrepancy below 1e-14), derivative-tail envelope and primal chord bound. At q=55 the largest primal theta error across the t values was approximately 0.00292021478749. Individual errors need not decrease monotonically at small q. Symbolic root orthogonality proof, not these floats, certifies the identity.
- quaternion_probe.mjs executed in tool isolate: eight odd Fibonacci square lifts through q=75025; five even-q modular obstructions; 127,490 exact modular phase/index checks and 4,340 subgroup restriction checks; non-Fibonacci and unlifted controls. BigInt arithmetic.
- xi_check.py executed independently in the local container using mpmath, 45 decimal digits, Git blob 5c05f941c4470fbd131950b9cc23410098a109ef. 32 finite xi comparisons (eight q=5..144, four real/complex test arguments), exact-by-form endpoint values and reflected smoke checks. Largest observed error at q=144 was 0.0000679555686046, q² times error 1.409126670585. Positive-kernel independent quadrature agreed with the library reference to below 1e-39 at the four test points. Wrong scale θ(2t) at t=1.7 had observed reciprocal defect about 0.195004; finite primal q=13,t=0.25 defect about 0.0409987. Boundary derivative numerical value 0.0115478544830605169. Numerical evaluations are smoke checks, not rigorous intervals. Analytic identities and quantitative error bounds are separately proved above. The Python source was hash-matched to the executed local file; JavaScript source is authored and executed in the tool isolate. Different implementations by the same author, no blind independent witness claim.

Run: node reflection_probe.mjs; node quaternion_probe.mjs; python xi_check.py (mpmath). No full project checkout/provenance/observer/ordinal/Lean run or hosted CI certification in this round. All results are scoped as above. Additive work on existing draft, no merge.
