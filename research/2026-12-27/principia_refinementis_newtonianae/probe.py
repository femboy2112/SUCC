"""Finite certificate receipt checked against independent literal odd dynamics."""
import json
from refinement import compile_survivors,sources,newton_inverse,trigger_bound,global_clock

def step(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a

def macro(x):
    while True:
        x,a=step(x)
        if a>1:break
    while (x+1)%3==0:x=(2*x-1)//3
    return x

def literal(B,N):
    alive=[h for h in range(3,B+1,2) if (h+1)%3!=0]
    states={h:h for h in alive};counts=[len(alive)]
    for _ in range(N):
        states={h:macro(x) for h,x in states.items()}
        states={h:x for h,x in states.items() if x>=h};counts.append(len(states))
    return tuple(sorted(states)),counts

def main():
    windows=[]
    for B,N in ((4097,12),(32769,24),(65537,32)):
        r=compile_survivors(B,N);ss,counts=literal(B,N)
        assert sources(r)==ss and [x["candidates"] for x in r["receipt"]]==counts
        counts0={k:sum(x.get(k,0) for x in r["receipt"]) for k in
            ("record_sources","clock_sources","inequality_sources","record_prunes","clock_prunes","inequality_prunes","tested_pairs")}
        windows.append(dict(B=B,N=N,initial_heads=counts[0],remaining=len(ss),first_remaining=list(ss[:12]),
            counts=counts,prunes=counts0))
    rows=[]
    for p in (2,3):
        v,t=newton_inverse(3**17+2 if p==2 else 2**21+3,p,256)
        rows.append(dict(prime=p,depth=256,inverse_steps=[x[0] for x in t]))
    horizons=[]
    for h in (1,3,27,45,16*3**16-3,16*3**128-3):
        z=global_clock(h,32)
        horizons.append(dict(h=str(h),K=z["K"],H_bound=z["H_bound"],observed_H=max([1]+[r["H"] for r in z["rows"]]),
            record_horizon=z["record_horizon"],observed_last_record=max([0]+[r["i"] for r in z["rows"] if r["new_record"]])))
    print(json.dumps(dict(windows=windows,newton=rows,horizons=horizons,record_trigger_bound={L:str(trigger_bound(L)) for L in (1,2,3)}),indent=2,sort_keys=True))
if __name__=="__main__":main()
