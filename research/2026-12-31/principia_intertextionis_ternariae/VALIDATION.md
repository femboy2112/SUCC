# Validation and provenance

Exact additive child of #1236, 54289b559ad756175ef29a984abbe7fcb75b71eb.
Parent files pinned in SOURCE_BLOBS.txt by verified Git blob SHA.
Packet-local natural occurrence tags 56,57, not globally reserved.
All parent records retained, ledger append only.

From the repository root (Python 3.12.16):

    PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'
    PYTHONPATH=. python scripts/observer_foundations_probe.py
    PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
    d=research/2026-12-31/principia_intertextionis_ternariae
    PYTHONPATH=. python "$d/probe.py" > /tmp/it.json
    cmp /tmp/it.json "$d/RECEIPT.json"
    for x in 27 871; do
      for s in chain states; do
        PYTHONPATH=. python "$d/probe.py" "$x" "$s" > /tmp/it-$x-$s.json
        cmp /tmp/it-$x-$s.json "$d/AIRGAP_${x}_${s}.json"
      done
    done
    sha256sum -c "$d/SHA256SUMS"

64 local test methods passed (6 new, 58 inherited).
Both observer probes passed. Six new tests include 2,460
rational cylinder+atom form cases (15×41×4, two selectors each)
checked by independent exact box convolution from GO;
all units modulo 3^k for k=1..6, invalid nonunit controls;
all window residues for widths 1..8; arbitrary finite exponent
subsets including empty and shifted schedules for widths 1..8,
window sizes 1/3/8 and complete tiny membership/absence spectra;
finite terminal catalog grid n=1..6, A=n+3..14, positive odd
origins ≤49 plus all realized catalogue atoms, modes pure/2/4
and exact expected absence/word. Cohort 32 odd origins ≤63
tested against CB static certificate and native GO budget tape
only after candidate construction; additional 871 native
state comparison after successful selection. Mutants include
same-cylinder different atom, wrong final carry, exponent
reversal, insufficient horizon and node caps. Isolated
subprocess test checks stdlib-only imports and exact word;
all receipt constructions were subprocesses in fresh temp
directories using -I -S. This is logical isolation, not
a claimed OS-level network sandbox.

Fixed comparison: cap 5000 nodes per candidate; horizon 45
for 27,31,41,97, 70 for 871. Coupled mode selects four
ternary rows where available, then uses window width 8.
Total visited nodes over candidates (not equal CPU work):

| x | pure result/nodes | joined result/nodes | joined (n,A) |
|---|---|---|---|
| 27 | unresolved / 38441 | found / 2482 | (41,70) |
| 31 | found / 21951 | found / 2051 | (39,67) |
| 41 | unresolved / 42834 | found / 2463 | (40,69) |
| 97 | unresolved / 42938 | found / 4028 | (43,75) |
| 871 | unresolved / 137093 | found / 35525 | (65,113) |

No forward valuation or orbit invoked by the standalone constructor.
The low table is valuation-equivalent in information content to the
CB low decoder; this is a coupled static search, not independent
evidence for termination. All positive coefficients are exact;
unresolved does not mean absent. Deterministic receipts contain
source-only candidate bands, result of every attempted candidate,
the full chosen chain and local phases, high carry and join windows,
and all prefix/suffix states, rank, purchase and primitive budget.
The form data are exact rational strings, not sampled integrals.
Dyadic box data from GO can be reconstructed exactly from retained
prefix P,H,C and origin; existing parent dyadic forms unchanged.

Full archive provenance verifier was run but blocked: sparse mirror
does not include provenance/IMPORT_MANIFEST.json. No claim of
full repository/hosted CI or Lean kernel verification.
Direct Git transport previously failed TLS verification; authorized
GitHub connector used without disabling TLS to preserve parent tree.
