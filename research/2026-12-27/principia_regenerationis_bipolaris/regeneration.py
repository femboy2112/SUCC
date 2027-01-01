"""Exact growth-rail rigidity, signed compensation and self-indexed suffixes."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import sys
NB=Path(__file__).resolve().parents[1]/"principia_navigationis_bipolaris"
sys.path.insert(0,str(NB))
from bipolar import check,Signal,v,actual_step,block,backward,paid_ternary,gamma
sys.path.remove(str(NB))

def fast_step(x):
    if x<1 or x%2!=1:raise ValueError("positive odd source")
    t=3*x+1;a=(t&-t).bit_length()-1
    return a,t>>a

def expansion(word):
    w=[]
    for c in word:
        if c=="A":w.append(1)
        elif c=="B":w.extend((2,1))
        else:raise ValueError("growth alphabet A/B")
    return tuple(w)

def coeff(word):
    P=H=1;C=0
    for c in word:
        if c=="A":p,h,d=2,3,1
        elif c=="B":p,h,d=8,9,7
        else:raise ValueError("growth alphabet A/B")
        C=h*C+d*P;P*=p;H*=h
    return P,H,C

def motif(x,word):
    check(x)
    if not word:raise ValueError("nonempty motif")
    P,H,C=coeff(word)
    d=(H-P)*x+C;V=P.bit_length()-1
    assert d>0 and d%2==0 and H>P
    t=(v(d,2)-1)//V
    return dict(x=x,word=word,P=P,H=H,C=C,displacement=d,depth=v(d,2),repeat=t)

def repeat_replay(x,word,t):
    w=expansion(word)*t
    for a in w:
        a0,x0=fast_step(x)
        if a0!=a:return None
        x=x0
    return x

def cylinder(word,ternary_source=False):
    """Unique odd-source progression; optional x == 2 mod 3, full carry."""
    s=Signal.word(expansion(word));P,H,C=coeff(word)
    assert (s.P,s.H,s.C)==(P,H,C)
    U,W=s.canonical();r=2*U+1;period=2*P
    if ternary_source:
        r+=period*((2-r)*pow(period,-1,3)%3);period*=3
    z=(H*r+C)//P
    assert P*z==H*r+C
    if ternary_source:assert z%3==2
    return dict(word=word,w=s.w,P=P,H=H,C=C,B=s.B,D=s.D,
                source=r,source_period=period,endpoint=z,endpoint_period=H*period//P)

def previous_growth(z):
    """On the 2 mod 3 internal rail: unique inverse, or no event."""
    check(z)
    if z%9==8:r=(2*z-1)//3;letter="A"
    elif z%27==20:r=(8*z-7)//9;letter="B"
    else:return None
    assert r>0 and r%2==1 and r%3==2
    return letter,r

def grow(x):
    check(x)
    if x==1:return None
    b=v(x-1,2)
    if b==1:return "A",(3*x+1)//2
    if b==3:return "B",(9*x+7)//8
    return None

def prefix(x,n):
    check(x);P=H=1;C=0;y=x;letters=[];rows=[];lane1=[x+1];lane7=[x+7];out1=[x+1];out7=[x+7];P0=1
    for _ in range(n):
        move=grow(y)
        if move is None:break
        c,z=move;w=expansion(c)
        # exact native chronological lanes, including the internal B step
        t=y
        for a in w:
            a0,u=actual_step(t);assert a==a0
            lane1.append(P0*(1+(2**a-3)));lane7.append(P0*(1+7*(2**a-3)))
            P0*=2**a;out1.append(P0*(u+1));out7.append(P0*(u+7));t=u
        assert t==z
        p,h,d=coeff(c)
        P*=p;H*=h;C=h*C+d*(P//p)
        assert P0==P and P*z==H*x+C
        lo=Q(P*(z+1),H);hi=Q(P*(z+7),H)
        if rows:
            assert Q(rows[-1]["lo"])<=lo<hi<=Q(rows[-1]["hi"])
        else:assert x+1<=lo<hi<=x+7
        assert hi-lo==Q(6*P,H)
        letters.append(c);q=((x-1)//2)//P
        rows.append(dict(x=y,z=z,c=c,P=P,H=H,C=C,lo=str(lo),hi=str(hi),source_q=q))
        y=z
    s=Signal.word(expansion(letters));s.native()
    assert (P,H,C)==(s.P,s.H,s.C)
    assert gamma(lane1,1,3)==tuple(out1) and gamma(lane7,1,3)==tuple(out7)
    assert gamma(out1,-1,3)==tuple(lane1) and gamma(out7,-1,3)==tuple(lane7)
    assert gamma(gamma(lane1,Q(3,2),3),Q(-3,2),3)==tuple(lane1)
    return dict(source=x,word="".join(letters),rows=rows,endpoint=y,
                signal=dict(w=s.w,P=P,H=H,C=C,B=s.B,D=s.D),
                gamma_inputs=[lane1,lane7],gamma_outputs=[out1,out7])

def count_capped(n,X,ternary_source=False):
    if n<0 or X<1:raise ValueError("finite positive cap")
    count=0;least=None;source_mass=Q();endpoint_mass=Q()
    for letters in product("AB",repeat=n):
        row=cylinder("".join(letters),ternary_source)
        r,p=row["source"],row["source_period"]
        count+=max(0,1+(X-r)//p)
        least=r if least is None else min(least,r)
        source_mass+=Q(1,row["P"]);endpoint_mass+=Q(1,row["H"])
    assert source_mass==Q(5,8)**n and endpoint_mass==Q(4,9)**n
    return dict(n=n,X=X,count=count,minimum=least,binary_mass=str(source_mass),ternary_mass=str(endpoint_mass))

def capped_counts(x,limit,memo):
    """Return exact rooted counts if discovered within new-step budget; else None."""
    check(x)
    if limit<0:raise ValueError("nonnegative budget")
    w=[];source=x
    while x not in memo and len(w)<limit:
        a,y=fast_step(x);w.append((x,a));x=y
    if x not in memo:return None
    h,m=memo[x]
    for x,a in reversed(w):
        h+=1;m+=a!=2;memo[x]=(h,m)
    return memo[source]

def suffix_filter(y,memo):
    check(y)
    if y==1:return None # two successors must occur before/at first root
    counts=capped_counts(y,y-1,memo)
    if counts is None or counts[0]!=y-1:return None
    a,z=fast_step(y);h,m=counts
    delta=z-m
    # a1=2 if delta=0; else any legal a1 != 2.
    admissible=y%3!=0 and delta in (0,1) and (delta==1 or y%3==1)
    return dict(y=y,z=z,a2=a,h=h,m=m,delta1=delta,admissible=admissible)

def scan_suffix(Y):
    memo={1:(0,0)};hits=[];undecided_but_rejected=0;exact=0
    for y in range(3,Y+1,2):
        r=capped_counts(y,y-1,memo)
        if r is None:undecided_but_rejected+=1;continue
        exact+=1
        if r[0]==y-1:hits.append(suffix_filter(y,memo))
    return dict(Y=Y,examined=max(0,(Y-1)//2),exact=exact,
                rejected_by_time=undecided_but_rejected,hits=hits)

def coincidence_sources(y,delta,count):
    if y<=1 or y%3==0 or delta not in (0,1):raise ValueError("inadmissible suffix")
    if delta==0:
        if y%3!=1:raise ValueError("a=2 illegal")
        return [(4*y-1)//3]
    a=1 if y%3==2 else 4
    return [(2**(a+2*j)*y-1)//3 for j in range(count)]

def source_check(x):
    check(x)
    if x==1:return False
    _,y=fast_step(x)
    if y==1:return False
    _,z=fast_step(y)
    r=capped_counts(x,y,{1:(0,0)})
    return r==(y,z)

def reverse_depth(z):
    """Finite actual internal growth ancestry; cannot assert an infinite ghost is integer."""
    check(z);initial=z;rows=[]
    while z%3==2:
        q=previous_growth(z)
        if q is None:break
        c,x=q
        assert 1<x<z
        rows.append((c,x,z));z=x
    assert Q(9,8)**len(rows)*z<=initial
    return dict(endpoint=initial,depth=len(rows),origin=z,rows=rows)
