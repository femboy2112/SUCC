# Validation

Parent #1033 `d801a7824ba6bab3d8480c7696da2ab793bab543`,
tree `a5e1e5caad78d09d73fe4452564782d53877af74`.
Read-only CA `ec1502a2`, DG `3839429e`, AP `4374c901` and
prior source packets pinned in manuscript. Original archives and
canonical normality/status ledgers not rewritten.

| Check | Result |
|---|---|
| Parent CS targeted tests | PASS 6 |
| Parent full unittest discovery (150s) | TIMEOUT exit 124; full suite not certified |
| New PA targeted unittest | PASS 6 after interval precision fix |
| verify_provenance.py / observer_foundations_probe.py / ordinal_succ_report_probe.py | PASS parent and edited tree |
| Lean | Not run; executable unavailable |
| Exact raw receipt replay | PASS (byte-identical) |

Initial holdout B=768 rejected the fixed source-lookahead depth:
the BBP interval was not yet small enough relative to the much
larger envelope denominator Q. Corrected the instrument to
choose depth using the actual Q bit length in addition to the
chronological horizon. The proof requires width <1/Q, now asserted
exactly. The same holdout passed; no hidden failed case discarded.

Archived actual windows (128,1), (256,2) reconstruct CS's
40,768 pair bank and compare each row's exact original hash
and flags with #1033. 1,242 possible contacts, 4,809 actual
raw prime-port numerator checks including deterministic row anchors;
3,726 contact/port compensation and signed-corrected-chart checks.
All modular lag products checked exactly; every actual nonempty
arrival profile verifies the direct alias histogram identity,
conditional squared-norm relation and exact optimized 1/2/4-list
inequalities. Fresh actual holdout B=137,k=3. No sampled
contact is reassigned an odd phase. The B=128 and B=256 counts
use different multiplier and M; they are not a trend.

Prime-birth shadow controls (B,H0,R)=(128,1,2),(256,2,4),
(4096,2,16), held-out (511,3,5). Probe includes all eligible
births in (8B,16B], even those beyond active cut aperture, so
its shadow counts conservatively include any restricted bank.
Finite shadow may cover the whole shell; asymptotic
o(B) upper uses the imported fixed-shift sieve and R=o(log² B),
not extrapolation. No growing-offset bound or twin infinitude.

Hostile B=512,k=1: Q from 423 actual pre-window raw-envelope
primes, 6 active prime ports preserved, 42 sampled raw primary
comparisons plus exact binary/odd and signed interval anchors.
Uniform analytic interval bound certifies all 130,816 certain
contacts (not individual enumeration). Holdout B=768,k=2
certifies all 294,528 by the same bound. Fully marked wrong seed,
not true source, not a fixed rational nonnormal seed. Degenerate
lag-one mutation rejected by exact prime-product divisibility.

Exact receipt includes primes, cut clocks, complete lag alias
bank, native per-row flags and original CS row SHA, each actual
contact's p residue and raw plus signed-corrected complementary
bin, exact collision/list measurements, hostile seed/denominator
and anchors. Raw rational row centers/individual complementary
limbs reconstruct from literal source and exact CS row hashes;
all full source marks are in parent receipt and its probe. This
is a factorized witness, not a zero assignment to missing data.
Some finite analytic list constants are vacuous; all universal
bounds are mathematical proofs, not measurements of the infinite
limit.

Reproduction from root:

```sh
p=research/2026-12-24/principia_praevalentiae_arithmeticae
python "$p/probe.py" >/tmp/pa.json
gzip -dc "$p/receipt.json.gz" | cmp /tmp/pa.json -
python -m unittest discover -s tests -p 'test_principia_praevalentiae_arithmeticae.py' -v
```

Hashes in RESULTS.json. PNT-AP natural log estimates and classical
fixed-shift Brun-Selberg upper bound imported explicitly; no
hypothetical Hardy–Littlewood asymptotic or unproved prime gaps.
