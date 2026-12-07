# LD-06–08 — Full-order signed interference and the observable predictive defect

## LD-06. The complete interaction component, not the marginal information

Use the finite shell and bank from LD-04/05, with Lambda and q as defined there. For fixed nonzero integer h put
    f_i(a_i)=e(h a_i/q),
    g(lambda,a)=E_P[e(hY)|Lambda=lambda, A=a],
where A=(A_1,...,A_m) is the joint leading-bin record. Extend g by zero on empty cells (any bounded extension has the same asymptotic error budget). This is an authentic conditional phasor, not a fitted independent residual. On the reference space use the actual Lambda weights and the uniform product law U on the q^m possible bins within each fiber. Define E_i as uniform averaging over coordinate i and for J subset of [m],
    g_J= [product_(i in J)(I-E_i)] [product_(i notin J) E_i] g.
These commuting orthogonal projections give
    g=sum_J g_J,  ||g||_(L2(Lambda,U))^2=sum_J ||g_J||^2.
In particular the full-order component is g_[m]=product_i(I-E_i)g. This is the exact Hilbert-space ANOVA/Hoeffding decomposition with the declared product reference, not a statement of orthogonal causal mechanisms in the actual source. It records interactions hidden from lower-order additive predictions. For q>|h|, product_i f_i is a pure full-order character: its mean over each coordinate is zero. Therefore
    E_(Lambda,U)[product_i f_i * g]
        = E_(Lambda,U)[product_i f_i * g_[m]].
There is no conjugation in this signed expectation; apply absolute-value Cauchy–Schwarz. Moving each actual X_i to its left bin edge costs at most 2 pi |h|/q, and replacing the joint conditional bin law by U costs at most 2 t_B for a bounded complex test. Hence
    |E_(n in I_B) e(h V_n)|
       <= ||g_[m]||_(L2(Lambda,U))+2 t_B+2 pi |h|m/q.    (LD-7)
This is an actual selected-source signed-interaction bound; it only leaves a particular highest-order projection of the genuine residual prediction. A constant or a sum of functions each missing at least one coordinate is annihilated exactly. In particular a residual approximable in the stated reference L2 norm by such a sum suffices for cancellation if the approximation error tends to zero. A product of proper-subset phasors is NOT covered by that additive condition.

The inherited signed BBP tail gives circle distance of V_n from R_n=frac((16^d-1)16^n pi/16) of O_d(B^-3), so the fixed-mode replacement costs o(1). The inherited SQ-07/OS-06 equivalence identifies normality with vanishing of every fixed nonzero Weyl average of this completed stride-four return on every integer shell. Briefly, uniform shell return laws give uniform prefix return laws by geometric subdivision; the associated stride-four phase limit is b-invariant, and the nonzero integer multiplication taking it to the Haar return has finite fibers. The original phase law must be absolutely continuous and b-invariance forces Haar by Riemann–Lebesgue. This implies base-16 normality.

Thus, if pi is nonnormal, there is one fixed h!=0, epsilon>0 and a subsequence of shells on which |E e(h R_n)|>=epsilon. On that SAME subsequence, for EVERY fixed bank in a nested sequence and its rank-dependent observation, (LD-7) implies
    liminf ||g_[m]|| >= epsilon.
The residual must exhibit signed full-order alignment at arbitrarily large fixed ranks, in the precisely specified reference spaces. Equivalently, a sufficient moonshot target is, for each fixed h!=0,
    inf_m limsup_(B->infinity) ||g_(B,m,[m],h)||_2=0.      (TARGET LD)
Here the infimum is over the declared nested source-address banks, and all norms and conditioning partitions are rank-specific. This is a hierarchy of selected arithmetic estimates, not a uniform rate or an assertion that a single unchanged residual has infinitely many independent modes. The exact phasor recursion when a strand is added is given in LD-04. The same full-order argument applies to the three peeled full deep strands of #722 using OS-2 and its conditional TV bound, with their own labels.

Hostile control: on any uniform product grid let the residual be Y=-sum_i X_i modulo one. Then g=product_i conjugate(f_i), all proper-subset projections vanish, the full-order component has norm 1, and the output is locked. One shared structured signal can compensate ANY number of strands; the rank theorem alone cannot rule this out. Indeed the residue can have only log q entropy. This kills a proposed contradiction that simply adds one independent information bill per strand. Another control: g determined by a single coordinate cannot compensate the product of two or more uniform character factors, even if it has substantial mutual information. These are synthetic controls, not altered claims about the actual zero-seeded source.

## LD-07. A nonnormality witness must become a positive predictive log-loss rate

Use the EXACT finite record P=(Lambda,X_1,...,X_m,Y), empirical on the actual shell, and compare it to Q having the same Lambda weights and the same two conditional marginal laws of the carrier VECTOR X and the scalar residual Y, but independently pairing those two records within a fiber. The carrier coordinates under Q need not be independently drawn. Apply the same deterministic sum report under both laws. On every fiber LD-6 on the diagonal frequencies (h,...,h) and one-dimensional Erdos–Turan give interval discrepancy O(B^-sigma log B) for frac(sum X_i). Translating an interval by any realized Y costs at most twice this discrepancy (use circular intervals). Consequently for every q-bin c and every nonempty Lambda,
    Q(floor(q frac(sum X+Y))=c|Lambda)=(1+O(epsilon_B))/q,
    epsilon_B=O(q B^-sigma log B)=o(1).
