from fractions import Fraction as Q
from math import isqrt, lcm
from collections import Counter
import json

counts=Counter()
def check(c,k):
    if not c:raise AssertionError(k)
    counts[k]+=1

def primes(n):
    a=bytearray(b'\x01')*(n+1);a[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]
def order(p):
    x=16%p;n=1
    while x!=1:x=x*16%p;n+=1
    return n

def gates(B):
    end=B+B//8
    P=[p for p in primes(isqrt(8*end-7)) if p>5 and p*p>8*B]
    bank=[(p,(p*p+7)//8,order(p)) for p in P]
    chosen=[];period=1
    while period<=B and len(chosen)<7 and bank:
        a=max(bank,key=lambda t:lcm(period,t[2]));bank.remove(a)
        nxt=lcm(period,a[2])
        if nxt==period:break
        chosen.append(a);period=nxt
    return P,chosen,period

def force(n):return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)
N=511;u=[Q(0)];f=[Q(0)]
for n in range(1,N+1):f.append(force(n));u.append((16*u[-1]+f[-1])%1)
rows=[]
for B in [8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768,65536,131072,262144,524288,1048576]:
    P,chosen,period=gates(B);start=B+B//4;success=period>B
    for p,t,o in chosen:
        check(B<t<=B+B//8 and p*p>8*B,'square birth range')
        check(pow(16,o,p)==1 and all(pow(16,d,p)!=1 for d in range(1,o)),'literal multiplicative order')
    if success:
        check(all(any(d%o for p,t,o in chosen) for d in range(1,B+1)),'all lags separated')
    if B<=256:
        M=lcm(*(v.denominator for v in f[:2*B]));
        labels=[]
        for p in P:
            t=(p*p+7)//8
            check(M%(p*p)==0 and M%(p*p*p)!=0,'exact square conductor')
            check([n for n in range(1,2*B) if f[n].denominator%(p*p)==0]==[t],'unique square force')
            for n in range(B,2*B):
                a=u[n]*p*p
                val=a.numerator*pow(a.denominator,-1,p)%p
                check(val==(0 if n<t else 4*pow(16,n-t,p)%p),'literal square coordinate')
        for n in range(start,2*B):
            v=[]
            for p,t,o in chosen:
                a=u[n]*p*p;v.append(a.numerator*pow(a.denominator,-1,p)%p)
            labels.append(tuple(v))
        if success:check(len(set(labels))==len(labels),'exact distinct tail labels')
    rows.append(dict(B=B,candidate_primes=len(P),chosen=[list(a) for a in chosen],lcm_order=period,success=success,tail_size=2*B-start))
print(json.dumps(dict(checks=sum(counts.values()),counts=dict(counts),rows=rows),indent=2,sort_keys=True))
