# PRINCIPIA SORTITIONIS — exact vacuum lottery, BBP boundary phases, and rational shadow rails

Date: 2026-12-11. Author cue: use the SUCC × FUCC ~ CUCC fellowship as a programmable arithmetic gate array, summon pi from random vacuum energy, then link that process causally to the actual BBP forms. "Vacuum" in this packet means a mathematical fair-bit probability space, not the physical vacuum or a derived energy source. The arithmetic circuit is specified, not assumed to arise spontaneously.

## Pinned context and source map

Base Main XXVIII: 129234acb83f00ba3f25647b67b89bcedcc143a2. Additive stand-alone research branch; no archive, production, canonical ledger or prior packet changed. AGENTS.md and docs/METHOD.md read. Read-only donors (not full independent audits):
- #887 CONIUNCTIONIS 80c48200, #888 SOCIETATIS 03794e20 (source-marked CUCC, SPECULI computational analogy), #890 FIDELITATIS 83b0656b (README and BBP.md, FD-08–10): authentic odd-grid inverse, source repair, selected Weyl audit.
- #885 DIFFUSIONIS 7d4d9e4 (THEOREMS.md, DFU-01–02), #886 CONNECTIVITATIS e7ad3c34 (PR description): actual selected-source spectral escape, matching, locality. #889 ANULI 6f23b7a8 (README): Ring alias, matched vs mirror.
- #882 SUBTRACTIONIS 52a2dd02, #877 VINCULORUM 6020440a, #878 PARALLAXEOS e09fc2fb, #884 OILY-MACARONI fb75242d (PR descriptions): static carrier, source anchors, selected obstructions. #827 VACUI afb623c1, #852 CIRCUITUS VACUI 093f4c8a, #857 RECIPROCITATIS 12f88c1d (PR descriptions): selected sampling, lift, masking. This packet is named SORTITIONIS to avoid reusing VACUI.
- Concurrent #891 PORTARUM e2bc2872 and #892 INSTRUCTIONIS 3df283b2 (PR descriptions): operator vs state truths, unbounded guarded instruction algebra, Abel Green criterion. No native universality claim added here. Finite-state limitation below is independent.
- Main observational_succ/pi_source_genesis.py: exact source and tail, independent Machin bounds. Use repository indexing alpha=pi/16, n clocks completed, z_n={16^n alpha}.
- Author's supplied Gemini response and accessible recent research chat summaries (FPGA, selected vs reference, fellowship); active unpublished reasoning not accessible in full. Classical BBP identity: Bailey, Borwein, Plouffe, *On the rapid computation of various polylogarithmic constants*, Math. Comp. 66 (1997), 903–913, https://doi.org/10.1090/S0025-5718-97-00856-9 ; NASA preprint https://ntrs.nasa.gov/citations/19970009337. Bailey–Crandall selected dynamics context https://newscenter.lbl.gov/2001/07/23/are-the-digits-of-pi-random-lab-researcher-may-hold-the-key/. Classical identity imported; no academic priority claim for the elementary probability/martingale ingredients.

## V-01. Exact positive BBP vacuum circuit (PROVED LOCAL)

Use zero-based k>=0, r_k=4/(8k+1)-2/(8k+4)-1/(8k+5)-1/(8k+6), f(u)=4-2u^3-u^4-u^5, D(u)=1-u^8/16. Factor f=(1-u)(4+4u+4u^2+2u^3+u^4), hence with c=(4,4,4,2,1), sum c=15,

    r_k = integral_0^1 u^(8k) f(u) du
        = sum_(j=0..4) c_j q_(k,j),
    q_(k,j)=1/[(8k+j+1)(8k+j+2)].
    pi= integral_0^1 f(u)/D(u) du = sum_k 16^(-k) r_k.

On iid fair bits, read four at a time until a nonzero hex symbol occurs. Its preceding zero count is K=k; assign the 15 nonzero symbols to five marked channels with multiplicities c. In each branch, read fresh bits as U uniform in [0,1] and accept iff U<q_(k,j). Exact comparison: stop when the current dyadic interval lies entirely on one side of the rational threshold, using integer operations; endpoint ambiguity has probability zero. The nonzero symbol is itself the channel selection, no additional random draw. Each specific marked branch has probability 16^(-k-1). Let A denote acceptance, alpha=P(A). Then

    P(A,K=k,J=j)=16^(-k-1)c_j q_(k,j)
    alpha=pi/16.

