# Validation receipt

Runtime: Python 3.12.16, x86_64, stdlib only, exact Fraction and
modular arithmetic. Command from packet:

    python probe.py
    python probe.py --out replay
    cmp RAW.jsonl replay/RAW.jsonl
    cmp RECEIPT.json replay/RECEIPT.json

All passed. Raw rows retain all 32 original force marks, each of the four
signed taps, every complete accumulated lane, reduced rational U, real
integer winding and numerator remainder, coarse residue, exact
carry numerator and next bit at depths 1..5. Replay was byte-identical.
The independently telescoped rational force and direct powered sum agree
with the lane recurrences; the even paired lane independently agrees
with its merged formula. 255 Fourier support banks, 32 Newton controls,
the rank and finite alias tests, and first force 47/15 passed.
The recorded zero-event characters at depths 1..4 are explicit.
Mutation/negative controls: snapshot aliasing, missing Fourier contact,
even-frequency alias, lower jet, pole-sign error, loss of carry,
wrong origin. See probe for exact scope.

Direct git HTTPS transport in this workspace could not establish a
trusted certificate chain. Pinned repository files and base tree were
read through the authorized GitHub connector and only the additive
packet was executed locally. Full checkout-dependent mandatory SUCC
gates (verify_provenance, full unittest discovery, observer_foundations,
ordinal_succ_report) and Lean were not run here. No CI pass implied.
The packet does not change any imported theorem or core source; run
these gates on the draft PR before any integration.
