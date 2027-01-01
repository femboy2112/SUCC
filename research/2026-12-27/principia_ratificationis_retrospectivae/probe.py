"""Deterministic exact receipt; independent literal replay of all certified powers."""
import json
from itertools import product
from retrospective import chart, jet_chart, certify_window
from math import gcd

def literal(m,n):
    for _ in range(n):
        t=6*m+4
        while t%2==0:t//=2
        m=(t-1)//2
    return m

def main():
    words=jets=0
    for n in range(6):
        for w in product(range(1,5),repeat=n):
            c=chart(w); words+=1
            for k in range(n+1):
                for i in range(n-k+1):
                    jet_chart(c,i,k);jets+=1
            assert gcd(jet_chart(c,0,n)[0],6)==1
    windows=[]
    for B,cap,depth in ((1000,4,0),(1000,4,3),(1000,12,3),(1000,60,3)):
        result=certify_window(B,cap,depth,6)
        for m,p in result["powers"].items():assert literal(m,p)==0
        for m,r in result["relations"].items():
            assert literal(m,r["a"])==literal(r["z"],r["b"])
        windows.append(dict(index_bound=B,observed_cap=cap,alternative_depth=depth,
            alternative_cap=6,relations=len(result["relations"]),
            annihilated=len(result["powers"])-1,
            free_generators=len(result["free"]),
            unresolved=len([v for v in result["representatives"].values() if v is not None]),
            max_certified_power=max(result["powers"].values()),
            first_unresolved=sorted(result["free"])[:12]))
    print(json.dumps(dict(words=words,jets=jets,windows=windows),indent=2,sort_keys=True))
if __name__=="__main__":main()
