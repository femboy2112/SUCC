"""Exact BBP-Collatz convolutional reciprocity; no floating certificates."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "aq_parent", Path(__file__).resolve().parent.parent /
    "principia_rigiditatis_quadraticae_adelicae/probe.py")
aq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(aq)
oc = aq.oc


def force(N):
    return F(4,8*N-7)-F(2,8*N-4)-F(1,8*N-3)-F(1,8*N-2)


def form(N):
    k=2*N-1
    return F(4,4*k-3)-F(1,4*k+1)


def mark(N):
    k=2*N-1
    h=oc.val(3*k+1,2)
    return h,(3*k+1)//2**h


def signal(N):
    k=2*N-1
    h,y=mark(N)
    return F(2**(h-1)*y,k*(2*k+1))


def decode(N,r):
    k=2*N-1
    u=k*(2*k+1)*(form(N)-r)
    assert u.denominator==1 and u>0
    n=int(u)
    h=1+oc.val(n,2)
    return h,n//2**(h-1)


def invert_force(r, limit=1024):
    """Constructive on the true positive integer image; bounded probe."""
    assert r.denominator%2
    n=0
    for b in range(1,limit+1):
        q=2**b
        z=r.numerator*pow(r.denominator,-1,q)%q
        n=next(x for x in (n,n+q//2) if oc.p2force(x,b)==z)
        if n>0 and force(n)==r:
            return n
    raise ValueError("not decoded within probe budget")


def step(N,kind):
    if kind=="S": return N+1
    return (mark(N)[1]+1)//2


def path(N,word):
    edges=[]
    for kind in word:
        assert kind in "SC"
        K=step(N,kind)
        edges.append((N,kind,K))
        N=K
    return edges


def histories(edges,seed=F(0)):
    out=[seed]
    for N,_,_ in edges:
        out.append(16*out[-1]+force(N))
    return out


def feedback(a,b):
    N=invert_force(b-16*a)
    h,y=decode(N,b-16*a)
    K=(y+1)//2
    return K,16*b+force(K),h


def semigroup(word):
    H,B,m=0,0,0
    for h in word:
        assert h>=1
        B=3*B+2**H
        H+=h
        m+=1
    return m,H,B


def unword(m,H,B):
    if m==0:
        assert H==B==0
        return ()
    rem=B
    cum=[0]
    for j in range(m):
        d=oc.val(rem,2)
        assert (j==0 and d==0) or (j>0 and d>cum[-1])
        if j: cum.append(d)
        rem-=3**(m-1-j)*2**d
    assert rem==0 and H>cum[-1]
    return tuple(b-a for a,b in zip(cum,cum[1:]+[H]))


def cylinders(word):
    m,H,B=semigroup(word)
    q=2**(H+1)
    x=(2**H-B)*pow(3**m,-1,q)%q
    y=(3**m*x+B)//2**H
    assert x%2 and y%2 and (3**m*x+B)%2**H==0
    ternary=B*pow(2**H,-1,3**m)%3**m
    assert y%3**m==ternary
    return x,y,ternary


def marked_walk(x,m):
    gaps=[]
    for _ in range(m):
        h=oc.val(3*x+1,2)
        gaps.append(h)
        x=(3*x+1)//2**h
    return tuple(gaps),x


def measures(edges):
    mu=defaultdict(F)
    for i,e in enumerate(edges):
        mu[e]+=F(1,16**i)
    return dict(mu)


def accum(edges,state=(F(0),F(0),F(1))):
    a,b,w=state
    for N,_,_ in edges:
        a+=w*form(N)
        b+=w*signal(N)
        w/=16
    return a,b,w


def discounted(edges,state=(F(0),F(1))):
    c,w=state
    for N,_,_ in edges:
        c+=w*force(N)
        w/=16
    return c,w


def bounds(N,kind,m):
    edges=path(N,kind*m)
    lower,_=discounted(edges)
    return lower,lower+F(64,15*16**m)


def marked_discount(k,m,beta=1,vacuum=False):
    """Marked path gain on positive odds; integer beta for exact probe."""
    assert beta in (0,1,2) and (beta<2 or vacuum)
    score,w=F(0),F(1)
    for _ in range(m):
        N=(k+1)//2
        h,y=mark(N)
        g=force(N)
        if vacuum: g-=force(1)
        score+=w*g
        w*=F(2**(beta*h),16)
        k=y
    return score,w,k


def marked_bound(k,m,beta=1,vacuum=False):
    # |r|<=4 and |r-r(1)|<=4 on positive odd integers.
    rho=F(4**beta,16) if not vacuum else F(10,3)**beta/16
    assert rho<1
    return 4*k**beta*rho**m/(1-rho)


def series_bounds(x,terms,alternating=False):
    """atan(x) or atanh(x) with exact rational remainder bound."""
    a=sum(((-1)**n if alternating else 1)*x**(2*n+1)/(2*n+1)
          for n in range(terms))
    t=x**(2*terms+1)/(2*terms+1)
    if alternating:
        return (a,a+t) if terms%2==0 else (a-t,a)
    return a,a+t/(1-x*x)


def closed_signal_bounds(terms=180):
    l,h=series_bounds(F(2,3),terms)
    u,v=series_bounds(F(1,2),terms,True)
    return 2*(l-v),2*(h-u)


def route_record(k,m=18):
    N=(k+1)//2
    edges=path(N,"C"*m)
    V=histories(edges)
    for j,(a,_,b) in enumerate(edges[:-1]):
        nxt,c,h=feedback(V[j],V[j+1])
        assert nxt==b and c==V[j+2]
    gaps=tuple(mark(a)[0] for a,_,_ in edges)
    x,y,t=cylinders(gaps)
    end=2*edges[-1][2]-1
    assert end==marked_walk(k,m)[1]
    M,H,B=semigroup(gaps)
    assert (3**M*k+B)==2**H*end
    assert k%2**(H+1)==x and end%3**M==t
    lo,hi=bounds(N,"C",m)
    f1,_,_=marked_discount(k,m,1)
    f2,_,_=marked_discount(k,m,2,True)
    return dict(seed=k,steps=m,gaps=gaps,vertices=[k]+[2*b-1 for _,_,b in edges],
                H=H,B=B,initial_binary_residue=x,terminal_ternary_residue=t,
                path_accumulator=str(V[-1]),discounted_interval=[str(lo),str(hi)],
                gap_weighted_prefix=str(f1),gap_weighted_tail_bound=str(marked_bound(k,m,1)),
                vacuum_centered_squared_gap_prefix=str(f2),
                vacuum_centered_tail_bound=str(marked_bound(k,m,2,True)))


def receipt():
    prefix=path(1,"S"*24)
    form_prefix,b,w=accum(prefix)
    p,q=bounds(1,"S",24)
    s,t=closed_signal_bounds()
    assert b<=t and s<=b+F(32,45*16**24)
    records=[route_record(k) for k in (1,3,5,7,27,31,97,255)]
    # Exact path/AQ integration where actual active conductor survives.
    cross=[]
    for k in (3,7,27,31,97):
        edges=path((k+1)//2,"C"*10)
        for i,(N,_,K) in enumerate(edges,1):
            r=oc.full_address(N)
            if not r["active"]: continue
            gaps=tuple(mark(a)[0] for a,_,_ in edges[:i])
            _,_,B=semigroup(gaps)
            H=sum(gaps)
            a=r["active"]
            q3=3**min(a,i)
            assert r["y"]%q3==B*pow(2**H,-1,q3)%q3
            lifted=aq.birth_address(N,a,r["b"],r["orientation"],r["index"],8)
            cross.append(dict(seed=k,step=i,depth=a,N=N,history_precision=min(a,i),
                              index=r["index"],shared_exponent=lifted["exponent"]))
    return dict(
        parent="3dff9b5d9a06bf79c55798c41497ae0c455c19a4",
        chronological_pi_interval=[str(p),str(q)],
        split_form_prefix=str(form_prefix),
        split_signal_prefix=str(b),closed_signal_interval=[str(s),str(t)],
        fixed_1_collatz_discounted=str(force(1)*F(16,15)),
        routes=records,history_to_aq=cross,
        semigroup_samples=[dict(word=w,m=semigroup(w)[0],H=semigroup(w)[1],
                                B=semigroup(w)[2],cylinders=cylinders(w))
                           for w in ((1,),(2,),(1,2),(2,1),(1,1,3),(4,2,5),(2,2,2))],
        boundary="Exact closed marked feedback; no universal Collatz termination, scalar path equivalence or pi normality.")


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
