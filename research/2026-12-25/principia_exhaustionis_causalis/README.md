# PRINCIPIA EXHAUSTIONIS CAUSALIS
## Birth-relative hidden-rail dissipation, uniform fibre pressure, and selected predictive resistance

Research child of QUIETIS #1069 at e389bb061795dbb0c1d7f7e6977a1fe26fae84fb. Sister seams are pinned in SOURCE_BLOBS.txt; they are cited, not silently merged. This is a mathematical information/heat construction, not a physical thermodynamic law.

**Result.** The authentic Talisman admits a finite, null-preserving comparison fibre at each ordinary shared prime birth. The native Gamma heat packet on that fibre has exact diagonal moments and exponentially small coherent exceptional sets, uniformly in *every inherited source phase*. This holds even for an adversarially coherent history. On the actual deterministic rail, hidden dissipation exhaustion is equivalent to an explicit selected-fibre pressure vanishing at its natural mesh scale. We prove a comparison-law supermartingale and the exact capital/energy identity; we do not prove its selected capital is subcritical. All carry, all ages, and the absolute mode remain accounted for.

### EX-01 — Source reconstruction and chronological identification

Put b=16, e(x)=exp(2 pi i x), n>=1, h a fixed nonzero integer not divisible by b. LC-01–04 (as recovered in QC-01) give the two rational forces

    P_n = 4/(8n-7) - 1/[2(2n-1)] - 1/(8n-3) - 1/[2(4n-1)]
    Q_n = 2/(4n-3) + 2/(8n-5) + 1/[2(2n-1)] - 1/[2(8n-1)].

Their odd local envelopes E_P,E_Q have intersection conductor g_n=lcm(3,2n-1); actual reduced denominator gcd is g_n or g_n/3 (n=8 mod 9). Write g=g_n, a=E_P/g, c=E_Q/g, L=lcm(E_P,E_Q), z=L(P_n-Q_n). Coprime a,c give the recovered gamma_n=(z c^{-1} mod a)/E_P (zero if a=1). Thus gamma_n=P_n except at n=1, where gamma_1=P_1-3; 0<=gamma_n<1/g_n. This is exact null recovery under the literal scale, not a phase measurement.

H_n=lcm(g_1,...,g_n); U_n=b U_(n-1)+gamma_n, U_0=0. The raw NC journal instead uses P and H^NC_1=1; for n>=2 the conductors coincide, and the two U histories differ by the integer 3b^(n-1). Use the raw NC convention in subsequent phase calculations. The complete cofactor lift is H_n U_n=m_n+theta_n, m_n integer, theta_n in [0,1), k_n=m_n mod H_n. The analytic completion is G_n=b^(n-1) pi=U_n+T_n in the raw convention, |T_n|<=SRC.tail_budget(n)=O(n^-2) for n>=1 (NC/FO). No analytic endpoint is input to a birth sampler.

