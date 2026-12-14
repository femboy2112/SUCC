"""Replay every UNITATIS probe; report byte equality or the max numeric deviation."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve(); py = sys.argv[2]
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
def walk(x, y, out, p=""):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in set(x) | set(y):
            if k not in x or k not in y: out.append(("KEY", p + "/" + k)); continue
            walk(x[k], y[k], out, p + "/" + k)
    elif isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y): out.append(("LEN", p)); return
        for i, (u, v) in enumerate(zip(x, y)): walk(u, v, out, f"{p}[{i}]")
    elif x != y:
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            out.append(("NUM", p, abs(x - y)))
        else: out.append(("VAL", p, repr(x)[:50], repr(y)[:50]))
rc = 0
for probe in sorted((root / "probes").glob("*.py")):
    if probe.name == "suite_replay.py": continue
    name = probe.stem + (".tsv" if probe.stem == "passport" else ".json")
    receipt, = [p for sub in ["probes", "receipts"] if (p := root / sub / name).is_file()]
    raw = subprocess.run([py, "-B", str(probe)], env=env, cwd=root, capture_output=True)
    if raw.returncode: print(probe.name, "EXIT", raw.returncode, raw.stderr[-300:]); rc = 1; continue
    if raw.stdout == receipt.read_bytes(): print(probe.name, "BYTE-IDENTICAL"); continue
    try:
        d = []; walk(json.loads(raw.stdout), json.loads(receipt.read_bytes()), d)
        nonnum = [x for x in d if x[0] != "NUM"]
        mx = max((x[2] for x in d if x[0] == "NUM"), default=0.0)
        print(probe.name, f"DIFFERS numeric={len(d)-len(nonnum)} max_abs={mx:.3e} non_numeric={nonnum[:4]}")
        if nonnum: rc = 1
    except Exception as e:
        print(probe.name, "DIFFERS (not JSON)", e); rc = 1
sys.exit(rc)
