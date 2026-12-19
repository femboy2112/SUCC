# Validation — 2026-12-16

Local baseline e631126d9eb83291d81d239d801a35c7855bdef1;
authenticated draft PR #934 head eb7ace9ee35c15c9c9aece11cef259a62032b843,
same baseline tree e797f2ae0b5be842383ef0028c4726e50f296cd7.

Executed:
- Standalone probe, then replay after adding the sharp phase-gap
  check: exit 0. Exact Fraction arithmetic. 4,096 positive integer
  seeds, 12,286 initial prefixes, 110,574 denominator checks;
  778 positive rational cycle words through length 9 and 19,450
  S-unit denominator checks. 4,095 words through length 11
  (78 slope classes, max collision 462), 40,962 lift steps.
  Independent closed-word offset sum vs recursive carry,
  direct trajectory vs decoded word, exact stereographic
  rational-chart checks, omitted places, same-slope word collision,
  signed seed and finite-cylinder ambiguity controls.
  513 signed integer anchors, 248 small-arc transitions,
  681 sharp-arc transitions and 12 exact alternating-tail errors.
  Hopf floating numerical diagnostic (max error approx 9.93e-16)
  is NOT an interval certificate or a proof of injection.
- Focused five regression tests: PASS, final replay exit 0.
  Includes noncycle rational packet and unmixed/constant controls.
- python scripts/verify_provenance.py: exit 0, status
  SOURCE_PROVENANCE_VERIFIED, no original archive modifications.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- Bounded full discovery (OPENBLAS_NUM_THREADS=1, timeout 100s):
  ended with 1,745 progress dots and no emitted errors or failures,
  but no unittest completion summary; background wrapper did not
  preserve the individual exit status. NOT a full-suite pass.
  Started before sharp-gap extension; focused replay covers it.

No hosted CI result observed. Proofs are elementary derivations
independent of finite test scope, not externally refereed.
No Collatz or RH proof; no claimed classical Pisot theorem.
