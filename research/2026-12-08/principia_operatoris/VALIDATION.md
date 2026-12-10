# Validation and proof scope

Direct parent #761 dea76c7754b8c3da4869f2fd80805b5ef2457fe0. Read AGENTS, #761 SCALAR_SHUFFLE, #758 DIAGONAL_DRIFT and OBSERVER_INFORMATION, #759 TERNARY_STATE_OBSERVER, and #760 PR summary. #757 RG and #759 prime deletion are named inherited context, not independently re-proved end-to-end. NIST DLMF 25.4, 25.6 and 24.8 checked for classical reflection/special values/Bernoulli Fourier expansion. Circular W1 formula derived by duality in OP-06; classical formula also appears in Delon–Rabin–Gousseau's circular transport work. No external theorem claiming the selected BBP orbit is normal is used.

PROTOCOL.md committed before primary V8 probe. probe.js actually executed and its code/receipt read back exactly; 46,933 direct pair evaluations (includes empirical Haar-energy pairs), 45 sorted field and exact Dirichlet-energy identities, 36 paired/dilation/endpoint transport checks, 268 tent and 268 branch-average identities, 12 stable radix fibre inequalities, four finite spectral inclusion-exclusion checks, 64 actual projected recurrences. Actual #758 convergents replayed through order 65; shells B=7,17,31, six specified shears each. These are finite algebraic tests; the growing H,L and R schedules in OP-10/11 are paper deductions, not numerically asserted to work at these tiny sizes.

independent.py and independent_receipt.txt preserve the earlier small native Fraction calculation. The additional independently executed state_probe.py replays its two actual source fixtures using separate Fraction arithmetic, verifies exact cumulative field vs direct pairs, 2 W1²<=J<=2 W1, truncated display agreement with JS, and optimal cyclic sorted matching. It additionally verifies 12 finite shear sum budgets and 12 finite-prime Laurent coefficient identities. The finite q=7,17,31 shear tests use product, lock, resonant and graph controls, and explicitly include the nonvanishing finite-grid Fourier alias contribution (q-1)/(6q²) to the continuum sum budget 1/6. They do not assume atomless Haar on a finite grid. State/trace distinction and positive conditioning limit are paper deductions; no physical state preparation simulated. Code and new stdout read back exactly.

Selected numerical displays (not asymptotic evidence):
| B | original Green energy | scalar J_B | stationarity defect energy |
|---:|---:|---:|---:|
|7|.022964271|.117303152|.099572545|
|17|.003883635|.013351156|.009816230|
|31|.003349164|.022419132|.009237519|

The nonmonotone scalar energy is retained. These are not independent digit samples. The exact O(B log B) field sweep counts arithmetic operations, not large-integer bit complexity.

Claims:
- OP-01–04 exact typed reflection, classical theta completion, legitimate trace-class conditioning, prime-cutoff finite part. The positive spectral ensemble is a declared model, not a distribution of pi digits. Negative continuation is not a positive state.
- OP-05–08 exact Green, variational, cumulative and transport identities; stable radix recovery; classical push/pull and momentum/modulation relations. No physical quantization claim.
- OP-09–11 exact limiting shear sum rule, quantitative inverse and actual growing-shear mean saving under the named #758 source asymptotic inputs. Selected J_B upper bound UNVERIFIED. OP-12 exact conditional joint-ladder identity and hostile three-root control.
- No proof of TARGET PS, R0/R1, normality or RH. No source, seed, canonical, archival, formal, main or workflow changes. No merge/tag/release, no manual CI dispatch, full root suite, Lean or external proof review. Draft PR may trigger automatic checks per repository configuration.

Focused reproduction: node probe.js; python independent.py; python state_probe.py.
