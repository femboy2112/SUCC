# CAVITATIS III — coherent shift response and a two-scale RH spectral cavity

## CC-01. A tight basis of actual ternary boundary responses

Use the literal TC-01 and DA-02 objects at fixed h!=0; for sufficiently large B the reduced Q_h=3^(e-v_3(h)), T=Q_h/3, L=T/3 are all defined with e-v_3(h)>=2, T asymp_h B. Let A(t) be the actual reduced ternary unit chirp on Z/T and a(t)=conj A(t), with inner product normalized by T. Its exact signed autocorrelation from TC-02 implies that a_d(t)=a(t+d), 0<=d<L, are orthonormal: every nonzero difference of these shifts has modulus less than L and is not a multiple of L. The Fourier support of a has exactly L modes (one signed class mod3), each with squared modulus 1/L. All shifts lie in that space, so these L vectors form an orthonormal BASIS of it, with projector P_res. The frequency basis and the shifted chirp basis are mutually unbiased there. In particular for any sets S of frequency coordinates and D of these shift labels,
    ||P_S P_D|| <= min(1,sqrt(|S||D|/L))
by the Hilbert-Schmidt norm of the corresponding matrix; every nonzero matrix entry has magnitude 1/sqrt L. This is an exact waveguide between two representations of the same arithmetic sector. The reference mixture L^-1 sum |a_d><a_d| is P_res/L. A fixed boundary projection P sees average weight Tr(P P_res)/L, including a rank bound rank(P)/L. None of this assumes the selected d=0 direction is typical.

Fold the actual complement F_h(t)=exp(2 pi i h w^(3)/16^t), t=1,...,B, to g(r)=(T/B)sum_(t equiv r mod T) F_h(t), as TC-03. Then ||g||_T^2<=1+T/B by Cauchy-Schwarz. Define the relative boundary response (shift only the extracted port, not the original whole arithmetic trajectory)
    C_B(d)=B^-1 sum_t A(t+d) F_h(t)=<a_d,g>_T.
The actual W_B(h)=C_B(0)+O_h(log B/B). The full response ledger is EXACT:
    sum_(d=0)^(L-1) |C_B(d)|^2 = ||P_res g||_T^2 <= 1+T/B.    (CC-TIGHT)
For any subset D, including data-dependent choices, its squared responses sum to at most the same budget. A persistent actual coherent amplitude cannot persist along many orthogonal boundary perturbations. This exact tight-frame strengthening of the sparse frequency slit in #776 is not an independent-prime assumption or an averaging substitute for the zero-seeded source.

For a declared u>=0 with 3^u=o(B), use relative shifts d=j3^u in [0,L). There are M_u~L/3^u ->infinity. LTE ensures the changed charge c_h 16^-d agrees with c_h modulo 3^(u+1) (or trivially at d=0); thus the perturbations keep the specified low ternary readout, while retaining the same actual complementary word and clock. For every fixed a>0, at most (1+T/B)/a^2 of these distinct shifts have |C_B(d)|>=a. The mean squared change from the literal response satisfies
    S_u = M_u^-1 sum_(d in bank) |C_B(d)-C_B(0)|^2
        = |C_B(0)|^2+O_h(M_u^-1/2).                    (CC-SUSCEPTIBILITY)
This follows by expanding the square and using CC-TIGHT and Cauchy-Schwarz; one can bound the error by (1+T/B)/M_u+2|C_B(0)|sqrt((1+T/B)/M_u). Hence vanishing of the mean-square boundary susceptibility for every fixed h on dyadic shells is equivalent to selected normality, and a persistent bias forces order-one response to almost every such low-place-compatible perturbation. This is a sharp, source-authenticated perturbation diagnostic: the same complement is retained, only the specified chirp boundary is rotated. No claim that a perturbed source equals the original zero-seeded BBP recurrence; the observable stability estimate S_u->0 itself remains open. A lock g=a_0 has C_B(0)=1 and all other basis responses zero in the comparison cyclic chart. It is perfectly compatible with the tight ledger. This explicitly refutes the inference from coherent conservation alone to zero selected overlap.

