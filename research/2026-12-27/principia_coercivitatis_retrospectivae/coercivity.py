"""Exact chronological first-merger windows, Gamma survival and cyclotomic controls."""
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("coercivity_retrospective",
    HERE.parent/"principia_ratificationis_retrospectivae/retrospective.py")
R=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=R
spec.loader.exec_module(R)
PP,GC,DB=R.PP,R.GC,R.DB

def totient(n):
    if type(n) is not int or n<1:raise ValueError("positive integer")
    out=n;p=2
    while p*p<=n:
        if n%p==0:
            out-=out//p
            while n%p==0:n//=p
        p+=1
    if n>1:out-=out//n
    return out

def mobius(n):
    if type(n) is not int or n<1:raise ValueError("positive integer")
    sign=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;sign=-sign
            if n%p==0:return 0
        p+=1
    return -sign if n>1 else sign

def ramanujan(q,n):
    if type(q) is not int or q<1 or type(n) is not int:raise ValueError("integer clock")
    d=q//gcd(q,n)
    return mobius(d)*totient(q)//totient(d)

def ramanujan_jet(values,i,k):
    if i<0 or k<0 or i+k>=len(values):raise ValueError("jet outside window")
    return sum(ramanujan(2,k-j)*comb(k,j)*values[i+j] for j in range(k+1))

def envelope(m,j):
    """Upper bound on odd VALUE from a strictly smaller source index."""
    if m<1 or j<0:raise ValueError("source and depth")
    return ((2*m)*3**j)//2**j-1

