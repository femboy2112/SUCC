# LD-01–03 — latent observation debt, predictive defects and causal disclosure

Pinned parent: #721, db79c6b9bc9a53c6f160a3e3e54d79c3fff688fe, integrating the recent ordinal strand/conditional-shuffle work, including #722. Authorial direction: what appears to be destruction of information by an observer should instead be tracked as unresolved latent structure, which may reappear as a model defect under a later observation. The scope here is a specified finite carrier, fixed probability law or pair of laws, and a nested observation record. This is not an assertion that all physical information or all definitions of information are universally conserved.

## LD-01. Two conservation ledgers, and when a defect reappears

Let Z be a finite carrier variable, P its law, and O a retained report. Let O'=(O,F) be a later report. For fixed Z and P,
    H_P(Z|O) = I_P(Z;F|O) + H_P(Z|O,F).
This is the exact conditional Shannon chain rule. It distinguishes remaining uncertainty from information recovered at the next observation. The hidden amount need not ever be recovered by an impoverished observation family. A correct predictive model that marginalizes its uncertainty need not incur any excess loss.

For the stronger model-defect statement let Q be a second fixed law on the same finite sample space with P absolutely continuous with respect to Q. A nested sequence of reports O_j is a sequence of deterministic maps of the common full record (a common randomized observation can be included in that record). Define
    d_j = D(P_(O_j)||Q_(O_j)),
    l_j = E_(o~P_(O_j)) D(P(.|O_j=o)||Q(.|O_j=o)).
Then exactly
    D(P||Q)=d_j+l_j,
    d_(j+1)-d_j=l_j-l_(j+1)
      = E_(o~P_(O_j)) D(P_(O_(j+1)|o)||Q_(O_(j+1)|o)) >=0.       (LD-1)
Proof: factor each positive-P likelihood ratio into the report ratio and the conditional full-record ratio; sum its logarithm under P. The increment uses the same factorization on the pair of nested reports. The final expression is the expected excess predictive logarithmic loss on the newly disclosed record, comparing Q's conditional forecast to P's conditional forecast. The expected increment is nonnegative; individual log-score differences can be negative. The total is conserved only for the fixed full-record comparison. Refitting or changing Q, changing the law, forgetting observations, or changing the target is a different experiment.

Full disclosure of the likelihood ratio, not necessarily of every state label, is sufficient for l_j=0. In particular an injective final report on the union support suffices. With a fixed finite carrier any increasing partition chain eventually stabilizes; the generated limit partition has the corresponding ledger and cannot disclose information excluded by every report. This is the precise finite meaning of virtual deletion and recovery. It is not a claim that a formal colimit necessarily entails a physical observation or permits transfinite elapsed computation. Classical reference: Cover and Thomas, Elements of Information Theory, Theorem 2.5.3; Polyanskiy and Wu, Information Theory, section 2.5.

Hostile controls: P=Q has zero model defect even with hidden variables. For uniform x on an odd q-grid, take authentic P(x,y) with y=x, and Q the independent coupling of the same marginals. D(P||Q)=log q, yet the exact sum x+y modulo one is uniform under both. Its entire radix expansion therefore discloses none of this defect. A subsequent separating port is necessary. The same-prime copy controls in defect_receipt.json verify this at q=3,5,7; it is not an original-source mutant.

## LD-02. Exact finite causal readout of a retained rational tack

Retain the literal original BBP source
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16 U_(n-1)+r(n).
The companion path and fixed finite Machin chart banks give the genuine compatible coset alpha+G^-1 Z modulo one at any fixed physical clock, as in #709/#712/#718, with odd common envelope G and canonical alpha in [0,1/G). For the following fixed-clock discrimination experiment allow all G compatible fractional states x_0=alpha+j/G as counterfactual initial values, but evolve each with the SAME known future forcing. Only one is selected by the original zero seed. Write b=16 and f_i=r(n+i); use the actual affine carry, including its sign,
    C_i=floor(b x_(i-1)+f_i),
    x_i=b x_(i-1)+f_i-C_i in [0,1).
For a known prefix C_1,...,C_l the exact relation is
    b^l x_0 = x_l + sum_(i=1)^l b^(l-i)(C_i-f_i).        (LD-2)
Thus any compatible initial state lies in a half-open interval of length b^-l; intersecting the earlier constraints only shrinks this interval. In particular a carry fiber contains at most ceil(G/b^l) grid points. When b^l>=G, the carry prefix determines the initial state uniquely.

