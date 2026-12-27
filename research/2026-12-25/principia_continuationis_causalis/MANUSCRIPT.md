# PRINCIPIA CONTINUATIONIS CAUSALIS
## Native analytic continuation, divergent boundary data, monodromy debt and chronological pole rigidity

**Research-only, 2026-12-25.** Exact parent ANCORAE RELATIVAE #1060, commit `2ecbf25b0ec38b3fb5a9b6bb97a71ce900bdb9d4`, tree `ba067d65402d8772e39faddcea9f5a4fe636f311`. No imported source modified; no claim of priority for classical analytic continuation, beta/gamma, Euler equations, cyclotomic algebra or Mellin transforms. New results are their coupled specialization to the literal signed BBP cut, actual chronological cutoff and retained anchor.

### 0. Source, types, and steelman

The proposed twisted causal rails are formalized as two lawful computational reports of a marked arithmetic object. An analytic law can determine an infinite sequence by a finite specification; an analytic germ can be continued along admissible paths. Neither assertion makes a finite list of samples an oracle for an arbitrary infinite continuation. The continuation need not be single valued; changing a regularization or omitting a pole residue can lose information. CUCC (docs/CUCC.md, CNJ-01, CP-03) is the realized common-mark report, not independent sampling, physical contact, or a claim of equivalence of all interpretations.

Use b=16, the literal AP/AR signed lane set (l,c_l)=(1,4),(4,-2),(5,-1),(6,-1), and this dossier's **zero-based** g_J=AP.force(J+1):

    g_J=Σ_l c_l/(8J+l),    M_(J,r)=Σ_(i=0)^r (-1)^i binom(r,i) g_(J+i).
    E_J=M_(J,1), H_J=M_(J,2).

AR-01 proves their positive moment form. Write
    p(u)=4-2u³-u⁴-u⁵=(1-u)(4+4u+4u²+2u³+u⁴),
    g_J=∫_0^1 u^(8J)p(u)du,
    M_(J,r)=∫_0^1 u^(8J)(1-u^8)^r p(u)du.

AR/AP native cut J_j is the greatest J>=0 with m b^(j-J)g_J >= b-1 for observer level k>=1, m=b^k-1, and integer clock j>=0. The next cut increments by zero or one. The authentic normalized upper reference, as opposed to the raw BBP prefix without the tail, is

    C_J=(b-1)Σ_(i<J) b^(-i-1)g_i+b^(-J)g_J,
    Ω_j=m b^j C_(J_j),
    f_j=m b^(j-J_j) E_(J_j) (J_(j+1)-J_j).

Preserve the raw states, exact Γ_j=frac Ω_j, W_j=floor Ω_j, signed w_j, orientation, cut, source and all four lanes. AR-04: C_(J+1)-C_J=-b^(-J-1)E_J, and T_-1 of a same-force error is its initial boundary impulse. DLG-01/02 interpret finite analytic order on actual chronological force words. We explicitly distinguish four variables: raw clock j, source cut J, generating coordinate z, and analytic shape s (also use σ for the chronological compensation Dirichlet exponent). None is silently physical elapsed time. GI/AR holonomy on finite affine decks and this complex analytic monodromy are different operations linked by the same source, not identical group representations.

## CC-01 — Exact source germ, finite-law rigidity, and causal boundary equation

**DISCLOSED.** Let a_l=l/8 and for complex s define

    I_(l,s)(z)=Σ_(J>=0) (s)_J z^J/[J!(8J+l)],
    F_s(z)=Σ_l c_l I_(l,s)(z).
    G(z)=F_1(z).

For |z|<1 these series converge locally uniformly in (s,z); indeed
    I_(l,s)(z)=(1/8)∫_0^1 t^(a_l-1)(1-zt)^(-s)dt,
    F_s(z)=∫_0^1 p(u)(1-zu^8)^(-s)du.

Binomial expansion and uniform domination on compact subdisks prove the equality. On the slit plane C minus [1,∞), use the log branch continuous from z=0, and the same integral defines holomorphic z, entire s (locally bounded logarithm and t^(a_l-1) integrable). This is a selected common analytic branch, not all possible continuations.

For D=8z d/dz the four **literal** Euler lane equations are

    (D+l) I_(l,s)=(1-z)^(-s).

Coefficientwise proof or differentiation under the integral. On a simply connected marked domain avoiding 0 and 1 with a branch of log z, the solution affines have homogeneous directions z^(-l/8). On the principal germ at 0 only the particular solution holomorphic there survives, since no nonzero homogeneous solution is holomorphic at 0. For G, apply the commuting product of the four Euler factors:
    [prod_l(D+l)]G=Σ_l c_l [prod_(m!=l)(D+m)] (1-z)^(-1).
Its homogeneous space is exactly span_l z^(-l/8) (constant coefficient ODE after setting log z as coordinate, distinct roots). Four covariantly transported Euler jets at one nonzero point identify the four homogeneous coefficients by an invertible Vandermonde matrix. In this analytic representation, causal differentiation can hide a boundary mode, but differentiation **and** the boundary jet are lossless within the solution class.

