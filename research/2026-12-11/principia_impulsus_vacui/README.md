# PRINCIPIA IMPULSUS VACUI — BBP probe recoil, future-field instrument, and boundary determinant

Date: 2026-12-11 (US Eastern). Additive child of SORTITIONIS #893 at f6cc4a2ed7eede857131338a15d3e6c5e1655678; its main baseline is Main XXVIII 129234ac. Author cue: the probe's form couples observer momentum to a virtual field, generating the probabilistic support of future arithmetic realization. Steelman: construct a source-marked translation-invariant interaction with reciprocal momentum exchange, actual BBP probability, a repeatable future instrument, and an explicit resolution/energy price. "Vacuum" is the specified uniform mathematical rotor/fair-bit carrier. This is not a claim that real quantum vacuum produces arithmetic truths or provides free energy.

Pinned read-only context: #893 V-01–05 (README blob a296e289605dad7e7bc7b073c5fe5572889f6e18); #888 SOCIETATIS at 5a50998f (metadata, previous source guards), #890 FIDELITATIS 83b0656b, #891 PORTARUM e2bc2872, #892 INSTRUCTIONIS 3df283b2, #885 DIFFUSIONIS 7d4d9e4, #886 CONNECTIVITATIS e7ad3c34, #882 SUBTRACTIONIS 52a2dd02 (PR inventory and prior read-only review in #893). No sibling merge or full audit. AGENTS.md and METHOD govern draft, claim scope and validation. Classical ingredients (Fourier/Parseval, conditional instruments, Fredholm product, elementary convolution and Sobolev difference estimates) are proved or stated with their scope below; no priority claim. Original BBP identity inherited from #893, DOI 10.1090/S0025-5718-97-00856-9.

## IV-01. Native event geometry and reciprocal sharp recoil (PROVED LOCAL)

Let c=(4,4,4,2,1) and assign marks m=1..15 to j=0..4 with these multiplicities. For k>=0 let q_(k,j)=1/[(8k+j+1)(8k+j+2)]. On T=R/Z with normalized Lebesgue measure define the disjoint intervals

    I_(k,m)=[m/16^(k+1), (m+q_(k,j(m)))/16^(k+1)).
    A=union I_(k,m), f=1_A, alpha=|A|=pi/16.

This is V-01's exact geometric clock and suffix rational threshold written in the uniform real coordinate, with dyadic endpoint choices null. The source force r_k=sum_m q_(k,j(m)) is the literal four-fraction BBP form. Denote interval starts a_(k,m), lengths l_(k,m). Nothing random is assumed about the radix orbit of alpha.

Two rotors x (SUCC), y (FUCC), and a pointer C² have joint Hilbert space L²(T²) tensor C². Use P_S=-i hbar d_x, P_F=-i hbar d_y with periodic domains. For bounded differentiable relative potential V(y-x) and usual free kinetic terms, [H,P_S+P_F]=0 on a smooth core; dP_S/dt=V'(y-x), dP_F/dt=-V'(y-x). The model below specifies a relative-coordinate unitary pulse rather than claiming a native physical force.

For r=y-x let U_A(r)=(1-f(r))I+f(r)X (X flips pointer). Bounded unitary multiplication commutes with simultaneous translations, hence preserves total momentum spectral subspaces exactly, including for nonsmooth f. Uniform plane waves and pointer |0> give outgoing (1-f(r))|0>+f(r)|1>. Born probability alpha. With Fourier convention fhat(m)=integral f(r)exp(-2pi i m r)dr, nonzero m contribution is fhat(m)|-m,m> tensor (|1>-|0>). Vacuum momentum in units 2pi hbar has probabilities 2|fhat(m)|² for m!=0, and (1-alpha)²+alpha² at zero; observer receives opposite shift. Nonzero recoil mass 2alpha(1-alpha) by Parseval. Starting at any integer plane-wave labels shifts the pair by the same (-m,m). Total momentum eigenvalue is preserved exactly; this does NOT establish finite individual expectations for the discontinuous pulse, nor does symmetric spectral weight prove directed momentum transfer. IV-02 shows the individual absolute momentum expectation diverges.

## IV-02. Logarithmic vacuum response and sharp-probe cost (PROVED LOCAL)

