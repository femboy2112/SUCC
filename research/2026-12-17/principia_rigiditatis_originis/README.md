# Principia Rigiditatis Originis

Native infinite-frame origin rigidity. See [MANUSCRIPT.md](MANUSCRIPT.md)
for the frame-covariant readout, exact origin passport, signed block
constraint and exponential cylinder count. This is an additive research
packet, not a proof of literal selected-current decay or pi normality.

Reproduce:
```sh
cd research/2026-12-17/principia_rigiditatis_originis
python -m unittest discover -v
python probe.py > /tmp/origin-replay.json
diff -u receipt.json /tmp/origin-replay.json
```

The receipts use the inherited exact rational force, cohort and phase
functions; no external pi digits are used to construct the passport.
A short known hexadecimal prefix is checked only as a holdout.
