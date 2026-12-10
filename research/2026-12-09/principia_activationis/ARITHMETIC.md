# AC-08 — The source phase is not supplied by the graph, and the Gamma clock has a measurable access cost

## Authenticated phase transport versus phase-blind geometry

Use the exact original r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_0=0, U_(n+1)=16U_n+r(n+1). The activation address m>=1 is a clock label; actual BBP advance from j to m uses F_(j,m) of BF-01 with the full signed injection interval, not V_d acting on the arithmetic value by multiplication. Mark each arithmetic edge with a_h(m) conjugate(a_h(j)), a_h(n)=exp(2pi i h U_n). This is exact transported endpoint phase. Along actual chronological comparisons records of U_j can be carried forward to m or recomputed at m from the authenticated finite prefix; no message to historical time j is needed. The raw groupoid of these edge phases is flat (products telescope). A nontrivial loop curvature cannot be inferred from endpoint rephasing.

The Gamma graph stiffness and its Schur increments do not depend on the tape a_h(n). For instance replace the baseline by sum sqrt(w_n) a_h(n)|n,n>/sqrt Z; the exact mirror becomes D A^T D^-1 with D=diag(sqrt(w_n)a_h(n)), and the corresponding EPR coefficients have the expected phase ratio. Their moduli and the relative diagonal sensitivity norms are unchanged. In the marked orientation-symmetrized preparation every phase branch can similarly carry a unit-modulus phase without changing the diagonal generator's variance (the two orientation components have equal modulus). Thus this graph geometry is blind to the distinction between a selected tape and a locked tape. The Berry phase loop in GEOMETRY.md is an independently varied relative phase and measures its retained loop, not an automatic proof of BBP cancellation. We must preserve signed relational observables in addition to the metric.

## A rigorous Gamma-history normalization obstruction and repair

Let w_m=(m!)^-2, Z=sum w_m. At late B, the baseline clock has
    Pr(n>=B) <= w_B / [Z(1-(B+1)^-2)]
by comparing successive factorial ratios to (B+1)^-2. In the shell of arrival labels m=B+1,...,2B (corresponds to raw displacement D_n={U_(n+1)-U_n}, B<=n<2B), the conditional mass of its FIRST label is >=1-(B+2)^-2. Indeed the sum of the shell weights is <=w_(B+1)/(1-(B+2)^-2). Hence the conditional Gamma-weighted expectation of ANY |f|<=1 on this shell differs from f(B+1) by at most 2/(B+2)^2. This cannot in general recover the ordinary uniform chronology or its equidistribution. The intrinsic normalized reference is not a faithful late-clock source distribution. A dark result based on its negligible unnormalized tail could be obtained on a permanently locked tape.

Exact filter: on one factor of Omega_inf apply the diagonal success Kraus
    F_B|m> = [g_m/g_(2B)] |m> for B+1<=m<=2B, zero otherwise.
It is a contraction, with failure completed by sqrt(I-F_B^*F_B). Conditional success gives exactly
    (1/sqrt B) sum_(m=B+1)^(2B)|m,m>,
with probability
    P_success(B)=B w_(2B)/Z.
This is optimal among diagonal success filters on that single factor whose successful output has uniform modulus on this shell and zero outside: each initial amplitude is at most sqrt(w_m/Z), and the common output amplitude cannot exceed the smallest one, sqrt(w_(2B)/Z). The same formula divided by the initial shell mass applies if already postselected on the shell. This is a precise resource bound for THIS declared passive filtering scheme; direct active preparation of a uniform clock with independent supplied resources is allowed, and no universal quantum computation lower bound follows. By Stirling or the elementary factorial product, the probability becomes extraordinarily small. No hidden free amplitude amplifier or free late-clock observation is claimed.

After uniform-shell preparation, attach the signed adjacent phase via an actual authenticated S activation using both signs s=+1,-1, in an auxiliary equal superposition. Use a fresh Bell pair L,R as in PO-05 and the coherently retained clock labels (m,s). On the |11> branch apply exp(2pi i s h (U_m-U_(m-1))) from the actual injection at clock m. Trace the clock and sign record. The resulting two-qubit state is rho(C_B,h) with
    C_B,h=B^-1 sum_(n=B)^(2B-1) cos(2pi h D_n).
Its negativity is |C_B,h|/2 and its independently calibrated phase-bond fidelity conductance is C_B,h^2. This is a phase-sensitive extra observation of the selected wavefront, not the unconditional stiffness of AC-03. Keep the Bell quadrature <X tensor X>=C_B,h if sign is needed. The full phase word remains in the purified clock state; the phase bond can be dark without global information loss.

Using TT-09 and PO-05/IC-07 on their exact inherited domains,
    sum_(h!=0) [3/(pi^2 h^2)] C_B,h^2
      =6J(tilde nu_B^+)
      = weighted sum of the independently calibrated classical curvature Hessian ratios.
Pi is base-16 normal iff this tends to zero on dyadic shells. This is an inherited arithmetic equivalence recovered from the activated S branch after the explicit uniform-clock correction. It is NOT a proof of decay, and the classical emitter is a separate model, not a quantized metric identified with the fan. A growing harmonic bank pays the summable tail. Neither Gamma-tail suppression nor the intrinsic graph spectral gap can settle normality; both also hold for the same-forcing lock.

## Controls

The probe uses the genuine four-pole recurrence exactly on a common rational modulus through 1024 clocks. For the finite changed-seed control choose U'_0=-16^-M U_M (M=1024, original U_M unwrapped). Then U'_M=0 exactly, and U'_n=-sum_(j=n+1)^M 16^(n-j)r(j) for n<=M. Thus it is an authenticated finite SAME-FORCING comparison with a DIFFERENT seed, approximating the infinite locked counterseed on interior clocks. It is not a second execution of the literal zero-seeded source and does not use the unknown infinite pi tail. The graph is identical in both comparisons because it depends on the clock labels and Gamma lift. Their actual cosine phase means differ markedly in the executed finite shells. At B=512,h=1 selected C is about -0.00484436, while the finite lock is 1 to displayed precision. Under the intrinsic conditional Gamma weights the selected mean is instead about -0.983924; under the uniform chronological filter it is the first value. This is a concrete falsifier of any substitution of the Gamma clock law for the chronological measure. The computed log10 success probability at B=512 is roughly -5276.87 for this filter, a model resource diagnostic rather than a physical experimental rate.

Next lamp: a source-derived alternative clock/volume representation with maintained normalized coverage, and an actual local coupling linking signed hidden fan histories to native matter stress. The arithmetic pair and near-DC gates in #825/#836/#839/#841 remain OPEN. The spectral information of the entire graph is not the selected arithmetic law; independent source and phase authentication remain essential.
