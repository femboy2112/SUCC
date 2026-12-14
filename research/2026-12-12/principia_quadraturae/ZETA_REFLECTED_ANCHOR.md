# PRINCIPIA ZETAE REFLEXAE — the -1/2 dual anchor, prime Green weights and global moment passivity

Research continuation, 2026-12-13. Author cue: "The outstanding question is how the completed prime-power source produces the corresponding global passivity structure." Fully SUCC × FUCC ~ CUCC zeta(-1). Strong faithful reading: preserve the arithmetic finite part, its reciprocal Green geometry, the original convergent prime source and the completed functional-equation reflection; determine exactly what this anchored coupling does and does not imply about passivity. Parent 7774eabd5670b7438b8efa29cf0a8e9c46b8dc57, active draft PR #915. Main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read. Additive only.

## Passport and limits

Read-only direct predecessor SPECTRAL_CURVATURE_PASSIVITY.md CS-01–07 (binary variance, cycle inverse trace, positive-real response, original xi derivative and prior Cayley coefficients); REFLECTED_CUCC.md RF-01–08 (neutral anchor, reflected sine channels); TRIGONOMETRIC_CUCC.md TG-02/04–06 (prime conductor frames, exact signed ladder and positive inverse); COUPLING_BAND.md VB-04–07 and COUPLING_CONTRAST.md VC-01/02 (original completed Weil sign, prime tape, boundary and growth contracts). Related historical PR metadata recovered for #422, #756, #757, #761, #916 and #550; these establish precedent for negative zeta special values, reflected prime product, finite conductor traces and source-based RH probes, not independently audited in full here. Do not assign priority to classical identities or replace their hypotheses.

Classical sources: NIST DLMF 25.6.1–3, https://dlmf.nist.gov/25.6 (integer zeta values, Bernoulli normalization, checked), DLMF 25.4 (functional equation), standard Riemann xi even order-one entire function and Hadamard factorization as in CS-05. Hausdorff's moment characterization on [0,1], stated in Theorem 2.1 of Another look at the Matkowski and Wesołowski problem yielding a new class of solutions, Aequationes Math. (2024), https://doi.org/10.1007/s00010-024-01110-z (publisher statement checked). The classical Euler–Maclaurin formula with periodic Bernoulli remainder is used with an explicit bound below. No nontrivial zero coordinates used in construction or evaluation. The RH-equivalent moment theorem is a direct consequence of classical ingredients; novelty unverified. No independent SUCC proof of RH, universal Collatz, selected BBP normality, or physical gravity/passivity realization claimed. Previous external RH status statements are not independently re-audited here and are not used in any deduction.

## ZR-01 — three compatible zeta(-1) readings (CLASSICAL / PROVED LOCAL)

For real epsilon>0, the ordinary convergent damped sum is
    S(epsilon)=sum_(k>=1) k exp(-epsilon k)
              =exp(-epsilon)/(1-exp(-epsilon))^2
              =1/[4 sinh^2(epsilon/2)].
The Taylor series at zero gives S(epsilon)=epsilon^-2-1/12+O(epsilon²). Its finite part after subtracting epsilon^-2 is zeta(-1)=-1/12. The undamped positive sum diverges: the finite part is not its ordinary sum or a negative physical energy. A different cutoff or subtraction must be justified separately.

On an actual finite marked N-cycle let Delta_N=2I-U-U^dagger, with kernel constants removed in its Moore–Penrose inverse. CS-02 gives
    Tr Delta_N^+=(N²-1)/12.
Thus its finite-size correction Tr Delta_N^+-N²/12 is exactly zeta(-1) for all N>=1. Equivalently N^-2 Tr Delta_N^+ tends to -zeta(-1). For N=2^n the centered signed binary variance V_n=4 Tr Delta_N^+ is precisely the Collatz inverse rail (CS-01/02). This is a calibrated equality of finite remainders or traces, not an identification of the divergent linear sum with the positive inverse operator.

The actual zeta functional equation gives zeta(-1)=-zeta(2)/(2 pi²), so
    -zeta(-1)=(1/(2 pi²)) prod_p (1-p^-2)^-1.
