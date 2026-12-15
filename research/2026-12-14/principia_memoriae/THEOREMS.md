# PRINCIPIA MEMORIAE — phase-locked memory in the arithmetic carrier

2026-12-14. Additive continuation of NUMMI at 57a8adab0b1fdb4817a40189e72e70bd9fa1e2f9 (Main XXX ancestor 4830c1eecf1cbe99955fafebd6b47a60b9930053). No independent RH or Collatz proof. "Energy" below means the stated quadratic or address-generator resource, not calibrated thermodynamic work. The Iroh analogy is a request to route a transient phase into a persistent record, not a physical claim.

## MM-01 — reciprocal arithmetic memory, without an external phase source (PROVED LOCAL)

Let H=ell²(N_{>=1}) with L|n>=log(n)|n>, U_t=exp(itL). In CUCC use H tensor conjugate(H), with W_t=U_t tensor conjugate(U_t)=exp(it(L tensor I-I tensor L)); the two factors are a declared relational model, not a derivation of a tensor factorization of nature. In the arithmetic basis

    W_t |n,m> = (n/m)^(it) |n,m>.
    M = Fix(W_t for every real t) = closed span{|n,n>: n>=1}.

Proof: coordinates of a fixed vector vanish unless n/m=1. The map J|n>=|n,n> extends linearly to an isometry onto M. This copies basis addresses, NOT arbitrary unknown quantum states (J psi need not equal psi tensor psi). M is infinite-dimensional without adding any independent spectral address. The conjugate phase, not a second source of phase, stabilizes the record. In a single copy the eigenspaces of L are one-dimensional, so the zero-frequency fixed space has rank one; a common nonzero phase likewise supports at most one basis address.

For each prime p define S_p|n>=|pn>. The isometries commute; U_t S_p U_t* = p^(it) S_p. Their paired action S_p tensor conjugate(S_p) preserves M and commutes with W_t on the whole pair. Products of prime writes are separated by unique factorization: starting at |1,1>, the address after a finitely supported exponent vector k is |prod p^k_p,prod p^k_p>. Equality of all real-clock phase characters is equivalent to equality of the rational address n/m, hence of all prime-exponent differences. Composite labels are NOT additional independent modes: S_6=S_2 S_3. A fake independently activated 6 event would either alias the same address or introduce a history marker not supplied by the prime factorization. Ordered product is commutative; prime exponent storage by itself does not encode arrival order.

The same phase cancellation works for ordered binary memory. Define T_b|n,n>=|2n+b,2n+b> on M, b=0,1. The images are orthogonal, and their sum leaves just the root |1,1> out. The word b_1...b_d has address n=2^d+sum b_j 2^(d-j); every finite word is distinct including its length. T_b and all products intertwine the fixed clock on M. These maps are isometries (not onto); storing a freely chosen bit consumes a marked input. The joint map (n,b)->2n+b bijects N x {0,1} with N excluding the root, so reversible deletion is available on the image. No autonomous free input/blank-register reset is asserted. The static and arrival-order-independent prime record and the ordered prefix record are distinct instruments.

Chebyshev doubling W_(2t)=W_t² and cos(2tD)=2cos²(tD)-I, D=L tensor I-I tensor L, preserve the record. Neither identity requires access to a nontrivial zeta zero. Numerical cancellation at a single t is not the all-real-t fixed-space condition.

## MM-02 — a phase-neutral write need not be resource-neutral (PROVED LOCAL)

Define the separate positive address cost E=L tensor I+I tensor L restricted to M, so E|n,n>=2log(n)|n,n>. The signed clock D vanishes on M while E does not. Every depth-d prefix from the root has

    2d log 2 <= E_n < 2(d+1) log 2.

A bit append changes E by 2log(2+b/n), never by zero. A prime write changes it by 2log p. These are costs of this chosen generator, not a universal assertion about heat. A phase-neutral state with an unbounded address need not have bounded positive cost. Unitarity of the clock alone has no bearing on the cost of writing.

