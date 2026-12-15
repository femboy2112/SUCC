# NUMMI: marked interventions, reciprocal geometry and completed-source scattering

## NM-01 — The marked-quarter optical theorem (PROVED LOCAL, classical unitary colligation)

Let H=H_C ⊕ H_V be declared orthogonal memory and reaction spaces and J a port Hilbert space. Choose a unitary U=[A B; C D] on H⊕J. With x_j=(c_j,v_j), define x_(j+1)=Ax_j+Bu_j and y_j=Cx_j+Du_j. All quantities are in a common calibrated positive quadratic norm. The record is (clock, source version, port, u_j, y_j, preparation, frame, x_0); a mere button sequence does not supply it.

For every finite horizon N, conservation gives

    sum_{j<N}(||u_j||²-||y_j||²)
       = ||c_N||²-||c_0||² + ||v_N||²-||v_0||².

For two histories u,w, possibly with different initial states, unitarity preserves their inner product. Summation gives the polarized ledger

    sum <u_j,w_j> - sum <y_j(u),y_j(w)>
       = <x_N(u),x_N(w)> - <x_0(u),x_0(w)>.

Thus for zero preparation and linear maps S_N,K_N,V_N from the entire input sequence to returns, computational residue and reaction residue, respectively,

    I - S_N* S_N = K_N* K_N + V_N* V_N.

The proof is telescoping inner-product preservation, so it also covers coherent multi-time input superpositions. For nonzero input energy and zero stored preparation the normalized defect is (||K_N u||²+||V_N u||²)/||u||². With nonzero stored state the increments can be signed, and previous input can return as later output. Normalizing each step without recording the preparation confuses a conditional gain with resource injection.

For |z|<1, set G(z)=(I-zA)^(-1)B and S(z)=D+zCG(z). A is a contraction by compression of U. U maps (zG(z)u,u) to (G(z)u,S(z)u). Pair two such inputs and outputs to obtain

    I - S(w)*S(z) = (1-conj(w)z) G(w)*G(z).

This is a genuine polarized optical identity and implies S is Schur. It is a theorem about a specified input-output realization, not about an arbitrary arithmetic quotient. At z=w the RHS splits under the declared C,V projections. Input-output data alone do not identify that partition: hidden-unitary conjugation A->RAR*, B->RB, C->CR* preserves S and can redistribute the two labelled energies unless additional geometric instruments mark those subspaces. The simple cycle (u,c,v)->(y=v,c'=u,v'=c) yields identical two-step zero outputs for an early quarter, a late quarter and no quarter, but different hidden terminal states. Exact receipt covers this, the full input Gram, nonzero initial states and the two-frequency kernel.

## NM-02 — frame heat, force and work are different ledgers (PROVED LOCAL with declared dynamics)

For a unit-norm Schrödinger state psi and moving orthogonal aperture P(t), p=<psi,P psi> satisfies

    p' = <psi,(P' + i[H,P])psi>  (hbar=1).

Differentiate directly; the P' term is aperture motion, the commutator is transfer in a fixed frame. The normalized projected state has the additional derivative term -(p'/2p) psi_obs. A frame change alone is not an energy injection. For an actual sequence of postselections v_j=P_j U_j v_(j-1), unnormalized survival is product of conditional survival probabilities and ||v_(j-1)||²-||v_j||²=||(I-P_j)U_j v_(j-1)||². Summation telescopes; if discarded records physically return, use NM-01 rather than treating them as erased. Energy is not generally additive across projections when H has off-diagonal blocks: <psi,H psi> includes 2Re<P psi,H Q psi>. A positive norm ledger is not by itself a physical heat ledger.

A mechanical action/reaction control: H=p_o²/(2M)+p_c²/(2m)+V(q_o-q_c), differentiable V. Hamilton's equations give p_o'=-V', p_c'=V', hence total momentum conserved and forces equal/opposite. The kinetic work rates are -V' q_o' and V' q_c'; their sum is -dV/dt. The interaction stores the difference rather than creating work. For externally controlled H(t), the total Schrödinger energy derivative is <partial_t H>. None of these identities forces a nonzero energy cost for every observation: a commuting controlled phase can exchange no carrier energy while encoding information in an ancilla. A real force calibration and apparatus protocol are needed. "Virtual rail" is a declared model variable, not a proven physical field.

## NM-03 — genuine Euler interferometer and marked prime costs (PROVED LOCAL; Re s>1)

