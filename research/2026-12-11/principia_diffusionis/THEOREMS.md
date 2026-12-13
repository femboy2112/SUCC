# DFU-01–06 — Horizon diffusion without information deletion

## DFU-01. Actual predecessor Fourier budget (DISCLOSED)

Set b=16, alpha=pi/16, x_n={b^n alpha}; general integer b>=2 and a fixed radix orbit also work. Sample n uniformly from I_B=[B,2B), every integer B. This is clock sampling of ONE deterministic source, not a seed ensemble. Define J_n=floor(b x_n), Y_n=x_(n+1), V_L(n)=floor(b^L Y_n). The exact inverse-branch identity is x_n=(J_n+Y_n)/b. SUCC is deterministic forward; FUCC exposes b candidate inverse branches. The conditional label V_L is the actual future, not a conjugate field with invented independence.

Use C^B with normalized clock ket |chi_r>=B^(-1/2) sum_n e(r J_n/b)|n>, r=1,...,b-1, e(t)=exp(2 pi i t). For nonempty fiber v let |v>=N_v^(-1/2) sum_(V_L(n)=v)|n>, P_L=sum_v |v><v|. This is the exact empirical conditional projection. P_L P_M=P_min(L,M). Put

    E_B(L)=sum_(r=1..b-1)||P_L chi_r||²
          = b sum_v p(v) sum_j p(j|v)² - 1,
    0 <= E_B(L) <= b-1.

Fourier orthogonality on Z/b gives the second expression. E_B(L) equals the conditional Pearson chi-square relative to uniform predecessor times the actual suffix marginal; RC/CVL previously give the conditional branch criterion. The new filtration is future suffix depth, not DC-02's binary clock precision. Set lambda_B(0)=E_B(0)/(b-1), lambda_B(L)=(E_B(L)-E_B(L-1))/(b-1) for L>=1. Orthogonality gives

    E_B(L+1)-E_B(L)
       = sum_r ||(P_(L+1)-P_L) chi_r||².

For irrational alpha all Y_n in a finite shell are distinct: equality implies (b^(n+1)-b^(m+1)) alpha is an integer. Thus for large enough finite L each fiber singleton, P_L=I and sum_L lambda_B(L)=1. Complete future records recover every clock and all its digit spectral values. For rational alpha this probability normalization still holds if full future determines J on the finite sample, but is not automatic; one can include the remaining unrecoverable atom separately. No probability assertion about actual quantum field is made. The quadratic budget is not Shannon entropy or physical conserved energy.

Normality iff for every fixed L, E_B(L)->0, i.e. lambda_B escapes every finite depth. Necessity: actual length-(L+1) word frequencies converge to uniform on all shells, so all conditional probabilities tend to uniform. Sufficiency: for b not dividing h, e(h x_n)=e(hJ_n/b)e(hY_n/b), replace Y_n by V_L/b^L at error <=2 pi |h| b^(-L-1). Conditional Cauchy–Schwarz bounds the resulting mean by sqrt(E_B(L)). First B->infinity then L->infinity gives primitive Weyl decay. For h=b^s r with b not dividing r use W_B(h)=W_B(r)+O(s/B) by radix shift, then all-mode Weyl. All integer shell decay implies prefix decay by dyadic interval decomposition and a bounded omitted initial segment; on covering dyadic shells only, use DC-03's invariant-prefix domination argument (any prefix limit dominated by 2 Haar and invariant, hence Haar). No claim of the decay itself.

The two limits are in the opposite order for complete reconstruction:

    lim_B lim_L E_B(L)=b-1 (every irrational alpha),
    lim_L lim_B E_B(L)=0 if alpha is normal.

The first is independently true for pi. Thus global recoverability and local uniformity do not contradict each other. Merely making a detector less precise is not this escape criterion: the same original selected word law is retained at every level. A pure shift/frame conjugation leaves the entire properly transported ledger unchanged. Normality is decorrelation of predecessor characters from every finite actual future cylinder; not independence of full x_n and x_(n+1), which are deterministically coupled. It also does not assert physical entropy production.

## DFU-02. Finite causal capacity (DISCLOSED)

Let H_B(L)=H(J|V_L), in nats. For ANY deterministic digit tape, sampled at B consecutive clocks, form a comparison CYCLIC tape of those B digits. For cyclic uniform clock sampling the distribution is stationary, so conditional predecessor entropies H_c(L) decrease with L. The reverse chain rule gives

    (L+1) H_c(L) <= H_c(J_0,...,J_L) <= log B.

