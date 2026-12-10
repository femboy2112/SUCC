# NU-09–12 — reference selection concentration from already activated reality

This is the direct signed arithmetic test of the proposed nucleation model. Inherit PF-05 (sharp authentic denominator saturation), #783 HO-08 and #787 HG-04/05. The actual source and zero seed remain fixed. Results concern an explicitly defined comparison ensemble of alternative seeds, not the selected probability law of pi.

## NU-09. A large family using ONLY previously activated omitted charges

Fix shell B+1<=n<=2B and terminal N=2B+1. Write R_N=A/q in lowest terms, q odd. Let q=QE, gcd(Q,E)=1, with Q the retained bank of complete prime powers including 3,5 and log Q=o(B), e.g. the bank of #783 HO-09. Let u=[A Q^-1]_E be the actual omitted unit charge. Fix a constant 0<lambda<=1, onset j0=floor(lambda B), and define
    E0=gcd(E,D_j0).
PF-05 and the definition of D give log q=(12+o(1))B, log D_j0=(6lambda+o(1))B, q|D_N and log(D_N/q)=o(B). Since D_j0|D_N, D_j0/gcd(q,D_j0) divides D_N/q. Removing Q costs at most log Q. It follows that
    log E0=(6lambda+o(1))B.
No assumption of exact full denominator saturation at every finite n is used.

For k in [0,E0) integer define seed perturbation s=k/E0 and R'_n=R_n+b^n s. It preserves all forcing. For EVERY n>=j0 it belongs to the native activated grid after division by b^n, since E0|D_j0|D_n. It also preserves the binary residue modulo b^n under reduction of odd denominators. At N it preserves c=[A E^-1]_Q and the full elapsed binary register v=[A q^-1]_(b^N) when the terminal denominator is q. It preserves q EXACTLY iff
    gcd(u+b^N (E/E0) k,E)=1.
For each prime p|E with v_p(E0)<v_p(E), the increment is divisible by p and the condition is automatic. For each p with full depth included, exactly one residue of k modulo p is forbidden (b^N E/E0 is a p-unit). Let P_full be those primes, s0=|P_full|,
    rho=prod_(p in P_full)(1-1/p), A0=rho E0, e0=2^s0.
There are A0 allowed seeds. In particular partial depths are treated correctly, not falsely constrained as full units. Since omega(E)=O(B/log B), log A0=(6lambda+o(1))B and log e0=o(B).

The alternatives respect the activated carrier from onset j0 onward. They do NOT have the literal initial state or its full earlier arithmetic history. For k/E0<b^-B the real phase deviation before B-L is at most b^-L; this is real closeness, not exact identity of earlier prime records. A full source passport distinguishes them.

## NU-10. Exact interval-count and finite transport of a coarse nucleation prior

For any interval I contained in [0,1) of length delta, let N(I) count allowed k/E0 in I. Inclusion-exclusion over P_full: the simultaneous forbidden congruences for any subset give one class modulo the product of its primes. Counting k in the interval differs from E0 delta divided by that product by at most one. Hence
    |N(I)-A0 delta|<=e0.
This is uniform in all interval positions and includes partial depths as in NU-09. Endpoint convention can be taken half-open.

When A0 delta>=2e0, use the uniform probability mu_I on the admissible grid points inside I. Relative to continuous uniform law nu_I on I, its CDF discrepancy is <=4e0/(A0 delta), by applying the interval bound to subintervals beginning at the left endpoint and to I itself. For any Lipschitz f on I,
    |E_muI f-E_nuI f| <= 4 Lip(f) e0/A0.
This follows by one-dimensional integration by parts (or the CDF expression for W1); the factor delta cancels. This is a deterministic arithmetic transport cost. No statistical independence of prime residues at actual chronological clocks is assumed.

## NU-11. Exponential reference concentration even after fixing an extensive near-origin prefix

For fixed nonzero integer h define
    W_h(s)=B^-1 sum_(n=B+1)^(2B) e(h R_n+h b^n s),
e(z)=exp(2pi i z). This is the actual same-forcing changed-seed Weyl mean for the raw orbit. Completion differs by O_h(B^-2), uniformly in s, by the original positive tail.

Take ANY radix cylinder I=[l/b^L,(l+1)/b^L), with 0<=L<=B, l an integer in [0,b^L). Under nu_I the phase Y={b^(B+1+v)s} is Haar, where h=b^v h_* and b does not divide h_*. For j=0..B-1, X_j=e(h R_(B+1+j)) e(h_* b^j Y). The decreasing sigma-fields F_j=sigma(b^j Y mod1) satisfy X_j measurable in F_j and E(X_j|F_(j+1))=0: average over the b possible inverse radix lifts, whose nontrivial character sum is zero. The deterministic coefficients depend on the original source but do not alter this identity.

