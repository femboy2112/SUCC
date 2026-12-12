"""Deterministic replay of the local packet, optionally with pinned sibling work."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CASES = ["fold", "gaussian", "triad", "resonance", "boundary", "aperture",
         "diagonal", "lamina", "pin", "vacuum", "sibling/overlap"]
SIBLINGS = ["sibling/sources", "sibling/latest", "sibling/oscillator"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--siblings", action="store_true",
                        help="also run pinned PR programs with Git objects and Node available")
    opt = parser.parse_args()
    for name in CASES + (SIBLINGS if opt.siblings else []):
        res = subprocess.run([sys.executable, "-B", "-E", name+".py"],
                             cwd=HERE, stdout=subprocess.PIPE, check=True)
        expected = "sibling/receipt" if name == "sibling/sources" else name
        if res.stdout != (HERE / (expected+".json")).read_bytes():
            raise ValueError("receipt difference in "+name)
        json.loads(res.stdout)
        print(sha256(res.stdout).hexdigest(), name, flush=True)
    print("PASS", len(CASES) + len(SIBLINGS)*opt.siblings, "byte-identical JSON receipts")


if __name__ == "__main__":
    main()
