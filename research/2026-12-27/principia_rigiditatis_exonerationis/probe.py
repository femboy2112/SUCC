"""Disjoint deterministic holdouts; no extrapolation of finite frequencies."""
import json
from debt import (R,mark_source,replay,pair_cylinder,Mark,repetition_bound,
                  descent_density_bound,density_constants,expansion_debt)

def literal_macro(h):
    x=h
    while True:
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        x=y
        if a>1:break
    y=x;b=c=0
    while (x+1)%3==0:x=(2*x-1)//3;c+=1
    z=y+1
    while z%2==0:b+=1;z//=2
    return x,(a-1,b,c,(z//3**c)%6)

def main():
    configs=[]
    for L in (1,2,3,5,9):
        cnt=0;survive={4:0,8:0,16:0,32:0};pairs={}
        for u in range(100001,110001,2):
            if u%3==0:continue
            cnt+=1;h=u*2**L-1;x=h;kept=True
            for n in range(1,33):
                x,m=literal_macro(x)
                kept=kept and x>=h
                if n in survive:survive[n]+=kept
                if n==1:pairs[m[:2]]=pairs.get(m[:2],0)+1
            if u%97 in (1,5):
                f,q,y=mark_source(h,8);p=replay(f,q)
                assert p["end"]==R.rail(y)["u"]
                for r,a in ((1,1),(2,3),(4,2)):
                    k,M=pair_cylinder(f,r,a)
                    x=f["unit_offset"]+f["unit_slope"]*k
                    _,m=literal_macro(x*2**f["L"]-1)
                    assert m[:2]==(r,a)
                for N in (4,8,16):expansion_debt(h,N)
        configs.append(dict(L=L,sources=cnt,surviving=survive,
            exact_bound={N:str(descent_density_bound(N,L)) for N in survive},
            first_rank_1_a_1=pairs.get((1,1),0)))
    long=[]
    for n in (8,16,32,64,128):
        u=6*8**n-1;f=repetition_bound(u,2,[Mark(1,2,0,5)])
        assert f["max_repetitions"]==n
        long.append(dict(n=n,unit=str(u),max_repetitions=f["max_repetitions"]))
    c=density_constants()
    print(json.dumps(dict(holdout=configs,repeat_family=long,
        constants={k:str(v) for k,v in c.items()},
        global_bounds={N:str(descent_density_bound(N)) for N in (16,32,64,100)}),
        indent=2,sort_keys=True))
if __name__=="__main__":main()
