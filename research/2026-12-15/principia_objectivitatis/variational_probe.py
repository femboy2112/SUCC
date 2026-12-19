"""Exact finite controls for OB-07--11; standard library only."""
from fractions import Fraction as Q
from collections import Counter
from math import comb, isqrt
import json
b=16

def r(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)

def q(n):
    return sum((Q(v,8*(n-1)+j) for j,v in enumerate((8,-8,-4,-8,-2,-2,1,0),1)),Q(0))

def floor(x): return x.numerator//x.denominator

def ceil(x): return -floor(-x)

def circ(x):
    t=x%1
    return min(t,1-t)

def primary(x,p):
    d=x.denominator; v=1
    while d%p==0: d//=p; v*=p
    return Q((x.numerator*pow(d,-1,v))%v,v) if v>1 else Q(0)

def primes(N):
    return [p for p in range(3,N+1,2) if all(p%d for d in range(2,isqrt(p)+1))]

def pair_control(n):
    a,c=r(n),r(n+1); w,v=n,n+1
    den=w+b*b*v; g=b*v*c-w*a; assert g>0
    # Strictly positive, strictly decreasing forcing survives the edit.
    d=min(g/den,(r(n-1)-a)/2,(c-r(n+2))/(2*b))
    a1,c1=a+d,c-b*d
    assert r(n-1)>a1>c1>r(n+2)>0
    assert a/b+c/b**2==a1/b+c1/b**2
    gain=w*a*a+v*c*c-w*a1*a1-v*c1*c1
    assert gain==2*g*d-den*d*d and gain>0
    return dict(n=n,positive_gain=True,delta=str(d),gain=str(gain))

def seed_control(B):
    N=2*B-1; Qdepth=2 if B==2 else 3; J=N+Qdepth
    u=[Q(0)]
    for n in range(1,N+1):u.append(b*u[-1]+r(n))
    # q_j seed samples in [0,b^-B), exact terminal grid translated by U_N.
    G=b**(J-B); K=b**Qdepth; eta=Q(1,64)
    assert max(r(n) for n in range(B+1,N+1))<=(b-1)*eta
    assert (b+1)*eta+max(r(n) for n in range(B+1,N+1))<1
    # Lock terminal within [-eta,eta]. Find dyadic seed via lifted interval.
    # y_B = b^(B-N)y_N - tail_B; t=b^B s mod 1.
    tail=u[N]/b**(N-B)-u[B]
    center=(-u[B]-tail)%1
    half=eta/b**(N-B)
    # Count grid points in circular interval, avoiding double count at seam.
    count=0; witness=None
    for shift in (-1,0,1):
        lo=max(0,ceil(G*(center-half+shift)))
        hi=min(G-1,floor(G*(center+half+shift)))
        if lo<=hi:
            count+=hi-lo+1
            if witness is None:witness=lo
    assert witness is not None
    s=Q(witness,b**J)
    assert 0<=s<Q(1,b**B)
    assert count==2*eta*K # length is integer, endpoints not on grid (checked)
    assert (G*(center-half)).denominator!=1
    x=[u[n]+b**n*s for n in range(B,N+1)]
    assert max(map(circ,x))<=eta
    for n,z in zip(range(B,N+1),x):
        assert z-u[n]==b**n*s
        # The difference has no odd denominator; check all selected bank primes.
        assert (z-u[n]).denominator & ((z-u[n]).denominator-1)==0
    # Independently check interval count by exhaustive grid at tiny B only.
    if B==2:
        brute=0
        for j in range(G):
            sj=Q(j,b**J)
            brute+=all(circ(u[n]+b**n*sj)<=eta for n in range(B,N+1))
        assert brute==count
    return dict(B=B,precision_hex=J,grid_size_hex_exponent=J-B,locked_grid_points=count,seed_bound_hex_exponent=-B,all_clock_lock=True,all_odd_primary_preserved=True)

def finite_family(N):
    A=sum(n*r(n)**2 for n in range(1,N+1))
    C=sum(n*r(n)*q(n) for n in range(1,N+1))
    D=sum(n*q(n)**2 for n in range(1,N+1))
    lam=-C/D
    opt=sum(n*(r(n)+lam*q(n))**2 for n in range(1,N+1))
    assert opt==A-C*C/D and opt<A
    return dict(N=N,lambda_approx=float(lam),action_approx=float(A),improvement_approx=float(A-opt),null_cost_approx=float(D))

def return_types(B):
    L=B-3; M=2*B+8; u=[Q(0)]
    for n in range(1,M+1):u.append(b*u[-1]+r(n))
    alo=u[M]/b**M; ahi=alo+Q(1,b**M*(8*M+1)**2)
    counts=Counter(); words=set(); bad=0
    for j in range(b**L):
        s=Q(j,b**(B+L)); f=(b*b-1)*b**B
        a=f*(alo+s)*b**L; c=f*(ahi+s)*b**L
        assert floor(a)==floor(c) # certified completed return word
        w=floor(a)%b**L; assert w not in words; words.add(w)
        robust=0; middle=0
        for i,n in enumerate(range(B+1,2*B-2)):
            digit=(w//b**(L-1-i))%b
            y=(u[n+2]-u[n])/b+(b*b-1)*b**(n-1)*s
            hit=Q(1,4)<=y%1<=Q(3,4)
            if 5<=digit<=10:
                robust+=1; assert hit
            middle+=hit
        counts[robust]+=1
        bad+=16*middle<3*L
    assert len(words)==b**L
    assert all(counts[k]==comb(L,k)*6**k*10**(L-k) for k in range(L+1))
    return dict(B=B,L=L,seed_count=b**L,robust_histogram=[counts[k] for k in range(L+1)],raw_bad_count=bad)

def rational_tail(K):
    # Formal t=1/n coefficient of original source.
    rc={k:sum((Q(w*a**(k-1),8**k) for w,a in ((4,7),(-2,4),(-1,3),(-1,2))),Q(0)) for k in range(1,K+1)}
    c={}
    for k in range(2,K+1):
        c[k]=(rc[k]-b*sum(c[j]*comb(k-1,j-1) for j in range(2,k)))/(b-1)
    assert rc[1]==0 and c[2]==Q(1,64)
    for k in range(2,K+1):
        assert (b-1)*c[k]+b*sum(c[j]*comb(k-1,j-1) for j in range(2,k))==rc[k]
    def tail(n):return sum(c[k]/n**k for k in c)
    def mutant(n):return b*tail(n-1)-tail(n)
    N=64; u=Q(0)
    for n in range(1,N+1):u=b*u+r(n)
    beta=(u+tail(N))/b**N
    for n in range(N+1,N+33):
        assert mutant(n)>mutant(n+1)>0
        u=b*u+mutant(n)
        assert u+tail(n)==b**n*beta
    return dict(K=K,coefficients=[str(c[k]) for k in c],N=N,checked_mutant_clocks=32,seam_decreasing=r(N)>mutant(N+1))

if __name__=='__main__':
    print(json.dumps(dict(pair=[pair_control(n) for n in (2,8,32,128,512)],seed=[seed_control(B) for B in (2,3,4,8,16,32,64,128,256,512)],family=[finite_family(N) for N in (8,32,128,512)],return_types=[return_types(B) for B in (4,5,6)],rational_tail=[rational_tail(K) for K in (2,3,4,6,8)]),indent=2))
