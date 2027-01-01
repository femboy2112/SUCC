"""Root-rail disagreement macro navigation with exact signed paired carry."""
from pathlib import Path
from fractions import Fraction as Q
import sys
NC=Path(__file__).resolve().parents[1]/"principia_navigationis_causalis"
sys.path.insert(0,str(NC))
from navigation import (check, Signal, v, actual_step, backward, inverse,
                        log_floor, local_tape)
sys.path.remove(str(NC))
from observational_succ.ascensio_observers import gamma, first_birth, masked_family

def core(d):
    if d==0:return None,None,0
    b,m=v(d,2),v(d,3)
    return b,m,d//(2**b*3**m)

def pair_step(x,y):
    check(x);check(y)
    a,u=actual_step(x);c,z=actual_step(y)
    d=x-y;D=u-z;J=(2**c-2**a)*z
    assert 2**a*D==3*d+J
    b,m,q=core(d);B,M,R=core(D)
    if a==c:
        assert J==0 and (d==0)==(D==0)
        if d:assert (B,M,R)==(b-a,m+1,q) and b>a
    else:
        assert d and b==min(a,c)
        if (a-c)%2:assert M==0
        else:
            gap=v(a-c,3)+1
            assert v(J,3)==gap
            if m+1!=gap:assert M==min(m+1,gap)
            elif D:assert M>=gap
    return dict(x=x,y=y,a=a,c=c,u=u,z=z,d=d,D=D,J=J,b=b,m=m,q=q,B=B,M=M,R=R)

def paired_history(x,y,n):
    check(x);check(y)
    if n<0:raise ValueError("nonnegative horizon")
    first=x-y;P=1;S=Signal();W=Signal();rows=[];lane=[first];out=[first]
    for _ in range(n):
        row=pair_step(x,y);rows.append(row)
        a,c=row["a"],row["c"]
        lane.append(P*row["J"]);P*=2**a
        S=S.append(a);W=W.append(c)
        x,y=row["u"],row["z"];out.append(P*(x-y))
        assert P==S.P and S.P*x-W.P*y==S.H*first+S.C-W.C
    S.native();W.native()
    assert gamma(lane,1,3)==tuple(out)
    assert gamma(out,-1,3)==tuple(lane)
    assert gamma(gamma(lane,Q(3,2),3),Q(-3,2),3)==tuple(lane)
    return dict(rows=rows,lane=lane,output=out,
                signals=[dict(w=s.w,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D) for s in (S,W)])

def block(x,verify=True):
    check(x)
    if x==1:return None
    b=v(x-1,2);k=(b-1)//2;s=b-2*k;r=(x-1)//2**b;u=3**k*r
    middle=1+2**s*u
    if s==1:a,z=1,2+3*u
    else:
        t,z=actual_step(u);a=2+t
    w=(2,)*k+(a,);sig=Signal.word(w)
    assert sig.P*z==sig.H*x+sig.C
    if verify:
        assert backward(z,w) is not None and backward(z,w)[-1]==x
        sig.native()
    if s==1 and k<=1:assert z>x
    else:assert z<x
    # exact uniform real bounds on the root-centered defect (zero included)
    factor=(Q(2) if b==1 else Q(5,4) if b==3 else Q(7,8) if s==1 else Q(3,8))
    assert z-1<=factor*(x-1)
    return dict(x=x,z=z,b=b,k=k,s=s,r=r,u=u,middle=middle,a=a,w=w,
                P=sig.P,H=sig.H,C=sig.C,B=sig.B,D=sig.D,factor=str(factor))

