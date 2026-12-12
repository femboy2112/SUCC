"""Replay stored reference outputs. Any byte difference is reported, including floats."""
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
names = "parallax quant cycles survivors green inverse action diagonal floor exit fibres records rotations windows horizon flux bridge shell gains coupling".split()
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Re-enable assertions before replay.")
    for name in names:
        raw = subprocess.check_output([sys.executable, name + ".py"], cwd=ROOT)
        ref = (ROOT / (name + ".json")).read_bytes()
        if raw != ref:
            sys.stderr.buffer.write(raw)
            raise SystemExit("Byte mismatch for " + name + ". Compare actual stdout above.")
        print(name, hashlib.sha256(raw).hexdigest(), "matched", flush=True)
