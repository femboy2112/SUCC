# Validation — GCF

Pinned parent: 6de0ff42db974dcbadd915e0fcbc5eacaa38e444 (TEX #936).
Tree: d8ef9151ed5af639e521f6f9438980637aaa843d.
Read-only sibling: 3157ae35b8df8d0391d2b1b6e90418a90bec1d47 (TF/CRST #934).

## Executed checks (2026-12-17)

- Exact Python Fraction certificate: 128 independent block-vs-integrated-shift
  identities at eight rational x, additional off-grid holdout in the tests,
  seven exact BF-chart checks, signed moment and component moment arithmetic,
  rigorous geometric tail intervals, Jensen and dimension inequalities,
  Taylor and Gamma(2) acceptance bounds. Independent alternating-series
  Machin π interval contained in the zero-shift BBP interval; not an
  independent proof of the full BBP formula.
- 126 integer monomial radial-generator coefficient checks; exact polynomial
  mutation control 2/4/6. These are finite checks of derived algebra.
- Four new unittests passed. Receipt deterministically generated.
- Optional mpmath 1.3.0 45-digit numerical Fourier/heat smoke probe:
  three positive u, independent periodized Gaussian integration of the
  rational Fourier symbol vs the directly summed atomic mark; theta
  reciprocal identity also checked. Observed residuals below 1e-38.
  Not sound interval arithmetic; do not treat this as a proof.
- Four parent TEX tests also passed in isolated replay. Verified exact
  connector content at pinned SHA for certificate.py
  (c6e2d14fb5d8db33dc5f8d9c86c808c14516bdb8), certificate.json
  (97984088197e3a6ff9b7322802172b32a047ca0f), probe.py
  (a69dd3d29f56961a953e8c1b81b38c2076940fcf), and
  tests/test_texturae_arithmeticae.py
  (b8c0315e21b1fed6bf996d376aa529ad1e6da4fe).
- Existing ledger base round-tripped to exact Git blob
  17e1cf36131679db7f4cb671c3c2376de56bb23c prior to append.

Commands (from repository root):
```sh
python research/2026-12-17/principia_campi_gaussiani/certificate.py
python -m unittest discover -s tests -p test_campi_gaussiani.py -v
python research/2026-12-17/principia_campi_gaussiani/fourier_probe.py
python -m unittest discover -s tests -p test_texturae_arithmeticae.py -v
```

Pure standard library suffices for the exact certificate and unittests;
only the optional smoke probe uses mpmath. Exact receipts plus separate
numerical implementation are different methods by the same researcher,
not independent blind witnesses.

## Limits

Full checkout unavailable in this execution context (direct clone TLS
failure, connector read/write used instead; no TLS bypass). Therefore
repository-wide provenance, complete regression suite,
observer_foundations_probe.py, ordinal_succ_report_probe.py and hosted
CI are **not certified by this execution**. No archival imported theorem
rewritten; only additive packet, tests and ledger append. Draft branch
only, no main merge. No RH, π normality, physical 4D or string-spectrum
claim is promoted.