def macro_inverse(z,k,s,t=None):
    """Exact inverse of one nonroot mismatch block; odd rail has no exponent choice."""
    check(z)
    if type(k) is not int or k<0 or s not in (1,2):raise ValueError("invalid rail")
    if s==1:
        if t is not None:raise ValueError("odd rail has no exponent parameter")
        r,rem=divmod(z-2,3**(k+1))
        if rem or r<1 or r%2!=1:raise ValueError("illegal odd-rail inverse")
    else:
        if type(t) is not int or t<1:raise ValueError("positive inner valuation")
        r,rem=divmod(2**t*z-1,3**(k+1))
        if rem or r<1 or r%2!=1:raise ValueError("illegal even-rail inverse")
    x=1+2**(2*k+s)*r
    rec=block(x)
    assert rec["z"]==z and rec["k"]==k and rec["s"]==s
    if s==2:assert rec["a"]==t+2
    return x

def binary_gate(res,bits):
    """Resolve exact b only when the target has a separating bit."""
    if bits<1 or res%2!=1:raise ValueError("odd address needed")
    d=(res-1)%2**bits
    if d==0:return None
    b=v(d,2);k=(b-1)//2
    return b,k,b-2*k

def macro_phase(z,k,N,m):
    """Even rail: target ternary residue only. t=A+L*j, least positive A."""
    check(z);check(N)
    if z%3==0 or k<0 or m<0:raise ValueError("unit current and nonnegative depths")
    M=3**(k+m+1);b=2*k+2
    rhs=(1+3**(k+1)*(N-1)*pow(2**b,-1,M))%M
    A=1 if z%3==2 else 2;L=2;d=3
    for _ in range(k+m):
        d*=3
        opts=[A+j*L for j in range(3) if (pow(2,A+j*L,d)*z-rhs)%d==0]
        assert len(opts)==1
        A=opts[0];L*=3
    return A,L

def macro_state(z,k,N,m,t):
    x=macro_inverse(z,k,2,t);q,rem=divmod(x-N,3**m)
    if rem:raise ValueError("target phase does not match")
    return dict(z=z,k=k,N=N,m=m,t=t,x=x,q=q)

def macro_lift(state,balanced=False):
    z,k,N,m,t,q=(state[i] for i in ("z","k","N","m","t","q"))
    L=2*3**(k+m);j=(-q)%3
    if balanced and j==2 and t>L:j=-1
    nxt=macro_state(z,k,N,m+1,t+j*L)
    J=Q(2**(2*k+2+t)*z*(Q(2)**(j*L)-1),3**(k+m+1))
    assert J.denominator==1 and 3*nxt["q"]==q+J
    return nxt,j,int(J)

