# FD-08–10 — The talisman stabilizes an otherwise ill-conditioned FUCC

## FD-08. Authentic odd-grid reversible transport, real inverse instability (PROVED LOCAL)

Fix b=16 and the literal original BBP source, with unwrapped U_0=0 and

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), n>=1,
    U_n=b U_{n-1}+r(n), x_n={U_n}.

The two even-denominator terms combine to -(3n-1)/[(2n-1)(4n-1)]. All reduced denominators of r(n) are odd. Let M_N=lcm_{1<=j<=N} denom(r(j)), with N>=1 (M_N>1). It is a declared common denominator, not necessarily the minimal actual state denominator nor any particular canonical cofactor H_N. Every x_j for j<=N has numerator k_j=M_N x_j in {0,...,M_N-1}. With c_j=M_N r(j) integers the exact recurrence is

    k_j = b k_{j-1}+c_j mod M_N.

Since gcd(b,M_N)=1, this is an affine permutation on the entire fixed finite grid, and FUCC inverse is uniquely k_{j-1}=b^{-1}(k_j-c_j) mod M_N. On counting-measure kets the permutation operator is unitary, its adjoint is the inverse, and phase characters transport with the affine phase. This is a fixed-horizon grid model, not an inverse on the entire real circle or proof of the physical inverse dynamics. Refining M_N requires explicit embedding/change of aperture; a fixed inverse path must not silently use a different modulus.

For every M>1 coprime to b, let v=b^{-1} mod M in [1,M-1]. Then bv=1+lM with 1<=l<=b-1. Two neighboring grid points at circular distance 1/M are sent by the inverse to points separated by

    ||v/M||_circle >= (M-1)/(b M).                             (FD8)

Indeed v/M=l/b+1/(bM). This is at least 1/b from zero and at least (M-1)/(bM) from one. Hence the inverse real-circle Lipschitz constant is at least (M-1)/b, although its ket permutation is exactly unitary. M_N→∞: for any prime p>=7 choose n in 1..p with 8n-7 divisible by p. The other three denominators differ by 3,4,5, so are p-units and the numerator 4 is a p-unit; the first term has negative p-valuation not canceled by others. Thus p divides denom(r(n)) and M_N for N>=p. Infinitely many primes suffice. This produces nonuniform real inverse conditioning in the actual BBP grid, not only in an arbitrary toy grid. The forward multiplication is b-Lipschitz, while recovering the unique past can demand high precision or odd modular anchors. One-quantum-of-grid uncertainty can be macroscopic after FUCC. This is an exact mathematical version of why a formally consistent reciprocal guide can become uninformative in a coarse chart.

## FD-09. Different-clock source recovery and its price (PROVED LOCAL conditional)

At target date n<=N, assume a certified interval of W consecutive integer candidates for the grid numerator k_n. The candidate interval can be intersected with the canonical grid; a larger integer interval is safe if it contains the actual representative. Choose pairwise coprime divisors M_i>1 of M_N; at dates n+t_i<=N obtain independently sourced marks k_{n+t_i} mod M_i. A report may be wrong or absent. With

    F_i=sum_{j=1}^{t_i} b^{t_i-j} c_{n+j},

transport to n by q_i=b^{-t_i}(report_i-F_i) mod M_i. This is a bijection on residues, so preserves error and erasure counts. FD1 now corrects arbitrary t faulty banks and e erasures and yields exact k_n when its hypotheses hold. This does not depend on statistical independence between the arithmetic places: they are constraints on the same source. It does depend on known forcing, clock, grid, interval and fault bound and actual acquisition of reports. The finite test uses the literal forcing through N=32, five moduli (3,5,7,11,13), W=12 and different t_i=1..5. The two smallest moduli multiply to 15, so even with one arbitrary corrupted bank and one erased bank the condition holds. The interval in the test was centered using the true finite k_n: this is a calibration of repair, not evidence of an independent operational way to obtain that interval on late shells. All report corruption/erasure choices were injected, not observed physical errors.

If the aperture is the full grid (W=M_N) and the banks are its pairwise coprime factors, the ordinary CRT code has distance one; no redundancy for unknown errors or erasures. Narrowing the real interval, retaining more authenticated marks, or adding separately calibrated banks is necessary. For source alias δ with 0<δ<M_N a multiple of all observed M_i (when their product<M_N), the initial candidate shifted by δ produces identical residues at every date under the same affine recurrence. This is a coherent Ring alias and all local recurrence checks pass. More subtly, on the full circle a change of initial phase by a dyadic fraction may vanish after finitely many forward steps; exact current phase alone does not pin the original seed when the odd-grid/source contract is dropped. Do not identify reversible finite arithmetic with an unconditional causal access theorem.

## FD-10. Guarded selected-source cancellation audit (PROVED LOCAL conditional, normality OPEN)

The proof spine uses the actual completed phases z_n={16^n pi/16} with z_n={U_n+T_n}, 0<T_n<(8n+1)^(-2). This completion identity and bound are inherited from the literal BBP force. For I_B=[B,2B) and fixed integer h!=0, let G_B be those actual marked clocks where FD9's repair succeeds under *valid independently authenticated* hypotheses. Put delta_B=1-|G_B|/B; let the raw Weyl amplitude on the accepted exact numerators be A_B(h)=|G_B|^{-1}sum_{n in G_B} exp(2πih k_n/M_N), with N covering the needed clocks. For empty G_B set A_B=0 (delta=1). Triangle inequality and |exp(2πih z)-exp(2πih x)|<=2π|h| ||z-x|| give

    | B^{-1}sum_{n in I_B} exp(2πih z_n) |
       <= (1-delta_B)|A_B(h)|+delta_B+2π|h|(8B+1)^(-2).        (FD10)

If an additional fraction eps_B of accepted reports are possibly wrong, with estimates still in the circle, add 2(1-delta_B) eps_B. This is a deterministic audited sampling inequality, even if the accepted set is adaptively selected. For every fixed nonzero h, if delta_B,eps_B→0 and accepted signed amplitudes tend to zero, Weyl criterion and decomposition into dyadic shells imply base-16 normality. For arbitrary B this follows by partitioning a prefix into dyadic-length intervals plus O(log prefix) rounding and a negligible initial segment; alternatively the stated all-integer-shell condition includes all covering dyadic shells, and prefix remainder can be bounded by decomposing dyadic intervals at arbitrary endpoints via the all-B property. Explicit proof: set B=floor(X/2); shell [B,2B) covers the final half up to at most one endpoint. Iterate on B, with tail sums bounded by geometric weights and O(log X) endpoint corrections. This is a criterion, not the missing source arithmetic estimate. If only absolute power, edited/dephased phase, or a selected model optimized independently of raw actual source is given, FD10's hypothesis fails. SO-09's conditional entropy audit can also be applied with the certified correct/erasure sets; it is inherited, not a second independent proof.

A constant or nonnormal tape can be followed cofinally by an exact compatible guard. Pairwise-normal but triple-locked SOCIETATIS control likewise defeats pairwise tests. An actual source's fixed signed Weyl cancellation, not the existence of a repair protocol, is the load-bearing normality target. FD8 shows a real inverse-conditioning obstruction; FD9 supplies a paid finite repair path; neither implies arithmetic decorrelation. Next probes: obtain independently certified late-shell intervals and transported residue witnesses from original source (not by looking at already known target digits), audit their width versus the sharp CRT threshold, and separately prove selected signed discrepancy or TARGET PS. No native gravitation, quantum physical measurement, pi normality or RH claim.
