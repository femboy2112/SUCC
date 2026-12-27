# PRINCIPIA GRADATIONIS ARITHMETICAE

Research-only extension of [RESONANTIAE CONTINUATIONIS](../principia_resonantiae_continuationis/README.md) #1063. Nine scoped theorem groups (GAx-01–09): actual Gamma prime-power depth and moving-power persistence; obstruction for affine time double lifts; authentic reciprocal clearing-chart sign; associative graded exchange **extension** with same-prime overlap; legal accelerated Collatz branch, centered depth rails and slope signature.

- [Manuscript](MANUSCRIPT.md)
- [Claim ledger](CLAIMS.md)
- [Results](RESULTS.json), [receipt manifest](RECEIPT_MANIFEST.json), [validation](VALIDATION.md)
- [Exact probe](probe.py), [focused tests](../../../tests/test_principia_gradationis_arithmeticae.py)

From repository root:
~~~sh
python research/2026-12-25/principia_gradationis_arithmeticae/probe.py
python -m unittest discover -s tests -p 'test_principia_gradationis_arithmeticae.py'
~~~

Receipt is a single deterministic gzip byte stream split at 480,000-byte Git blob boundaries. Concatenate **in manifest order** to a destination outside the research directory, and verify its SHA-256 before decompressing:
~~~sh
cd research/2026-12-25/principia_gradationis_arithmeticae
cat receipt.json.gz.part* > /tmp/gradationis-receipt.json.gz
sha256sum /tmp/gradationis-receipt.json.gz
gzip -dc /tmp/gradationis-receipt.json.gz > /tmp/gradationis-receipt.json
~~~
The lexical part order agrees with the manifest; each part has its own size/hash. Raw factors and chronology, principal units and signed steps, all directed chart pairs, and hostile controls included. No physical statistics, π normality, RH or Collatz proof claimed. No inherited source changes.
