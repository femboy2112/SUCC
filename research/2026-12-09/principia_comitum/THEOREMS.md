# PRINCIPIA COMITUM — causal relays, distributed diamond reconstruction, and a fleet normality criterion

2026-12-09. Additive child of CONI #814 at 24ca0c4309bcf2e735b70e752353c7aa0e832ea5. Read-only APERTURAE SPECTRALIS #813 at a814f3d68566bff75ce7941aa94508acb34d5384, EXPLICATIONIS #812 at 7ebb7ac7a0b47f37f2bbaa432937c81a09108a4c and #811, PRAETERITI #809 at 62ef362b0d8fa0d7a4399d8605fbbaf78549b7da, NOETHERIANA #808 at b035aa621c39b68854cebb95d3ddadc4c7febda5, CONNEXUS #800 at 545affce47ef5d31b882a3ae9de49c339d415d20, QUADRATURAE #794 and original inverse-Hamiltonian energy. The author proposes that a leading subjective observer can always communicate with a lagging observer following the same carrier path, reconstructing both of the follower's lightcones, so a fleet rather than a single infinitely old observer may resolve pi normality. Steelman: reconstruct finite causal diamonds at increasing resolution, and distribute source-authenticated statistical obligations across a cofinal family of observers. Separate physical causal signals, internal source clock, exact rational carrier lift, finite empirical statistics and universal proof. No RH/GRH or external proof-status premise is needed here. No physical backward communication, supertask, normality or RH proof. Main and original source unchanged.

## CO-01. Usable causal lead in Minkowski space (paper proof, declared geometry)

In 1+1 Minkowski coordinates with light speed c>0, choose 0<=v<c and leader worldline X_A(T)=vT, follower worldline X_F(T)=v(T-Delta) with coordinate-time lag Delta>0, in their domains after respective births. Internal stages are T and T-Delta (or both divided by the same Lorentz factor for proper clock units). These are distinct delayed trajectories, NOT communication to an earlier event on one timelike worldline. At coordinate T0 leader sends backwards at speed c. Solve vT0-c s=v(T0+s-Delta). Then reception delay s=v Delta/(c+v), and the leader's emission stage minus the follower's reception stage is
    L_usable=Delta-s=Delta/(1+v/c).
If transmission of a complete payload or processing takes additional coordinate-time d, use the smaller usable lead L_usable-d. This is exact kinematics for this chosen ideal signal and trajectories; it is not a bandwidth assumption or a derivation of arithmetic light speed. If v=0 both spatial coordinates coincide, but distinct internal origins can still differ. For an observer on the SAME worldline at an earlier physical event, causal signalling to that past event is impossible. Simultaneity remains frame-dependent; the send-receive ordering is causal and invariant.

For the local finite CONI diamond, use c=1, integer null lattice and calibrated common frame. At follower clock n let
    P(t,x)=R^+_(n+t+x) mod 2^k,
    Q(t,x)=R^-_(n+t-x) mod 2^k,
where R^+ is literal source and R^- the declared companion, both at integer clocks. If the leading record contains BOTH ordered worldline sequences at every address n-L..n+L, then the entire |t|+|x|<=L diamond is reconstructed by indexing those records. This is CNX-02's characteristic formula realized as a relay. For native recorded past only, require n-L not before the recorded beginning. Given the exact calibrated bilateral model one can instead compute the missing earlier values; this is model-based inference, not an observed signal. The future apex requires record through n+L, so integer L<=floor(usable lag) after clock calibration. The same two records give all intermediate waist data. Neutral sum alone cannot generally recover independent characteristic channels (CNX-02 mutation); a missing outer record changes the corresponding incoming characteristic without changing the central present.

More precisely for arbitrary independent finite characteristic states over Z/2^k, the ordered pair on 2L+1 sites is a lossless screen for this finite diamond, since it includes t=0. It distinguishes 2^(2k(2L+1)) states, hence requires that many distinguishable messages or >=2k(2L+1) bits if no side information. This is a cardinality bound for the unrestricted code, NOT a lower bound for compressing the single fixed source. Causal access alone does not establish that communication capacity. Fixed lag gives bounded directly recorded horizon. A family of growing lags can cover each finite radius eventually, not an actually delivered infinite message.

