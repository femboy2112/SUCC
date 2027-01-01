"""Inverse-rail ternary odometer, exact clock and carry transport."""
from pathlib import Path
from fractions import Fraction as Q
import sys
HF=Path(__file__).resolve().parents[1]/"principia_horologii_fundamentalis"
sys.path.insert(0,str(HF))
from horologium import (check,Signal,v,actual_step,fast_step,clock,letter,
                        rooted_trace,backward,paid_ternary,gamma)
sys.path.remove(str(HF))

def a0(y):
    check(y)
    if y%3==0:raise ValueError("multiple of 3 has no inverse rail")
    return 2 if y%3==1 else 1

def point(y,j):
    if type(j) is not int or j<0:raise ValueError("nonnegative index")
    a=a0(y)+2*j;x=(2**a*y-1)//3
    assert actual_step(x)==(a,y)
    return x

def address(x):
    check(x)
    a,y=actual_step(x);j=(a-a0(y))//2
    assert j>=0 and a==a0(y)+2*j and point(y,j)==x
    return y,j

def residue(y,j,m):
    if j<0 or m<0:raise ValueError("nonnegative precision and index")
    M=3**(m+1)
    r=(pow(2,a0(y),M)*y*pow(4,j,M)-1)%M
    assert r%3==0
    return r//3

def index(y,N,m):
    """Unique rail-index residue from N mod 3^m, no real-position query."""
    if m<0:raise ValueError("nonnegative depth")
    a0(y);j=0;p=1
    for depth in range(1,m+1):
        mod=3*p
        opts=[j+d*p for d in range(3) if residue(y,j+d*p,depth)==N%mod]
        assert len(opts)==1
        j=opts[0];p=mod
    return j

def lift(y,N,m,j,balanced=False):
    x=point(y,j);q,rem=divmod(x-N,3**m)
    if rem:raise ValueError("not in declared phase class")
    L=3**m;d=(-q)%3
    if balanced and d==2 and j>=L:d=-1
    jj=j+d*L;z=point(y,jj)
    J=Q(2**(a0(y)+2*j)*y*(Q(4)**(d*L)-1),3**(m+1))
    nxt,rem=divmod(z-N,3**(m+1))
    assert not rem and J.denominator==1 and 3*nxt==q+J
    return dict(y=y,N=N,m=m,j=j,x=x,q=q,d=d,J=int(J),next_j=jj,next_x=z,next_q=nxt)

def rail_intertwiner(y,z,x):
    """Rational affine conjugacy, integer and lawful on the marked y-rail."""
    A=2**a0(y)*y;B=2**a0(z)*z
    return Q(B*(3*x+1)-A,3*A)

def translate(y,z,j):
    x=point(y,j);t=rail_intertwiner(y,z,x);assert t==point(z,j)
    assert rail_intertwiner(y,z,4*x+1)==4*t+1
    return int(t)

def aperture(y,X):
    """Rail candidate count and minimum ternary address depth separating it."""
    if X<1:raise ValueError("positive cap")
    a=a0(y);r=(3*X+1)//(2**a*y)
    count=0 if r==0 else 1+(r.bit_length()-1)//2
    m=0
    while 3**m<count:m+=1
    return count,m

def shell(y,m,j):
    if not 0<=j<3**m:raise ValueError("canonical index class")
    A=2**a0(y)*y;L=3**m;x=point(y,j)
    mass=Q(1,2**(a0(y)+2*j))/(1-Q(1,4**L))
    return dict(y=y,m=m,j=j,L=L,x=x,residue=x%L,
                affine_P=4**L,affine_C=(4**L-1)//3,weight=str(mass),
                a=a0(y)+2*j,conductor=3**m)

