"""Exact marked Collatz carry, common-history Gamma, and Talisman ports.

No selected-orbit probability, interchange of radix bases, or termination claim.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm, comb

def valuation(n,p=2):
    if n==0: raise ValueError("zero valuation")
    n=abs(n); a=0
    while n%p==0: n//=p; a+=1
    return a

def step(x):
    if x<=0 or x%2!=1: raise ValueError("positive odd seed required")
    a=valuation(3*x+1)
    return (3*x+1)//2**a,a

def itinerary(x,n):
    w=[]; xs=[x]
    for _ in range(n):
        x,a=step(x);w.append(a);xs.append(x)
    return tuple(w),xs

def mark(w):
    c=A=0; ps=[1]; cs=[0]
    for a in w:
        if type(a) is not int or a<1: raise ValueError("positive depths")
        c,A=3*c+2**A,A+a;ps.append(2**A);cs.append(c)
    return len(w),A,c,ps,cs

def explicit(w):
    l,A,_,ps,_=mark(w)
    return sum(3**(l-1-j)*ps[j] for j in range(l))

def decode(l,A,C):
    if l==0:
        if A or C: raise ValueError("invalid identity")
        return ()
    if l<0 or A<l or C<=0: raise ValueError("invalid mark")
    out=[]
    for k in range(l,1,-1):
        d=C-3**(k-1)
        if d<=0: raise ValueError("invalid carry")
        a=valuation(d);out.append(a);C=d//2**a
    out.append(A-sum(out))
    if C!=1 or min(out)<1: raise ValueError("invalid carry")
    return tuple(out)

def apply(w,x):
    l,A,C,_,_=mark(w)
    return F(3**l*x+C,2**A)

def cylinder(w):
    l,A,C,_,_=mark(w);m=2**(A+1)
    return (2**A-C)*pow(3**l,-1,m)%m,m

def lattice(w):
    x,dx=cylinder(w); y=apply(w,x)
    assert y.denominator==1
    return x,dx,int(y),2*3**len(w)

def glue(u,v):
    x,dx,y,dy=lattice(u);z,dz= cylinder(v)
    k=((z-y)//2*pow(dy//2,-1,dz//2))%(dz//2) if dz>2 else 0
    return x+dx*k,dx*(dz//2),int(apply(v,y+dy*k)),2*3**(len(u)+len(v))

def coefficients(s,n):
    s=F(s); a=[F(1)]
    for j in range(1,n): a.append(a[-1]*(s+j-1)/j)
    return a[:n]

def order(s,q,values,forward=True):
    v=list(map(F,values));q=F(q);n=len(v)
    if not forward: return list(reversed(order(s,q,list(reversed(v)))))
    a=coefficients(s,n)
    return [sum((a[j]*q**j*v[i-j] for j in range(i+1)),F()) for i in range(n)]

def endpoints(w):
    l,A,C,P,X=mark(w)
    return X,[0]+P[:-1],[-F(p,3) for p in P[:-1]]+[C]

def cut_weights(n,s,q):
    if n<0 or F(s)<=0 or not (0<F(q)<1): raise ValueError("positive cut law")
    a=[b*F(q)**j for j,b in enumerate(coefficients(s,n+1))]
    z=sum(a)
    return [b/z for b in a]

def cut_data(w):
    l,A,C,P,X=mark(w)
    return [(3**(l-j),X[j],P[j],mark(w[j:])[2]) for j in range(l+1)]

def cut_defect(w,s,q):
    rows=cut_data(w);p=cut_weights(len(w),s,q)
    ex=lambda i:sum(t*r[i] for t,r in zip(p,rows))
    diagonal=sum(t*(r[0]*r[1]+r[2]*r[3]) for t,r in zip(p,rows))
    independent=ex(0)*ex(1)+ex(2)*ex(3)
    pair=sum(p[i]*p[j]*((rows[i][0]-rows[j][0])*(rows[j][1]-rows[i][1])+
                        (rows[j][2]-rows[i][2])*(rows[i][3]-rows[j][3]))
             for i in range(len(rows)) for j in range(i+1,len(rows)))
    return diagonal,independent,pair

def poles(j):
    # Exact TL-01 original signed lanes, including factor 15.
    return (F(60,8*j-7),F(-30,8*j-4),F(-15,8*j-3),F(-15,8*j-2))

def talisman_rows(n):
    r=F();D=1
    for j in range(1,n+1):
        lanes=poles(j);g=sum(lanes);r=16*r+g;D=lcm(D,g.denominator)
        yield j,r,D,16**j*D,lanes

def turn(x,h):
    """Exact phase of chi_h(iota(x)); uniquely divisible TL-02 extension to Q."""
    x=F(x);h=F(h)
    a=valuation(x.denominator)
    x*=2**a;h/=2**a
    d=h.denominator;b=valuation(d);m=2**b;o=d//m
    z=0 if m==1 else o*((x.numerator*pow(x.denominator,-1,m)*pow(o,-1,m))%m)
    return (h.numerator*(x-z)/d)%1

def pullback_turn(w,x,h):
    l,A,C,_,_=mark(w);h=F(h)
    return (turn(x,h*F(3**l,2**A))+turn(C,h/2**A))%1

def masked_report(R,D,m):
    return (turn(R+D,F(1,m))-turn(R,F(1,m)))%1

def signed_decode(residue,m,H):
    if m<=2*H: raise ValueError("insufficient signed aperture")
    z=residue%m
    if z>m//2:z-=m
    if abs(z)>H:raise ValueError("residue outside claimed bound")
    return z

def extremes(l,A):
    if l<1 or A<l: raise ValueError("nonempty legal word")
    return 3**l-2**l,3**(l-1)+2**(A-l+1)*(3**(l-1)-2**(l-1))

def margin(w,x):
    l,A,C,_,_=mark(w)
    return (2**A-3**l)*x-C

def margin_convolution(w,x):
    l,A,C,P,_=mark(w)
    return sum(3**(l-1-j)*P[j]*((2**a-3)*x-1) for j,a in enumerate(w))

def binary_shape_mass(n,A):
    if A<n or n<1:return F(0)
    return F(comb(A-1,n-1),2**A)

def low_sum_mass(n,A):
    return sum((binary_shape_mass(n,j) for j in range(n,A+1)),F())
