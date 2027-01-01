"""Read-only comparison against the exact #1196 sister checkout.
Use a separate checkout, not a silent mixed import or merge.
"""
import argparse
from dataclasses import replace
from hashlib import sha1,sha256
from importlib.util import spec_from_file_location,module_from_spec
import json
from pathlib import Path
from random import Random
import sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
SISTER="30226101ffa222867318334ad8f68be9519b4e66"


def module(name,path):
    s=spec_from_file_location(name,path);m=module_from_spec(s)
    sys.modules[name]=m;s.loader.exec_module(m);return m


def run(root):
    root=Path(root).resolve()
    # Authenticate every imported source dependency before execution.
    count=0
    for line in (HERE/"SOURCE_BLOBS.txt").read_text().splitlines():
        if not line or line.startswith("#"):continue
        ref,sha,path=line.split(" ",2)
        if ref!=SISTER:continue
        b=(root/path).read_bytes()
        assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==sha,path
        count+=1
    assert count>=4
    sys.path.insert(0,str(root))
    P=module("pontium_reference",ROOT/"observational_succ/talisman_entanglement.py")
    RH=module("pontium_sister",root/"research/2026-12-30/principia_recyclationis_horizontis/recycling.py")
    RHB=RH.RHB
    rng=Random(320118)
    seeds=[1,3,27,703,10087]+[rng.randrange(1,2**22)|1 for _ in range(64)]
    compared=0; digest=sha256()
    for x in seeds:
        a=P.lag_one(x,96);b=RHB.self_lag(x,1,96)
        assert (a["stopped"],a["recharge"],a["signed_loss"],a["correction"])==(
                b.stopped,b.recharge2,b.signed_loss3,b.correction_product)
        assert (a["C_delta"],a["B_delta"],a["C_impulse_delta"],a["B_impulse_delta"])==(
            b.C_delta,b.B_delta,b.C_impulse_delta,b.B_impulse_delta)
        for row,f in zip(a["frames"],b.chronological_frames):
            assert row==(f.word.n,f.x,f.word.P,f.word.H,f.word.C,f.B)
        for row,f in zip(a["right_frames"],b.right_frames):
            assert row==(f.word.n,f.x,f.word.P,f.word.H,f.word.C,f.B)
        for e,f in zip(a["edges"],b.steps):
            assert e[1:]==(f.x,f.y,f.X,f.Y,f.left["a"],f.right["a"],f.carry,f.delta,
                            f.next_delta,f.binary,f.ternary,f.next_binary,f.next_ternary,
                            f.binary_recharge,f.ternary_loss,f.correction)
            compared+=1
            digest.update(repr(e).encode())
        assert len(a["edges"])==len(b.steps)
    silent=[];aliases=[]; epoch=RHB.first_birth(3,4)
    for R in (2,3,4,5,8):
        w=RH.silent_prefix(R);p=w["pulse"]
        a=P.lag_one(w["source"],w["cut"]);e=a["edges"][w["pulse_edge"]]
        assert e[14]==p.binary_recharge==R
        bank=RH.inverse_census(w["terminal"],w["source"],w["cut"])
        assert len(bank)==1 and bank[0].source==w["source"] and bank[0].depth==w["cut"]
        paid=RHB.paid_aperture(p,4,4,epoch)
        if R>=4:aliases.append((paid["binary"],paid["ternary"],paid["aperture"]))
        try:RHB.paid_aperture(replace(p,carry=p.carry+1),4,4,epoch)
        except ValueError:pass
        else:raise AssertionError("mutated carry admitted")
        try:RHB.paid_aperture(p,4,4,epoch-1)
        except ValueError:pass
        else:raise AssertionError("underpaid aperture admitted")
        silent.append(dict(R=R,L=w["exhaustion"],cut=w["cut"],arrivals=len(bank),
                           binary_censored=paid["after2"]["censored"]))
    assert all(a==aliases[0] for a in aliases)
    return dict(pinned_blobs=count,seeds=len(seeds),compared_edges=compared,
                edge_digest=digest.hexdigest(),silent=silent,
                paid_aperture_aliases=len(aliases),ternary_epoch=epoch)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("sister_root");args=p.parse_args()
    print(json.dumps(run(args.sister_root),sort_keys=True,indent=2))
