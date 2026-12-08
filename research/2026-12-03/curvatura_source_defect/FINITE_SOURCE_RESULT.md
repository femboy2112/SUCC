# A certified finite compulsory-defect result for the original BBP source

Status: **VERIFIED_FINITE**, using the proved finite CD-02 inequality.
This statement covers one explicitly specified block of the original
source. It is not an estimate uniform in its starting position.

## Statement and stronger baseline

Let `x=pi/16`, `z_n={16^n x}`, and `a_n=floor(16 z_n)`. On the shell
`16384<=n<32768`, **every deterministic, time-homogeneous next-symbol
predictor with at most two complete internal states makes at least 14249
errors**. The state is sampled before seeing `a_n` and updated using that
symbol. All clocks, policy versions and side information must be included
in the two states. No external time/advice channel is allowed. Any initial
state is permitted, including a state reached from an earlier history.

This is uniform over the entire specified predictor class; it is not just
a test of two handpicked algorithms. The class is intentionally small.
It excludes growing E-towers and the passive logarithmic-memory generator
counterexample described in the adversarial audit.

The strongest certificate here is elementary: a fixed deterministic
forecast on two states can output at most two distinct symbols. The two
most frequent hexadecimal symbols in this completed source shell occur
1073 and 1062 times. Even crediting every occurrence of both as correct,
there are at least `16384-1073-1062=14249` errors. Both source methods
certify the full digit count vector. This baseline does not require
transition analysis, a collision estimate or a normality hypothesis.

The new return-to-observer transfer separately gives **2159 errors** by
the exact certificate below. It is weaker on this shell. Its contribution
is a reusable, stride-aware bound for arbitrary declared state budgets,
future words and information headers, not a sharper two-state result.
The dominance comparison is retained in FINITE_CERTIFICATE.json.

## Exact certificate

For `d=p=1`, `L=4` and `N=16384`, the source pair counter returns

    C = 24536 ordered pairs, including all 16384 diagonal pairs,
    E = 16^4 C/N^2 = 3067/512.

Every source term is generated from the original four signed poles and
the literal zero seed. A common odd denominator gives exact integer
residues; a positive mixed-tail bound pays the completion error. Neither
pi digits nor floating approximations of pi are inputs.

The independent implementation sums the four signed BBP series directly
with rigorous fixed-point enclosures, then sums each future tail separately.
It shares neither the primary state recurrence nor the common denominator.
It certifies the same 24536 pairs with zero ambiguous pairs and the same
completed next-digit counts; see INDEPENDENT_SOURCE_RECEIPT.json.

CD-02 with `s=2`, `M=15`, `ell=4` and `m=1` gives

    Delta <= 3/16384 + sqrt(log((3067/512)*15*2)/8).

Set `v=805737/1000000` and `t=8(v-3/16384)^2`. The rational probe verifies

    sum_(j=0)^64 t^j/j! >= (3067/512)*15*2 = 46005/256.

Since the exponential series has positive terms, `exp(t)` is at least
this partial sum, so `log(46005/256)<=t`. Thus `Delta<=v` without a
floating-point logarithm or square root. A predictor permits exactly one
of sixteen digits; its forbidden set has fifteen digits, so CD-02 gives

    error_fraction >= 15/16-v = 131763/1000000,
    error_count >= ceil(16384*131763/1000000) = 2159.

The deliberately false replacement `v=1/2` fails the same rational
certificate. This is a proof of the displayed finite inequality after
the authenticated pair count, not a confidence interval or an assertion
that the source is random.

## What the fresh source table actually says

The two shells below were fixed before their counts were read. They are
fresh relative to the parent return table and this round's construction;
they are not independent stochastic samples or a claim that no prior SUCC
computation ever touched those positions.

| Return | B | N | E at L=1 | E at L=4 | Diagonal contribution at L=4 |
|---|---:|---:|---:|---:|---:|
| d=16, p=4, a=0 | 8192 | 2048 | 131657/65536 | 1077/32 | 32 |
| d=16, p=4, a=0 | 16384 | 4096 | 131223/65536 | 1149/64 | 16 |
| d=1, p=1, a=0 | 8192 | 8192 | 4197407/2097152 | 2541/256 | 8 |
| d=1, p=1, a=0 | 16384 | 16384 | 16786151/8388608 | 3067/512 | 4 |

At fixed coarse resolution the Haar reference is 2. At higher resolution
the unavoidable diagonal contribution is large. Removing it would make
the entropy certificate unsound. The large `d=16` folding cost makes the
CD-02 bound vacuous in these finite cases; that failure is explicitly
retained in SOURCE_RECEIPT.json.

The common-history mixed-tail guard is much tighter than adding two
independent tails, yet **all 16 measured pair counts stayed the same**.
In these fixtures the counts are not an artifact of the older tail
padding. The midpoint-corrected H-family in ARITHMETIC_TRANSFER.md was
proved and calibrated on exact small models; this large-source run used
the uncorrected shared-spread guard. Do not report the H-family as run on
these large source shells.

## Reproduce and review

Run `source_probe.py --mode all --output SOURCE_RECEIPT.json`, then
`certificate_probe.py` from this directory. The pair counter is checked
against quadratic and separate bisect oracles on calibrated models and
source subsets. See VALIDATION.md for the independent source-level
verification, root gates, interrupted performance attempt, final executed
bytes, and the distinction between finite checks and paper proofs.

The infinite question remains whether a useful lower defect rate or
upper collision capacity bound holds on **every sufficiently late shell**
for the exact same source. This finite certificate does not establish it.
