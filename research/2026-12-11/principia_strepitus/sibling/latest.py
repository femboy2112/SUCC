"""Replay only the three new packets from pinned local Git blobs."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


TOP = Path(__file__).resolve().parents[4]
PACKETS = {
    893: ("f6cc4a2ed7eede857131338a15d3e6c5e1655678", "sortitionis"),
    894: ("30737706cdebd4b50ea9ce9b2074e6cd5e58ece2", "vacui_generationis"),
    895: ("dd56262346d875c7d8fe264d1d08c8163d6d3085", "impulsus_vacui"),
}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=TOP)


def run(root, *args):
    env = dict(os.environ, PYTHONPATH=str(root), PYTHONHASHSEED="0")
    env.pop("PYTHONOPTIMIZE", None)
    return subprocess.check_output(
        [sys.executable, "-S", "-B", "-W", "error", *args],
        cwd=root, env=env, stderr=subprocess.STDOUT,
    )


def check(n, root):
    head, label = PACKETS[n]
    prefix = "research/2026-12-11/principia_" + label
    paths = git("ls-tree", "-r", "--name-only", head, "--", prefix).decode().splitlines()
    if n == 894:
        paths += ["observational_succ/cucc_vacuum.py", "tests/test_cucc_vacuum.py"]
    for path in paths:
        dest = root/path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(git("show", head + ":" + path))
    folder = root/prefix
    result = {"head": head, "packet": label, "files": len(paths)}
    if n != 894:
        out = run(folder, "probe.py")
        prior = (folder/"VALIDATION.md").read_bytes()
        assert out and out in prior
        result["probe.py"] = {
            "in_validation_verbatim": True, "sha256": sha256(out).hexdigest(),
            "grouped_checks": int(re.search(rb"total[= ]+([0-9]+)", out).group(1)),
        }
        return result
    out = run(root, "-m", "unittest", "discover", "-s", "tests", "-p",
              "test_cucc_vacuum.py", "-v")
    prior = (folder/"validation.txt").read_bytes()

    def normalized(log):
        return re.sub(rb"Ran (\d+) tests in [0-9.]+s", rb"Ran \1 tests", log)

    assert normalized(out) == normalized(prior)
    assert b"\nOK\n" in out
    result["test_cucc_vacuum.py"] = {
        "tests": int(re.search(rb"Ran (\d+) tests", out).group(1)),
        "matches_validation_except_elapsed": True,
        "normalized_sha256": sha256(normalized(out)).hexdigest(),
    }
    raw = run(folder, "independent.py")
    assert raw == (folder/"independent.txt").read_bytes()
    result["independent.py"] = {
        "matches_verbatim": True, "sha256": sha256(raw).hexdigest(),
    }
    return result


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for the replay.")
    with TemporaryDirectory() as tmp:
        results = {n: check(n, Path(tmp)/str(n)) for n in PACKETS}
    refs = {n: val[0] for n, val in PACKETS.items()}
    refs[888] = "03794e2046758c1f80345df7743491fc922dff61"
    pairs = ((888, 893), (888, 894), (893, 895), (894, 895))
    bases = {f"{a}/{b}": git("merge-base", refs[a], refs[b]).decode().strip()
             for a, b in pairs}
    print(json.dumps(dict(merge_bases=bases, results=results), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