For any finite orthonormal family of d records v_i in M with finite mean costs e_i=<v_i,E v_i>, set ebar=sum e_i/d. For beta>1/2, convexity of exp(-beta x) in the spectral measure and Bessel give

    d exp(-beta ebar) <= sum_i exp(-beta e_i)
        <= sum_i <v_i, exp(-beta E) v_i>
        <= Tr_M exp(-beta E) = zeta(2 beta).

Therefore log d <= beta ebar + log zeta(2 beta). A uniformly bounded mean address resource cannot support arbitrarily many mutually orthogonal messages equiprobably. There is no hypothesis of RH. With beta=1, Tr exp(-E)=zeta(2)<2 (integral comparison). This bound applies to arbitrary superpositions, not only basis-address codes, and does not bound the precision of analog amplitudes generally.

Define Q_d on M to project onto addresses n>=2^d. Q_d decreases strongly to zero. Any normal positive finite-trace state B has Tr(B Q_d)->0 (sum its nonnegative diagonal entries). Consequently an indefinitely advanced prefix record cannot be a single normal state with probability one of depth>=d for every d. The inductive sequence of finite writes and the infinite-word boundary are not a single finite-address normal state. Infinite word observables can be represented on an inverse-limit probability space if the prefix law is positive consistent; a singular boundary state is not excluded. For example the all-zero words |2^d,2^d> escape every finite-address projection. Unbounded theoretical memory capacity is not infinite completed writes in finite time.

## MM-03 — completed continuous clock: exact stable vector storage obstruction, and a calibrated approximate alternative (PROVED LOCAL)

Use the authentic NUMMI NM-04 density rho_tau(u)=K(u) exp(tau u)/Xi(tau), with Xi(z)=xi(1/2+z), conductor one, full Gamma and pole; rho_tau is strictly positive, continuous, bounded, integrable, and has all exponential moments. In H_tau=L²(rho_tau du) the multiplication phase is e^(itu). For the reciprocal pair H_tau tensor conjugate(H_tau), the exact zero-relative-frequency set is the diagonal u=v. It has product measure zero. Thus Fix(W_t for all real t)={0}. More formally, for a fixed vector intersect the full-measure equalities e^(it(u-v))f=f over rational t; if f is nonzero then u=v. This is a spectral-type obstruction: the atomic MM-01 diagonal is not a nonzero normalizable continuous two-copy state. Multiplication observables still commute with the one-copy clock. We do NOT claim that continuous dynamical systems lack all memory; a distributional diagonal or nonnormal state is not a Hilbert vector.

The same argument excludes a nonzero bounded-frequency exact sector at any fixed difference d, and mixed discrete/continuous exact matching has product measure zero. No unitary intertwiner of the full pure-point clock with the full absolutely-continuous clock can exist, since it would send eigenvectors to eigenvectors. This refutes direct transfer of the original integer diagonal into the scalar completed theta representation.

There is a quantitative near-resonant alternative. Prepare psi=1 tensor 1 in the normalized density representation; P_epsilon=1_{|u-v|<=epsilon}. Its accepted norm squared is

    p_epsilon = integral rho(u) integral_{u-epsilon}^{u+epsilon} rho(v) dv du
              <= 2 epsilon ||rho||_infty.
    p_epsilon/(2 epsilon) -> integral rho(u)^2 du > 0.

The limit follows by pointwise continuity and domination by ||rho||_infty rho(u). For the normalized accepted vector f_epsilon, for all |t|<=T,

    ||(W_t-I) f_epsilon|| <= T epsilon.

Indeed |exp(it(u-v))-1|<=|t| epsilon. For a specified nonzero tolerance eta and increasing T, choose epsilon=eta/T. This gives O(1/T) success probability with a strictly positive asymptotic coefficient, not exponential cost in elapsed T; the log inverse success grows like log T. If the relevant arithmetic iteration clock instead has T=2^m, that cost IS linear in m. Do not identify one causal step with one physical unit of time without declaring the clock! This is a cost/tolerance tradeoff for a specified product preparation, not an optimal lower bound over all preparations; narrow-band states can be prepared directly but must mark that preparation. In particular it cannot settle subexponential cost of the signed completed response, where the object being postselected is different.