On l²(N) let L|n>=log(n)|n>, psi_sigma = sum n^(-sigma/2)|n>/sqrt(zeta(sigma)), sigma>1, U_t=exp(-it L). Then a_sigma(t)=<psi_sigma,U_t psi_sigma>=zeta(sigma+it)/zeta(sigma). By the authentic Euler factorization, independent prime-exponent states with probabilities (1-q_p)q_p^k, q_p=p^(-sigma), yield a_p=(1-q_p)/(1-q_p exp(-it log p)). The infinite product converges for sigma>1; the integer source is recovered from finite prime sets by unique factorization and monotone convergence of the positive normalization sums. No fake address is inserted.

The exact local return defect is

    1-|a_p|² = 2 q_p(1-cos(t log p))/(1-2q_p cos(t log p)+q_p²).

For a declared ordering of prime gates, telescoping yields 1-|prod a_p|²=sum_p (1-|a_p|²) prod_{q preceding p}|a_q|². The total is invariant, attribution to successive gates is order-relative. The exact log attenuation is sum_{p,k} (1-cos(k t log p))/(k p^(k sigma)). The double-angle identity bounds attenuation at 2t by four times that at t. No phase/amplitude gain is inferred after leaving the convergent domain. Exact probes use sigma=2 and independent rational torus phases, not one common real logarithmic clock; the analytic proof is valid for that common clock. Mutation of a composite address changes the source log coefficients as in NM-07 and UZ-1.

## NM-04 — the COMPLETE xi amplitude is an unconditional positive interferometer (CLASSICAL theta identity + PROVED LOCAL interpretation)

Use conductor one and the genuine integer theta sum psi(x)=sum_{n>=1} exp(-pi n² x). Set F(u)=exp(u/2)psi(exp(2u)). Classical Jacobi reflection gives F(-u)=F(u)+sinh(u/2), so F'(0)=-1/4. The original theta donor (TC) gives, for Xi(z)=xi(1/2+z),

    Xi(z)=1/2+2(z²-1/4) integral_0^infty F(u) cosh(zu) du.

Integrating F'' twice against cosh(zu) gives -F'(0)+z² integral F cosh; the boundary at infinity vanishes by superexponential decay. Hence

    Xi(z)=integral_R K(u) exp(zu) du,
    K(u)=F''(u)-F(u)/4 (u>=0), K(-u)=K(u).

Differentiation termwise gives for u>=0

    K(u)=exp(u/2) sum_{n>=1} (4a_n²-6a_n) exp(-a_n),
    a_n=pi n² exp(2u).

All terms positive since a_n>=pi>3/2. Reflection makes K smooth at zero; K has all exponential moments. The 1/2 boundary term is retained, not dropped; this is the full s(s-1) pi^(-s/2) Gamma(s/2) zeta(s)/2 completion. This proof imports classical theta reflection, not RH. NIST DLMF 25.4 and original theta donor TC are provenance.

For every real tau, define the probability dmu_tau=K(u)exp(tau u)du/Xi(tau). Xi(tau)>0 by this integral. In L²(mu_tau), input e0=1, L=mult by u, U_t=exp(itL). The returned amplitude

    a_tau(t)=<e0,U_t e0>=Xi(tau+it)/Xi(tau)

satisfies |a_tau|<=1 unconditionally, even inside the critical strip. This is an explicit completed source-faithful interferometer for the AMPLITUDE, not for Xi'/Xi. It is distinct from the Euler probability at sigma>1: on that domain with s=sigma+it and tau=sigma-1/2 the amplitude equals the Euler factor of NM-03 times the normalized Gamma/log-pi factor and s(s-1)/(sigma(sigma-1)). The whole product is the positive theta return; the rational polynomial factor need not be contractive separately. No Euler product is continued as an independent positive probability into the strip.

## NM-05 — the geometry reaction rail is an exact marked derivative (PROVED LOCAL)

In the common space L²(du), psi_tau=sqrt(dmu_tau/du). Let m_tau=E_tau L and V_tau=Var_tau L>0. The positive smooth full-support density makes V_tau positive. The frame tangent is

    partial_tau psi_tau=(L-m_tau)psi_tau/2,
    g_tau=||partial_tau psi_tau||²=V_tau/4.

Here g_tau is the one-dimensional projective metric in this real normalized gauge. The derivative of the return is

    d_tau a=E_tau[(L-m_tau) exp(itL)].

