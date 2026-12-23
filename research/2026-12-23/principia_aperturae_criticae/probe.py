"""Exact signed aperture, Mellin boundary moments and sister conductor.
No floating point, zeta zero coordinates, fitted asymptotics or oracle."""
from fractions import Fraction as Q
from math import comb, lcm
import importlib.util
from pathlib import Path
import json

p=Path(__file__).resolve().parents[1]/"principia_trianguli_pascaliani"/"probe.py"
sp=importlib.util.spec_from_file_location("pascal_parent",p)
TP=importlib.util.module_from_spec(sp);sp.loader.exec_module(TP)
CO=TP.CO

def interval(a,b=None):
    return Q(a),Q(a if b is None else b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z),max(z)
def scale(a,k):return mul(a,interval(k))
def grid(a):return CO.floor_grid(a[0]),CO.ceil_grid(a[1])
def ungrid(a):return Q(a[0],CO.SCALE),Q(a[1],CO.SCALE)
def log(x):
    x=Q(x);return ungrid(CO.log_interval_ratio(x.numerator,x.denominator))
def intersects(a,b):return max(a[0],b[0])<=min(a[1],b[1])

def coefficients(logs,n,q=1):
    """R(x) if q=1, or R(x)-qR(x/q), on [n,n+1)."""
    a=ungrid(logs[n]);c=1
    if q>1 and n>=q:
        a=sub(a,scale(ungrid(logs[n//q]),q));c=0
    return a,c

def cell_moment(a,c,l,u,order=0):
    """Integral (A-c*x) (log x)^order / x^2, order 0 or 1."""
    L,U=log(l),log(u)
    if order==0:
        return sub(scale(a,1/l-1/u),scale(sub(U,L),c))
    if order==1:
        v=sub(scale(add(L,interval(1)),1/l),scale(add(U,interval(1)),1/u))
        w=scale(sub(mul(U,U),mul(L,L)),Q(c,2))
        return sub(mul(a,v),w)
    raise ValueError("orders 0 and 1")

def moments(logs,start,end,q=1,order=0):
    if q<1 or start<1 or start>end or end>=len(logs):
        raise ValueError("domain")
    l=Q(start);end=Q(end);lo=hi=0
    while l<end:
        n=l.numerator//l.denominator;u=min(end,Q(n+1))
        a,c=coefficients(logs,n,q)
        v,w=grid(cell_moment(a,c,l,u,order));lo+=v;hi+=w;l=u
    return lo,hi

def boundary_receipt(logs,X,q):
    direct0= moments(logs,1,X,q,0)
    direct1= moments(logs,1,X,q,1)
    Y= max(Q(1),Q(X,q))
    boundary0=moments(logs,Y,X,1,0)
    boundary1=ungrid(moments(logs,Y,X,1,1))
    correction=mul(log(q),ungrid(moments(logs,1,Y,1,0)))
    rhs1=grid(sub(boundary1,correction))
    assert intersects(direct0,boundary0)
    assert intersects(direct1,rhs1)
    return dict(X=X,q=q,zero=direct0,zero_boundary=boundary0,
                first=direct1,first_boundary=rhs1)

def energy(logs,X,q):
    low=high=0
    for n in range(1,X):
        a,c=coefficients(logs,n,q)
        lo,hi=grid(a)
        u,v=CO.cell_energy(lo,hi,n,Q(c));low+=u;high+=v
    return low,high

def energy_box(logs,X,q,parts=20):
    lo=hi=0
    for n in range(1,X):
        a,c=coefficients(logs,n,q)
        for j in range(parts):
            l,u=Q(n)+Q(j,parts),Q(n)+Q(j+1,parts)
            v,w=CO.square((a[0]-c*u,a[1]-c*l))
            lo+=CO.floor_grid(v/(parts*u*u));hi+=CO.ceil_grid(w/(parts*l*l))
    return lo,hi

def cross_energy(logs,X,q):
    lo=hi=0
    for n in range(q,X):
        A=ungrid(logs[n]);B=ungrid(logs[n//q])
        v=scale(mul(A,B),Q(1,n*(n+1)))
        w=mul(add(scale(A,Q(1,q)),B),log(Q(n+1,n)))
        a,b=grid(add(sub(v,w),interval(Q(1,q))))
        lo+=a;hi+=b
    return lo,hi

def signed_gram(logs,X,q):
    assert X%q==0
    a=ungrid(energy(logs,X,1));b=scale(ungrid(energy(logs,X//q,1)),q)
    c=scale(ungrid(cross_energy(logs,X,q)),2*q)
    actual=energy(logs,X,q);rhs=grid(sub(add(a,b),c))
    assert intersects(actual,rhs)
    return dict(X=X,q=q,E=grid(a),folded=grid(b),signed_cross=grid(c),direct=actual,reconstructed=rhs)

def square_block_residual(logs,X,q):
    from math import isqrt
    lo=hi=0
    for n in range(1,X):
        j=isqrt(n);m=j*j
        a,c=coefficients(logs,n,q);b,d=coefficients(logs,m,q)
        v=sub(a,sub(b,interval(d*m)))
        u,w=grid(v);l,h=CO.cell_energy(u,w,n,Q(c));lo+=l;hi+=h
        if m>=q:
            end=(j+1)**2
            cap=scale(log(end),4*j+2+q)
            assert max(abs(v[0]),abs(v[1]))<=cap[1]
    return lo,hi

def odd(x):
    while x%2==0:x//=2
    return x

def raw_force(n):
    a=8*n-7
    return sum((Q(w,a+s) for w,s in ((4,0),(-2,3),(-1,4),(-1,5))),Q(0))

def sister_receipt(cl,N):
    U=Q(0);oldH=1;oldc=Q(0);out=[]
    for n in range(1,N+1):
        r=raw_force(n);U=16*U+r
        H=lcm(3,odd(cl[2*n-1]));K=odd(cl[8*n-3])
        assert K%U.denominator==0 and K%H==0
        HU=H*U;floor=HU.numerator//HU.denominator
        c=HU-floor;a=c/H
        assert 0<=a<Q(1,H)
        if n>=2:
            v=16*(H//oldH)*oldc+H*r
            assert c==v-v.numerator//v.denominator
        if n>=2:
            H2=odd(cl[4*n-1])
            A=Q(H2,H**2);T=Q(cl[4*n-1],cl[2*n-1]**2)
            depth=(4*n-1).bit_length()-1
            assert T==A*Q(2)**(2-depth)
            D=Q(1,H);D2=Q(1,H2)
            assert D2/D**2==1/A
        else:A=T=None
        out.append(dict(n=n,H=str(H),K=str(K),force=str(r),U=str(U),floor=str(floor),
                        normalized_carry=str(c),width_error=str(a),
                        signed_ratio=str(A),full_ratio=str(T)))
        oldH,oldc=H,c
    for n in (2,3,5):
        F=odd(cl[2*n-1]);j=0
        while 2*(n*2**(j+1))-1<len(cl):j+=1
        # Exact multiplicative version of dyadic signed telescoping.
        left=Q(1)
        for k in range(j):
            h=odd(cl[2*n*2**k-1]);h2=odd(cl[4*n*2**k-1])
            left*=Q(h2,h*h)**(2**(j-1-k))
        assert left==Q(odd(cl[2*n*2**j-1]),F**(2**j))
    return out

def bernstein_moment(L,k,values):
    return comb(L,k)*sum(((-1)**j*comb(L-k,j)*values(k+j) for j in range(L-k+1)),Q(0))

def virtual(n,J):
    return sum((Q(1,16**j)*raw_force(n+j) for j in range(1,J+1)),Q(0))

def flux_receipt(L,J):
    rows=[]
    for k in range(L+1):
        A=bernstein_moment(L,k,lambda n:raw_force(n+1))
        V0=bernstein_moment(L+1,k,lambda n:virtual(n,J))
        V1=bernstein_moment(L+1,k+1,lambda n:virtual(n,J))
        E=Q(1,16**J)*bernstein_moment(L,k,lambda n:raw_force(n+J+1))
        assert A==Q(16*(L+1-k),L+1)*V0+Q(15*(k+1),L+1)*V1+E
        assert A>0 and V0>0 and V1>0 and E>0 and E<=A/16**J
        rows.append([str(A),str(V0),str(V1),str(E)])
    return dict(L=L,J=J,rows=rows)

def receipt():
    N=272;tab=TP.rows(N);g,cl,marks=TP.compile_apertures(tab);logs=CO.prefix_logs(marks)
    out=[boundary_receipt(logs,X,q) for X in (13,32,128,256) for q in (2,3,5)]
    boxes=[]
    for q in (2,3):
        a=energy(logs,49,q);b=energy_box(logs,49,q)
        assert b[0]<=a[0]<=a[1]<=b[1]
        boxes.append(dict(q=q,analytic=a,boxes=b))
    # Signed integer source divided by own chronological mean, finite prefix.
    # Raw T at X<q is zero, corrected T=-x there; explicitly test origin.
    assert energy(logs,2,2)==(CO.SCALE,CO.SCALE)
    # Native mark mutation: false tick six must change signed finite response.
    fake=CO.prefix_logs(marks,fake_at=6)
    assert not intersects(moments(logs,1,7,2),moments(fake,1,7,2))
    return dict(scale=CO.SCALE,marks=marks,boundary_moments=out,energy_boxes=boxes,
                critical_energy=[dict(X=X,E=energy(logs,X,1),T2=energy(logs,X,2),
                                      T3=energy(logs,X,3)) for X in (16,64,256)],
                signed_gram=[signed_gram(logs,X,q) for X,q in ((48,2),(96,3),(256,2))],
                fine_square_blocks=[dict(X=X,q=q,residual=square_block_residual(logs,X,q)) for X,q in ((64,2),(256,2),(256,3))],
                sister=sister_receipt(cl,32),
                raw_flux=[flux_receipt(L,J) for L,J in ((4,3),(7,6),(10,8))],
                fake_six=[moments(logs,1,7,2),moments(fake,1,7,2)],
                zero_inputs=False,RH_PROVED=False,critical_energy_bound_proved=False)

if __name__=="__main__":
    print(json.dumps(receipt(),sort_keys=True,separators=(",",":")))
