"""Deterministic holdouts: full inverse-clock bank, exact signed relations."""
import json
from coercivity import complete_wait_window, optimal_window, signed_max_gap
def literal(m,n):
    for _ in range(n):
        x=6*m+4
        while x%2==0:x//=2
        m=(x-1)//2
    return m

def main():
    configs=((1000,4),(1000,12),(4096,12),(4096,60))
    out=[]
    for B,N in configs:
        r=complete_wait_window(B,N);o=optimal_window(B,N)
        for m,p in o["powers"].items():
            assert literal(m,p)==0 and (not p or literal(m,p-1)!=0)
        assert set(r["powers"])<=set(o["powers"])
        for m,h in r["hits"].items():
            assert literal(m,h["a"])==literal(h["z"],h["b"])
        for m,p in r["powers"].items():assert literal(m,p)==0
        unresolved=[m for m in range(1,B+1) if m not in r["hits"]]
        out.append(dict(B=B,cap=N,first_hits=len(r["hits"]),
            free_generators=len(unresolved),annihilated=len(r["powers"])-1,
            max_certified_power=max(r["powers"].values()),
            optimal_annihilated=len(o["powers"])-1,
            optimal_max_power=max(o["powers"].values()),
            latest_hit=max((h["a"] for h in r["hits"].values()),default=0),
            first_unresolved=unresolved[:12]))
    shadows=[]
    for n in (8,16,32,64,128):
        m=2**n-1;w=(1,)*n
        assert signed_max_gap(m,w)==0
        shadows.append(dict(depth=n,index=str(m),forbidden_wait_through=n))
    print(json.dumps(dict(windows=out,all_one_shadows=shadows),indent=2,sort_keys=True))
if __name__=="__main__":main()
