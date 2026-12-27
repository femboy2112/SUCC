# Validation receipt (2026-12-26)

Partial exact-blob mirror of PTX #1105, not a full checkout or CI.
Parent PTX executable and README checked against connector blob IDs;
PTX SHA256SUMS passed. Inherited source manifest checks ES/IS/RS/RX/PTX/PCP
matched 83/9/12/4/1/1 entries. Parent claim ledger reconstructed
append-only from prior exact mirror and RX/PTX entries, hash
de5fec49a1639342776432d3a666859a6c37eb46 verified before append.

From repo root:

    python research/2026-12-26/principia_convolutionis_pascalianae/probe.py
    python -m unittest discover -s tests -p 'test_principia_convolutionis_pascalianae.py'
    python -m unittest discover -s tests -p 'test_principia_*spectralis.py'
    python -m unittest discover -s tests -p 'test_principia_gammae_computationalis.py'
    python -m unittest discover -s tests -p 'test_principia_dissipationis_gammae.py'

New PCP 13/13 (initial 12/12, then integrated end-to-end test).
Inherited spectral 70/70, computational Gamma 11/11, dissipation
Gamma 5/5: 99 unique focused tests in total. Final probe regenerated
receipt.json byte for byte. Full repository tests and AGENTS'
provenance/foundations/ordinal scripts not run: partial mirror lacks
full tree and scripts. No CI claim.

Probe: every chronological word through 12 binary time steps (8191
including empty, 4096 at length 12), all cut sizes and rank
convolutions, exact replay of every mark; independent direct word
enumeration; balanced/left/right cuts on fresh length 4,8,13,21,32
words; exact seam overlap and alias; signed and fractional shape
folds with full signed cut terms, positive composition coarsening;
six actual normalized denominator Gamma cut probes including
signed, fractional and zero shapes, exact inverse and integer
stream/parenthesization checks; Hankel ranks through size 8 on
integer orders +/-1..4 and noninteger rational 1/2,3/2,-1/2;
mixed-residue interval recovery for every word through length 8 and
every allowable binary depth; actual masked port probes, both
recursive prime trees and all high quotients, no port at depth zero;
end-to-end declared multi-hot native Gamma, warped tree, mixed
same-source masked comparator and exact source replay
(1100 1010, source 115, terminal 37, C=157, depth 4, clock 92);
reference rank and exact first moments through length 12.

Controls: wrong seam quotient, dropping Gamma cut state, zero total
shape signed cancellation, invalid binary/ternary interval, zero
ternary aperture, noninteger stationary-state request rejected,
actual unweighted critical arithmetic moment. No independence claim
for shared source implementations. The finite tests do not establish
the universal identities; scoped proofs in README do, and the
finite tests cover regressions. No proof of selected source laws.
