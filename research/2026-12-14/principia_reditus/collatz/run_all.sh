#!/usr/bin/env bash
# Reproduce every XC receipt from scratch: exact probe, independent Node check, receipt builder.
# Usage: bash run_all.sh      (writes *.log, runlog.tsv, xc_probe_out.json, xc_independent_out.json, RECEIPT.json)
set -u
cd "$(dirname "$0")"
PY="${PY:-python}"
: > runlog.tsv
run() {
  local name="$1"; shift
  local t0; t0=$(date +%s)
  "$@" > "$name.log" 2>&1
  local rc=$?
  printf '%s\t%s\t%d\t%d\n' "$name" "$*" "$rc" "$(( $(date +%s) - t0 ))" >> runlog.tsv
  return $rc
}
run xc_probe timeout 1800 nice -n 10 "$PY" xc_probe.py
run xc_independent timeout 1800 nice -n 10 node xc_independent.mjs
run explore_check_proof timeout 900 nice -n 10 "$PY" explore/check_proof.py
run explore_bug_repro timeout 300 nice -n 10 "$PY" explore/bug_repro.py
run xc_receipt "$PY" xc_receipt.py
cat runlog.tsv