def rail_count(y,m,j,X):
    count,_=aperture(y,X)
    return max(0,1+(count-1-j)//3**m)

def rail_clock(y,j,limit=1000):
    x=point(y,j);states,w,root=rooted_trace(y,limit)
    if not root:raise ValueError("rooted suffix not certified")
    # x=1 is already cut, not an uncut ground oscillator tick.
    word=() if x==1 else (a0(y)+2*j,)+w
    sig=Signal.word(word);sig.native()
    assert backward(1,word)[-1]==x
    return dict(y=y,j=j,x=x,a=a0(y)+2*j,clock=clock(word).row(),
                word=word,states=[1] if x==1 else [x]+states,
                P=sig.P,H3=sig.H,C=sig.C,B=sig.B,Dcarry=sig.D)

def rail_gamma(y,n,L=1):
    if n<0 or L<1:raise ValueError("nonnegative steps and positive stride")
    P=4**L;C=(P-1)//3
    inputs=[point(y,0)]+[C]*n
    out=tuple(point(y,i*L) for i in range(n+1))
    assert gamma(inputs,1,P)==out
    assert gamma(out,-1,P)==tuple(inputs)
    assert gamma(gamma(inputs,Q(3,2),P),Q(-3,2),P)==tuple(inputs)
    return dict(y=y,stride=L,P=P,C=C,inputs=inputs,outputs=out)

def newton_gamma(y,N,m):
    j=0;rows=[];lane=[point(y,0)-N];qs=[lane[0]]
    for depth in range(m):
        row=lift(y,N,depth,j);rows.append(row);j=row["next_j"]
        lane.append(Q(row["J"],3));qs.append(row["next_q"])
        assert j==index(y,N,depth+1)
    assert gamma(lane,1,Q(1,3))==tuple(qs)
    assert gamma(qs,-1,Q(1,3))==tuple(lane)
    return dict(y=y,N=N,rows=rows,quotients=qs,lane=list(map(str,lane)))

def seam(r,b,t,m):
    """All possible T mod 3^m for joint finite input address."""
    if b<1 or m<1 or r%2!=1:raise ValueError("odd address and positive depths")
    r%=2**b;t%=3**(m-1);M=3**m
    u=(3*r+1)%2**b
    if u:
        a=v(u,2)
        return ((3*t+1)*pow(2,-a,M)%M,)
    return tuple(i for i in range(M) if i%3)

def seam_witness(r,b,t,m,z):
    """Explicit integer from an unresolved binary gate and prescribed output."""
    if z not in seam(r,b,t,m):raise ValueError("output not admitted")
    q=(3*r+1)%2**b;M=3**m;T=3**(m-1)
    if q:
        a=v(q,2)
        r2=r%2**b;B=2**b
    else:
        period=2*3**(m-1)
        a=next(k for k in range(b,b+period) if (3*t+1)*pow(2,-k,M)%M==z)
        B=2**(a+1);r2=(2**a-1)*pow(3,-1,B)%B
    x=r2+B*((t-r2)*pow(B,-1,T)%T) if T>1 else r2
    if x==0:x+=B*T
    assert x%2==1 and x%2**b==r%2**b and x%T==t%T
    aa,y=actual_step(x);assert aa==a and y%M==z
    return dict(x=x,a=a,y=y,r=r,b=b,t=t,m=m,z=z)

def nesting(x):
    check(x)
    a,y=actual_step(x);a1,z=actual_step(2*x+1)
    assert a1==1 and z==2**a*y+1
    if a==2:assert actual_step(z)[1]==actual_step(y)[1]
    return dict(x=x,y=y,a=a,lift=2*x+1,lift_next=z,lift_a=a1,
                merge=actual_step(y)[1] if a==2 else None)

def inverse_budget(B):
    """Exact finite rooted inverse tree using only canonical odometer rails."""
    if B<0:raise ValueError("nonnegative total valuation budget")
    todo=[(1,0,())];out={}
    while todo:
        y,V,w=todo.pop()
        assert y not in out
        sig=Signal.word(w);assert sig.V==V and backward(1,w)[-1]==y
        out[y]=dict(x=y,V=V,w=w,P=sig.P,H3=sig.H,C=sig.C,B=sig.B,D=sig.D)
        if y%3==0:continue
        for a in range(a0(y),B-V+1,2):
            x=point(y,(a-a0(y))//2)
            if x==1:continue
            todo.append((x,V+a,(a,)+w))
    return out
