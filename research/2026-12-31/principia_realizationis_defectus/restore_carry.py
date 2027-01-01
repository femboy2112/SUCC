"""Lossless RD shared-bank encoding; restore every omitted derived integer.

No source/model imports. All arithmetic is reconstructed from actual
stored original-zero numerators, conductors and marked witnesses.
"""
import argparse,copy,gzip,hashlib,json
from fractions import Fraction as F
from math import lcm,gcd,prod
from pathlib import Path

PAIR_KEYS=("carry","gap_denominators","mode_lcm","required")
TAG="rd-shared-bank-v1"

def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()

def pack(full):
    z=copy.deepcopy(full);bank=z["actual_full_bank"]
    for row in bank["pairs"]:
        for k in PAIR_KEYS:del row[k]
    del bank["words"]
    del bank["overlap"]["fields"]["scaled"]
    bank["encoding"]=TAG
    return z

def restore(packed):
    z=copy.deepcopy(packed);bank=z["actual_full_bank"]
    assert bank.pop("encoding")==TAG
    M,H,mode=bank["M"],bank["H"],bank["mode"]
    T=[v["fields"] for v in bank["tower"]]
    overlap=bank["overlap"]["fields"];start,end=overlap["start"],overlap["end"]
    common=overlap["D"]
    assert all(common%t["D"]==0 for t in T[:end+1])
    overlap["scaled"]=[t["scaled"]*(common//t["D"]) for t in T[:end+1]]
    bank["words"]=[]
    for t in T[start:]:
        q,r=divmod(M*t["scaled"],t["D"])
        bank["words"].append(dict(type="Word",fields=dict(clock=t["n"],D=t["D"],
                                   scaled=t["scaled"],M=M,quotient=q,remainder=r,residue=q%M)))
    phases=[F(t["scaled"],t["D"])%1 for t in T]
    winding=[t["scaled"]//t["D"] for t in T]
    windows=[w["fields"] for w in bank["windows"]]
    for row in bank["pairs"]:
        i,j=row["i"],row["j"];n,m=start+i,start+j
        d0=phases[m]-phases[n];dH=phases[m+H]-phases[n+H]
        row["carry"]=16**H*(winding[m]-winding[n])-(winding[m+H]-winding[n+H])
        row["gap_denominators"]=[d0.denominator,dH.denominator]
        row["mode_lcm"]=lcm((mode*d0).denominator,(mode*dH).denominator)
        # The source marks and all reuses are retained, not recomputed
        # from an unverified factoring heuristic.
        witness=[v["witness"] for v in windows[i]["poles"]]
        reused=set(row["reused"])
        P=prod(w[0]**w[1] for w in witness if w is not None and w[0] not in reused)
        row["required"]=P//gcd(P,mode)
        assert row["mode_lcm"]%row["required"]==0
    return z

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("packed",type=Path);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--receipt",type=Path,required=True);a=p.parse_args()
    raw=a.packed.read_bytes()
    if raw[:2]==b"\x1f\x8b":raw=gzip.decompress(raw)
    receipt=json.loads(a.receipt.read_text())
    assert hashlib.sha256(raw).hexdigest()==receipt["packed_sha256"]
    expanded=canonical(restore(json.loads(raw)))
    assert hashlib.sha256(expanded).hexdigest()==receipt["raw_sha256"]
    a.out.write_bytes(expanded)
    print(receipt["raw_sha256"])