Use only an **ordinary first shared prime birth** t=(p+1)/2, p>3 prime. Then H_t=p H_(t-1), p coprime to H_(t-1). Higher powers and all other injections retain their literal labels and forces; they are not new choices. IC-01 (#1073) re-expresses the exact anchor:
    
    y=b theta_(t-1)+H_(t-1) gamma_t = m+v, m=floor(y), v in [0,1)
    d_t=floor(p v), theta_t=p v-d_t
    c_t=p m+d_t
    k_t=[b p k_(t-1)+c_t] mod H_t.

In particular d_t=k_t mod p, determined by old phase/force, not a random innovation. The raw and null histories yield the same birth digit, integer carry and anchor at every such t. Compare adding u/p to *both* P_t,Q_t for u=0,...,p-1, shifting all subsequent U by b^(n-t)u/p while leaving all other marks unchanged. Both local envelope supports (and original reduced denominators) admit these shifts, and the signed null is identical. The cofactor theta_n is unchanged since p divides H_n; the unrounded integer winding changes by H_n b^(n-t)u/p, the k residue by its reduction, so no lost carry. The e-labelled birth digit obeys

    e_t(u)=[d_t+H_(t-1)u] mod p,
    u=[(e_t-d_t) H_(t-1)^(-1)] mod p.

This is IC-03/08 transported in the actual cofactor cocycle. Only u=0 obeys the literal tiny-force interval 0<=gamma_t+u/p<1/g_t; the other p-1 are envelope comparison objects, **not admissible literal source histories**. No independent digit source is licensed. When composing comparisons, earlier shifts have denominator dividing H_(t-1), preserve its theta, and cannot change the new digit before its own shift. This supplies a consistent sequential comparison law without modifying the actual source.

### EX-02 — A Gamma compartment with all mass and exact selected hidden gate

Use QC-04/VI-06's K_M(j) for q=1/b, the uniform mixture of integer negative-binomial shape orders 1 through s=floor(M(1-q)/(2q)), M>=2. K_M is nonincreasing (QC-04), strictly positive, sums to 1, has mean age O(M). Write w_j=K_M(j) for j<M, tau=1-sum(w_j), a=K_M(0), D=sum(w_j^2). Then tau=O(1/M), D<=a=Theta(1/M) (sum geometric series at age zero), and all w_j are unnormalized. The shape/within-shape hidden variance from QC-03/04 is retained. No omitted mass becomes zero-probability carrier data.

For each integer shell [X,2X), partition starts by latest ordinary birth t<=n, ending at next birth or 2X. Let ell_t count all starts in each intersecting compartment, including a partial initial block, and D_X=max ell_t. Let good starts satisfy n+M-1<min(next birth,2X). On all other starts charge the missing fraction rho_X, and do not evaluate a crossing word. The number of compartments is O(X/log X) by the ordinary-prime upper count; existence of comparable primes before X and D_X=o(X) follow from the usual prime number theorem (already used in LC/ER mesh); only the former and upper count are needed for energy comparison. For fixed M(X)=max(2,floor((log_b X)^(2/3))), rho_X<= (M-1) #compartments/X=o(1), and p=Theta(X), b^M=X^o(1).

Define the chronological truncated raw packet and compartment mean

    Z_(n,t)(u) = sum_(0<=j<M) w_j e(h U_(n+j)) e(h b^(n+j-t) u/p)
    F_t(u) = (1/ell_t) sum_(n good in t) |Z_(n,t)(u)|^2
    E_X = sum_t (ell_t/X) F_t(0).

These are forward chronological ages, not independent rail samples. For a sequential comparison history replace U by its inherited counterfactual before the current edit. All results below are uniform in those phases. Define R_X=||F_M f||_2^2 on QC's declared cyclic shell, f_n=e(hG_n), F_M=sum_(j>=0) K_M(j) S^j. Then

    |R_X-E_X| <= rho_X + 2 tau + 14 |h| max_(X<=n<2X) |T_n|.       (EX-2)

Proof: good starts have true chronology for j<M, so no wrap. Omitted tail changes a vector of modulus<=1 by at most tau and squared norm by <=2tau. Raw-to-completed change <=7|h|max|T|, squared norm error <=14|h|max|T|. Bad starts' true squared norm is <=1; their missing energy is billed, not assumed canceled. Exact cyclic heat/hidden split R_X+(1-R_X)=1 holds by QC-03/04 with all winding/age/shape tags. For all integer X and fixed primitive h, QC-06 and (EX-2) prove E_X->0 for every such h iff base-16 normality; equivalently all true hidden variance exhausts to 1. The calibrated VI absolute readout differs from the unit-phase fleet in norm by its inherited O_h((log X)^(-1/3)) calibration (QC-05/06); its modulus is bounded by sqrt(E_X+EX-2 error) plus that calibration. No gain clipping, speed-zero, projection of the absolute mode, or comparison average is used here.

### EX-03 — Exact finite fibre moments, and infinite retained age collisions

All comparison statements use uniform u in Z/pZ, conditional on fixed inherited marks. Let z_j=e(h U_(n+j)), |z_j|=1, c=h b^(n-t) invertible mod p for fixed h and sufficiently large X. Orthogonality gives the **exact** infinite-age comparison second moment of a single transported edit (continuing all literal future injections, no further edits):

    E_u |sum_(j>=0) K_M(j) z_j e(c b^j u/p)|²
      = sum_(r mod ord_p(b)) |sum_(j>=0, j=r mod ord_p(b)) K_M(j) z_j|².

No alias or infinite tail dropped; the identity follows by absolute summability. If T=ord_p(b), then b^T>=p+1, hence T>=log_b(p+1). Monotonicity gives each residue mass <=a+1/T: its first term <=a, and each later K(r+lT) <=1/T times the preceding disjoint T-age sum. Summing residue masses gives second moment <=a+1/T. This is *comparison* hidden-variance exhaustion, not selected exhaustion, and is uniform in phase, including signed correlations. Higher-power births or repeated comparison edits do not enter this identity.

For the truncated packet p>b^(M-1) and c invertible give E_u |Z|²=D. More generally for integer 1<=r<b and p>r b^(M-1),

    E_u |Z|^(2r) = sum_(alpha_0+...+alpha_(M-1)=r)
                    (r! / product alpha_j!)² product w_j^(2 alpha_j)
                 <= r! D^r.                                  (EX-3)

Proof: equality mod p of two sums of r powers is literal equality because their integer difference has magnitude <p. Each multiplicity <=r<b, so base-b representation forces identical multiplicities. Products of phases cancel. Compare multinomial coefficients to r! and expand D^r. For r=2 fourth moment=2D²-sum w_j^4, variance of |Z|²=D²-sum w_j^4. For small p or r>=b the collision ledger must be retained, not reused as a diagonal theorem. Example p=17, b²=1 mod p: j=0 and j=2 merge exactly; a constant mark increases the comparison energy by 2w_0w_2. The probe verifies this hostile alias. This finite moment law is much stronger than simply averaging out the diagonal, but contains no statement about which u is selected.

### EX-04 — Uniform exponential anti-lock (all phases, no independence)

For p>sum_(j<M)b^j and c invertible, the signed powers are dissociated modulo p: for epsilon_j in {-1,0,1}, not all zero, the largest nonzero power dominates the sum of all smaller ones, and the absolute sum is <p. Consequently for any real t and any phases z_j, writing Y_j=Re(w_j z_j e(c b^j u/p)),

    E_u product_j (1+t Y_j)=1.

Expansion into characters proves this exactly; no probabilistic independence assumption. For |t|a<=1/2, log(1+x)>=x-x² implies exp(t sum Y_j)<=exp(t² D) product(1+tY_j). Thus E exp(t Re Z)<=exp(t² a). Apply to both signs and imaginary component. For 0<v<=1 choose t=sqrt(v/2)/(2a); the sign tail at absolute coordinate >=sqrt(v/2) is <=exp(-v/(8a)). A union of four events proves

    Pr_u(|Z|²>=v)<=4 exp(-v/(8a)).                              (EX-4a)

With eta=1/(16a), the layer-cake formula (|Z|²<=1) gives E exp(eta |Z|²)<=1+4eta/(1/(8a)-eta)=5. Missing starts contribute exactly zero in the comparison observable, with their mass separately charged in EX-2. Jensen over the ell_t starts (including those zeros) gives uniform conditional pressure

    E_u exp(eta F_t(u))<=5,
    Pr_u(F_t(u)>=v)<=5 exp(-eta v).                             (EX-4b)

For fixed positive v, exceptional digit fraction decays exponentially in M. This is a deterministic cardinality theorem on a declared fibre, even for cofinal phase-lock histories. There is no asymptotic independence between successive source births, no estimate of the actual digit's membership. Empty compartments have F_t=0, and the comparison pressure remains valid. The actual 0 digit in offset coordinates is distinguished, not randomly indexed. The full true infinite-age packet is within tau in amplitude of the truncated packet on every good start, with the exact collision formula of EX-03 available outside it.

### EX-05 — The selected obstruction is an exact signed, coarse-information budget

Define Delta_t=F_t(0)-(number good/ell_t) D. Then (for separated bank)

    E_X=(1-rho_X) D + sum_t (ell_t/X) Delta_t,
    Delta_t = (2/ell_t) Re sum_(n good) sum_(0<=i<j<M)
               w_i w_j e(h(U_(n+j)-U_(n+i))).                  (EX-5)

For the coordinate e with zero-digit reference, write u_0=[-d_t H_(t-1)^(-1)] mod p, U^0_n=U_n+b^(n-t)u_0/p. Replacing U by U^0 multiplies each reference lag by e(-h(b^(n+j-t)-b^(n+i-t))u_0/p) on return to the selected rail. Hence Delta_t is exactly the correlation of the literal anchor-determined digit with the downstream response. The actual residual is signed; it is NOT a sum of positive event counts. All higher-power and nonbirth marks enter the exact U factors. An upper bound o(1) for this signed weighted sum (lower bound >=-(1-rho)D) suffices and is necessary.

A diagnostic entropy formulation: comparison distribution Q chooses t with weight ell_t/X then uniform u; selected P uses same t and u=0. For any Q-absolutely-continuous P, Jensen applied to exp(eta F) dQ/dP gives eta E_P F <= D_KL(P||Q)+log 5. The literal selector has relative entropy sum_t ell_t/X log p=Theta(log X), much larger than eta=Theta(M), so full information does **not** solve the gate. For a predeclared coarse report R(t,u) admitting a function approximating F_t(u) uniformly within eps on the full support, the same inequality applied to that function yields

    eta E_P F <= D_KL(P_R||Q_R)+log 5+2 eta eps.

If eps->0, selected non-exhaustion E_X>=v>0 along cofinal shells forces at least Omega(M) coarse discrimination cost. A sublinear-in-M bound for *heat-resolving* reports would suffice. A report that omits the residual is not such a probe. This conditional principle uses CS-05's comparison information distinction without promoting its entropy gain into literal-source randomness.

### EX-06 — Chronological predictive capital, exact scale, and falsification

Define uniform birth comparisons sequentially, conditionally on all previous chosen offsets and marks. Every current u is uniform **by declaration of the comparison measure**. Known fixed source injections drive all marks within the block; no readback past its right boundary is needed. F_t(u_t) is settled at the end of its block, since good words lie wholly within it. Let alpha_t=ell_t/D_X<=1 and

    C_X(k)= product_(first k compartments t)
             exp(eta alpha_t F_t(u_t)) / 5^alpha_t.

Conditional (EX-4b) and concavity x^alpha give E[exp(eta alpha F)|past]<=5^alpha: the cumulative positive process is a supermartingale with initial capital 1 on this comparison law. Mesh and kernel are chosen before the comparison; validity is uniform in inherited phases. No lookahead from the next injection used to settle a previous block. For the actual literal path all offsets are zero, and the exact deterministic identity is

    log C_X(selected) = (X/D_X) (eta E_X-log 5).                (EX-6)

As eta=Theta(M), selected hidden exhaustion is equivalent to

    (D_X/(M X)) log^+ C_X(selected) -> 0

for each fixed primitive h on all integer shells. Proof by dividing EX-6 by M X/D_X; E_X>=0, log5/M->0, eta/M bounded above and below by positive constants. If the absolute Weyl amplitude is bounded below by epsilon along a cofinal shell sequence, R_X>=epsilon² by mean conservation; EX-2 implies E_X>=epsilon²-o(1), and C grows at least exp(c_epsilon M X/D_X) there. No appeal to average martingale convergence for the distinguished path is permissible: it need not be random under the comparison law. This is a settlement instrument with a declared model, not an executable betting strategy under a physical digit-observation law, and no general actual-source predictive no-profit theorem has been proved.

### EX-07 — Sister seams, obstruction classification, and next proof

* EXHAUSTIONIS RESONANTIAE (#1053, ER-01/02/09/10/11): difference-frame leakage and strong high-primary marginals need not kill the absolute root; microscopic anchors include the cancelling protected phase. EX-3/4 impose a *same-birth common shift* and count its exact charge aliases rather than assuming independent ages. EX-5 isolates the unaveraged joint selector.
* COHAERENTIAE PRIMARIAE (#1056, CP-13–15): sparse genuine event counts and fixed-lag normalized complementary innovation cancellation inform the compartment decomposition. They are not equal to the signed uncentered growing Gamma residual with actual selected digit.
* CALORIS SUCCESSORIS (#1071, CS-05/05b): comparison Shannon heat and conditional ensembles; EX-5 gives heat-resolution-specific information price, not an assertion of uniform actual digits.
* RAMIFICATIONIS EISENSTEINIANAE (#1072, RE-04): coordinate conjugacy transports charge; EX-01 and EX-5 explicitly retain the inverse digit chart and original selected charge. Renaming coordinates does not eliminate selection.
* INNOVATIONIS CAUSALIS (#1073, IC-01/03/06/08): the exact anchor digit is the very selector in EX-5; the signed future response is settled on the same legal clock. EX-4 adds a phase-uniform exponential small-set bound to that finite bank, EX-6 adds a pressure test that is uniform in past comparison histories.
* CIRCULATIONIS RELATIVAE (#1074, CR-03–05): geometric tail budget and finite rational-bank escape are compatible with EX-2. Infinitely many escapes from a fixed finite bank do not bound occupancy of moving exponentially sparse exceptional sets; the irrational sparse shadow is the relevant negative control.

**Verdict:** the comparison fibre heat geometry is disclosed; actual hidden-rail dissipation exhaustion is conjectural. The pathway gap has narrowed to a selector/response correlation on expanding ordinary-birth compartments: prove the selected signed sum in EX-5 tends to zero, or achieve the equivalent pressure bound EX-6. A plausible discriminating probe is an anchor-conditioned (not merely marginal or finite fixed-character) uniform sparsity bound for occupancy of the sets {e : F_t(e)>=v}, for every fixed v>0, with ell_t weighting and declared comparison-vs-literal scope. This would imply E_X<=v+weighted occupancy and then exhaustion by v->0. A proof must exploit literal null/anchor forces, complementary CRT history or other source-specific restrictions. A constant-lock phase bank passes every comparison concentration theorem yet selects its maximally coherent digit at every birth. It refutes inference by comparison or vanishing frame velocity alone. It is a hostile abstract bank, not a second literal P/Q source. The inherited NC shadow is separately excluded by the actual local force lattice; neither control proves the missing selected bound. No proof of pi normality, other normalities, thermodynamics, or canonical theorem promotion.
