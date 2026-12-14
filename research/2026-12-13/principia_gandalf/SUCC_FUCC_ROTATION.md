# PRINCIPIA GANDALF VIII — rotating the inverse signal bank into SUCC

2026-12-13. Additive continuation of [GA-35–39](ANALYTIC_COLLATZ_ENGINE.md), parent 4493f82da11446427c43929c97ec365c1babd499. Main observed 4f36fefefd779962d8dd1f76a36e103bd8972408; PR #921 open draft. Author asks to take the inverse polynomial/projector/decimator construction as intrinsically FUCC-coded, then rotate/boost it into SUCC reference form. Steelman: find a mathematically declared reference transformation (not merely a relabeling of an endpoint) which produces the literal forward state and its additive signal, and determine exactly which marks are necessary for a reversible rotation. AGENTS.md governs. Read [CUCC](../../../docs/CUCC.md), [CONVOLUTIONIS](../../2026-12-11/principia_convolutionis/README.md), GA-35–39, and the existing [INSTRUCTIONIS resolvent](../../2026-12-11/principia_instructionis/RESOLVENT.md) at the pinned state. Adjoint/Koopman, marked partial injection, affine word and finite aperture principles are already established there. This packet applies them explicitly to the compiled circle signal bank and gives the branchwise canonical boost. No new priority claim for transfer operators, affine canonical maps or the classical density-one finite-stopping-time argument. No main/core/frozen import or canonical ledger edits.

Notation: C(x)=(3^b x+b)/2 for b=x mod2 in {0,1} (shortened positive-integer Collatz). For a chronological word w of m bits and s ones, A=2^m, B=3^s, c=P_w(3)=sum_(j<m) b_j 2^j 3^(sum_(l>j)b_l). All claims use the same literal positive-integer source, never an independently sampled parity trajectory. GA-38 proves the integer relation Ay=Bx+c is necessary and sufficient for w to be the actual length-m word of x with endpoint y (and positivity follows from y>0). The empty word has A=B=1,c=0.

## GA-40 — the exact adjoint rotation exchanges binary and ternary apertures [PROVED LOCAL / DISCLOSED]

Use the ambient Fourier Hilbert space L²(S¹,Haar) with orthonormal |n>=z^n, n in Z. Let E_d f(z)=f(z^d) for a positive integer d, M_c f(z)=z^c f(z) for integer c. E_d is an isometry and M_c is unitary. The adjoint E_d^* is D_d Pi_d, with Pi_d the root-of-unity average, D_d exact decimation on its range:

    E_d^* |n> = |n/d> if d|n, 0 otherwise.
    M_c^* = M_(-c).

For the marked word define

    F_w = E_A^* M_c E_B             (forward SUCC coefficient pushforward),
    R_w = E_B^* M_(-c) E_A         (reciprocal FUCC predecessor operator).

Thus F_w=R_w^* exactly, with no assumption of independent rails or statistical law. On a positive |x>, F_w produces |(Bx+c)/A> when A|Bx+c and zero otherwise. On positive |y>, R_w produces |(Ay-c)/B> when B|Ay-c and zero otherwise. Forward output is positive immediately; reverse output is positive by the legality induction of GA-38 and the invariance of the nonpositive half-line under C. Consequently the positive Fourier subspace H=ell²(N_{>0}) reduces both operators (each and its adjoint leave it invariant). All subsequent discrete adjoints are on H with counting inner product. This is a bounded partial isometry for each word, not an inverse of the many-to-one unmarked map.

The forward aperture enforces binary integrality, the reverse aperture enforces ternary integrality, and conjugation reverses the additive signal. This is the exact transpose of one marked incidence relation. The adjoint of an operator on coefficient kets acts as the converse/Koopman pullback on test functions; do not identify it with a second independent physical trajectory or a coordinate-free Lorentz transformation. The actual arithmetic source and clock remain marked.

## GA-41 — the entire FUCC bank becomes a linear forward SUCC engine [PROVED LOCAL]

