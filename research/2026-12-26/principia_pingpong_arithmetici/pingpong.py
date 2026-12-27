"""Exact binary/ternary quotient transport; no global termination oracle."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pingpong_bipolar", HERE.parent /
    "principia_dissipationis_bipolaris/bipolar.py")
DB = importlib.util.module_from_spec(spec)
spec.loader.exec_module(DB)
GC = DB.GC

def exponent(m):
    if type(m) is not int or m < 0:
        raise ValueError("nonnegative odd-index integer")
    z = 6*m+4
    return (z & -z).bit_length()-1

def suffix(a):
    if type(a) is not int or a < 1:
        raise ValueError("positive exact valuation")
    d = 2 if a%2 else 0
    u = (2**(a-1)*(2*d+1)-2)//3
    assert 0 <= u < 2**a and 6*u+4 == 2**a*(2*d+1)
    return u,d

def turn(m):
    a=exponent(m);u,d=suffix(a)
    q,r=divmod(m,2**a)
    assert r==u
    return dict(m=m,a=a,u=u,d=d,q=q,end=3*q+d)

@dataclass(frozen=True)
class Word:
    labels: tuple=()
    V: int=0
    U: int=0
    W: int=0
    @property
    def n(self): return len(self.labels)
    @property
    def P(self): return 2**self.V
    @property
    def H(self): return 3**self.n
    @property
    def C(self): return self.P*(2*self.W+1)-self.H*(2*self.U+1)
    def extend(self,a):
        u,d=suffix(a);p=2**a
        k=((u-self.W)*pow(self.H,-1,p))%p
        h,r=divmod(self.W+self.H*k,p)
        assert r==u and 0<=h<self.H
        new=Word(self.labels+(a,),self.V+a,self.U+self.P*k,3*h+d)
        assert 0<=new.U<new.P and 0<=new.W<new.H
        assert new.C==3*self.C+self.P
        return new,k,h
    def source(self,q):
        if type(q) is not int or q<0: raise ValueError("nonnegative quotient")
        return self.P*q+self.U
    def target(self,q):
        if type(q) is not int or q<0: raise ValueError("nonnegative quotient")
        return self.H*q+self.W
    def replay(self,q):
        m=self.source(q)
        for a in self.labels:
            r=turn(m)
            if r["a"]!=a: raise ValueError("false valuation word")
            m=r["end"]
        assert m==self.target(q)
        return m

def word(labels):
    w=Word()
    for a in labels:w=w.extend(a)[0]
    return w

def journal(m,cap,stop_root=True,stop_payload=False):
    if type(m) is not int or m<0 or type(cap) is not int or cap<0:
        raise ValueError("nonnegative index and cap")
    w=Word();start=m;rows=[]
    for _ in range(cap):
        if stop_root and m==0:break
        r=turn(m);new,k,h=w.extend(r["a"])
        old_q=(start-w.U)//w.P
        q,rem=divmod(old_q,2**r["a"])
        assert rem==k and start==new.source(q)
        assert r["end"]==new.target(q)
        rows.append(dict(turn=r,word=new,k=k,h=h,q_before=old_q,q=q,
            binary_birth=new.U-w.U,ternary_change=new.W-w.W))
        w=new;m=r["end"]
        if stop_payload and q==0:break
    return rows

def exhaustion(m):
    """A finite renewal episode, ending when original shared quotient vanishes.
    Not a termination oracle; episode terminal may grow arbitrarily."""
    rows=journal(m,m.bit_length(),stop_payload=True)
    for i,r in enumerate(rows):
        if r["q"]==0:return rows[:i+1]
    if m==0:return []
    raise AssertionError("at most bit_length(m) turns suffice")

def seam(left,right):
    """Uniform exact co-terminal pairing; right word no longer than left."""
    if right.n>left.n: raise ValueError("orient by ternary depth")
    h,r=divmod(left.W,right.H)
    if r!=right.W:return None
    factor=3**(left.n-right.n)
    # Right quotient = factor*q+h, nonnegative for every q>=0.
    A=left.P-right.P*factor;B=left.U-right.P*h-right.U
    return dict(A=A,B=B,factor=factor,offset=h,
        uniform=A>=0 and B>0, nonzero_q=A>=0 and A+B>0)

def merger_at(left,right,q):
    s=seam(left,right)
    if s is None:return None
    q1=s["factor"]*q+s["offset"]
    a=left.source(q);b=right.source(q1)
    assert left.target(q)==right.target(q1)
    assert a-b==s["A"]*q+s["B"]
    return dict(s,q=q,q1=q1,left=a,right=b,end=left.target(q),
                smaller=b<a)

def inverse_bank(depth,cap):
    tables=[{0:[Word()]}];front=[Word()]
    for _ in range(depth):
        front=[w.extend(a)[0] for w in front for a in range(1,cap+1)]
        t={}
        for w in front:t.setdefault(w.W,[]).append(w)
        tables.append(t)
    return tables

def uniform_witness(w,tables):
    for n in range(min(w.n,len(tables)-1)+1):
        for v in tables[n].get(w.W%3**n,()):
            s=seam(w,v)
            if s["uniform"]:return v,s
    return None

def cover(depth,cap,alternative_depth,alternative_cap):
    """Prefix-free source cover of all-q least-counterexample exclusions."""
    tables=inverse_bank(alternative_depth,alternative_cap)
    front=[Word()];out=[];stats=[];mass=F()
    for n in range(1,depth+1):
        new=[];hit=0;direct=0;round_mass=F()
        for w in front:
            for a in range(1,cap+1):
                v=w.extend(a)[0];s=uniform_witness(v,tables)
                if s:
                    alt,marks=s
                    out.append((v,alt,marks));hit+=1;direct+=alt.n==0
                    round_mass+=F(1,v.P)
                else:new.append(v)
        mass+=round_mass
        stats.append(dict(depth=n,hit=hit,direct=direct,remaining=len(new),
                          new_mass=round_mass,cumulative_mass=mass))
        front=new
    return out,stats

def count_cover(cover_rows,M):
    """Exact number of covered indices 0<=m<=M, not sampled."""
    return sum((M-w.U)//w.P+1 for w,_,_ in cover_rows if w.U<=M)

def gamma_channels(rows,s,q):
    keys=("a","trit","k","h","q","binary_birth","ternary_change")
    streams={key:[] for key in keys}
    for r in rows:
        vals=(r["turn"]["a"],r["turn"]["d"],r["k"],r["h"],r["q"],
              r["binary_birth"],r["ternary_change"])
        for key,v in zip(keys,vals):streams[key].append(F(v))
    if not rows:return dict(raw=streams,transformed=streams)
    transformed={k:GC.apply(s,F(q),v) for k,v in streams.items()}
    assert all(GC.apply(-F(s),F(q),v)==streams[k] for k,v in transformed.items())
    return dict(raw=streams,transformed=transformed)

def anchor_bridge(m,rows):
    """Literal inherited canonical-anchor cocycle, on its unit domain."""
    x=2*m+1
    DB.unit(x)
    a=DB.TC.representative(x)[0]
    native=DB.word(a,len(rows),stop_root=False)
    mark=DB.aggregate(a,native)
    w=rows[-1]["word"] if rows else Word()
    q=(m-w.U)//w.P
    assert tuple(r["v"] for r in native)==w.labels
    assert mark["P"]==w.P and mark["H"]==w.H and mark["C"]==w.C
    assert mark["y1"]==2*w.target(q)+1
    assert mark["margin"]==2*w.P*(m-w.target(q))
    return mark

def talisman_seam(m,left,z,right,source_row,odd_q=81):
    """Actual unit/anchor seam; binary and ternary complementary signed residual."""
    a=anchor_bridge(m,left);b=anchor_bridge(z,right)
    mark=DB.merge(a,b)
    expected=2*a["P"]*b["P"]*((a["y1"]-b["y1"])//2)
    assert mark["delta"]==expected
    out=DB.masked_seam(mark["delta"],mark["bound"],source_row,odd_q,
                       (2*mark["bound"]).bit_length()+1)
    assert out["decoded"]==expected
    return mark,out

def odd_runtime_words(L):
    """Complete first-hit odd runtime shell by weighted valuation words.
    Exponential enumeration; for exact small shells, not a forward oracle."""
    if type(L) is not int or L<0:raise ValueError("nonnegative ordinary runtime")
    if not L:return {1:Word()}
    out={};front=[(Word(),L)]
    while front:
        w,left=front.pop()
        if left==0:
            if not w.U or w.W:continue
            r=journal(w.U,w.n)
            if len(r)!=w.n:continue
            assert r[-1]["turn"]["end"]==0 and r[-1]["word"]==w
            assert 2*w.U+1 not in out
            out[2*w.U+1]=w
        else:
            front.extend((w.extend(a)[0],left-a-1) for a in range(1,left))
    return out
