"""Exact rational selected-source and control receipts for Gandalf III.
Run: python verify_cucc.py (Python standard library only).
No pi digit oracle; no asymptotic or full-repository certificate.
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm


def force(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def states(stop):
    u, H = F(0), 1
    raw, cof = [u], [u]
    for n in range(1,stop+1):
        r=force(n)
        assert r==F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
        u=(16*u+r)%1
        H=lcm(H,3,2*n-1)
        raw.append(u)
        cof.append(F((H*u).__floor__(),H))
    return raw,cof


def kernel(t,b):
    t%=1
    k=(b*t).__floor__()
    return F(b*b-1-6*k*(k+1),6*b*b)+F(2*k+1-b,b)*t


def direct(points, scale,b=16):
    return sum((a*c*kernel(x-y,b) for x,a in points.items()
                for y,c in points.items()),F(0))/scale**2


def flow_cost(counts):
    # Integer weights. Center the discrepancy on the uniform branch law.
    b=len(counts)
    total=sum(counts)
    acc=0
    prefix=[]
    for c in counts:
        acc+=b*c-total
        prefix.append(acc)
    assert acc==0
    return 2*(b*sum(x*x for x in prefix)-sum(prefix)**2)


def sweep(points,scale,b=16):
    # t=b*u in [0,1); translation by 1/b only permutes branches.
    counts=[0]*b
    events=[]
    for x,w in points.items():
        x%=1
        d=(b*x).__floor__()
        counts[d]+=w
        t=1-(b*x-d)
        if t<1:
            events.append((t,d,w))
    events.sort()
    last=F(0)
    accum=F(0)
    for t,d,w in events:
        if t!=last:
            accum+=(t-last)*flow_cost(counts)
            last=t
        counts[d]-=w
        counts[(d+1)%b]+=w
    accum+=(1-last)*flow_cost(counts)
    # Divide by b for Green conversion, b^2 for centering scale, and b
    # for the integer expression for centered squared prefix norm.
    return accum/(b**4*scale**2)


def counter(xs):
    return Counter(x%1 for x in xs)


def enclose(x,eps=F(0),places=9):
    d=10**places
    lo=(max(F(0),x-eps)*d).__floor__()
    hi=-(-(x+eps)*d).__floor__()
    return (lo,hi,d)


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def order16(p):
    v=16%p
    n=1
    while v!=1:
        v=v*16%p
        n+=1
    return n


def gaussian(stop):
    a=c=F(0)
    out=[c]
    for j in range(1,8*stop+1):
        a,c=a+c+F(1,j),c-a
        if j%8==0:
            out.append(c)
    return out


def primary(y,p):
    d=y.denominator
    if d%p:
        return F(0)
    d//=p
    assert d%p
    return F(y.numerator*pow(d,-1,p)%p,p)


def coupling(ys,rs,b=16):
    N=len(ys)
    A=[(4*r)%1 for r in rs]
    C=[(4*(y-r))%1 for y,r in zip(ys,rs)]
    Y=[4*y%1 for y in ys]
    assert all((a+c)%1==y for a,c,y in zip(A,C,Y))
    prod=Counter((a+c)%1 for a in A for c in C)
    joint=Counter({k:N*v for k,v in counter(Y).items()})
    diff=joint.copy()
    diff.subtract(prod)
    E=sweep(counter(Y),N,b)
    P=sweep(prod,N*N,b)
    R=sweep(counter(A),N,b)
    D=sweep(diff,N*N,b)
    assert 0<=P<=R and D>=0
    assert (E-D-P)**2<=4*D*P
    for q in (32,64):
        ia=[(q*a).__floor__() for a in A]
        ic=[(q*c).__floor__() for c in C]
        ca,cc=Counter(ia),Counter(ic)
        tab=Counter(zip(ia,ic))
        diag=Counter()
        for (i,j),v in tab.items():
            diag[F((i+j+1)%q,q)]+=N*v
        for i,a in ca.items():
            for j,c in cc.items():
                diag[F((i+j+1)%q,q)]-=a*c
        assert sum(diag.values())==0
        Dq=sweep(diag,N*N,b)
        assert Dq==direct(diag,N*N,b)
        assert abs(D-Dq)<=F(8*(b-1),b*q)
    return E,P,R,D


def main():
    # Null, alias, grid, and nontrivial signed controls across bases.
    controls=0
    for b in (2,3,4,8,16):
        grid=counter(F(k,b) for k in range(b))
        assert sweep(grid,b,b)==direct(grid,b,b)==0
        lock=counter([F(0)]*7)
        assert sweep(lock,7,b)==direct(lock,7,b)==F(b*b-1,6*b*b)
        x=Counter({F(0):3,F(1,7):-2,F(3,11):-1})
        assert sweep(x,3,b)==direct(x,3,b)>0
        # Translation by a branch permutes labels.
        xx=Counter({(t+F(1,b))%1:w for t,w in x.items()})
        assert sweep(xx,3,b)==sweep(x,3,b)
        controls+=4
    print('PASS',controls,'exact grid/lock/signed/translation controls')
    raw,cof=states(255)
    for B in (31,67,127):
        r=counter(raw[B:2*B]); v=counter(cof[B:2*B])
        R=sweep(r,B); V=sweep(v,B)
        assert R==direct(r,B) and V==direct(v,B)
        H=lcm(3,*range(1,2*B,2))
        assert abs(R-V)<=F(15,16*H)
        depth=12
        approx=counter(raw[n]+sum((force(n+j)/16**j for j in range(1,depth+1)),F(0)) for n in range(B,2*B))
        Z=sweep(approx,B)
        assert Z==direct(approx,B)
        err=F(15,16*16**depth*(8*(B+depth)+1)**2)
        assert abs(R-Z)<=F(15,16*(8*B+1)**2)
        print('BBP B=',B,'raw=',enclose(R),'cofactor=',enclose(V),'completed enclosure=',enclose(Z,err))
    ys=gaussian(178)
    for B in (23,47,89):
        primes=[p for p in range(4*B+1,8*B+1) if prime(p) and order16(p)**3>=p]
        assert primes
        shell=ys[B:2*B]
        for N,y in zip(range(B,2*B),shell):
            d=(4*y-raw[N+1])%1
            assert min(d,1-d)<=F(12,8*N+1)+F(1,(8*(N+1)+1)**2)
        for p in sorted({primes[0],primes[-1]}):
            rs=[primary(y,p) for y in shell]
            coeffs=(F(0),F(1,2),F(3,4),F(5,6))
            for N,r in zip(range(B,2*B),rs):
                c=coeffs[8*N//p]
                a=c.numerator*pow(c.denominator,-1,p)%p
                assert r==F(pow(16,N,p)*(-1)**((p-1)//2)*a%p,p)
            E,P,R,D=coupling(shell,rs)
            print('PRIME B=',B,'p=',p,'order=',order16(p), 'joint/product/rail/coupling=',*[enclose(x) for x in (E,P,R,D)])
    # Hostile coherent complement: uniform grid marginal, sum locked.
    b=16
    rs=[F(k,b) for k in range(b)]
    # coupling() scales by 4, so choose rs/4 for a uniform scaled rail.
    E,P,R,D=coupling([F(0)]*b,[r/4 for r in rs],b)
    assert P==R==0 and E==D==F(255,1536)
    print('PASS uniform marginal + locked complement: exact maximal coupling, zero product')
    rs=[F(k,4*17) for k in range(17)]
    E,P,R,D=coupling([2*r for r in rs],rs,b)
    assert E==P==R and D==0
    print('PASS deterministic equal rails on odd grid: full dependence, zero signed sum defect')


if __name__=='__main__':
    main()