Thus the signed source is preserved *at each clock*, not just at the integrated constant. Equivalent rank interpretation: q_(k,j)=integral u^m(1-u) du where m=8k+j, the event that m independent uniform coordinates lie below a pivot and one lies above. The comparator is an efficient implementation of its probability, not a sample-path identification with those rank events. The clock uses 4*16/15 expected bits; comparison uses at most sum_(t>=0)2^(-t)=2 bits because at most one dyadic cylinder is unresolved at depth t. Expected input <=94/15 bits per exact Bernoulli sample, not per digit of pi. No precomputed pi digits, pi-valued threshold, or noise carrying the digits assumed. Constant-pi source information is in the specified rational circuit, not in the iid carrier.

## V-02. Exact unresolved-cylinder phase identity (PROVED LOCAL)

Let F_n be sigma field of the first n hex symbols, p_w=P(A|w) for each length-n prefix w. Define the surviving boundary R_n={w:0<p_w<1}; ignore null endpoints. All decided cylinders contribute integer 0 or 1 to 16^n alpha, so

    z_n={16^n alpha}={sum_(w in R_n) p_w}.

This identity holds for every measurable event; for this BBP circuit the frontier is explicit and small. One prefix 0^n has p_w=t_n=sum_(ell>=0)16^(-ell-1)r_(n+ell). For k<n and each of the 15 marked branches there are 16^(n-k-1) equiprobable suffix cylinders. If Q=16^(n-k-1) q_(k,j), then a suffix integer s has conditional p=max(0,min(1,Q-s)). Exactly floor(Q) are accepted, at most one is partial, and its p is {Q}. Thus

    |R_n| <= 15n+1;
    z_n = { sum_(k=0..n-1) sum_j c_j {16^(n-k-1) q_(k,j)} + t_n };
    t_n <= 1/[(8n+1)(8n+2)].

Indeed r_k<=15/[(8k+1)(8k+2)], and the remaining geometric weights sum to 1/15. This is the literal BBP phase U_n+t_n (repository U_n uses one-based forcing). The source pin is the entire original r_k, not individual positive-lane denominators: the latter can be even, whereas the total reduced r_k denominator is odd (FD-08). The boundary residue formula uses pow(16,n-k-1,denom) without asserting each lane is invertible.

The comparison may be scheduled at bit resolution; at hex boundaries the probability that it is not yet decided is at most (15n+1)/16^n. Let H=L²(Omega,P), vacuum ket |0>=1, event projection P_A=multiplication by 1_A, and E_n=conditional expectation, an orthogonal projection. Then

    <0|P_A|0> = ||P_A|0>||² = alpha,
    ||(I-E_n)P_A|0>||²
       = 16^(-n) sum_(w in R_n) p_w(1-p_w)
       <= (15n+1)/(4*16^n).

Orthogonal split of the event norm gives exact conservation under refinement and a decreasing residual; the difference of squared residuals is the squared martingale increment. This is a mathematical quadratic budget, not physical Hamiltonian energy. Crucial scale mismatch: the unweighted phase is a coherent sum over boundary conditional probabilities, not their probability-weighted L² residual. Exponentially vanishing unresolved mass does NOT force Weyl cancellation. The boundary contains at most O(n) active cylinders, exponentially small vacuum measure, but phase may still be order one.

## V-03. Source-aware normality gate (PROVED LOCAL conditional)

With e(t)=exp(2 pi i t) and B positive integer, h nonzero integer, define

    S_n = sum_(k<n) sum_j c_j {16^(n-k-1) q_(k,j)};
    C_B(h)=B^(-1) sum_(B<=n<2B) e(h S_n).

Then the actual selected shell Weyl amplitude for z_n differs from C_B(h) by at most 2 pi |h|/[(8B+1)(8B+2)]. Weyl criterion and dyadic shell decomposition yield base-16 normality iff C_B(h)->0 for every fixed nonzero integer h, with the same actual deterministic boundary clock, not independent rerandomization of the source at each n. It suffices to prove primitive h (16 does not divide h) since radix shift changes a finite shell average by at most 2s/B for h=16^s r on the completed orbit. This is an explicit residue/circuit reformulation of the existing BBP cancellation target, NOT a new asymptotic cancellation estimate.

