# Validation

Run from the repository root (Python ≥ 3.10, standard library only):

```sh
python -m unittest tests/test_principia_scalae.py -v      # 15 tests
python research/2026-12-25/principia_scalae/probe.py | diff - research/2026-12-25/principia_scalae/RESULTS.json
```

## What is checked, and how independently

| Claim | Check | Independence |
|---|---|---|
| LK-01 | Every modulus `m≤64` coprime to `b∈{2,10,16}`, every unit `a`, every twist `c`, every length `ℓ≤2τ+1`. Largest complete ratio `|T|/√m = 1.000000`; largest incomplete ratio to the bound `0.6`. Holdout bases `3, 7` to `m≤50` in the tests | Orders are recomputed by brute force for `b∈{2,3,7,16}`, `m<200`; the sums are direct evaluations, not the proof's identity |
| LK-01(c) | `ord_{D/g}(b)·g ≥ ord_D(b)` for every divisor `g` of every `D<400`, `b∈{2,16}` | Exhaustive |
| LK-02 | `rational_phase(n)+tail(n) ≡ 16^nα (mod 1)` as exact fractions for 398 ticks of the ternary lane and for a signed bank `7, 11, 13` | Direct product `α·16^n` against the block recursion |
| LK-03 | `|block sum| ≤ bound` on the ternary lane (`h∈{1,2,3,5,9,16,27}`, up to six blocks, `N=597872`) and on a base-2 bank `3, 5, 7, 11` | The bound is evaluated from orders; the sum from the orbit |
| LK-04 | `D_k=9^k`, `τ_k=3^{2k-1}`, gap `=3τ_k`; full-lap sums below `10^{-6}τ_k` for `h∈{1,2,5,3^{2k-2}}`; orbit of 16 modulo 81 equals `1+3Z`; `h=27` at modulus 81 gives modulus 27 | Exact integer facts plus one floating evaluation |
| LK-05 | Exact `D_k`, `τ_k` for `k≤4` by integer factorization | Finite observation |
| LK-06 | Exact `den(U_n)` for `n≤240`; odd; `log den/n` | Exact fractions |
| LK-07 | Exact innovation identity for four seeds | Exact fractions |

Floating point enters only the complex exponential sums; each comparison with a proved bound
carries slack `10^{-7}` and the receipt rounds those values to six decimals. These are
numerical checks of proved inequalities and finite observations. They are not proofs, and
the proofs in LADDER.md do not depend on them.

## Hostile and mutation controls

- Non-unit frequency at `m=57`, `b=2`, `a=19`: complete sum `9 > √57`. LK-01(a) needs units.
- Order-2 conductor `255`: mean orbit sum `0.983` over 4000 ticks. Sparsity alone fails.
- Resonant harmonic `h=3^{2k-1}`: the full-lap sum has full modulus. The exact-lap
  statement is sharp.
- Shifted kick time on the ternary lane changes the block states.

## Repository gates run on this branch

Recorded in the pull request description with their return codes. The full 1,160-file suite
was not rerun; this packet adds one test file and touches no existing file.

## Independent replays of main, made before writing the packet

BBP completion identity and tail bound at `n=1,5,50,200` to 150 digits; TR-01 zero section
`U_n ≡ (2(n mod 2)-n) (mod 16)` in `Z_2` for `n≤200`; primitive tent kernel against its
`sinc²` expansion on a 40-point cloud; the SP3 constant `12-16 log 2`. Fresh code, not the
donor probes. These are finite replays of proved statements.

## Sources read for attribution