**Finite-law observability, not finite-sample omniscience.** If the four l are admitted but c_l unknown, any four distinct nonnegative exact J samples of g determine all four coefficients. If two choices agree, their difference is a rational function of J with denominator prod_l(8J+l) and numerator degree at most 3; four distinct zeros force that numerator and the four residues to vanish. The finite model law therefore fixes the whole germ. Four samples without the model do not; e.g. add z^N to a Taylor series agreeing through order N-1, or take a finite Taylor polynomial of G, which is entire and has radically different continuation. The inverse system of actual finite jets has a convergent germ on |z|<1 by the known estimates 4/[(8J+1)(8J+2)]<=g_J<=15/[(8J+1)(8J+2)] and radius exactly one. Pointwise agreement of all sufficiently long finite prefixes is not global uniform convergence through a branch point.

On the universal path cover of C\{0,1}, the Euler equations continue along every finite avoiding path, carrying right-hand-side log and homogeneous integration constants. At z=0 the original regular sheet alone is selected by holomorphy and the pole law. A continued sheet may have a homogeneous singularity there; it cannot always be reset to the principal origin.

## CC-02 — Genuine Gamma lift and the finite model at negative orders

**DISCLOSED.** For Re s>0 and |z|<1 the source cut's infinite Mellin lift is

    K(s,z)=∫_0^∞ v^(s-1)e^(-v) Σ_(J>=0) g_J (zv)^J/J! dv
          = Γ(s) F_s(z).

Justification: g_J positive bounded, dominate by v^(Re s-1)e^(-(1-|z|)v), integrate termwise. Equivalently integrate against p(u) with e^(-(1-zu^8)v). This does not define that original real integral for arbitrary s,z. The continuation on each marked z path is meromorphic s, with possible simple poles at s=-n (n nonnegative) and residues

    Res_(s=-n) K(s,z)=κ_n P_n(z),  κ_n=(-1)^n/n!,
    P_n(z)=F_(-n)(z)=Σ_(J=0)^n (-1)^J binom(n,J) g_J z^J.

P_n is a genuine finite polynomial, identical after every z continuation, and nonzero as a germ (P_n(0)=g_0). Some individual points can have removable poles. The cancellation of Γ poles in F_s and the possible disappearance of a residue at a point are different operations. If z≠0, binomial inversion recovers g_n from P_0,...,P_n:
    g_n z^n=Σ_(i=0)^n (-1)^i binom(n,i) P_i(z).
Proof: sum the nested binomial coefficients, using (1-1)^(n-J). Thus the exact negative-order family is a complete sequence codec, but a finite list only accesses a finite prefix absent the prior source law.

This extends the DLG formalism in a **cut** generating coordinate, not by pretending the actual chronological f words are simply all g_J in reverse. On each authentic finite chronological word, DLG-01's normalized Gamma polynomial and its negative order inverses apply unchanged to the reversed marked impulses. Finite word shape continuation is entire for the normalized polynomial, meromorphic after Γ; finite z polynomials have no complex monodromy. The infinite source law and oriented analytic paths supply the new branch carry. Keep the finite history, the cut clock, and the continuation separately marked.

For any analytic normalized word F_s, define its Laurent finite part FP at s=-n in the canonical coordinate s+n and the specified Γ factor. From the integral recurrence for Γ and its expansion Γ(ε)=1/ε-γ_E+O(ε), iterating Γ(s+1)=sΓ(s) yields
    FP_(s=-n) Γ(s)F_s = κ_n[∂_s F_s|_-n + (H_n^harm-γ_E)F_-n],
where H_n^harm=Σ_(i=1)^n 1/i, distinct from the second force difference H_J. Retain the residue and the full regular germ alongside its finite part. Multiplying the Mellin representation by e^(τ(s+n)) leaves the residue but changes the finite part by τ times the residue: the normalization is a mathematical input. Finite-part regularization is not an ordinary divergent sum.

## CC-03 — Eight-sheet source continuation and complete integer monodromy quotient

**DISCLOSED, s=1.** Put w^8=z and ω=e^(2πi/8), ρ_a=ω^a, a=0,...,7. On the lift w near a positive base point w0 in (0,1), fix logs by continuation from w=0. Substitute v=w u:
    I_(l,1)(w^8)=w^(-l)∫_0^w v^(l-1)/(1-v^8)dv
      = -1/(8w^l) Σ_a ρ_a^l log(1-w/ρ_a).

The rational integrand has simple poles with residues -ρ_a^l/8; the displayed partial fraction sum agrees by its poles and decay (difference entire rational vanishing at infinity). Integral constant chosen so original germ at 0 is regular. Alternatively Taylor-expand the logs and use the root sum, recovering exactly (8J+l)^(-1) times w^(8J). Every factor and sign is original. No selected digit input, no zero positions.

