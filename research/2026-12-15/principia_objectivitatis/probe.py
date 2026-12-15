"""Exact finite arithmetic controls. No floating-point certificates."""
from fractions import Fraction as Q
from math import isqrt, prod
from collections import Counter
from itertools import combinations_with_replacement
import json
b=16

def r(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def order(p):
    a=b%p; k=1
    while a!=1:
        a=a*b%p; k+=1
    return k

def bank(B):
    return [p for p in range(4*B+1,8*B-6) if p%4==1 and prime(p) and order(p)**3>=p]

def primary(x,p):
    d=x.denominator; v=1
    while d%p==0: d//=p; v*=p
    if v==1: return Q(0)
    return Q((x.numerator*pow(d,-1,v))%v,v)

def circ(x):
    y=x%1
    return min(y,1-y)

def floor(x): return x.numerator//x.denominator

def energy(xs):
    # Bernoulli pair kernel / 2, exact H^-1 norm squared.
    return sum((t*t-t+Q(1,6))/2 for x in xs for y in xs for t in [(x-y)%1])/len(xs)**2

def check(B):
    ps=bank(B); M=prod(ps); N=2*B-1
    u=[Q(0)]
    for n in range(1,N+1): u.append(b*u[-1]+r(n))
    # Exact cancellation control, and a dyadic seed preserving all odd rails.
    s=-u[N]/b**N
    precision=N+4
    s_d=Q(floor(s*b**precision),b**precision)
    lock=[u[n]+b**n*s for n in range(B,N+1)]
    dyad=[u[n]+b**n*s_d for n in range(B,N+1)]
    xs=u[B:N+1]
    os=[order(p) for p in ps]
    minimum=min(sum(d%o!=0 for o in os) for d in range(1,B))
    for n,x,y,z in zip(range(B,N+1),xs,lock,dyad):
        for p in ps:
            a=Q((4*pow(b,n-1,p))%p,p)
            assert primary(x,p)==a and primary(z,p)==a
            assert primary(y,p)==0
    assert max(map(circ,dyad)) <= Q(1,(8*B+1)**2)+Q(1,b**4)
    # For return n<=N-2 the p-primary multiplier is (b²-1)/b.
    returns=[(u[n+2]-u[n])/b for n in range(B,N-1)]
    for n,x in zip(range(B,N-1),returns):
        for p in ps:
            assert primary(x,p)==Q((4*pow(b,n-1,p)*(b*b-1)*pow(b,-1,p))%p,p)
    middle=sum(Q(1,4)<=x%1<=Q(3,4) for x in returns)
    # Exact fourth moments on the two half-windows, via sum collision counts.
    moments=[]
    for lo,hi in [(0,B//2),(B//2,B)]:
        L=hi-lo
        assert M>2*b**(L-1)
        if B<=128:
            sums=Counter((pow(b,i,M)+pow(b,j,M))%M for i,j in combinations_with_replacement(range(L),2))
            assert len(sums)==L*(L+1)//2 and max(sums.values())==1
        moments.append([L,2*L*L-L])
    # Exact primitive Green identity using the b-fold lift on small rational cloud.
    if B<=64:
        ys=[(b*x)%1 for x in xs]
        e=energy(xs); ey=energy(ys)
        # K = B2(t)-b^-2 B2(bt); nonnegative primitive sum.
        primitive=e-ey/b**2
        assert primitive>=0
        # Inverse lift cross term equals its own energy; exact polarization.
        cross=sum((t*t-t+Q(1,6))/2 for x in xs for y in ys for a in range(b) for t in [(x-(y+a)/b)%1])/(B*B*b)
        assert cross==ey/b**2
    return dict(B=B,bank=len(ps),minimum_distinguishing=minimum,return_count=len(returns),middle_half=middle,dyadic_lock_bound=str(Q(1,(8*B+1)**2)+Q(1,b**4)),half_fourth_moment_numerators=moments)

if __name__=='__main__':
    print(json.dumps([check(B) for B in (32,64,128,256,512)],indent=2))

# Independent modular collision checks on small windows, including a moment
# order exceeding the radix. No complex floating-point evaluation is needed.
def collision_check(B, k):
    ps=bank(B); M=prod(ps)
    d=1
    while b**d<=k: d+=1
    L=(B//2-1)//d+1
    assert k*b**(d*(L-1))<M
    # Only test a small initial subwindow; this bounds enumeration cost.
    L=min(L,6 if k>=b else 12)
    seen=set()
    for word in combinations_with_replacement(range(L),k):
        residue=sum(pow(b,d*j,M) for j in word)%M
        assert residue not in seen
        seen.add(residue)
    from math import comb
    assert len(seen)==comb(L+k-1,k)
    return dict(B=B,k=k,stride=d,window=L,multisets=len(seen))

if __name__=='__main__':
    print(json.dumps([collision_check(32,k) for k in (1,2,3,4,15,16,17)],indent=2))