- D. H. Bailey and R. E. Crandall, *Random generators and normal numbers*, Experimental
  Mathematics 11 (2002) 527–546: Theorem 4.8 (hypothesis `γ>1/2`), Corollary 4.9, Lemma 4.5
  (Korobov/Niederreiter bound). Read through an automated extraction of the
  [journal PDF](https://emis.univie.ac.at/journals/EM/expmath/volumes/11/11.4/pp527_546.pdf);
  the exact constant in Lemma 4.5 was garbled there and is not used.
- *Exponential sums over small subgroups, revisited*,
  [arXiv:2401.04756](https://arxiv.org/abs/2401.04756), for the statement of
  Bourgain–Glibichuk–Konyagin (its Theorem 1.1, read through an automated extraction).
  Used only as a pointer in rung S3.
- The Korobov and Postnikov–Gallagher pointer in rung S2 is unverified.

## Second layer: descent certificate (added after POLI POLORUM)

```sh
python -m unittest tests/test_principia_scalae_descent.py -v     # 10 tests
python research/2026-12-25/principia_scalae/descent.py | diff - research/2026-12-25/principia_scalae/DESCENT_RESULTS.json
python -m unittest tests/test_principia_poli_polorum.py -v       # 11 donor tests, unchanged
```

| Claim | Check | Independence |
|---|---|---|
| LK-08 | For moduli `3^16`, `5^12`, `3^16` in base 10 and `7^10` in base 8, **every** triple `(g,H,r)` accepted by (C_r) with `r≤3`, `H<60` is compared with the directly summed maximum over all prefixes and three numerators | The certificate never sees the orbit; the maximum never sees the certificate |
| LK-08 | Seven instances up to `3^24` (window 531,441): certified value against direct maximum | Same |
| LK-08 | One-step correlations at `(3,16,e=16,x=8,g=6,H=3)` and `(5,16,12,6,4,4)`: measured `≤1/H` | Tests the bottom hypothesis of the recursion directly |
| LK-08 | `v_p(b^{sp^g}-1)=c+g+v_p(s)` and `ord_{p^m}(b)=p^{m-c}`: 803 exact cases over five `(p,b)` pairs | Big-integer arithmetic |
| LK-09 | The proof's `(k,g,r)` passes (C_r) and the displayed bound for 1,497 consecutive `j`, three large `j`, four harmonic defects | Evaluates the hypothesis, not the conclusion |
| LK-10 | Complete factorization of `den(U_n)` at `n=120,240,480`; `p^a≤8n` for every prime power; removable part for every lag `≤4n` | Exact integers; logs only for the shares |

The inequality is evaluated in double precision in log space with a `10^{-6}` safety margin;
the largest exponent in the receipt is below `3·10^7`, where rounding error is below
`10^{-8}`. Values quoted at moduli such as `3^4096` are consequences of the proved
inequality LK-08, not measurements.

**Adjudication of the donor layer.** `tests/test_principia_poli_polorum.py` passes and
`poli_polorum_probe.py` reproduces `POLI_POLORUM_RESULTS.json` byte for byte in this
checkout. Commit `f2f0efb1` failed CI on Python 3.10 and 3.13; locally
`python scripts/build_math_memory.py --check` returned 1 on that commit (generated catalog
not refreshed). This commit refreshes the catalog and regenerates `SHA256SUMS` for the
whole packet directory.

## Third layer: the coin ensemble (added after LATITUDINIS PRIMARIAE)

```sh
python -m unittest tests/test_principia_scalae_sortes.py -v      # 15 tests
python research/2026-12-25/principia_scalae/sortes.py | diff - research/2026-12-25/principia_scalae/SORTES_RESULTS.json
python -m unittest tests/test_principia_latitudinis_primariae.py -v   # donor tests, unchanged
```

| Claim | Check | Independence |
|---|---|---|
| LK-11 | Both sides computed by full enumeration of every coin pattern with exact fractions: 10 cases in the receipt, 9 in the tests, laws `{0,1}`, `{-1,1}`, `{0,3}`; agreement to `10^{-12}` | Left side enumerates `2^m` histories; right side enumerates `2^n` states and multiplies closed-form factors |
| LK-11 | Mutation: making later coins copies of earlier ones breaks the identity by `3.9·10^{-4}` | Shows independence is used |
| LK-12 | `-r'(x)∈[240/(s+5)³,240/s³]` as exact fractions at five `x`; `|Φ'|B³/16^{i*}` inside the proved interval for three coefficient patterns on shells `3000, 5·10⁴, 10⁶`; window hypothesis for every dyadic shell `2^{10}…2^{399}` | Exact four-pole derivative, not the integral representation |
| LK-12 | Chirp sums on shells `2^{12}, 2^{14}, 6000` below the proved bound; shell means of the majorant product within `0.03` above `(3/4)^s` | Direct summation with exactly reduced phases |
| LK-13/15 | Hex digits of seven members to 12,000 places by exact integer arithmetic; the all-kept member reproduces `3243f6a8885a308d313198a2e03707344a409382` | Digits come from big-integer division, not from the recurrence |
| LK-15(c) | `π_A+π_{A^c}` equals the full partial sum as exact rationals | Exact |
| LK-15(d) | Complete factorization of `den(U_n)` for a member at `n=120,240` | Exact |

Coins are SHA-256 bits of `(label, n)`: deterministic and platform independent. The digit
statistics are finite observations and are not evidence for any limit. The almost-sure
statements LK-13 and LK-14 rest on the proofs in SORTES.md alone.

**Adjudication of the donor layer.** `tests/test_principia_latitudinis_primariae.py` passes
and `latitudinis_probe.py` reproduces its receipt in this checkout.
