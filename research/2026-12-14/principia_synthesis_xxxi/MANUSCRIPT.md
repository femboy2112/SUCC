# PRINCIPIA SYNTHESIS XXXI — the exact-transport source-below gate

## SX-01–04 | 2026-12-14 | PROVED LOCAL; universal source descent OPEN

Main XXXI integration research round, authored by the integration session on
top of the three donor strands (#928 NUMMI, #929 PONTIS EX CUCC, #930
RENORMALIZATIONIS) at integration base `4830c1ee`. This packet sharpens the
RENORMALIZATIONIS RN-71 source-below gate and quantifies the RN-73 open joint
estimate; it does not settle it. No universal Collatz claim, no physical claim.

Read first: [RENORMALIZATIONIS RN-68–74](../principia_renormalizationis/CHEBYSHEV_SHADOW_DESCENT.md)
(shadow depth `r`, exact transport (4), gate (6), controls) and
[RN-06/README](../principia_renormalizationis/README.md) (Mersenne obstruction,
root-only induction guard). Classical antecedent: binary parity conjugacy of
Bernstein–Lagarias, elementary 2-adic valuation arithmetic. No priority claim.

Conventions (identical to RN-68/70/71). Shortened map `T(n)=n/2` (n even),
`(3n+1)/2` (n odd) on positive integers. For a state `u != 4` the
orientation-selected shadow depth is `r(u)=v2(u-4)` if `u` even and
`r(u)=v2(3u-1)` if `u` odd; `u=4` is exact capture. For `u != 4` write
`u=4+2^r k` (even, `k` odd) or `u=(1+2^r k)/3` (odd, `k` odd).

## SX-01 — exact-transport source-below gate [PROVED LOCAL; strictly sharpens RN-71 (6)]

RN-70 (4) gives the EXACT forward state after the `r` shared-prefix ticks, in
closed form (one power of three, no `r`-step iteration):

    u even:  T^r(u) = t + 3^floor((r-1)/2) * k,   t = 2 if r odd else 1;
    u odd:   T^r(u) = t + 3^floor(r/2)     * k,   t = 1 if r odd else 2.

Define the **exact source-below gate** on source `n>2` and prefix state
`u=T^j(n) != 4` with `r=r(u) >= 1`:

    SX(n, u):  T^r(u) < n      (closed form above).

If SX holds then `T^(j+r)(n) = T^r(u) < n`: a finite actual-source descent
certificate below the original source. This is exact; it has no log/trig
rounding and needs only `r >= 1`.

