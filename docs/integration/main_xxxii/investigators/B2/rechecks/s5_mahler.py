# B2: exact test of MH-01 (inherited, load-bearing for MR-01 and TF-01 signature):
# v2(Delta_{a1}...Delta_{am} U_n) = m-1+v2(m!)+sum v2(a_i) for even steps a_i.
from fractions import Fraction as F
import random, itertools, math, sys
def rP(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
NM=int(sys.argv[1]) if len(sys.argv)>1 else 260
U=[F(0)]
for n in range(1,NM+1): U.append(16*U[-1]+rP(n))
def v2q(x):
    if x==0: return None
    num,den=x.numerator,x.denominator
    c=0
    while num%2==0: num//=2; c+=1
    while den%2==0: den//=2; c-=1
    return c
def v2(n):
    n=abs(n); c=0
    while n%2==0: n//=2; c+=1
    return c
def diff(steps,n):
    # Delta_{a1}..Delta_{am} U at n = sum over subsets (-1)^{m-|S|} U_{n+sum S}
    m=len(steps); tot=F(0)
    for S in itertools.product([0,1],repeat=m):
        idx=n+sum(a for a,s in zip(steps,S) if s)
        if idx<0 or idx>NM: return None
        tot+=(-1)**(m-sum(S))*U[idx]
    return tot
random.seed(3)
res={}
for m in range(1,5):
    ok=0; bad=[]; tested=0
    for trial in range(300):
        steps=[random.choice([2,4,6,8,10,12,16,24,32,-2,-4,-12,-32]) for _ in range(m)]
        n=random.randint(0,120)
        d=diff(steps,n)
        if d is None: continue
        # corners nonnegative already enforced; skip n=0 corner subtleties? keep all
        tested+=1
        pred=m-1+v2(math.factorial(m))+sum(v2(a) for a in steps)
        if v2q(d)==pred: ok+=1
        else: bad.append((steps,n,v2q(d),pred))
    res[m]=(ok,tested,bad[:4])
for m,v in res.items(): print('m=%d ok %d/%d'%(m,v[0],v[1]),'counterexamples:',v[2])
# odd steps (outside hypothesis) for contrast
oddbad=sum(1 for n in range(1,60) if v2q(U[n+1]-U[n])!=0)
print('m=1 odd step a=1: cases with v2!=0 among n=1..59:',oddbad, ' sample v2(U[n+1]-U[n]):',[v2q(U[n+1]-U[n]) for n in range(1,8)])
# TF signature v2(Delta_2^m U_t)=2m-1+v2(m!) for t>=0
sig=all(v2q(diff([2]*m,t))==2*m-1+v2(math.factorial(m)) for m in range(1,7) for t in range(0,80))
print('TF signature Delta_2^m, m<=6, t<=79:',sig)
