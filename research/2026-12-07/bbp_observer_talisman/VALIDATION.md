# Checks and claim boundaries

The research base is the mixed-history branch at `b26a649be9081c8541bcc6ad5847176cb749a3c7`, the head of draft #744 when this experiment was designed. All additions are under this research directory. The following commands, run at the repository root with Python 3.12, write disposable copies of the receipts. The three focused programs require only the standard library and the repository's existing exact forcing code.

~~~bash
d=research/2026-12-07/bbp_observer_talisman
for probe in compass withdrawal nibble
do
  python "$d/${probe}_probe.py" > "/tmp/bbp-talisman-${probe}.json" &&
    cmp "$d/${probe}_receipt.json" "/tmp/bbp-talisman-${probe}.json" || exit 1
done
~~~

## Results on the actual source

The [compass receipt](compass_receipt.json) contains exact rational lengths for each multiplicity, sufficient to recover each shell's information ledger independently. Each start's occupancy sweep had mass one and agreed exactly with a direct pairwise tent calculation. Every tested address bracket enclosed both the true and discrete energies and nested under refinement. Logarithms in the following table are descriptive decimal evaluations, rounded to six places. The four-bit identity was also checked symbolically using rational coefficients of prime logarithms.

| Shell start | Offsets | Tent energy | Information about offset, bits | Departure from uniform, bits |
|---:|---:|---:|---:|---:|
| 19 | 8 | 2.637270 | 2.688574 | 1.311426 |
| 19 | 16 | 1.728964 | 3.341047 | 0.658953 |
| 61 | 8 | 2.803649 | 2.619229 | 1.380771 |
| 61 | 16 | 1.946851 | 3.203469 | 0.796531 |
| 127 | 8 | 2.888414 | 2.580884 | 1.419116 |
| 127 | 16 | 1.925382 | 3.205044 | 0.794956 |

The new experiment used 414 chronological windows, with 1,656 address brackets across four depths. The locked and balanced sixteen-offset controls gave (energy, offset bits, deficit bits) of (16,0,4) and (1,4,0). The moving-lock control dropped from energy 16 to 1 when the clock was hidden. The nonmonotone finite measurements receive no asymptotic interpretation.

The [withdrawal receipt](withdrawal_receipt.json) records five fixed cut queries, four adaptive queries and a separately labelled four-query complementary-path check. A frozen 36-term BBP bracket agreed with an independent Machin enclosure. It correctly returned unresolved on the clock-96 query. A one-anchor raw-return model also predicted 32 out of 32 subsequent exact rational phases. Removing the signed forcing changed all 32 phases and 29 of their 32 nibbles. A second, finite-precision walker chose each next question from its previous answer. Across 64 ticks it answered 46 queries from memory and issued 18 current-only sensor reads. Separate unwrapped replay verified every answer and every acquired address. These routes share rational arithmetic; the Machin formula checks the cut source through a different series.

The [matching certificate](ACCESS.md) checks a size-28 matching, a deficiency-four Hall cut and all 496 eligible pair decisions on the same 32 authentic clocks. It uses a rigorous tail guard for the completed phase. The [nibble receipt](nibble_receipt.json) retains all 16 bin counts for each of five predeclared shells, covering 46,315 clock observations, plus 128 separate exact-Fraction calibration clocks. All classifications cleared the enclosure tests.

## Mathematical verdict

| Claim | Scope and status |
|---|---|
| Raw port transport, finite conditional information balance, dual residual, finite-address enclosure | Paper deductions on the specified source or finite experiment, with exact implementation controls |
| Finite address and growing-radius criteria for normality | Paper equivalences under their stated source, action and limit assumptions. Sufficiency is conditional on source-statistical bounds |
| Learning queries on withdrawing the instrument | Pointwise on finite families under cofinal refinement. Exact held-out predictions observed on the declared finite trials |
| Universal eventual classification from cut replies, or simultaneous pairing from one witness per site | Refuted on the specified rival classes by an explicit diagonal construction and a finite dual certificate |
| Uniform arithmetic prevalence of true middle nibbles; signed occupation bound at every resolution | Open. The exact original forcing must control these frequencies on all sufficiently late shells |

Repository checks and any execution-environment limitations are reported on the draft pull request. No Lean formalization of these paper deductions was attempted.