## MM-04 — source-derived latent integer memory inside the completion (PROVED LOCAL)

There is a more faithful way past the naive continuous-diagonal obstruction. Split the ACTUAL theta kernel into its positive integer summands (MM-03 is not replaced by the Euler probability):

    K_n(u)=exp(|u|/2) (4 a_n²-6 a_n) exp(-a_n),
    a_n=pi n² exp(2|u|), n>=1,
    K(u)=sum_n K_n(u).

These are nonnegative since a_n>=pi. The even extension is legitimate termwise on each half-line; the total smooth kernel and boundary contribution are those of NM-04, not independently postulated smoothness of each summand at zero. Set q_n(u)=K_n(u)/K(u). Then sum q_n=1 and q_n>0 everywhere. On the already declared paired discrete memory M, define the isometry

    V f(u) = sum_n f(u) sqrt(q_n(u)) |n,n>
    from H_tau into H_tau tensor M.
    (U_t tensor W_t) V = V U_t.

Tonelli and sum q_n=1 prove the isometry; the second identity follows because W_t fixes each code basis state. The label n is an existing arithmetic summation address, not arbitrary iid tape. No nontrivial zero is used. The marked amplitude at n is exactly

    A_n(t)=<V1,(U_t tensor |n,n><n,n|) V1>
          = 1/Xi(tau) integral K_n(u) exp((tau+it)u) du.
    sum_n A_n(t)=Xi(tau+it)/Xi(tau).

Absolute convergence follows by the positive normalization at tau. The scalar completed amplitude includes s(s-1), Gamma, log-pi, and conductor one by NM-04; the original prime Euler interferometer at Re s>1 is still NM-03. The phase u here is the completed continuous clock; log n is the discrete address clock, and the factorization does not identify them. The joint readout is an exact source-labelled dilation; the scalar source already determines q, but the dilation is a model choice, not proof that a new observer physically emerges.

At t=0 the label distribution r_n=A_n(0) is a normal probability. For n with 2pi n²>9/2+|tau|, use exp(2u)>=1+2u and the upper bound K_n(u)<=4pi² n⁴ exp(9u/2) exp(-pi n² exp(2u)) for u>=0. Then

    r_n <= 8pi² n⁴ exp(-pi n²) / [Xi(tau)(2pi n²-9/2-|tau|)].

Thus all polynomial moments of n, the mean positive address cost, and the Shannon entropy of the label are finite (the tail is bounded by a constant times n² exp(-pi n²)). This authentic equilibrium address reservoir is not an infinite stream of blank coins. The compressed readouts V* (I tensor |n,n><n,n|) V are multiplication by q_n in H_tau. They are effects, not projections, since 0<q_n<1. The fine label is stable in the dilation; an in-place, projective and nondisturbing scalar readout is not obtained by forgetting the dilation. This is a precise measurement/geometry distinction.

Adverse control: take NM-07's paired artificial sources with A_b(s)=1+b 6^(-s)+6 36^(-s), b=2,6, common artificial conductor 36. Decompose each shifted positive K_n(u±log6) and unshifted K_n(u) with the same coefficients as NM-07; put the shift mark in an additional finite register (or encode the joint finite mark and n in integer addresses). Exactly the same isometry and stable-label construction holds for both artificial kernels. For b=6 the extra polynomial has off-axis zeros (NM-07). Its negative logarithmic derivative has an independently injected composite coefficient b log 6, while actual prime phases satisfy S_6=S_2 S_3. The authentic primitive conductor-one source and its prime-power half-density are not replaced by this control; the fake flag is visible in the source tape. A matched genuine primitive non-Euler comparison is still UNVERIFIED. The label dilation alone cannot prove RH, even with a positive completed theta carrier, perfect phase cancellation, and all finite address moments. The positive amplitude vs signed logarithmic-response firewall remains.