For a closed lifted path in w avoiding 0 and the eight roots, record its integer windings ν_a about ρ_a. Analytic continuation of log(1-w/ρ_a) adds 2πi ν_a (positive orientation counterclockwise). Hence with N(X)=Σ_a ν_a X^a the branch difference from the regular germ is

    ΔG(w^8)=-(2πi/8) Σ_l c_l w^(-l) N(ω^l).

The homogeneous modes are independent over constants as germs, not necessarily at a single point. Thus two winding vectors give the same G germ iff their difference satisfies N(ω^l)=0 for each original l. The primitive-root classes in l=1,5; l=6; l=4 correspond precisely to cyclotomic polynomials Φ8=X^4+1, Φ4=X²+1, Φ2=X+1 (irreducibility of Φ8 follows e.g. Eisenstein after X->X+1, the others elementary). Since N has integer coefficients, their product divides it over Q. Product S(X)=1+X+...+X^7, deg seven; deg N<=7. Thus N=cS with c integer.

**Exact monodromy blindness:** the observed branch space is Z^8 / Z(1,...,1). Its kernel is precisely uniform winding, not arbitrary information erasure. The four lane or four Euler-jet observations determine the 7-dimensional integer quotient; c_l are nonzero, and residue polynomials mod Φ8,Φ4,Φ2 determine N mod S by polynomial CRT. For an additional marked total W_mon=Σν_a (distinct from raw BBP W_j), the representative ν with ν_7=0 can be completed uniquely by adding (W_mon-Σν)/8 to every coordinate; integrality is a consistency condition. By prod_a(1-w/ρ_a)=1-z the total is exactly the winding of the branch divisor 1-z on a closed lift. All ν are realizable by oriented tiny loops around individual roots joined to the basepoint. The receipt gives eight explicit rational isolating rectangles with stems inside |w|<1, no hidden complex numerical winding decision.

Base z loops: around 0 once, continued w=w(z) rotates by ω, the regular G is unchanged, and w^(-l) multiplies by ω^(-l). Hence a winding label rotates ν_a -> ν_(a+1) (in fixed returned root labels). A positive principal loop around 1 adds e_0. These actions generate the affine semidirect action Z^8 ⋊ C8 on full marked winding, and after forgetting uniform winding the corresponding quotient action; conjugating the translation by rotation gives every coordinate translation. The cut germ has no rotor dependence until a nontrivial branch is transported. Around 0 eight rotations return the root; path words with different ordering may have equal reduced winding reports. In particular the commutator of the rotation and e_0 translation gives a difference of two unit vectors of total zero, nonzero in the native germ. A total winding alone is insufficient. All original path words and endpoint/root marks must be retained if full homotopy rather than this abelianized analytic report is desired; we do not assert the branch germ recovers a nonabelian path. Open lifts use a marked return to the reference chart before forming the winding vector.

## CC-04 — Sharp spectral winding rigidity and nonconcentration

**DISCLOSED.** Let B_l=N(ω^l) for ν real integer. Conjugate symmetry B_(8-l)=conj B_l, and the native l=1,4,5,6 plus their conjugates cover exactly the seven nonzero frequencies. Orthogonality of the eight roots gives

    E_mon=2(|B_1|²+|B_5|²+|B_6|²)+|B_4|²
         =8Σ_aν_a²-(Σ_aν_a)²
         =Σ_(a<c)(ν_a-ν_c)².

Proof: expand ∑_(l=0)^7|B_l|², use root sums 8 δ_ac, remove l=0. The final difference identity follows by expansion. A nonuniform integer vector has at least 7 unordered pairs with unequal entries: choose smallest-value subset size k in 1,...,7, and all k(8-k)>=7 cross pairs differ by at least one. Equality exactly one exceptional entry by ±1 (up to common integer). So the squared native quotient separation is at least 7, sharp, with zero only uniform. Adding W_mon² gives full norm 8Σν², a discrete exact carry energy. These are normalized lane labels, after dividing by known signed c_l and coordinate powers, not arbitrary magnitudes of G; one complex sample is not a substitute for the lane/jet report.

For exact source-frame observations perturbed by error smaller than sqrt(7)/2 in the displayed weighted norm, at most one integer winding quotient lies within that radius (triangle inequality). This is a conditional observation stability threshold, not evidence the observer can acquire exact oriented jets or arbitrary precision. Coherence here is deterministic Fourier orthogonality, not physical quantum evidence. The code verifies 3^8 bounded labels by exact Q[ω] arithmetic as a regression, but the all-integer theorem is the proof above.

## CC-05 — General Gamma-order affine monodromy, resonance and the missing carry

**DISCLOSED.** At shape s, write t=1-v in the incomplete beta form near z=1:

    I_(l,s)(z)=z^(-a_l)/8 ∫_0^z t^(a_l-1)(1-t)^(-s)dt.

