# PRINCIPIA REDITUS — the returning carrier (Main XXX research packet)

Main XXX integrated fourteen donor packets (#912, #914–#926; see [the dossier](../../../docs/integration/main_xxx/README.md)). This packet holds the new research done during that integration. It has three tracks, one per open frontier the integration was asked to attack. Each track was derived by one research lead, then audited independently by a proof auditor and a refuter, then repaired. Withdrawn claims stay visible in each manuscript.

The tracks were derived **blind to PRINCIPIA UNITATIS (#926)**, which arrived while they were running. Their agreement with UNITATIS is recorded in [RECONCILIATION.md](RECONCILIATION.md). Both are same-model work, so agreement is a consistency check, not independent human review.

| Track | Manuscript | Prefix | One-line outcome |
|---|---|---|---|
| Collatz minimal-source winding and pressure | [collatz/MANUSCRIPT.md](collatz/MANUSCRIPT.md) | XC | The alias-free lamp of RO-24 *is* the conjecture. Fixed-source pressure exclusion is exactly exclusion of divergence of that seed. The alias tail reduces to Fourier decay of the radix-four law, and the Tao-type route to it is refuted |
| EHHS/PONTIS gravitational flywheel | [pontis/MANUSCRIPT.md](pontis/MANUSCRIPT.md) | XP | The delayed reservoir is a lossless all-pass flywheel. It retains the ledger and delays and disperses the return. It cannot cancel excess noise or raise same-channel SNR. Variance of a single observable can be lowered only at a stated cost |
| BBP zero-seed discriminator | [bbp/MANUSCRIPT.md](bbp/MANUSCRIPT.md) | XB | Forcing-level arguments are seed-blind. Fixed rational mutations are harmless. A source-specific anti-locking bound holds, conditional on Mahler 1953 and Zeilberger–Zudilin 2020. The wall for the resonant diagonal is a density statement |

Universal Collatz, π base-16 normality, self-consistent semiclassical gravity, physical ER=EPR and SUCC-derived Weil positivity remain **OPEN**. Nothing here moves them.

## Status vocabulary

PROVED (complete paper proof in the manuscript), PROVED-FINITE (exact finite computation), CONDITIONAL (proved under named hypotheses), NUMERICAL (floating point, no rigorous bound), CONJECTURE, OPEN, REFUTED (route killed by an explicit counterexample), BOUNDARY (demonstrated limit of a method), WITHDRAWN (kept visible with the reason). An equivalence or criterion is labeled as such. It is not progress on the open problem.

## Collatz (XC)

Notation follows ROTATIONIS RO-19–24 ([WINDING_PRESSURE.md](../../2026-12-13/principia_rotationis_collatz/WINDING_PRESSURE.md)). The source weights are $w_n = 8/(\pi^2(2n-1)^2)$, $A_j$ is the nonminimal (alias) mass, $V_j(M)$ the minimal gated mass, $U_j(M)$ the monotone sieve and $c = 8/(3\pi^2)$.

| ID | Statement | Status |
|---|---|---|
| XC-01 | For odd $x \ge 1$: $x$ is its own minimal source at depth $j$ iff $x < 2^{K_j+1}$ iff $A^j(x) < 2\cdot 3^j$. Minimality is monotone in $j$ | PROVED |
| XC-02 | $U_j(M) = V_j(M) + A_j$ exactly for $M \in \{3,5,7\}$; fails for $M = 9$ | PROVED |
| XC-03 | $V_j(3) \to 0 \iff W_{\rm bad} = 0 \iff$ every positive odd seed reaches 1 | PROVED; BOUNDARY (equivalence) |
| XC-04 | For a fixed positive seed, summable pressure $\iff$ the seed is eventually periodic. Cycle-blind; false for negative sources | PROVED (criterion) |
| XC-05–XC-07, XC-09 | Alias bracket, no-wrap enclosure, Weyl transfer to $\hat\nu_j(h\cdot 2^{-1})$, low-bit invariance | PROVED (XC-07, XC-09 criteria) |
| XC-08 | If unit-frequency Fourier decay FSM_4 holds, then $3^j A_j \to 2/(3\pi^2)$ with an Erdős–Turán/Koksma rate | CONDITIONAL on FSM_4 |
| XC-10 | Certified enclosures for $j \le 13$; float to $j = 15$; Monte Carlo to $j = 80$ | PROVED-FINITE / NUMERICAL |
| XC-11, XC-12 | Averaged pressure cannot see fewer than $(2^s/(2^s-1))^j$ cylinders; a closed condition admitting every positive integer admits every word | PROVED; BOUNDARY |
| XC-13 | Control facts: negative cycles (sign), fractional anchors (integrality), 5x+1 cycles (drift) | PROVED-FINITE; methodological reading BOUNDARY |
| XC-14 | The radix-four analogue of Tao's Prop. 1.14 is **false**: the gap entropy $(4/3)\log 4 - \log 3 \approx 0.7498 < \log 3$, and $\nu_\infty$ is singular | PROVED (route REFUTED) |
| XC-C1 | $\lim 3^j A_j = 2/(3\pi^2)$ | CONJECTURE |
| XC-C2 | $\sup_{\rm units}\lvert\hat\nu_n\rvert$ decays no faster than about $n^{-1/2}$ | CONJECTURE |

The requested coercive estimate (§4) **fails**. Every step is an identity, a height-monotone constraint replenished by the growth itself, or an average over sources. The ingredient separation table shows which properties separate positive integers from the controls: sign, integrality, multiplier drift and stabilisation. The next obstruction is FSM_4, a Rajchman-type decay claim for a singular measure (XC-14).

## PONTIS flywheel (XP)

| ID | Statement | Status |
|---|---|---|
| XP-01–XP-03 | Native radial operator with strictly increasing potential and a single turning point; unimodular reflection $R = e^{i\delta}$; $R(0) = -1$, $\tau(0^+) = 2s_*$; massless threshold reciprocity | PROVED |
| XP-04 | Packet law $\langle v\rangle = \langle u\rangle + \langle\tau\rangle_w$ and dispersion identity | PROVED (native step uses the standard scattering correspondence) |
| XP-05 | Band-average and pointwise lower bounds on the Wigner delay | PROVED |
| XP-C1 | $\tau = 2\log(2\omega/\lambda) + o(1)$ | CONJECTURE here. Proved in UNITATIS NS-03; see [RECONCILIATION.md](RECONCILIATION.md) |
| XP-06, XP-07 | The reservoir is a lossless causal flywheel bank with a Herglotz memory kernel; all-pass invariance of every second-order statistic of the returned component | PROVED; XP-07(iv) CONDITIONAL |
| XP-08 | KMS fluctuation–dissipation, thermal floor $\mathrm{Var} \ge k_B T\chi(0)$, quantum-excess bound | PROVED |
| XP-09 | Excess-noise split; window-level commutator statements | PROVED (i); CONDITIONAL on PV-02 (ii, iii) |
| XP-10–XP-14 | Zero-frequency SNR invariance; adversarial controls; lossy two-port export; interference nodes; spectral separation | PROVED (XP-13 native values NUMERICAL) |

**Verdict on the flywheel hypothesis** (fixed native exterior, one massive species, HHI/KMS reference, linear time-invariant passive couplings):

- Ledger retention: PROVED for the lossless return.
- Cancellation of excess noise: REFUTED.
- Raising same-channel SNR: REFUTED.
- Single-observable variance reduction: SURVIVES at a stated cost. Natively this goes through interference nodes (XP-13), at the cost of spatial redistribution and blindness at DC. Non-natively it goes through lossy export to a bath (XP-12).
- Delay and dispersion: SURVIVE.

No self-consistent semiclassical solution, mass calibration, physical ER=EPR or traversability is claimed.

## BBP zero seed (XB)

Setting: $\alpha = \pi/16$, $U_0 = 0$, $U_n = 16U_{n-1} + r(n)$.

| ID | Statement | Status |
|---|---|---|
| XB-01 | Seed-covariant statements hold at every seed. Same-forcing seeds realize every orbit. Finite observational data cannot certify normality | BOUNDARY (PROVED) |
| XB-02 | Rational mutations: exact arithmetic-progression energy invariance, $J \le E_P$, sector Parseval; no linear transfer for $P = 2$, $c = 1/17$ | PROVED / PROVED-FINITE |
| XB-03 | Lock depth to a period-$P$ target: $k_n^{(P)}(\pi/16) < 41n + 42P - 41$; $\kappa_P(\alpha) \le \mu(\pi) - 1 \le 6.103205334137$ | CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020 |
| XB-04 | Normality implies $\kappa_P = 0$ and $o(n)$ is sharp; irrationality measure and normality are independent | PROVED (imports named) |
| XB-05 | The wall: bounded lock depth excludes collapse; locks growing to infinity are compatible with collapse; collapse under a fixed rational control is a property of $\alpha$ itself | PROVED / BOUNDARY |

The source-specific estimate is linear in $n$. Normality needs logarithmic control. The missing input is a density statement such as the digit-change density (CH).

## Reproduction

Each track has a `run_all.sh` that regenerates its receipts from its scripts. Run it from the repository root with assertions enabled and never with `python -I`, for example `PY=python bash research/2026-12-14/principia_reditus/collatz/run_all.sh`. The Main XXX full rerun of all three tracks inside the repository exited 0: BBP in 68 s, Collatz in 225 s, PONTIS in 312 s. Receipt differences from the scratch run were limited to file hashes, working directories, wall times and timestamps, plus floating-point noise of at most $5.8\cdot 10^{-15}$ in Collatz's NUMERICAL `C2_float` rows. The `refute/` subdirectories hold the auditors' own scratch probes. No manuscript number depends on them. A third-party paper the refuter downloaded was not committed.

## Fellowship

- **Frodo**: the literal sources, namely the original Collatz weights, the native exterior with its HHI state, and the zero-seeded BBP clock.
- **Sam**: the exact ledgers, namely the $\nu_j$ and oscillation tables, the receipts and the anchor census.
- **Smeagol**: the conditional routes, namely FSM_4, the scattering correspondence, and Mahler plus Zeilberger–Zudilin.
- **Gandalf**: verification, namely certified intervals, independent Node instruments, two audits per track and the UNITATIS reconciliation.
- **Gollum**: the tempting false identifications. These are treating pressure exclusion as a theorem, treating FSM_4 as Tao's Prop. 1.14, reading the all-pass return as noise cancellation, and treating seed-blind forcing as source-specific evidence.