Write D_A(t)=|A symmetric_difference (A+t)|=||f(.+t)-f||²_2. For t->0 on T,

    D_A(t)=30 |t| [L-2 log_16 L]+O(|t|), L=log_16(1/|t|).       (1)

Proof for t>0; D is even. Let K be the first k for which l_(k,mark j=4)<t. For small t, K>=1. In the first K shells all 15K intervals have length >=t. Each gap between consecutive intervals (including adjacent shell boundaries and wrap around) is >=16^(-K)/2, since every threshold <=1/2. Also 16^(-K)>=t(8K-3)(8K-2)>=30t, by the last full shell. Therefore translating the finite union A_K by t gives D_(A_K)(t)=2(15K)t exactly. The omitted mass is <=16^(-K)/[(8K+1)(8K+2)] by V-02 geometric tail. By the first excluded minimum interval,

    |A\A_K| < 16t (8K+5)(8K+6)/[(8K+1)(8K+2)] <33t  (K>=1).

For two sets E,F, |D_E(t)-D_F(t)|<=2|E symmetric_difference F| by triangle inequality for symmetric differences. Thus |D_A(t)-30Kt|<66t. The inequalities defining K imply L=K+2log_16 K+O(1), hence K=L-2log_16 L+O(1). This proves (1), including the coefficient of the log-log term. The same asymptotic holds for any multiplicative shadow whose positive thresholds are bounded above and below by fixed multiples of original thresholds and stay <=3/4; then the same proof uses a fixed original cutoff adjusted by O(1), gaps >=16^(-K)/4, and a comparable tail. In particular V-05's rational-moment shadow has the SAME two leading coefficients.

Sobolev consequence: for 0<s<1, Parseval and Tonelli give

    integral_0^(1/2) t^(-1-2s) D_A(t) dt
      =4 sum_m |fhat(m)|² integral_0^(1/2) t^(-1-2s) sin²(pi m t) dt.

For nonzero m the inner integral is bounded above and below by positive s-dependent constants times |m|^(2s), by substituting u=|m|t (use u in [1/4,1/2] for lower, integrable small/large bounds for upper). By (1), f in H^s iff s<1/2 (also f in L²); not in H^(1/2), and thus not H¹. Accordingly the sharp outgoing state has infinite expected |P_F| and infinite free kinetic energy. Conservation of total momentum holds in spectral sense, not by subtracting divergent individual first moments. The logarithmic response is a property of the constructed probe geometry, including a rational nonnormal shadow, not a pi-normality estimate.

## IV-03. Exact-probability, finite-cost chiral transfer and optimal resolution price (PROVED LOCAL)

For 0<epsilon<1/4 use the rational polynomial kernel K(s)=15/16 (1-s²)^2 for |s|<=1, zero otherwise. It has integral one and Fisher integral integral K'^2/K=10 (zero outside support, integrand 15s² inside). Periodize K_e(t)=e^(-1)K(t/e), and set J_e=(1-e²)K_e+e², p_e=f*J_e. It is C¹, 0<p_e<1 everywhere since 0<alpha<1, and integral p_e=alpha EXACTLY. This is a blur of the specified event, not insertion of a known numerical alpha into the apparatus; equivalently use a uniform-jitter branch with probability e². If original clock/channel marks are required, retain the jitter realization and source tags; an unmarked blurred outcome alone cannot authenticate those marks.

Let ell be any integer, phi(r)=2pi ell r, and theta=arcsin sqrt(p_e). Define

    U_e,ell(r) = [[sqrt(1-p_e), -exp(-i phi)sqrt(p_e)],
                  [exp(i phi)sqrt(p_e), sqrt(1-p_e)]].

