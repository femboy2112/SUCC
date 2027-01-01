"""Reproducible exact receipts. Run with PYTHONPATH=. from SUCC root."""
import json,hashlib,random,sys
from fractions import Fraction as F
from observational_succ.talisman_primitive_curvature import *
from observational_succ.talisman_causal_machine import odd_arrow
from observational_succ.talisman_causal_adiabaticity import moving_alias
sys.set_int_max_str_digits(0)
RECHARGE=1019891130781558844585109780060143145404810420035
RETREAT=268932414164392776572772172233326412733
TRIPLE=133554870028580552267027101660698150873

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [cv(v) for v in x]
    return x

def enc(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))

def raw(x,n):
    # Independently compute v2 by low bit and v3 by integer division.
    states=[x];A=[0];letters=[];live=[];previous=0
    for i in range(n+1):
        t=3*x+1;a=(t&-t).bit_length()-1;y=t>>a;letters.append(a)
        if i==n:break
        A.append(A[-1]+a);states.append(y)
        sig=1 if a%2 else -1;z=y+sig
        if z:
            p=(z&-z).bit_length()-1;u=z>>p;h=0
            while u%3==0:h+=1;u//=3
            c=min(i+1,h)
            if y!=1 and c>previous+1:live.append((i+1,p,h,u,sig))
        else:c=i+1
        previous=c;x=y
    return states,A,letters,live

def run():
    stats=dict(traces=0,arrows=0,links=0,recharges=0,retreats=0,zero_frames=0,
               windows=0,alias_controls=0,marked_pairs=0)
    groups={};details=[]
    def receipt(kind,obj):
        g=groups.setdefault(kind,[0,hashlib.sha256()])
        g[0]+=1;g[1].update(hashlib.sha256(enc(obj).encode()).digest())
    def trace(x,n,kind,detail=False):
        T=curvature_trace(x,n);xs,A,letters,live=raw(x,n)
        # Raw gate independently selects actual same live events.
        assert len(live)==len(T["links"])+1 or not live and not T["links"]
        stats["traces"]+=1;stats["arrows"]+=n;stats["links"]+=len(T["links"])
        stats["zero_frames"]+=sum(r["zero"] for r in T["frames"])
        for k,r in enumerate(T["frames"]):
            assert (r["state"],r["rank"],r["letter"],r["Q"])==(xs[k],(xs[k]-1)//2,letters[k],F(2**A[k],3**k))
            assert r["Z"]==r["Q"]*(xs[k]-F(1,2**letters[k]-3))
        links=[]
        for L,a,b in zip(T["links"],live,live[1:]):
            i,p,h,u,s=a;j,pp,hh,v,t=b
            assert L["clocks"]==(i,j) and L["depths"]==((p,h),(pp,hh))
            assert L["primitive_gain"]==F(v,u)
            assert L["normalized_gain"]==F(2**A[j]*(xs[j]+t)*3**i,2**A[i]*(xs[i]+s)*3**j)
            assert L["branch_gain"]==F(3**(j-i),2**(A[j]-A[i]))
            assert L["reserve_gain"]==F(2**p*3**h,2**pp*3**hh)
            stats["recharges"]+=v>u
            stats["retreats"]+=bool(L["native"]["renewal"]["frontier_retreat"])
            links.append({k:L[k] for k in ("clocks","depths","primitive_gain","normalized_gain","branch_gain","reserve_gain","frame_gain","pole_gain","port_gain","args")})
        stop=T["native"]["distinct_prefix"]["stop"]
        if xs[stop]==1:stop-=1
        W=None
        if stop>=0:
            W=work_window(T,0,stop);stats["windows"]+=1
            assert W["gamma_tail_cap"] is not None
        record=dict(origin=x,n=n,states=xs,letters=letters,live=live,links=links,
                    window=W,frames=T["frames"],steps=T["steps"])
        receipt(kind,record)
        if detail:
            details.append(dict(origin=x,n=n,links=links,peak=max(xs),distinct_stop=stop,
                                gamma_flux_roof=W["gamma_flux_roof"] if W else None,
                                gamma_pressure_roof=W["gamma_pressure_roof"] if W else None))
        return T
    for x,n in ((RECHARGE,133),(RETREAT,109),(TRIPLE,10),(837799,70),(1,6)):
        trace(x,n,"discovery",True)
    for x in range(1,64,2):trace(x,16,"small_control")
    rng=random.Random(202612312211)
    for _ in range(48):trace(rng.getrandbits(160)|1,96,"fresh_holdout")
    for k in (2**10,2**20,2**80):
        a=moving_alias(RECHARGE,133,k);T=trace(RECHARGE+a["shift"],133,"alias")
        L=T["links"][-1];assert L["frame_gain"]==F(59049,16384) and L["primitive_gain"]>F(18,5)
        stats["alias_controls"]+=1
        details.append(dict(alias_rank=k,shift=a["shift"],gain=L["primitive_gain"],normalized=L["normalized_gain"]))
    for x,n in ((TRIPLE,10),(1,6),(18207,16)):
        Z=curvature_zappa(x,n,6);stats["marked_pairs"]+=len(Z["events"])
        receipt("zappa",dict(weights=Z["weights"],spectra=Z["spectra"],events=Z["events"]))
    assert stats["recharges"] and stats["retreats"] and stats["zero_frames"]
    print(enc(dict(stats=stats,records=sum(v[0] for v in groups.values()),
                   categories={k:dict(count=v[0],sha256=v[1].hexdigest()) for k,v in groups.items()},details=details)))

if __name__=="__main__":run()
