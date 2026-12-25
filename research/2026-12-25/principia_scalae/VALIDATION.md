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