This last source is an absolutely convergent Euler product at the reflected exponent 2, not a divergent Euler product evaluated termwise at -1. It includes every prime-power family, with no fictitious local factor at -1. It is also the continuum unit-circle trace of the inverse Laplacian with eigenvalues (2 pi h)^2, h nonzero: sum_(h!=0) (2 pi h)^-2=zeta(2)/(2 pi²). If the Hamiltonian is -Delta/2 as in Gandalf, its inverse trace doubles this value. Keep the units consistent.

## ZR-02 — exact finite prime-resolved Green probability law (PROVED LOCAL)

Define J_2(d)=d² prod_(p|d)(1-p^-2), J_2(1)=1. For a primitive order d>1 of a character of the N-cycle, the total contribution to Tr Delta_N^+ is J_2(d)/12. Indeed all characters of exact order d have the same eigenvalues as the primitive characters of the d-cycle, and the full trace at N is (N²-1)/12. Grouping by divisors and applying Möbius inversion (or the product identity sum_(d|N) J_2(d)=N²) gives the result. This formula does NOT count the d=1 constant mode as an invertible eigenmode.

The complete positive reference distribution on actual divisors k of N is
    w_N(k)=J_2(N/k)/N².
There is a second literal finite realization: sample independent uniform addresses a,b in {0,...,N-1}, and take k=gcd(a,b,N) (including gcd(0,0,N)=N). The count of such pairs is J_2(N/k), because after dividing the common divisor, the two reduced addresses have joint gcd one with N/k, and CRT gives precisely the factor (1-p^-2) at each prime dividing that modulus. Thus the same quantity is a forward arithmetic count of primitive pairs and a normalized reciprocal Green weight. For k<N,
    (1/N²) Tr(Delta_N^+ restricted to order N/k) = w_N(k)/12.
The missing constant sector has reference mass w_N(N)=1/N², exactly the finite-size defect in ZR-01. This is a source-attested correspondence between a specified pair-counting experiment and a spectral trace partition. No claim that these synthetic uniform residue pairs describe a selected Collatz or BBP trajectory.

There is a probability law on the ORIGINAL positive integers
    Pr(D=k)=1/[zeta(2) k²].
It is a finite-mass ordinary distribution, not an assertion of a uniform countably additive distribution on positive integers. Absolute convergence and unique factorization give independent geometric prime valuations Pr(v_p(D)=j)=(1-p^-2)p^-2j on every finite prime family. Consequently gcd(D,N) has law w_N exactly, since at each p^a || N the depth is the capped geometric valuation min(v_p(D),a). For M|N the finite laws transport by gcd(k,M); no hidden compatibility assumption. This proves the cofinal coupling without treating a profinite completion as an actual integer carrier.

For N=L_lcm=lcm(1,...,L), gcd(D,N)=D whenever D<=L, so
    TV(w_N, law(D))<=Pr(D>L)<=1/[zeta(2)L].
The last bound is the integral tail of sum k^-2. Thus primitive-order Green weights, when relabelled by the actual complementary divisor, converge in total variation to the reflected Euler-source distribution on integers, with an explicit bound. In fact the limiting normalized Green mass at a fixed k is
    lim (1/N²) Tr(order N/k) = 1/[12 zeta(2) k²]=1/(2 pi² k²).
For each fixed k>0 use cofinal N sufficiently large that k|N and k<N. The entire finite-to-infinite comparison is a probability/trace identity; it is not a global Weil positivity theorem. No actual physical entanglement or independence of selected prime-clock observations inferred.

## ZR-03 — the completed reflected anchor at -1 and 2 (CLASSICAL / PROVED LOCAL)

Define xi(s)=(1/2)s(s-1) pi^(-s/2) Gamma(s/2) zeta(s) with its removable points filled in, and Xi(z)=xi(1/2+z). Xi is even by the functional equation. At a=3/2, A=a²=9/4,
    Xi(a)=xi(2)=pi/6=xi(-1)=Xi(-a).
Indeed xi(2)=zeta(2)/pi, and xi(-1)=-2 pi zeta(-1). These are the same completed value, with the Gamma and pole factors retained; the uncompleted zeta values have different signs. Normalize at this actual anchor:
    L(v)=log[Xi(a sqrt(1-v))/Xi(a)], L(0)=0,
