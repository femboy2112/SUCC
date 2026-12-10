# CD-08 — Chronological phase certificates without a terminal-packet oracle

This is the online-facing extension of CD-02, distinct from the retrospective CM-05 chart. The source is still the original unscaled U_n, not a changed seed. The controller receives an authenticated prefix state U_n (or its exact fractional residue plus the separate source passport), n, the source rule and a finite horizon; it constructs future forcing terms by explicit computation. It does not receive R_N at an earlier clock for free. There is no claim that computing known future terms is observational discovery or cheaper than the original arithmetic recurrence.

## Exact finite lookahead, tail and uncertainty (DISCLOSED paper proof)

For x=8m, rewrite the literal forcing exactly as

    r(m)=6/((x-7)(x-4))+4/((x-7)(x-3))+5/((x-7)(x-2)).

Each term is positive and r(m)<=15/((8m-7)(8m-6)). Hence completed tail

    T_n=sum_(j>=1)16^-j r(n+j),
    0<T_n<=tau_n=1/((8n+1)(8n+2)).

The upper bound follows by replacing all denominators by the smallest and summing 16^-j=1/15. This is the unscaled version of the prior Communionis tail. If t_{n,K}=sum_(j=1..K)16^-j r(n+j), then

    t_{n,K} <= T_n <= t_{n,K}+16^-K tau_(n+K).

Given prefix U_n, finite future r(n+j) and a declared word of integer character labels h_j, write U_(n+j)=16^j U_n+u_j with u_0=0 and u_j=16u_(j-1)+r(n+j). The actual compiled finite word exponent is

    C = k U_n + sum_j h_j u_j, k=sum_j h_j 16^j.

This is the DG-02 backward charge on the unwrapped affine chart, evaluated without a future source state read. The completed word's turn exponent is C+sum_j h_j T_(n+j). Add the individual intervals with sign-correct endpoint swaps. Their exact total width is

    W=16^-K sum_j |h_j| tau_(n+j+K).

The interval is on the real turn line, not a nonwrapping interval on the circle; reduce only at the character reader. Any midpoint character estimate has absolute complex error <=pi W by the elementary exponential Lipschitz bound. For fixed h at a two-endpoint echo the uncorrected finite word differs from the completed echo by <=2pi |h|(tau_n+tau_(n+d)), independent of d, because future forcing through n+d was explicitly computed. The eight-step correction can pay a far smaller bound. This is not cheap foreknowledge: cost includes every forcing computation and the prefix certificate. No claim that finite phase precision suffices to determine a digit near its boundary.

If U_n is known only within delta turns on a continuous chart (with known future forcing), add uncertainty |k| delta to the phase radius. **Use the unreduced k, not its modular residue**, unless the input has been certified to lie on the exact lattice and resolved to the appropriate discrete equivalence class. Example k=M: the character is constant on Z/MZ but a perturbation of 1/(2M) turns reverses its phase. A quotient that is exact on a discrete source alphabet is not automatically robust under continuous measurement error. Likewise exact phase reference and source passport are not encoded by a numerical turn alone.

## Executed chronological forecast comparison

For fixed prefixes n=32,64,128,256,512 construct states sequentially by the positive three-term rewrite, then evaluate future diagram words (echo, terminal, mixed; d=1,2,4,8,16,32; h=1,3,-5), using only that prefix, n and explicit source evaluations. Compare against an independently implemented literal four-pole chronological recurrence at later clocks, and against a deeper 16-term rational tail interval. These are fresh later-clock comparisons of two computations sharing the source law, not statistical holdout of a learned model; no claim of independence of witnesses. 270 forecast words, eight extra terms per active port for the narrow certificate, deeper interval as control. No pi oracle, CM-05 terminal packet, floating trigonometry or completed digits used. The bound is mathematical; the deeper interval provides a consistency test, not the true infinite value. Changed-seed and off-lattice alias controls retained. Run `node chronological_probe.js`, raw receipt `chronological_receipt.json`.

5710 successful exact assertions. This section narrows the CD-07 access gap for finite known-source computation, but does NOT establish live acquisition of unknown complementary current records, a physical talisman, or selected asymptotic cancellation. The online instrument still must distinguish supplied observations from computations and charge their resources.