## MM-05 — the memory-write optical theorem for signed arithmetic (PROVED LOCAL)

For consistent finite signed/complex binary cylinder charges w_b with w_empty=h0>0 and w_b=w_b0+w_b1, let C_m=sum_{|b|=m}|w_b|. For each parent define delta_b=|w_b0|+|w_b1|-|w_b|. For two nonzero child charges a,b,

    delta = 2|a||b|(1-cos(arg a-arg b)) / (|a|+|b|+|a+b|).

If a=b=0 set delta=0; if just one is zero the delta is also zero. Proof: difference of squares and the declared child-to-parent complex addition basis. This diagnostic has no phase interpretation without the same marked complex basis at all depths. In the real case, delta=2 min(|a|,|b|) for opposite signs, zero otherwise.

Let lambda_m=sum_{|b|=m} delta_b/C_m. The normalized phase-routing ledger is exact:

    C_(m+1) = C_m (1+lambda_m)
    D_m = log(C_m/h0) = sum_{j<m} log(1+lambda_j).

This includes cancellation across child histories, not merely scalar norm of the returned total. For every consistent sheet the following are equivalent: subexponential C_m; Cesaro mean of log(1+lambda_j) tends to zero; and normalized accumulated write cost D_m=o(m). Finite sum of the positive log charges is stronger and equivalent to bounded C_m. The little-o is necessary; a uniformly small constant leakage is not enough. This is a precise scalar phase-debt law, not a physical Hamiltonian.

For the authentic reflected completed source set X(a)=Xi(sqrt(a)), A=9/4, H_A(v)=X'(A(1-v))/X(A(1-v))=sum h_n v^n. Use no zero coordinates. The exact word charge for length m and k ones is

    w_b = d_(k,m-k) = sum_{j=0..m-k} (-1)^j binom(m-k,j) h_(k+j).

The identity d_(k,l)=d_(k+1,l)+d_(k,l+1) is immediate. Then the grouped charges are W_(m,k)=binom(m,k) d_(k,m-k), and C_m is their l1 norm. In particular lambda_m can be computed from m+1 count-addressed parent pairs:

    lambda_m = sum_{k=0..m} binom(m,k)
        (|d_(k,m-k+1)|+|d_(k+1,m-k)|-|d_(k,m-k)|)/C_m.

By ND-02, for this source and anchor the true asymptotic write cost per step is log R_*; therefore zero Cesaro write cost is equivalent to RH. Moreover ND-07's source-derived bound gives all m<=22 C_m=h0 (so lambda_j=0 for j<22) and D_m<=log(396/395)+(m/2)log(25600/25599). These finite results are inherited, not new interval evaluations. Neither the small bound nor finite zero routing cost certifies infinite zero rate.

Fresh observation: source charges can be classified by an arithmetic contraction/carry rule rather than by individual hypothetical zeros: prove a mean-vanishing aggregate of the *opposite-sign sibling minimum*. This is a different local diagnostic, but its asymptotic criterion is equivalent to ND-02, not a weaker proof of RH. MM-06's additive-error propagation permits a weaker resource discipline than a fixed bounded budget; the existence of an exact source compiler still requires proof.

## MM-06 — cofinal observer memory and summable/additive repair (PROVED LOCAL; source compiler OPEN)

A signed or complex trace-class initial readout B on a Hilbert space with one coherent nested family of binary projections P_b=P_b0+P_b1 determines w_b=Tr(B P_b). For self-adjoint B (actual sheets are real), sum |w_b|<=||B||_1 as in ND-04. For complex B use duality: construct contraction sum phase(conj w_b) P_b to realize sum |w_b| in trace pairing. Conversely if sup C_m<infinity for consistent charges, the linear functional on cylinder functions has uniformly bounded norm, extends to continuous functions on {0,1}^N, and by Riesz is a finite complex measure nu of variation sup C_m. On L²(|nu|), word indicators are nested projections, and a rank-one trace-class readout from the unit-modulus density dnu/d|nu| and constant 1 reproduces all charges with trace norm |nu|(space) (zero measure is trivial). Thus an abstract common bounded normal readout exists iff total variation is bounded; the conclusion does not require a physical infinite tape, and the concrete Hilbert realization may be a different representation from MM-01. Under RH positivity of the sheets produces that representation, but using it to prove RH would be circular.

