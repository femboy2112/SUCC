#!/usr/bin/env bash
# Regenerate every XP receipt in the documented order (the merge reads both receipts).
# Usage: bash run_all.sh   (PY defaults to python; never run with python -I)
set -u
cd "$(dirname "$0")"
PY="${PY:-python}"
(timeout 1800 nice -n 10 node xp_return_independent.mjs > node_stdout.txt 2>&1; echo "EXIT=$?" >> node_stdout.txt)
(timeout 1800 nice -n 10 "$PY" xp_flywheel_probe.py > probe_stdout.txt 2>&1; echo "EXIT=$?" >> probe_stdout.txt)
timeout 600 nice -n 10 "$PY" xp_merge_receipts.py > merge_stdout.txt 2>&1; echo "EXIT=$?" >> merge_stdout.txt
tail -n 1 node_stdout.txt probe_stdout.txt merge_stdout.txt
grep -q '^EXIT=0$' node_stdout.txt && grep -q '^EXIT=0$' probe_stdout.txt && grep -q '^EXIT=0$' merge_stdout.txt
