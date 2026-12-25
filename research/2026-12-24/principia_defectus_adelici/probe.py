"""Replay all exact receipts; compact commit records hashes, not rounded phases."""
import hashlib,json,sys
from fractions import Fraction
from pathlib import Path
from defect import gamma_collatz,shell,measure,first_j,C,B,RA
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def encode(x):
    def convert(o):
        if isinstance(o,Fraction):return [o.numerator,o.denominator]
        raise TypeError(type(o))
    return json.dumps(x,default=convert,sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()

PARAMS=((80,0,1,76,1,1),(160,1,2,80,2,-1),(320,0,1,150,1,1))
def run(full=False):
    collatz=[gamma_collatz(*z) for z in [(2,1,8,2),(12,2,12,3),(33,3,17,4)]]
    out=dict(collatz=collatz,banks=[])
    for params in PARAMS:
        bank=shell(*params)
        for J in (params[0],params[0]+params[0]//8-1):
            j=first_j(J,params[1],params[2]);assert C.critical((B**params[2]-1)*B**(params[1]+j))==J
        summary=dict(parameters=params,rows=len(bank["rows"]),excluded=len(bank["excluded"]),
                     packet=len(bank["packet"]),bank_sha256=digest(bank),blocks=[])
        if full:summary["bank"]=bank
        for block in bank["blocks"]:
            for n,m,D in [(1,1,1),(2,1,2)]:
                x=measure(bank,block,n,m,D)
                q={k:x[k] for k in ("Q","L","possible","W","status","epsilon")};q["parameters"]=[n,m,D]
                q.update(min_contact=x["sweep"]["min_count"],max_contact=x["sweep"]["max_count"],lost=len(x["lost"]),
                         surviving=len(x["surviving"]),sha256=digest(x))
                if x["status"]=="certified":
                    q.update({k:x[k] for k in ("order_sum","order_bound","tau","contact_cap","exact_contact_cap","collision","collision_cap","max_arc_residues","one_mark_peak","one_mark_cap")})
                if full:q["receipt"]=x
                summary["blocks"].append(q)
        out["banks"].append(summary)
    return out

if __name__=="__main__":
    data=run("--full" in sys.argv)
    if "--write" in sys.argv:Path(__file__).with_name("receipt.json").write_bytes(encode(data)+b"\n")
    else:print(encode(data).decode())
