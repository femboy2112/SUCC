"""Deterministic full rational replay and compact receipt."""
import gzip
import hashlib
import json
from pathlib import Path
import distribution as D

def encoded(x):
    return json.dumps(D.V.S.serial(x),sort_keys=True,separators=(",",":")).encode()

def digest(x):return hashlib.sha256(encoded(x)).hexdigest()

def run():
    cases=((0,1,20,0,1),(0,1,35,1,1),(0,1,60,2,1),(3,2,80,3,-2),(0,1,160,1,1))
    summaries=[]
    for c in cases:
        b=D.native_bank(*c);d=D.density(b,D.Q(-1,c[2]),D.Q(2,c[2]),2);o=D.order_budget(b)
        summaries.append(dict(args=c,J=b["J"],primes=len(b["packet"]),
            loss=o["mean_loss"],loss_cap=o["mean_loss_cap"],order_generic=o["generic_mean_cap"],
            heavy_loss=len(o["exceptional_columns"]),local_bound=d["local_bound"],
            selected_range=d["selected_exact_range"],selected_list_bound=d["selected_list_bound"],
            selected_discrepancy=d["selected_discrepancy"]["max_discrepancy"],
            full_bank_sha256=digest(b),full_density_sha256=digest(d),full_order_sha256=digest(o)))
    disks=[]
    for R in (5,10,25,40):
        for c in ((0,0),(D.Q(3,2),D.Q(-5,3))):
            p=D.gaussian_disk(R,c)
            disks.append(dict(R=R,center=c,split=sum(z[3]=="split" for z in p),
                              inert=sum(z[3]=="inert" for z in p),ramified=sum(z[3]=="ramified" for z in p),
                              points_sha256=digest(p)))
    birth=D.gaussian_births(56,2)
    controls=[D.fiber_control(0,1,j) for j in (20,60,100,160)]
    small=D.native_bank(0,1,20,1)
    return dict(summaries=summaries,disks=disks,gaussian_birth=birth,controls=controls,
                full_small_bank=small,full_small_density=D.density(small,D.Q(-1,20),D.Q(1,10),2),
                full_small_order=D.order_budget(small))

def payload():return encoded(run())

if __name__=="__main__":
    Path(__file__).with_name("receipt.json.gz").write_bytes(gzip.compress(payload(),mtime=0))
    for z in run()["summaries"]:
        print(z["args"],"protected primes",z["primes"],"loss",float(z["loss"]),
              "selected",z["selected_range"],"list cap",z["selected_list_bound"])
