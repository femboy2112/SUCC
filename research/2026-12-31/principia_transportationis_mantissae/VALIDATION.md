# Validation and provenance

Exact additive child of #1242 at 8b151fca8f86c8af3bb187bd870f91310a5faadc.
Parent source blob pins verified in SOURCE_BLOBS.txt.
Packet-local tag 62 for natural occurrence addresses. Parent
source untouched; live ledger appended only.

From repository root (Python 3.12):

    PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'
    PYTHONPATH=. python scripts/observer_foundations_probe.py
    PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
    d=research/2026-12-31/principia_transportationis_mantissae
    PYTHONPATH=. python "$d/probe.py" | cmp - "$d/RECEIPT.json"
    PYTHONPATH=. python "$d/probe.py" census | cmp - "$d/TRANSITION_CENSUS.json"
    for p in "27 17" "871 27"; do
      read x n <<< "$p"
      for part in states rows micro macro; do
        PYTHONPATH=. python "$d/probe.py" tape "$x" "$n" "$part" |
          cmp - "$d/TAPE_${x}_${part}.json"
      done
    done
    sha256sum -c "$d/SHA256SUMS"

78 inherited local methods passed on baseline. 85 passed
after (7 new). Both observer probes passed. Archive
provenance verifier attempted, blocked by absent
provenance/IMPORT_MANIFEST.json in sparse pinned mirror.
No formal kernel, hosted CI or full archive claim.

New exact controls:
- All 256 positive odd origins x≤511: mantissa return
  target and word matched independently executed accelerated
  arithmetic only after static construction; complete Gamma
  micro/macro check, primitive rails, ternary cofactor carry,
  contraction and failed-return depth tradeoff.
- All 64 triples h,g,j in 1..4 with complete odd modulus
  census; unique source class and alias translation. Three
  full prefix cylinder censuses and incompatible chart mutant.
  Six realized alternating good/bad word controls of lengths
  1,3,10 with two source lifts and exact target lift multiplier.
- Full fixed-origin tape controls 1,3,7,27,871,255:
  signed rank and gauge telescoping, original Gamma vs
  parent static carrier decoder, mantle source purchases,
  exact terminal value at prior known observation horizon.
- Exact repeat horizon and exit law for odd mantissas
  ≤255 and alias depths 1..64; positive periodic root
  control; three additional closed-chart motifs and
  independent maximal-copy check for odd u≤63.
- Complete grid h=1..6,g=1..10,j=1..3; actual ternary
  depths, failed-return depth reset; arbitrary deeper
  resonance via CRT for h=1,2,3, g=2·3^(h−1), with
  four target depths each and rigid-depth mutant.
- Exact truncated conditional Haar mass in square
  label spaces B=1..5; rational p enclosure; logarithmic
  conditional compensation bounds; odd h=3..23,
  u=1 amplifying family.
  
The new constructor computes an authentic return via
mantissa arithmetic (algebraically equivalent to the
two-pole rank dynamics); no forward orbit data as input
and no terminal horizon assumed. Native forward stepping
is solely a validation oracle. The optional independent
static CT/CV checks retain all micro and accelerated
Gamma values, primitive residuals and signed raw
carry. The phaseful mantle apertures, original J*0 form,
source/target lift, and original/shifted Gamma gauge
are stored in state/rows tapes. Detailed 27/871 tapes
are split into four JSON sections for transport size,
all byte-reproducible. Census includes full smaller
returns, CRT resonance and bad rail exits. Receipt
includes exact 20-copy bad-word moving-origin control;
none of these finite results demonstrates actual
infinite nonrepeat. Full return count 17 and 27 for
known 27 and 871 horizons, not a universally complete
horizon discovered by the constructor.
Previous direct Git TLS failure: authorized repository
connector used without disabling TLS to extend exact base
tree. No historical record modified.