Only B distinct clock addresses exist. For 0<=L<B, actual future windows and cyclic ones differ at most at the last L clocks, giving a common mass >=1-eps, eps=L/B. For two joint laws sharing common mass 1-eps, conditional entropy of a b-symbol label differs by at most eps log b+h_2(eps). Proof: decompose each law as (1-eps) common + eps remainder; condition on the mixture flag. The conditional entropy is between weighted conditional entropies and that sum plus the flag entropy, by the entropy chain rule. Remainder conditional entropies lie in [0,log b]. Thus

    H_B(L) <= log B/(L+1) + (L/B) log b + h_2(L/B).     (CAP)

The comparison wrap is only a proof device; boundary cost explicitly paid. No arbitrary-word probability assumption. For each v, concavity of log gives sum_j q_j² >= exp(-H(q)); Jensen gives E_B(L)>=b exp(-H_B(L))-1. Consequently

    1-E_B(L)/(b-1) <= b/(b-1) H_B(L).

For irrational source this is the tail mass of the exact depth law. For L_B/log B->infinity and L_B=o(B), E_B(L_B)->b-1 for EVERY tape. Larger L_B follows by monotonicity comparing min(L_B,floor(sqrt B)). At L=floor(C log_b B), C>1 fixed, liminf E_B(L)>=b^(1-1/C)-1. In particular the depth law is tight on the logarithmic scale: lim_(C->infinity) limsup_B lambda_B((C log_b B,infinity))=0. Under normality it simultaneously escapes every fixed depth. Normality alone gives no lower rate on the depth or a universal prescribed growing aperture of vanishing E. This is a real finite-sampling capacity obstruction, not a physical black-hole horizon or proof of normality.

Exact injectivity at a sufficiently high depth follows from irrationality, with a separate quantitative bound from the established irrationality measure of pi. Zeilberger–Zudilin (2020), Moscow Journal of Combinatorics and Number Theory 9, 407–419, https://arxiv.org/abs/1912.06345 and https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/pimeas.html give mu(pi)<=7.103205334137... . Use any mu>7.103205335 (e.g. 7.2), so for sufficiently large q, |alpha-p/q| >= c q^(-mu) with c>0 after rational scaling. For distinct n,m in I_B, q=|b^(n+1)-b^(m+1)|<b^(2B). Therefore ||Y_n-Y_m||_T>=c b^(-2B(mu-1)). If they lie in the same suffix bin their circle distance is <b^(-L). Thus L>2B(mu-1)+log_b(1/c) gives exact injectivity for all large B. This O(B) worst-case bound is weaker than the logarithmic approximate saturation (CAP); it does not estimate the first observed collision-free depth or infer selected frequencies. Classical transcendence input cited, not independently reproved.

## DFU-03. Maximal causal connection as a signed matching capacity (DISCLOSED)

Use two copies of the ACTUAL shell. Allow an edge n->m iff V_L(n)=V_L(m), J_m=J_n+1 mod b. Both endpoints retain clock and source mark; no new sampled digit or hidden random key. Each cell (j,v) can match to its next cyclic digit cell via any bijection of subsets. Thus optimal partial matching size is exactly

    M_B(L)=sum_(v,j) min(N_(j,v),N_(j+1 mod b,v)).
    tau_B(L)=1-M_B(L)/B
            = (1/2) sum_(v,j)|p(j,v)-p(j+1 mod b,v)|.

This is not total graph degree. It is maximal realizable balanced transport under a specified FUCC branch rotation, using every source record at most once in each role. The residue field provides all candidate branches; the actual selected occupancy supplies the capacities. Let R rotate the digit, p joint, q(j,v)=p(v)/b, d=TV(p,q). Then tau=TV(p,Rp), tau<=2d by rotation invariance and triangle. Since q=b^-1 sum_(k=0..b-1) R^k p and TV(p,R^k p)<=min(k,b-k) tau,

    d <= c_b tau, c_b=floor(b²/4)/b.

Cauchy–Schwarz gives 2d<=sqrt(E_B(L)); using |q_j-1/b|<=1-1/b in each conditional cell gives E_B(L)<=2(b-1)d. Hence

    tau² <= E_B(L) <= 2(b-1)c_b tau.

Thus escape of actual conditional spectral weight at fixed L iff matched rotation capacity tends to 1 at each fixed L. For every fixed h with b not dividing h, extend an optimal partial matching to an arbitrary full permutation sigma. Matched edges satisfy x_(sigma n)-x_n = 1/b + (Y_(sigma n)-Y_n)/b mod1 with last term magnitude <b^(-L-1). Since sigma preserves the empirical clock weights,

    |1-e(h/b)| |W_B(h)|
        <= 2 tau_B(L)+2 pi |h| b^(-L-1).                 (ROT)

