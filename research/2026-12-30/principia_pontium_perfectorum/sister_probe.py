"""Cross-check exact ESX sister and separate native Talisman paid reads.
No sister package is merged into this branch or silently mixed with parent imports.
"""
import argparse,json,sys,subprocess
from hashlib import sha1,sha256
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from fractions import Fraction
from random import Random
HERE=Path(__file__).resolve().parent
SISTER="30226101ffa222867318334ad8f68be9519b4e66"
ESX="204c0e5c0efe80a173dc40a97e676669c28856f3"
EXT="research/2026-12-30/principia_exterioris_solenoidis/exterior.py"
sys.set_int_max_str_digits(0)

def module(name,path):
    s=spec_from_file_location(name,path);m=module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m

def verify(root,refs):
    count=0
    for line in (HERE/"SOURCE_BLOBS.txt").read_text().splitlines():
        if not line or line.startswith("#"):continue
        ref,sha,p=line.split(" ",2)
        if ref not in refs:continue
        b=(root/p).read_bytes()
        assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==sha,p
        count+=1
    return count

def paid(root):
    count=verify(root,{SISTER,ESX});assert count>=69
    sys.path.insert(0,str(root))
    EX=module("exact_exterior",root/EXT)
    RH=module("paid_sister",root/"research/2026-12-30/principia_recyclationis_horizontis/recycling.py")
    RHB=RH.RHB
    epoch=RHB.first_birth(3,4);q=81;rec=[]
    for R in (2,3,4,5,8):
        w=RH.silent_prefix(R);p=w["pulse"];z=RHB.paid_aperture(p,4,4,epoch)
        e=EX.pp_crossing(p)
        assert z["ternary"]["delta"]==int(e["before"])%q
        assert z["ternary"]["next_delta"]==int(e["after"])%q
        assert e["multiplier"]==p.correction
        rec.append(dict(R=R,aperture=z["aperture"],binary=z["binary"],ternary=z["ternary"]))
    assert all(r["aperture"]==rec[2]["aperture"] for r in rec[2:])
    return dict(authenticated=count,epoch=epoch,paid_aliases=rec)

def parent(root):
    from observational_succ.talisman_perfect_bridge import eisenstein_deck,exterior,smith_lift,chiral_lift
    from observational_succ.talisman_riemann_zappa import native_atlas
    from observational_succ.talisman_entanglement import lag_one
    assert verify(root,{ESX})==1
    E=module("exact_exterior",root/EXT)
    checks=0;h=sha256()
    for m in (6,7,8):
        n=native_atlas(m)
        for a,b,k in n.raw.pairs:
            w,z=n.words[a-n.raw.start],n.words[b-n.raw.start];r=E.rz_pair(w,z);assert r["cut"]==k
            for ell in (1,2,3,4):
                d=eisenstein_deck(ell)
                x=d.reduce(chiral_lift(w.D,w.remainder));y=d.reduce(chiral_lift(z.D,z.remainder))
                e=E.deck_wedge(r["frame_left"],r["frame_right"],ell//2,odd=bool(ell%2))
                assert (d.moduli,exterior(d,x,y))==(e["smith"],e["determinant"])
                checks+=1;h.update(repr((m,a,b,ell,k,e["determinant"])).encode())
    frame_checks=0;seams=0
    rng=Random(113041);seeds=[1,3,27,703,10087]+[rng.randrange(1,2**22)|1 for _ in range(16)]
    for x in seeds:
        t=lag_one(x,96);w=E.Word()
        for i,y,P,H,C,B in t["frames"]:
            assert (w.P,w.H,w.C,w.B,w.D)==(P,H,C,B,C-B)
            assert chiral_lift(B,C-B)==smith_lift(int(w.z.a),int(w.z.b))
            frame_checks+=1
            if i<len(t["letters"]):
                z=E.Word.letter(t["letters"][i]);s=E.order_seam(w,z)
                assert 2*s["raw"]==(P-H)*z.C-(z.P-z.H)*C
                seams+=1;w=w.then(z)
    raw=subprocess.check_output([sys.executable,str(__file__),str(root),"--paid"],text=True)
    return dict(rz_deck_comparisons=checks,digest=h.hexdigest(),pp_frames=frame_checks,ordered_seams=seams,
                paid=json.loads(raw))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root");p.add_argument("--paid",action="store_true");a=p.parse_args()
    root=Path(a.root).resolve()
    print(json.dumps(paid(root) if a.paid else parent(root),sort_keys=True,indent=2,default=str))
