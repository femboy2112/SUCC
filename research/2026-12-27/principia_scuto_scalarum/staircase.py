"""Bipolar staircases, exact switching carry and preloaded finite shields."""
from fractions import Fraction as Q
from pathlib import Path
import sys
FA=Path(__file__).resolve().parents[1]/"principia_fibrationis_adelicae"
sys.path.insert(0,str(FA))
from fibration import (Signal,actual_step,check,v,deck,crt,shielded_source,
                       rejection,zero_gate,paid_ternary,gamma_receipt,
                       decode_terminal)
sys.path.remove(str(FA))

def stair_length(x,a):
    check(x)
    if a==1:return max(0,v(x+1,2)-1)
    if a==2:
        if x==1:return 0 # cut, infinite uncut oscillator
        return (v(x-1,2)-1)//2
    raise ValueError("staircase mode 1 or 2")

def run(x,a):
    n=stair_length(x,a)
    if a==1:
        p=x+1;states=tuple((3**i*p)//2**i-1 for i in range(n+1))
    else:
        p=x-1;states=tuple((3**i*p)//4**i+1 for i in range(n+1))
    for z,y in zip(states,states[1:]):assert actual_step(z)==(a,y)
    if states[-1]>1:assert actual_step(states[-1])[0]!=a
    s=Signal.word((a,)*n);s.native()
    assert s.P*states[-1]==s.H*x+s.C
    if a==1:assert s.D==0 and s.B==s.H-s.P
    else:assert s.B==0 and s.D==s.P-s.H
    p=1 if a==1 else -1
    # source x=1 cut, no p-adic valuation at zero
    charges=[dict(x=z,b=v(z+p,2),t=v(z+p,3)) for z in states if z+p]
    for e,f in zip(charges,charges[1:]):
        assert f["b"]==e["b"]-a and f["t"]==e["t"]+1
    return dict(x=x,a=a,n=n,states=states,charges=charges,word=s.w,
                P=s.P,H=s.H,C=s.C,B=s.B,D=s.D)

def switch(x):
    """Maximal growth -> ground -> next growth or high exit."""
    g=run(x,1)
    if not g["n"]:raise ValueError("requires growth entrance")
    h=g["n"];q=(x+1)//2**(h+1);peak=g["states"][-1]
    assert q%2==1 and peak==2*3**h*q-1
    d=run(peak,2);r=d["n"]
    t=(3**h*q-1)//4**r
    assert 3**h*q-4**r*t==1 and v(t,2) in (0,1)
    z=d["states"][-1]
    assert z==1+2*3**r*t
    assert r==v(3**h*q-1,2)//2
    assert t%3==2
    h2=stair_length(z,1)
    q2=None
    if t%2:
        assert h2==v(3**r*t+1,2)>=1
        q2=(3**r*t+1)//2**h2
        assert 3**r*t+1==2**h2*q2 and q2%2
    else:
        assert h2==0 and actual_step(z)[0]>=3
    s=Signal.word(g["word"]+d["word"]);s.native()
    assert s.B==3**r*(3**h-2**h)
    assert s.D==2**h*(4**r-3**r)
    assert s.C==s.B+s.D
    return dict(x=x,h=h,q=q,peak=peak,r=r,t=t,z=z,h2=h2,q2=q2,
                exit_a=actual_step(z)[0],growth=g,ground=d,
                signal=dict(w=s.w,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D))

def reserve_profile(vword):
    p=Q(1);out=[p]
    for a in vword:
        if type(a) is not int or a<1:raise ValueError("positive valuation")
        p*=Q(3,2**a);out.append(p)
    return tuple(out)

def preload(d,vword):
    """Exact smallest positive all-one preload satisfying the real sufficient test."""
    if d<0:raise ValueError("nonnegative depth")
    low=min(reserve_profile(vword));h=max(1,d)
    while Q(3,2)**h*low<Q(3,2)**d:h+=1
    return h

def mixed_shield(d,vword,h=None,t=0):
    """CRT family admitting ANY finite suffix after sufficient all-one preload."""
    vword=tuple(vword)
    need=preload(d,vword)
    h=need if h is None else h
    if h<need or t<0:raise ValueError("insufficient preload or negative index")
    word=(1,)*h+vword;D=deck(word);b=D.s.V+1
    residue,M=crt(2*D.U+1,b,0,d);x=residue+M*t
    assert x>=3 and x%3**d==0
    states=[x]
    for a in word:
        aa,y=actual_step(states[-1]);assert aa==a;states.append(y)
    s=D.s;s.native()
    assert decode_terminal(word,states[-1])==tuple(states)
    profile=reserve_profile(vword)
    real=[]
    for i,p in enumerate(profile):
        y=states[h+i];R=Q(3,2)**(h-d)*p
        assert R>=1 and Q(y+1,x+1)>=Q(3,2)**d*R
        real.append(dict(i=i,y=y,R=str(R),p=str(p)))
    return dict(x=x,h=h,d=d,suffix=vword,word=word,states=states,
                residue=residue,M=M,t=t,real=real,signal=D.row())

def real_lower_bound(m,y,d):
    """When this is true, every predecessor of y at depth <=d is >= m."""
    check(m);check(y)
    if d<0:raise ValueError("nonnegative depth")
    return 2**d*(y+1)>=3**d*(m+1)

def staircase_safe(m,x):
    """Complete ground block no-descent gate for a fixed source m."""
    check(m);check(x)
    if m==1:raise ValueError("nontrivial fixed floor")
    r=stair_length(x,2)
    # all states in block monotonically decrease; endpoint is decisive
    P,H=4**r,3**r
    return dict(m=m,x=x,r=r,lhs=H*(x-1),rhs=P*(m-1),
                safe=H*(x-1)>=P*(m-1))

def switch_receipt(x):
    row=switch(x);history=gamma_receipt(x,len(row["signal"]["w"]))
    assert history["w"]==list(row["signal"]["w"]) or tuple(history["w"])==row["signal"]["w"]
    assert history["states"][-1]==row["z"]
    row["gamma"]=history
    return row

def pair_form(h,r):
    """Exact two-block sign and closed-cycle Diophantine form."""
    if h<1 or r<1:raise ValueError("positive run lengths")
    P,H=2**h*4**r,3**(h+r);gap=P-H
    C=H+P-2**(h+1)*3**r
    q=t=None;source=None
    if gap>0 and (4**r-3**r)%gap==0 and (3**h-2**h)%gap==0:
        q=(4**r-3**r)//gap;t=(3**h-2**h)//gap
        assert q>0 and t>0 and q%2==t%2==1
        source=2**(h+1)*q-1
        w=(1,)*h+(2,)*r
        states=[source]
        for a in w:
            aa,y=actual_step(states[-1]);assert aa==a;states.append(y)
        assert states[-1]==source and 3**h*q-4**r*t==1
        assert 2**h*q-3**r*t==1
    return dict(h=h,r=r,P=P,H=H,C=C,gap=gap,cycle_source=source,q=q,t=t)

def one_excursion(x,h,tail):
    """One initial growth block then no further growth; strict carry retained."""
    if h<1 or not tail or any(a<2 for a in tail):raise ValueError("one growth block, non-growth tail")
    w=(1,)*h+tuple(tail);states=[x]
    for a in w:
        aa,y=actual_step(states[-1])
        if aa!=a:raise ValueError("unrealized word")
        states.append(y)
    s=Signal.word(w);s.native();y=states[-1];peak=states[h]
    R=Q(3**len(tail),2**sum(tail))
    assert Q(y-1)<=R*(peak-1)
    assert Q(y-1)<=Q(s.H,s.P)*(x+1)-2*R
    if s.P>s.H:assert y<=x
    return dict(x=x,y=y,w=w,states=states,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D,
                upper=str(Q(s.H,s.P)*(x+1)-2*R),crossing=s.P>s.H)