This follows by substitution in CC-01 for real 0<z<1 and hence continuation on its marked branch. For Re s<1 subtract the tail from the complete beta integral. With ε=1-z, expand (1-v)^(a_l-1)=Σ_(h>=0)(1-a_l)_h v^h/h! to obtain locally

    I_(l,s)(z)=z^(-a_l)/8 [ B(a_l,1-s)
                    - Σ_(h>=0) (1-a_l)_h ε^(h+1-s)/(h!(h+1-s)) ].

Uniform convergence away from the singularity on a small marked sector follows from the convergent unit-disc series and integration. At exceptional s=h+1 use the log primitive, or take the meromorphic-in-s limit; the spurious beta poles cancel for the original I. For fixed z path I is entire in s by the Euler ODE or analytic continuation of this equality. The loop about 1 has multiplier λ_s=e^(-2πi s) on the tail, no winding about z=0. Therefore the clockwise/inverse convention aside, for one **positive** loop,

    I_l^cont = λ_s I_l + (1-λ_s) B(a_l,1-s) z^(-a_l)/8.          (CC-5)

Initially proved at Re s<1 by convergent integrals, then extended in s along the marked loop (solutions of the linear equation entire in s; the displayed beta product has removable poles). This is **affine** monodromy: the homogeneous reference is not an independently prepared physical state.

The beta connection is meromorphic in its second parameter by subtracting a finite Taylor expansion at v=0; at s=m>=1 its residue is -(1-a_l)_(m-1)/(m-1)!, so (1-λ_s)B tends to -2πi (1-a_l)_(m-1)/(m-1)!. Thus at positive integer order the action becomes an additive homogeneous translation (s=1 recovers CC-03). At noninteger rational s of denominator d, iterating this loop d times returns the branch: geometric sum cancels when λ_s^d=1 != λ_s. At negative integer order s=-n the normalized P_n is polynomial, monodromy trivial. Do not infer that its Γ-weighted finite part is trivial.

**The missing winding resurfaces at negative order.** Let L_n(z)=FP_(s=-n) Γ(s)F_s(z), κ_n=(-1)^n/n!. From CC-5,
    ΔI_l=(1-λ_s)[B(a_l,1-s) z^(-a_l)/8-I_l].
Since 1-λ_s=2πi(s+n)+O((s+n)²), Γ(s)=κ_n/(s+n)+O(1), the difference of Γ-weighted reports has *zero residue* and a *nonzero finite-part* change in general. In the reference w chart a unit winding about ρ_a gives
    ΔL_n/(2πi κ_n) =
       Σ_l c_l [B(a_l,n+1)/8] w^(-l) ρ_a^l - P_n(w^8).
This is the loop around 1 at a=0; the other root labels follow by conjugating with the base rotation (or integrating the local lifted Euler equation). All these additive changes are single-valued Laurent polynomials in the w cover, so along closed lifted paths the general formula is

    ΔL_n/(2πi κ_n) =
       Σ_l c_l [B(a_l,n+1)/8] w^(-l) N(ω^l)
       - W_mon P_n(w^8).                                     (CC-6)

This follows also by differentiating the Euler RHS at s=-n: after log(1-z) changes by 2πi W_mon its finite part adds -2πi κ_n W_mon (1-z)^n, accounting for the polynomial particular term; the homogeneous constants follow from the single loop. This proves additivity on the marked cover, without asserting the full nonabelian path is encoded. B(a,n+1)=n!/(a)_(n+1) is rational for these a (elementary integrate by parts).

At any n>=0 the polynomial part of CC-6 and the four negative Laurent exponents in w are disjoint. The constant coefficient is -W_mon g_0, with g_0=47/15≠0, so the exact finite-part **germ** determines W_mon; the four homogeneous coefficients recover B_l with nonzero rational scales, hence ν uniquely by CC-03. This is a native recovery of the missing common winding, not an invented ninth pole. For ν=(v,...,v), order-one G is unchanged, all negative-order residues unchanged, but
    ΔL_n=-2πi κ_n (8v) P_n(z).
At n=0 the missing uniform winding is precisely a nonzero constant Γ finite-part monodromy. Keep normalization, the polar residue, the regular germ, and path. Even the full family of branch-independent residue polynomials alone cannot recover monodromy; this is an explicit countermodel to treating negative-order continuations as branch-free histories.

## CC-06 — Signed differences postpone, but do not erase, the source branch

**DISCLOSED, s=1.** Put G_r(z)=Σ_(J>=0) M_(J,r)z^J. A single forward signed difference gives G_(r+1)=(1-1/z)G_r+M_(0,r)/z, hence by induction
    G_r(z)=(1-1/z)^r G(z)+ finite Laurent boundary polynomial.
The Laurent terms at 0 cancel the singularities of the displayed factor on the original germ. This is a representation change with explicit boundary data, not an assertion that arbitrary branches are regular at 0. Around 1 the boundary polynomial is single valued, so the exact monodromy is multiplied by (1-1/z)^r: no nonzero germ class can disappear for any finite r.

