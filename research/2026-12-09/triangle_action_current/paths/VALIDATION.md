# Carry-action validation

The source proof is in [CAUSAL_CARRY_ACTION.md](CAUSAL_CARRY_ACTION.md).
[PROTOCOL.md](PROTOCOL.md) was written before the executable probe was run.
The program writes the complete JSON receipt, including its own SHA-256,
to [carry_action_receipt.json](carry_action_receipt.json).

Run from the repository root:

    python research/2026-12-09/triangle_action_current/paths/carry_action_probe.py

Executed locally on 2026-12-09. The probe passed:

- 108 exact generic all-flux coefficient dictionaries in bases 2, 3, 5, 16;
- 324 exact selected-seed evaluations at 0, 1/7 and -2/7;
- 108 exact neutral-sector identifications;
- 34 original-four-lane versus independently grouped rational source checks;
- 36 actual BBP full-flux checks on windows starting at 3, 11 and 29, with
  h=-3, 1, 2 and several balanced/unbalanced orders;
- 15,731 generic neutral carry-budget checks, 6,896 with nonzero carries;
- 35,415 actual-source neutral carry-budget checks, 15,252 nontrivial;
- four recoveries of the inherited first resonance and four further
  moment-order cases, including k=32 at base 16;
- four exact constant-source nulls;
- a boundary-projection mutation giving selected 16 versus neutral 4;
- terminal-carry deletion and reversed-source-action mutations, each
  detected after exact reduction by the prime-7 cyclotomic polynomial;
- 27 exact controls attaining the sharp integer carry/action bound in
  bases 2, 3, 5, 16, including common-occupation padding;
- 12 exact refutations of a proposed further one-unit reduction in that
  sharp bound, one for each base and positive carry mass m=1,2,3.

All 15,731 generic and 35,415 actual-source carry checks also verify the
stronger two-exit slack and integer bound after the review refinement.

The exact probe uses two implementations: chronological carry transfers
versus enumeration of occupation multisets joined by integer frequency.
They share the original source definition; this is algorithmic triangulation,
not independent mathematical testimony. A separate odd-denominator grouping
checks the literal source values. No successful check is being promoted to
an infinite theorem; the paper gives the corresponding finite identities
and all-order bound.

Eight floating source-defect diagnostics are included and explicitly labeled
non-certificates. In particular their small numbers at b=16 are not interval
bounds. The all-order inequality is supported by the exact unwrapped carry
budget and the displayed proof, not these floating values.

The first run passed. A later source cleanup removed one redundant assignment
and was replayed. After that initial verification, adversarial review found
the sharp integer refinement; the new exact attaining/mutation controls were
specified in the appended, explicitly post-review section of PROTOCOL.md.
The final augmented probe passed and its receipt hash matches the executed
bytes:

    a89b2941c20eaf5ae90e5d45e3dfcc161b929b751eca0d5ab4a936d3cb1dfd4b

Full repository gates are reported by the parent packet. Independent referee
review, Lean, hosted CI, and selected asymptotic cancellation are outside
this subpacket's claims.

The external primary-source check opened the Caltech author record for the
Feynman--Vernon reprint and its original 1963 provenance. The original INFN
PDF link was inaccessible through the web tool. No mathematical claim here
depends on inaccessible PDF content.