Both real and imaginary components have conditional mean zero and absolute value <=1. The convex exponential bound for a centered variable in [-1,1] gives conditional exponential moment <=cosh(t)<=exp(t^2/2). Successively condition from the earliest j (all later variables are measurable at F_(j+1)). Chernoff on either component and either sign yields
    Pr_nuI(|W_h|>=eta)<=4 exp(-B eta^2/4)   (eta>0).
This is a reference reverse-martingale concentration bound for any deterministic phases, not a statement of iid selected digits.

Use the Lipschitz cutoff f(s)=min(1,max(0,2|W_h(s)|/eta-1)), with eta>0. Its Lipschitz constant is <=4pi |h| b^(2B)/eta. By NU-10,
    Pr_muI(|W_h|>=eta)
       <= 4 exp(-B eta^2/16)+ (16pi |h|/eta) b^(2B)e0/A0.      (NU-CONC)
Cap the right side by one. For lambda>2 log b/6=log16/3, the interval nonemptiness condition holds for every L<=B at sufficiently large B, and the second term is exp(-(6lambda-2 log b+o(1))B) for fixed h,eta. The conclusion is uniform over all these radix cylinders and their positions. At lambda=1, the old-charge rate margin is 6-2 log16=0.4548225... . In particular on the near-zero cylinder I=[0,b^-B), the admissible old-charge population is exp((6-log16+o(1))B), and a fixed nonzero raw shell bias is exponentially rare within this ensemble. All of these histories are supported on the native activated grids from B onward.

This proves a genuinely quantitative REFERENCE statement with the original source, fixed terminal reduced denominator, full elapsed binary register, retained primary bank, and no perturbation requiring a new odd conductor after onset. It is stronger than averaging unrestricted seeds. The literal zero seed is a distinguished allowed member. Nothing in this count proves it is not exceptional. Uniformity of the reference law is a modeling choice, and the earlier full causal activation selects a single point rather than this ensemble.

## NU-12. Inverse selection information and the paid fine-resolution obstruction

If a reference event A={|W_h|>=eta} has mu_I(A)<=exp(-cB), any alternative law sigma on the same finite population satisfies
    D_KL(sigma||mu_I) >= sigma(A) log(1/mu_I(A)) - log 2
                      >= c B sigma(A)-log 2.
Proof: data processing under the indicator of A, or expand the binary relative entropy and bound its entropy by log 2. Thus a proposed stochastic nucleation law with sublinear relative entropy cost cannot assign a nonvanishing probability to persistent shell bias. But the actual delta seed relative to mu_I costs log N(I), which is extensive. The source-derived premise needed for a selected conclusion is absent, and cannot be obtained by calling the deep vacuum unbiased.

There is also a precise stability control: for s in [0,eta/(4pi |h| b^(2B))) one has |W_h(s)-W_h(0)|<=eta/2 by the Lipschitz bound. At lambda=1, for fixed eta>0 this interval still contains exp((6-2 log16+o(1))B) admissible old-charge states by NU-10. If the selected value had persistent bias >=eta, all these extremely near seeds would have bias >=eta/2. Their fraction in the larger zero-prefix cylinder is of order b^-B, so NU-CONC does not contradict their existence. This locates a required additional selection-resolution step: a rare event count or coarse holographic law is not enough to distinguish the authentic trajectory from its fine near-origin neighborhood. Conversely a full source/initial-boundary authentication distinguishes them, without itself proving cancellation.

Best next selected task: derive an actual signed relation from the pre-onset zero-seed history to the old-charge perturbation susceptibility, or prove the HG-BIRTHFREE upper bound under the expanded admissible screen. Do NOT replace the actual selected initial state by a random prior, assert small KL cost of a delta, or infer pi normality from this concentration. The result is a calibrated discriminator and selection-information budget for a future causal nucleation/interaction action.

Validation: actual old-charge samples from onset B in six shells through B=1024, exact partial-depth unit interval counts and all native-grid vertices. The conservative finite old-charge sampling-error term is still vacuous in the tested range (its log error divided by B is positive even at 1024). The asymptotic sign follows from PF-05, not extrapolation. The first full-charge diagnostic used equally spaced points at eighths of the zero-prefix interval; these nearly alias under the radix because b is divisible by eight. They are explicitly NOT independent samples. The old-charge probe uses deterministic thirteenths and exhibits distinct finite responses, still not a random draw or asymptotic validation. All counts, log values and raw finite diagnostics are retained.