General covariant finite-diamond containment check: in null coordinates u=t+x,v=t-x, a rest diamond of radius T about o is the product of intervals [u_o-T,u_o+T] and [v_o-T,v_o+T]. A second diamond of radius L at o' in a frame of rapidity eta has half-widths L exp(eta), L exp(-eta) in these coordinates. Inclusion iff |u_o'-u_o|+L exp(eta)<=T and |v_o'-v_o|+L exp(-eta)<=T. This uses continuously transported coordinates; no arbitrary boost invariance of the fixed native lattice. Geometry does not reconstruct unknown Cauchy data. The finite positive/negative rails are a model sector, not complete physical lightcones.

## CO-02. One authentic terminal lift reconstructs a whole window; precision debt (paper proof)

b=16, R_0=0, R_n=b R_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2), beta=15pi/16, y_n={b^n beta}. For fixed source and exact unwrapped rational R_M at leader stage M, any m<=M is recoverable using
    R_m=b^(m-M)[R_M-sum_(j=m+1)^M b^(M-j) g(j)].
For negative m use the explicitly declared calibrated bilateral extension of PT-02, not physical prehistory. Companion rail requires its own model/record. A real unwrapped error in R_M contracts by b^(m-M); a 2-adic error expands by that rational factor in 2-adic norm. To recover R_m modulo 2^k from R_M in the 2-adically integral model, k+4(M-m) bits suffice (source terms known exactly). This loss is sharp on unrestricted compatible local lifts: two terminal values differing by b^(M-m)2^(k-1) agree modulo 2^(k+4(M-m)-1) and have different predecessor residues mod 2^k. For exact modulo-one HOMOGENEOUS phase at stage M, its predecessor L=M-m ticks earlier has b^L preimages under multiplication by b^L; 4L binary bits of branch selection suffice/are necessary for unrestricted exact inversion. A fixed authenticated source and root may remove the ambiguity; no information lower bound is inferred for a computation of one known trajectory. See also #811/#809 for earlier retrospective precision tests.

For actual completed phases do NOT simply identify R_m with b^m beta. Inherit #808's positive tail
    T_M=b^M beta-R_M,
    0<T_M<=tau_M=15/[(8M+1)(8M+2)].
Then the leader gives the whole follower window I=[a,z], ell=z-a+1, using one rational terminal R_M with M=z+g, g>=0 (use M>=1). Set
    yhat_m={b^(m-M) R_M}, m in I.
Exact unwrapped difference is b^(m-M) T_M, hence circular distance <= that. Sum:
    (1/ell) sum_(m in I) ||yhat_m-y_m|| <= b tau_M b^(-g)/[(b-1)ell].
This is a rigorous finite lookahead certificate for the REAL circle phase and requires no observed future beyond M. Finite digit reconstruction at a radix cut requires checking that the enclosing real interval does not straddle a digit boundary; phase distance alone does not imply the digit. For each fixed finite interval of future digits, more exact lookahead can eventually disambiguate because beta is irrational; this has no uniform finite delay claim for arbitrary expanding digit horizons. An exact lifted state with known source can also generate later finite raw states directly; that is deterministic model computation with paid input, not newly observed future data.

## CO-03. Exact all-harmonic Green certificate per relayed window (paper proof)

Use e(t)=exp(2pi i t), w_h=1/(2pi^2 h^2) for integer h!=0, with sum w_h=1/6. For circle phase y define Hilbert vector Phi(y)_h=sqrt(w_h)e(hy) in ell^2(Z without 0), ||Phi||=C=1/sqrt(6). Let
    J(I)=||ell^(-1)sum_(m in I) Phi(y_m)||^2
        =ell^(-2)sum_(i,j in I) B_2({y_i-y_j}),
    B_2(u)=u^2-u+1/6 for 0<=u<=1, periodically extended.
This is the original inverse-Hamiltonian knowledge-deficit energy of the empirical law minus Haar. It includes self-pairs, is nonnegative and <=1/6. It is not a thermal or physical mass observable. The Fourier identity for periodic B_2 follows by integration by parts twice (constant coefficient zero); its absolute convergence justifies the interchange. B_2 is continuous and 1-Lipschitz in circular distance (slope in [-1,1] except the harmless seam). Define Jhat(I) with the rational phases of CO-02. Then
    |J(I)-Jhat(I)| <= 2b tau_M b^(-g)/[(b-1)ell] = E_I.    (CO-RELAY)
