"""Optional comparison against local git objects. Run from repository root."""
import importlib.util
import io
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import merger as mc


def pinned(tmp, sha, name, directory):
    target = Path(tmp)/name
    archive = subprocess.check_output(["git","archive",sha,"*.py"])
    with tarfile.open(fileobj=io.BytesIO(archive)) as t:
        t.extractall(target, filter="data")
    path = target/"research"/"2026-12-26"/directory/"pingpong.py"
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


def run():
    with tempfile.TemporaryDirectory() as tmp:
        pp = pinned(tmp, "651438874de5af551cd3b7093b4218c50f4515c7",
                    "pp_pin", "principia_pingpong_arithmetici")
        rc = pinned(tmp, "cbfc1642a503536d80e01b450bc90b9b8a76a7ac",
                    "rc_pin", "principia_reciprocitatis_causalis")
        count = 0
        for w in product(range(1, 6), repeat=5):
            a = pp.word(w)
            assert (a.P,a.H,a.C,a.U,a.W) == mc.mark(w)
            for q in (0, 1033):
                x = 2*a.source(q)+1
                y = 2*a.target(q)+1
                assert rc.ball(w,x) == (2*a.U+1,2*a.W+1,q,y,a.V,a.C)
                assert mc.replay(x,w) == y
                count += 1
        x = 2**279-1
        r = mc.witness(x, (1,)*278, 6)
        for side in ("left","right"):
            z = x if side == "left" else r["alternative"]
            w = r[side]
            assert 2*pp.word(w).replay(0)+1 == r["terminal"]
            assert rc.cr.inverse(w,r["terminal"]) == z
        assert rc.branch_min(x,0)[0] == x
        return dict(pp_rc_comparisons=count, mersenne_exponent=279,
                    branch_minimal=True, replayed_both_sides=True)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
