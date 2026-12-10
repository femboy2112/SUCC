# Geometry verification record

## Executed result

Command from the repository root:

```sh
python -u research/2026-12-09/triangle_action_current/geometry/corner_probe.py
```

The committed script's executed run completed successfully with:

- 32 exact symbolic assertions, including sign/factor/source and dilaton
  mutation rejection;
- three independent numerical bulk-integral versus corner evaluations;
- nine source-gap holdout configurations, each at clocks 256, 1024 and
  4096, with fixed grades 0, 1 and 3, on both sides of and on the predicted
  blind curve;
- receipt `corner_receipt.json` and executed script SHA-256
  `ae0496e744f94716226b921d8bd3f7407efd9a96e157a24e0e2ea36dab909e43`.

The numerical calculations use 80-decimal arithmetic and a fixed 32 by 32
Gauss--Legendre rule. They are diagnostics, not certified quadrature or
interval bounds. They did not supply the proof of any asymptotic or
universal claim. The source-shadow and metric identities were derived
before those holdouts were run.

An earlier version used nested adaptive quadrature at 80 decimal digits.
It was interrupted for excessive runtime before printing a result or
creating a receipt. Its completion is not claimed. The final run replaced
that routine with the fixed-size rule; no old result was copied forward.

## Independent contraction and proof audit scope

The curvature is calculated by constructing Christoffel symbols and
contracting the Ricci tensor. It is then compared to the manuscript's
closed formula. The bulk quadrature and four-corner computation use
different evaluation paths. These distinctions can expose implementation
errors; they do not make two same-model implementations or this review
independent evidence for a physical interpretation.

The proof checks include every fixed grade in the manuscript analytically;
the exact symbolic source limits use grades 0, 1 and 2 as calibration
cases. The numerical grade-3 holdout is outside those exact source samples.
Neither a finite grade bank nor a finite clock bank is substituted for
the stated fixed-grade proof.

## Review of the separate uplift theorem

The geometry worker read the sibling `uplift/EINSTEIN_HILBERT_EXTRUSION.md`
and separately checked the action equations, Lorentzian charge sign,
fixed-charge Routhian, reduction to affine radius, and necessary invariant.
A separately entered SymPy derivative calculation using
`D_x=y/sqrt(y^2-c) D_y` returned exact residual zero against its Oily
obstruction polynomial. Substitution `y^2=z+c` independently returned

```text
896*c**4 + 2376*c**3*z + 2202*c**2*z**2 + 759*c*z**3 + 36*z**4
```

This is an additional local algebra/proof review with shared source
provenance and the same model family. It is not external peer review,
formal verification, or an extra independent physical witness.

Full repository verification is reported by the root worker separately.
This record makes no claim about CI, the full test suite, provenance
checks, Lean, a merge, or a publication.