Proof: each pair's kernel difference <=delta_i+delta_j, then sum and use CO-02. Unlike a termwise bound on Fourier coefficients, this pays the entire infinite-harmonic energy directly, without a logarithmic loss from truncation. It gives an explicit certified upper U_I=min(1/6,Jhat+E_I) and lower max(0,Jhat-E_I).

Exact computation: if R_M=A/q reduced and D=q b^(M-a), phases have numerator x_m=[A b^(m-a)]_D. Sort x_i. Let S1=sum_(i<j)(x_j-x_i), S2=sum_(i<j)(x_j-x_i)^2. Then
    Jhat=(ell^2 D^2+12(S2-D S1))/(6 D^2 ell^2).
Prefix sums of x and x^2 compute S1,S2 with linear arithmetic passes after sorting; a separate direct pair formula checks it. This is exact rational certification, not a claim of efficient bit complexity or small physical message size.

Universal finite-resolution floor: for ANY ell-point uniform empirical law on the circle (allow duplicates),
    1/(6 ell^2) <= J <= 1/6.
Let F be mean-zero primitive of empirical measure minus Haar, so J=2 int F^2 by Fourier. Between consecutive ordered points, with circular gap d_i>=0, derivative F'=-1. The minimum integral of a slope-minus-one affine function on an interval of length d_i is d_i^3/12 (center its values at zero). Thus J>=sum_i d_i^3/6>=1/(6 ell^2) by Jensen and sum d_i=1. Zero gaps for duplicate atoms cause no problem. Equally spaced ell points attain equality (direct Fourier or integration). Constant tape attains upper 1/6. A fleet of fixed-size windows cannot reach zero mean local energy solely by increasing the number of observers; the local observation radius must grow or small windows become negligible in clock-weighted mass.

## CO-04. Convoy averaging theorem: arbitrary heterogeneous partitions (paper proof)

Take actual shell S_B={B+1,...,2B}, define W_B(h)=B^-1 sum_(n in S_B)e(h y_n), J_B=sum_(h!=0) w_h |W_B(h)|^2. For ANY partition P_B of S_B into consecutive nonempty intervals I, let lambda_I=|I|/B, J_P=sum_I lambda_I J(I). Then
    sqrt(J_B)<=sum_I lambda_I sqrt(J(I))<=sqrt(J_P).         (CO-FLEET)
This is triangle and weighted Cauchy-Schwarz on the same Phi vectors; no independent histories or phase averaging replacing source. Using CO-RELAY,
    J_B <= sum_I lambda_I U_I <= sum_I lambda_I (Jhat_I+E_I).
Leaders may be different at every window, with different forward lookaheads g_I>=0, but all must use the same authenticated zero seed and literal forcing. Since M_I>=min(S_B), uniform total error <=O(B^-2) (in fact weighted O(B^-2/ell) and geometric lookahead). This is valid all integer shells and any partition selected in advance or adaptively, since inequality is deterministic for every partition.

If good windows certify U_I<=delta and cover clock weight 1-rho, while others are unknown, then
    sqrt(J_B) <= (1-rho) sqrt(delta)+rho/sqrt(6).             (CO-COVER)
Thus vanishing tolerance and vanishing uncovered clock density suffice. One good window is not enough. If |W_B(h)|>=eta>0, then J_B>=eta^2/(pi^2 h^2) (both ±h), so for delta<eta^2/(pi^2 h^2), the bad-window clock mass must be at least
    (eta/(pi |h|)-sqrt(delta))/(1/sqrt(6)-sqrt(delta))
when good U_I<=delta (if impossible because eta violates universal J bound, premise fails). This is a persistent-bias witness: a positive density of observers/windows must fail that threshold. It concerns time mass, not raw count of differently sized observers. Repeating the same small observed window many times cannot improve coverage. A stronger geometric claim would require extra physical model.

