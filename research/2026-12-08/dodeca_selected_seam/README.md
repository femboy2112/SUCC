# DODECA II

- [Proofs, claim status and next target](THEOREMS.md)
- [Exact probe](probe.py) and [receipt](receipt.json)

Run `python probe.py > /tmp/dodeca2-replay.json` and compare with receipt.json. Native local probe and receipt Git blob hashes: 045e7406ac2ed46d2867ded9e657df6bc32ef253 and d903cf175cd6a52723dbbdc657a8422dd24a0dbb. The source is authentic except explicitly marked comparison models. Main and canonical BBP forcing/seed untouched. No proof of normality.

The proof target is the signed macrolag Bernoulli upper bound in DS-05, not another test of source reconstruction. Fixed s=3 or s=4, L=floor(sqrt(B)); all integer shells. The lower/upper real-matched shadows are separated by a binary local observation. Full CI intentionally deferred for this research-only commit, with exact-head CI required before integration.