Unmatched terms cost at most 2 each. No averaging that changes the empirical law. For each fixed L, normality implies tau->0; conversely decay for every fixed L yields primitive Weyl using (ROT); one growing L_B->infinity with tau_B(L_B)->0 suffices. Such a schedule exists under normality by diagonalization. This is a constructive certificate rather than an additional assumed independence. For actual irrational alpha at full injectivity tau=1: revealing all future distinctions makes the requested alternative-branch transport impossible within a finite sample. Therefore maximizing connectivity is an aperture-relative statement, not arbitrary maximization of information acquired by the observer.

## DFU-04. Exact rational cofactor matching and Hall obstruction (DISCLOSED conditional)

Use original U_0=0 and signed four-pole recurrence from canonical proof spine. Let v_n=k_n/H_n be its actual cofactor; circle error <=a_B=1/H_B+(8B+1)^(-2). For any chosen eps_B>0 define bipartite graph on two copies of I_B, admissible edge n->m iff ||v_m-v_n-1/b||_T<=eps_B, optionally with further independently declared source-marked compatibility constraints. For maximum matching size M, delta_B=1-M/B. The deficiency version of Hall's theorem gives exactly

    B delta_B=max_(S subset I_B)(|S|-|N(S)|).

Proof: a matching cannot cover more than |N(S)| members of S. Add B delta dummy right vertices linked to all left vertices when delta is the maximum normalized deficiency; every subset then satisfies Hall, so a full matching in enlarged graph loses at most that many original edges. Thus a max matching and a deficient subset form dual finite certificates. On each matched edge actual completed circle displacement differs from 1/b by <=eps_B+2 a_B. Extend to a permutation, yielding

    |1-e(h/b)| |W_B(h)|
       <= 2 delta_B + 2 pi |h|(eps_B+2 a_B).

Proving eps_B->0 and delta_B->0 on all late shells is sufficient for normality. Conversely if normal, choose slow L_B with tau_B(L_B)->0 from DFU-03; every matched suffix-rotation edge qualifies for eps_B=b^(-L_B-1)+2a_B, proving existence of a successful schedule in the unrestricted phase graph. With additional source constraints only sufficiency is claimed. Persistent fixed primitive Weyl bias eta forces a Hall-deficient subset with positive relative deficit >= (|1-e(h/b)| eta - o(1))/2 as tolerance goes to zero. This identifies a concrete arithmetic bottleneck even if graph degrees are huge. Derive an actual bound on these deficiencies from arithmetic connection/carry laws rather than choosing a graph that already assumes distribution. No such native expansion theorem is proved. Hall and maximum matching are classical graph theory; this is an operational target, not a newly solved normality problem.

## DFU-05. Static sharp-depth model and hostile controls (DISCLOSED)

A cyclic b-ary de Bruijn sequence of order k has B=b^k clocks and every length-k word exactly once. For L<k, (J,V_L) uniform, E_B(L)=0 and tau_B(L)=0. For L>=k the future suffix identifies the clock uniquely, E_B(L)=b-1 and tau_B(L)=1. Therefore lambda_B=delta_k exactly. Such deterministic cycles are static reversible carriers: full information retained, every finite local test can appear perfectly uniform as k grows, and all predecessor spectral information is recovered at the specified remote horizon. This is a family of finite models, NOT a proof that a particular infinite tape is normal. Classical de Bruijn cycle existence follows by Euler tour of the directed graph on length-(k-1) words with edges length-k words: balanced indegree/outdegree b and strong connectivity. The implemented generator uses the standard necklace concatenation algorithm and tests exact properties.

Constant lock has E_B(L)=b-1 and tau_B(L)=1 at every depth; a complete candidate inverse graph cannot change these values. Pairwise independence alone is inadequate (RC-04 triple constraint); temporal mixing of a biased Bernoulli reference is not Haar. Full future correlations with the exact clock never vanish on a fixed finite sample. Smoothing or averaging seeds can hide locks; do not substitute that observable for the exact selected ledger. Physical entropy/energy, phase-space curvature and EHHS native geometry remain separate.

DFU-06 next: transport actual BBP prime births and signed integer carry constraints into admissible matching edges; establish Hall expansion for this one authenticated zero boundary without using the desired digit law. If a proposed graph simply matches phases after reading all actual digits, it is a diagnostic, not an independently established asymptotic estimate. Same-forcing locks share abstract geometry, so a proof must exploit selected boundary/history. The source-specific signed target remains OPEN.