A less restrictive cofinal mechanism allows the observer to evolve memory between depths. Suppose for each m a self-adjoint trace-class B_m and finite positive readout effects E_(m,k) give exact W_(m,k)=Tr(B_m E_(m,k)), sum E=I. Let

    B_(m+1)=Phi_m(B_m)+R_m,

where Phi_m is positive trace-preserving and linear, possibly between different Hilbert spaces. No CP assumption is needed for the following norm inequality. Decompose the self-adjoint input into positive and negative Jordan parts; positivity and trace preservation imply ||Phi_m(B_m)||_1<=||B_m||_1. Triangle inequality and induction give

    C_m <= ||B_m||_1 <= ||B_0||_1 + sum_{j<m} ||R_j||_1.

The norm of R_j counts signed calibration/repair resource, not physical heat. If the cumulative repair is exp(o(m)) (in particular polynomial or bounded per-step additive repair), ND-02 yields RH. This is not just constant total storage: unbounded memory dimension and unbounded but subexponential repair budget are allowed. It also avoids forcing a single normal limit in the integer prefix code. One may allow an additive error in the readout with total l1 residual eps_m if C_m <= ||B_m||_1+eps_m and eps_m=exp(o(m)); a relative error bound in a normalized return is insufficient.

Hostile control: take a conjugate pair x=1/2+3i/8 and xbar with equal weights. The signed cylinder sum is one; ND-02's control proves C_m grows like (5/4)^m even though phase-only raw unitary evolution is possible. The MM-01 code stores every word perfectly, but no exact common bounded readout can exist; any positive trace-preserving repair implementation of these charges must cumulatively pay exponential trace-norm cost, and individual finite-depth normalized preparations can pay the inverse overlap cost from NM-08. A bounded signed real law 2 Bernoulli(1/5) minus Bernoulli(4/5) can have negative entries while C_m<=3, so bounded readout by itself is not generally positivity. It is the specific ND completed-source factorization that upgrades subexponential bound to RH.

This gives the precise new engineering/proof target: construct source-dependent maps Phi_m and explicit R_m using the original arithmetic activation/carry/renewal and completed Gamma/pole source, identify their outputs with the exact binomial difference readout, and bound cumulative repair without assuming RH, positive-real response, or source sheet positivity. MM-04 gives canonical labelled input and finite preparation cost but no such transport for X'/X. Need a trace-class compiler for the logarithmic *derivative*, not Xi amplitude. A norm estimate after replacing actual signed output by |W|/C_m silently pays the missing bill. A global uniform bound merely restates RH via ND-02; an unrestricted existence claim for a compiler is also equivalent (under RH use the positive common readout and identity channel). A source-side local construction with summable or additive polynomial residuals would provide an independently attackable mechanism. No such compiler constructed.

## MM-07 — Collatz: reversible memory can be phase-locked even along an unclosed orbit (PROVED LOCAL; NOT a Collatz proof)

For the shortcut map T(n)=n/2 if n even, (3n+1)/2 if odd on positive integers, write epsilon(n)=n mod 2. Take the marked state (n,r), r>=1. Update

    (n,r) -> (T(n), 2r+epsilon(n)).

This is injective: recover epsilon from the record's low bit, r by integer division by two, and n=2T(n) for even epsilon or n=(2T(n)-1)/3 for odd epsilon; on the image the latter is a positive odd integer. The map is a basis isometry on ell² of (n,r), and pairing the same marked address with its conjugate is a fixed phase code for any real diagonal clock (e.g. log n+log r on one side). Its range is not necessarily all addresses; a unitary implementation must retain/declare a complementary space. The record has the parity of each forward step in order and permits exact reverse execution. It does not assume existence of infinite completed time.

