from fractions import Fraction as F
from collections import Counter
from math import lcm

def b(t):
    t=t%1
    return t*t-t+F(1,6)

def dist(t):
    t=t%1
    return min(t,1-t)

def direct(a,c):
    n=len(a)
    return (sum(b(x-y) for x in a for y in a)+sum(b(x-y) for x in c for y in c)-2*sum(b(x-y) for x in a for y in c))/n**2

def field(a,c):
    n=len(a);d=Counter(a);d.subtract(c)
    cuts=sorted(set(d)|{F(0),F(1)})
    rows=[];s=0
    for x,y in zip(cuts,cuts[1:]):
        s+=d[x];rows.append((F(s,n),y-x))
    mean=sum(v*w for v,w in rows)
    e=2*sum((v-mean)**2*w for v,w in rows)
    mass=F(0)
    for v,w in sorted(rows):
        mass+=w
        if mass>=F(1,2):
            median=v;break
    w1=sum(abs(v-median)*w for v,w in rows)
    assert e<=2*w1 and 2*w1*w1<=e
    return e,w1

lanes=((1,4),(4,-2),(5,-1),(6,-1))
paths=[(F(1),1+F(15*j,8),F(0),F(15)) for j,w in lanes]
Y=[F(0)]
for k in range(1,36):
    Y.append(16**k*sum(w*h/d for (_,w),(_,d,_,h) in zip(lanes,paths))/120)
    paths=[(d,((17*k+1+F(15*j,8))*d-16*k*dp)/(k+1),h,((17*k+1+F(15*j,8))*h-16*k*hp)/(k+1)) for (j,w),(dp,d,hp,h) in zip(lanes,paths)]
I=[Y[k+1]-16*Y[k] for k in range(35)]
X=[15*Y[k]+I[k] for k in range(35)]
checks=0
for B,expected in [(7,117303152),(17,13351156)]:
    a=[16*X[k]%1 for k in range(B,2*B)]
    c=[(16*X[k]+10*I[k])%1 for k in range(B,2*B)]
    e,w=field(a,c)
    assert e==direct(a,c) and int(e*10**9)==expected
    same=sum(dist(x-y) for x,y in zip(a,c))/B
    assert w<=same
    # Independent explicit cyclic sorted pairing; finite equal weights.
    aa,cc=sorted(a),sorted(c)
    opt=min(sum(dist(x-cc[(j+s)%B]) for j,x in enumerate(aa))/B for s in range(B))
    assert opt==w
    checks+=5
    print('B',B,'energy',float(e),'optimal transport',float(w),'same-clock',float(same))
print('Independent source comparisons:',checks)
