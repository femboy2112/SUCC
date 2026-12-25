"""Full exact replay or compact SHA-committed bank receipts."""
import json,hashlib,sys
from fractions import Fraction
from pathlib import Path
from impulse import DA,measure,source_certificate,controls
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
PARAMS=((80,0,1,76,1,1),(160,1,2,80,2,-1),(320,0,1,150,1,1))
def encode(x):
    def f(o):
        if isinstance(o,Fraction):return [o.numerator,o.denominator]
        raise TypeError(type(o))
    return json.dumps(x,default=f,sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()
def run(full=False):
    control=controls()
    out=dict(impulse=source_certificate(),control=control,banks=[])
    for params in PARAMS:
        bank=DA.shell(*params)
        d=dict(parameters=params,rows=len(bank["rows"]),excluded=bank["excluded"],
               full_bank_sha256=digest(bank),blocks=[])
        if full:d["bank"]=bank
        for b in bank["blocks"]:
            m=measure(bank,b,1,1,1)
            row={k:m[k] for k in ("Q","K","L","W","status","reference_energy","selected_energy","source_error","direct_source_error")}
            row.update(surviving=len(m["surviving"]),lost=len(m["lost"]),kicks=len(m["kicks"]),sha256=digest(m))
            if m["status"]=="certified":
                row.update({k:m[k] for k in ("alpha","tail","inverse_tail","reference_cap","aggregate_cap","selected_cap")})
            if full:row["measurement"]=m
            d["blocks"].append(row)
        out["banks"].append(d)
    return out
if __name__=="__main__":
    v=encode(run("--full" in sys.argv))+b"\n"
    if "--write" in sys.argv:Path(__file__).with_name("receipt.json").write_bytes(v)
    else:sys.stdout.buffer.write(v)