This C¹ unitary is generated during a declared pulse of duration tau by the bounded relative interaction H_int=(hbar/tau)theta(r)[[0,-i exp(-i phi)],[i exp(i phi),0]], taking free kinetic evolution absent during the pulse or working with this stipulated interaction-picture pulse. No autonomous realization with the ordinary free Hamiltonian assumed. Total momentum conserved exactly. The outgoing relative pointer vector psi=(sqrt(1-p_e),exp(i phi)sqrt(p_e)). Its acceptance law remains alpha. In the initial plane-wave pair p_S,p_F (physical momentum units), recoil delta has

    E delta = J = 2pi hbar ell alpha,
    E delta² = hbar² integral [p_e'^2/(4p_e(1-p_e))+(2pi ell)² p_e] dr.
    E delta | accept = 2pi hbar ell,  E delta | reject = 0.

Proof: compute psi^*(-i hbar d_r)psi and hbar²||psi'||². Real amplitude derivative terms cancel in first expression; normalized postselected real amplitudes give zero mean except the explicit chiral phase. Observer change = -delta. For free kinetic energy P_S²/(2M_S)+P_F²/(2M_F),

    Delta E_free = (p_F/M_F-p_S/M_S) J
                   +(1/(2M_S)+1/(2M_F)) E delta².

Thus a calibrated directed transfer encodes alpha=pi/16, but energy for a pulse must be accounted for in a driver/work ledger. For ell=0 there is no directed mean and the same acceptance; reversal ell->-ell flips the mean without altering any acceptance probabilities. This is a decisive countercontrol against "the probability law fixes the direction or magnitude of momentum flow." The relative phase is a declared operational transport, not an inferred physical gauge or arithmetic charge.

Finite-cost upper bound: p'=integral J'_e f and -p'=integral J'_e(1-f). Weighted Cauchy-Schwarz gives p'^2/[p(1-p)]<=integral J_e'^2/J_e<=10/e² pointwise. Derivative vanishes outside the e-neighborhood of the boundary of the first N=ceil(log_16(1/e)) shells and the e-neighborhood of the tail [0,16^-N]. That region has measure <=60Ne+3e. Hence integral theta'^2=O(log(1/e)/e); fixed ell contributes O(1). For the sharp target psi_ell=((1-f),exp(i phi)f) the squared L² approximation error eta_e obeys eta_e<=2||p_e-f||_1 by pointwise Hellinger inequality. By (1) and convolution, eta_e=O(e log(1/e)), including the e² uniform mixture. For every sufficiently small error budget eta>0 one can choose e comparable to eta/log(1/eta) with sufficiently small constant so eta_e<=eta.

Matching lower bound: for ANY H¹ two-component relative state g with ||g-psi_ell||²<=eta, shifting by t changes sharp pointer label on a set of measure D_A(t); different pointer labels orthogonal, so ||tau_t psi_ell-psi_ell||²>=2D_A(t), even when ell!=0. Triangle inequality and the H¹ translation estimate give

    |t| ||g'|| >= sqrt(2D_A(t))-2sqrt(eta).

Take t=C eta/log(1/eta) with a sufficiently large fixed C, ensuring D_A(t)>=8eta by (1), for all sufficiently small eta. Then ||g'||²>=D_A(t)/(2t²), i.e. Omega(log²(1/eta)/eta). Combining upper and lower, the infimum of relative derivative energy among H¹ states within squared L² error eta is

    Theta(log²(1/eta)/eta), eta->0, fixed ell.                   (2)

The upper witnesses are exact-alpha normalized probe states, so the same order holds even with that extra restriction. Physical energy units multiply by appropriate hbar²/reduced-mass factors. This is an optimal approximation law for the declared geometry, not a derivation of SUCC gravitational inertia or a universal physical uncertainty principle. V-05's rational shadow obeys the same order.

## IV-04. The observer's future field is an exact repeatable instrument (PROVED LOCAL)

Let a_0(r)=sqrt(1-p_e), a_1(r)=exp(i phi)sqrt(p_e). For any observer state rho (possibly entangled with retained memory), fresh independent vacuum rotor in uniform ket |0>_F and blank pointer, expand a_o in Fourier series. With S_m multiplication by exp(2pi i m x) on observer, tracing the outgoing rotor after pointer outcome o gives the unnormalized instrument

    I_o(rho)=sum_m |ahat_o(m)|² S_(-m) rho S_(-m)^*.

The expansion follows by orthogonality of vacuum momentum kets, initially for pure states then by linearity/trace norm continuity. Sum of weights = ||a_o||² = alpha for o=1 and 1-alpha for o=0. Therefore trace I_o(rho)=p_o trace rho independently of rho and any prior record. Even with observer recoil and adaptive intervening operations, repeated identical probes of fresh uniform rotors generate iid Bernoulli(alpha) pointer outputs. This is an explicit causal propagation of future probabilistic support, while the global interaction stores the opposite momentum shifts. No assertion that one finite physical vacuum provides infinitely many fresh independent rotors.

After N probes the accepted count M has exact binomial law. The sample mean estimator pi_N=16M/N converges almost surely by the strong law, with variance 256alpha(1-alpha)/N. Hoeffding (classical iid bounded-variable bound) gives P(|pi_N-pi|>=d)<=2exp(-2N d²/256). An absolute error tolerance of order 16^(-n) can therefore be achieved with N=O(16^(2n) log(1/error probability)); a certified digit needs an interval not crossing its digit boundary, not just a nominal tolerance. Alternatively measure outgoing rotor momentum (fresh rotor each round); its exact distribution, including conditional pointer labels, is independent of observer input and has finite variance at fixed e. For ell!=0, pi=16 E delta/(2pi hbar ell) and the empirical recoil mean gives another strongly consistent estimator. The two estimators are coupled by the same experiment, not independent evidence of source normality. No observed random record creates or changes the fixed arithmetic value.

The distinct tasks: estimating a fixed computable event measure (done here); proving selected orbit normality (open); deriving a native physical vacuum and energetic source (unverified).

## IV-05. Multiparticle boundary determinant, signed transfer to BBP (PROVED LOCAL)

On the marked one-particle space l²({(k,m)}), let W_M be the diagonal unitary with entries exp(-2pi i M l_(k,m)), for integer frequency M. Then W_M-I is trace class since sum |exp(-2pi i M l)-1|<=2pi |M| alpha. Its Fredholm determinant is defined here simply as the absolutely convergent product of diagonal entries and satisfies

    det W_M = exp(-2pi i M alpha).

Proof: finite products are exp(-2pi i M sum lengths); take the absolutely summable limit. At radix resonance M=h16^n, h nonzero fixed integer, the determinant of the first n shells (15n marks) is exactly exp(-2pi i h S_n) using V-03's boundary residue sum. Its difference from det W_M is <=2pi |h|/[(8n+1)(8n+2)]. In particular conjugating signs if needed, base-16 normality iff the selected shell mean of these marked determinants tends to zero for each fixed h!=0. This is an exact *signed* many-mark observable, not a claim of physical fermions or quantum speedup.

There is a direct spectral bridge to the momentum-generating form:
    2pi i M fhat(M)
      = sum_(k,m) exp(-2pi i M a_(k,m)) [1-exp(-2pi i M l_(k,m))].
For M=h16^n, start phases of all k<n equal one. Consequently

    |Tr(I-W_M)-2pi i M fhat(M)|
       <=4pi |h|/[(8n+1)(8n+2)].

Proof: termwise integrate each interval, and bound tail factor |1-exp(-2pi i M a)|<=2 times 2pi|M|l, then apply V-02's tail mass bound. All signed Fourier coefficients at integer multiples of M supply corresponding trace probes with their respective tail budgets. If exact tail contributions can be subtracted, traces of W_M^r for 1<=r<=15n determine the finite marked determinant by Newton identities. Proof: the characteristic polynomial coefficients satisfy k e_k=sum_(r=1..k)(-1)^(r-1)e_(k-r)Tr(W_M^r); e_0=1. No uniform stability under noisy trace reconstruction established. One trace alone is insufficient: diag(1,-1) and diag(i,-i) both trace zero with opposite determinants. Unmarked momentum power is still weaker: A and its complement have identical sharp recoil power law, yet opposite determinant phase and swapped acceptance. Hence one cannot silently promote dephased spectral power, positive response, or single-probe agreement to actual selected signed cancellation.

New native target: exploit exact alignment of all earlier BBP starts at the radix resonance and the marked determinant, with finite-trace tail guards and the actual chronological aperture. A source-conditioned signed determinant/character bound or a calibrated arithmetic estimate of its Newton combinations would decide normality. The identities above alone do not prove decay. Retain the immutable marks and compare raw vs regularized readouts; never replace selected n by independent random frequencies.

## IV-06. Coherent finite-probe shadow bound (PROVED LOCAL)

Let B be a competing event on the same circle and d=|A symmetric_difference B|. For the same chiral phase, let V_A,V_B be the isometries from observer to observer+fresh uniform rotor+pointer induced by their pulses. For sharp pulses V_A^* V_B=(1-d)I: integrate the pointwise pointer overlap over uniform y, independent of x. For the same smoothing kernel, the scalar c=integral [sqrt(p_A p_B)+sqrt((1-p_A)(1-p_B))] obeys c>=1-||p_A-p_B||_1>=1-d (sqrt(ab)>=min(a,b), convolution contraction). Thus V_A^*V_B=c I, even tensored with arbitrary observer memory. For N uses on fresh uniform rotors with identical intervening operations (including coherent dilation of adaptive measurements and memory retention), pure global output overlap is c^N. For mixed input purify. Trace distance of pure normalized states is sqrt(1-|overlap|²) (diagonalize their two-dimensional span), and discarding or measuring cannot increase distinguishability. Therefore for any such N-use experiment the difference in probability of any final outcome is at most

    sqrt(1-c^(2N)) <= min(1,sqrt(2Nd)).

This bounds even coherent access to retained output rotors, not arbitrary direct manipulation of the fresh source input. It is not a claim about algorithms with arbitrary source-oracle queries.

Apply V-05 shadow with identical marks through k<L, multiplier F differing by <=delta on [0,a]. The corresponding interval starts coincide, and length differences are bounded by 16^(-k-1)delta a^(8k+j+1)/(8k+j+1). Summing over 15 marks and k>=L gives

    d <= delta 16^(-L) a^(8L+1)/(8L+1).

Thus arbitrarily close rational nonnormal completion is indistinguishable to arbitrary prescribed accuracy by any finite number of these vacuum couplings, even with optimal coherent retention and identical adaptive controls. It also shares IV-02/03's logarithmic response and resolution price. The source-map defect is not erased: a symbolic exact check of the literal forcing or a distinguishing later mark can separate it; the bound only concerns the restricted instrument. This is a quantitative fellowship/Ring guard: increasing energy and preserving correlation do not authenticate the exact source by themselves.

## Claims and next falsification

| ID | Status | Content |
|---|---|---|
| IV-01 | PROVED LOCAL | Literal BBP rotor event, exact reciprocal recoil and total momentum conservation |
| IV-02 | PROVED LOCAL | 30 t (log_16(1/t)-2 log_16 log_16(1/t))+O(t) response; infinite sharp kinetic and absolute-momentum costs |
| IV-03 | PROVED LOCAL | Finite-cost exact-alpha chiral pulse, directed flux ledger; optimal sharp-approximation derivative energy |
| IV-04 | PROVED LOCAL | Arbitrary observer state, fresh vacuum repeatable instrument, iid future outcomes and consistent estimators |
| IV-05 | PROVED LOCAL | Trace-class determinant equals actual BBP phase; radix-aligned signed momentum trace approximation |
| IV-06 | PROVED LOCAL | Coherent finite-probe distinguishability bound and exponentially close nonnormal rational shadows |
| IV-R1 | REFUTED | Same acceptance fixes directed impulse (ell=0,+1,-1 control) |
| IV-R2 | REFUTED | Log response, conservation, vanishing uncertainty or finite-probe agreement alone entail normality (V-05/IV-06) |
| IV-C1 | OPEN | Selected native determinant cancellation, equivalent to pi normality |
| IV-C2 | UNVERIFIED | Native physical coupling, autonomous driver/energy ledger and connection to real vacuum |

TLICA: literal source contact and exact basis transport established for the specified circuit; analytic/source-map adequacy depends on the actual four-fraction forcing and preserved marks, not finite probe overlap. Momentum and quadratic response are separate diagnostics. No new Collatz, RH, physical gravity, or normality proof. Best next probe: source-native signed endpoint determinant estimate on cofinal actual BBP shells, distinguishing the rational shadow and source-incorrect aliases. Exact trace reconstruction has a growing dimension and a stability debt; report raw determinant, signed traces, tail errors, marks, and discrimination separately.

Validation: probe.py and VALIDATION.md. Infinite claims follow from stated derivations; finite rational controls are not independent proofs. Full repository checkout/required suite/provenance/Lean/hosted CI not certified, no core changes, sibling merges or manual workflow dispatch. Draft review only.