def macro_brackets(z,k,N,m):
    A,L=macro_phase(z,k,N,m);b=2*k+2
    t0=log_floor(3**(k+1)*(N-1)+2**b,2**b*z)
    t=A+((t0-A)//L)*L
    if t<A:return None,macro_state(z,k,N,m,A)
    lo=macro_state(z,k,N,m,t)
    if lo["q"]==0:return lo,lo
    hi=macro_state(z,k,N,m,t+L)
    assert lo["q"]<0<hi["q"]
    return lo,hi

def gate_candidates(z,N,m,bits):
    """Local b gate then exact odd candidate or even brackets, no fabricated edge."""
    gate=binary_gate(N%2**bits,bits)
    if gate is None:return None # need more bits, or separately certified N=1
    b,k,s=gate
    if s==1:
        try:x=macro_inverse(z,k,1)
        except ValueError:return ()
        return (x,) if (x-N)%3**m==0 and (x-N)%2**bits==0 else ()
    if z%3==0:return ()
    # Higher binary bits can determine the inner t. From x=1+2^b r,
    # r is known modulo 2^(bits-b); 2^t z=1+3^(k+1)r.
    d=bits-b;rr=((N-1)//2**b)%2**d
    f=(1+3**(k+1)*rr)%2**d
    A,L=macro_phase(z,k,N,m)
    if f:
        t=v(f,2)
        if t<1 or (t-A)%L or (z-f//2**t)%2**(d-t):return ()
        return (macro_state(z,k,N,m,t)["x"],)
    A+=max(0,-((A-d)//L))*L
    t0=log_floor(3**(k+1)*(N-1)+2**b,2**b*z)
    t=A+((t0-A)//L)*L
    ts=(A,) if t<A else (t,) if macro_state(z,k,N,m,t)["q"]==0 else (t,t+L)
    return tuple(macro_state(z,k,N,m,t)["x"] for t in ts)

def mismatch_budget(x,n,verify=False):
    check(x)
    if n<0:raise ValueError("nonnegative budget")
    initial=x;rows=[];cost=0
    B=(x+1).bit_length()-1
    for j in range(n):
        if x==1:break
        rec=block(x,verify);rows.append(rec);x=rec["z"];cost+=len(rec["w"])
        assert Q(x+1)<=Q(3,2)**(j+1)*(initial+1)
    horizon=sum((B+j+1)//2 for j in range(n))
    assert cost<=horizon
    return dict(source=initial,root=x==1,n=len(rows),cost=cost,horizon=horizon,endpoint=x,rows=rows)

def minimum(k):
    if k<1:raise ValueError("positive mismatch count")
    # all-one word of length k supplies this finite upper bound
    cap=2**(k+1)-1
    for x in range(3,cap+1,2):
        if mismatch_budget(x,k)["n"]==k:return x
    raise AssertionError("explicit all-one witness missing")

def paid_ternary(lanes,depth=2):
    epoch=first_birth(3,depth);mod=3**depth
    fam=masked_family(epoch,((3,depth),),dict(enumerate(lanes)))
    out=[]
    for (i,q),(turn,) in fam.rows:
        assert turn==Q(q%mod,mod)
        out.append((i,q,str(turn)))
    return epoch,out

def mismatch_aperture(X,n):
    """A uniform bit budget for n macro blocks in source cap X."""
    if X<1 or n<0:raise ValueError("positive cap and nonnegative budget")
    B=(X+1).bit_length()-1
    h=sum((B+j+1)//2 for j in range(n))
    return 2*h+X.bit_length()-1,h

def macro_zipper(res2,res3,m,X,n):
    """Compile local target tape, reverse only mismatch endpoints from 1."""
    if m<0:raise ValueError("nonnegative ternary depth")
    V,h=mismatch_aperture(X,n)
    w,_,_,marks=local_tape(res2,V+1)
    blocks=[];k=0;candidates=[]
    def attempt():
        z=1;states=[1];records=[]
        try:
            for k,a in reversed(blocks):
                x=macro_inverse(z,k,1 if a==1 else 2,None if a==1 else a-2)
                rec=block(x);assert rec["z"]==z and rec["a"]==a
                z=x;states.append(z);records.append(rec)
        except ValueError:return None
        candidates.append((len(blocks),z))
        if z<=X and z%2**(V+1)==res2%2**(V+1) and z%3**m==res3%3**m:
            return dict(source=z,blocks=tuple(blocks),inverse_states=states,
                        macro_records=records,local_marks=marks[:sum(k+1 for k,_ in blocks)],candidates=candidates,
                        V=V,horizon=h)
        return None
    cert=attempt()
    if cert:return cert
    for a in w:
        if len(blocks)==n:break
        if a==2:k+=1;continue
        blocks.append((k,a));k=0
        assert len(blocks)<=n
        cert=attempt()
        if cert:return cert
    return None

def macro_gamma(z,k,N,depth):
    A,_=macro_phase(z,k,N,0);states=[macro_state(z,k,N,0,A)];js=[]
    for _ in range(depth):
        nxt,_,J=macro_lift(states[-1]);states.append(nxt);js.append(J)
    lane=(Q(states[0]["q"]),)+tuple(Q(J,3) for J in js)
    qs=tuple(row["q"] for row in states)
    assert gamma(lane,1,Q(1,3))==qs and gamma(qs,-1,Q(1,3))==lane
    return dict(states=states,charges=js)
