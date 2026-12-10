# Arithmetic validation

Executed in the shared checkout of #780 on the new research branch. The
standard-library script completed with exit code zero. Reproduce from the
repository root:

```sh
python research/2026-12-09/principia_influence/arithmetic/probe.py > /tmp/succ-influence-arithmetic-replay.json
cmp research/2026-12-09/principia_influence/arithmetic/receipt.json /tmp/succ-influence-arithmetic-replay.json
```

The receipt contains exact integer/fraction calculations only:

| Instrument | Executed scope |
|---|---:|
| Prime-power zero-mean controls | 24 |
| Constant-port controls | 16 |
| Prime-power autocorrelation lags | 878 |
| Short-window derivative phase identities | 1,242 |
| Finite certificates satisfying protected-driver conditions | 84 |
| Incorrect omission of the stride's valuation, detected | 153 |
| Exact double-difference phase identities | 3,324 |
| Valid adaptive two-cut certificates (3-driver / 5-driver) | 62 (39 / 23) |
| Incorrect erasure after only one of two cuts, detected | 396 |
| Fixed ternary driver frozen where the adaptive 5-driver survives | 9 |
| Missing third stride valuation in survival budget, rejected | 1 |
| Original four-pole terminal transports | 239 |
| Current identities as finite signed phase measures | 16 |
| Original cross-terminal carry identities | 482 |
| Direct terminal CRT versus last-t chronological action | 1,446 |
| Changed-seed terminal CRT versus its actual changed carry action | 99 |
| Incorrectly frozen original carries after changing the seed, rejected | 99 |
| Dropped boundary detected at the phase-measure level | 12 |
| Actual source event/birth absence checks | 37,632 |
| Erased birth charge controls rejected | 7 |
| Reversed birth sign controls rejected | 6 |

For `B=16,32,64,127`, the concrete same-envelope aliases preserve the
specified 3/5 charges and terminal binary residue but respectively fail
39, 71, 131 and 233 omitted-prime prebirth boundary checks. The receipt
lists each prime, authentic birth time and probe clock. These are changed
seeds, not counterexamples to the original zero seed.

The first-carry checks include `p=1009` and `2017` (delay two), and `65537`
(delay three) in the `p=1 mod8` family, plus six `p=5 mod8` primes whose
next-clock canonical carry is 15. The arithmetic source residues are
computed directly from the four lane addresses; the full-state transport
and carry checks separately use exact `Fraction` recurrence states.
The chronological-action checks use harmonics `1,3,-5` at every precision
`1<=t<=N`; the changed-seed replay uses the `B=16` same-envelope alias.
All 99 attempts to retain the original carries after that seed change fail.
The six negative-birth examples also check the immediate direct source
increment `X_P(-15/p)=-1`: zero carry at birth does not erase that increment.

The universal one- and two-cut short-window estimates and optimized exponents are paper
deductions in `LOCAL_CURRENT_AND_BIRTHS.md`. No finite computation proves
their asymptotics, and the script does not claim to certify complex phase
inequalities by floating-point tolerance. The enhanced range is for the
first moment/current reduction only. The actual signed-current upper bound
needed for normality is still open.

This task's exact probes do not stand in for the repository-wide gates;
the principal agent reports those separately. No Lean proof is claimed.
