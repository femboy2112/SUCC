# PRINCIPIA FROBENII SCALING SITE — a source-faithful characteristic-zero graph compiler

Base PR #934 at remote `2198322237d52d8df43acae954114f40d5d53f38` (local tree 2dee27e5171be76b7c1c90d61097186dc01777e1). This packet builds a finite source-side compiler and proves boundaries for proposed Hodge transport. It imports classical functional equations, Fourier calculus and scaling-site geometry as antecedents; it does not derive new physical fields or the Hodge index theorem from SUCC. No zero locations used. RH_PROVED: NO.

## Source passport and prior state

AF-02 derives the graph intersection Gram for curves C/F_q; AF-06 shows native single log(q) clock cannot transport both log 2 and log 3 and raw characteristic spectra remain periodically aliased. PA-02/03 (ACUUM) gives the completed conductor-one Weil form, exact cutoff matching; CH-03 (CHEBYSHEVI) already gives its Archimedean translation-deficit form and a rigorously positive short-support patch. CH-05–07 isolate the smoothed first-prime signed remainder; we do not repeat or solve it. UC-03 is the minimum-action lift only after a source metric is given. The original BBP and Collatz selected-source barriers are not altered.

The key established characteristic-zero antecedents are Connes–Consani, [The Arithmetic Site](https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.1016/j.crma.2014.07.009/), [Geometry of the scaling site](https://math.jhu.edu/~kc/papers/Selecta2017.pdf), and Connes–Consani–Marcolli, [The Weil proof and the geometry of the adeles class space](https://math.nyu.edu/~tschinke/.manin/final/connes/connes.pdf). The scaling site has geometric periodic orbits C_p=R_+^*/p^Z for actual primes, circumference log p. Their existence is classical external input, not derived here. We use their additive log circles as an exact model of the source clock; our finite circulants are not algebraic curves or a claimed intersection theory of the whole site.

## FS-01 — finite cyclic realization of genuine prime clocks (PROVED LOCAL)

For prime p let `ell_p=log p`, choose ANY subdivision integer L≥1, and put `h_p=ell_p/L`. On C^L use the cyclic successor S_L|j>=|j+1 mod L>. For all r∈Z, Tr S_L^r=L when L divides r and zero otherwise. The signed/reversed direction is kept; it is not a single cosine marginal. Define the marked half-density trace distribution on R by

```math
\Omega_{p,L}=h_p\sum_{r\in\mathbb Z}e^{-|r|h_p/2}
\operatorname{Tr}(S_L^r)\,\delta_{rh_p}.
```

Then EXACTLY, independent of subdivision L,

```math
\boxed{\Omega_{p,L}=\ell_p\sum_{k\in\mathbb Z}p^{-|k|/2}\delta_{k\ell_p}.}
```

Proof: substitute r=kL using the trace identity. This is also the heat-damped winding trace of the prime circle; classically the undamped Poisson trace of periodic translations has the same return locations. SUCC advances the finite circle, FUCC retains winding and period marks, CUCC is the actual trace relation. The normalized finite-dimensional trace is in a declared length unit, not the number of prime states. The half-density weight comes from original analytic source, not generic heat.

Remove only the zero winding and take the locally finite marked sum
```math
\mathcal P=\sum_p(\Omega_{p,L}-\ell_p\delta_0)
=\sum_{p,k\ge1}\frac{\log p}{p^{k/2}}
(\delta_{k\log p}+\delta_{-k\log p}).
```
Every compact away from infinity sees finitely many p,k. This gives exactly the genuine von Mangoldt source, NOT all composite lengths. Direct sum across places is essential: tensor/mixed return paths may fabricate composite signals unless a separate legal source rule identifies them. A circle artificially labeled 6 has the same local unitarity, trace and damping, so it must fail marked source authentication; positivity of local cycles cannot establish prime labels. FS-09 gives a genuine analytic countercomparison. No claim that these independent cyclic models alone give the global Hodge form.

For each p, Ω is of positive type: after Fourier transform its multiplier is `ell_p P_r(ell_p t)`, with r=p^-1/2 and Poisson kernel P_r(θ)=(1-r²)/(1-2r cosθ+r²)>0 (sum the geometric series). Subtracting the zero winding and placing a MINUS sign in completed Weil is essential. CH-02 has the related Chebyshev resummation; FS-01 supplies an exact finite scaling trace model.

## FS-02 — one refining mesh with NO common field (PROVED LOCAL source transport)

Let h→0 be a rational mesh. Put `L_p(h)=round(ell_p/h)`, for small enough h to have L_p≥1, resolving rounding cells by rational log intervals or a declared tie. The cycle S_(L_p) now has mesh h and approximate circumference ell'_p=h L_p. Preserve the original coefficient marks ell_p,p even when a length is rounded: give each cyclic trace prefactor ell_p/L_p, use weight p^(-|r|/(2L_p)), then remove zero winding. The result is exactly

```math
\mathcal P_{h,B}=\sum_{p\le B}\sum_{k\ge1}\ell_p p^{-k/2}
(\delta_{kh L_p}+\delta_{-kh L_p}).
```

Take any B→∞. Then P_(h,B)→P vaguely, in fact with a first-order error on each fixed compact C¹ test. Proof: |ell'_p-ell_p|≤h/2; for h<log 2, ell'_p≥ell_p/2. If either k ell_p or k ell'_p is in [0,R], then k ell_p≤2R. For B≥exp(2R), all relevant primes are retained, so
```math
|(\mathcal P_{h,B}-\mathcal P)(F)|
\le h\|F'\|_\infty\sum_{p^k\le e^{2R}}k\ell_p p^{-k/2}.
```
The factor h accounts for the two orientations and h/2 rounding. No hidden infinite tails. This is the source-side transport that AF-06 ruled out for a *single actual finite field*. We changed the carrier to many marked circles on a tunable common mesh; no fake fractional finite field.

Further, for all n=p^k≤M in the finite source window, distinct integers have log separation ≥1/(M+1), and k≤K=log M/log2. Two rounding errors sum to at most K h. Hence h<1/((M+1)K) prevents any collision in this finite window. Without that inequality, retain each mark separately even on a collided mesh node; never merge coefficients and discard their sources.

**Controls:** exact integer log enclosures, 810 direct permutation-trace checks, round p=2,3,5 at two submeshes, compare fake six, changed p=2 amplitude, shifted clock and 1/p instead of 1/sqrt(p). Any alleged single-clock ancestry must justify the many new marks and actual closure. No prime count presumed random.

## FS-03 — Archimedean inverse-Hamiltonian ladder (PROVED LOCAL, quantitative extension of CH-03)

Conventions: f,g∈C_c^∞(R), Fourier h_f(t)=∫f(x)e^(itx)dx, shift T_a f(x)=f(x+a), momentum P=-i∂ and positive Laplacian L=P². Set a_n=2n+1/2, n≥0, and c0=psi(1/4)-log pi=−EulerGamma−pi/2−3 log2−log pi. Classical digamma expansion gives

```math
\Re\psi(1/4+it/2)-\log\pi =
c_0+\sum_{n\ge0}\frac{2t^2}{a_n(a_n^2+t^2)}.
```

Indeed the nth difference is 1/(n+1/4) minus the real part of 1/(n+1/4+it/2). Thus
```math
\Gamma(f,g)=c_0\langle f,g\rangle+
\sum_{n\ge0}\frac2{a_n}\langle f,L(L+a_n^2)^{-1}g\rangle.
```
Each rung is positive by functional calculus. It is exactly CH-03's real-space deficit: (L+a²)^(-1) kernel e^(-a|x|)/(2a), so the nth term on f is half the integral of e^(-a|x|)||f-T_x f||². No generic Gamma covariance assumption. For every cutoff K≥1 the positive tail on f obeys the **explicit** bound
```math
0\le R_K(f,f)\le
\left(\frac2{a_K^3}+\frac1{2a_K^2}\right)\|f'\|_2^2 .
```
Proof: spectral inequality L(L+a²)^−1≤L/a² as a form, then monotone integral estimate of sum_{n≥K}2/a_n³. Polarization/Cauchy-Schwarz bounds offdiagonal tails. This is quantitative and supports a finite compiler; c0 remains negative and removing it is forbidden.

Conductor-one completed form (PA/CH) is
```math
Q(f,g)=\overline{A_+(f)}A_-(g)+\overline{A_-(f)}A_+(g)
+\Gamma(f,g)-
\sum_{p,k\ge1}\ell_p p^{-k/2}\langle f,(T_{k\ell_p}+T_{-k\ell_p})g\rangle
```
with A_±(f)=∫e^(±x/2)f(x)dx. Source: [DLMF 5.7](https://dlmf.nist.gov/5.7), [Guinand explicit formula](https://www-users.cse.umn.edu/~garrett/m/complex/notes_2020-21/12g_guinand_explicit_fml.pdf), PA-03, CH-03. Both pole charges and c0 retained. The pole rank-two form is indefinite, not a positive approximation to the entire form.

## FS-04 — finite characteristic-zero Gram COMPILER (PROVED LOCAL convergence; sign OPEN)

For grid h>0, use counting weighted inner product hΣ on ℓ²(hZ), sample f_h(j)=f(jh). Let L_h=(2I-S-S*)/h² on the infinite grid, with shift S. On finitely supported test arrays the following infinite-line Green entries are exact:
```math
R_{a,h}(k)=\frac{h^2}{\sqrt{b^2-4}}\rho^{|k|},\quad
b=2+a^2h^2,\quad \rho=\frac2{b+\sqrt{b^2-4}} .
```
Check the homogeneous second-order recurrence off k=0, and bR(0)-2R(1)=h² at zero; exponential decay gives the unique resolvent. Accordingly, on the finite set of test coordinates, use the COMPRESSED kernel of this infinite-line operator, not a periodic or artificial reflecting wall.

Define Q_(h,B,K) using FS-02 rounded shifts, exact marked weights; the two discrete moment charges hΣe^(±jh/2) f_h(j); and c0I+Σ_{n<K}(2/a_n)(I-a_n² R_(a_n,h)). All are finite computations on each finite test-coordinate set; a shift not meeting the support contributes zero. The discrete ladder tail bound is the FS-03 bound with ||f'||² replaced by <f_h,L_h f_h>_h. This follows from the exact same positive scalar functional calculus. Cauchy-Schwarz gives the offdiag error. For a normalized lattice basis vector, <e_j,L_h e_j>=2/h² and the individual diagonal remainder is nonnegative; offdiagonal is nonpositive by Green entry positivity. Thus even the finite matrices have rigorous finite enclosure with a calculable tail.

**Convergence theorem.** For arbitrary sequences h→0, B→∞, K→∞ and every FIXED f,g∈C_c^∞,
```math
Q_{h,B,K}(f_h,g_h)\longrightarrow Q(f,g).
```
Proof for poles and identity by Riemann sums. Prime contacts: fixed test support has bounded relative radius; as in FS-02 only a fixed finite mark bank contributes for small h. Each shifted sample correlation tends to the true shift integral by uniform continuity and Riemann approximation. For fixed a, R_(a,h)(k)/h→exp(−a|kh|)/(2a) uniformly for |kh| bounded, since b=2+a²h² and log rho/h→−a (e.g. rho+rho^-1=b, or explicit expansion). The finite double Riemann sums therefore converge for each fixed ladder rung. Uniform tail paid by
```math
\langle f_h,L_h f_h\rangle_h=h\sum_j
\left|\frac{f((j+1)h)-f(jh)}h\right|^2\le\|f'\|_2^2
```
by cellwise Cauchy-Schwarz. Polarize or bound mixed entries. Let a fixed ladder cutoff tend to infinity after passing h→0, uniformly bounded remainder; QED. No assumption of positivity of completed Q.

This produces genuine source-complete finite Gram approximants without target Riemann zeros or a claimed Hodge theorem. If on expanding grids covering every compact support these finite matrices satisfy Q_(h,B,K)≥−ε_h I in the weighted metric, ε_h→0, then passage to the limit gives Weil positivity, hence RH (standard criterion [PA-04, Bombieri](https://www.bdim.eu/item?fmt=pdf&id=RLIN_2000_9_11_3_183_0)). This is only a sufficient finite-sign contract, not an asserted uniform bound. RH does not automatically certify each rounded finite matrix. To approximate all coordinates simultaneously, one must bound discretization and tail under growing grid/derivative norms (gamma tail on unit vectors ≤4/h² times FS-03 tail coefficient). For individual fixed tests no rate tying K to h is needed.

**Computed receipt.** h=1/128, K=512. Normalized grid basis at addresses [0,89,141,229] (about 0,log2,log3,log6), actual source bank through the proven active horizon (integer bound 9). Interval arithmetic with dyadic 96-bit rational bounds, exact rational logs/inverse square roots from the existing source certificate, independent isqrt and Taylor/Machin bounds, and gamma ladder tail. Both complete *discrete* matrices (genuine and fake extra six) have strictly positive Gershgorin lower bounds; the fake-six change is separately isolated before widening any shared Gamma/pole interval. This certifies these bounded discrete forms, not the continuum form and not a larger grid. Compare exact probe JSON, first-round AF-04, FS-09.

## FS-05 — the hyperbolic fiber-plane identity (PROVED LOCAL, Hodge sign OPEN)

In either the full source form or the finite approximant, write the bare graph contact B(f,g)=prime(f,g)−Gamma(f,g), omitting the pole form ONLY here so it can be carried by the fiber plane. Form a Hermitian space on formal symbols A,B_fib,Γ(f) with
```math
A^2=B_{fib}^2=0,\quad \langle A,B_{fib}\rangle=1,
\quad \langle A,\Gamma(f)\rangle=A_+(f),
\quad \langle B_{fib},\Gamma(f)\rangle=A_-(f),
\quad \langle\Gamma(f),\Gamma(g)\rangle=B(f,g).
```
(Γ is a linear formal generator, not an actual divisor on an arithmetic scheme.) Subtract the marked boundary as in the finite field proof:
```math
D(f)=\Gamma(f)-A_-(f)A-A_+(f)B_{fib}.
```
It is orthogonal to both fibers, and exact expansion yields
```math
\boxed{-\langle D(f),D(g)\rangle=Q(f,g).}
```
For any finite test basis the raw enlarged Gram is congruent to H⊕(−Q), H=[[0,1],[1,0]], by the indicated invertible block-triangular change of basis. Therefore its positive index is 1 plus the negative index of Q. It has at most one positive direction iff Q is PSD. This is precisely the *algebraic shape* of the required Hodge index statement. It does not prove it: a formal hyperbolic extension of an indefinite Q has extra positive axes too. One must realize this raw form by genuine arithmetic cycle intersections or prove a source-based substitute for the geometric index bound. No Hilbert PSD is introduced by definition.

This is where the finite source compiler attaches to AF-02: marked finite circuit traces supply the raw prime bank, positive Archimedean ladder and genuine boundary charges pay the other ports, primitive projection is exact; global positivity is the one remaining signature debt. Do not call Γ an algebraic graph or claim arithmetic Hodge positivity without the missing theorem.

## FS-06 — no finite per-place positive diagonal budget (PROVED LOCAL obstruction)

For a single prime circle, the operator of *nonzero* winding contacts has real Fourier multiplier
```math
M_p(t)=\ell_p\big[P_{p^{-1/2}}(\ell_p t)-1\big].
```
To make the signed local subtraction positive by allocating a diagonal c_p||f||², necessary AND sufficient (on C_c^∞) is
```math
c_p\ge\sup_{t\in\mathbb R}M_p(t)
=\frac{2\log p}{\sqrt p-1}.
```
Sufficiency by Plancherel. Necessity via rescaled smooth compact pins f_L(x)=L^(-1/2)f(x/L), whose normalized Fourier mass tends to δ_0, where the continuous multiplier reaches its maximum. For any finite prime set all maxima occur at 0 simultaneously; thus the minimum diagonal cost of the *whole* such finite bank is exactly the SUM of these costs, not a smaller value justified by phase decorrelation. The sum over all primes diverges, even from Euler's divergence of Σ_p1/p and comparison. Therefore allocating an independently paid nonnegative scalar diagonal budget per place with finite total cannot realize the completed geometry. This does NOT rule out nonlocal Archimedean compensation, cancellation with pole/length boundary terms, or a support-adapted common budget.

**Crucible:** phase decorrelation in unrelated observation frames cannot remove the simultaneous zero phase; positive per-place Ω_p is not positive signed subtraction. The real obstruction is the unbounded global compensation, not a violation of local Poisson positivity.

## FS-07 — exact pole balancing on rescaled curves collapses ALL nonzero signals (PROVED LOCAL no-go)

Consider any pure curve moment bank m_r=Σ_{j=1}^D e^(irθ_j), D=2g (real even here). Native normalized pole profile at nonzero tick r is q^(r/2)+q^(−r/2). On a new clock x=r h to match the **sum of both poles** exactly by ONE common scalar multiplier, it is forced on every nonzero r to be
```math
w_r=\frac{\cosh(ar)}{\cosh(br)},\qquad a=h/2,\quad b=(\log q)/2,\quad w_0=1.
```
(The diagonal convention is the natural same ratio at zero; separate diagonal counterterms are outside this no-go.) The same forced ratio is also applied to the residual under this proposed scalar repair. Fix h≤(log 2)/2, q≥2, hence 0<a≤b/2 and b≥b0=(log2)/2. We show (i) w is PD on Z with a UNIFORM positive Fourier density floor c>0 independent of a,b in this regime, (ii) |w_r|≤2 exp(−b0 |r|/2) for r≠0, (iii) any distributionally convergent nonnegative scalar mixture of such transferred pure banks with all h→0 tends to a nonnegative scalar multiple of δ_0.

**Proof of (i).** On the cylinder θ∈R/(2πZ), a∈(−b,b), harmonic extension of the same smooth boundary function at a=±b multiplies its rth Fourier mode by cosh(ar)/cosh(br). The maximum principle preserves nonnegative boundary data. Approximate a positive point mass by nonnegative smooth boundary densities to see the kernel
`P_{a,b}(theta)=sum_r w_r exp(ir theta)`
is nonnegative; absolute uniform convergence on interior compact sets gives the harmonic kernel there. Strong maximum principle gives strict positivity (its mean is one). On the compact parameter family b=b0..B, |a|≤b/2, θ∈circle continuity gives a strictly positive uniform minimum. For b≥B use |w_r|≤2 exp(−br/2), which implies P≥1−4Σ_{r≥1}exp(−br/2)≥1/2 for sufficiently large fixed B. This proves (i), and the same exponential upper bound gives (ii). No external probabilistic hypothesis.

**Proof of (iii).** For approximant n take a finite mixture with positive masses λ_ν and pure moment banks m_(ν,r) of dimensions D_ν, h_ν≤η_n→0. Each summand
`λ_ν sum_r w_(ν,r) m_(ν,r) delta_(r h_ν)`
has Fourier density on its tick circle bounded below by cλ_ν D_ν: it is the sum/rotation of the strictly positive kernel from (i) by its actual spectral phases. For every nonzero smooth compact f, G=f*tilde f has positive sampled Toeplitz sequence G(rh), as follows by cell partition of its autocorrelation; its circle spectral density is nonnegative with mean G(0). Hence the distribution pairing of each summand with G is ≥cλ_ν D_ν G(0). Convergence on this fixed test forces the sums M_n=Σ_νλ_νD_ν to be uniformly bounded. Total variations of all the measures are bounded by constant·M_n using (ii). For a test supported away from zero at distance ε>0, its absolute pairing is bounded by ||test||∞ M_n 4Σ_{r≥ε/η_n}exp(−b0 r/2), which tends to zero. The limit is an order-zero distribution supported at zero, hence a scalar δ_0; positive type forces its scalar nonnegative. QED.

Completed W has genuine negative prime-power atoms at nonzero lengths (e.g. log2) and smooth off-origin terms, so cannot be such a limit. This extends AF-06: even a **positive, exact pole-balancing rescaler** destroys the primitive arithmetic signals. It is a precise form of Oily-Macaroni loss of accessible information. The proof applies to genuine pure curves even if genus and q diverge. It does not rule out source-dependent two-channel transports, cross-place interactions, signed counterterms with independently proved final positivity, or tropical scaling-site geometry. The exact q=16 sample ratios at fixed x=2 log2 decay exponentially in the receipt; the all-size theorem is analytic, not an extrapolation.

## FS-08 — fixed finite prime truncation cannot be globally Hodge-positive (PROVED LOCAL obstruction)

Fix ANY finite prime-power bank, retain the full true Gamma and pole functionals from FS-03. Let Q_T denote the result, considered on all smooth compact tests, with no support-adapted cutoff. Choose nonzero smooth compact g, g_L(x)=L^-1/2 g(x/L), and f_L=(d²/dx²−1/4)g_L. By integration by parts both pole moments vanish exactly for every L. Under Fourier normalization f_L has multiplier −(t²+1/4), so after dividing by ||f_L||² its spectral probability tends to δ_0 as L→∞. Dominated convergence using rapidly decreasing transform after t→u/L gives the Gamma contribution→c0 (the digamma multiplier grows only logarithmically; or use FS-03 inequality 0≤Gamma−c0≤constant||f_L'||², which tends to zero relative to norm). Each fixed shift has limiting normalized correlation one. Therefore
```math
\lim_{L\to\infty}\frac{Q_T(f_L,f_L)}{\|f_L\|^2}
=c_0-2\sum_{n\in T}\frac{\Lambda(n)}{\sqrt n}<0 .
```
The negativity holds even with no primes, because c0<0. This is NOT a negative Weil witness for actual zeta: the test support grows while the bank stays fixed; the original omitted prime contacts may meet those expanding supports. It shows that global positive-type approximate distributions built by simply cutting off the true prime source while keeping the completion cannot work, even on the pole-free class. FS-04 instead requires a joint support/cutoff scale. CH-03's positive initial patch and PA-03 cutoff compatibility remain consistent: every fixed test eventually receives all its contacts.

This is a no-go against a seemingly natural finite-field transplant of full positivity of each finite model on ALL compact tests. A genuine finite graph geometry has to restrict its lawful observation family or supply authentic additional boundary information, then prove a cofinal lower-bound transport. Do not infer a sign for the full source from any finite missing-contact matrix.

## FS-09 — genuine matched Euler/non-Euler completion (CLASSICAL functional equations; PROVED LOCAL contact)

This is beyond the synthetic varying-conductor UZ-2/NM-07 control. Use the primitive odd character mod 5 with χ(2)=i. Its completion Λχ(s)=(5/pi)^((s+1)/2) Γ((s+1)/2)L(s,χ) satisfies Λχ(s)=εΛbarχ(1−s), |ε|=1, and conjugate has root number bar ε (classical Dirichlet functional equation, [DLMF 25.15](https://dlmf.nist.gov/25.15)). Gauss sum calculation gives ε=(2sin(2pi/5)+2i sin(pi/5))/sqrt5, so Re ε= sqrt((5+sqrt5)/10)>0. Set
```math
\kappa=i\frac{1-\epsilon}{1+\epsilon}\in\mathbb R,
\quad F(s)=\frac{L(s,\chi)+\epsilon L(s,\bar\chi)}{1+\epsilon}.
```
This is the classical Davenport–Heilbronn combination, normalized to first coefficient 1. Its completion is self-reciprocal and real on the real axis. Compare
```math
E(s)=L(s,\chi)L(s,\bar\chi),\qquad M(s)=F(s)^2.
```
They are genuine analytic functions with exactly the same odd Gamma² factor, conductor 25, normalized first coefficient, entire completions and self-reciprocal reflection. E is Euler, M is non-Euler. No claim made about their zero locations or positivity (no zeros used).

For F, coefficient c_2=κ, c_3=−κ, c_6=1, so Dirichlet convolution-log coefficient at squarefree 6 is c_6−c_2c_3=1+κ². For M it doubles, while for E it is zero. Hence the completed half-density negative contact difference at log6 is exactly
```math
-2(1+\kappa^2)\log6/\sqrt6,\qquad
\kappa^2=\frac{1-\Re\epsilon}{1+\Re\epsilon}.
```
Rational sqrt/log enclosures certify it strictly in (−1.58102812,−1.58102811). Gamma and conductor cancel in this *matched difference*. This directly discriminates multiplicative source completeness in a genuine non-Euler comparison; it is not a comparison of two conductor-one functions. A local log-source compiler that blindly treats every periodic contact as a prime power fails at this mark. This pays the previously deferred genuine non-Euler **contact** control, not global positivity or an off-axis-zero test. The analytic source of F is classical; see also [Around the Davenport–Heilbronn function](https://www.mathnet.ru/links/3a48ba618035d15eef32e551dc91b8b2/rm9410_eng.pdf).

## FS-10 — negative discrete witness and positive genuine continuum pin (PROVED LOCAL exact interval receipt)

**Why fixed-grid sign promotion is unsafe even with genuine source marks.** Choose the fixed real compact pin
`f(x)=(1-x²)^3 1_{|x|≤1}`, C² and H¹. It is not C_c^∞, but the completed form extends continuously to H¹ functions with support in a fixed compact: pole charges bounded by L² norm there, only finitely many bounded prime shifts, and FS-03 bounds the full ladder by constant times the derivative quadratic form. Mollification gives legal smooth compact approximants with the same limiting value. Thus the following independent continuum calculation is legitimate (not substituting a non-smooth short-cut for an RH test).

Its exact autocorrelation for 0≤t≤2 is obtained by integrating the product of the two cubic-in-x² polynomials on their intersection, and is
```math
C(t)=\frac{2048}{3003}-\frac{512}{385}t^2+\frac{128}{105}t^4
-\frac{32}{35}t^6+\frac{16}{35}t^7-\frac4{105}t^9
+\frac1{385}t^{11}-\frac1{12012}t^{13}.
```
Extend evenly, zero outside [-2,2]. The code independently re-integrates the polynomial at rational contact samples; derivative norm squared is 1024/385. For real a≠0, the elementary antiderivative
```math
\int_0^2 t^j e^{-at}dt=
\frac{j!}{a^{j+1}}\left(1-e^{-2a}\sum_{k=0}^j\frac{(2a)^k}{k!}\right)
```
is an exact computation independent of the grid Green recursion. Put J(a)=∫_0² C(t)e^(−at)dt. Pole contribution is 2(J(1/2)+J(−1/2)), prime contribution (subtracted) is 2Σ_{p^k≤e²} w_(p,k) C(k log p), Gamma contribution is c0 C(0)+Σ_{n≥0}(2 C(0)/a_n−2 J(a_n)). The finite sum uses actual source support (p^k≤7). The ladder truncation K=2048 has remainder ≤~7.933e−8; the interval implementation uses exact outward endpoints, not decimal roundoff. The Euler constant bound H_n−log n−1/(2n)≤γ≤H_n−log n−1/[2(n+1)] follows by summing midpoint/trapezoid bounds on ∫_k^(k+1)1/x dx−1/(k+1). Machin/atan and rational log enclosures certify c0. Interval polynomial antiderivatives certify the continuum:
```math
0.000002350999\le Q(f,f)\le0.000002450644.
```
This is a single positive continuum test, not a proof of global sign. Each displayed bound is rounded outward from the exact dyadic interval; provenance and independent polynomial checks in the receipt/test.

Compare exact discrete values of FS-04 for THIS SAME fixed sampled pin. All eight discrete values below are enclosing intervals.
| h | nearest marked cycle rounding | two-neighbor marked interpolation |
|---|---|---|
|1/16|[0.00344529,0.00346577]|[−0.00141878,−0.00139829]|
|1/32|[−0.00633500,−0.00631446]|[−0.00033139,−0.00031085]|
|1/64|[−0.00636061,−0.00634005]|[−0.00011528,−0.00009472]|
|1/128|[0.00273361,0.00275417]|[−0.00004269,−0.00002214]|

These are completely genuine source labels with independently certified negative DISCRETE values but strictly positive continuum value. They are not negative Weil witnesses. The nearest-cell over/undercharging oscillation is conspicuous: h=1/64 minus-prime bank is [0.32126075,0.32126076] compared to continuum [0.314946944291,0.314946944292], while pole is essentially unchanged and discrete Gamma deviates by only ~3–5e−5. Source-length interpolation repairs the dominant winding-address error, but its residual and the discrete Gamma discrepancy still overwhelm the minute positive continuum remainder. Positivity is not preserved at finite resolution even for this one positive actual test. By FS-05 the raw hyperbolic extension on any such negative discrete pin has inertia (2 positive,1 negative,0 null), rather than the desired Hodge index of one. This explicitly refutes an exact Hodge index theorem on this rounded formal graph space; the approximate signature/error version is the next target.

**Second-order source interpolation repair (PROVED LOCAL).** For each marked source address x=k log p let j=floor(x/h), θ=x/h−j. Replace evaluation F(x) at the nonlattice point by (1−θ)F(jh)+θF((j+1)h), and similarly at −x. Preserve the full mark and original weight w. This is a two-neighbor linear interpolation of the contact, NOT a unitary shift nor a single exact finite cyclic return; no group law is inferred. The mass and first moment of each atom are exact, as independently interval-checked. For C² tests the standard interpolation remainder ≤(h²/8)||F''||∞ follows by subtracting the linear interpolant and twice applying Rolle's theorem (complex functions can be bounded by the integral error formula). Thus on each fixed compact window the two-sided marked prime bank error is ≤(h²/4)||F''||∞ Σ_active w. The active set is finite with a fixed enlarged support. This removes the first-order phase rounding bias without overdamping the physical source. The same fixed-test convergence proof as FS-04 holds with these interpolated shifts. It does not imply any uniform sign on growing subspaces.

**Verdict:** exact positive finite-field purity cannot be imported by assuming that rounded characteristic-zero finite Grams are PSD. Even genuine-source discrete approximations can undercut a positive continuum value. The necessary improved target is a lower bound with an explicit source transport/error budget in the appropriate norm tending to zero, rather than unconditional PSD at each arbitrary mesh. Derive that *uniformly* over expanding observer windows; fixed smooth pin convergence is insufficient.

## Claim ledger

| ID | Status / verdict | Receipt and next test |
|---|---|---|
| FS-01–02 | PROVED LOCAL source transport | exact finite cycles, marked common-mesh rounding, all genuine prime powers, collision guard. Six mutant/phase/half-density. Test legal interplace maps, not factor labels alone. |
| FS-03–04 | PROVED LOCAL complete signed compiler and convergence | classical digamma resolved ladder, explicit tail, Green recurrence, bounded exact intervals; global sign OPEN. Prove cofinal lower sign estimate in authentic form. |
| FS-05 | PROVED LOCAL algebraic Hodge reduction, signature OPEN | congruence H⊕−Q; formal extension not genuine divisor theory. Build true incidence geometry or source-derived index theorem. |
| FS-06 | PROVED LOCAL, REFUTED finite independently positive scalar budget | simultaneous zero phase and divergent required costs. Prove shared nonlocal budget. |
| FS-07 | PROVED LOCAL, REFUTED scalar exact pole-balancing transport | uniform positive Fourier kernel lower bound, contact-only distribution limit. Separate genuine boundary channels. |
| FS-08 | PROVED LOCAL, REFUTED fixed-truncation global sign | pole-free growing smooth pins with negative normalized limit; not actual full Weil witness. Match support and cutoff. |
| FS-09 | CLASSICAL FE / PROVED LOCAL genuine matched analytic contrast | degree-two conductor 25, same completion, log6 source difference; no global positivity test. |
| FS-10 | PROVED LOCAL exact sign mismatch; REFUTED finite sign inheritance | verified positive continuum pin but negative authentic rounded and interpolated discrete approximants; second-order marked interpolation; need uniform vanishing error/sign bound. |

**Open:** a true global intersection geometry or a direct source inequality proving cofinal Hodge signature on the actual completed matrices. The compiler is authenticated and converges per test; positivity is the unproved load-bearing claim. Don't attempt to settle BBP normality/Collatz by borrowing this prime-source construction without separate mapped source and transfer bounds.
