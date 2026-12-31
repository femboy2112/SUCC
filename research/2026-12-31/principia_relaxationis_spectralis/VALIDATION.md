# Validation receipt

Authenticated parent targeted test baseline **63 PASS** (32.906s).
Four new test methods; final available targeted regression **67 PASS**
(40.134s). Whole repository provenance, broad test modules,
observer/ordinal probes, Lean and hosted CI not run here.

- 2048 odd sources through 4095 for vacuum macro-run / exit and
  centered charge (including exact steady reference); 76 further
  depth/mantissa regimes, steady references at 1/16/64.
- 27 exact native windows: state and actual transverse recurrence,
  raw Gamma, common-minimum/extra charges, signed drive, coefficient
  and Laurent power identities, multiplicative product. Negative,
  zero and positive drive controls; malformed recurrence rejected.
- 12 actual lag windows at three weights and three apertures each.
  All pair marks plus both complete and excluded current retained;
  12 independent finite vacuum aliases, zero current and nonzero
  terminal state. 
- 2048 exact terminating basin traces, cap 256, longest 87.
  Seven finite spectrum certificate checks; failed-cap, omitted
  row and nonnative arrow controls. No certificate failure treated
  as actual nonconvergence.
- Replay: 14 native windows, 3 authentic delayed lag-one PP pulse
  histories R=4,5,8 (117,56,185 turns), four long finite aliases,
  16 macro-run controls, full 2048-trace basin, 64-clock reference
  with 66 inherited frames. Holdouts 12345/32, 99991/128.
  At aperture (8,4), alias for n=32 has source
  765023370224882524618753 and terminal 76848453272063549953,
  every projected report vacuum, every drive zero, no merger.
- Fresh 102 GitHub parent file pins matched. Compact deterministic
  receipt replay byte-identical. Full JSON replay parsed:
  16,053,052 bytes with 14 native payloads, 3 silent histories,
  4 alias histories, 16 macro runs, 2048 basin traces and 66
  reference frames. Full material reproducible, compact committed.

Reproduce from repository root:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_relaxationis_spectralis
PYTHONPATH=. python "$P/probe.py" > /tmp/rs.json
cmp "$P/RECEIPT.json" /tmp/rs.json
PYTHONPATH=. python "$P/probe.py" --full > /tmp/rs-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