Recall S_(m,s)(z)=sum_(w:|w|=m,#1=s) z^c with S_(0,0)=1, S outside 0<=s<=m zero, and S_(m+1,s)=S_(m,s)+z^(2^m) S_(m,s-1)(z³) from GA-38. This bank can be generated without an input seed. Let M_S denote multiplication by its finite polynomial. For fixed m put

    P_m = sum_(s=0..m) E_(2^m)^* M_(S_(m,s)) E_(3^s).
    R_m = sum_(s=0..m) E_(3^s)^* M_(S_(m,s)(z^-1)) E_(2^m).

Their matrix elements are the respective sums of the marked F_w and R_w. The real integer coefficients of S imply R_m=P_m^*. For every positive input x exactly one word is selected by the binary aperture: the actual m-tick word, by GA-38. Hence P_m|x>=|C^m(x)> and R_m|y>=sum_(x:C^m(x)=y)|x>, with each positive predecessor counted once. These identities also hold on finite linear combinations, so the linear operator acts on a superposition without first measuring a single global parity bit. Each output has at most 2^m predecessors, giving ||P_m||<=2^(m/2) on H by rowwise Cauchy-Schwarz. Therefore the equalities extend to H and P_m=P_1^m.

In particular

    P=P_1=E_2^*(I+M_1 E_3),
    P^*=E_2+E_3^* M_(-1) E_2,
    (P F)(z)=D_2 Pi_2 [F(z)+z F(z³)].

On polynomials the last identity can also be written with either square root t of z as

    (P F)(z) = [F(t)+F(-t)+t(F(t³)-F(-t³))]/2.

The expression is branch-independent, since the aperture symmetrizes the root. It is not a pointwise arbitrary square-root choice. Each monomial is admitted through exactly one branch: x even contributes x/2, x odd contributes (3x+1)/2. On the positive integer coefficient space ell¹, P preserves the sum and nonnegativity of positive coefficients; signed or complex amplitudes can cancel, so P is not generally an isometry on ell². On the one-step Hilbert space ||P||=sqrt(2): the row at y has an even predecessor 2y and an additional odd predecessor iff y=2 mod3; the latter is (2y-1)/3. Equality follows from a row with two predecessors. A concrete control: P(|3>-|10>)=0 although the input has squared norm 2; both states reach 5.

For the whole bank the exact selected word projector on input x is

    chi_w(x) = 1/A sum_(j=0..A-1) e( j(Bx+c)/A ).

It is 0 or 1 and sum_w chi_w(x)=1 for each positive x. The state and convolution may thus be read without a precomputed selected parity word: evaluate the bank terms with their binary gate, retaining the s,c,w marks, and extract the unique selected signal. This is an exact compiler of finite chronological dynamics, not a speedup over direct integer replay or a universal termination proof; the number of bank words is exponential in m.

## GA-42 — CUCC common graph, exact marked quarter-turn and defect of the unmarked rotation [PROVED LOCAL]

Since gcd(A,B)=1, the minimal positive source residue of w is r_w in {1,...,A} with r_w=-B^-1 c mod A (the zero residue is represented by A). Its output residue y_w in {1,...,B} is y_w=A^-1 c mod B (zero represented by B). In fact y_w=(B r_w+c)/A: choose the least positive endpoint representative; its inverse is integral and positive by GA-38, and <=A since y_w<=B and c>=0. Uniqueness of the source residue gives the equality. Every admitted pair is exactly

    (x,y)=(r_w+A t, y_w+B t), t=0,1,2,...

The full incidence kernel on both variables (formal power series, or absolutely convergent for |u|,|v|<1) is

    K_m(u,v)=sum_(x>=1) u^x v^(C^m x)
            =sum_(w:|w|=m) u^r_w v^y_w /(1-u^A v^B).

Coefficient of u^x is the forward SUCC character; coefficient of v^y is the backward FUCC polynomial of GA-38. This is a common two-variable source-bound object, not the product of its marginals. Swapping variables transposes the directed incidence; this is a relation transpose, not an assertion of invertibility of the bare function.

Let Q_w^in be the projection onto x=r_w mod A and Q_w^out onto y=y_w mod B in H. Then

    F_w^* F_w=Q_w^in,   F_w F_w^*=Q_w^out,
    sum_w Q_w^in=I,     sum_w Q_w^out=N_m,

where N_m is the diagonal multiplication by the exact depth-m predecessor count d_m(y), between 1 and 2^m. In particular P_m P_m^*=N_m. Distinct source cylinders are disjoint, but output cylinders can overlap; dropping word marks introduces interference or multiplicity.

For a genuine reversible rotation define the marked lift V_m:H -> K=direct_sum_w H by V_m f=(F_w f)_w. Then

    V_m^*V_m=I,  V_m V_m^*=direct_sum_w Q_w^out=:Q.

The cross-blocks vanish because the initial projections are disjoint. V_m is a unitary isomorphism onto QK, not onto arbitrary output-mark pairs. On H⊕K define the skew-adjoint bounded generator

    J_m = [[0, -V_m^*], [V_m, 0]].

Then J_m²=diag(-I,-Q), and on H⊕QK, J_m²=-I. Hence

    exp(theta J_m) =
      [[cos theta I, -sin theta V_m^*],
       [sin theta V_m, cos theta I]]

on that admitted sector (extend by identity on (I-Q)K). At theta=pi/2 the exact quarter-turn takes (f,0) to (0,V_m f); the inverse uses V_m^*. Four quarter-turns recover the original marked state. This is an actual isometric reference-plane rotation with its generator, not just an analogy. On unmarked H⊕H substituting P_m would give square diag(-P_m^*P_m,-P_m P_m^*) and not -I (the seed 3/10 merge is a decisive countermodel). A normalized unmarked coisometry N_m^(-1/2)P_m has product with its adjoint I but still has a kernel; normalization cannot reconstruct the missing branch. This explicitly recovers the CUCC source-mark requirement.

## GA-43 — branchwise canonical/Lorentz-form boost and signal debt [PROVED LOCAL, auxiliary real extension]

A fixed nonempty word has affine slope r=B/A>0 and translation d=c/A, so y=r x+d. A!=B since A is a positive power of 2 and B a power of 3 including 1. Its unique affine fixed point x_*=c/(A-B). Center at x_*; set q=x-x_*, q'=y-x_*. Then

    q'=r q,   r=e^eta,   eta=s log 3-m log 2.

This exact selected-word scaling is the forward real reference direction; the inverse has rapidity -eta and inverse affine offset -d/r. The common integer lift t in GA-42 is unchanged: x=r_w+A t, y=y_w+B t. In centered charts (x-x_*)/A=(y-x_*)/B. The q chart is not the same as the integer lift t and neither is necessarily an angular coordinate. An admissible q=0 requires the fixed point to be a positive integer on that word; do not assume this.

Introduce an auxiliary dual coordinate p conjugate to q, with dimensionless scales declared. The canonical cotangent boost is

    (q,p) -> (e^eta q,e^-eta p).

It preserves qp and dq∧dp. With E=(q+p)/2 and K=(q-p)/2,

    (E',K') = (E cosh eta+K sinh eta, K cosh eta+E sinh eta),
    E'^2-K'^2=E²-K²=qp.

This is exactly the algebraic 1+1 Lorentz-form transformation on the **auxiliary dual pair**, not a claim that arithmetic q,p are physical position/momentum, or that the lattice Collatz map is globally Lorentzian. The inverse FUCC reference reverses eta; SUCC uses the forward boost. The affine translation must also be transported: concatenating maps (r1,d1),(r2,d2) yields (r2 r1,r2 d1+d2), not just the product of slopes. The branch centers differ, so one cannot drop that connection.

For a genuine continuous Hilbert-space transport on L²(R,dx), define U_w f(y)=r^(-1/2) f((y-d)/r). It is unitary by change of variables. With Fourier convention exp(-i xi x),

    Fourier(U_w f)(xi)=sqrt(r) exp(-i d xi) Fourier(f)(r xi).

The reciprocal scaling of Fourier covectors and the phase from the signal are explicit. This is a continuous affine extension of the marked word, not the same operator as F_w on counting space. The discrete source/target congruence projectors remain necessary; an affine scaling is not a bijection on all positive integers. For the kinetic operator H=-1/2 partial_x² on the line, U_w^* H U_w=r^(-2)H on its natural Sobolev domain; on a common domain away from Fourier zero the inverse quadratic form scales reciprocally. No physical energy or mass identification is inferred.

In actual arithmetic the logarithmic state change at a positive source is

    log(y/x)=eta + log(1+c/(Bx)).

The second term is nonnegative and depends on the actual selected signal. Therefore negative rapidity does NOT imply endpoint descent. Concrete checked example: x=7, word 11101001, m=8, s=5, A=256, B=243, c=347, y=8. The slope is 243/256<1, but the affine signal carries it above its starting height. The selected descent condition is exactly

    A>B and x>c/(A-B) = x_*.

The strict real height inequality is load-bearing; a constant or growing binary/ternary spectral distinction is not a substitute. This gives a precise SUCC target for the compiled bank.

## GA-44 — forward descent projectors and the remaining universal obstruction [PROVED LOCAL; coverage OPEN]

For each m>=1 define the diagonal projection on H

    L_m = sum_(w:A>B) Q_w^in 1_{(x_*,infinity)}(N),

where N|x>=x|x> and the second factor is its spectral projection. The factors commute, and the word sectors are disjoint. Then L_m|x>=|x> iff C^m(x)<x, otherwise 0. For x=1 it is zero. Equivalently on finite-support vectors the diagonal difference V_m^*(direct_sum_w N)V_m-N has eigenvalues C^m(x)-x; L_m is its strict-negative spectral projection, defined on the natural diagonal domain. This does not use an oracle for C^m: each projector is given by the explicit binary residue and analytic bank signal threshold in GA-41/43.

Let L_<=T be the join (union of supports) for m<=T. Collatz is equivalent to the strong operator limit L_<=T -> I-|1><1| as T->infinity. Necessity is immediate from hitting 1 for x>1. Sufficiency follows by strong induction on the integer: every x>1 has a finite prefix to a strictly smaller positive integer; that smaller state reaches 1 by induction. Strong convergence of increasing diagonal projections is equivalent to pointwise coverage of each basis vector (dominated convergence for ell²); not convergence in norm unless there is a uniform covering time. The original inverse target was coefficient coverage in the union of I_(m,1). This is its forward SUCC counterpart, a height-filtered projection on every source rather than enumerated endpoint preimages. It remains OPEN.

At fixed m the natural density of L_m's admitted source set exists and equals

    2^(-m) sum_(s:3^s<2^m) binomial(m,s).

Proof: each word is one residue class mod A, so has density 1/A. For A>B the finite threshold x_* removes only finitely many positive integers from that class; for A<=B no positive endpoint descent is possible since c>=0. There are binomial(m,s) words with that s. This is the classical density-one finite-stopping-time mechanism, not a new solution: uniform *input residues* at fixed m give Bin(m,1/2) counts. Since log2/log3>1/2, Chebyshev's inequality makes the displayed density tend to 1 (complement <=[4m(log2/log3-1/2)^2]^-1). The union of all L_m therefore has natural density one. But density one is not every source: all possible remaining seeds can lie in an infinite density-zero set. The height thresholds and order of limits must remain explicit; we cannot take m->infinity for a fixed x using only this argument.

Next discriminator: derive a source-specific bound excluding x<=x_*(w_m(x)) at all prefix times for a purported least counterexample x>1. The binary gate selects its word exactly; the ternary boost gives eta, and the same source-conditioned c supplies the affine defect. Any estimate that uses only the fair-word law or the sign of eta fails to meet this target. Compare against the x=7 endpoint countercontrol and long growing prefixes. Keep the full signal, not just derivative magnitude or unmarked average. No implication for the selected BBP orbit or pi normality without a new authenticated cross-source link.

## Verification / receipts

[verify_succ_fucc_rotation.js](verify_succ_fucc_rotation.js) was executed in this session in the tool JavaScript runtime with exact BigInt arithmetic; the same function body was committed as a standalone Node script at 580a601ad5ba1b18799e2f8911a5d04e8bf1e533. It enumerates all words at lengths 0..10 from the bank recurrence, applies exact expansion, monomial translation and projected decimation on signed finite-support coefficient maps, verifies the literal word through direct integer replay, and compares the compiled polynomial multiplier against the wordwise operator and the direct forward map / independent backward graph. It also constructs actual marked rotations and tests their powers. No float tolerance and no source probability assumption. Counts:
- 2,047 marked branch adjoint pairings on signed coefficient maps.
- 6,141 literal word/lift cases, each with both partial-isometry products.
- 6,138 nonempty-word centered-boost algebra checks (reciprocal pairing uses the same scale equation, not independent evidence).
- 11 complete compiled-bank checks (each depth 0..10).
- 924 marked coefficient/point comparisons, exact norm and inverse reconstruction at all depths.
- 11 marked quarter-turn square and fourth-power checks.
- 352 independent row-multiplicity checks on positive endpoints 1..32.
- Unmarked loss control |3>-|10> and the exact merge at 5.

The depth-m target-1 counts for m=0..10 are [1,1,2,2,4,5,8,10,14,18,26], agreeing with prior GA-38. An additional exact search in this session over positive seeds 2..5000 and prefixes <=70 stopped after finding six negative-rapidity, non-descent cases; the first was x=7 with the explicit data above. The example is directly replayable, not an inference from statistics. The standalone tests are finite implementation calibration; the paper derivations establish the quantified local identities. Full repository checkout and AGENTS-required provenance/unittest/foundations/ordinal suite not run; no CI result asserted. Main untouched, draft only.

## Claim ledger

GA-40–44 PROVED LOCAL / DISCLOSED within the stated Hilbert, marked word, continuous-extension and selected height contracts. The rotation and canonical boost are distinct operations. They do not assert a physical Lorentz spacetime, an independently existing FUCC field, speedup, or arithmetic convergence. GA-44's universal strong projection coverage, Collatz, and selected BBP normality remain OPEN. The source-conditioned negative-rapidity plus affine signal gate is the next real obstruction, rather than another unmarked marginal theorem.
