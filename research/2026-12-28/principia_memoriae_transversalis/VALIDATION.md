# Validation and provenance

Pinned intake #1165 head
`3c90897bc85f5c1de16e27f3f30d3e207cf7a145` (stacked on #1164).
Read repository AGENTS.md and the preceding TALISMAN and EXTENSIONIS
proof packets. Authenticated partial mirror, not full Git worktree.
Compared local donor blob hashes for both navigation files, original
duck_bbp, joint entropy, Talisman overlap and extension implementations
and their three test modules to the pinned remote. Extensionis
checksums all matched. Direct git remote access again failed TLS
certificate validation (self-signed chain); no bypass. GitHub
connector used for delivery. No imported theorem bodies modified.

Python 3.12.16. Baseline: 33 inherited tests pass. Final: **41 local
tests pass** (8 new plus 33 inherited). The new tests calibrate:
- independent exact reduced-denominator pair counts vs lag ledger;
- order-lcm locator, one-port collision control, direct signed
  difference cubes and invalid chronology;
- arbitrary partition self-restored charge vs direct rational pair
  enumeration, singleton (zero nonself charge) and invalid weights;
- one-endpoint completed words vs independently computed source-tail
  enclosures, exact unwrapped carry and suffix threshold including
  synthetic positive seam/wrap/mutation;
- four-fiber likelihood ratios vs independent multiplicity counts,
  entropy chain and conditional-memory decomposition, shift-slope
  bound and charge comparison beyond original aperture;
- de Bruijn cycles and full literal-force wrong-entry control,
  historical conductor and perfect two-word histograms on controlled
  starts, whole-window remote-memory lower bound, corrupted force
  rejection; and constant-word remote-memory null control.

Fresh exact probe cases (conservative finite good-order selector;
not the asymptotic full bank):

| X | ports | starts | max deleted weight fraction (nonzero lag) | locator period | controlled periodic starts |
|---:|---:|---:|---:|---:|---:|
| 3072 | 22 | 1065 | 1/11 | 227046 | 256 |
| 6144 | 45 | 2149 | 1/15 | 916804 | 768 |
| 10240 | 68 | 3546 | 1/34 | 2521743 | 1280 |

Each finite locator uses two ports. These counts use positive
integer bit-length weights (the paper uses log p); relative
finite checks are exact. Prescribed M=16 in all three cases;
all finite completion thresholds there were zero, which is not
an infinite seam-absence claim. The positive seam/wrap behavior
was calibrated separately in the tests. Deeper d=12, k=1 is an
**off-schedule illustration** of remote memory; the comparison
uses an order-two cyclic de Bruijn word. Controlled starts cover
an integer number of periods; each two-digit context occurs with
exactly uniform multiplicity. The actual complete-word alphabet
at that off-schedule depth is much larger than the sample count,
so even the authentic finite-probe remote memory is large; no
statistical inference of a deficit at the prescribed scale follows.
The hostile lower bound is a mathematical consequence of the
controlled prefix, not of a fitted difference from the authentic
deep-memory diagnostic.

All source and comparison unwrapped rows, completion carries,
endpoint and word arrays are replayable and separately digested.
The probe's four-fiber count ratios are exact rationals prior
to descriptive logarithms. Original receipt and full replay
byte-identical. No floating digit certification or approximated
source forces.

Repository-wide provenance/observer/ordinal/full-suite/Lean/CI
gates were not certified in this authenticated partial mirror.
MT-01's classical PNT-AP input and good-order density are
inherited OT-07/SCE-06; all new bounds in the manuscript are
paper deductions under the declared quantifiers. MT-03 exhausts
a specified seam information channel; MT-05 falsifies a wider
entry-uniform remote-memory claim. MT-06/OT-08 remains open.
No π normality or physical identification claim.

Reproduce from full checkout:
```sh
python -m unittest discover -s tests -p 'test_talisman_memory.py' -v
PYTHONPATH=. python research/2026-12-28/principia_memoriae_transversalis/probe.py
sha256sum -c research/2026-12-28/principia_memoriae_transversalis/SHA256SUMS
```