Near z=1 write ε=1-z and w=z^(1/8) with w near 1. Only the ρ_0 term of CC-03 contains the log singularity, log(1-w)=log(1-z)+analytic function near 1 (ratio nonzero). The coefficient is -(1/8)Σ_l c_l z^(-l/8). Since Σ c_l=0, Σ l c_l=-15, this equals (15/64)ε+O(ε²). Consequently
    G_r(z)=analytic part + [(-1)^r (15/64) ε^(r+1)+O(ε^(r+2))]log ε.
In particular finite signed differences make the original cut branch softer by exactly one order each; the (r+1)-th derivative still has a logarithmic divergence. The underlying monodromy rail is not erased. This uses the native sign cancellation, not unsigned lane sums (those would already have log at order zero). Root logs and meromorphic poles in shape s are distinct kinds of divergence; both carry ledgers.

## CC-07 — Native gyroscopic boundary pole, finite part and exact origin mode

**DISCLOSED.** For cut clock C_J of AR, set C(z)=Σ_(J>=0) C_J z^J. The recurrence and geometric sum give, initially |z|<1,

    C(z)= [(1-z/b)/(1-z)] G(z/b).
    (1-z)C(z)=g_0-(z/b)G_1(z/b).

Let α=C_∞=(b-1)/b G(1/b), precisely the normalized native upper-reference limit (mα is the completed observer amplitude). The continuation has a simple pole at z=1 with polar term α/(1-z) (residue -α), and
    C_reg(z)=C(z)-α/(1-z)
            =Σ_(J>=0)(C_J-α)z^J
is holomorphic for |z|<b, including z=1. Its finite part at z=1 is
    C_reg(1) = G(1/b)/b -(1-1/b)G'(1/b)/b
             =Σ_(i>=0)(i+1)b^(-i-1) E_i >0.
First equality by l'Hôpital of the analytic numerator, second because C_J-α=Σ_(i>=J)b^(-i-1)E_i, then exchange positive sums. These formulas fix the divergent and finite components in the declared coordinate. Neither is inferred by dropping the divergence. Exact bounds by partial sums N and positivity:
    α in [(b-1)/b Σ_(i<N)b^-i g_i, same + b^-N g_N],
    C_reg(1) in [Σ_(i<N)(i+1)b^(-i-1)E_i,
                  same + b^-N E_N((N+1)/(b-1)+1/(b-1)²)].
The latter uses the exact derivative of a geometric tail. Both widths tend to zero. Also at z=b the first surviving log term of C_reg is -(1/64)(1-z/b)² log(1-z/b) by CC-06 and (1-z/b)/(1-z); subtraction is analytic near b and cannot remove it.

**Wrong-origin theorem.** Keeping all signed E_J but changing C_0 by c changes every C_J by c and C(z) by c/(1-z). It changes the pole coefficient α to α+c while C_reg and all branch jumps at b are unchanged. Recover the missing origin exactly by specifying the literal pole boundary C_0=g_0 or the pole coefficient α (given E sequence). This is the analytic version of AR's constant normalized defect. A force-only observer cannot discover which live origin supplied identical forces, even with all branch data. An actual same-mark paired reading or admitted source support restriction is still required. This is not a new normality claim.

## CC-08 — Actual chronological boundary: a log-periodic raw compensation and sharp pole comb

**DISCLOSED for each fixed k>=1, along the actual maximal-eligibility j clock.** This section distinguishes continuation of the cut series from the selected chronological series; it does not assume J_j=j or uniform distribution. Write
    ε_j=Ω_j-m b^j α=m b^j(C_(J_j)-α)>0,
    λ_j=m b^(j-J_j)g_(J_j)/(b-1).
Maximal eligibility gives 1<=λ_j<b g_(J_j)/g_(J_j+1). This is the authentic carry amplitude in CV/AR, not a branch artificially selected to have prescribed digits.

**Asymptotic rail.** With c=15/64, expansion of the four rational taps at large J (Σ c_l=0, Σ l c_l=-15) gives
    g_J=c J^-2+O(J^-3), E_J=2c J^-3+O(J^-4).
For fixed k, J_j tends to infinity (any fixed J eventually eligible). From the two strict eligibility bounds and the above asymptotic, j-J_j=2 log_b J_j+O_k(1) and J_j/j→1. Indeed J_j<=j+O_k(1) by bounded g, and the next ineligible threshold implies j-J_j<=O_k(log(J_j+1)). Thus j-J_j=O_k(log j). Independently
    b^J(C_J-α)=Σ_(h>=0)b^(-h-1)E_(J+h)
               = E_J/(b-1) [1+O(1/J)].
For the last error, from the rational expansion |E_(J+h)/E_J-1|<=C(h+1)/J for large J (use |(1+h/J)^(-3)-1|<=3h/J, uniform rational errors); geometric sum of h+1 finite. Hence
    ε_j = (2 λ_j/j) + O_k(log j/j²).