Any finite path, including arbitrarily long paths if an exceptional orbit existed, admits this same embedding. Thus retaining all causal information cannot exclude an exceptional itinerary. For the 5n+1 analog (odd->(5n+1)/2), the positive nontrivial cycle 13->33->83->208->104->52->26->13 has exactly the same reversible code and phase locking (inverse odd n=(2T-1)/5). The control falsifies any universal inference that reversible phase memory by itself implies descent to the prescribed trivial cycle. It is not a Collatz counterexample.

For actual T, a deterministic trajectory with uniformly bounded log n is bounded in positive integer address, hence eventually periodic by pigeonhole; this excludes escape ONLY under that additional bound, and says nothing about excluding nontrivial cycles. Record cost grows with time regardless of whether n decreases. A proof must couple memory cost back to actual arithmetic winding/height (not impose bounded total record energy, which would disallow infinite nonhalting execution by definition). MM-01 and the paired arithmetic marks establish the code without that bound. Neither universal recurrence nor uniqueness of the trivial cycle follows.

## MM-08 — the intrinsic activation-count memory: a positive source law and its local Bernoulli compiler (PROVED LOCAL)

This is the bridge from arithmetic spectral alignment to an actual latent memory count, with no nontrivial zero supplied. At A>0 define

    G_A(z)=X(Az)/X(A)
          = integral K(u) cosh(sqrt(Az) u) du / X(A).
    p_j = [z^j] G_A(z)
        = A^j integral K(u) u^(2j) du / ((2j)! X(A)), j>=0.

Evenness of K removes sinh; cosh(sqrt(Az) u) is entire in z. Absolute convergence on compact z-disks follows from K's exponential moments. Every p_j>0 (including j=0), and sum p_j=1 by Tonelli. Thus J, an integer count of even activations, is a bona fide random variable determined by the full completed arithmetic source, not by the zeros or an arbitrary tape. One can also retain the actual integer summation address n of MM-04, using the positive joint coefficients obtained with K_n instead of K. The normalized source measure for a factorization into conditional clocks is

    dnu_A(u)=K(u) cosh(sqrt A u) du / X(A).
    P(J=j|u) = (A u²)^j / ((2j)! cosh(sqrt A u)).
    G_A(z)= integral [cosh(sqrt(Az)u)/cosh(sqrt A u)] dnu_A(u).