The tangent vector e1=(L-m_tau)psi_tau/sqrt(V_tau) is unit and orthogonal to psi_tau. Project U_t psi_tau onto psi_tau, e1 and their orthogonal remainder Q2. Pythagoras gives exactly

    1-|a|² = |partial_tau a|²/V_tau + ||Q2 U_t psi_tau||².
    (equivalently |partial_tau a|²/(4g_tau) + remainder).

The two rails are now operational: the first is the change of response along the declared frame geometry, the second is everything orthogonal to the returned amplitude and that tangent. This is not a claim that the remainder is physical thermal energy, nor that the derivative is Newtonian force. It is a dimensionless normalized input-output defect with independently defined geometry.

At nonzero return let M(z)=Xi'(z)/Xi(z). Differentiating the normalization gives partial_tau a=a(M(tau+it)-M(tau)). Thus the exact conditional response satisfies

    |a|² |M(tau+it)-M(tau)|² <= V_tau(1-|a|²).

The normalized derivative can diverge when the return is small, without any raw gain in U_t. The raw ledger stays finite at a=0. At tau>0, m_tau=M(tau)>0 by evenness/positivity of K. In the region |a|²>=V_tau/(V_tau+m_tau²) the inequality implies Re M>=0 (where a !=0). This is a local sufficient amplitude test, not a global zero exclusion; it says nothing near a vanished return. The whole response, including injection/normalization, is required.

## NM-06 — coherent Chebyshev/FM is an exact return of hidden rails (PROVED LOCAL)

Gram-Schmidt real polynomials in L²(mu_tau) gives e_n (e0=1, e1 centered/normalized). They are complete: if h orthogonal to all powers, the entire function integral conj(h(u)) exp(zu) dmu_tau(u) has all Taylor coefficients zero by exponential moments and Cauchy-Schwarz. Fourier uniqueness for finite measures gives h=0. In this real basis U_t is complex symmetric (its matrix entries are integrals of real products times exp(it u)), and unitary. Set a_n(t)=<e_n,U_t e0>. Then

    sum_{n>=0}|a_n(t)|²=1,
    a_0(t+s)=sum_{n>=0}a_n(t)a_n(s).

The series converges absolutely by Cauchy-Schwarz; no conjugate appears in the second identity, because the matrix is symmetric in this declared basis. In particular

    a_0(2t)=a_0(t)² + sum_{n>=1}a_n(t)²,
    |a_0(2t)-a_0(t)²|<=1-|a_0(t)|².

More generally the mixed defect is at most sqrt((1-|a_0(t)|²)(1-|a_0(s)|²)). The first hidden coefficient is partial_tau a/sqrt(V_tau). The higher coefficients are source-relative retained response. Operator multiplication U_(2t)=U_t² and cos(2tL)=2cos²(tL)-I give true Chebyshev doubling, but scalar projection does not commute with that doubling. This is the precise FM closure in the full carrier, without an extra phase-energy source. It controls the amplitude, NOT the conditioned logarithmic derivative.

## NM-07 — the same optical law survives off-axis controls (REFUTED implication)

Re-use the actual RR-09 paired artificial source, b=2,6:

    A_b(s)=1+b 6^(-s)+6 36^(-s),
    c_b=6/(7+b),
    Xi_b(z)=c_b (exp(z log 6)+exp(-z log 6)+b/sqrt(6)) Xi(z).

Both have same artificial conductor 36, real Gamma, exact reflection, positive normalized Dirichlet coefficients and same uncompleted residue (one). Their theta densities are c_b times [K(u-log 6)+K(u+log 6)+(b/sqrt(6)) K(u)], positive, even, and all exponential moments. They obey EVERY NM-04–06 optical and tangent identity for all tilts, not merely a finite jet match.

For b=2, the factor's zeros lie on Re z=0: solve cosh(z log 6)=-1/sqrt(6). For b=6, a factor zero occurs at

    z=(arcosh(3/sqrt(6))+i pi)/log 6

and its symmetric companions. Equivalently the polynomial in x=6^(-s) changes sign between -1/6 and -1/3 and again before -1, so one added zero has 1/2<Re s<1. No zero of the actual zeta was supplied or used. Entire multiplication cannot cancel an added zero. At the composite 6 the added negative log derivative Dirichlet coefficient is b log 6, violating actual von Mangoldt support and multiplicativity. The exact source UZ-1 instrument detects that injection (with its specified half-density). The artificial conductor is shared across the pair, not equal to actual conductor one. This is not a genuine primitive non-Euler L-function comparison. That authentic comparison remains UNVERIFIED.

