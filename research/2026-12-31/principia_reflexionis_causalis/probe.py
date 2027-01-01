"""Exact arithmetic receipts and independent small ambient comparisons."""
import sys,json,argparse,hashlib,random
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_causal_reflection import *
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

def raw_check(T):
    # Independent actual accelerated arithmetic, not the affine residual code.
    x=T["native"]["origin"];w=T["native"]["native"]["native"]["native"]["word"]
    row=[x]
    for a in w:
        b,y=odd_arrow(row[-1]);assert a==b;row.append(y)
    for L in T["links"]:
        B=L["native"];G=L["gate"];A=G["pair"];i,j=B["i"],B["j"]
        x0,xstep=G["source_integer"];y0,ystep=G["target_integer"]
        assert (x0+xstep*L["rank"],y0+ystep*L["rank"])==(row[i],row[j])
        assert rank_value(A,L["rank"])==((row[i]+G["source_anchor"])//3**G["source_depth"],
                                          (row[j]+G["target_anchor"])//3**G["target_depth"])
        # Compare the whole paid word, including the exact outgoing letter.
        for q in (0,1,2,5,6,13):
            z=x0+xstep*q
            assert z>0 and z%2
            for a in w[i:j]:
                aa,z=odd_arrow(z);assert aa==a
            assert z==y0+ystep*q
            assert odd_arrow(z)[0]==G["gate"]["new"]["offset"]["letter"]
    return len(row)

def brute_parity(A,d):
    # Independent direct finite matrix in physical integer representatives.
    m,n=d*A["L"],d*A["M"];U={(y%n,x%m) for x,y in (rank_value(A,k) for k in range(d))}
    def u(j,k):return int((j%n,k%m) in U)
    H=tuple(tuple(sum(F((u(j,k)+(-1)**h*u(j,-k)+(-1)**e*u(-j,k)+(-1)**(e+h)*u(-j,-k))**2,16)
                       for j,k in product(range(n),range(m))) for h in (0,1)) for e in (0,1))
    C=sum((u(-j,k)-u(j,-k))**2 for j,k in product(range(n),range(m)))
    return H,C

def run(quick,full):
    C={};details=[];stats=dict(traces=0,links=0,joins=0,raw_commutes=0,raw_noncommutes=0,
                              comparison_pole_changes=0,actual_pole_changes=0,nonunit_joins=0,actual_head_links=0)
    def rec(kind,data,detail=None):
        h=dig(data);a=C.setdefault(kind,[0,hashlib.sha256()])
        a[0]+=1;a[1].update(bytes.fromhex(h))
        if full:print(enc(dict(kind=kind,digest=h,record=data)))
        if detail is not None:details.append(dict(kind=kind,digest=h,summary=detail))
    def trace(x,n,kind,detail=False):
        T=reflect_trace(x,n);N=raw_check(T)
        stats["traces"]+=1;stats["links"]+=len(T["links"]);stats["joins"]+=len(T["joins"])
        for B in T["links"]:
            stats["raw_commutes" if B["parity"]["commutes"] else "raw_noncommutes"]+=1
            stats["actual_head_links"]+=B["actual_in_head"]
            for k,which in (("unit_poles","comparison_pole_changes"),("actual_poles","actual_pole_changes")):
                stats[which]+=B[k][0]["res_zero"]!=B[k][1]["res_zero"]
        for J in T["joins"]:
            A=J["join"];stats["nonunit_joins"]+=min(A["first_rank_image_size"],A["second_rank_image_size"])<6
            rec("shift_composition",shift_composition(A["first"],A["second"],2,1,6))
        rec(kind,T,dict(origin=x,n=n,raw_clocks=N,links=[dict(i=b["native"]["i"],j=b["native"]["j"],
                        pair=b["gate"]["pair"],cell=b["cell"],parity=b["parity"],poles=b["unit_poles"],
                        actual_poles=b["actual_poles"],head=b["head"]) for b in T["links"]]) if detail else None)
        return T
    for a,L,b,M in product(range(-1,2 if quick else 4),range(1,3 if quick else 4),
                           range(-1,2 if quick else 4),range(1,3 if quick else 4)):
        A=affine_pair(a,L,b,M);p=parity_certificate(A,6);H,c=brute_parity(A,6)
        assert (H,c)==(p["sector_hs_squared"],p["commutator_hs_squared"])
        rec("parity_controls",dict(pair=A,certificate=p,direct=(H,c)))
    for A,d in ((affine_pair(1,2,-1,3),6),(affine_pair(0,2,0,3),3),(affine_pair(-3,3,5,2),6)):
        m,n=d*A["L"],d*A["M"]
        for k in range(m):
            v=tuple(int(j==k) for j in range(m));direct=reflector(rank_apply(A,reflector(v),d=d))
            terms=tuple(completed_kernel(A,j,k,d) for j in range(n))
            vals=tuple(map(kernel_value,terms));err=max(abs(x-y) for x,y in zip(vals,direct))
            assert err<1e-12
            rec("dual_kernel_columns",dict(pair=A,d=d,k=k,direct=direct,terms=terms,error=err))
    triple=133554870028580552267027101660698150873
    retreat=268932414164392776572772172233326412733
    T=trace(triple,10,"discovery_trace",True);R=trace(retreat,109,"discovery_trace",True)
    for x in range(1,16 if quick else 128,2):trace(x,16,"small_trace")
    rng=random.Random(202612310137)
    for _ in range(4 if quick else 96):trace(rng.getrandbits(128)|1,64,"holdout_trace")
    for P,e,s in product([affine_pair(1,3,-2,5),affine_pair(0,2,0,3),affine_pair(-1,2,4,3)]+
                        [l["gate"]["pair"] for l in T["links"]+R["links"]],(0,1),(2,3)):
        Q=finite_mellin_probe(P,(1,-2,3,0,1,-1),s,e,-5,5,8)
        rec("rational_mellin",Q)
    for x,n in ((triple,10),(1,6)) if quick else ((triple,10),(1,6),(18207,16)):
        Z=reflect_zappa(x,n,6);rec("marked_zappa",Z)
    assert stats["raw_noncommutes"] and stats["comparison_pole_changes"] and stats["nonunit_joins"]
    print(enc(dict(quick=quick,stats=stats,records=sum(v[0] for v in C.values()),
                   categories={k:dict(count=v[0],sha256=v[1].hexdigest()) for k,v in C.items()},details=details)))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--quick",action="store_true");p.add_argument("--full",action="store_true");a=p.parse_args();run(a.quick,a.full)