In particular ε_j is order 1/j, whereas the cut residual b^J(C_J-α) is order J^-3. The original zero-origin completion has no freely added homogeneous error.

Set τ_k=log_b((b-1)/(m c)), T(x)=2 log_b x+τ_k, d_j=j-J_j. Then λ_j=b^(d_j-T(j))(1+O_k(log j/j)), and the eligibility bounds imply
    -O_k(log j/j) <= d_j-T(j) <= 1+O_k(log j/j).
Since d_j integer, except within O_k(log j/j) of an integer T(j), d_j=ceil T(j). Define h(θ)=b^(1-θ) for 0<θ<1, any fixed value 1 at integers, period one. Let v(x)=b^(ceil T(x)-T(x))=h(T(x)) with that convention, period L=(log b)/2 in log x. Then
    ε_j=2v(j)/j+r_j,
    Σ_(j>=1) |r_j| j^δ < ∞ for every δ<1.                   (CC-8)
Proof: good indices have r_j=O_k(log j/j²). At bad indices r_j=O_k(1/j). In each interval T(j)∈[n,n+1), j is comparable (constants depending k) to X_n=b^((n-τ_k)/2). The bad portions near either endpoint have width O_k(log X_n/X_n) in T, hence O_k(log X_n+1) lattice ticks by derivative 2/(x log b). Their weighted total O_k((1+log X_n)X_n^(δ-1)) is summable over geometric X_n. Finite initial j absorbed in r, no assumption about equidistribution. This establishes the full weighted summability, not merely pointwise o(1/j).

For every θ in (0,1) choose integer j along continuous targets T(x)=n+θ; rounding x->nearest j changes T by o(1). Then d_j=ceil T(j) eventually, and j ε_j→2 b^(1-θ). All limit points lie in [2,2b] by λ bounds; the endpoints follow by closure of subsequential limits of the bounded sequence. Thus the complete cluster set is [2,2b]. This is an intrinsic log-periodic modulation of the selected Gamma tail; it is not selected digit mixing.

**Chronological radial divergence.** Define H_k(z)=Σ_(j>=0) Ω_j/(m b^j) z^j, so H_k(z)=α/(1-z)+(1/m) Σ ε_j (z/b)^j. The compensation tail has convergence radius exactly b (ε_j comparable to 1/j), in contrast to C_reg, which is finite at z=b. On the positive radial boundary H_k has residual logarithmic divergence. In fact put μ=(b-1)/log b, and
    Ψ(θ)=b(1-b^-θ)-(b-1)θ, 0<=θ<=1, extended continuously periodically.
Compare the sums of 2v(j)/j to ∫_1^N 2v(x)/x dx. On intervals without jumps the derivative of v(x)/x is -3v(x)/x², summable error; intervals containing jumps contribute O(1/x) at geometric endpoints, summable. Therefore their difference tends to a constant. CC-8 supplies another convergent error. Changing variable T(x) gives 2v(x) dx/x=(log b)h(T)dT. Integrating one period gives μ, and its zero-mean primitive is Ψ/log b. Consequently for a k-dependent finite constant K_k determined by the full history,
    Σ_(j=1)^N ε_j = 2μ log N + Ψ({T(N)}) + K_k + o(1).
This retains rather than homogenizes the bounded periodic carry. Abel summation yields Σ ε_j t^j=2μ log(1/(1-t))+O_k(1) as t↑1 (for example subtract 2μ/j; partial sums of that difference are bounded, hence so are its Abel means). Exact analytic continuation of H_k across |z|=b is not claimed. We have radial divergence and an exact Dirichlet continuation below.

**Native compensation Dirichlet continuation and pole lattice.** Introduce a distinct analytic coordinate σ, not s or elapsed time:
    D_k(σ)=Σ_(j>=1) ε_j j^(-σ), initially Re σ>0.
Using CC-8 decompose exactly on that half-plane:
    D_k(σ)= R_k(σ) + 2∫_1^∞ v(x)x^(-1-σ)dx,
    R_k(σ)=Σ r_j j^(-σ)
      +2Σ_[j>=1](v(j)j^(-1-σ)-∫_j^(j+1) v(x)x^(-1-σ)dx).
The first sum of R is absolutely locally uniformly convergent for Re σ>-1 by CC-8. For the second, on intervals not containing a jump, absolute error on compact σ sets is O((3+|σ|) j^(-2-Re σ)), using derivative of v(x)x^(-1-σ); at jump intervals error O(j^(-1-Re σ)) times a constant on compact sets, summable over geometric endpoints (and finitely many early exceptions). Thus R_k is holomorphic in the entire half-plane Re σ>-1. This is a separate explicit correction, not assumed zero.

Use x=e^u. Since v(e^u) has period L=(log b)/2,
    D_k(σ)= R_k(σ) + [2∫_0^L v(e^u)e^(-σu)du]/[1-e^(-σL)].
