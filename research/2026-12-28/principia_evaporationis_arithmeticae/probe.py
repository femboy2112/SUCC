"""Deterministic hostile and independent literal replay receipt.

Optional --raw writes all marked holdout frames (not needed to regenerate digest).
Run from repository root with PYTHONPATH=. .
"""
import argparse
from dataclasses import asdict
from fractions import Fraction as Q
from hashlib import sha256
import json
from random import Random
import evaporation as e


def wire(v):
    if isinstance(v,Q):return str(v)
    if hasattr(v,"__dataclass_fields__"):return wire(asdict(v))
    if isinstance(v,dict):return {str(k):wire(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [wire(x) for x in v]
    return v


def canonical(v):
    return json.dumps(wire(v),sort_keys=True,separators=(",",":")).encode()


def literal(m,n):
    x=2*m+1;P=H=1;C=0;out=[(x,P,H,C)];a=[]
    for _ in range(n):
        z=3*x+1;k=0
        while z%2==0:z//=2;k+=1
        C=3*C+P;P<<=k;H*=3;x=z
        out.append((x,P,H,C));a.append(k)
    return out,a


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--raw");args=ap.parse_args()
    rng=Random(0xEAA20261228);data=[];gap=0;exhaust=0;activity=0;gamma=0;ports=0
    for i in range(384):
        m=rng.randrange(1,2**17);fs,rows=e.history(m,32);literal_rows,labels=literal(m,32)
        first=next(j for j,f in enumerate(fs) if f.q==0)
        exhaust+=int(fs[first].live!=0)
        for j,f in enumerate(fs):
            assert (f.x,f.word.P,f.word.H,f.word.C)==literal_rows[j]
            assert f.word.labels==tuple(labels[:j])
            assert e.inverse(f.live,f.word.labels)==m
            if f.live:
                gap+=1
                assert f.strain>=Q(f.x0,3)
        limit=next((j for j,f in enumerate(fs) if f.live==0),len(fs))
        if limit>1:
            e.activity(fs[:limit]);activity+=1
        if i<48:
            e.gamma_receipt(fs,rows,Q(5,3),Q(-3,7));gamma+=1
        f=fs[-1];p=e.ports(32,f.word.V,2**17-1)
        dec=e.decode_ports(32,f.word.V,2**17-1,f.B%2**p["binary"],f.B%3**p["ternary"])
        assert (dec["source"],dec["live"],dec["C"],dec["B"])==(m,f.live,f.word.C,f.B)
        ports+=1
        data.append(dict(source=m,frames=fs,exhaustion_cut=first))
    paid=[]
    for _ in range(48):
        m=rng.randrange(1,16);n=4+rng.randrange(3);f=e.history(m,n)[0][-1]
        p=e.ports(n,f.word.V,15)
        receipt=e.paid_decode(f,15,p["birth"])
        assert receipt["decoded"]["word"]==f.word
        if p["birth"]:
            try:e.paid_decode(f,15,p["birth"]-1)
            except ValueError:pass
            else:raise AssertionError("early admission")
        paid.append(receipt)
    budgets=[]
    for m,n in ((13,41),(351,62),(5043,66),(39,11)):
        fs,_=e.history(m,n);b=e.ancestor_budget(m,n)
        # Independent literal complete finite bank, all arrival depths <= cut.
        seen={};curr=list(range(m+1));checks=0
        for j,r in enumerate(b):
            for z,y in enumerate(curr):
                old=seen.get(y)
                if old is None or z<old[0]:seen[y]=(z,j)
            assert seen[r["end"]]==(r["least"],r["arrival"])
            checks+=len(curr)
            next_curr=[]
            for y in curr:
                z=6*y+4
                while z%2==0:z//=2
                next_curr.append((z-1)//2)
            curr=next_curr
        budgets.append(dict(source=2*m+1,first_payload_zero=next(j for j,f in enumerate(fs) if not f.q),
                            literal_bank_checks=checks,first_correction=next((r["n"] for r in b if r["innovation"]),None),
                            innovations=[r for r in b if r["innovation"]],final=b[-1]))
    hostile=[]
    for r in (2,5,17,53,127,191):
        m=2**r-1;f=e.history(m,r)[0][-1]
        assert f.q==0 and f.live==3**r-1 and f.strain>m
        hostile.append(f)
    canonical_examples=[]
    for m,n in ((0,4),(1,4),(6,4),(7,8)):
        fs,rows=e.history(m,n);canonical_examples.append(dict(source=m,frames=fs,gamma=e.gamma_receipt(fs,rows)))
    E=e.ensemble({0:1,1:2,6:3,7:1,13:2,31:5},8)
    output=dict(status="FINITE_EXACT_RECEIPT_NO_UNIVERSAL_CAPTURE",seed=hex(0xEAA20261228),
                holdout=dict(sources=len(data),turns=32*len(data),nonzero_gap_checks=gap,
                             payload_zero_nonroot=exhaust,nonroot_activity_checks=activity,
                             gamma_inversions=gamma,direct_ports=ports,raw_sha256=sha256(canonical(data)).hexdigest()),
                paid_talisman=paid,cohort_budgets=budgets,all_one_controls=hostile,
                canonical_examples=canonical_examples,entropy_example=E)
    if args.raw:
        with open(args.raw,"wb") as h:h.write(canonical(data)+b"\n")
    print(json.dumps(wire(output),sort_keys=True,indent=2))


if __name__=="__main__": main()