The same construction works on any prefix {1,...,N}, with the uniform error bound replaced by the actual sum of E_I. Early short prefixes may be discarded with vanishing weight; if lengths at all windows grow, E_I<=C'/ell suffices. Never apply a homogeneous seed shift without including it in the phase reconstruction.

## CO-05. Exact equivalence for every sufficiently growing window partition (paper proof)

This strengthens CO-04 from sufficiency to a schedule-robust equivalence for radix orbits. Use b>=2 arbitrary and y_n={b^n theta}; theta=beta for the actual source. Fix any partitions P_B with
    lambdaSmall_B= sum_I (|I|/B)/|I|^2 -> 0.               (CO-RESOLVE)
Equivalently the clock-weight of windows of bounded length tends zero for every fixed bound. Equivalence proof: weight of length<=K is <=K^2 lambdaSmall; conversely split at K and bound large windows by 1/K^2. This permits arbitrarily slowly growing windows and heterogeneous observer schedules, not a prescribed polynomial radius.

The following are equivalent, with B over all integers:
    (a) theta is normal to base b;
    (b) J_B->0;
    (c) J_P->0 for ANY chosen partition schedule satisfying CO-RESOLVE.
In (c) even existence of ONE such schedule with J_P->0 suffices. The statement also holds through dyadic shells (all B=2^k, not arbitrarily sparse successful shells). The proof of (b) equivalent to (a) uses Weyl and the invariant-measure endpoint lemma CO-06 below. Uniform approximation CO-RELAY implies the same equivalence for rational leader scores sum lambda Jhat, or their certified upper scores, under the literal source and any g_I>=0.

Proof of forward implication (a)->(c), crucially valid for adversarially selected partitions. For fixed integer r>=1 write
    V_n^(r)=r^-1 sum_(j=0)^(r-1) Phi(y_(n+j)),
    E_(B,r)=B^-1 sum_(n in S_B)||V_n^(r)||^2.
Expansion of the squared norm, using y_(n+d)-y_n=(b^d-1)y_n mod1, yields
    E_(B,r)=1/(6r)
       +(2/r^2) sum_(d=1)^(r-1)(r-d)
           sum_(h!=0) w_h Re W_B(h(b^d-1)) + O(r/B).      (CO-LAG)
Indeed pair i<j in the norm has difference frequency h(b^(j-i)-1) at n+i; translating shell by i changes mean of unit bounded phase by <=2i/B, and sum of w_h is 1/6. The O term has absolute constant. Normality makes each fixed nonzero frequency vanish; dominated summation gives E_(B,r)->1/(6r) for fixed r. No growing harmonic estimate assumed.

For window I of length ell, average V_n^(r) over n in I. Its difference from mean_I Phi(y_n) has norm <= C min(2,(r-1)/ell): each shifted interval changes at most 2 min(j,ell) endpoints, and average over j. Jensen in I and triangle in the weighted direct-sum Hilbert space give
    sqrt(J_P) <= sqrt(E_(B,r))
        + C [sum_I lambda_I min(2,(r-1)/ell_I)^2]^(1/2).   (CO-PARTITION)
The error <= C(r-1) sqrt(lambdaSmall_B) tends zero at fixed r. Thus limsup_B sqrt(J_P)<=1/sqrt(6r) for EVERY fixed r. Send r->infinity only after B. This proves (a)->(c) uniformly over schedules with specified vanishing lambdaSmall. Conversely (c)->(b) by CO-FLEET; (b)->(a) by Weyl and CO-06. In fact J_P->0 NECESSARILY forces CO-RESOLVE by the finite floor J_P>=lambdaSmall_B/6, so resolution is not just an arbitrary sufficient hypothesis. This is a complete quantitative fleet criterion, not merely density of topology.

A useful equivalent sliding version: for any L(B)->infinity with L(B)=o(B), E_(B,L(B))->0 iff normality. One proof for forward direction uses the same CO-PARTITION argument applied to each moving interval length L and averages n over S_B; the inner r-window average now extends at most L-1 beyond the shell, and its average differs by O(L/B) from E_(B,r). Converse: sqrt(J_B)<=sqrt(E_(B,L))+C(L-1)/B by averaging the shifted Phi vectors. Also for all fixed h, replace Phi by scalar e(hy), diagonal floor 1/r, and use h(b^d-1) in CO-LAG. For fixed r before B this yields a finite-window witness. The fact each finite region is eventually reconstructible does NOT force its measured norm to be small. Even if theta is normal, arbitrarily long constant digit runs can occur; claiming every observer window succeeds uniformly would be stronger than normality.

