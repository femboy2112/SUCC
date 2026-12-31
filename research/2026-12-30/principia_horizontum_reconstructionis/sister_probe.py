"""Separate #1196/#1198 reader for authentic paid Talisman masks and PP."""
from pathlib import Path
from hashlib import sha1,sha256
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as F
from collections import Counter
import json,sys
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
SISTER="30226101ffa222867318334ad8f68be9519b4e66"
ESX="204c0e5c0efe80a173dc40a97e676669c28856f3"
EXT="research/2026-12-30/principia_exterioris_solenoidis/exterior.py"

def module(name,path):
    spec=spec_from_file_location(name,path);m=module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m

def run(root):
    root=Path(root).resolve();n=0
    for line in (HERE/"SOURCE_BLOBS.txt").read_text().splitlines():
        if not line or line.startswith("#"):continue
        ref,sha,path=line.split(" ",2)
        if ref not in {SISTER,ESX}:continue
        data=(root/path).read_bytes()
        assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==sha,path
        n+=1
    assert n==69
    sys.path.insert(0,str(root))
    from observational_succ.ascensio_observers import first_birth,masked_family
    E=module("exact_exterior",root/EXT)
    RH=module("paid_sister",root/"research/2026-12-30/principia_recyclationis_horizontis/recycling.py")
    RHB=RH.RHB
    pads=[]
    for ell in (1,2,3,4):
        raw=first_birth(3,ell,scaled=False);paid=first_birth(3,ell,scaled=True)
        q=3**ell;operands={j:j for j in range(q)}
        A=masked_family(paid,((3,ell),),operands)
        rows=[(key[0],int(turns[0]*q)) for key,turns in A.rows]
        assert rows==list(operands.items())
        try:masked_family(paid-1,((3,ell),),operands)
        except ValueError:pass
        else:raise AssertionError("underpaid Talisman admitted")
        pads.append(dict(ell=ell,raw_birth=raw,paid_epoch=paid,labels=len(rows),digest=sha256(repr(rows).encode()).hexdigest()))
    pulses=[]
    for R in (2,3,4,5,8):
        a=RH.silent_prefix(R);e=a["pulse"]
        ex=E.pp_crossing(e);paid=RHB.paid_aperture(e,4,4,first_birth(3,4))
        assert ex["multiplier"]==e.correction and e.binary_recharge==R
        pulses.append(dict(R=R,correction=str(e.correction),kernel=2**min(R,4),aperture=paid["aperture"]))
    assert all(z["aperture"]==pulses[2]["aperture"] for z in pulses[2:])
    return dict(verified_blobs=n,paid_births=pads,pulses=pulses)
if __name__=="__main__":
    print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2,default=str))