This is a relative error bound uniform in c, not merely a TV bound. It persists for every coarser prefix of length j<=J by summing fine bins. All conditional next-symbol probabilities under Q are then (1+O(epsilon_B))/b, for any nonempty history. In particular Q assigns positive probability to all these prefixes for large B. The unconditional Q output has the same bounds.

Let C_j=floor(b^j V), with C_0 constant; retain the nested report O_j=(Lambda,C_j). From LD-1 the total authentic joint coupling
    T_B=D(P||Q)=I_P(X;Y|Lambda)
splits into observed and remaining latent discrepancies at each report depth:
    d_j=D(P_(O_j)||Q_(O_j))=j log b-H_P(C_j|Lambda)+O(epsilon_B),
    l_j=T_B-d_j.
The incremental expected predictive regret is exactly
    d_(j+1)-d_j = E_P D(P(next digit|O_j)||Q(next digit|O_j)).
It lies in [0, log b+O(epsilon_B)], because Q's next-symbol forecast is uniformly close to 1/b. This is a true model-comparison defect of the within-cell shuffle, not a claim that every predictive model of pi has such a loss. The observed d_j may be nonzero even under normality when extra conditioning is retained.

The unconditioned report C_j also has a fixed-law ledger, and its observed discrepancy is
    j log b-H_P(C_j)+O(epsilon_B).
This distinguishes the unconditional digit statistic from conditional extra information. If pi is nonnormal, the inherited chronological block amplification (AC-07, OS-06) gives fixed k, delta_0>0 and witnessing shells with completed j-block entropy deficit >=floor(j/k)(delta_0-o(1)) for k<=j<=J. The raw/completed label difference costs at most log 3 uniformly here: the fixed-lag source tail O(B^-3) is smaller than one of the q-bin widths. Thus both observed divergences (with and without Lambda) are bounded below by floor(j/k)(delta_0-o(1))-O(1) on these shells. At J the observed discrepancy is at least c_0 J for any fixed c_0<delta_0/k and sufficiently large witnessing B. Starting with d_0=0, the chain increments are bounded above by log b+o(1); hence a positive fraction of the refinement depths must have an expected predictive defect >=c_0/2. This is a new explicit interpretation of the existing conditional information obstruction as the reappearance of hidden JOINT MODEL discrepancy in sequential observable predictions. It is not a proof that a particular nonnormality witness exists for pi.

As a distinct final report, LD-03 proves exact full recovery of T_B for a disjoint full-primary split, with the retained Lambda. The present arbitrary-rank single-address split does not have that property in general. Full disclosure of the underlying record itself always gives the identity, but revealing the physical clock or a hidden source register has an information cost. No independent source estimate for the actual residual T_B or for its highest-order projection is claimed.

## LD-08. Ordinal observer interface and the remaining source question

Within any FIXED finite experiment, refinements transfer KL debt from l_j to d_j; the ideal completion of a separating record has l=0. With changing horizons B, the necessary observation depths can diverge. The two limits are different typed operations, and no finite observer obtains the ideal report for free. The exact actual affine carry experiment yields the scale log_16 G (linear in n for the fixed odd common-conductor bank), while a single prime-power-address strand has logarithmic denominator depth. The Oily–Macaroni packet estimate in #722 OS-09/10 gives another actual example: a positive kernel approximation can converge at every fixed endpoint but its error is magnified by 16^n along the advancing state, crossing the grade window 4n-(1/2)log_2 n. #721's critical packet analysis further shows that suitable moving approximations can preserve fixed-lag return statistics despite a persistent state displacement. These are different observation maps; disclosure must be proved for the specific port. Neither packet error nor the entropy or L2 interaction ledgers are to be identified with physical energy.

For an ordinal-style two-scale hypothesis, a sufficient signed theorem would control the actual conditional residual phasor by lower-order predictors in the LD-06 norm at some fixed rank, or prove TARGET LD after letting the rank increase outside the shell limit. An equivalent direction for a sufficient normality estimate is a sublinear unconditional predictive defect at the growing J depth on all shells in LD-07, by the inherited entropy amplification. Both retain the literal source. An all-depth identity and ideal information conservation alone give no upper bound on how fast the residual can compensate the strands. The product-lock rival is the load-bearing obstruction to claiming otherwise.

Next discriminating source probe: in the genuine omitted-address convolution, group the remaining forcing into shared-prime terms and outside-prime terms, keep their exact signed sum and actual boundary carries, and derive an L2 error estimate for the proper-subset conditional predictors of g. Use the full-primary/other-prime split from #719 where exact CRT injectivity applies, and the three peeled deep strands of #722 to remove paid cubic history. A lower-order approximation of the underlying residual PHASE before exponentiation does not suffice unless its PHASOR approximation is paid. A successful source-specific estimate must survive the shared lock, same-prime copy, finite clock-label and moving-packet controls. At present it has not been proved.

Ledger: LD-01–08 are scoped finite identities and paper deductions using explicitly named classical results and inherited source transport, with the actual finite calibration receipts. TARGET LD, the all-shell source-specific predictive-defect upper bound, selected signed residual cancellation, R0, HARMONICA, pi normality and RH remain OPEN. This is not a physical or universal conservation law, a complexity lower bound on every observer, or a formal proof of a transfinite computation.
