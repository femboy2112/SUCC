"""Read pinned local Git objects and run scoped sibling code in temporary copies."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


BASE = "129234acb83f00ba3f25647b67b89bcedcc143a2"
REFS = {
    887: "80c48200e527b3712a2237423114d060bee626a1",
    888: "03794e2046758c1f80345df7743491fc922dff61",
    889: "6f23b7a849c7c05c8167bed4018bc7b25865b7d7",
    890: "83b0656bae5f7a9359c884f1961b6e3fc34cbd5d",
    891: "e2bc28725de5afa8749b340b4b29de060b24c04e",
    892: "3df283b2d9ef12e1faed5d2c1b5c9eaf664c00a6",
}
SUITES = {
    887: "test_cucc.py", 889: "test_principia_anuli.py",
    890: "test_cucc_fellowship.py", 891: "test_principia_portarum.py",
    892: "test_cucc_instruction.py",
}
TOP = Path(__file__).resolve().parents[4]
PYTHON = sys.executable
NODE = "node"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=TOP)


def run(path, *args):
    env = dict(os.environ, PYTHONPATH=str(path), PYTHONHASHSEED="0")
    env.pop("PYTHONOPTIMIZE", None)
    p = subprocess.run(args, cwd=path, env=env, capture_output=True)
    if p.returncode:
        raise RuntimeError(p.stdout.decode()+p.stderr.decode())
    return p.stdout or p.stderr


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items() if k not in ("seconds", "python")}
    if isinstance(value, list):
        return list(map(clean, value))
    return value


def check(n, root):
    sha = REFS[n]
    paths = git("diff", "--name-only", BASE, sha).decode().splitlines()
    for relative in paths:
        dest = root / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(git("show", sha+":"+relative))
    row = {"head": sha, "files": len(paths)}
    if n in SUITES:
        suite = SUITES[n]
        log = run(root, PYTHON, "-W", "error", "-m", "unittest", "discover",
                  "-s", "tests", "-p", suite).decode()
        assert log.rstrip().endswith("OK")
        row[suite] = int(re.search(r"Ran (\d+) tests", log).group(1))
    base = root / "research/2026-12-11"
    if n == 888:
        for case in ("societatis", "speculi", "tempestivitatis"):
            directory = base / ("principia_"+case)
            obj = json.loads(run(directory, NODE, "probe.js"))
            assert obj == json.loads((directory / "receipt.json").read_bytes())
            raw = run(directory, PYTHON, "independent.py")
            assert raw == (directory / "independent.txt").read_bytes()
            row[case] = {"js_equal": True, "checks": obj["checks"],
                         "second_output_sha256": sha256(raw).hexdigest()}
    if n == 890:
        directory = base / "principia_fidelitatis"
        for program in ("independent.py", "concurrent_probe.py"):
            row[program] = run(directory, PYTHON, program).decode().strip()
    if n in (889, 891):
        directory = base / ("principia_anuli" if n == 889 else "principia_portarum")
        receipt = directory / "receipt.json"
        before = json.loads(receipt.read_bytes())
        receipt.unlink()
        run(directory, PYTHON, "probe.py")
        after = json.loads(receipt.read_bytes())
        assert clean(before) == clean(after)
        row["probe"] = {"assertions": after["assertions_total"],
                        "equal_excluding_python_and_seconds": True}
    return row


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions to replay.")
    with TemporaryDirectory() as tmp:
        result = {n: check(n, Path(tmp) / str(n)) for n in REFS}
    bases = {f"{a}/{b}": git("merge-base", REFS[a], REFS[b]).decode().strip()
             for a, b in ((887, 888), (888, 889), (888, 890), (888, 891), (888, 892))}
    print(json.dumps(dict(main=BASE, merge_bases=bases, results=result),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
