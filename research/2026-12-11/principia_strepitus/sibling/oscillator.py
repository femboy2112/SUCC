"""Scoped replay for VG-09 and the squeezed packet in clean temp copies."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from latest import git, run

VG9 = "33a2c9f905919a1748bcc2bd245e52b8656ff821"
SQUEEZE = "2c7f8354a4dc890f576d8d31e49c59f896ab3179"
BASE = "research/2026-12-11/principia_"


def restore(tmp, sha, paths):
    for path in paths:
        dest = tmp/path
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_bytes(git("show", sha+":"+path))


def replay(root):
    d = BASE+"vacui_generationis"
    restore(root, VG9, [d+"/concurrent."+ext for ext in ("py", "txt")])
    result = run(root/d, "concurrent.py")
    assert result == (root/d/"concurrent.txt").read_bytes()
    out = {"vg09": dict(head=VG9, matched=result.decode().strip())}
    d = BASE+"vacui_compressi"
    tests = "test_principia_vacui_compressi.py"
    restore(root, SQUEEZE, [d+"/probe.py", d+"/vacui_core.py", d+"/receipt.json",
                            "tests/"+tests])
    expected = json.loads((root/d/"receipt.json").read_bytes())
    (root/d/"receipt.json").unlink()
    run(root/d, "probe.py")
    received = json.loads((root/d/"receipt.json").read_bytes())
    clean = lambda x: {k: v for k, v in x.items() if "FLOAT" not in k}
    for data in (received, expected):
        data["sections"] = clean(data["sections"])
    assert received == expected
    check = run(root, "-m", "unittest", "discover", "-s", "tests", "-p", tests)
    assert b"\nOK\n" in check
    out["squeeze"] = dict(head=SQUEEZE, assertion_counts=received["assertions"],
                          tests=check.decode().split("Ran ")[1].split(" tests")[0],
                          match_without_float_section=True,
                          sha256=sha256(json.dumps(received, sort_keys=True).encode()).hexdigest())
    return out


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        print(json.dumps(replay(Path(tmp)), sort_keys=True, indent=2))
