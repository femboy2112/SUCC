# Validation and limits

Reproduce from this folder: `python probe.py | cmp - probe_receipt.json`. Python 3.13, SymPy 1.14.0,
standard library otherwise. The script raises on any failed check and prints a deterministic receipt.

What the 59 checks are. Exact symbolic identities, no floating point:

* arbitrary lapse F(x): curvature, anomaly trace and both conservation components via explicit
  Christoffel symbols; N_κ' = F F'''. Schwarzschild control: the same formulas reproduce the textbook
  static-vacuum T_uu, T_uv and horizon-regular T_uu.
* native base in the y chart with symbolic rank r: F', F'', κ_H = 2h, κ_∞ = 1, the closed forms of QS-02,
  the quartic factorization, the strict upper-bound identity, horizon and asymptotic values, static energy
  density.
* CJ-02 lift: independent four-dimensional Ricci computation of Ric(ℓ,ℓ); ratio and monotonicity of QS-04.
* dilaton system: the uu and uv equations from the covariant tensor equation for arbitrary f, Φ, V; the
  first-order Bianchi compatibility for arbitrary F and κ_s; the native source, the closed first integral
  of p'' by differentiation, its horizon and asymptotic values, the static-vacuum double pole.
* mass family: antiderivative x(y), κ_H² − 1 = c/D_H, first law, sign of dT/dy_H, double zero and
  asymptotic value of the regular flux for symbolic y_H.
* exact rational evaluation at r = 2, 3, 5 with a nonnegativity assertion at each radius.

Repository gates on this branch: `scripts/verify_provenance.py`, `observer_foundations_probe.py` and
`ordinal_succ_report_probe.py` exited 0. The root unittest suite (about 14.8k test functions) was started and
stopped after roughly 1732 tests with no failure or error; it was NOT run to completion. This packet adds no
tests and edits no existing file.

Not verified. Full root suite, hosted CI. No Lean formalization. No independent
referee. No numerical solution of the nonlinear system. The positivity statements for symbolic r rest on
the displayed polynomial identities plus the one-line sign arguments in THEOREMS.md, which the script does
not itself prove beyond the identities. The 1994–1995 literature cited in QS-08 was not re-read for this
packet; it is named as the method to apply, not as a checked source of any claim made here.

Hostile controls.

* Convention control: Schwarzschild (above). A sign or factor error in QS-01 fails three checks.
* State control: κ_s is symbolic throughout; the regular value is not assumed but selected by the lemma.
* False-friend control: the static vacuum is carried through every formula and is the countermodel of QS-07.
* Scope control: `pi_normality_claimed`, `quantum_gravity_claimed`, `general_ER_EPR_claimed` are false in
  the receipt.

Next falsification opportunities. A point-splitting or Anderson–Hiscock–Samuel computation on CJ-02 that
changes the sign or horizon behaviour of the radial null flux would overturn QS-04's model conclusion. A
nonlinear solution of QS-05 with a regular horizon and κ_s ≠ κ_H is excluded by the theorem; a failure to
find one with κ_s = κ_H would show the first order is not integrable. Any source-specific proof of Rajchman
limits that fails on the seed −π/16 and on the deleted-winding packet would upgrade QS-07.
