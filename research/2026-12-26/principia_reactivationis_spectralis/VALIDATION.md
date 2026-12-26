# Validation receipt (2026-12-26)

Executed on a partial exact-blob mirror of parent #1098 (not a
complete checkout or CI), plus three sibling executable snapshots.
All four direct executable blob IDs matched; inherited ES/IS/RS
manifests matched 83/9/12 entries respectively. Parent ledger Git
blob 01a9f8335b446ba2e1df7dffd8935f673a1b6415 verified before append.

Commands from repository root:

    python research/2026-12-26/principia_reactivationis_spectralis/probe.py
    python -m unittest discover -s tests -p 'test_principia_*spectralis.py'
    python -m unittest discover -s tests -p 'test_principia_gammae_computationalis.py'
    python -m unittest discover -s tests -p 'test_principia_dissipationis_gammae.py'

Observed: parent RS baseline 16/16; new RX 12/12; combined spectral
57/57, computational Gamma 11/11, dissipation Gamma 5/5 (73 total,
not counting repeated parent or RX runs). Exact probe regenerated
receipt.json byte for byte. Probe records representative cylinders,
all 1,364 code strings through five blocks (two distinct integer
lifts each, plus independent shortened-parity path), full residue
exhaust for ranks 2/4/6/8/10 (counts 3/10/33/109/360), 1,028 actual
four-step blocks at seeds 1..257 (132 marked hits; NOT a density
estimate), all 16 flags, disjoint unit ports, rankless alias,
fractional/signed Gamma orders, mixed rational holdout, fixed-origin
amplification and terminal-cell ablation, actual sibling rails and
source-masked ports K=2/4/6. Test mutation of scalar residual rejects.
Full returned API records raw source/mixer/decoder tapes; receipt
summarizes selected probes and retains complete small journals.

Proofs and exact scopes in README. No exhaustive repository test,
no CI assertion, no experimental support for a universal selected
BBP cancellation or universal Collatz termination. Dependencies
shared with donor implementations; independent shortened parity
recurrence and integer lift checks are method contrasts, not blind
independent witnesses.
