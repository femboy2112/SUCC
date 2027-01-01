"""Deterministic receipt; --full emits complete marked JSONL before summary."""
import sys,json,argparse,hashlib,random
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_residual_transport import *
from observational_succ.talisman_causal_machine import odd_arrow
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,complex):return [x.real,x.imag]
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x
def enc(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))
def dig(x):return hashlib.sha256(enc(x).encode()).hexdigest()

def direct(x,n):
    z=x;eta=None;live=[]
    for i in range(n):
        a,y=odd_arrow(z)
        if y==1:eta=-1;z=y;continue
        if eta is not None and z>1:
            c=min(i,vp(z+eta,3));u=(1+(1 if a%2 else -1)*2**a)//3
            if c and c<i and z+u and vp(z+u,3)>c:
                live.append((i,c,min(i-c,vp(z+u,3)-c)))
        eta=1 if a%2 else -1;z=y
    return live

def brute(g):
    A,B=g["old"],g["new"];e=A["c"]+A["s"];f=B["c"]+B["s"]
    q=2**B["offset"]["letter"]*3**max(e,f-g["gamma"]["n"])
    old=both=0
    for k in range(q):
        x=g["source_residue"]+g["source_period"]*k
        y=g["target_residue"]+2*g["gamma"]["H"]*k
        if x%A["modulus"]==A["residue"]:
            old+=1;both+=y%B["modulus"]==B["residue"]
    assert (F(both,q),F(both,old))==(g["joint_word_density"],g["conditional_old_density"])
    return dict(period=q,old=old,both=both)

def run(quick,full):
    sums={};details=[];counts=dict(live=0,links=0,retreat_clocks=0,gate_compatible=0,gate_incompatible=0,gate_extra=0)
    def rec(kind,data,detail=None):
        h=dig(data);a=sums.setdefault(kind,[0,hashlib.sha256()])
        a[0]+=1;a[1].update(bytes.fromhex(h))
        if full:print(enc(dict(kind=kind,digest=h,record=data)))
        if detail is not None:details.append(dict(kind=kind,digest=h,summary=detail))
    def trace(x,n,detail=False):
        T=transport_trace(x,n);A=[(i,r["residual"]["ternary_depth"],r["formal_unlock"]) for i,r in enumerate(T["native"]["rows"]) if r["live_revelation"]]
        assert A==direct(x,n)
        B=T["blocks"];counts["live"]+=len(A);counts["links"]+=len(B);counts["retreat_clocks"]+=sum(len(b["additional_clocks"]) for b in B)
        rec("trace",T,dict(origin=x,n=n,live=A,links=[{k:b[k] for k in ("i","j","mode","signed_carry","old_frontier","new_frontier","additional_clocks","primitive_price","gamma_price")} for b in B]) if detail else None)
        return T
    for eta,c,s in product(SIGNS,range(1,3 if quick else 4),range(1,3 if quick else 5)):
        C=resonance_cylinder(eta,(1 if eta==1 else 2)+3**c,s);rec("exact_characters",fibre_characters(C))
    for m in range(1,4 if quick else 10):
        for j in range(6*m):rec("lift",lift_character(m,j))
    for x in range(1,32 if quick else 512,2):trace(x,16)
    triple=133554870028580552267027101660698150873
    retreat=268932414164392776572772172233326412733
    T=trace(triple,10,True);R=trace(retreat,109,True)
    rng=random.Random(601231)
    for _ in range(4 if quick else 64):trace(rng.getrandbits(96)|1,48)
    for b in R["blocks"]:
        g=b["gate"];A,B=g["old"],g["new"]
        for s,t in product(range(1,3 if quick else 4),range(1,4 if quick else 6)):
            def change(C,h):return resonance_cylinder(C["offset"]["old_sign"],C["offset"]["letter"],h)
            G=transport_gate(change(A,s),g["gamma"]["word"],change(B,t))
            N=brute(G);counts["gate_compatible" if G["compatible"] else "gate_incompatible"]+=1
            counts["gate_extra"]+=bool(G["compatible"] and G["extra_ternary"])
            rec("gates",dict(gate=G,count=N))
    assert counts["gate_compatible"] and counts["gate_incompatible"] and counts["retreat_clocks"]
    for x,n in ((triple,10),(1,6),(18207,16)) if not quick else ((triple,10),(1,6)):
        Z=transport_zappa(transport_history(x,n),6);rec("marked_zappa",Z)
    C=resonance_cylinder(1,4,1)
    f=(1,-2,3,2j,0,4);v=fibre_injection(C,f);a=dft(v);b=fibre_transform(C,f)
    err=max(abs(x-y) for x,y in zip(a,b));assert err<1e-12
    rec("numeric_fibre",dict(cylinder=C,amplitudes=f,actual=a,prediction=b,error=err))
    for values,t,e in product((f,v,(1,)*6,(0,1,0,0,0,-1)),(.4,1.,2.3),(0,1)):
        q=theta_reflection(values,t,e);assert q["discrepancy"]<1e-10
        rec("numeric_theta",dict(modulus=len(values),values=values,t=t,parity=e,result=q))
    print(enc(dict(quick=quick,counts=counts,records=sum(a[0] for a in sums.values()),categories={k:dict(count=v[0],sha256=v[1].hexdigest()) for k,v in sums.items()},details=details)))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--quick",action="store_true");p.add_argument("--full",action="store_true");a=p.parse_args();run(a.quick,a.full)