A useful next target: sample actual n in [B,2B); choose a source-defined distinguished boundary rail R(n) and complement L(n)=S_n-R(n). For a finite partition G of the complement phase and other authenticated marks, conditional bias ||E[e(hR)|G]||_1 plus the phase-bin error bounds the full Weyl amplitude. Specify partition from source before evaluating, preserve h, sign, raw phase, actual n; need uniform bound under the actual complement, not independent random n per lane. The strong candidate is a source-conditioned signed residue estimate or Hall expansion on the active prefix boundary; neither follows from positivity or complete cycle averages.

## V-04. Finite-state limitation (CLASSICAL, scoped consequence)

A finite-state homogeneous fair-bit machine with rational transitions and accepting/rejecting absorbing states, terminating almost surely from its initial state, has rational acceptance probability: on reachable nonabsorbing states solve (I-Q)x=r. All such states are transient, Q^m tends to zero, so I-Q is invertible over the rationals. Consequently no such fixed finite-state machine realizes alpha=pi/16 exactly (pi irrational). V-01 has finite expected input but unbounded counters, integer denominators and comparison depth. No claim about native SUCC Turing completeness follows; SPECULI/INSTRUCTIONIS give different declared instruction models. A fixed physical FPGA without external unbounded memory is finite-state. Also, a constant viewed as a deterministic random variable has trivial zero mutual information with any noise; no intrinsic information-theoretic independence theorem is thereby obtained. A computable digit tape is not Martin-Löf random (its computable prefixes form a null test), but may be normal. The two concepts are distinct.

## V-05. Strong rational shadow theorem — exponentially close forcing, exactly nonnormal completion (PROVED LOCAL)

This is the hostile discriminator, stronger than a same-tail-leading-order control. Fix any finite prefix length L>=1, rational 0<a<1, and rational 0<delta<1/2. There exists a **computable rational-moment source** with multiplier F on [0,1] satisfying:

1. F=1 on (a,1], ||F-1||_infinity<=delta (a point value at a is immaterial), F>0.
2. Every moment m'_e=integral_0^1 u^e F(u)du is exactly rational and computable by a finite rational algorithm; m'_e=1/(e+1) for e<8L.
3. Every original signed lane and every positive channel is preserved for k<L. For all e>=0,
       |m'_e-1/(e+1)| <= delta a^(e+1)/(e+1).
   Thus the perturbation of r'_k=integral u^(8k) f F is <=4 delta a^(8k+1)/(8k+1); the source is indistinguishable to every fixed polynomial endpoint-asymptotic order. For fixed a it is exponentially close; choose a as small as desired.