Optional cell version: for any partition Lambda of actual clocks into M nonempty cells with n_lambda samples, fold F on each with normalization T/n_lambda. Its folded norm squared <=(T/n_lambda)ceil(B/T). For any common shift bank D of L' distinct basis labels, Bessel gives
    (1/L') sum_(d in D) sum_lambda (n_lambda/B)|C_lambda(d)|^2
        <= M (1+T/B)/L'.
Thus even fully adaptive partitions with M=o(L') have a vanishing mean shifted conditional response. Individual d=0 still unpaid. If preserving additional clock residue constraints choose shifts that are multiples of their lcm, with enough basis labels left. This is a sharp sample-budget warning rather than a uniform theorem at singleton labels.

## CC-02. RH: remove the smooth and prime-square background with two dilation plates

This builds directly on read-only #775 VA-02/03 and uses the ORIGINAL prime-only Chebyshev function theta(x)=sum_(p<=x)log p, x>=1. No numerical nontrivial zero positions used as construction inputs. Define dilation D_a f(x)=f(ax), a>1, and actual two-boundary response
    F_a(x)=(D_a-a)(D_a-sqrt(a)) theta(x)
          =theta(a^2 x)-(a+sqrt(a))theta(ax)+a^(3/2)theta(x).
The two smooth modes x and sqrt(x) are killed exactly. In the Mellin chart the multiplier on a mode x^s is (a^s-a)(a^s-sqrt(a)). It annihilates the prime-number background and the real critical prime-square pole, but cannot annihilate a nontrivial zero in 1/2<Re s<1 because their moduli differ. On the critical line it may alias a nonzero ordinate if exp(i gamma log a)=1. Use two incommensurate scales a=4,9: log4/log9 irrational by unique factorization, so no nonzero ordinate aliases in both. These scales also make every finite filter coefficient integral. This is a specific pair of arithmetic boundary operators, not an identification with physical Casimir forces or an assumption of Weil positivity.

For ||f||_sigma^2=int_1^infty |f(x)|^2 x^(-2sigma) dx/x, the following holds for EACH fixed a>1:
    RH iff ||F_a||_sigma<infinity for every 1/2<sigma<1.       (CC-RH)
Proof: let E=theta-x, G=(D_a-a)E; F_a=(D_a-sqrt(a))G. By VA-02, the corresponding weighted E criterion is RH. Forward follows since dilation is bounded with norm at most a^sigma. For the reverse, use x=a^j v, 1<=v<a, and exact recurrence G(a^(j+1)v)=sqrt(a)G(a^j v)+F_a(a^j v). Put g_j(v)=a^-j sigma G(a^j v), f_j(v)=a^-j sigma F_a(a^j v). Then
    g_(j+1)=a^(1/2-sigma)g_j+a^-sigma f_j.
On the Hilbert space of the cell with weight v^-2sigma dv/v, iterate and use the geometric convolution bound in ell^2:
    ||G||_sigma <= ||G||_[1,a),sigma /sqrt(1-a^(1-2sigma))
                 + a^-sigma ||F_a||_sigma/(1-a^(1/2-sigma)).
The boundary term is finite for the actual finite prime count. Next recover E from G=(D_a-a)E via VA-03's exact future inverse
    E(x)=-sum_(j>=0) a^(-j-1) G(a^j x),
which telescopes using E=o(x) by PNT. The weighted norm is <=||G||_sigma/(a-a^sigma), by summing the dilation norm bounds, with the same a.e. identification as VA-03. Thus E is in every stated space, hence RH by the inherited Mellin pole argument. The two recovery directions matter: the lower exponent is reconstructed from finite PAST boundary data and the upper from the PNT FUTURE boundary. Dropping either homogeneous solution without its boundary condition would be invalid. No new upper estimate on F_a has been proved.

## CC-03. Even the compensated critical field cannot be vacuum-zero

The exact Mellin transform H_a(s)=int_1^infty F_a(x)x^-s dx/x for Re s>1 has meromorphic continuation from the identity
    H_a(s)=(a^s-a)(a^s-sqrt(a)) G_P(s)/s + entire boundary terms,
    G_P(s)=sum_p log p p^-s.
The terms from changing integration limits in theta(ax),theta(a^2x) are integrals over [1,a] or [1,a^2] of bounded step functions, hence entire. Euler differentiation gives G_P(s)=-zeta'/zeta(s)-sum_(j>=2)G_P(js). By VA-02 the higher-power sum is holomorphic in Re s>1/2. In neighborhoods of critical-line points, the j>=3 tail is holomorphic; G_P(2s) extends there via the same formula and the classical absence of zeros on Re s=1. At s=1/2 the j=2 term is the prime-square pole, and zeta(1/2) is nonzero by the alternating eta series; the multiplier kills that pole. At a nonreal critical zero rho=1/2+i gamma of multiplicity m_rho the residue is exactly
    r_(a,rho)=-(m_rho/rho)(a^rho-a)(a^rho-sqrt(a)).
This construction uses no zero locations; the existence of nonreal critical-line zeros is classical (Hardy, NIST DLMF 25.10(i), https://dlmf.nist.gov/25.10). For any such rho at least one of a=4,9 has nonzero residue, so at least one of ||F_4||_(1/2),||F_9||_(1/2) is infinite: a finite norm at the critical exponent would give H_a(rho+delta)=O(delta^-1/2) by Cauchy-Schwarz, incompatible with a pole of nonzero residue. This is not an RH proof; it demonstrates that even removing the unavoidable real prime-square mode does not imply finite TOTAL critical energy. RH allows nonzero oscillations exactly on the critical boundary.

A quantitative lower bound, conditional only for the finite norm case, makes this distinction explicit. For any finite set E of distinct nonreal critical zeros,
    liminf_(eps->0+) eps sum_(a=4,9)||F_a||_(1/2+eps)^2
        >= (1/2)sum_(rho in E)sum_(a=4,9)|r_(a,rho)|^2.   (CC-NOISE)
If RH is false, the norms are infinite for sufficiently small eps by the nonvanishing off-line residue in the strip, so the extended-real inequality is automatic. Under RH the norms are finite and the Laplace/Mellin representations hold on Re s>1/2 by the already-proved norm bound. Set g_a(t)=e^(-(1/2+eps)t)F_a(e^t), t>=0. Pair with unit test functions sqrt(2 eps)exp(-eps t+i gamma t); their Gram matrix tends to the identity for a fixed finite distinct-ordinate bank, since cross entries are 2eps/(2eps+i(gamma'-gamma)). The pair magnitudes are sqrt(2eps)|H_a(rho+2eps)|, so projection/Bessel with the Gram inverse gives the claimed lower bound after multiplying by eps and taking the limit (the residue asymptotic gives |r|^2/2). A single zero already makes the sum positive. No assertion about summability over all zeros, a sharp global asymptotic, or a new stability proof. The "noise" is a nonremovable spectral response of the declared arithmetic filter, not a probability law on zeros. The missing RH theorem is still the upper estimate in CC-RH. The completed zeta functional equation, PNT, classical prime-power correction and RH error criterion remain the original inputs; this is not a replacement for the full Gamma/pole/Weil source contract. Do not export as a solved RH handoff.

Primary references: NIST DLMF 25.10 and 25.16, https://dlmf.nist.gov/25.16 ; prior #775 VA-02/03 exact source prime-power Mellin derivation and dilation inverse. Tests in probe.py only certify finite algebraic filter identities, not complex analytic pole or asymptotic results. CC-01 exact frame and selected response budget; CC-02/03 paper deductions/reformulations under cited classical theorems; selected boundary stability S_u, RH stability and all normality gates OPEN.