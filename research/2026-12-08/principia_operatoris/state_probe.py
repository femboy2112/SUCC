from fractions import Fraction as F
from collections import Counter
from math import gcd, prod
from itertools import combinations

def bern(t):
    t %= 1
    return t*t-t+F(1,6)

def energy_grid(w,q):
    N=sum(w)
    K=[bern(F(j,q)) for j in range(q)]
    return sum(a*b*K[(i-j)%q] for i,a in enumerate(w) for j,b in enumerate(w) if a and b)/N**2

# All shears on a finite prime grid. I is uniform, but not atomless.
checks=0
for q in (7,17,31):
    for kind in ('product','lock','resonant','graph'):
        E=[]
        for c in range(q):
            w=[0]*q
            for i in range(q):
                for x in range(q):
                    a=1 if kind=='product' else q*int(x==0) if kind=='lock' else (q*int(x==0) if i==0 else 1) if kind=='resonant' else q*int(x==i*i%q)
                    w[(x+c*i)%q]+=a
            E.append(energy_grid(w,q))
        bound=F(1,6)+F(q-1,6*q*q)
        assert all(e>=0 for e in E) and sum(E)<=bound
        if kind=='lock': assert E[0]==F(1,6) and sum(E)==bound
        if kind=='product': assert all(e==F(1,6*q*q) for e in E)
        checks+=1
print('Finite shear trace budgets:',checks)

# Signed finite-part coefficients of the prime-deleted heat trace.
checks=0
for S in ((),(2,),(3,),(2,3),(2,3,5),(2,3,5,7)):
    leading=constant=F(0)
    for j in range(len(S)+1):
        for A in combinations(S,j):
            d=prod(A);sgn=(-1)**j
            leading+=F(sgn,d);constant-=F(sgn*d,12)
    assert leading==prod(F(p-1,p) for p in S)
    assert constant==-F(1,12)*prod(1-p for p in S)
    checks+=2
    if S==(2,3): assert constant==-F(1,6)
print('Prime-deleted heat Laurent coefficient checks:',checks)

# Original #758 lane recurrence and independently computed Green metric.
lanes=((1,4),(4,-2),(5,-1),(6,-1))
paths=[(F(1),1+F(15*j,8),F(0),F(15)) for j,w in lanes]
Y=[F(0)]
for k in range(1,36):
    Y.append(16**k*sum(w*h/d for (_,w),(_,d,_,h) in zip(lanes,paths))/120)
    paths=[(d,((17*k+1+F(15*j,8))*d-16*k*dp)/(k+1),h,((17*k+1+F(15*j,8))*h-16*k*hp)/(k+1)) for (j,w),(dp,d,hp,h) in zip(lanes,paths)]
I=[Y[k+1]-16*Y[k] for k in range(35)]
X=[15*Y[k]+I[k] for k in range(35)]
for B,expected in ((7,117303152),(17,13351156)):
    a=[16*X[k]%1 for k in range(B,2*B)]
    c=[(16*X[k]+10*I[k])%1 for k in range(B,2*B)]
    e=(sum(bern(x-y) for x in a for y in a)+sum(bern(x-y) for x in c for y in c)-2*sum(bern(x-y) for x in a for y in c))/B**2
    d=Counter(a);d.subtract(c)
    cuts=sorted(set(d)|{F(0),F(1)});s=0;rows=[]
    for x,y in zip(cuts,cuts[1:]):
        s+=d[x];rows.append((F(s,B),y-x))
    mean=sum(v*w for v,w in rows)
    assert e==2*sum((v-mean)**2*w for v,w in rows)
    mass=F(0)
    for v,w in sorted(rows):
        mass+=w
        if mass>=F(1,2):median=v;break
    w1=sum(abs(v-median)*w for v,w in rows)
    assert 2*w1*w1<=e<=2*w1
    assert int(e*10**9)==expected
    def dist(t):
        t%=1;return min(t,1-t)
    same=sum(dist(x-y) for x,y in zip(a,c))/B
    assert w1<=same
    aa,cc=sorted(a),sorted(c)
    opt=min(sum(dist(x-cc[(j+s)%B]) for j,x in enumerate(aa))/B for s in range(B))
    assert opt==w1
    print('B',B,'energy',float(e),'optimal transport',float(w1),'same-clock',float(same))
