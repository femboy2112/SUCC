"""Deterministic exact receipts. No finite test is a universal stopping proof."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import random
import fibren as R

def enc(z):
    if isinstance(z,F):return str(z)
    raise TypeError(type(z).__name__)

def run():
    rng=random.Random(0xF1B13)
    t=R.block_tape(17)
    a=R.addresses(t)
    prefix=R.prefix_bound(t[-1]["word"])
    gamma=R.block_gamma(t,F(3,2),F(2,7))
    source=list(R.DB.CC.talisman_rows(R.DB.TC.SK.CT.birth_bound(4)))[-1]
    ports=R.native_ports(t,source)
    bounds=R.bipolar_limits(t)
    # Direct finite paths from both signed and fractional representatives,
    # in the same exact binary congruence class.
    replays=0;negative=0
    for r in t[1:]:
        x=r["address"]["x"];m=r["mark"]
        for d in (1,3,5,7,11):
            for z in (-3,-1,0,2):
                p=d*x+2*m.P*z
                h=R.rational_replay(p,d,r["word"])
                assert h["matched"]==m.n
                assert h["numerators"][-1]==(m.H*p+d*m.C)//m.P
                assert all(abs(v)<=2*abs(p)+F(842*d,13) for v in h["numerators"])
                replays+=1;negative+=p<0
    # Independent signed basis and phase controls.
    for j in range(2048):
        n=rng.randrange(1,2**40);V=rng.randrange(n,4*n);k=rng.randrange(1,35)
        d=R.coordinates(n,V,k);e=R.coordinates(n,V,k+1)
        assert d["D"]+d["next_D"]==e["next_D"]
    brackets={}
    for m in (11,12,13,29):
        brackets[str(m)]={}
        for cap in (34,128,1024):
            z=R.farey(m,cap)
            brackets[str(m)][str(cap)]=dict(lower=z["lower"],upper=z["upper"],
                lower_factor=z["lower_factor"],upper_factor=z["upper_factor"])
    digest=sha256();native=0;cov=0;descents=0
    for j in range(256):
        x=2*rng.randrange(1,2**36)+1;n=rng.randrange(1,22)
        h=R.GT.history(x,n,F(j%7-3,2),F(j%5+1,7),covariance=j<48)
        cov+=h["transported"] is not None
        native+=R.GT.TS.talisman(h["history"],source)["native"] is not None
        probe=R.GT.descent_probe(x,n)
        E=R.rank_coercivity(probe["labels"])
        S=R.conditional_gate(13,(703,1137),probe["labels"])
        descents+=probe["first_descent"] is not None
        digest.update(json.dumps([x,n,probe["terminal"],E["E"],S["D"]]).encode()+b"\n")
    # Exact finite bound sanity; a rational seed may match arbitrarily long
    # prefixes as its height grows, but there is no common fixed rational seed.
    core={x:R.LC.raw_history(x,32)[0].index(1) for x in (1,3,5,7,9,11)}
    r=dict(blocks=[dict(k=r["k"],n=r["mark"].n,V=r["mark"].V,
                       minimum_floor=r["minimum_floor"],phase24=r["lift"]["phase24_cross"],
                       carry_bits=r["mark"].C.bit_length()) for r in t],
           prefix_bound_checks=len(prefix),block_source_digest=sha256(
               json.dumps(a).encode()).hexdigest(),
           block_ports=len(ports),gamma_lanes=len(gamma["raw"]),gamma_block_count=len(t),
           phase_period=R.phase_period()[0],basis_checks=2048,
           rational_prefix_replays=replays,negative_replays=negative,
           rational_horizon_example=R.rational_horizon(1,1),
           oily_floor=R.oily_floor(),limits=bounds,
           farey=brackets,finite_core=core,actual_history_checks=256,unit_anchors=native,
           covariant_checks=cov,observed_first_descents=descents,history_digest=digest.hexdigest(),
           scope="exact local construction, conditional descent gates, and proof of nonrationality of the specific infinite Fibonacci address; no universal Collatz proof")
    return r

if __name__=="__main__":
    r=run()
    Path(__file__).with_name("receipt.json").write_text(json.dumps(r,default=enc,indent=2)+"\n")
    print(json.dumps({k:v for k,v in r.items() if k not in ("farey","limits","blocks")},default=enc,indent=2))
    print("limiting intervals",r["limits"]["display_even"],r["limits"]["display_odd"])
    print("Fibonacci budgets",[(r["n"],r["V"],r["minimum_floor"]) for r in r["blocks"]])
