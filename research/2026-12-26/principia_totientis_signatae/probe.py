"""Deterministic finite validation; all sign decisions are exact rational/integer."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import random
import totient as T

def encode(x):
    if isinstance(x,F):
        return str(x)
    raise TypeError(type(x).__name__)

def run():
    rng=random.Random(0x5196ED)
    prime_rows=[]
    for N in range(1,513):
        r=T.projective_counts(N)
        assert r["phi"]==sum(gcd(a,N)==1 for a in range(1,N+1))
        for s in (1,2,3):
            g=T.parity_bank(N,s)
            assert g["signed"]==F(r["phi"],r["psi"])**s
        prime_rows.append((N,r["plus"],r["minus"]))
    source=list(T.DB.CC.talisman_rows(T.DB.TC.SK.CT.birth_bound(4)))[-1]
    digest=sha256()
    signs=dict(positive=0,negative=0,zero=0,slope_disagreement=0)
    anchor_checks=0
    for i in range(512):
        x=2*rng.randrange(1,2**44)+1;n=rng.randrange(1,25)
        r=T.history(x,n,F(i%5-2,2),F(i%7+1,9))
        w=r["word"]
        z=x
        for a in r["labels"]:
            v=3*z+1
            z,rem=divmod(v,2**a)
            assert rem==0 and z%2
        sign=r["D"][-1]
        signs["positive" if sign>0 else "negative" if sign<0 else "zero"]+=1
        signs["slope_disagreement"]+=((w.P>w.H)!=(sign>0))
        p=T.talisman(r,source)
        anchor_checks+=p["native"] is not None
        digest.update(json.dumps([x,n,z,w.P,w.H,w.C,sign,r["S"][-1]]).encode()+b"\n")
    # Carry mutation swaps chronological valuations but keeps diagonal and parity factor.
    a,b=T.Chart.of(2,3,1),T.Chart.of(8,3,1)
    assert a.then(b).b==b.then(a).b and a.then(b).k!=b.then(a).k
    control=T.history(165,17)
    assert control["D"][-1]<0<control["charts"][-1].b
    src=T.talisman(control,source)
    assert src["packet"]["decoded"]==control["D"][-1]
    root=T.history(1,64);rail=T.history(2*4**64+1,64)
    assert root["charts"]==rail["charts"] and root["R"][-1]==0<rail["R"][-1]
    # Fresh independent finite cylinder certificates; no density-to-universal inference.
    hits,rows=T.cover(14,10,32,128)
    h=sha256()
    for w,c in hits:
        q=c["threshold"]
        assert w.source(q)>w.target(q)
        assert all(T.finite_descent(x,n)==n for _,x,n in c["exceptions"])
        h.update(json.dumps([w.labels,w.P,w.H,w.U,w.W,c]).encode()+b"\n")
    labels={w.labels for w,c in hits}
    assert len(labels)==len(hits)
    assert all(a[:i] not in labels for a in labels for i in range(len(a)))
    coupled=T.haar_gamma_signs(F(1,3))
    cells,tail=T.haar_finite_probe(F(1,3),1,6,5)
    haar={"V_sign":coupled["V"],"n_sign":coupled["n"],"joint_sign":coupled["joint"],
          "independent_sign":coupled["independent"],"finite_missing":tail,
          "finite_cells":{str(k):v for k,v in cells.items()}}
    return dict(haar_gamma=haar,projective_counts=len(prime_rows),prime_gamma_three_shapes=3*len(prime_rows),
                history_seed="0x5196ED",history_checks=512,actual_anchor_checks=anchor_checks,
                history_digest=digest.hexdigest(),signs=signs,
                hostile={"seed":165,"turns":17,"end":167,
                         "b":control["charts"][-1].b,"k":control["charts"][-1].k,
                         "signed":F(control["D"][-1],control["S"][-1]),
                         "threshold":T.tail_threshold(control["word"]),
                         "finite_patch":T.cylinder_certificate(control["word"],32,128)},
                root_rail={"depth":64,"same_chart":True,"root_residue":0,
                           "nonroot_residue":rail["R"][-1]},
                cover={"depth":14,"max_exponent":10,"patch_cap":32,"patch_budget":128,
                       "cylinders":len(hits),"rounds":rows,"digest":h.hexdigest()},
                prime_rows_digest=sha256(json.dumps(prime_rows).encode()).hexdigest(),
                scope="finite tests; no proof of eventual threshold crossing")
if __name__=="__main__":
    receipt=run()
    path=Path(__file__).with_name("receipt.json")
    path.write_text(json.dumps(receipt,default=encode,indent=2)+"\n")
    print(json.dumps({k:v for k,v in receipt.items() if k!="cover"},default=encode,indent=2))
    print("cover",json.dumps(receipt["cover"]["rounds"][-1],default=encode))
