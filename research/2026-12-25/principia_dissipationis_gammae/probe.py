import sys,json,hashlib
from pathlib import Path
from fractions import Fraction
import dissipation as D
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def encode(x):
    def enc(v):
        if isinstance(v,Fraction):return [v.numerator,v.denominator]
        raise TypeError(type(v))
    return json.dumps(x,default=enc,sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()
def run(full=False):
    result=dict(controls=D.controls(),ages=[D.gamma_age_weights(M) for M in (8,16,32)],banks=[],triangles=[])
    for params in ((160,1,2,80,2,-1),(320,0,1,150,1,1)):
        z=D.measure(params);v=dict(params=params,sha256=digest(z),blocks=[])
        for b in z["blocks"]:
            if b["status"]!="certified":v["blocks"].append(dict(status=b["status"]));continue
            v["blocks"].append(dict(cells=len(b["cells"]),L=b["IA"]["L"],residual=b["residual"],
                low=b["low"],reference=b["reference"],mutant_mean=b["mutant_mean"],mutant_residual=b["mutant_residual"],
                mutation_delta=b["mutation"]["delta"],mutation_turn_cap=b["mutation"]["selected_turn_cap"]))
        if full:v["full"]=z
        result["banks"].append(v)
    for params in ((0,24,1,1,1),(2,37,2,-2,2)):
        z=D.triangle(*params);v={k:z[k] for k in ("s","N","k","h","r","gram","weyl","gap","covered")}
        v.update(missing=len(z["excluded"]),sha256=digest(z))
        if full:v["full"]=z
        result["triangles"].append(v)
    return result
if __name__=="__main__":
    x=encode(run("--full" in sys.argv))+b"\n"
    if "--write" in sys.argv:Path(__file__).with_name("receipt.json").write_bytes(x)
    else:sys.stdout.buffer.write(x)
