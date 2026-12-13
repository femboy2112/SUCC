"""Gandalf V: exact/certified finite controls (standard library only).
No asymptotic, digit-normality, or full-repository certificate.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm, factorial
from itertools import product
from functools import lru_cache


def force(n):
    return F(4, 8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def raw_source(last):
    u=F(0); xs=[u]
    for n in range(1,last+1):
        r=force(n)
        assert r==F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
        u=(16*u+r)%1; xs.append(u)
    return xs


def gaussian(last):
    x=y=F(0); ys=[y]
    for j in range(1,8*last+1):
        x,y=x+y+F(1,j),y-x
        if j%8==0: ys.append(y)
    return ys


def order16(p):
    v,t=16%p,1
    while v!=1:
        v=v*16%p;t+=1
    return t


def good(B):
    return [p for p in range(4*B+1,8*B+1)
            if all(p%d for d in range(2,isqrt(p)+1)) and order16(p)**3>=p]


def rail(n,p):
    k=8*n//p
    c=(F(0),F(1,2),F(3,4),F(5,6))[k]
    return F((4*pow(16,n,p)*(-1)**((p-1)//2)*c.numerator*pow(c.denominator,-1,p))%p,p)


def primary(y,p):
    d=y.denominator
    if d%p: return F(0)
    assert (d//p)%p
    return F((y.numerator*pow(d//p,-1,p))%p,p)


def centered(t):
    return (t+F(1,2))%1-F(1,2)


def B2(t):
    t%=1
    return t*t-t+F(1,6)


def green(points):
    """Exact O(N log N) rational operations, independent of branch sweep."""
    n=len(points)
    xx=[x%1 for x in points]
    d=lcm(*(x.denominator for x in xx))
    a=sorted(x.numerator*(d//x.denominator) for x in xx)
    s=sum(a)
    sq=n*sum(x*x for x in a)-s*s
    lin=sum((2*i-n+1)*x for i,x in enumerate(a))
    return F(1,6)+F(2*sq-2*d*lin,n*n*d*d)


def primitive(points,b=16):
    return green(points)-green([b*x for x in points])/b**2


def direct(points,b=16):
    # Independent O(N^2) kernel evaluator on one exact integer grid.
    xx=[x%1 for x in points];d=lcm(*(x.denominator for x in xx))
    a=[x.numerator*(d//x.denominator) for x in xx];total=0
    for x,y in product(a,repeat=2):
        t=(x-y)%d;k=b*t//d
        total+=(b*b-1-6*k*(k+1))*d+6*b*(2*k+1-b)*t
    return F(total,6*b*b*d*len(a)**2)


def rect(x,y):
    return (x*y[0],x*y[1])


def zadd(z,w):return (z[0]+w[0],z[1]+w[1])
def zmul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z):return (z[0],-z[1])
def norm(z):return z[0]**2+z[1]**2
def wedge(z,w):return z[0]*w[1]-z[1]*w[0]
def zp(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def alg_checks():
    count=0
    for b in (2,3,4,8,16):
        for N in (1,2,7,19):
            xx=[F((i*i*17+3*i+b)%31,31) for i in range(N)]
            assert primitive(xx,b)==direct(xx,b)>=0
            assert primitive([x+F(13,17) for x in xx],b)==primitive(xx,b)
            count+=1
        assert primitive([F(i,b) for i in range(b)],b)==0
        assert primitive([F(0)],b)==F(b*b-1,6*b*b)
    print('PASS',count,'exact Green sort/direct cloud cases plus 10 grid/lock controls')
    count=0
    for shift in range(1,13):
        a=[zp(F(i-3,shift)) for i in range(1,9)]
        c=[zp(F((i*shift)%13-6,7)) for i in range(1,9)]
        if shift==1:c=a
        if shift==2:c=list(map(conj,a))
        n=len(a)
        Q=[[sum((x[i]*y[j] for x,y in zip(a,c)),F(0))/n for j in range(2)] for i in range(2)]
        W=tuple(sum((zmul(x,y)[i] for x,y in zip(a,c)),F(0))/n for i in range(2))
        V=tuple(sum((zmul(x,conj(y))[i] for x,y in zip(a,c)),F(0))/n for i in range(2))
        assert Q==[[(W[0]+V[0])/2,(W[1]-V[1])/2],[(W[1]+V[1])/2,(V[0]-W[0])/2]]
        det=Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0]
        assert 4*det==norm(V)-norm(W)
        assert det==sum((wedge(x,xp)*wedge(y,yp) for (x,y),(xp,yp) in product(zip(a,c),repeat=2)),F(0))/(2*n*n)
        assert sum(v*v for row in Q for v in row)==(norm(W)+norm(V))/2
        for z in a+c:
            assert norm(z)==1
            r=z; T=z[0]
            for _ in range(4):
                r=zmul(r,r); T=2*T*T-1
                assert r[0]==T
            # cot(theta/2) = sin(theta)/(1-cos(theta)); rational doubling
            if z[0]!=1:
                g=z[1]/(1-z[0]);assert (1+g*g)/2==1/(1-z[0])
                if g:
                    zz=zmul(z,z);assert zz[0]!=1
                    assert zz[1]/(1-zz[0])==(g*g-1)/(2*g)
        count+=1
    print('PASS',count,'exact quadrature/determinant/wedge/Chebyshev/Cayley groups')


# Certified trig intervals. All arithmetic below is rational. Machin formula is classical.
S=2**40

def atan_interval(q,terms=24):
    p=sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(terms)),F(0))
    nxt=F((-1)**terms,(2*terms+1)*q**(2*terms+1))
    return min(p,p+nxt),max(p,p+nxt)

a0,a1=atan_interval(5);b0,b1=atan_interval(239)
PI=(16*a0-4*b1,16*a1-4*b0)
PI0=F(round(S*(PI[0]+PI[1])/2),S)
assert F(3)<PI[0]<=PI[1]<F(22,7) and max(abs(PI0-x) for x in PI)<=F(1,S)
assert F(4**31,factorial(31))<F(1,S) and F(4**32,factorial(32))<F(1,S)


def bracket(x):
    mid=F(round(S*x),S)
    return (mid-F(8,S),mid+F(8,S))


@lru_cache(maxsize=8192)
def cis(t):
    t0=F(round(S*centered(t)),S)
    a=2*PI0*t0
    assert abs(a)<4
    # |arg error| <= (pi+1)/S; Lipschitz trig, Taylor and rounding cost <8/S.
    c=F(1);s=a;termc=F(1);terms=a
    for k in range(1,16):
        termc*= -a*a/F((2*k-1)*(2*k));c+=termc
        terms*= -a*a/F((2*k)*(2*k+1));s+=terms
    return bracket(c),bracket(s)


def Iadd(a,b):return (a[0]+b[0],a[1]+b[1])
def Ineg(a):return (-a[1],-a[0])
def Isub(a,b):return Iadd(a,Ineg(b))
def Imul(a,b):
    v=[x*y for x,y in product(a,b)];return (min(v),max(v))
def Iscale(a,s):return Imul(a,(s,s))
def Imean(xs):
    xs=list(xs);return (sum(x[0] for x in xs)/len(xs),sum(x[1] for x in xs)/len(xs))
def Ioverlap(a,b):return max(a[0],b[0])<=min(a[1],b[1])
def Iabsbound(a):return max(abs(a[0]),abs(a[1]))
def Inorm(z):return Iadd(Imul(z[0],z[0]),Imul(z[1],z[1]))


def fixed_orientation(Y,A,h=1):
    C=[(y-a)%1 for y,a in zip(Y,A)]
    aa=[cis(h*a) for a in A];cc=[cis(h*c) for c in C]
    W=tuple(Imean(z) for z in zip(*(cis(h*y) for y in Y)))
    V=tuple(Imean(z) for z in zip(*(cis(h*(a-c)) for a,c in zip(A,C))))
    Q=[[Imean(Imul(a[i],c[j]) for a,c in zip(aa,cc)) for j in range(2)] for i in range(2)]
    P=[[Iscale(Iadd(W[0],V[0]),F(1,2)),Iscale(Isub(W[1],V[1]),F(1,2))],
       [Iscale(Iadd(W[1],V[1]),F(1,2)),Iscale(Isub(V[0],W[0]),F(1,2))]]
    assert all(Ioverlap(Q[i][j],P[i][j]) for i,j in product(range(2),repeat=2))
    det=Isub(Imul(Q[0][0],Q[1][1]),Imul(Q[0][1],Q[1][0]))
    assert Ioverlap(Iscale(det,4),Isub(Inorm(V),Inorm(W)))
    return det


def lock_seed(ys,B):
    d=1
    while d<16**(2*B)*B*B:d*=3
    return -F(round(d*ys[2*B]/16**(2*B)),d)


def enclose(x,places=9):
    d=10**places
    return (x*d).__floor__(),-(-x*d).__floor__()


def shell_checks():
    ys=gaussian(384)
    for B in (32,80,192):
        ns=range(B,2*B);ps=good(B);Y=[(4*ys[n])%1 for n in ns]
        seed=lock_seed(ys,B)
        Yl=[(4*(ys[n]+16**n*seed))%1 for n in ns]
        J=primitive(Y);Jl=primitive(Yl)
        assert J==direct(Y) and Jl==direct(Yl)
        V=[];Vl=[];pc=0
        chosen=(ps[0],ps[len(ps)//2],ps[-1]);direct_count=0
        for p in ps:
            A=[rail(n,p) for n in ns]
            for y,yl,a in zip(Y,Yl,A):
                assert a==primary(y,p)==primary(yl,p)
                pc+=1
            diff=[2*a-y for a,y in zip(A,Y)]
            diffl=[2*a-y for a,y in zip(A,Yl)]
            v=primitive(diff);vl=primitive(diffl)
            assert v>=0 and vl>=0
            V.append(v);Vl.append(vl)
            if p in chosen:
                assert v==direct(diff) and vl==direct(diffl);direct_count+=2
        mean=sum(V)/len(ps);meanl=sum(Vl)/len(ps)
        print('B',B,'primes',len(ps),'primary cases',pc,'direct transverse checks',direct_count)
        print('actual: E sum / E difference / 4mean det',*[enclose(x) for x in (J,mean,mean-J)])
        print('locked: E sum / E difference / 4mean det',*[enclose(x) for x in (Jl,meanl,meanl-Jl)])
        # Predeclared sample for the more costly certified trigonometric check.
        if B==32:
            for p in chosen:
                A=[rail(n,p) for n in ns]
                for h in (1,3):
                    for X in (Y,Yl):
                        det=fixed_orientation(X,A,h)
                        print('certified det B,p,h,lock',B,p,h,X is Yl, enclose(det[0]),enclose(det[1]))
    print('PASS selected Gaussian primary/orientation energy and wrong-seed checks')


def return_checks():
    xs=raw_source(400)
    count=0
    for B in (31,67,127):
        for n in range(B,2*B):
            drift=F(0)
            for d in range(1,5):
                drift=16*drift+force(n+d)
                assert (xs[n+d]-xs[n]-drift-(16**d-1)*xs[n])%1==0
                count+=1
    print('PASS',count,'exact literal four-pole corrected return phases')
    # A certified completed shell: positive tail at depth 8, no stored pi digits.
    B=31;depth=8
    zs=[(xs[n]+sum((force(n+j)/16**j for j in range(1,depth+1)),F(0)))%1 for n in range(B,2*B+4)]
    err=F(1,16**depth*(8*(B+depth)+1)**2)
    def Z(n,h):
        cc=cis(h*zs[n-B]);rho=2*PI[1]*abs(h)*err
        return tuple((a-rho,b+rho) for a,b in cc)
    for h in (1,3):
        W=tuple(Imean(z) for z in zip(*(Z(n,h) for n in range(B,2*B))))
        for m in (2,3,4):
            rhs=(F(1,m),F(1,m))
            for d in range(1,m):
                real=Imean(Z(n,(16**d-1)*h)[0] for n in range(B,2*B))
                rhs=Iadd(rhs,Iscale(real,F(2*(m-d),m*m)))
            rhs=Iadd(rhs,(F(3*(m-1),B),)*2)
            assert Inorm(W)[1]<=rhs[0]
    print('PASS 6 certified completed-shell one-sided cosine inequalities')


def product_checks():
    # Exact algebraic version of the sine/Dirichlet identity on rational unit points.
    cases=0
    for t in (F(1,3),F(2,3),F(-3,5),F(3,4),F(5,9)):
        z=zp(t)
        for b in (2,4,16):
            for L in (1,2):
                a=z; lhs=(F(1),F(0))
                for _ in range(L):
                    term=(F(1),F(0)); tot=term
                    for _ in range(1,b):
                        term=zmul(term,a);tot=zadd(tot,term)
                    lhs=zmul(lhs,tot);a=zmul(term,a)
                assert zmul(lhs,(1-z[0],-z[1]))==(1-a[0],-a[1])
                cases+=1
    print('PASS',cases,'exact radix geometric products (sine-action identity squared via norm)')


if __name__=='__main__':
    alg_checks();return_checks();product_checks();shell_checks()