The numerator is entire. This gives a bona fide meromorphic continuation of the AUTHENTIC chronological compensation Dirichlet series to Re σ>-1, not simply a finite local extrapolation. Its poles are exactly
    σ_n=2πi n/L=4πi n/log b,   n∈Z,
all simple, with nonzero residues
    Res_(σ=σ_n) D_k =
      2 e^(2πi n τ_k) (b-1)/(log b+2πi n).
Proof: derivative of the denominator at σ_n is L; the period Fourier coefficient of h is ∫_0^1 b^(1-θ)e^(-2πi nθ)dθ=(b-1)/(log b+2πi n). Shift by τ_k gives the displayed phase. The holomorphic R cannot cancel a pole with nonzero residue. At n=0 residue 2(b-1)/log b matches the log divergence of the raw compensation budget; all other poles record the periodically changing selected cutoff. The phase depends on the observer level through τ_k. This is not a zeta zero statement or a proof of any selected harmonic cancellation. It is a new analytic object of the actual source tail with exact divergent and oscillatory data.

The Laurent finite part at σ=0 retains R_k(0) plus the finite term of the period quotient. With I(σ)=∫_0^L v(e^u)e^(-σu)du, it equals R_k(0)+2 I'(0)/L+I(0). No value for the whole correction is assumed. Re σ=-1 and beyond remain unclassified. The model may not uniquely define continuation of the *live* observer if its raw origin is not authenticated; a nonzero homogeneous shift would add exponentially growing error to ε_j and invalidate this half-plane. Origin law and access remain essential.

## CC-08B — The differential response pole hierarchy and signed relational phasor

**DISCLOSED.** The CC-8 weighted correction is stronger than a leading asymptotic. For any positive integer q, by factorization of powers and ε_j,2v(j)/j=O(1/j),

    ε_j^q=2^q v(j)^q/j^q+r_(q,j),
    |r_(q,j)|<=C_(q,k)|r_j| j^(-(q-1)).
    Σ_j |r_(q,j)| j^δ < ∞ for δ<q.

For Re σ>1-q define D_(k,q)(σ)=Σ_(j>=1) ε_j^q j^(-σ). Repeat the sum-minus-integral proof of CC-08 at power q. The derivative of v(x)^q x^(-q-σ) on a no-jump interval is -(3q+σ) v(x)^q x^(-q-σ-1), since v(x) is proportional to x^-2 there; jump intervals still have geometric locations and error O(x^(-q-Re σ)). Both residual series are locally absolutely convergent for Re σ>-q. Thus

    D_(k,q)(σ)=R_(k,q)(σ)
      + [2^q ∫_0^L v(e^u)^q e^(-(σ+q-1)u)du]
                  /[1-e^(-(σ+q-1)L)],

with R_(k,q) holomorphic throughout Re σ>-q, and exactly simple poles

    σ_(q,n)=1-q+4πi n/log b,
    Res D_(k,q)= 2^q e^(2πi n τ_k) (b^q-1)/(q log b+2πi n).

Here use the Fourier coefficient of h(θ)^q=b^(q(1-θ)), equal to (b^q-1)/(q log b+2πi n). No zero residues. All positive powers of the genuine chronological tail therefore possess a **translated pole line** with the same native log-periodic phase and a different denominator, and an explicit unresolved holomorphic rail. The q=1 formula is CC-08. This is a local analytic hierarchy, not a claim of all-plane continuation or fixed exponent observation costs.

More generally let a marked response Φ(y) be analytic near zero, with first nonzero Taylor term a_q y^q, q>=1. For large j, Φ(ε_j)-a_q ε_j^q=O(ε_j^(q+1)); its Dirichlet series is holomorphic Re σ>-q. Arbitrary finite initial values contribute an entire Dirichlet polynomial, retained. Hence Σ_j Φ(ε_j) j^-σ inherits exactly the same pole line and residues multiplied by a_q on that half-plane. The leading order is an observable-specific interpretation of the same original source; it is not a new independently selected trajectory.

In particular the **same-mark phase comparison**, for fixed integer angular harmonic h≠0, is

    e^(2πi h Ω_j) conj(e^(2πi h m b^j α)) = e^(2πi h ε_j).

Its imaginary discrepancy sin(2πh ε_j) has q=1 coefficient 2πh, poles on Re σ=0; its real discrepancy cos(2πh ε_j)-1 has q=2 coefficient -2π²h², poles on Re σ=-1; their residues are respectively those of the q=1 and q=2 formulas multiplied by these coefficients. Taking the real part of the *sequence* before analytic continuation is a different report from taking the real part of a function of complex σ. The complex discrepancy e^(2πih ε_j)-1 has q=1 coefficient 2πih and its omitted real rail starts one order deeper. For h=0 all discrepancy terms vanish. No inferred signed cancellation of the selected digit phases: these are phase **errors relative to the canonical reference**, which is a distinct operation.

