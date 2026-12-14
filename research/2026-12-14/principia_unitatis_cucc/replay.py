"""Replay packet receipts in fresh interpreters. Run with python replay.py."""
from pathlib import Path
import hashlib
import os
import subprocess
import sys

root=Path(__file__).resolve().parent
assertions=__debug__ and "PYTHONOPTIMIZE" not in os.environ
if not assertions:
    raise SystemExit("Use Python with assertions enabled and PYTHONOPTIMIZE unset.")
env=dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
print("input_sha256\tstdout_sha256\tprobe\treceipt",flush=True)
digest=lambda b: hashlib.sha256(b).hexdigest()
for probe in sorted((root/"probes").glob("*.py")):
    if probe.name=="suite_replay.py":
        continue
    name=probe.stem+(".tsv" if probe.stem=="passport" else ".json")
    receipt,=[p for sub in ["probes","receipts"] if (p:=root/sub/name).is_file()]
    raw=subprocess.check_output([sys.executable,"-B",str(probe)],env=env,cwd=root)
    print(digest(probe.read_bytes()),digest(raw),probe.relative_to(root),receipt.relative_to(root),sep="\t",flush=True)
    if raw!=receipt.read_bytes():
        raise SystemExit(f"Different output for {probe.name}. Compare Python, library versions and floating point environment before attributing a mathematical failure.")
