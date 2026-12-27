"""Deterministic receipt: exact relations, finite controls, independent replays."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from collections import Counter
import hashlib
import json
import random
import cordarum as C

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()

def receipt():
    exhaustive=[];classes=Counter()
    for n in range(1,6):
        for w in product(range(1,5),repeat=n):
            car=C.carrier(w);m=car["mark"];z=C.sigma_mark(m)
            assert z==C.GT.mark(C.sigma(w)) and C.unsigma(C.GT.decode(z))==w
            q=(7*n+sum(w))%11
            left,right=C.report(w,q)
            out=C.decode_reports(left,right)
            assert out["word"]==w and out["q"]==q
            assert 13*m.n-8*m.V==89*car["L"]-55*car["L1"]
            classes[(m.V,m.n,car["lift"])]+=1
            exhaustive.append((w,m.V,m.n,m.C,car["L"],car["L1"],z.V,z.n,z.C,
                               car["lift"].c,car["lift"].runs,car["lift"].char(),left,right,out["x"],out["y"]))
    # Negative control distinguishes real chronology and full modular image.
    aliases=[]
    for w in ((1,2),(2,1),(8,16),(16,8)):
        car=C.carrier(w);m=car["mark"];a=C.decode_reports(*C.report(w,0))
        aliases.append(dict(word=w,V=m.V,n=m.n,C=m.C,L=car["L"],L1=car["L1"],
                            matrix=car["lift"].matrix(),lift=(car["lift"].c,car["lift"].runs),
                            chi=car["lift"].char(),x=a["x"],y=a["y"]))
    assert aliases[-1]["lift"]==aliases[-2]["lift"] and aliases[-1]["C"]!=aliases[-2]["C"]
    # Distinct from bounded synthetic words: literal seeds and deeper realized chronology.
    rng=random.Random(0xC0DCAFE)
    holdouts=[]
    for _ in range(256):
        x=2*rng.randrange(2**60)+1;n=rng.randrange(8,27)
        w,y=C.CU.actual_word(x,n);m=C.GT.mark(w);ad=C.GT.address(m)
        q=((x-1)//2-ad["U"])//m.P
        z=C.decode_reports(*C.report(w,q))
        assert (z["x"],z["y"],z["word"])==(x,y,w)
        s=C.sigma_mark(m);v=C.sigma(w)
        assert C.GT.decode(s)==v
        holdouts.append((x,y,w,m.C,q,s.V,s.n,s.C))
    bank=[]
    for V,n in product(range(24),repeat=2):
        p=C.phase_orbit(V,n)
        assert C.rank_from_residues(*p[:2])==(V,n)
        assert C.phase_orbit(V+n,V)==p[1:]+p[:1]
        bank.append((V,n,p))
    src=C.native_source();ports=[]
    for w in ((1,2),(2,1),(8,16),(16,8),(4,1,5),(2,1,2,1,1,2),(7,8,1,2,1,4)):
        for v in (w,C.sigma(w)):
            m=C.GT.mark(v);p=C.port(v,src)
            assert p["decoded"]==m.C and p["root_defect"]["decoded"]==m.F0
            ports.append((v,m.V,m.n,m.C,p["decoded"],m.F0,p["root_defect"]["decoded"]))
    gamma=[]
    for w in ((1,2),(2,1),(8,16),(16,8),(4,1,5),(2,1,2,1,1,2)):
        for rho,s in ((Q(2,7),Q(1,2)),(Q(1,3),Q(-3,2))):
            raw,fil,out=C.gamma_tape(w,s,rho)
            assert raw==out
            gamma.append((w,rho,s,raw,fil))
    attract=[]
    for w in ((1,),(2,),(3,7,2),(8,16),(1,5,1)):
        for j in range(1,10):
            v=C.iter_sigma(w,j)
            p=C.FR.block_tape(j+1)[-1]
            assert v[:len(p["word"])]==p["word"]
            a=C.GT.address(C.GT.mark(v));b=p["address"]
            assert (a["x"]-b["x"])%(2*b["word"].P)==0
            attract.append((w,j,len(v),a["x"],2*b["word"].P))
    osc={}
    for d in (1,2,8,12,13,24,26):
        a=C.fock(d,48);assert a==C.fock_log(d,48)
        osc[str(d)]=dict(vacuum=str(C.vacuum(d)),head=a[:8],digest=digest(a))
    fock=C.matched_fock([((8,16),0),((16,8),0)],24,4)
    neutral=[d for d in range(1,121) if C.neutral(d)]
    assert neutral==[24,48,72,96,120]
    assert C.fib_monodromy().char()==0
    return dict(scope="finite exact model, not physical or global proof",
        exhaustive=dict(words=len(exhaustive),same_rank_lift_classes=len(classes),
                        collided_classes=sum(x>1 for x in classes.values()),digest=digest(exhaustive)),
        literal_seed_holdouts=dict(count=len(holdouts),digest=digest(holdouts)),
        phase_bank=dict(count=len(bank),period=24,digest=digest(bank)),
        talisman=dict(count=len(ports),digest=digest(ports)),
        gamma=dict(count=len(gamma),digest=digest(gamma)),
        attractor_prefix=dict(count=len(attract),digest=digest(attract)),
        aliases=aliases,oscillators=osc,level_match=fock,neutral=neutral,
        spoof_seam=dict(good=C.GT.sew([1,1],1)["J"],fake=C.GT.sew([1,9],1)["J"]),
        hyperbolic=dict(matrix=C.fib_monodromy().matrix(),character=C.fib_monodromy().char(),
                        native_turn_trace_square=str(C.trace_square(1))),
        source_boundary="actual parent source mirror; full root/CI not certified")

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True,default=str))
