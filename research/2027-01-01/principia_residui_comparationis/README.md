# PRINCIPIA RESIDUI COMPARATIONIS — activated Stokes carry and arithmetic loop lift

2027-01-01. Additive sequel to [COHAERENTIAE COMPARATIONIS](../principia_cohaerentiae_comparationis/README.md) (CC), [MOBILITATIS CAUSALIS](../principia_mobilitatis_causalis/README.md) (MC), and [INTERPOSITIONIS CUCC](../principia_interpositionis_cucc/README.md) (IC). User asks to connect actual analytic cochains to the full source-locked arithmetic diagram while preserving relations involving fixed arbitrary mixed-period coefficients. We prove an actual arithmetic loop comparison for a finite, explicitly retained elliptic Stokes sector; derive its complementary real carry and an exact coefficient-equivariant cubical homotopy. Neither the full open-path comparison nor the zero-to-energy lift is assumed or claimed. No new claim of transcendence, or priority over classical Borel/Tate identities.

## RC-01. Actual activation shift and the reflected moment history

Use the authenticated conductor-32 curve E:y^2=x^3-x and weight-two modular form f identified in CC (LMFDB https://www.lmfdb.org/EllipticCurve/Q/32/a/ and https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/32/2/a/a/). Set
    F(u)=f(i u/(2pi))=sum_(n>=1) a_n exp(-nu), A=4pi^2/32=pi^2/8.
All source labels are the original integer n, including zero coefficient slots. CC's exact eta inversion gives
    F(u)=A/u^2 F(A/u).
F is positive for u>0 by the eta product, and rapidly flat at zero with all derivatives (differentiate the inversion and normally convergent exponential series); it decays exponentially at infinity with all derivatives. The Hecke coefficient bound |a_n|<=d(n)sqrt(n) follows from Hasse at good primes and the local recurrences, including the zero even coefficients; hence sum |a_n|/n^2<infty.

For delta>0 put L_delta(s)=sum a_n exp(-n delta)n^-s and B(delta)=L_delta'(1). The same analytic clock has
    L_delta(s)=1/Gamma(s) int_0^infty u^(s-1) F(u+delta) du  (Re s>0),
    B(delta)=int_0^infty (log u+gamma)F(u+delta)du.
At delta=0 these give the actual analytically continued L_E(s) and B(0)=L_E'(1). Dominated differentiation of the integral at delta>=0 up to any fixed shift order follows from the flatness and exponential decay just proved. Repeated integration by parts, both endpoints zero, gives for k>=1
    B^(k)(0)=-(k-1)! int_0^infty u^-k F(u)du.
The actual moment at 1-k equals the reflected positive moment:
    int u^-k F(u)du = A^-k int u^k F(u)du = A^-k k! L_E(k+1).
Thus
    B(delta)=B(0)-sum_(k=1)^m (k-1)! L_E(k+1)(delta/A)^k + O_m(delta^(m+1)).
Here the constant is bounded explicitly by sup_(0<=v<=delta0) int |log u+gamma||F^(m+1)(u+v)|du/(m+1)! for fixed delta0 and fixed m. These are one-sided smooth derivatives, not analytic ones. Since L_E(k+1)->1 (absolute coefficient bound), the formal Taylor series has zero radius. The factorial coefficient growth has a direct clock origin; dropping the beyond-all-orders carry is not legitimate. L_E(1)-L_delta(1)=int_0^delta F, flat at zero. The first derivative of the L-channel at its center is CC's actual xi after conductor correction; the Borel derivative series alone forgets B(0). The fixed original boundary must be retained.

## RC-02. Borel poles literally return the marked arithmetic tape (disclosed)

For the correction series B(delta)-B(0), use the shifted Borel convention delta^k -> w^(k-1)/(k-1)! and Laplace inverse int_0^infty exp(-w/delta) ... dw. By absolute convergence and exchanging over |w|<A,
    Bhat(w)=-sum_(k>=1) A^-k L_E(k+1) w^(k-1)
            =sum_(n>=1) a_n/[n(w-An)].
The latter sum converges locally normally off the indicated poles: on a compact set the tail is bounded by constant times sum |a_n|/n^2. This is a meromorphic continuation of the actual formal Borel transform; the pole at An has residue a_n/n (no pole if a_n=0). In the native rescaled Borel address z=w/A,
    R(z)=A Bhat(Az)=sum_(n>=1) a_n/[n(z-n)].
This is an actual integer-address resolvent, not a fitted spectrum. At the first birth n=1, a_1=1, so the first pole is compulsory. The complex parameter A=pi^2/8 is the verified reflection scale, not an additional independently assumed period.

Let delta be in a small nonzero sector above or below the positive real ray (|arg delta|<pi/2, arg delta !=0). Integrate Bhat along w=delta t, t>=0. For each n the integration by parts identity
    int_0^infty exp(-nu) log(1-delta u/A)du
       = int_(arg w=arg delta) exp(-w/delta) a_n^0/[n(w-An)]dw
holds with a_n^0=1 (principal log continued from u=0); substitute w=n delta u after integrating by parts. Summing with a_n gives
    S(delta)=int_0^infty F(u) log(1-delta u/A)du.
For a ray separated from the real poles, the Borel integrals are absolutely summable by sum |a_n|/n^2, and the log integrals too (near u=0 log=O(u); away from zero the series is exponentially summable). For a fixed real positive delta the lateral limits of the log expression exist, by local integrability of the logarithmic singularity at u=A/delta and the exponential tail. For upper delta, log(negative-i0) has imaginary part -pi; for lower delta, +pi. Keeping these conventions:
    S_+(delta)-S_-(delta)=-2pi i int_(A/delta)^infty F(u)du.
By the exact Fricke substitution this equals
    -2pi i C(delta), C(delta)=int_0^delta F(v)dv
                            =sum_n (a_n/n) exp(-An/delta).
C(delta)=L_E(1)-L_delta(1) is actual lost center-value carry. This is exact, not just leading asymptotic Stokes terminology. In particular the Stokes signal is tied to the same activation history and boundary amplitude.

The real carry matters as well. Substitute u=A/v in S(delta), so F(u)du=-F(v)dv with reversed limits. The mean S_med=(S_++S_-)/2 is the integral of F(v) log|1-delta/v|. Define
    C_log(delta)=int_0^delta (log(delta-v)+gamma)F(v)dv.
Then the actual original shifted logarithmic derivative satisfies
    B(delta)=B(0)+S_med(delta)-C_log(delta).
Proof: B(delta)=int_delta^infty (log(v-delta)+gamma)F(v)dv, split B(0)+S_med at delta. No provenance loss: both flat C and real logarithmic C_log must be kept, and the constant B(0) comes from the actual comparison or another boundary normalization, not from the formal Borel series. Although these carries are exponentially flat as delta->0+, they can be arithmetically observable. The formula uses exact analytic operations; no claim that full infinite residues belong to the mixed period field or that arbitrary exponential periods are ordinary periods.

## RC-03. Actual finite arithmetic loop lift with fixed spectators (disclosed)

Choose a rational terminal color r in (0,1), and synchronize the original shift by delta=A/(-log r). Then exp(-An/delta)=r^n *exactly*. The forward Abel color exp(-delta) need not be rational; do not assume both exterior colors independently rational at a fixed shared interior clock.

For a fixed finite marked birth set I let R_I(z)=sum_(n in I) a_n/[n(z-n)]. The **actual weighted Borel 1-form** on the punctured complex plane is r^z R_I(z) dz, r^z=exp(z log r) with real log r. Its finite loop residues are precisely rational b_n=a_n r^n/n. The rational algebraic 1-form
    omega_(I,r)=sum_(n in I) b_n dz/(z-n)
on X_I=A^1_Q minus the marked rational points n has exactly the same periods around every closed loop: their difference is entire and hence has an entire scalar primitive. This equality is exact by Cauchy residues, not an approximation or a replacement of a non-algebraic open path by an algebraic one. The entire primitive need not be algebraic, and the two forms need not agree on open paths. For the full R, the same result holds on finite simply connected regions containing only the retained punctures, for loops not surrounding others. The source label at a zero coefficient survives, but gives zero observable residue.

Explicit Betti loops gamma_j about j, de Rham forms dz/(z-n), and actual comparison pairing
    int_(gamma_j) dz/(z-n)=2pi i delta_(jn)
give the diagonal Tate comparison. The weighted forms' loop matrix factors through this actual rational matrix. Tensor this loop diagram with ANY fixed actual mixed coefficient object with comparison P_infty and all its rational morphisms; naturality and Fubini of the tensor pairing give the same readings in both weighted and rational presentations, P_infty acts on the external factor alone, with coefficients fixed. No reduction of P_infty or moving its entries. For any finite rational loop-selection/aggregation matrix U, let R=U diag(b_n), so a coefficient vector c in M^I satisfies vanishing of the selected numerical loop readings iff R c=0 over M, since the common Tate period 2pi i is nonzero. A rational basis of ker R therefore parametrizes every actual scalar relation among these readings by base change to M. Rational kernel coefficients are obtained by fixed rational operations; arbitrary c is not assumed in an integral lattice. This is an exact zero-to-rational-kernel lift in the declared finite loop sector with arbitrary fixed scalar mixed-period coefficients. It does not claim that c coming from arbitrary comparison entries has zero *precomparison* tensor, or that every actual mixed-period numerical relation lifts as a morphism. Tate colors in particular can be correlated, not independently movable on duplicated copies; the full paper requires local hinge comparison with relative coefficient density, not just homologous loops.

No imaginary or real carry discarded: sum of retained jumps is -2pi i sum_(n in I)b_n in the orientation in RC-02, and the omitted tail is explicit by the exponential coefficient series. The real C_log is retained but has no corresponding finite rational-loop representation here. This tells precisely which part of the infinite Borel signal interior can be arithmetically transported without paying an arbitrary new motive.

## RC-04. A universal carried relative cubical contraction (disclosed)

Let R be any commutative ring and W an external R-module, with any coefficient maps E (including integral operand equations or fixed analytic evaluation). On a subdivided oriented interval of N edges, take relative C^0 (endpoint values zero, inner vertices) and C^1 (edge values). Delta f has edge f_j-f_(j-1); augmentation sigma(a)=sum all edge values, i picks the last edge with a declared original mark. Define h(a)_j=sum_(i<=j) a_i for j<N, endpoints zero. Then
    Delta h = 1-i sigma on C^1, h Delta=1 on C^0;
    Delta h+h Delta=1-P, P=i sigma (zero on degree 0).
In particular signed carry is explicit, no division, and all maps commute with external E and base change. Norm on real/complex inputs: ||h||_(1->infty)<=1, ||h||_(1->1)<=N-1. An approximate relation has precisely one terminal remainder sigma(a), not a fictitious closed zero.

For any fixed d-fold product, use the graded tensor differential and homotopy
    H=sum_(i=1)^d P_1 tensor ... tensor P_(i-1) tensor h_i tensor 1... tensor 1,
with Koszul signs on evaluation. Direct telescoping Delta H+H Delta=1-P_1 tensor ... tensor P_d. Thus every top cochain is its carried coboundary plus a single marked terminal product cell containing its total augmentation. On the ker E factor it has the same formula (no new exterior variables, no reset); ||H||_(1->1)<=sum_i(N_i-1), a polynomial bound for elementary finite grids. It works integrally and mod every modulus, no averaging or inverses. The tensor is the full grid with independent clock axes; it does not prove a shared source actually realizes all needed independent arithmetic hinges. Keep cell edge labels, boundary orientation, all carries and output remainder, no quotient discards it.

For actual scalar analytic cochains CC, evaluated numeric zero therefore yields an explicit relative analytic coboundary, with primitive commuting with fixed operand equations when those equations hold coefficientwise. For a precomparison coefficient module W with actual evaluation ev:W->C, the original terminal residue is a vector b in W. Numeric zero is ev(b)=0, not b=0. Suppose S_arith is a declared submodule of numerically zero vectors whose arithmetic witnesses are known. The exact unresolved obstruction is the class b mod S_arith in ker(ev)/S_arith, plus whether the analytic primitives and coefficients have genuine arithmetic representatives with the required cost. Adding all ker(ev) as relations would assume the desired theorem; it can be done on the rational loop sector RC-03 by its known rational equations, not on arbitrary actual mixed open-path comparison. No analytic primitive is automatically an arithmetic primitive. This is the common elementary contraction, not the paper's vertical cochain matching or energy rank theorem.

## RC-05. Precision firewall and next dependency cut

A tiny numerical value is not an arithmetic zero, even with integral reductions possible. Example 1/(1+ell^k*2^(N^2)) tends superexponentially to zero while congruent to 1 modulo ell^k. A native stronger control: take r=2^-N with ell odd. First marked Tate loop residue b_1=r is a positive exponentially small scalar with unit reduction at any odd ell and any depth. Analytic flatness does not make the arithmetic signal disappear. Thus a naive passage from an approximate zero of CC to residual cochains is refuted *inside our actual residue family*. The elementary contraction in RC-04 exposes rather than hides the one terminal remainder. Over a fixed rational lattice with denominator D, a proven bound |x|<1/D forces scalar x=0; arbitrary actual mixed-period coefficients have no such automatic bound. Even for rational loop coefficients denominators can grow with the precision; one must pay the actual common cost as in MC. Never reduce complex periods themselves.

Paper XXIX (verified blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f, https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex): lines 62370–62510 insist on equations with controlled representations, 62511ff define analytic precision and dynamic equations, 70618–70720 move from actual numerical reading to an energy kernel, 71230–71330 keep coefficient indices external through paid transport and terminal selection. RC-03 supplies a concrete actual arithmetic contour subdiagram, RC-04 supplies a coefficient-equivariant exact carried contraction and finite polynomial primitive bound, RC-05 identifies why they do not decide the actual zero of an arbitrary mixed coefficient polynomial. Remaining hole: build an actual arithmetic realization of the COMPLETE source-locked open-path cochains (including B(0), real flat carry, theta/zeta boundaries and actual mixed coefficient comparison), and a uniform admissible energy/precision transfer and true independent sensor access. At every fixed polynomial degree, track the top pair prescriptions, fixed initial comparison, all boundary terms, and a costed null witness in the same operand diagram. No inference of transcendence from Borel poles, an equality of loop periods, or an approximate vanishing.

Hole contract: target exact numerical zero-to-arithmetic guard for any finite polynomial in the desired L-coefficients over M; currently open. Proven subedges actual finite Tate loop map, relative interval contraction commuting with arbitrary external coefficient maps, exact beyond-all-orders carry in elliptic channel. Weakest sufficient future target is actual numerical relation at infinity -> top signal zero in the energy quotient for the degree-one zeta pair and elliptic trace channel, all finite polynomial sizes; then use MC's guarded rank comparison with adequate relative colors. Hostile probes first birth analytic-flat/residue-unit, nonzero precomparison vector killed by numeric evaluation, changed terminal clock anchor, open versus closed paths and correlated duplicate hinges. No claim that the remaining lifting statement is merely a standard formal cochain operation.

## Reproduction and claim states

Run python3 probe.py (Python, mpmath 1.3). Exact tests: 314 basis homotopy/norm checks, 1,884 modular ring checks, 320 rational residue checks, 1,280 fixed external scalar checks, 80 small nonzero residual mutations and 64 first-birth unit controls. Numerical tests: six reflected moments, independent center integral, three real median and jump-carry reconstructions at rational r=1/2,1/8,1/32 (35-digit working precision), finite-order asymptotic diagnostics. Observed residual errors, not certified intervals. Analytic equalities follow from the derivations, not the script. No full checkout, CI, Lean or arbitrary mixed-period zero lift claimed. Classical tools are combined with the actual native integer coefficient tape; no priority claim.
