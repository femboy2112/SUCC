"""Exact EHHS two-sided code, modular witness, inverse and radiation replay."""
from collections import Counter
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import product,permutations
import argparse,json,sys
sys.set_int_max_str_digits(0)
from observational_succ.talisman_ehhs import *

def cv(x):
    if isinstance(x,Fraction):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    if isinstance(x,(set,frozenset)):return [cv(v) for v in sorted(x)]
    return x

def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full=False):
    B=bridge(3,(0,));p=B["weights"];d=B["deck"];P=chronological_pad(B["code_level"])
    models=[]
    for ix,(L,R) in enumerate(((STAR,STAR),((STAR,None,None),STAR))):
        lay=layout(L,R,ix);leaves=lay["boundary"]
        rows=encoded_rows(L,R,B["code_level"],p,source_pad=P,context=ix)
        tape={};checks=[];hist=Counter()
        for bits in product((0,1),repeat=len(leaves)):
            A=frozenset(a for a,z in zip(leaves,bits) if z);I=tuple(i for i,z in enumerate(bits) if z)
            C=cut(L,R,A,d.size,p,weights=True);W=direct_weighted_blocks(rows,I,d.moduli[0])
            assert tuple(sorted(C["weights"]))==W and C["purity"]==brute_purity(L,R,A,d.size,p)
            tape[A]=C["purity"];hist[(C["flat_bonds"],C["bridge"])]+=1
            checks.append((I,C["purity"],C["rank"],C["left_authorized"],C["right_authorized"]))
        inverse=inverse_geometry(leaves,tape,d.size);orders=Counter();example=None
        for order in permutations([x for x in leaves if x[0]==0]):
            r=radiation(L,R,order,d.size,p);orders[next(i for i,e in enumerate(r) if e["authorized"])]+=1
            if example is None:example=r
        record=dict(context=ix,left=L,right=R,boundary=lay["boundary"],marks=lay["marks"],support=len(rows),
                    cuts=len(checks),cut_digest=digest(checks),cut_histogram=hist,rail_digest=digest(rows),
                    bridge_purity=inverse["bridge_purity"],central=inverse["central"],edge_splits=inverse["edge_splits"],
                    release_threshold_histogram=orders,example_release=example)
        if full:record.update(rows=rows,cuts_full=checks,inverse=inverse)
        models.append(record)
    links=[]
    for gap in (1,2,3,4,8):
        p0=(F(3**gap+1,2*3**gap),F(3**gap-1,2*3**gap))
        links.append(dict(gap=gap,**modular_bit(p0)))
    pp=[]
    for x in (1,3,27,703,10087):
        t=native_recharge(x,96)
        r=dict(source=x,edges=len(t["rows"]),recharge=t["tape"]["recharge"],signed_loss=t["tape"]["signed_loss"],
               uncensored_product=prod(z["uncensored_inert"] for z in t["rows"]),
               freshness=t["freshness"],digest=digest(t))
        if full:r["payload"]=t
        pp.append(r)
    silent=[]
    for r in (4,5,8):
        L=silent_parameter(r);t=native_recharge(2**(L+1)-1,L+2+r)
        pulse=next(z for z in t["rows"] if z["raw_edge"][0]==L+1)
        assert pulse["volume"]["inert_contrast"]==r
        record=dict(R=r,exhaustion=L,contrast=pulse["volume"]["inert_contrast"],capped=pulse["volume"]["inert_kernel"],
                    uncensored=pulse["uncensored_inert"],fresh_factor=pulse["fresh_factor"],digest=digest(t))
        if full:record["payload"]=t
        silent.append(record)
    phase=bridge(4,range(2),1)
    phase_control=dict(rank=len(phase["weights"]),purity=sum(w*w for w in phase["weights"]),code_level=phase["code_level"],
                       carry_only_rank=len(bridge(4,range(2))["weights"]))
    result=dict(bridge=dict(weights=p,code_level=B["code_level"],deck=d.moduli,basis=B["basis"],
                            pad_digest=digest(P),purity=sum(w*w for w in p)),
                modular_links=links,models=models,phase_control=phase_control,ping_pong=pp,silent=silent,
                resource_controls=[rank_budget(4,[3],[(1,4),(2,3)]),rank_budget(4,[],[(1,4),(2,4)])])
    if full:result.update(source_pad=P,bridge_full=B)
    return cv(result)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
