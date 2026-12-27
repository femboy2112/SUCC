"""Exact local and selected finite receipts."""
import json
from fractions import Fraction as F
from hashlib import sha256
import clocks as C
def default(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=default,sort_keys=True,separators=(",",":"))
def receipt():
    rows,null,births,v,ledger=C.quintuple_ledger(96)
    return dict(field=[C.field_clock(p) for p in (17,19)],
        golden=[C.golden_return(p) for p in (17,19)],
        order={p:[C.return_order(p,k) for k in range(1,5)] for p in (17,19)},
        rails=dict(rows=len(ledger),births=len(births),raw_digest=sha256(dump([rows,null,births,v,ledger]).encode()).hexdigest(),
                   seam_rows=[r["n"] for r in ledger if r["marks"][19]["P"]["native_disk"] is None]),
        selected=[C.literal_probe(B,r) for B,r in ((32,4),(32,5),(64,5))],
        derivative=[C.kernel_plan(B,{p:C.CT.val(C.CT.int_power_floor(p,B,1,1),p) for p in C.P[:r]}) for B,r in ((2**16,4),(2**24,5))],
        projective=[C.projective_control(r) for r in (3,4,5)],
        directed=[C.chrono_bridge(k) for k in range(-12,13)],
        carries=[C.sign_bridge(k,j) for k in (-9,-5,-1,0,1,5,9,17,18) for j in (-10,0,9,10,20)])
if __name__=="__main__":print(json.dumps(receipt(),default=default,sort_keys=True,indent=2))