## CO-06. Sparse versus cofinal observer certificates; invariant-measure lemma (paper proof)

Let T(x)=b x mod1 and nu_N=N^-1 sum_(n=1)^N delta_(T^n theta). Every weak sublimit of nu_N is T-invariant (telescoping of integrals of continuous tests, error <=2||f||inf/N). Suppose a cofinal sequence N_j with N_(j+1)/N_j<=C0<infinity has certified nu_(N_j)->Haar (e.g. its prefix Green energies tend zero). For any sequence N->infinity choose next N_j>=N with N_j/N<=C0. For continuous f>=0,
    int f dnu_N <= (N_j/N) int f dnu_(N_j).
Thus every weak sublimit nu is dominated by C0 Haar, hence absolutely continuous. An absolutely continuous T-invariant probability is Haar: its Fourier coefficients at h and b^k h agree by invariance and tend to zero for h!=0 by Riemann-Lebesgue (approximate density by trigonometric polynomials in L1). Thus ALL prefixes converge to Haar. This is a real arithmetic orbit result; no need assume a priori that density estimates extend between endpoints. For all dyadic shells J_B->0, decompose dyadic prefix into its dyadic shells plus finite initial endpoints: convexity or Weyl mean gives Haar along dyadic prefixes. Then the lemma (C0=2) supplies every prefix. Conversely normality supplies all shells by subtraction of prefix sums. This makes explicit the last implication in CNX-07: merely transferring endpoint sums to arbitrary partial shells is not generally valid for arbitrary bounded tapes; the orbit invariance and positivity supply the missing argument here.

Thus a fleet can allocate entire prefix certificates across successive geometric scales and need not have one member cover every scale, provided the **actual** certified prefixes are cofinal with bounded ratio and their certified errors tend zero. A single observer holding that entire stream may inherit the same proof obligation; joint evidence must be delivered and retained. Arbitrarily sparse successful prefixes are insufficient. Counterexample (outside literal BBP): build a computable digit tape in alternating stages. For stage k concatenate every b-ary word of length k^2, in lexicographic order, repeating enough to dominate all earlier tape by factor k^2. At any internal start position in a word the length-j block distribution is uniform for j<=k; crossing word boundaries costs <=(j-1)/k^2 of starts (plus endpoints), so the good endpoints tend to normality on every fixed cylinder, hence Haar. Then append a zero run large enough to dominate the preceding tape by factor k^2. Along the latter endpoints zero frequency tends one, so tape not normal. Good endpoints can be spaced arbitrarily far apart. This is a rigorous countermodel to inference from an unbounded succession of successful finite observations without coverage/quantifier control. It does not assert the authentic source can be changed to this tape.

A finite-time discovery of a mathematical proof is possible if a sound uniform analytic estimate (or finite induction with verified invariants) supplies the cofinal family of bounds. No finite collection of empirical windows alone entails an infinite limit for an arbitrary sequence: any finite digit prefix admits both a normal continuation (e.g. add a constructed normal tape) and an eventually-zero continuation. For the fixed original source, the missing task is a proof about its selected orbit, not arbitrary continuations. Dovetailing any countable fleet of finite proof searches can find a finite proof if one exists in the searched effective proof system (enumerate bounded proof strings and check); no theorem guarantees such a proof or halting from additional finite observations. Cofinal finite reconstructions and a finite certificate of their uniform success are different quantifiers. No omega-rule or physical infinity computation smuggled into the argument.

## CO-07. All-mode raw thermal bound, with no artificial reservoir (paper proof)

Use actual inherited CX-03/04/06 loop order k>=1, TFD weight q0 in (0,1), x=sqrt(q0), a=15^k. For completed Weyl W_B, raw loop C_B^(k)(d)=B^-1 sum_(n in S_B)e(d Delta^k R_n), the inherited positive-tail error is
    |C_B^(k)(d)-W_B(a d)|<=2pi d eps_(B,k),
    eps_(B,k)=(15/8)(k+1)! B^(-k-2).
