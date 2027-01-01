# Validation and reproducibility

Exact additive child of #1238, b5b8dea0a3291fed7c741e1562a118f10692a16c.
Pinned parent source blob checks in SOURCE_BLOBS.txt.
Tags 58/59 are packet-local natural occurrence addresses, not
globally reserved. All prior source records preserved.

From repository root (Python 3.12.16):

    PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'
    PYTHONPATH=. python scripts/observer_foundations_probe.py
    PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
    d=research/2026-12-31/principia_convergentiae_ternariae
    PYTHONPATH=. python "$d/probe.py" | cmp - "$d/RECEIPT.json"
    PYTHONPATH=. python "$d/probe.py" graph 32 | cmp - "$d/CAP_GRAPH_32.json"
    for pair in "27 41" "871 65"; do
      read x n <<< "$pair"
      for part in states chain; do
        PYTHONPATH=. python "$d/probe.py" ledger "$x" "$n" "$part" |
          cmp - "$d/LEDGER_${x}_${part}.json"
      done
    done
    sha256sum -c "$d/SHA256SUMS"

64 inherited tests passed before changes. 71 local test methods
passed after (7 new, 64 inherited). Both observer probes passed.
Full archive provenance verification attempted, blocked by absent
provenance/IMPORT_MANIFEST.json in the sparse pinned workspace;
no assertion of full repository archive/CI or formal kernel checks.

New controls:
- Complete 128×10×3 microclock grid (even and odd sources,
  horizons 0,1,2,3,7,8,9,15,16,19 and widths 1,3,8)
  matched independent direct microclock reference only after
  constructing the source-only carrier prefix. Five long-prefix
  restriction and concatenation controls, including 2^80+1.
- 68 odd origins (64 through 127 plus 257,871,1023,2^64−1),
  four n values each, native GO word, states, pressure, q and
  raw purchases. n=0 is a root-independent identity control.
- First-hit static IT comparison for 1,3,7,27,871;
  ternary target atom iff source q=0, with nonterminal
  exhaustion witness; exact phaseful forms and all raw Gamma
  fields in LEDGER files.
- Four complete local cap root-template grids with aliases;
  ten nonterminal families with repeated root letter.
- Five entire cap graphs K=1,4,16,64,256 checked against
  independently executed native arrows and primitive pair
  values; synthetic graph mutation distinguishes non-root
  cycle, cap exit, root. Synthetic edge case is not a
  real Collatz cycle.
- Exact primitive product for both residuals at all 42
  states of 27, four-residual endpoint pair maxima through all
  41 rows (four residuals, each three-place product).
- Naive K=x² and source-exhaustion falsifiers; 27 exits
  cap 729 and attains root at cap 1025.

Constructor imports only fractions and the verified parent
stdlib-only IT table/form module. It neither invokes a native
forward arrow nor obtains a stopping time as construction input.
It accepts a prescribed finite observation count n; the n=41
and n=65 receipt inputs deliberately probe previously known
terminal certificates, not discovery of their stopping horizons.
Static table decoding is algebraically equivalent to parity
dynamics, not an independent dynamical proof. Native validation
calls are confined to tests. The complete finite cap graph at
K=32 has every edge, carry, and outcome serialized; other cap
graphs in the summary are regenerated from the exact complete
enumeration (not samples). All state forms, real/adic residuals,
windows, rank drive, native budgets and primitive rails of
27/871 are serialized. No discarded nonzero carry.

Direct Git transport had previously failed TLS verification.
Authorized repository connector used to extend the exact
parent Git tree; no disabling TLS. No parent source edits.
