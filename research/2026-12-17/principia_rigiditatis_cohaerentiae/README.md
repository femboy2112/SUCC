# Principia Rigiditatis Cohaerentiae
See [MANUSCRIPT.md](MANUSCRIPT.md) for the exact oriented dipole,
two-rate joint spectrum, selected ladder inequality and finite
origin adversary. Additive child of Originis; selected decay remains open.

```sh
cd research/2026-12-17/principia_rigiditatis_cohaerentiae
python -m unittest discover -v
python probe.py > /tmp/coherence-replay.json
diff -u receipt.json /tmp/coherence-replay.json
```
