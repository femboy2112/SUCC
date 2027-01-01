"""Exact target-directed signed defects and bounded local zipper certificates."""
from pathlib import Path
from fractions import Fraction as Q
import sys
EC=Path(__file__).resolve().parents[1]/"principia_exhaustionis_causalis"
sys.path.insert(0,str(EC))
from exhaustion import check, Signal, actual_history, v
sys.path.remove(str(EC))
from observational_succ.cucc import actual_step
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.ascensio_observers import gamma, first_birth, masked_family

def inverse(y,a):
    check(y)
    if type(a) is not int or a<1:raise ValueError("positive exponent required")
    x,r=divmod(2**a*y-1,3)
    if r:raise ValueError("illegal inverse")
    assert x>=1 and x%2 and actual_step(x)==(a,y)
    return x

def phase_class(y,N,m):
    check(y);check(N)
    if y%3==0 or m<0:raise ValueError("ternary-unit current, nonnegative precision")
    # Least positive exponent class mod 2*3^m.
    A=1 if y%3==2 else 2;L=2;M=3
    for i in range(m):
        M*=3
        options=[A+j*L for j in range(3) if (pow(2,A+j*L,M)*y-3*N-1)%M==0]
        assert len(options)==1
        A=options[0];L*=3
    assert 1<=A<=L
    return A,L

def signed_state(y,N,m,a):
    x=inverse(y,a);q,r=divmod(x-N,3**m)
    if r:raise ValueError("not target-compatible to declared depth")
    return dict(y=y,N=N,m=m,a=a,u=x,q=q)

def newton_step(s,balanced=False):
    y,N,m,a,q=(s[k] for k in ("y","N","m","a","q"))
    L=2*3**m;digit=(-q)%3
    j=digit
    if balanced and digit==2 and a>L:j=-1
    z=signed_state(y,N,m+1,a+j*L)
    J=Q(2**a*y*(Q(2)**(j*L)-1),3**(m+1))
    assert J.denominator==1 and 3*z["q"]==q+J
    return z,j,int(J)

def pow_le(a,d,n):
    return d*2**a<=n if a>=0 else d<=n*2**(-a)

def log_floor(n,d):
    b=n.bit_length()-d.bit_length()
    while not pow_le(b,d,n):b-=1
    while pow_le(b+1,d,n):b+=1
    return b

def binary_class(y,N,b):
    """(lower exponent, fixed exponent or None): uses only N mod 2^b."""
    if b<0:raise ValueError("nonnegative binary precision")
    if b==0:return 1,None
    q=(3*N+1)%2**b
    if q==0:return max(1,b),None
    a=v(q,2)
    if y%2**(b-a)!=(q//2**a)%2**(b-a):return None
    return a,a

def brackets(y,N,m,b=0):
    A,L=phase_class(y,N,m)
    binary=binary_class(y,N,b)
    if binary is None:return None,None
    amin,fixed=binary
    if fixed is not None:
        if (fixed-A)%L:return None,None
        s=signed_state(y,N,m,fixed)
        return (s if s["q"]<=0 else None,s if s["q"]>=0 else None)
    A+=max(0,-((A-amin)//L))*L
    t=log_floor(3*N+1,y)
    a=A+((t-A)//L)*L
    if a<A:return None,signed_state(y,N,m,A)
    lo=signed_state(y,N,m,a)
    if lo["q"]==0:return lo,lo
    hi=signed_state(y,N,m,a+L)
    assert lo["q"]<0<hi["q"]
    return lo,hi

def nearest(y,N,m,b=0):
    lo,hi=brackets(y,N,m,b)
    if lo is None:return hi
    if hi is None:return lo
    return lo if -lo["q"]<=hi["q"] else hi

def ledger(states):
    """Retargeting allowed only as declared; actual movement separately replayed."""
    assert states
    qs=tuple(s["q"] for s in states);js=[]
    for s,t in zip(states,states[1:]):
        assert t["m"]==s["m"]+1
        E=2**s["a"]*s["y"]-3*s["N"]-1
        F=2**t["a"]*t["y"]-3*t["N"]-1
        J,r=divmod(F-E,3**(s["m"]+1))
        assert r==0 and 3*t["q"]==s["q"]+J
        js.append(J)
    lane=(Q(qs[0]),)+tuple(Q(j,3) for j in js)
    assert gamma(lane,1,Q(1,3))==qs
    assert gamma(qs,-1,Q(1,3))==lane
    assert gamma(gamma(lane,Q(3,2),16),Q(-3,2),16)==lane
    return tuple(js)

def local_tape(residue,bits):
    """Known prefix from finite binary digits, never guessing a missing valuation."""
    if bits<1 or residue%2!=1:raise ValueError("odd binary address")
    r=residue%2**bits;w=[];marks=[]
    while bits:
        t=3*r+1;a=v(t,2)
        if a>=bits:break
        marks.append((r,bits,a));bits-=a;r=(t//2**a)%2**bits;w.append(a)
    return tuple(w),r,bits,tuple(marks)

def backward(y,w):
    """Actual inverse path; validate its forward marked witness."""
    states=[y]
    for a in reversed(w):
        try:y=inverse(y,a)
        except ValueError:return None
        states.append(y)
    marks=MarkedPath(diagonal(y,"navigation",0),tuple(w)).replay()
    assert tuple(int(k.arch) for k in marks)==tuple(reversed(states))
    A=Affine23.word(tuple(-a for a in reversed(w)))
    assert A.affine.slope*states[0]+A.affine.offset==y
    return tuple(states)

def zipper(res2,res3,B,m,X):
    """Target in [1,X], known odd address. Complete V<=B, root inverse certificate."""
    if B<0 or m<0 or X<1 or 2**(B+1)*3**m<=X-1:raise ValueError("need separating CRT aperture")
    w,r,b,marks=local_tape(res2,B+1);candidates=[]
    for n in range(len(w)+1):
        u=backward(1,w[:n])
        if u is None:continue
        s=Signal.word(w[:n]);x=u[-1]
        candidates.append((n,x,s.P,s.H,s.C,s.B,s.D))
        if x<=X and x%2**(B+1)==res2%2**(B+1) and x%3**m==res3%3**m:
            return dict(word=w[:n],inverse_states=u,local_marks=marks,candidates=candidates)
    return None

def matched_lift(N,w,t):
    """Matched reverse word from target Z+2H t: precision transfer with all carry."""
    states,sigs=actual_history(N,len(w))
    s=sigs[-1]
    if s.w!=tuple(w):raise ValueError("target word not lawful")
    z=states[-1];y=z+2*s.H*t
    if y<=0:raise ValueError("positive target endpoint")
    inv=backward(y,w)
    assert inv is not None and inv[-1]==N+2*s.P*t
    return inv,s

def paid_digits(states):
    epoch=first_birth(3,1)
    f=masked_family(epoch,((3,1),),{i:s["q"] for i,s in enumerate(states)})
    rows=[]
    for (i,q),(turn,) in f.rows:
        assert turn==Q(q%3,3)
        digit=(-int(3*turn))%3
        assert digit==(-q)%3
        rows.append((i,q,str(turn),digit))
    return epoch,rows
