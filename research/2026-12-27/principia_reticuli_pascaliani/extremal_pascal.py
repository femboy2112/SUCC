"""Carry-resolved Pascal intersections on the authentic odd Collatz carrier.

All clocks uncut (including 1->1); first-descent tests use x>=13.
A bucket maximum is a witnessed comparison, not a substitute for its fibre.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import sys

SISTER = Path(__file__).resolve().parents[1] / "principia_scuto_scalarum"
sys.path.insert(0, str(SISTER))
from staircase import (Signal, actual_step, decode_terminal, paid_ternary,
                       gamma_receipt, switch, run)
sys.path.remove(str(SISTER))
GB = SISTER.parent / "principia_gradationis_bipolaris"
sys.path.insert(0, str(GB))
from gradation import gamma_sectors, gamma, terminal_cylinder
sys.path.remove(str(GB))


@dataclass(frozen=True)
class Bucket:
    count: int
    carry: int
    word: tuple


def words(n, V):
    """Independent explicit ordered compositions, including empty word."""
    if n == 0:
        if V == 0:
            yield ()
        return
    for a in range(1, V-n+2):
        for u in words(n-1, V-a):
            yield (a,)+u


def carry(w):
    p, c = 1, 0
    for a in w:
        if type(a) is not int or a < 1:
            raise ValueError("positive integer letter required")
        c = 3*c+p
        p <<= a
    return c


def carry_range(n, V):
    if n == 0 and V == 0:
        return (0, 0)
    if n < 1 or V < n:
        raise ValueError("empty rank")
    h, p = 3**(n-1), 2**(n-1)
    return 3**n-2**n, h+2**(V-n+1)*(h-p)


@lru_cache(maxsize=300000)
def bucket(n, V, r):
    """Exact max-plus/count recurrence; residues are canonical C modulo 3^n.

    Count and winner are summaries, not a faithful quotient. Full fibres
    are recoverable by the same disjoint last-letter recursion below.
    """
    if n < 0 or V < n or not 0 <= r < 3**n:
        raise ValueError("invalid rank or noncanonical residue")
    if n == 0:
        return Bucket(1, 0, ()) if V == 0 else None
    h = 3**(n-1)
    total, best = 0, None
    for a in range(1, V-n+2):
        p = 2**(V-a)
        if (r-p)%3:
            continue
        u = bucket(n-1, V-a, ((r-p)//3)%h)
        if u is None:
            continue
        total += u.count
        c = 3*u.carry+p
        if best is None or c > best[0]:
            best = c, u.word+(a,)
    return None if best is None else Bucket(total, *best)


def fibre(n, V, r):
    """Enumerate EVERY carry and labelled word via disjoint Pascal branches."""
    if n < 0 or V < n or not 0 <= r < 3**n:
        raise ValueError("invalid rank or noncanonical residue")
    if n == 0:
        if V == 0:
            yield 0, ()
        return
    for a in range(1,V-n+2):
        p = 2**(V-a)
        if (r-p)%3:
            continue
        for c,u in fibre(n-1,V-a,((r-p)//3)%3**(n-1)):
            yield 3*c+p, u+(a,)


def rank_cell(n, V):
    """Independent bottom-up exact distribution (full C -> word)."""
    out = {}
    for w in words(n,V):
        c = carry(w)
        if c in out:
            raise AssertionError("clock/carry not injective")
        out[c] = w
    return out


def meet(w, u):
    """Exact terminal-cylinder pullback. None means empty, not unknown."""
    r,h = terminal_cylinder(w)
    s,k = terminal_cylinder(u)
    if (r-s)%min(h,k):
        return None
    y0, H = (r,h) if h>=k else (s,k)
    if y0%2 == 0:
        y0 += H
    x = decode_terminal(w,y0)[0]
    z = decode_terminal(u,y0)[0]
    return dict(y=y0,dy=2*H,x=x,z=z,
                dx=2*H*2**sum(w)//h,dz=2*H*2**sum(u)//k)


def literal(x, w):
    states = [x]
    for a in w:
        aa,y = actual_step(states[-1])
        if aa != a:
            raise ValueError("not a lawful word from supplied source")
        states.append(y)
    return states


def row(x, w):
    """Winner and correction for the SAME performed prefix, uncut."""
    w = tuple(w)
    states = literal(x,w)
    y = states[-1]
    s = Signal.word(w); s.native()
    b = bucket(s.n,s.V,s.C%s.H)
    assert b is not None
    g = b.carry-s.C
    assert g>=0 and g%(2*s.H)==0
    e = g//s.H
    winning = decode_terminal(b.word,y)
    t = Signal.word(b.word); t.native()
    assert winning[0] == x-e >= 1
    assert t.C-s.C==g and t.B-s.B==t.D-s.D==g//2
    return dict(n=s.n,V=s.V,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D,
                states=states,w=w,y=y,r=s.C%s.H,terminal=y%s.H,
                multiplicity=b.count,M=b.carry,winner=b.word,
                winning_states=winning,winning_B=t.B,winning_D=t.D,
                gap=g,displacement=e,minimum=x-e,
                reserve=2*s.n-s.V,fib8=13*s.n-8*s.V,
                fib34=55*s.n-34*s.V)


def history(x,n):
    """Carry/clock/endpoint extremal filtration; do not cut the ground loop."""
    w=[]; y=x; rows=[row(x,())]
    for _ in range(n):
        a,y=actual_step(y); w.append(a)
        r=row(x,w);old=rows[-1]
        increment=r["displacement"]-old["displacement"]
        assert increment>=0 and increment%2==0
        assert r["gap"]==3*old["gap"]+r["H"]*increment
        if increment==0:
            assert r["winner"]==old["winner"]+(a,)
        r["innovation"]=increment
        rows.append(r)
    return rows


def gamma_gap(x,n):
    rows=history(x,n); w=rows[-1]["w"]
    raw=[0]+[r["H"]*r["innovation"] for r in rows[1:]]
    E,O=gamma_sectors(raw,w,1,3)
    full=tuple(a+b for a,b in zip(E,O))
    assert full==tuple(r["gap"] for r in rows)
    assert gamma(full,-1,3)==tuple(raw)
    # Centered carry comparison on the common rank (B,D each G/2).
    for lane in ("B","D"):
        assert tuple(r["winning_"+lane]-r[lane] for r in rows)==tuple(g//2 for g in full)
    # Native Gamma on actual source and on winner's actual source history.
    # This inherited port explicitly cuts the root; avoid that cut here.
    marked=[]
    for r in (rows[-1],):
        for seed,word in ((x,r["w"]),(r["minimum"],r["winner"])):
            gr=gamma_receipt(seed,len(word))
            assert tuple(gr["w"])==word[:len(gr["w"])]
            marked.append(gr)
    debts={}
    for name,k,l in (("reserve",2,1),("fib8",13,8),("fib34",55,34)):
        impulses=[0]+[k-l*a for a in w]
        ev,od=gamma_sectors(impulses,w,1,1)
        combined=tuple(a+b for a,b in zip(ev,od))
        assert combined==tuple(r[name] for r in rows)
        assert gamma(combined,-1,1)==tuple(impulses)
        debts[name]=dict(raw=impulses,even=list(map(str,ev)),
                         odd=list(map(str,od)),full=list(map(int,combined)))
    return dict(rows=rows,raw=raw,even=list(map(str,E)),odd=list(map(str,O)),
                full=list(map(int,full)),marked=marked,debt_lanes=debts)


def safe_interval(w, floor=13, cap=None):
    """Direct RC exact source cylinder intersected with ALL prefix floors."""
    w=tuple(w);s=Signal.word(w)
    U,W=s.canonical()
    t=2*U+1;stride=2*s.P
    hi=cap
    q=max(0,-((t-floor)//stride))
    p=Signal()
    for a in w:
        p=p.append(a)
        if p.P>p.H:
            bound=p.C//(p.P-p.H)
            hi=bound if hi is None else min(hi,bound)
    up=None if hi is None else (hi-t)//stride
    if up is not None and q>up:
        return None
    return dict(t=t,stride=stride,lower=q,upper=up,first=t+stride*q,
                endpoint=2*(s.H*q+W)+1)


def safe_extremal(x,n):
    """Exact finite survivor decision with first-descent early exit."""
    y=x;w=[];c=V=0
    for j in range(1,n+1):
        a,y=actual_step(y);w.append(a);c=3*c+2**V;V+=a
        if y<x:
            return False
        if x>=13:
            assert 55*j-34*V>0
        b=bucket(j,V,c%3**j)
        assert b is not None
        if b.carry>c:
            return False
    return True


def least_first_difference(w,u):
    """At equal rank, exact v2 of nonzero full carry difference."""
    if len(w)!=len(u) or sum(w)!=sum(u) or w==u:
        raise ValueError("distinct equal-rank words required")
    V=0
    for i,(a,b) in enumerate(zip(w,u),1):
        if a!=b:
            return i,V+min(a,b)
        V+=a
    raise AssertionError("unreachable")


def staircase_swap(h,s):
    if min(h,s)<1:
        raise ValueError("positive block lengths")
    A=(1,)*h;B=(2,)*s
    gap=carry(B+A)-carry(A+B)
    assert gap==2*(3**h-2**h)*(4**s-3**s)>0
    assert gap%3!=0 and meet(A+B,B+A) is None
    return gap


def fibre_witness(w,u,q=0):
    f=meet(w,u)
    if f is None or q<0:
        raise ValueError("empty intersection or negative index")
    x=f["x"]+q*f["dx"];z=f["z"]+q*f["dz"];y=f["y"]+q*f["dy"]
    left=literal(x,w);right=literal(z,u)
    assert left[-1]==right[-1]==y
    return dict(fibre=f,q=q,left=left,right=right)


def adjacent_seam(prefix,a,b,suffix=()):
    """Rail-order defect, including the exact ternary collision threshold."""
    prefix,suffix=tuple(prefix),tuple(suffix)
    w=prefix+(a,b)+suffix
    u=prefix+(b,a)+suffix
    g=carry(u)-carry(w)
    assert g==2**sum(prefix)*3**len(suffix)*(2**b-2**a)
    common=meet(w,u) is not None
    assert common==((b-a)%(2*3**(len(prefix)+1))==0)
    return dict(w=w,u=u,gap=g,intersects=common)


def minimum_frontier(n,floor=13):
    """Exact best-first L_P(n) computation, with no external seed cap.

    For floor>=13 the inherited FR rank window bounds each extension.
    Queue lower bounds are exact least points of safe prefix cylinders.
    """
    from heapq import heappush,heappop
    if n<0 or floor<13:
        raise ValueError("nonnegative height and certified floor >=13")
    empty=safe_interval((),floor)
    queue=[(empty["first"],())];pops=0
    while queue:
        first,w=heappop(queue);pops+=1
        i=len(w);V=sum(w)
        if i==n:
            assert safe_extremal(first,n)
            return dict(n=n,floor=floor,source=first,word=w,pops=pops,
                        signal=row(first,w))
        for a in range(1,(55*(i+1)-1)//34-V+1):
            child=w+(a,);c=carry(child)
            m=bucket(i+1,V+a,c%3**(i+1))
            assert m is not None
            if c!=m.carry:continue
            interval=safe_interval(child,floor)
            if interval is not None:
                assert interval["first"]>=first
                heappush(queue,(interval["first"],child))
    raise AssertionError("all-one moving witness guarantees nonempty tree")