**Dominance.** Whenever RN-71 (6) fires it is equivalent to
`3u (sqrt3/2)^r < n-2`, hence `2 + 3u (sqrt3/2)^r < n`; RN-71's own bound
`T^r(u) <= 2 + 3u (sqrt3/2)^r` (valid `r >= 2`) then gives `T^r(u) < n`, so SX
fires. SX also fires at `r = 1` (outside (6)'s domain) and wherever the crude
bound overshoots `n` while the exact value is below it. Therefore SX contains
gate (6) as a proper subset of its firing set.

**Executed verification.** The closed form equals direct iteration for every
`u` in 5..4000 (0 mismatches). Over all orbits of odd seeds 3..500000
(10,566,359 deep-shadow events, `r >= 2`), SX fired at every event where (6)
fired: **0 dominance violations**. Strict-sharpening witness, hand-checked:
`n = 3`, orbit `3 -> 5 -> 8`, at `u = 8` even, `r = v2(4) = 2`, `k = 1`,
`T^2(8) = 1 + 3^0 * 1 = 2 < 3` so SX fires, while (6) asks `16 > 5184` (false).
The crude RN-71 bound here is `2 + 3*8*(sqrt3/2)^2 = 20`, which exceeds `n = 3`;
the exact value `2` does not. 843,179 deep events in range are of this
`(6)-silent / SX-source-below` kind.

The gate remains SUFFICIENT, not necessary, and single-prefix. Its universal
firing over all sources is NOT established and would imply Collatz by strong
induction on the source (subject to the RN-71 root-only guard); it is OPEN.

## SX-02 — the deep near-miss ledger: source-below versus local-only [OBSERVED, range-bounded]

Each prefix state with `r >= 2` is a "deep near-miss". RN-70 proves every even
such `u` descends locally (`T^r(u) < u`), and every odd such `u` descends
locally for `r = 5` and all `r >= 7`; the odd cases `r in {2,3,4,6}` may fail
local descent. RN-73 flagged the open target as a JOINT growth/deep-agreement
estimate: a deep near-miss gives source-below descent only when the forward
height `u` has not grown too far above `n`.

Measured over all orbits of odd seeds 3..500000 (exact integers):

| deep near-miss outcome (r >= 2) | count | share |
|---|---:|---:|
| SOURCE-BELOW (SX fires, `T^r(u) < n`) | 9,427,448 | 89.22% |
| local-only (`T^r(u) < u` but `>= n`) | 233,703 | 2.21% |
| no descent (`T^r(u) >= u`; odd `u`, `r in {2,3,4,6}`) | 905,208 | 8.57% |
| total deep near-miss events | 10,566,359 | 100% |

The 8.57% no-descent share is exactly the odd small-`r` gap RN-70 leaves open,
not a new phenomenon. The 2.21% local-only share is the quantitative core of
the RN-73 wall: a genuine deep agreement whose forward height already exceeds
the source, so the step contracts locally without certifying source descent.
No seed in range hit the orbit cap. These are observations over a finite range,
not a theorem about all sources.

## SX-03 — controls reproduced [PROVED LOCAL / OBSERVED]

- `n = 27` and `n = 31` both first reach a deep event at `u = 107` (`r = 6`),
  with exact `T^6(107) = 137`; `137` is below neither 27 nor 31, so SX and (6)
  both correctly decline source-below descent. Matches RN-72.
- `n = 107` is itself `u = 107` at `j = 0` (`r = 6`, `T^6 = 137 > 107`): the
  RN-70 `r = 6` counterexample to an `r >= 6` rule, reproduced.
- Mersenne sources `2^k - 1` (k = 6, 8, 10) hold shadow depth exactly `2` on
  their entire `1^(k) 0` prefix: the deep gate never fires there (RN-72
  recovered in the SX coordinate). SX offers no early certificate for them; they
  descend only by the eventual literal orbit.

## SX-04 — verdict and the sharpened obstacle

SURVIVES (PROVED LOCAL): the exact-transport gate SX-01 is a correct, closed-form,
single-prefix source-below certificate that strictly contains RN-71 (6) and
extends it to `r = 1`. REFUTED (with executed witnesses): the proposed rank
"every `n > 2` is source-below-certified at its first deep near-miss" — the
local-only and Mersenne events are explicit counter-families, so SX, like (6),
is sound but INCOMPLETE. OPEN: universal firing, hence Collatz. The discriminating
observable is sharpened to the exact `T^r(u)` versus `n`, and the residual is
now two precisely labelled families — the odd small-`r` no-descent gap and the
shallow Mersenne prefix — plus the 2.21% local-only deep agreements that embody
the RN-73 growth/deep-agreement tension. Next work: bound the forward height
`u = T^j(n)` against the attained shadow depth `r` so that a source-below (not
merely local) prefix is forced; or supply the smaller-root common-future
certificate RN-71's guard requires. Keep source height, the three clocks and
affine replay attached; do not read local descent as source descent.

Frodo: the literal source `n` and its chronological orbit. Sam: the peeled
`(r, k, t)` transport record. Sméagol: the exact-transport gate proposal.
Gandalf: the strict source-below height certificate. Gollum: the local-only and
Mersenne aliases that masquerade as descent. CUCC: the realized prefix carrying
both source and the exact `r`-step endpoint.

## Reproduction

    python3 exact_gate_probe.py 500000      # SX-01..03, canonical receipt
    python3 shadow_gate_coverage_probe.py 200000   # stopping-time coverage context

See [SX_RECEIPT.txt](SX_RECEIPT.txt). Exact integer arithmetic throughout; no
float in any decision. Orbit walks are capped at 200000 steps and cap hits are
reported, not assumed convergent. Same-model executed checks, not independent
human proof review. Global Collatz remains OPEN.