using the germ around v=0. Evenness makes the numerator independent of the sign of the square root. Define the entire function X(u)=Xi(sqrt(u)), so X(A)=pi/6. Its order is at most 1/2 since Xi has order one. It has no zero at u=0 (the alternating eta series at real s=1/2 is nonzero). The source-normalized germ is H(v)=X'(A(1-v))/X(A(1-v))=-L'(v)/A. This is not the numerical value zeta(-1); it is the entire logarithmic derivative response anchored by that reflected pair. A positive scalar value at the anchor does not itself constrain the location of every other zero.

## ZR-04 — exact Hausdorff-moment version of global passivity (PROVED LOCAL, classical inputs)

Expand H(v)=sum_(n>=0) h_n v^n near v=0, using the original source in the absolutely convergent half-plane s>1 near s=2. This is a real analytic germ. The following are equivalent for the genuine completed zeta function:
(i) RH;
(ii) there is a finite positive measure mu on [0,1] with h_n=int x^n dmu(x) for every n>=0;
(iii) sum_(j=0..k) (-1)^j binom(k,j) h_(n+j)>=0 for every pair n,k>=0;
(iv) every finite Bernstein readout W_(m,k) defined below is nonnegative for m>=0 and 0<=k<=m.

Proof of necessity: the even Xi has the centered paired Hadamard product; equivalently X, of order at most 1/2, has genus-zero product in its squared-zero variables. Write w for one member of each nonzero pair w,-w of centered zeros, with multiplicity. The usual zero count gives sum |w|^-2<infinity, so
    X'(u)/X(u)=sum_pairs m_w/(u-w²)
normally on compact sets away from its discrete pole set. No numerical zero is supplied to the constructor. Under RH take w=i gamma, gamma>0, hence
    h_n=sum_(gamma>0) m_gamma/(A+gamma²) * [A/(A+gamma²)]^n.
This is exactly a finite positive measure at x_gamma=A/(A+gamma²) in (0,1). Its total mass is h_0, not zeta(-1); all finite differences are strictly positive under RH. The countable Hausdorff theorem (finite positive mass version, obtained by normalizing h_0>0) is precisely (ii) iff (iii).

Proof of sufficiency: from (ii) the function
    H_mu(v)=int_[0,1] (1-vx)^-1 dmu(x)
is holomorphic on C minus [1,infinity), and equals the Taylor germ H near zero. The actual H is meromorphic throughout C by X entire, with nonremovable poles at v=1-w²/A for every centered squared zero (residue -m_w/A, nonzero). The meromorphic identity theorem implies none of these poles can occur in the cut-plane domain, since H_mu is holomorphic there. Hence w² is real and nonpositive, forcing Re w=0. This proves RH; no prior positivity assumption or circular construction. This is a proof-equivalent criterion rather than an independent derivation of the sign inequalities from prime data. Positivity of finitely many moments does not imply it.

This is a different coordinate for the classical CS-05 passive-response criterion. In right-half-plane centered variable z, the logarithmic derivative Xi'/Xi equals 2z X'(z²)/X(z²). Under RH it has the conservative oscillator representation of CS-05. Our moment representation rescales the squared spectral frequencies into a bounded interval at the particular completed -1/2 reflection anchor (meaning s=-1 reflected to s=2, not the single point s=-1/2). The representation uses the completed source, not a physical Hamiltonian inferred from the value -1/12.

## ZR-05 — CUCC finite probability sheets of the reflected source (PROVED LOCAL)

For m>=0 and 0<=k<=m define
    W_(m,k)=binom(m,k) sum_(j=0..m-k)(-1)^j binom(m-k,j) h_(k+j).
Under (ii) these are the weights of the binomial observation of x with measure mu:
    W_(m,k)=int binom(m,k)x^k(1-x)^(m-k) dmu(x).
By the binomial identity, the sum of W_(m,k) over k is h_0, even before positivity is assumed. They have the exact thinning transport
    W_(m,k)=[(m+1-k) W_(m+1,k)+(k+1) W_(m+1,k+1)]/(m+1).
