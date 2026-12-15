from fractions import Fraction as F
from math import prod
from collections import Counter
C=Counter()
def ck(n,b):
    assert b,n
    C[n]+=1
for N in (1,2,3,5,17,100,257):
    js=sum(F(1,n)-F(1,n+1) for n in range(1,N+1))
    ck("Jeffreys-telescope",js==F(N,N+1))
    # square of Hellinger product, independent factorial recurrence
    raw=prod(F(4*n*(n+1),(2*n+1)**2) for n in range(1,N+1))
    rec=F(1)
    for n in range(1,N+1):rec*=1-F(1,(2*n+1)**2)
    ck("coherence-ledger",raw==rec and 0<raw<1)
    for k in (1,2,3,4): # negative integer moments; direct per-port vs factorial closed form
        direct=prod(F((n+1)**(k+1),n**k*(n+1+k)) for n in range(1,N+1))
        from math import factorial as fac
        closed=F(fac(k+1)*fac(N+2-1)**(k+1),fac(N)**k*fac(N+k+1)) # Gamma(N+2)= (N+1)!
        ck("Gamma-negative-moment",direct==closed)
for a in (F(1,2),F(1),F(2),F(5,3)):
    for N in (1,2,5,50):
        r=sum(1/(a+n)-1/(a+n+1) for n in range(N))
        ck("shifted-origin",r==1/a-1/(a+N))
for n in range(2,100):
    ck("tail-likelihood-L2",prod(F(k*k,k*k-1) for k in range(2,n+1))==F(2*n,n+1))
    ck("reverse-likelihood-L2",prod(F((k+1)**2,k*(k+2)) for k in range(1,n+1))==F(2*(n+1),n+2))
for k,v in sorted(C.items()):print(k,v)
print("check invocations",sum(C.values()))
