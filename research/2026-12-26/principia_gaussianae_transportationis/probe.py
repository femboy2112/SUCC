"""Deterministic exact arithmetic receipts; scope is finite or conditional."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb,gcd
from pathlib import Path
from itertools import product
import json
import random
import gaussiana as G

def enc(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x).__name__)

def run():
    rng=random.Random(0x6A551)
    digest=sha256();codecs=0;root_count=0
    for n in range(1,7):
        keys=set()
        for a in product(range(1,6),repeat=n):
            m=G.mark(a);assert m not in keys;keys.add(m)
            assert G.decode(m)==a
            ad=G.address(m);assert ad["word"].replay(0)==ad["W"]
            assert G.rooted_stabilizer(m)==all(k==2 for k in a)
            root_count+=m.F0==0;codecs+=1
            digest.update(json.dumps([a,m.V,m.n,m.C,ad["U"],ad["W"]]).encode()+b"\n")
    source=list(G.DB.CC.talisman_rows(G.DB.TC.SK.CT.birth_bound(4)))[-1]
    port_checks=0
    for n in range(1,5):
        for a in product((1,2,3,6),repeat=n):
            m=G.mark(a);r=G.native_port(m,source)
            assert r["decoded"]==m.C;port_checks+=1
    h_digest=sha256();anchor=0;cov=0;floor_checks=0;floor_cert=0
    for j in range(256):
        x=2*rng.randrange(1,2**36)+1;n=rng.randrange(1,20)
        h=G.history(x,n,F(j%7-3,2),F(j%5+1,7),covariance=j<96)
        cov+=h["transported"] is not None
        p=G.TS.talisman(h["history"],source);anchor+=p["native"] is not None
        m=h["marks"][-1];l=h["lifts"][-1]
        d=G.descent_probe(x,n);floor_checks+=1
        floor_cert+=d["margin"]["grouped"]<1
        h_digest.update(json.dumps([x,n,h["history"]["x"][-1],m.V,m.C,
                          l["g"],l["e"],l["cross"],d["margin"]["grouped"]],default=enc).encode()+b"\n")
    fake=G.Mark(5,3,25)
    try:G.decode(fake)
    except ValueError:pass
    else:raise AssertionError("phantom cycle accepted")
    root=G.history(1,64,covariance=False)
    other=G.history(2*4**64+1,64,covariance=False)
    assert root["marks"]==other["marks"]
    assert root["history"]["R"][-1]==0<other["history"]["R"][-1]
    hostile=G.history(165,17,covariance=False)["history"]
    assert hostile["x"][-1]==167 and hostile["D"][-1]<0
    seam=G.sew([1,9],1)
    for J,B in zip(seam["J"],seam["bounds"]):
        assert G.DB.masked_seam(J,B,source,81,(2*B).bit_length()+1)["decoded"]==J
    guard=G.cycle_bank(16)
    for r in guard:
        n=r["n"]
        assert r["words"]==sum(comb(v-1,n-1) for v in r["budgets"])
        # Burnside count of positive compositions under rotation.
        fixed=0
        for v in r["budgets"]:
            for j in range(n):
                k=gcd(n,j);repeat=n//k
                if v%repeat==0:fixed+=comb(v//repeat-1,k-1)
        assert fixed==n*r["necklaces"]
        assert not r["integer_cycles"]
    d=G.descent_probe(27643,8);at11=G.envelope(d["labels"],11)
    assert at11["uniform"]<1<at11["coarse"]
    return dict(codec_count=codecs,codec_digest=digest.hexdigest(),root_words=root_count,
                native_word_ports=port_checks,chronology_count=256,anchor_count=anchor,
                covariant_count=cov,chronology_digest=h_digest.hexdigest(),
                floor_checks=floor_checks,floor_cert=floor_cert,
                fake_fixed_point={"P":fake.P,"H":fake.H,"C":fake.C,"x":5,"decode":"rejected"},
                root_rail_depth=64,hostile={"seed":165,"end":167,"D":hostile["D"][-1]},
                seam_control={"J":seam["J"],"delta":seam["delta"],"energy":seam["energy"]},
                guard={"cap":16,"rows":guard,"words":sum(r["words"] for r in guard),
                       "necklaces":sum(r["necklaces"] for r in guard)},
                descent={"example":27643,"end":22141,"labels":d["labels"],"floor11":at11},
                scope="finite tests and conditional estimates, not universal Collatz normalization")
if __name__=="__main__":
    r=run()
    Path(__file__).with_name("receipt.json").write_text(json.dumps(r,default=enc,indent=2)+"\n")
    print(json.dumps({k:v for k,v in r.items() if k!="guard"},default=enc,indent=2))
    print("cycle bank",r["guard"]["words"],r["guard"]["necklaces"])
