import mflux as mf
from collections import Counter
def order(p):
    x=16%p;k=1
    while x!=1: x=x*16%p;k+=1
    return k
for lo,hi,w in [(547,821,(1,1)),(92,365,(3,2))]:
    co=mf.cohort(lo,hi,w);B=len(co);N=[c[0] for c in co];M=[c[1] for c in co];A=N[1]-N[0];C=M[1]-M[0]
    mB=min(min(N),min(M));ps=[p for p in range(max(5,mB),2*mB) if mf.isprime(p)]
    v=1;viol=0;cases=0
    for p in ps:
        t=(p+1)//2;Dp=order(p);d=max(A,C)
        for g in [(0,0),(v*16**A,0),(0,-v*16**C)]:
            arms=[(g[0],g[1]+v),(g[0]+v,g[1])]
            if any(a%p==0 and b%p==0 for a,b in arms): continue
            cnt=Counter()
            for a,b in arms:
                for i in range(B): cnt[(a*pow(16,N[i]-t,p)+b*pow(16,M[i]-t,p))%p]+=1
            cases+=1
            if max(cnt.values())>2*d*(1+(B-1)//Dp): viol+=1
    print(w,'B',B,'primes',len(ps),'cases',cases,'violations',viol)