This follows by splitting the integrand with 1=x+(1-x), or formally from the polynomial identity applied to the moment functional. If all weights are nonnegative, W/h_0 are probability arrays. Their nonnegativity at all depths is precisely (iii) in ZR-04 by taking m=n+k. Under the positive measure representation the normalized binomial sampling law of k/m approaches mu/h_0; one explicit coupling takes a draw x and m conditionally independent Bernoulli(x) trials, giving mean squared deviation E[(k/m-x)^2]<=1/(4m). These are declared reference instruments, not actual independent measurements of an unknown zeta zero. This gives a precise arithmetic-source probability-transport criterion for global passivity: all finite sheets must be legal positive laws AND have the exact completed-source moments. The finite coarsening consistency itself is automatic and does not prove positivity. The binomial count law is distinct from the divisor law of ZR-02; their common normalization anchor does not make their measures identical.

## ZR-06 — source-only interval evaluation at s=2 (PROVED finite certificates)

The code zeta_anchor_probe.mjs uses the completed identity
    M(z)=Xi'(z)/Xi(z)
        =1/s+1/(s-1)-(log pi)/2+psi(s/2)/2+zeta'(s)/zeta(s),
    s=1/2+z,
and H(v)=M(a sqrt(1-v))/(2a sqrt(1-v)).
No Euler-product continuation to s=-1 is used. Near s0=2, zeta'/zeta is the genuine absolutely convergent von Mangoldt log derivative -sum Lambda(n)n^-s. For precise derivatives at s0, accelerate the equivalent integer Dirichlet series using Euler–Maclaurin, rather than truncate a prime tail with large log powers at Re s=2. This is the exact same Euler source by the classical identity on Re s>1, and no spectral positions are input.

For integer s0>=2 and |x|<=1/2, use N=32,J=10 and
    zeta(s)=sum_(n=1..N-1) n^-s + N^(1-s)/(s-1) + N^-s/2
            +sum_(j=1..J) B_(2j)/(2j)! (s)_(2j-1) N^(1-s-2j)+R_J(s).
The periodic Bernoulli remainder obeys
    |R_J(s)| <= [2 zeta(2J)/(2 pi)^(2J)] |(s)_(2J)| N^(1-Re s-2J)/(Re s+2J-1)
             <= 4 prod_(j=0..2J-1)(s0+1+j) /
                [6^(2J) N^(s0+2J-2) (s0+2J-2)] = R_bound.
Here zeta(2J)<2, pi>3 and Re s>=s0-1/2. Cauchy's integral formula then bounds the k-th Taylor COEFFICIENT error by 2^k R_bound. The code uses outward fixed-grid integer intervals at scale 10^48, exact rational Bernoulli constants, Machin's formula for pi with alternating arctangent remainder, geometric atanh series for log after dyadic reduction, and the Euler–Maclaurin alternating remainder for Euler gamma at N=64. For the Taylor expansion psi(1+x/2)/2 use constant -gamma/2 and coefficients (-1)^(k+1) zeta(k+1)/2^(k+1), k>=1. Pole terms retained. Divide zeta derivative and zeta power series formally; use coefficients through order six only, deriving zeta through order seven. The unused final derivative coefficient is not claimed correct. Substitute the exact binomial series a(sqrt(1-v)-1), and multiply by (1-v)^-1/2/(2a). A second formal route integrates M into the normalized log Xi germ and differentiates after substitution, checking interval agreement. They share the original zeta intervals and are not independent spectral data.

Source calibration: zeta(2) overlaps the independently evaluated pi²/6 interval. At s=2 the separate prime-power sieve through512 (117 actual atoms, no fake six) evaluates -zeta'/zeta with positive omitted tail at most (log512+1)/512 (integral of log x/x²). This independently brackets the M(3/2) value from the complete Euler–Maclaurin source. Adding a counterfeit single von Mangoldt atom at6 of weight log6 would shift h_0 by -log6/108, strictly nonzero. Replacing n^-s by n^(-s-1/2) in the prime logarithmic derivative shifts h_0 upward by (1/3)sum Lambda(n)n^-2(1-n^-1/2)>0, already certified in sign by the n=2 term. These are analytic mutation controls for the normalization, not a newly executed matched-conductor non-Euler sign comparison. The prior full-source fake6 and wrong-half-density interval controls are preserved in VB-07.

Executed JS intervals through order6:
    h0 = 0.02302207717666689...
    h1 = 0.00008220091943832246...
    h2 = 0.0000007077086641922219...
    h3 = 0.000000007231848759857183...
    h4 = 0.00000000007793484773300799...
    h5 = 0.0000000000008563669998039008...
    h6 = 0.000000000000009482911858060645...
