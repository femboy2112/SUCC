"""Finite exact receipts, independent literal replay, and negative controls."""
import argparse,random,json,hashlib
from fractions import Fraction as F
from pathlib import Path
import limitis as l
import lambda_gamma as lam

def digest(rows):
    h=hashlib.sha256()
    for r in rows:h.update((json.dumps(r,separators=(",",":"),default=str)+"\n").encode())
    return h.hexdigest()

def run():
    rng=random.Random(426019);heat=[];borwein=[];gamma=[];bridge=[];hostile=[];cycles=[];lamrows=[]
    for _ in range(512):
        x=rng.getrandbits(rng.randrange(1,128))|1;n=rng.randrange(1,25)
        w=l.wrapping(x,n);y=x;V=0
        for a in w["labels"]:
            y,v=l.literal(y);assert v==a;V+=v
        assert y==w["x"][-1] and V==w["V"]
        for aggregate in (False,True):
            h=l.heat_enclosure(w,aggregate)
            assert h["root"]==(y==1) and h["nonroot"]==(y!=1)
            heat.append((x,n,aggregate,y,str(h["epsilon"]),str(h["lo"]),str(h["hi"])))
        if len(w["plus"])<=10:
            b=l.borwein_mass(w["plus"],w["N"])
            assert (b==1)==(y==1);borwein.append((x,n,str(b)))
        for p in (1,2,4):
            g=l.moment_history(w,p,F(3,2))
            assert g["moments"]["plus"][-1]==sum(z**p for z in w["plus"])
            assert g["moments"]["minus"][-1]==sum(z**p for z in w["minus"])
            gamma.append((x,n,p,str(g["moments"]["plus"][-1]),str(g["moments"]["minus"][-1])))
    src=list(l.DB.CC.talisman_rows(l.DB.TC.SK.CT.birth_bound(4)))[-1]
    for _ in range(128):
        x=rng.getrandbits(rng.randrange(1,52))|1
        if x%3==0:x+=2
        w=l.wrapping(x,12)
        a,b=l.anchor_and_talisman(w,src)
        bridge.append((x,a["y1"],a["B"],a["V"],b["decoded"]))
    for d in (-81,81):
        b=l.DB.masked_seam(d,81,src,81,9)
        assert b["odd"]==0 and b["decoded"]==d
    for r in range(1,129):
        x=2**(r+1)-1;w=l.wrapping(x,r)
        assert w["labels"]==[1]*r and w["x"][-1]==2*3**r-1
        h=l.heat_enclosure(w)
        assert h["nonroot"]
        hostile.append((r,x,w["x"][-1],str(h["lo"]),str(h["hi"])))
    guard=l.cycle_guard(4096)
    assert guard["excluded"]
    # Certified finite threshold with arithmetic guard, exact finite-window tail.
    q=F(99,100);theta=l.cycle_threshold(guard["cap"]+1,q)
    witnesses=[];passes=0
    for x in range(1,2048,2):
        o=l.orbit_prefix(x,512)
        assert o["period"]==1 and o["repeat"]==1
        tau=o["tau"];m=l.exact_periodic_mass(o["prefix"],tau,1,q)
        E=sum(z*z for z in m.values())
        assert E==l.energy_lasso(tau,1,q) and m[1]==q**tau
        xs,_=l.raw_history(x,512);b=l.gamma_window(xs,q)
        assert b["energy"][0]<=E<=b["energy"][1]
        passes+=b["energy"][0]>theta
        witnesses.append((x,tau,str(E),str(b["energy"][0]),str(b["energy"][1])))
    for p in (1,2,3,5,7,11):
        for s in (1,2,3):
            q1=F(4,5);c=l.cyclic_gamma(q1,p,s)
            win=l.gamma_window([i%p for i in range(100)],q1,s)
            assert all(win["mass"][i]<=c[i]<=win["mass"][i]+win["tail"] for i in range(p))
            cycles.append((p,s,[str(v) for v in c]))
    chain=l.inverse_root_chain(128);q2=F(1,2);inv=[]
    for i,x in enumerate(chain):
        o=l.orbit_prefix(x,i+1);assert (o["period"],o["tau"],o["repeat"])==(1,i,1)
        assert l.exact_periodic_mass(o["prefix"],i,1,q2)[1]==q2**i
        inv.append((x,i,str(q2**i)))
    for q3 in (1,2,3):
        for s in (0,1,2,3):
            nf,n=lam.gamma(s,q3,[1,2,1]);assert nf==l.GC.apply(s,F(q3),[1,2,1])
            lamrows.append((q3,s,nf,n))
    assert lam.step(lam.OMEGA)==lam.OMEGA
    assert lam.norm(lam.OMEGA,32)[0] is None
    return dict(seed=426019,heat=dict(count=len(heat),digest=digest(heat)),
                borwein=dict(count=len(borwein),digest=digest(borwein)),
                gamma=dict(count=len(gamma),digest=digest(gamma)),
                anchor_talisman=dict(count=len(bridge),digest=digest(bridge),aliases=[-81,81]),
                all_one_growth=dict(count=len(hostile),digest=digest(hostile)),
                period_guard={**{k:v for k,v in guard.items() if k!="bounds"},
                    "bound_digest":digest(enumerate(guard["bounds"],1))},
                threshold_probe=dict(q="99/100",pmin=4097,count=len(witnesses),passes=passes,
                              digest=digest(witnesses)),
                synthetic_cycle_gamma=dict(count=len(cycles),digest=digest(cycles)),
                inverse_root_chain=dict(count=len(inv),digest=digest(inv)),
                lambda_gamma=dict(rows=lamrows,omega_control=True),
                status="PROVED LOCAL and finite guard; global Collatz OPEN")
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--receipt",type=Path);args=ap.parse_args()
    data=run();s=json.dumps(data,indent=2,default=str)+"\n"
    if args.receipt:args.receipt.write_text(s)
    print(s)