Connection to DISSIPATIONIS GAMMAE (DGm-03/DGm-05, read-only sister `d534ea4fdf29c4af5fabc46535804853d954f88e`, cascading GC `ef86a16cd33af2ef38854164ae42fe9308bcd4ed`): DGm's native common-history angular Gram needs a selected signed residual; its mature reference-to-selected error charge is O(N log N) on its own marked triangle. On the AP chart here, |e(hΩ_j)-e(h m b^j α)|<=2π|h|ε_j, hence Σ_(j<N) of these caps equals at most 2π|h|[2μ log N+O_k(1)]. For differences over all i<j, the sum of caps is at most (N-1) times this expression. This sharpens the AP reference error budget and identifies its deeper real/imaginary response rails; do not silently identify the different VA/DGm pair chart with AP nor substitute these positive compensation poles for signed residual cancellation. DGm's additional source selection and correlation problem remains.

## CC-09 — CUCC continuation contract, debt, and falsifiers

**DISCLOSED finite/analytic protocol; physical and flagship claims UNVERIFIED.** Maintain the common source report with exact clock k,j, cut J, pole-lane marks, Γ/W and f journal, boundary C_0, source eligibility, admissible analytic germ/ODE and path word. A SUCC finite prefix gives actual signed coefficients, FUCC transports the exact same marked representation through an admissible continuation and/or reciprocal order, CUCC is their compatible realized report. Finite Γ polynomials, the cut germ, chronological upper limit, chronological compensation Dirichlet series, and their branch/normalization choices are **distinct** typed views. They agree by the displayed maps on shared domains; one cannot evaluate a divergent sum by interpreting its continuation as a literal past computation. An exact analytic germ determines its continuations along each path where they exist; it does not grant finite observer access to that germ or automatic computation of every value.

**Exact CUCC fibre on a declared two-parameter orbit.** Fix the literal forcing/source and reference germ, let c range over real homogeneous cut-origin offsets, and let ν range over closed-lift integer windings (relative to the same w chart). On this model family the joint report (all E, order-one G germ, canonically pole-subtracted C_reg for the shifted origin, all negative-shape residue polynomials) has the precise equivalence classes

    (c,ν) ∼ (c',ν') iff ν'-ν∈Z(1,...,1), with c' arbitrary.

Indeed shifted C differs only in its simple pole, and source F depends on g, not c; CC-03 classifies its germ. Adjoining the shifted pole coefficient α+c and the Γ finite-part germ L_0 at a common mark separates c and ν by CC-07 and CC-05. Thus the **pair of boundary and finite-part reports** gives an injective common refinement on this typed orbit; no layer of information was declared nonexistent simply because the reduced report could not see it. This does not supply contact with all live states, nor recover full path homotopy from its winding, nor claim there is no other source ambiguity outside the orbit.

Concrete falsifiers and debts:
- A finite Taylor polynomial matches a finite source prefix yet has no branch; arbitrary finite samples do not select the infinite carrier.
- Uniform root winding is invisible to G and to negative-order residues, but detected by the Γ finite part; rotor and path word beyond effective monodromy still retained. Changing chart/normalization can shift finite parts.
- Changing normalized origin by c preserves cut forces and branch geometry but changes the boundary pole and may spoil chronological compensation; a pole-derived reference is not an observed live state.
- The new log-periodic pole comb concerns the **positive raw compensation** around the canonical origin. It does not establish selected exponential-sum cancellation, prime-floor mixing, normality, RH, ER=EPR, physical geometry or clock calibration. In particular the nonzero cyclic pole residues encode structured tail information, not a random-phase mechanism. No extrapolation from finite tests used to prove the asymptotic claims; their proofs use the literal rational taps and exact eligibility law.

The code stores raw finite history, all signed marks, exact residue and finite-part coefficients (Euler constant symbolic), branch words and root isolations, quotient labels and common-mode inverse, actual cut/clock compensation enclosures and periodic phase target receipts. Divergent pieces and unresolved analytic remainder have explicit mathematical representations, not arbitrarily assigned estimates. Unknown live acquisition, nonabelian path distinctions and further singularities remain explicit open carry.

### Provenance and reproducibility

Read sister DGm-03/DGm-05 (commit d534ea4fdf29c4af5fabc46535804853d954f88e), plus GC ancestry (commit ef86a16cd33af2ef38854164ae42fe9308bcd4ed, cited in AR). Their independent chart-specific claims are not transplanted. Read parent AR-01, AR-03B, AR-04, AR-07; GI-03/GI-09; AP literal encoder; DLG-01/02/08; docs/CUCC.md. See CLAIMS.md and VALIDATION.md. Tests use only exact rationals, integer/cyclotomic linear algebra, inequalities from native positive moment integrals, and explicit finite path boxes; no floating-point proof certificate. Source proof uses classical complex analysis, clearly marked model assumptions, positive tail estimates and compact-uniform convergence. Actual sample ranges (including high-clock phase-target controls) are not a proof of any universal assertion by themselves.
