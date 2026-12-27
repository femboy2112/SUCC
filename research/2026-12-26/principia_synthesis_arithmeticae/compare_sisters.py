"""Optional native cross-check. Run with the two pinned Git trees present."""
import importlib.util
import io
import json
from pathlib import Path
import random
import subprocess
import sys
import tarfile
import tempfile
import press as P
import clock as K

MC = "d57bc0909484901af05f0e380023209ccf3a818b"

DO = "8e7eb3b68168b5639725c2c9122b38e9f1a87d57"
GT = "d9e0dfbd40cc15b55534b6999fdc33ddaa84b21b"


def load(tmp, sha, name, directory):
    target = Path(tmp)/name
    archive = subprocess.check_output(["git","archive",sha,"*.py"])
    with tarfile.open(fileobj=io.BytesIO(archive)) as repo:
        repo.extractall(target, filter="data")
    path = target/"research"/"2026-12-26"/directory/(name+".py")
    spec = importlib.util.spec_from_file_location(name,path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def compare():
    with tempfile.TemporaryDirectory() as tmp:
        du = load(tmp, DO, "duality", "principia_dualitatis_observatoris")
        gt = load(tmp, GT, "gaussiana", "principia_gaussianae_transportationis")
        rng = random.Random(0x111718)
        seeds = [1,21,55,83,165,103,127,141,27643]+[rng.getrandbits(96)|1 for _ in range(60)]
        turns = 0
        for x in seeds:
            xs = [x]
            for _ in range(2):
                xs.append(P.C.run(xs[-1])["terminal"])
            data = P.ledger(xs)
            r = data["rows"][-1]
            j = r["joint"]
            w = j["labels"]
            t = gt.TS.history(x,len(w))
            assert tuple(t["labels"]) == w
            y = t["x"][-1]
            assert t["D"][-1] == j["margin"]
            assert t["charts"][-1].signed(x) == j["signed"]
            assert t["R"][-1] == j["normalized"] * 4**len(w)
            m = gt.mark(w)
            assert gt.decode(m) == w
            assert gt.ramified(m)["phase12_cross"] == r["phase"]
            assert 12*r["winding"]+r["phase"] == 3*m.V+2*m.n
            a = gt.address(m)
            assert (a["U"],a["W"]) == (j["U"],j["W"])
            assert gt.envelope(w,11)["debt"] == 13*m.n-8*m.V
            assert du.boundary(y,m.n,m.V,m.C)[0] == x
            for v in data["rows"]:
                for z in v["local"]:
                    f = z["phase"]
                    native = du.vp.transport(f["x"],2)
                    assert (native["a"],native["k"],native["phi"],native["theta"],native["wrap"]) == (
                        f["base"],f["winding"],f["phi"],f["theta"],f["wrap"])
                    assert du.vp.anchor(f["y"],1)[0] == f["anchor"]
                    turns += 1
        mc = load(tmp, MC, "maximitas", "principia_maximitatis_causalis")
        cells = 0
        for n,bank in enumerate(mc.dp(5,18)[1:],1):
            h = 3**n
            for y in range(1,2*h,2):
                if y%3:
                    row = K.candidate(y,n)
                    keys = [(a,-val[3],val[4]) for (a,r),val in bank.items()
                            if (y*(1<<a)-r)%h==0]
                    assert min(keys) == (row["A"],-row["C"],row["word"])
                    assert mc.boundary(y,n,row["A"],row["C"])[0] == row["source"]
                    cells += 1
        assert sum(mc.trace(251,22)[0])==43
        return dict(maximitas=MC,clock_cells=cells,duality=DO,gaussiana=GT,starts=len(seeds),returns=len(seeds)*3,turns=turns)


if __name__ == "__main__":
    print(json.dumps(compare(),sort_keys=True,indent=2))
