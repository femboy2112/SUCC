# Validation, provenance and boundaries

Parent #796 2df7178a857336c7b2db37b54d50045b1ad94bcf, tree bb35fcd7f18c5627de09e8464f10a949b339f5ac. Main a050f794e65363fd52d619068240e853390bd98a at inspection. Read-only #793, #791, #790, #783 and #781, with exact pins in the derivations. Other live parallel drafts #794/#797/#798/#799 were inspected at PR-summary level; not silently included. October/November positive moment/Krylov/Laguerre/orthogonal seam and December knowledge volume, delayed replay, temporal resonance and signed first-return memory donors credited. No changes to existing source, frozen archive or canonical ledgers. This is an additive branch, not a merge.

## Actual executed local replay

Initial larger Python attempt (through B=4096) timed out after the tool's 120-second cap with no receipt. It is NOT counted as a pass. Reduced final Fraction/NumPy/SciPy probe through B=256 executed successfully with capped alias scans. The exact executed script and raw receipt are in replay.tar.gz. Git blob 94ea91e271c31096e6ad58aca4b1fadae1ddaec7 verified equal to locally computed git hash-object. SHA-256:
    e5b248a4175712ba089d17fc4f78f8cb391728a588609c6a75ac8e133242b1f2 probe.py
    9c336f75069137d1a37faa02fc28d7fa949485862b82ba2e17d151d495ed8f1d receipt.json
    d8180c14f9664a8c813df2bf1b37c2230244238996d46239c0d28dfa515da2f7 replay.tar.gz
Local script blob bd5bb602e1ab0b2ce450fed908ad7a551c8105f5; receipt blob 5906dbbb953b465cfcf686f8a0a0c14658a38802 (local computed identities). Replay:
    mkdir -p /tmp/succ-reverb
    tar -xzf replay.tar.gz -C /tmp/succ-reverb
    cd /tmp/succ-reverb
    OPENBLAS_NUM_THREADS=1 python probe.py
Requires Python, NumPy, SciPy. Archive uses fixed timestamp, owner/group zero. No local checkout of the full repository.

Exact Python assertions: 150 raw/difference Gram basis identities, 30 innovation pivot scalings, 12 positive transfer Gram tests; 2720 exhaustive finite fourth-root phase energy inequalities and 2720 Gamma transport comparisons, 10880 finite partition/energy aperture bounds (all, singleton, parity, split), 108 exact Laplace integrals of Laguerre modes, 513 original source transitions, 2 exact old-charge terminal denominator/primary/binary screen and zero interior block controls, 960 exact shifted coset-label memberships. Six scaled Ritz spectra n=1,8,32,128,512,2048 and 16 actual/alias phase diagnostics at B=64,256 for h=1,7, k=1,2; two Gauss-Laguerre quadrature orders compared, normalized modal sums and rigorous analytic truncation bounds checked in floating arithmetic. These are diagnostics, NOT interval certificates or infinite normality evidence. The source recurrence and alias/coset decisions are exact. At n=2048 the scaled innovation ratios to r!(r+1)! for r=0..4 are approximately [1,.9976877,.9924724,.9844030,.9735527]; the scaled Ritz roots are [0.6157742,2.1078947,4.5969699,8.3660949,14.1838782] compared with L_5^1 roots [0.6170309,2.1129660,4.6108332,8.3990670,14.2601031]. The proof does not fit those values.

Selected and hostile comparison, k=1,h=1 (rounded floating):
| B | phase history | abs(W) | E^B (early) | E^2B (full) |
|---:|---|---:|---:|---:|
|64|actual|0.092182945|0.0070545444|0.0051680480|
|64|zero-word alias|0.999917732|0.0070545444|0.3384172146|
|256|actual|0.031808014|0.00174302745|0.00081062542|
|256|zero-word alias|0.999981198|0.00174302745|0.33460283250|

At B=256 early C_B=1/256, mid C_(3B/2)=0.251953125, full C_(2B)=1. The early equality is exact because all early cosets are singleton; display values are quadrature. The all-zero alias uses a changed seed active from B onward and preserves the declared terminal screen. It is NOT a nonnormality claim about the actual pi source. Full actual energy is finite small, not proven to converge. Twelve reference modes reproduce the gamma energy to the displayed numerical precision at these shells; analytic upper tail for k=1,r=12 is 2.1696090698242188e-5 (and an additional finite Gamma transport cost C_1/B). Both early suppression and full alias persistence are retained.

## Executed separate JS exact path replay

    node seam_probe.js
Exact rational function evaluated directly in the tool runtime, exact source and raw receipt stored in Git blobs ddafee07fc324ae212be8b61d8d7c945789b1906 and 84dc1621b9a6f780f8ffe93db2fcc85c111e7258. 400 strict moment-ratio checks, 516 exact commutator entries, 3308 termwise signed contributions, 516 exact ordered product checks, 20 strict positive path defect LDL tests and 20 lower-Loewner LDL tests, B=2,3,4,6,8 and multiple distinct dwell orders. The independent exact implementation is of path matrices, not an independent referee. Floating scaled Hilbert-Schmidt diagnostics B=16..256: B||[K0,K1]||_HS approximately .03110266 at 16 and .02795354 at 256; ||[K0,K_B]||_HS approximately .00786625 and .00649482. Limits proved by uniform kernel convergence, not these values.

## Claim ledger and scope

RE-01 classical source moment positivity and compressed transfer, inherited plus explicit operational interpretation; RE-02 late-clock innovation and Ritz asymptotics new paper deduction at fixed rank; RE-03/04 genuine ordered source seam algebra and norm scales proved in declared model; RE-05 exact two-sided energy bound and fixed-k normality equivalence; RE-06 exact access firewall and conditional robust passage from the pinned source verifier; RE-07 explicit Gamma transport and finite mode-tail theorem; RE-08 new weighted vector reduction using inherited TA-05 and HO-08 analytic estimates. The latter estimates are not independently reproved or tested exhaustively in this packet. Actual selected I_ell upper bound remains OPEN.

Decisions: chosen spectral Mellin carrier, contraction L, hidden dwell M, repeated-return composition, scaled positive observable, local coset pinching, phase-tagged branch and Laguerre mode decomposition. These are declared instruments, not uniquely forced physical dynamics. Shared provenance is not independent evidence; only the signed, authenticated history can discriminate the literal source from same-forcing aliases. Finite moment consistency is not unrestricted latent-causal identification. No physical energy, ER=EPR, tunneling, area law, speedup, RH, or pi-normality proof. Full root unittest, provenance verifier, Lean, CI and independent blind referee not performed here; no claim of passing them. Next gate is RE-CURRENT's actual selected signed upper bound while preserving all chronological boundary information.
