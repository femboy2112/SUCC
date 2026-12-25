"""Deterministic receipt: full exact small examples plus hashes of full replays.
All large carry is reproducible by the pinned inputs; no floating-point storage.
"""
import gzip
import hashlib
import json
from pathlib import Path
import embedding as E

def encoded(x):
    return json.dumps(E.V.S.serial(x),sort_keys=True,separators=(",",":")).encode()

def digest(x):
    return hashlib.sha256(encoded(x)).hexdigest()

def run():
    cases=[(0,1,12,0,12),(0,1,20,0,20),(0,1,35,0,35),
           (0,1,60,0,60),(0,1,100,0,100),(0,1,160,0,160),
           (3,2,100,7,90),(1,3,80,10,70),(0,1,60,50,1)]
    rows=[]
    for c in cases:
        x=E.row(*c);d=x["decode"]
        rows.append(dict(s=x["s"],k=x["k"],j=x["j"],J=x["J"],a=c[3],edges=c[4],
                         residual_bits=x["rails"]["M"].bit_length(),status=d["status"],
                         max_radius=d["max_radius"],gap_left=d["gap_left"],
                         gap_right=d["gap_right"],full_sha256=digest(x)))
    lags=[]
    for c in ((0,1,60,1,1),(0,1,60,2,1),(3,2,80,3,-2)):
        x=E.lag(*c)
        lags.append(dict(args=c,status=x["status"],full_sha256=digest(x)))
    return E.V.S.serial(dict(rows=rows,lags=lags,full_row=E.row(0,1,20),
                             full_lag=E.lag(0,1,20,1)))

def payload():
    return encoded(run())

if __name__=="__main__":
    p=Path(__file__).with_name("receipt.json.gz")
    p.write_bytes(gzip.compress(payload(),mtime=0))
    for row in run()["rows"]:
        print(row["s"],row["k"],row["j"],row["J"],row["status"])