def inverse_sources(y,B,b):
    """All legal length-b ancestors index <= B, no arbitrary valuation cap.
    y is an odd INDEX. Intermediate bounds are derived from the source bound."""
    if min(y,B,b)<0:raise ValueError("nonnegative domain")
    # max odd x_j <= floor((2B+2)*3^j/2^j)-1
    def back(x,j,suffix):
        if x>((2*B+2)*3**j)//2**j-1:return
        if j==0:
            m=(x-1)//2
            if 0<=m<=B:yield m,suffix
            return
        if x%3==0:return
        cap=3*(((2*B+2)*3**(j-1))//2**(j-1)-1)+1
        p=2;a=1
        while p*x<=cap:
            z,r=divmod(p*x-1,3)
            if r==0 and z>0 and z%2==1:yield from back(z,j-1,(a,)+suffix)
            a+=1;p*=2
    return tuple(sorted(back(2*y+1,b,())))

def complete_wait_window(B,cap):
    """Exact first n>=1 for a co-terminal smaller source with 0<=b<=n.
    All smaller sources lie in [0,B]; intermediates are never projected.
    Preserve the actual labels and native signed Talisman relation for each hit.
    """
    if type(B) is not int or type(cap) is not int or min(B,cap)<0:raise ValueError("finite window")
    states=list(range(B+1));labels=[() for _ in states]
    bank={m:(m,0,()) for m in states}
    hits={}
    src=list(DB.CC.talisman_rows(DB.TC.SK.CT.birth_bound(4)))[-1]
    for n in range(1,cap+1):
        for m in range(B+1):
            row=PP.turn(states[m]);states[m]=row["end"];labels[m]+=(row["a"],)
            y=states[m];old=bank.get(y)
            if old is None or m<old[0]:bank[y]=(m,n,labels[m])
        for m in range(1,B+1):
            if m in hits:continue
            z,b,alt=bank[states[m]]
            if z<m:
                cert=R.co_terminal(m,labels[m],z,alt,src,81)
                assert cert["end"]==states[m] and cert["a"]==n and cert["b"]==b
                hits[m]=cert
        if len(hits)==B:break
    powers={0:0};representatives={0:None}
    for m in range(1,B+1):
        if m not in hits:representatives[m]=(m,0);continue
        row=hits[m];z,a,b=row["z"],row["a"],row["b"]
        if z in powers:
            powers[m]=a+max(0,powers[z]-b);representatives[m]=None
        else:
            v,l=representatives[z];representatives[m]=(v,l+b-a)
    return dict(B=B,cap=cap,hits=hits,powers=powers,representatives=representatives)

def gamma_survival(wait,N,s):
    """First-witness survival tape at ticks 0..N; None means only censored through N.
    Positive integer shape gives exact comparison polynomial."""
    if type(N) is not int or N<0 or type(s) is not int or s<1:raise ValueError("finite positive shape")
    if wait is not None and (type(wait) is not int or wait<1):raise ValueError("positive wait")
    tape=[int(wait is None or j<wait) for j in range(N+1)]
    actual=GC.apply(s,F(1),tape)
    expected=[comb(j+s,s)-(comb(j-wait+s,s) if wait is not None and j>=wait else 0) for j in range(N+1)]
    assert actual==expected
    return dict(tape=tape,filtered=actual,normalized=F(actual[-1],comb(N+s,s)))

def signed_max_gap(m,labels):
    """Exact scaled x+1 deficit from maximal all-a=1 rail."""
    w=PP.word(tuple(labels));q,r=divmod(m,w.P)
    if r!=w.U:raise ValueError("illegal source")
    y=w.replay(q);n=w.n
    return 3**n*(2*m+2)-2**n*(2*y+2)

def return_prefix(orbit,root=0):
    """Observed returns to first state, never classifies an uncompleted escape."""
    if not orbit:raise ValueError("nonempty tape")
    return tuple(int(orbit[0]!=root and z==orbit[0]) for z in orbit[1:])

def cycle_return_coefficients(period,N):
    """Formula conditional on a verified nonroot cycle."""
    if period<1 or N<0:raise ValueError("period and window")
    return tuple(int(n%period==0) for n in range(1,N+1))

def optimal_window(B,cap):
    """Minimal certified annihilation power in the bounded triangular grammar.
    For each endpoint y and alternate depth b, keep cheapest prior certified
    source's residual max(0,power-b). Never drop an intermediate state.
    """
    if type(B) is not int or type(cap) is not int or min(B,cap)<0:raise ValueError("finite window")
    src=list(DB.CC.talisman_rows(DB.TC.SK.CT.birth_bound(4)))[-1]
    powers={0:0};proofs={}
    bank={0:{0:(0,0,())}}
    for m in range(1,B+1):
        tape=[(m,())];x=m;labels=()
        for n in range(1,cap+1):
            row=PP.turn(x);x=row["end"];labels+=(row["a"],)
            tape.append((x,labels))
        best=None
        for a,(y,w) in enumerate(tape[1:],1):
            for b,(residual,z,v) in bank.get(y,{}).items():
                if b>a:continue
                item=(a+residual,a,z,b,w,v)
                if best is None or item<best:best=item
        if best is None:continue
        p,a,z,b,w,v=best
        cert=R.co_terminal(m,w,z,v,src,81)
        assert cert["a"]==a and cert["b"]==b
        proofs[m]=cert;powers[m]=p
        for b,(y,v) in enumerate(tape):
            row=(max(0,p-b),m,v);slots=bank.setdefault(y,{})
            if b not in slots or row<slots[b]:slots[b]=row
    return dict(B=B,cap=cap,powers=powers,proofs=proofs)

def maximal_rail(m):
    """x=b*2^a-1, b odd; exact a-1 maximal turns, then fully marked discharge."""
    if type(m) is not int or m<0:raise ValueError("nonnegative index")
    x=2*m+1
    a=((x+1)&-(x+1)).bit_length()-1
    b=(x+1)//2**a
    end=2*b*3**(a-1)-1
    d=b*3**a-1;r=(d&-d).bit_length()-1
    w=PP.word((1,)*(a-1));q=(m-w.U)//w.P
    assert w.replay(q)==(end-1)//2
    turn=PP.turn((end-1)//2)
    assert turn["a"]==r+1 and 2*turn["end"]+1==d//2**r
    return dict(b=b,a=a,rail_turns=a-1,rail_end=end,next_valuation=r+1,
                discharge=d//2**r,wait_lower=a if m else 0)

def discharge_witness(m):
    """Complete one-step inverse comparison at end of maximal rail.
    Repeated x -> (x-1)/4 is a co-terminal cut, not a directed step.
    """
    rail=maximal_rail(m);A=rail["next_valuation"];y=rail["rail_end"]
    r=(A-1)//2;amin=A-2*r;d=rail["discharge"]
    xsmall=(2**amin*d-1)//3
    assert 3*xsmall+1==(3*y+1)//4**r and xsmall%2==1
    z=(xsmall-1)//2;out=dict(rail=rail,quaternary_cuts=r,smallest_source=z,
                             alternate=(amin,),strict=z<m)
    if z<m:
        src=list(DB.CC.talisman_rows(DB.TC.SK.CT.birth_bound(4)))[-1]
        out["certificate"]=R.co_terminal(m,(1,)*(rail["a"]-1)+(A,),z,(amin,),src,81)
    return out
