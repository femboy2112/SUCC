"""Source-relative phase extraction, rail quotients and exact block contact."""
from pathlib import Path
from fractions import Fraction as Q
import sys
IC=Path(__file__).resolve().parents[1]/"principia_integralis_causalis"
sys.path.insert(0,str(IC))
from path_integral import Signal, actual_history, v, conductor, paid_phases
sys.path.remove(str(IC))
from observational_succ.cucc import actual_step
from observational_succ.ascensio_observers import gamma, first_birth

def check(x):
    if type(x) is not int or x<1 or x%2!=1:raise ValueError("positive odd source")

def depth(x,n):
    check(x)
    return 0 if x==1 else max(0,n-v((x-1)//2,3))

def horizon(x,h):
    check(x)
    if type(h) is not int or h<1:raise ValueError("positive reserve level")
    return (((x+1)//2)*3**h-1).bit_length()

def first_extract(x,h):
    """Exact decision: reaches reserve h before first root, or roots first."""
    N=horizon(x,h)
    states=[x];w=[]
    for n in range(N+1):
        if depth(x,n)>=h:return True,tuple(w),tuple(states)
        if x==1:return False,tuple(w),tuple(states)
        if n==N:raise AssertionError("fixed-source horizon exceeded")
        a,x=actual_step(x);w.append(a);states.append(x)
    raise AssertionError("unreachable")

def minimum(h):
    if h<1:raise ValueError("positive reserve level")
    bound=2**(h+1)-1
    for x in range(3,bound+1,2):
        hit,w,states=first_extract(x,h)
        if hit:return x,len(w),depth(states[-1],len(w))
    raise AssertionError("all-one witness absent")

def rail_lift(x,j):
    check(x)
    if type(j) is not int or j<0:raise ValueError("nonnegative rail height")
    return 4**j*x+(4**j-1)//3

def rail_primitive(x):
    check(x);j=0
    while x>1 and x%8==5:x=(x-1)//4;j+=1
    return x,j

def phase_exponent(r,y):
    """Least positive e satisfying 2^e*y=-1 mod 3^(r+1)."""
    check(y)
    if type(r) is not int or r<0 or y%3==0:raise ValueError("nonnegative run, ternary unit target")
    e=0 if y%3==2 else 1;period=2;mod=3
    for _ in range(r):
        mod*=3
        candidates=[e+j*period for j in range(3) if (pow(2,e+j*period,mod)*y+1)%mod==0]
        assert len(candidates)==1
        e=candidates[0];period*=3
    return e or period

def block_preimage(r,y,t=0):
    if type(t) is not int or t<0:raise ValueError("nonnegative phase deck")
    e=phase_exponent(r,y)+2*3**r*t
    b,rem=divmod(2**e*y+1,3**(r+1))
    assert rem==0 and b>0 and b%2==1
    x=2**(r+1)*b-1
    return x,e

def block(x):
    check(x);r=v((x+1)//2,2)
    b=((x+1)//2)//2**r
    z=3**(r+1)*b-1;e=v(z,2);y=z//2**e
    assert e>=1 and y>0 and y%2==1 and y%3!=0
    return r,e,y,b

def rooted_receipt(x,limit=10000):
    check(x);source=x;w=[];states=[x]
    while x!=1 and len(w)<limit:
        a,x=actual_step(x);w.append(a);states.append(x)
    if x!=1:raise ValueError("no supplied finite root certificate")
    tau=len(w);R=max(depth(y,n) for n,y in enumerate(states))
    if tau:
        L=tau-1;d=w[-1]//2-1
        assert d>=1 and w[-1]==2*(d+1)
        assert states[-2]==(4**(d+1)-1)//3
        assert v((states[-2]-1)//2,3)==v(d,3)
        assert L-v(d,3)<=R<=L
        assert 2*d<=L+source.bit_length()-1
    else:L=0;d=0
    native,sigs=actual_history(source,tau)
    assert native==tuple(states)
    high=0;withdrawals=[];p=Q(1)
    for n,(s,y) in enumerate(zip(sigs,states)):
        D=depth(y,n)
        assert conductor(s)==3**D
        z=max(high,D);withdrawals.append(z-high);high=z
        if n:p*=Q(3*states[n-1]+1,states[n-1])
        assert p==Q(s.P*y,source)
    ledger=gamma(tuple(withdrawals),1,1)
    assert ledger[-1]==R
    assert gamma(gamma(tuple(withdrawals),Q(3,2),16),Q(-3,2),16)==tuple(withdrawals)
    return dict(source=source,tau=tau,rail_distance=L,peak_depth=R,terminal_rail_index=d,
                withdrawals=withdrawals)

def close_lift(x,w,L,h):
    """Rooted witness w, arbitrary 2-adic precision and large reserve."""
    check(x)
    if L<0 or h<1:raise ValueError("precision and positive depth")
    k=(x-1)//2
    s=Signal.word(tuple(w))
    if s.H*k+s.B!=0:raise ValueError("word must reach root")
    while s.V+1<L:s=s.append(2)
    # H*q+1 has valuation exactly h.
    q=(2**h-1)*pow(s.H,-1,2**(h+1))%2**(h+1)
    assert q>0
    lifted=2*(k+s.P*q)+1
    wfull=s.w+(1,)*h
    states,ss=actual_history(lifted,len(wfull))
    assert ss[-1].w==wfull and (lifted-x)%2**L==0
    assert all(y!=1 for y in states)
    assert depth(states[-1],len(wfull))==len(wfull)
    return lifted,wfull,states[-1]

def threshold_read(x,n,h):
    """Native Talisman witness of a high conductor: paid small depth, raw B retained."""
    if not 1<=h<=n:raise ValueError("threshold within chronological depth")
    states,ss=actual_history(x,n)
    m=n-h+1
    epoch,rows=paid_phases((ss[-1].w,),m)
    i,B,turn,order=rows[0]
    assert B==ss[-1].B and epoch==first_birth(3,m)
    assert (order!=1)==(depth(states[-1],n)>=h)
    return dict(source=x,n=n,h=h,read_depth=m,epoch=epoch,turn=turn,
                true_depth=depth(states[-1],n))
