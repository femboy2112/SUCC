# Validation — exact local probes and reproducible receipts

Parent #774, b6227d682bdbd454057a9c9c057495c6aa151228. The proof dossier is additive; the original recurrence is unmodified. The prime-address deletion is a separate explicitly mutated source used only as a test.

Executed locally:
    python probe.py > receipt.json
    python adaptive_probe.py > adaptive_receipt.json
Both exited zero on the final run. The first emits progress to stderr. Exact integer/Fraction calculations, including literal rational BBP recurrence and CRT complement; displayed angular means alone are floating diagnostics. The local code was hashed and the GitHub blobs matched.

- 3,968 prime-entry identities, 961 descendant recoveries, 49 geometric rectangles; exact reduced 2–3 tensor purity 18815/20172 and determinant 3/137842.
- 189 direct cyclotomic squared-DFT checks, 1,983 complementary digit checks, 18,559 joint lag checks, 48 odd-conductor product checks, 2,969 prime-address response congruences. Five actual shells 64,127,256,512,1024.
- Nine exact return-operator mask checks, 24 adaptive folded-mask mass checks on six shells through 2048; 4,146 common-clock folded source-cut congruences on five horizons through 1024; 32 exhaustive binary reference checks, 45 selected block/label diagnostics with certified completed terminal words on five shells through 1024.
- Reference controls: prime cut vs composite preservation, conflicting descendants, a cut that intersects the radix return range, adaptive sparse mask union, exact singleton labeling versus uniform word and locked word. The completed word certificate is the positive BBP tail no-crossing assertion, not an assumed angular-to-Hamming transport.

Full raw JSON outputs are preserved in raw_receipts.zip. To extract in a scratch directory:
    python -m zipfile -e raw_receipts.zip /tmp/succ-reparationis-receipts
Use diff or sha256sum against the replayed outputs. Git blob SHA and SHA-256 of the executed files and receipts:
| File | Git blob | SHA-256 |
|---|---|---|
| probe.py | b74d0555da34bf538dba00385a622ad7b10452d4 | fba23bc0aa5fe6c47144117ac523cf02036dc12b6eafd99d85ce2389d66f4311 |
| adaptive_probe.py | c4e9bc3a3e5f9ece6463b0325271d1ba0e7dc21b | 57f53cadf2bd853aa46726e663f6bfc72a1a1111bc1de8475975dcfedb6eac70 |
| receipt.json | 033fe7df23f5479dc70ee56b93c8a112d637fd4a | 0ca48aaad9da9e692273d20bbcb4979ad5daf012ddd6ab1c20652cb52cb0c918 |
| adaptive_receipt.json | bb2247abd37b65eee8d789f70fabfdead44868b1 | 864f8ae725ce6f4ad181a2410c90b1639c4878b24bd19ca978f0ccdc38b674af |
| raw_receipts.zip | 6feefa6be8def9ba39aa2cb7e102818e5d88e595 | ce6eb930485e11ea7fbf6e5bd542035295b74045f4e960f7e808a68ac567f5bb |

Finite receipt example: at N=1024, original/cut/deficit/overlap reduced denominator bit lengths are 8878/4487/5779/1387. These are not proofs of asymptotic conductor estimates; the latter are the paper proof RP-03. At B=1024, the authentic folded h=1 period is 729; prime-only mask mass is 61/243, first two multiplicative generations 151/243, first three 22/27. Those small finite periods show why the asymptotic sparse-mask bounds do not authorize large finite cuts without paying their actual mass.

Validation limits: no full repository checkout or full root validation, provenance checker, Lean replay, independent proof review, or dispatched independent agents in this round. No claim of CI success until checked on the new head. RP-CONDUCTOR, AP-RESIDUAL and the entropy implication are paper deductions with inherited hypotheses, not theorems certified by these finite checks. The selected complementary overlap, actual source block entropy deficit and normality remain OPEN.
