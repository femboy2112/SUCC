from fractions import Fraction as F
from collections import Counter
from math import gcd, isqrt, lcm
import json

checks=Counter()
def ck(x,name):
    if not x: raise AssertionError(name)
    checks[name]+=1

def r(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)

def res(x,q):
    return x.numerator*pow(x.denominator,-1,q)%q

# Direct Fraction replay, not sparse gate enumeration.
rows=[]
for m in (4,6,8):
    P=3**m; B=(P+7)//8; j=(m+2)//3; Q=3**j; R=Q//3
    u=F(0); counts=Counter(); joints=Counter()
    for n in range(1,2*B):
        u=(16*u+r(n))%1
        if n>=B:
            a=res(P*u,Q)
            ck(a%3==1,'direct Fraction leading residue')
            counts[a]+=1;joints[a,n%5]+=1
    tv_num=sum(abs(R*counts[a]-B) for a in range(1,Q,3))
    joint_num=sum(abs(5*R*joints[a,t]-B) for a in range(1,Q,3) for t in range(5))
    rows.append(dict(m=m,B=B,j=j,tv=[tv_num,2*B*R],jointTV=[joint_num,10*B*R]))

# Dense local valuation implementation, no sparse clock jumps or cycle counts.
# Reduce each literal rational pole modulo Q after multiplication by 3^m.
for m in (10,12,14):
    P=3**m; B=(P+7)//8;j=(m+2)//3;Q=3**j;R=Q//3;L=3**(m-j+1)
    a=0;counts=Counter();joints=Counter()
    for n in range(1,2*B):
        f=0
        for d,c in ((8*n-7,4),(8*n-4,-2),(8*n-3,-1),(8*n-2,-1)):
            if d%L: continue
            k=0
            while d%3==0:d//=3;k+=1
            ck(k<=m,'dense valuation cap')
            f+=c*3**(m-k)*pow(d,-1,Q)
        a=(16*a+f)%Q
        if n>=B:
            ck(a%3==1,'dense selected leading residue')
            counts[a]+=1;joints[a,n%5]+=1
    tv_num=sum(abs(R*counts[a]-B) for a in range(1,Q,3))
    joint_num=sum(abs(5*R*joints[a,t]-B) for a in range(1,Q,3) for t in range(5))
    rows.append(dict(m=m,B=B,j=j,tv=[tv_num,2*B*R],jointTV=[joint_num,10*B*R]))

# Full frozen-head denominator and multiplicative order at a small actual clock.
# Factor by trial division; compute each order by stripping factors from Euler phi.
def factors(n):
    out={};p=2
    while p*p<=n:
        while n%p==0:out[p]=out.get(p,0)+1;n//=p
        p=3 if p==2 else p+2
    if n>1:out[n]=out.get(n,0)+1
    return out

def order(a,m,p,e):
    o=p**(e-1)*(p-1)
    for k in factors(o):
        while o%k==0 and pow(a,o//k,m)==1:o//=k
    return o

m=4;B=(3**m+7)//8;u=F(0)
for n in range(1,B+1):u=(16*u+r(n))%1
M=u.denominator;fac=factors(M)
P=lcm(*(order(16,p**e,p,e) for p,e in fac.items()))
ck(fac[3]==4 and P%27==0 and P%81!=0,'actual frozen denominator and period')
D=P//3
ck(pow(16,D,M//81)==1,'actual non-ternary complement fixed')
q0=u.numerator
vals=[F((q0*pow(16,k*D,M))%M,M) for k in range(3)]
ck(len(set(vals))==3 and all((3*(x-vals[0])).denominator==1 for x in vals),'actual frozen uniform triple')

# Exact rational enclosure from the BBP series and positive decreasing tail.
def alpha_interval(terms):
    lo=sum((r(n)/16**n for n in range(1,terms+1)),F())
    hi=lo+r(terms+1)/(15*16**terms)
    return lo,hi

def approx_q(q,epsilon):
    terms=4
    while True:
        lo,hi=alpha_interval(terms)
        if hi-lo<epsilon/4:break
        terms*=2
    Q=q
    while F(1,Q)>=epsilon/4:Q*=q
    a=F((lo*Q)//1,Q)
    ck(hi-a<epsilon and a<=lo,'certified q-adic real approximation')
    return a

def tolerance(n):
    return min(F(1,2**n),r(n)/4,(r(n-1)-r(n))/4,(r(n)-r(n+1))/4)

shadows=[]
for q in (5,7,11):
    for L in (1,4,10):
        a=beta=approx_q(q,tolerance(L+1)/16**(L+1)/4)
        u=v=F(0);prev=None
        for n in range(1,25):
            f=r(n)
            if n>L:
                b=approx_q(q,min(tolerance(n)/16**n,tolerance(n+1)/16**(n+1))/4)
                d=16**n*(a-b);a=b
                ck(abs(d)<tolerance(n)/2,'shadow perturbation size')
                f+=d
            ck(f>0 and (prev is None or f<prev),'shadow positive decreasing')
            prev=f;u=16*u+r(n);v=16*v+f;diff=v-u
            ck(diff== (16**n*(beta-a) if n>L else 0),'shadow telescoping')
            den=(diff/16**n).denominator
            while den%q==0:den//=q
            ck(den==1,'one omitted primary bank and dyadic congruence')
            for p in (3,5,7,11,13):
                if p!=q:ck(diff.denominator%p!=0,'non-omitted primary preserved')
        lo,hi=alpha_interval(128)
        ck(abs(beta-lo)<tolerance(L+1)/16**(L+1)/4 and 0<beta<1,'rational shadow target')
        shadows.append(dict(q=q,prefix=L,beta=str(beta)))
print(json.dumps(dict(checks=sum(checks.values()),counts=dict(sorted(checks.items())),shells=rows,smallFrozen=dict(B=B if False else 11,denominator=str(M),period=str(P)),shadows=shadows),indent=2,sort_keys=True))
