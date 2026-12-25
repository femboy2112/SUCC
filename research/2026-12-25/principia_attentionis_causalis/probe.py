"""Exact source receipts; --full reproduces all marked arrays."""
import sys,json,hashlib
from fractions import Fraction as F
from pathlib import Path
import attention as A
if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
def encode(x):
    def enc(v):
        if isinstance(v,F):return [v.numerator,v.denominator]
        raise TypeError(type(v))
    return json.dumps(x,default=enc,sort_keys=True,separators=(",",":")).encode()
def digest(v):
    return hashlib.sha256(encode(v)).hexdigest()
def run(full=False):
    sources=[A.source(*v) for v in ((0,6,4),(17,8,11),(43,5,2))]
    cells=[A.cell(v,3) for v in ((160,1,2,80,2,-1),(320,0,1,150,1,1))]
    fo=[A.fo_probe(*v) for v in ((96,12,3,4,1,(1,)),(512,16,5,6,-2,(-1,1)),(2048,24,7,8,16,(1,)))]
    result=dict(sources=sources,controls=A.stationary_controls(),cells=[],fo=[])
    for c in cells:
        v=dict(params=c["params"],p=c["p"],Q=c["Q"],label=c["label"],
                rows=len(c["rows"]),sha256=digest(c),winding=c["lift"]["winding"],
                tail=[r["row"]["tail"] for r in c["rows"]],
                cross=[r["complex_cross"] for r in c["rows"]],
                clock=[r["clock"] for r in c["rows"]],clock_cross=[r["clock_cross"] for r in c["rows"]])
        if full:v["full"]=c
        result["cells"].append(v)
    for c in fo:
        v={k:c[k] for k in ("start","count","first_age","width","shape","h","polynomial","tail","means")}
        v["sha256"]=digest(c)
        if full:v["full"]=c
        result["fo"].append(v)
    return result
if __name__=="__main__":
    v=encode(run("--full" in sys.argv))+b"\n"
    if "--write" in sys.argv:Path(__file__).with_name("receipt.json").write_bytes(v)
    else:sys.stdout.buffer.write(v)