The conditional law is half of a Poisson count of parameter sqrt A |u| conditioned on an even count. More significantly, the classical cosh product (NIST DLMF 4.36.2, https://dlmf.nist.gov/4.36.E2) gives, for every real u,

    G_(A,u)(z) = product_{k>=1} (1-q_k(u)+q_k(u) z),
    q_k(u) = A u² / (A u² + pi²(k-1/2)²).

Sum q_k(u)<infinity, so the independent Bernoulli bits exist on a product probability space and only finitely many are activated almost surely (union bound on arbitrarily late successes). Their count has the same law as the conditional even activation count; this follows by convergence of finite products at 0<=z<=1 and uniqueness of generating coefficients. At u=0 all bits vanish. Each u-dependent stable memory is an explicit infinite set of potential slots with finitely many actual writes, and requires no zero positions. Slot indices are from the elementary cosh product, NOT zeta zeros or new prime sources. Coupling those records to the actual n label is a declared joint instrument. This is an unconditional local compiler, not an unconditional global independent Bernoulli factorization.

## MM-09 — arithmetic Palm readout and a probability-only sufficient compiler (PROVED LOCAL; global compiler OPEN)

The normalized source count above carries the true reflected log response:

    H_A(v) = G_A'(1-v)/(A G_A(1-v)).
    A h_n = (-1)^n (d/dz)^(n+1) log G_A(z)|_(z=1) / n!.

In particular A h_0=E J; factorial cumulants of positive counts can have either sign. Equivalently A H_A(v)=E[J(1-v)^(J-1)]/E[(1-v)^J] near 0, with the J=0 numerator defined as zero. This is a conditioned Palm (size-biased count minus one) ratio, not just an amplitude. The numerator and denominator have authentic positive source witnesses separately, but division is the unpaid signed readout. This identity is derived directly from the source Taylor series; no Euler product is continued as a positive law outside its convergence domain.

If the whole J were a sum of independent Bernoulli bits with probabilities q_i in [0,1) and sum q_i finite, then G_A(z)=prod(1-q_i+q_i z) and

    h_n=(1/A) sum_i q_i^(n+1).

Indeed G'_A/G_A gives the sum of simple fractions and their convergent Taylor expansion about 1. Then w_b=(1/A) sum_i q_i^(k+1)(1-q_i)^(m-k) is nonnegative at every address. This yields a direct probability model of the true log response: selecting slot i with weight q_i/(sum q_i), then independently interrogating that slot m times with Bernoulli probability q_i, produces w_b/h0. It is a readout protocol, not a claim that the same one physical bit emits independent outcomes without preparation. Its positive source is now the *global* factorization, not only the conditional u slices.

For the authentic entire X of order at most 1/2 (ND-01), RH implies the above global factorization via its genus-zero product: centered pairs on the imaginary axis give positive q_i=A/(A+gamma_i²), counted with multiplicity, sum q_i finite. These symbolic spectral values are used ONLY in this implication, never as construction data. Conversely if the source law has the stated factorization, all W_m are nonnegative, so ND-02 implies RH. This is the classical real-negative-zero/independent-Bernoulli correspondence recast as an authentic count-memory target, not a new priority claim or a proof by naming independence.

**Approximation theorem (independent of X):** Let G be an entire probability generating function. Suppose finite sums J_l of independent Bernoulli bits converge in distribution to the law of G; no control on their complex generating functions is given. Then G has no nonreal or positive real zeros. Proof: means mu_l=sum_i q_(l,i) are uniformly bounded. Otherwise some subsequence tends to infinity; Var J_l<=mu_l and Chebyshev give P(J_l<=mu_l/2)<=4/mu_l, contradicting tightness. For each k, the probability p_(l,k) is bounded by E binom(J_l,k)<=mu_l^k/k!, by expanding the elementary symmetric sum. Discrete convergence gives p_(l,k)->p_k. On each compact |z|<=R the power series is now dominated by sum (M R)^k/k!, M=sup mu_l; hence the pgfs converge locally uniformly to G. Each finite product has only nonpositive real zeros. Hurwitz on the connected slit C excluding the nonpositive real ray (and G(1)=1) excludes zeros there. In the authentic case G_A(0)>0, so zeros must be strictly negative. Since X(Az)=Xi(sqrt(Az)), this implies RH. Conversely RH yields finite independent truncations converging in distribution because the sum of probabilities of omitted activations tends to zero. Thus simply approximating the positive authentic count law by finite independent-bit count laws, in distribution (equivalently total variation here on the discrete space), is sufficient. No quantitative rate, complex-plane uniform estimate, or signed all-depth representation is required as input. The proof supplies the missing analytic lift. The existence of arbitrary successful approximants is still an equivalent characterization, not an independently established property of the actual source.

**Independent conditional clocks do not glue automatically.** In MM-08, conditioning on u makes every J_u a Poisson-binomial count. Mixing the laws does not preserve that class or its closure. A precise countermodel uses two c=sqrt A |u| values, 0 and log 2. Mix their pgfs with weights 8/13 and 5/13 (cosh(log 2)=5/4). The result is

    G_fake(z) = (8+4 cosh((log 2) sqrt z))/13.

At z=0 it equals 12/13 and at z=1 equals 1. Every coefficient is nonnegative, all conditional slots are coherent, and yet cosh((log 2) sqrt z)=-2 has the nonreal solution z=((arcosh 2+i pi)/log 2)². This violates the approximation theorem's necessary condition. This is an artificial two-atom mixture, not an authentic K or a matched conductor test. NM-07/MM-04 supply the matched artificial conductor and fake composite controls. The simple counterexample pinpoints the gluing obstacle even when the microscopic conditional slot construction is individually exact. Conditional independence is not unconditional independence; a shared latent clock correlates slots.

A new source-side target is to compile the directly available p_j into a sequence of finite independent-bit count laws converging in total variation, WITHOUT spectral-zero inputs. This changes both the observable (a positive integer-count distribution rather than a signed log derivative) and the proof language (finite probability factorization rather than passivity of an analytic quotient). The target is equivalent to RH by the theorem, but two attackable intermediate operations are exposed: (i) exact source-side couplings turning conditional slots into common-clock slots; (ii) error estimates for discarding or normalizing these slots in count law. The two-atom control defeats arbitrary-mixture gluing, so the transformation must use the actual K_n/prime-Gamma-pole structure. An authenticated finite Jensen polynomial sign/discriminant is a possible negative witness, not an all-depth positive proof. Do not substitute a fit to a few small p_j for convergence.

## MM-10 — actual shared-clock covariance, and the deterministic cofinal compiler (PROVED LOCAL, global root property OPEN)

The MM-08 conditional slots on the authentic nu_A measure are NEVER independent unconditionally. Write R=|u| and B_i its conditional independent bits. For i!=j,

    Cov(B_i,B_j)=Cov(q_i(R),q_j(R))
       =(1/2) E[(q_i(R)-q_i(R'))(q_j(R)-q_j(R'))] > 0,

where R' is an independent copy of R. Both functions are strictly increasing on R>0, and nu_A has a positive density on that interval, so the expectation is strictly positive. This is a source-specific strict correlation, not merely a toy counterexample. It does not rule out a DIFFERENT globally independent representation of the COUNT. It rules out identifying the raw conditional slot labels with such a representation. The local phase-lock needs recoupling at the global observer frame.

Set c=sqrt A R, mu(c)=E[J|R]=c tanh(c)/2, v(c)=Var(J|R)=(c tanh c+c² sech² c)/4 by differentiating the conditional pgf. Since sum q_i²=mu-v, the exact law of total variance gives

    E J - Var J = E[sum_i q_i(R)²] - Var(mu(R)) = A h_1.

The last identity follows by differentiating G_A at 1 and MM-09. All quantities are finite by the source exponential moments. The first signed write balance compares loss of conditional independent fluctuations against the positive shared-clock covariance; conditional passivity does not settle the total. ND-07 proves h_1>0 at A=9/4, so this second-order necessary condition is known to hold there; it neither establishes all higher factorial cumulants nor independence. Computing all q_i individually is not required. This covariance is a true source-derived observable in the declared probability model but not the physical stress kernel or completed Weil form.

There is also a deterministic candidate for MM-09's independent-bit approximation. For N>=1 form the classical scaled Jensen polynomial from the directly computed source coefficients

    Q_N(z)=sum_(j=0..N) p_j ((N)_j/N^j) z^j ,
    (N)_j=N(N-1)...(N-j+1).

Normalize Q_N by Q_N(1)>0. For each fixed j the multiplier tends to 1 and is in [0,1], so summability and dominated convergence give total variation convergence to (p_j). (On compact complex disks the same proof uses entire G_A.) Thus the *convergence* part of the probability compiler is completely automatic for this candidate. If there is an unbounded sequence of N with Q_N's zeros all negative real, classical finite polynomial factorization gives finite Bernoulli count laws for exactly those normalized Q_N. MM-09 then implies RH. No fitted root locations are used. Zero cannot be a root since p_0>0. This is a cofinal Jensen criterion, not a claim of novelty for the Jensen method. The point is to separate the paid approximation step from a genuinely missing arithmetic slot-factorization step; we do not assume its root property, and finite numerical root finding cannot settle it. Literal p_j use the completed integer theta sum, conductor, Gamma/pole and half-density of NM-04; arbitrary positive moment kernels need not satisfy the needed property. The artificial mixture of MM-09 is ruled out for a cofinal sequence by the same theorem, while the matched artificial non-Euler control remains distinguishable by the composite source tape.
