"""Replay exact chronological Gamma and certified actual capacity diagnostics."""
import json,sys,hashlib
from fractions import Fraction
from pathlib import Path
import computational as C
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

PARAMS=((80,0,1,76,1,1),(160,1,2,80,2,-1),(320,0,1,150,1,1))
def encode(x):
    def enc(v):
        if isinstance(v,Fraction):return [v.numerator,v.denominator]
        raise TypeError(type(v))
    return json.dumps(x,default=enc,sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()

def run(full=False):
    F=Fraction;q=F(1,16)
    hist=[C.source_history(*v) for v in ((0,5,F(1,2)),(12,7,F(-3,2)),(47,3,F(5,3)))]
    out=dict(histories=hist,strobe=[C.strobe(s,q,Q,13) for s,Q in ((1,3),(F(1,2),2),(F(-2,3),5))],
             controls=C.controls(),response=C.response_control(),mutation=C.unfold_mutation(),
             tensor=C.shared_history(12,q,[[F((-1)**j) for j in range(8)]]*2),
             banks=[])
    for params in PARAMS:
        bank=C.DA.shell(*params);entry=dict(parameters=params,bank_sha256=digest(bank),rows=len(bank["rows"]),excluded=bank["excluded"],blocks=[])
        if full:entry["bank"]=bank
        for block in bank["blocks"]:
            z=C.measure(bank,block,1,1,1)
            row={k:z[k] for k in ("status","K","Q","L","W","primary_retention_upper","complement_defect_upper",
                                  "inverse_debt_lower","reference_cap","aggregate_cap","selected_cap","boundary_fraction_cap")}
            row.update(cells=len(z["cells"]),lost=len(z["IA"]["lost"]),selected_energy=z["IA"]["selected_energy"],sha256=digest(z),
                       shapes=sorted(set((x["kernel"]["n"],x["kernel"]["s"]) for x in z["cells"])))
            if full:row["measurement"]=z
            entry["blocks"].append(row)
        out["banks"].append(entry)
    return out
if __name__=="__main__":
    v=encode(run("--full" in sys.argv))+b"\n"
    if "--write" in sys.argv:Path(__file__).with_name("receipt.json").write_bytes(v)
    else:sys.stdout.buffer.write(v)