4. The new total beta=integral fF/D =sum_k 16^(-k)r'_k is a rational in (3,4), as close to pi as prescribed, hence its radix orbit is not normal.
5. r'_k remains a positive Hausdorff moment sequence, so all Hankel positivity and complete-monotonicity inequalities survive. The same fair-bit clock and 15 marks, using q'_(k,j)=integral u^(8k+j)(1-u)F, give exact P(A')=beta/16. These thresholds are rational in [0,1]. V-02's linear boundary size and energy bound survive literally.

Proof (constructive, no appeal to random choice): on [0,a] use rational polynomial inner product integral p q. For i>=0 set d_i=8L+i and let W_i=span{D(u)u^e:0<=e<d_i}. All basis integrals rational. Let P_i be f minus its orthogonal projection onto W_i, divided by its pairing with f. This denominator equals the squared residual norm before normalization, is positive because f is a nonzero polynomial of degree 5 and D has degree 8. The rational Gram matrix is invertible by linear independence. Thus P_i has rational coefficients and

    integral_0^a D P_i u^e=0 (e<d_i),
    integral_0^a f P_i=1.

Let C_i>=1 be an explicit rational upper bound for sup_[0,a]|D P_i| (sum of absolute polynomial coefficients times a^degree suffices). Put b_i=delta*2^(-i-1). Choose a rational beta in (3,4), with |beta-pi|<b_0/(4 C_0) and any prescribed additional closeness; this can be done with certified rational BBP or Machin intervals. Write t=beta-pi. Choose rational s_i approximating t with error

    |s_i-t| < min(b_i/(4 C_i), b_(i+1)/(4 C_(i+1)), 2^(-i-1)).

Set s_(-1)=0, a_i=s_i-s_(i-1). Then |a_i| C_i <= b_i (in fact <= b_i/2). Define

    F(u)=1+1_[0,a](u) D(u) sum_(i>=0) a_i P_i(u).

Uniform absolute convergence of the product follows from sum b_i=delta; boundedness and positivity follow. (D is bounded below by 15/16, so the series before multiplication also converges uniformly.) For each moment e, corrections for d_i>e vanish *exactly*. Hence each moment is a finite rational sum, computable by the displayed Gram solve and rational interval choices. In particular every e<8L is unchanged. The exponential bound follows by integrating u^e over [0,a]. For total beta, uniform convergence permits termwise integration, and each direction contributes a_i times integral fP_i=a_i. The telescoping sum equals t, yielding beta exactly. Positive thresholds q' are bounded by (1+delta)q<=3/4; the positive moment statement follows by representing r'_k as moments of the positive measure fF du under u->u^8, or as <v|M_(u^8)^k|v> with v=sqrt(fF). This is a positive spectral rail with the same endpoint support and exactly matched early signed and positive lanes. End proof.

Effective detail: a fixed deterministic algorithm can select midpoint rational intervals from BBP positive-tail bounds; beta and every moment are computable without an oracle for pi's digits. The shadow compiler deliberately uses pi's known computable value/interval identity to target beta, so this is an adversarial alternative source, not a claim that the *original* BBP form is rational or that an independent physical process generates the shadow. It matches arbitrarily long but finite prefixes, not all exact forcing. It is generally not a fixed finite rational function of k; do not claim indistinguishability under a full check of the literal four-fraction formula.

Extra exact consequence: even with arbitrarily small forcing perturbation and identical zero seed, the completed phases of pi/16 and beta/16 cannot approach one another. Let d=(pi-beta)/16 irrational. If eventually ||16^n d||<epsilon<1/17, the nearest signed representatives y_n satisfy 16 y_n-y_(n+1) integer of magnitude <1, hence zero. Boundedness under repeated multiplication forces y_n=0, impossible. Thus limsup_n ||16^n d||>=1/17. Arbitrarily small local perturbations can lead to macroscopic phase disagreement; no claim of positive-density disagreement follows. For a rational control, the radix orbit is eventually periodic and cannot be Haar.

A simple explicit hostile calibration without prefix match: F=(16/15)D, F(1)=1; beta=(16/15)r_0=752/225 rational, positive moment rail with same leading endpoint coefficient. The stronger construction above preserves *all* endpoint asymptotic orders and any finite lane prefix. Its source-map defect is real, despite excellent spectral and energy statistics.

## Claim ledger and next verdict

| ID | Statement | Status |
|---|---|---|
| V-01 | Exact fair-bit Bernoulli pi/16, positive marked BBP clock | PROVED LOCAL |
| V-02 | Exact phase on unresolved frontier; O(n) boundary and exponentially small quadratic defect | PROVED LOCAL |
| V-03 | Boundary Weyl criterion and finite transport bound | PROVED LOCAL conditional; selected decay OPEN |
| V-04 | Fixed finite-state rational absorption cannot realize pi/16 | CLASSICAL consequence |
| V-05 | Rational-moment nonnormal shadow with exact arbitrary finite source prefix and arbitrary exponential forcing closeness | PROVED LOCAL |
| V-R1 | iid input, conservation, positive vacuum moment structure, exponentially vanishing residual imply normality of emitted constant | REFUTED by V-05 |
| V-R2 | Finite prefix + all endpoint polynomial asymptotics certify original source | REFUTED by V-05 |
| V-C1 | Actual authenticated marked BBP frontier has selected primitive signed cancellation | OPEN; equivalent to pi normality |

TLICA: contact with the original forcing is exact (V-01–02); source adequacy needs literal immutable lane identity, not just near-agreement; toolkit-relative distinguishability of the shadow requires an exact later moment/mark or a global source law. Vacuum residual, computational completeness, and coherence are not truth scores. The original source is distinguished symbolically from V-05, but the missing selected signed estimate has no demonstrated probe here. No physical vacuum-energy, quantum gravity, Collatz, RH, ER=EPR, or pi-normality proof. The next useful instrument is a source-native bound on conditional phase bias of a distinguished boundary rail under its complement, with actual clocks and hostile shadow/locked controls; passing only independent Haar samples is an explicit failure.

## Validation

See probe.py (isolated Python standard library, exact Fraction) and validation receipt in this packet. Proofs above carry the infinite quantifiers, not finite computations. No root suite/provenance/observer/ordinal/Lean/hosted CI certification, and no manual CI dispatch. The local checkout attempt failed DNS; connector reads/writes allowed a pinned additive remote branch. Draft review only, no merge.