Verdict: conservation, full theta-amplitude passivity, retained tangent geometry, phase doubling and reflection alone cannot prove RH. They are compatible with an off-line pole of M. This is stronger than a finite synthetic simulator counterexample.

## NM-08 — price of unmarked renormalization and an actual RH criterion (PROVED LOCAL; independent bound OPEN)

For finite complex cells w_k of nonzero sum h, suppose w_k/h=<f,E_k s>/<f,s> where ||f||=||s||=1, E_k are orthogonal projections summing to I and <f,s> !=0. The sum of |<f,E_k s>| is at most sum ||E_k f|| ||E_k s|| <=1. Thus

    |<f,s>| <= |h|/sum |w_k|.

Equality is attainable: set s_k=sqrt(|w_k|/C), f_k=conj(w_k/|w_k|)s_k, C=sum|w_k|, zero components where w_k=0. Then <f,E_k s>=w_k/C and <f,s>=h/C. In a pre/postselection implementation the success probability is at most |h|²/C², achieved by the explicit factorization. Applies also to POVM effects by using their square roots. It counts a declared conditioning probability, not thermodynamic work.

For the actual ZR/ND binary sheets W_(m,k) of conserved h0>0, this implies that every such projective realization of the EXACT normalized sheet requires success probability <= exp(-2D_m), D_m=log(C_m/h0). If an off-line zero existed ND-02 gives exponential C_m. It follows that such a realization cannot keep subexponential inverse success cost. Conversely a cofinal source-faithful realization with success >= exp(-o(m)) would imply RH by ND-02. ND-04 already gave a related trace-class/total-variation criterion; this is its operational pre/postselection cost, not an independent proof of its premise. Do not count separate preparations at each depth as a common physical carrier.

Control: x=1/2+3i/8, |x|=|1-x|=5/8. The complex binomial cells sum to 1 while C_m=(5/4)^m. Exact optimal success (16/25)^m, despite phase-only unitary interrogation of normalized pre/post states. Closure and coherent doubling alone do not prohibit this conditional amplification. The raw amplitude is bounded; normalization discards the coin cost.

For the actual theta return, a source-specific signed target without division is

    J(tau,t)=Re(Xi'(tau+it) conj(Xi(tau+it)))
      = Xi(tau)² [m_tau |a|² + Re(conj(a) partial_tau a)].

RH iff J>=0 for all tau>0 and real t. Necessity follows from the classical positive-real criterion CS-05 and continuity at zeros. For sufficiency J is half the tau derivative of |Xi|². A zero at interior tau>0 would force |Xi|²=0 at all smaller positive tau by monotonicity and nonnegativity, contradicting isolated zeros of a nonzero entire function. Reflection excludes the left half-plane. This is an equivalent criterion, not proof progress by itself. An explicit zero-independent kernel for it follows by multiplying the theta integrals and symmetrizing:

    J(tau,t)=integral_R integral_R ((u+v)/2)
       K(u)K(v) exp(tau(u+v)) cos(t(u-v)) du dv.

With r=(u+v)/2,d=u-v (unit Jacobian), even K yields

    J(tau,t)=2 integral_{r>0} r sinh(2tau r)
       integral_R K(r+d/2)K(r-d/2) cos(td) dd dr.

All integrals absolutely converge for fixed tau,t. A positive integrand before the cosine does not give a positive transform. NM-07 defeats a generic positive-theta argument. The remaining challenge is the actual integer theta / prime-source coupling: prove that this specific signed Fourier transform has the required sign, or produce an actual source-dependent colligation for S=(M-alpha)/(M+alpha), alpha>0, in the Cayley disk of CS-06. Such a Schur realization, equal to the true germ by source calculation and nonconstant, gives Re M>=0 and excludes interior poles (an off-line pole of M would yield S=1 at an interior point). Replacing M with the passive amplitude a is invalid. The source must retain conductor one, prime powers, half-density, Gamma and pole normalization; fake-six, phase, half-density, matched artificial and genuine non-Euler controls remain compulsory. No actual global J bound or colligation has been constructed.

Next discriminator: exploit the same actual prime addresses in the marked theta kernel, rather than merely its positivity. On a fixed real tilt compute signed dyadic contrasts of J using exact source control and compare to RR-09 b=2,6. A successful theorem must explain why the genuine source cannot generate an interior reflection-gain pole. A finite sign bank, no matter how large, is not a universal result.
