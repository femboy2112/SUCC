"""Marked binary grading, native Gamma sectors and ternary rail atlas."""
from pathlib import Path
from fractions import Fraction as Q
from dataclasses import dataclass
import sys
OT=Path(__file__).resolve().parents[1]/"principia_odometri_ternarii"
sys.path.insert(0,str(OT))
from odometer import (check,actual_step,Signal,clock,letter,gamma,point,address,
                      a0,index,v,paid_ternary,backward)
sys.path.remove(str(OT))

def chi(y):
    return (0,1,-1)[y%3]

def sign(a):
    return (-1)**(a%2)

def phases(w):
    p=[1]
    for a in w:
        letter(a)
        p.append(p[-1]*sign(a))
    return tuple(p)

def signal(w):
    s=Signal.word(w);s.native()
    return dict(w=s.w,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D,V=s.V,grade=s.V%2)

def inverse(a,y):
    check(y);letter(a)
    x,r=divmod(2**a*y-1,3)
    if r:raise ValueError("illegal inverse")
    assert actual_step(x)==(a,y)
    return x

def through(s,j):
    check(s)
    if type(j) is not int or j<0:raise ValueError("nonnegative index")
    return ((3*s+1)*4**j-1)//3

def chart(s,t,x):
    check(s);check(t)
    return (Q(3*t+1,3*s+1)*(3*x+1)-1)/3

def chart_receipt(s,t,j):
    x,z=through(s,j),through(t,j)
    a,y=actual_step(x);b,u=actual_step(z)
    assert chart(s,t,x)==z
    assert chart(s,t,4*x+1)==4*z+1
    assert (a,y)==(actual_step(s)[0]+2*j,actual_step(s)[1])
    assert (b,u)==(actual_step(t)[0]+2*j,actual_step(t)[1])
    assert chi(y)*chi(u)==sign(b-a)
    return dict(s=s,t=t,j=j,x=x,z=z,a=a,b=b,y=y,u=u,phase=sign(b-a),
                ratio=str(Q(3*t+1,3*s+1)),source=signal((a,)),target=signal((b,)))

def trivial_child(k,j):
    y=point(1,k)
    if k%3==2:return None
    r=point(1,j)
    x=y*r+(y-1)//3 if k%3==0 else Q(y*r,2)+Q(y-2,6)
    assert x==point(y,j)
    return int(x)

def gamma_sectors(values,w,order,rho):
    """Graded native Gamma on a fixed marked path, indexed by actual occurrence."""
    values=tuple(map(Q,values));p=phases(w)
    if len(p)!=len(values):raise ValueError("one lane value per occurrence")
    plain=gamma(values,order,rho)
    twisted=tuple(a*b for a,b in zip(p,gamma(tuple(a*b for a,b in zip(p,values)),order,rho)))
    even=tuple((a+b)/2 for a,b in zip(plain,twisted))
    odd=tuple((a-b)/2 for a,b in zip(plain,twisted))
    return even,odd

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def gamma_receipt(x,n):
    """Uncut legal history; cut at first root explicitly."""
    check(x)
    states=[x];w=[];s=Signal()
    lanes=[[0],[0],[0],[x-1]]
    prefixes=[signal(())]
    for _ in range(n):
        if states[-1]==1:break
        a,y=actual_step(states[-1]);assert sign(a)==chi(y)
        P=s.P
        lanes[0].append(P)
        lanes[1].append(P*(2-2**(a-1)))
        lanes[2].append(P*(2**(a-1)-1))
        lanes[3].append(P*(4-2**a))
        w.append(a);states.append(y);s=s.append(a);prefixes.append(signal(w))
        assert s.H*x+s.C==s.P*y
    expected=[tuple(r[k] for r in prefixes) for k in ("C","B","D")]
    expected.append(tuple(r["P"]*(y-1) for r,y in zip(prefixes,states)))
    def strings(xs):return tuple(map(str,xs))
    pairs=[]
    for lane,e in zip(lanes,expected):
        E,O=gamma_sectors(lane,w,1,3);assert add(E,O)==e
        # Exact native inverse on recombined lane, retain both sectors.
        assert gamma(add(E,O),-1,3)==tuple(lane)
        pairs.append(dict(raw=lane,even=strings(E),odd=strings(O),full=e))
    for g in ("even","odd"):
        assert add(tuple(map(Q,pairs[1][g])),tuple(map(Q,pairs[2][g])))==tuple(map(Q,pairs[0][g]))
    return dict(x=x,states=states,w=w,phases=phases(w),prefixes=prefixes,
                cut=states[-1]==1,lanes=pairs)

def terminal_cylinder(w):
    s=Signal.word(w)
    return (s.C*pow(s.P,-1,s.H))%s.H,s.H

def decode_terminal(w,y):
    """Exact marked finite-word domain; inverse checks not replaced by grade."""
    check(y);r,H=terminal_cylinder(w)
    if y%H!=r:raise ValueError("terminal cylinder mismatch")
    states=[y]
    for a in reversed(w):states.append(inverse(a,states[-1]))
    states=tuple(reversed(states))
    s=Signal.word(w)
    assert s.P*y==s.H*states[0]+s.C
    return states

def canonical_decode(y,n):
    """Recover a minimal alphabet word from residue, or reject at a leaf.
    Uses modular lifting only; not a root-coverage algorithm.
    """
    if n<0:raise ValueError("nonnegative length")
    z=y%3**n;rev=[]
    for k in range(n,0,-1):
        c=chi(z)
        if not c:raise ValueError("minimal alphabet leaf")
        a=2 if c==1 else 1
        z=((2**a*z-1)//3)%3**(k-1)
        rev.append(a)
    return tuple(reversed(rev))

def prescribe_grades(y,grades):
    """Any finite grade word with compatible last grade, ending at given unit.
    Use ternary odometer to choose preceding character. Root loop excluded.
    Grades listed in forward order.
    """
    check(y);g=tuple(grades)
    if any(a not in (0,1) for a in g):raise ValueError("bits only")
    if not g:return dict(states=(y,),w=(),grades=(),signal=signal(()))
    if chi(y)!=sign(g[-1]):raise ValueError("incompatible terminal")
    rev=[y];w=[]
    for i in range(len(g)-1,-1,-1):
        z=rev[-1];a=a0(z);assert a%2==g[i]
        if i:
            target=1 if g[i-1]==0 else 2
            j=index(z,target,1)
        else:j=0
        x=point(z,j)
        if x==1:
            j+=3
            x=point(z,j)
        assert x>1 and (not i or chi(x)==sign(g[i-1]))
        rev.append(x);w.append(a+2*j)
    w=tuple(reversed(w));states=tuple(reversed(rev))
    assert tuple(a%2 for a in w)==g and decode_terminal(w,y)==states
    return dict(states=states,w=w,grades=g,signal=signal(w))

def valence_weights(y):
    """Normalized 2^-a inverse-edge weights, not a fixed-source forward law."""
    a=a0(y)
    mass=Q(1,2**a)*Q(4,3)
    result={0:Q(),1:Q(),-1:Q()}
    for j in range(3):
        c=chi(point(y,j))
        result[c]+=Q(1,2**(a+2*j))/(1-Q(1,64))/mass
    assert sum(result.values())==1 and sorted(result.values())==[Q(1,21),Q(4,21),Q(16,21)]
    return result
