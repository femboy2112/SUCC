#!/usr/bin/env bash
# Regenerate every XB receipt in the documented order (one at a time; never python -I).
# Usage: bash run_all.sh   (PY defaults to python)
set -u
cd "$(dirname "$0")"
PY="${PY:-python}"
rc=0
timeout 1800 nice -n 10 "$PY" xb_probe.py > probe_stdout.txt 2>&1 || rc=1
timeout 1800 nice -n 10 node xb_check.mjs > check_stdout.txt 2>&1 || rc=1
timeout 1800 nice -n 10 "$PY" xb_mutation.py > mutation_stdout.txt 2>&1 || rc=1
tail -n 1 probe_stdout.txt check_stdout.txt mutation_stdout.txt
exit $rc
