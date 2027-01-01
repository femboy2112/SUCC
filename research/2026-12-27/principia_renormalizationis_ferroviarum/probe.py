"""Deterministic disjoint finite probes and exact rational density receipt."""
import json
from fractions import Fraction
from rail import rail,transition,history,head_descent_window,expanding_density,fixed_candidates

def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a

def literal(x,n):
    for _ in range(n):x=step(x)[0]
    return x

def reference(h):
    x=h;n=0
    while True:
        x,a=step(x);n+=1
        if a!=1:break
    y=x;c=0
    while (x+1)%3==0:x=(2*x-1)//3;c+=1
    return x,y,n,a-1,c

def main():
    counts=dict(heads=0,expanding=0,contracting=0,fixed=0,nonpositive_clock=0,resonant=0)
    for h in range(15001,150001,2):
        if (h+1)%3==0:continue
        e=transition(h)
        assert (e["h_next"],e["y"],e["L"],e["r"],e["c_next"])==reference(h)
        counts["heads"]+=1
        counts["expanding" if e["h_next"]>h else "contracting" if e["h_next"]<h else "fixed"]+=1
        counts["nonpositive_clock"]+=e["w"]<=0;counts["resonant"]+=e["resonance"]
    windows=[]
    for B,cap in ((8193,12),(32769,64)):
        a=head_descent_window(B,cap)
        for h,p in a["powers"].items():
            assert literal(h,p)==1 and (not p or literal(h,p-1)!=1)
        for h,e in a["hits"].items():assert literal(h,e["A"])==literal(e["z"],e["b"])
        windows.append(dict(odd_value_bound=B,macro_cap=cap,certified_nonroot_heads=len(a["hits"]),
              unresolved_count=len(a["unresolved"]),first_unresolved=a["unresolved"][:12],
              max_first_selected_macro_wait=max((e["k"] for e in a["hits"].values()),default=0),
              max_certified_odd_time=max(a["powers"].values())))
    resonance=[]
    for k in (0,1,4,16,64,128):
        e=transition(16*3**k-3)
        assert e["w"]==-k and e["a_next"]==1
        resonance.append(dict(k=k,head=str(e["h"]),next_head=str(e["h_next"]),w=e["w"],next_tail_time=e["a_next"]))
    lo,hi=expanding_density(20)
    print(json.dumps(dict(holdout=dict(lo=15001,hi=149999,**counts),windows=windows,
        density=dict(rank_cutoff=20,lower=str(lo),upper=str(hi)),
        fixed_screen=fixed_candidates(256),resonance=resonance),sort_keys=True,indent=2))
if __name__=="__main__":main()