The total number of carry-prefix cells on [0,1) is at most 1+sum_(i=1)^l b^i: the only new cuts are preimages of the fractional-state seam at one of the first l steps, each affine iterate modulo one has at most b^i such cuts, and within their partition all the carries are constant. The half-open convention assigns each endpoint to its correct branch. For a uniform prior on the compatible grid,
    log G-log ceil(G/b^l) <= H(C_1,...,C_l)
       <= min(log G, log(1+sum_(i=1)^l b^i)).
Hence
    H(C_1,...,C_l) = min(log G,l log b)+O(1)             (LD-3)
with an absolute O(1) bound for fixed b, and the latent candidate entropy is the complement of this amount. The saturation depth is log_b G+O(1), sharp up to O(1) in the guaranteed discrimination scale. For any prior the full decoding at ceil(log_b G) holds; the entropy profile itself was for a uniform candidate ensemble. Arbitrary fixed P,Q on the grid obey LD-1 with full likelihood recovery at that depth.

The identical proof applies to actual return recurrence D_n=U_(n+d)-U_n, with forcing f_i=r(n+d+i)-r(n+i). The offset grid for a common restarted state perturbation has order G/gcd(G,16^d-1), as in #716. This can reduce disclosure depth. Known future forcing and signed affine carry are load-bearing; treating floor(b x) as the affine carry is false. The source replay finds 182 such mutations, including one on the actual order-one return experiment at n=1.

For the original P,Q common envelope log G_n=(4+o(1))n, the guaranteed state disclosure depth is (4/log 16+o(1))n; with a fixed additional odd-sector chart q>=3, #712 gives (8/(q log 16)+o(1))n. A single prime-power strand of conductor comparable to B has depth O(log B). These are scales of this declared observation, not lower bounds on the complexity of computing pi. The old CRT anchor alone need not encode the full selected cofactor; the new carry transcript resolves it. The original source and seed do not admit freely selected offsets.

Exact calibration at n=1,2,3 uses all G=3,105,3465 candidates respectively, the genuine P,Q tacks, and both signed state/return carries. At n=3 three state carry observations resolve all 3465 candidates (17 distinct first-step prefixes, 260 second-step prefixes, 3465 third-step prefixes). This is an actual finite example of an initially latent distinction becoming a later model discrepancy under a faithful causal port. It establishes no typicality of the authentic selected j.

## LD-03. Disjoint prime-primary addition is a separating report

On a finite authentic shell let V_n=frac(U_(n+d)-U_n), A_n=rho_p(V_n) its FULL p-primary fraction, and S_n=frac(V_n-A_n). Each S denominator is prime to p, so
    V_n=frac(A_n+S_n),  A_n=rho_p(V_n),  S_n=frac(V_n-rho_p(V_n)).
Use a finite retained label Lambda. Let P be the empirical full record (Lambda,A,S) of actual clock pairs and Q its within-Lambda independent shuffle with the same conditional marginals. Then D(P||Q)=I_P(A;S|Lambda). The same exact-sum reconstruction applies to EVERY shuffled pair, not just authentic pairs, since their denominators are disjoint in p. Therefore (Lambda,V) is an injective report on the pair records; LD-1 recovers the entire joint discrepancy from it.

More concretely, let L_B be the common denominator of all actual V_n values in the shell. Every authentic or shuffled A+S lies on the L_B grid; the primary denominators divide L_B. Thus q=16^l>=L_B resolves the raw sum from its half-open radix bin and reveals all the likelihood debt. For fixed d, L_B divides the odd part of lcm(1,...,8(2B+d)), so log L_B=O(B) by the classical Chebyshev bound (or the prime number theorem). The sufficient radix depth is O(B), not merely the much shorter logarithmic word budget used for carrier mixing. The finite sample support can of course allow faster decoding. This recovers exact model discrepancy for the full-prime instrument of #719/721, without claiming that the selected real sum is uniform or that its whole information content grows linearly.

The raw rational radix expansion at such depth must NOT be substituted for the future completed pi digits: the BBP tail is amplified beyond its certified transport resolution. To use actual future affine carries at a fixed clock, retain forcing and apply LD-2. In a shell-shuffle experiment the physical clock is not generally available without an information charge. Do not identify these two experiments. If the carrier is only ONE selected denominator-address term, the residual may have other terms at the same p and the injectivity argument no longer applies. The same-prime-copy control in LD-01 proves the necessity of this distinction.

The finite exact prime-log tests compute D(P||Q) and both terms of LD-1 for six literal-source shell/prime experiments, nine weighted coprime controls, and three same-prime copy controls. The underlying arithmetic is rational and logarithms are represented as integer prime-exponent ledgers; displayed bit values are descriptive only. No empirical normality inference is made.