All displayed decimals are approximations only; exact scaled integer interval endpoints in zeta_anchor_receipt.json. All 28 complete-monotonicity differences with n+k<=6 certified strictly positive. Seven Hankel matrices [h_(i+j+shift)] with shift=0,1 and dimensions<=4 using only available orders had strictly positive outward LDL pivots. The seven matrices include the two size-one cases. Consequently all Bernstein sheets through depth6 are rigorously positive. No claim beyond the computed range. An independent local mpmath calculation at 90 decimal digits of the log xi germ gives all seven decimals inside their exact interval enclosures (exact decimal-in-interval comparisons after readback). That second evaluation is a diagnostic, not a second rigorous interval computation.

## ZR-07 — same anchor and all prescribed finite jets can hide spectral defects (PROVED LOCAL control)

For any m>=1 use the normalized polynomial multiplier P_m(v)=1+v^(2m) in the reflected squared coordinate v=1-u/A. Multiplying X(u) by P_m(1-u/A) preserves its value at u=A, hence both completed anchors xi(2),xi(-1) in the even z picture. It also preserves the Taylor coefficients of H(v) through index 2m-2, since the additive logarithmic derivative correction is
    -2m v^(2m-1)/[A(1+v^(2m))].
Its first nonzero coefficient is negative. The zeros of P_m in v satisfy v^(2m)=-1, so they are nonreal. They create genuine off-axis zeros of the modified even entire Xi (in the wider plane, not necessarily in the actual zeta strip). Multiplication cannot cancel an existing entire zero. This is an explicit computable matched-anchor, matched-finite-jet countermodel to a generic inference from such data. It is NOT a zeta Euler product with the correct Gamma conductor or a substitute for the actual source. It refutes neither RH nor the authentic all-order criterion. It shows exactly why the value -1/12 and any fixed finite collection of its neighboring completed jets do not alone pay global passivity. The load-bearing missing step is proving all finite sheets positive from the authentic completed prime source.

## ZR-08 — validation, scope and next step

Executed exact connector JS zeta_anchor_probe.mjs: 338350 actual residue-pair gcd counts for N=1..100, 482 divisor weight checks, 482 projective gcd push comparisons (all divisors M|N), source intervals, all 28 differences, seven Hankel positive LDL certificates, completed log/derivative transport consistency, 117-atom prime source bracket. Its simple 32 index/negative-coefficient sanity checks are not independent polynomial evidence. Executed independent local Python zeta_anchor_independent.py: 90-digit completed log xi diagnostic, 119 exact rational Bernstein transport cases for specified finite measures, 32 exact polynomial-mutant logarithmic derivative expansion checks. Executed blob 064b316d0e83898d7ebc030616c48a6cbff466b8 matched committed readback; all seven diagnostic decimals exactly compared inside source intervals, receipts retained separately. Two implementations authored by the same model, not independent human review. No nontrivial zero positions used.

Disclosed within scope: ZR-01 exact finite parts and positive reflected Euler normalization; ZR-02 finite prime Green law and quantitative cofinal integer coupling; ZR-03 reflected completed anchor; ZR-04 all-order moment equivalence to RH; ZR-05 exact finite-sheet transport; ZR-06 scoped interval certificates; ZR-07 finite-jet obstruction. Refuted: an anchor scalar alone, or arbitrary finite jets of a normalized even entire function, entail the global passive response; a negative regularized constant is a negative ordinary energy sum. Unpaid independent theorem: prove all source-derived Hausdorff differences nonnegative, or an equivalent source-specific global estimate, without assuming RH. Next discriminating probe: exploit the original prime/Gamma/pole contribution to the binomial difference functional, explicitly bound the residual after transport at the reflected anchor, and test the actual source mutants and matched-conductor non-Euler comparison. Do not reset the prime source, identify the finite Green gcd law with the zero moment law, or substitute the positive reference spectrum of a circle for the true completed spectral support. No full checkout, root provenance/unit/observer/ordinal/Lean suite, or external formal proof replay. Hosted CI checked separately. No main/core/archive/canonical ledger edits, merges, tags or releases.