It holds for every integer d>=1, linear in d; k fixed. The raw negativity N_B=sum_(d>=1)x^d |C_B^(k)(d)|. Retain both signs in J_B, so
    sum_(d>=1) |W_B(ad)|^2/(pi^2 a^2 d^2) <= J_B.
Cauchy-Schwarz and sum d^2 q0^d=q0(1+q0)/(1-q0)^3 give the all-mode estimate
    N_B <= pi a sqrt(q0(1+q0)/(1-q0)^3) sqrt(J_B)
             +2pi eps_(B,k) x/(1-x)^2.                  (CO-THERMAL)
By CO-FLEET/RELAY replace sqrt(J_B) by sum lambda sqrt(U_I) or sqrt(sum lambda U_I). This is a direct fully summable certificate on the original observable with no extra bath, clock randomization, or finite thermal-frequency cutoff. It uses a fixed q0 and k; constants can grow if they vary. Conversely negativity decay implies normality by CX-04's finite harmonic lift, hence fleet energy decay under CO-RESOLVE. Nothing here establishes actual asymptotic decay. Persistent signed bias or nonvanishing negativity requires a weighted obstruction in the actual relayed windows under the stated schedule.

## CO-08. Selected-source crucible and next target

The same-forcing dyadic boundary lock of NO-01 is a hostile control. For each B at N=2B+1 retain actual complete odd 3/5 charge c_Q in Q, w=[z+c_Q Q^(-1)]_(b^B), choose k_B=[c_Q Q^(-1)-w]_(b^B), s_B=k_B/b^N. Then R'_n=R_n+b^n s_B, same odd-prime fractional-charge histories, different initial boundary, and the completed shell phases are L1-close to zero by O(1/B) from NO-01's exact CRT relation and tail. Their global Green tends 1/6 by kernel Lipschitz continuity, hence ANY fleet partition has average Green tending 1/6 by CO-FLEET and J<=1/6. Every finite diamond for this comparison history can still be relayed exactly. It falsifies an inference from completeness of relay geometry or odd charge chronology to statistical cancellation. For each fixed B the orbit later rejoins; this is not an asymptotically nonnormal fixed rational seed. Preserve the literal root in every actual certificate. The binary-boundary depth requirements from #809 and #808 still apply if terminal state is not authenticated. Complete knowledge of one exact source state with a fixed calibrated forcing determines other finite states, but identification is not an all-shell Green estimate.

Exact probes in convoy_probe.js evaluate all local energies from rational leaders, compare to later common leader using paid analytic bound, and check Jensen on common-leader points. Actual vs lock is sharply discriminated. In finite fixtures, increasing local block length substantially lowers the actual average, not the lock. Neither finite evidence nor the equivalence proves decay. No claim that stored chronological data are independent across observers. Multiple observers with identical full-source records through different clocks cannot add distinctions beyond their combined longest record; heterogeneous instruments may add genuinely new distinctions if their joint algebra is specified and tested.

Claim ledger: CO-01/02 DISCLOSED finite geometry/source reconstruction under explicit model, with causal timing, precision, record and bandwidth assumptions. CO-03/04/05/06 DISCLOSED paper deductions (classical elementary ingredients; no world-literature priority), exact finite checks corroborate selected instances. CO-07 DISCLOSED conditional on the inherited source-tail/thermal state construction; it is an upper bound, not a physical field derivation. Refuted universal inference from indefinite reconstruction, one good observer, generic fixed-size windows, sparse good prefixes, or odd-prime history to normality. Actual all-shell signed bound OPEN. Strong next discriminator: choose a slowly growing lag/window (even log log B) and attack CO-LAG's selected short-lag signed return using NO-05/06 and AS-02 T-odd charged transport. Equivalently derive a small average local Green certificate through cofinal prefixes/shells; an induction transferring bounded errors from a leader's certificate to the next scale would close the remaining quantifier, if proved. The fleet transforms the original problem into distributed, exact, local statistical obligations, not an appeal to infinitely many guesses or a new proof of RH/normality. No main merge or source change.

