from fractions import Fraction as F
from math import log, prod
from collections import Counter
from itertools import product
import json

def bbp_prefix(N):
    K=N+12; scale=16**K; lo=0
    for k in range(K+1):
        a=8*k+1
        f=F(4,a)-F(2,a+3)-F(1,a+4)-F(1,a+5)
        assert 0<f<=F(15,a*a)
        lo+=(f*16**(K-k)).__floor__()
    # scaled tail < 1 (f <= 15/(8k+1)^2, geometric factor 1/15)
    hi=lo+K+2
    div=16**(K-N)
    assert lo//div==hi//div
    return f'{lo//div:x}'[1:].zfill(N),hi-lo

def hist(s,k):
    return Counter((s+s[:k-1])[i:i+k] for i in range(len(s)))
def debt(c,N,k,b):
    return k*log(b)+sum(v/N*log(v/N) for v in c.values())
def main():
    count=0
    # exact tail Hellinger ledger plus finite product gamma ratios at integer moment -1
    for m in range(1,40):
        for N in (m,m+1,m+10,m+100):
            j=sum(F(1,n*(n+1)) for n in range(m,N+1))
            assert j==F(1,m)-F(1,N+1)
            a=prod(1-F(1,(2*n+1)**2) for n in range(m,N+1))
            assert 0<=1-a<=j/4
            v=prod(F((n+1)**2,n*(n+2)) for n in range(m,N+1))
            assert v==F((m+1)*(N+1),m*(N+2))
            count+=3
    # entropy superadditivity in exact integer arithmetic for short cyclic binary records
    for n in range(2,9):
        for bits in product('01',repeat=n):
            s=''.join(bits)
            for k,L in ((1,2),(1,3),(2,4)):
                if L>n:continue
                q=L//k;c=hist(s,L);d=hist(s,k)
                # D_L >= q D_k: powers clear denominator N and log.
                assert 2**((L-q*k)*n)*prod(v**v for v in c.values())*n**((q-1)*n)>=prod(v**(q*v) for v in d.values())
                count+=1
    rows=[]
    for N in (128,512,2048):
        s,width=bbp_prefix(N)
        if N==128:assert s.startswith('243f6a8885a308d313198a2e03707344')
        rows.append(dict(N=N,prefix=s[:32],integer_interval_width=width,debts=[round(debt(hist(s,k),N,k,16),9) for k in (1,2,3)]))
    print(json.dumps(dict(exact_checks=count,bbp=rows,scope='BBP prefix certified by integer bounds; entropy numbers floating diagnostics, not asymptotic evidence'),indent=2))
if __name__=='__main__':main()
