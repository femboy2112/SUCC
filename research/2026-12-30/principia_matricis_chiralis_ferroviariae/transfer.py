"""Exact marked affine rails and four-sector BBP transfer."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
from itertools import product

P=(7,11)
G=tuple(product(range(2),repeat=2))  # (7 sign bit, 11 sign bit)
COEFF={1:4,4:-2,5:-1,6:-1}

def v(n,p):
    if not n: raise ValueError("zero valuation is infinity")
    n=abs(n); a=0
    while n%p==0:
        n//=p; a+=1
    return a

def step(n):
    if n<=0 or n%2!=1: raise ValueError("positive odd source required")
    z=3*n+1; a=v(z,2)
    return z//2**a,a

def literal(n):
    z=3*n+1; a=0
    while z%2==0:
        z//=2; a+=1
    return z,a

def chi(x,p):
    x %= p
    return 0 if x==0 else (1 if pow(x,(p-1)//2,p)==1 else -1)

def xorm(g,h):
    return tuple(a^b for a,b in zip(g,h))

def char(g,h):
    return (-1)**sum(a*b for a,b in zip(g,h))

def phase_table():
    return {pow(34,f,77)*pow(43,e,77)*pow(16,t,77)%77:(f,e,t)
            for f,e,t in product(range(2),range(2),range(15))}
PHASE=phase_table()

def modq(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m

@dataclass(frozen=True)
class Tape:
    letters:tuple
    def __post_init__(self):
        if any(type(a)!=int or a<1 for a in self.letters):
            raise ValueError("positive valuation letters")
    @property
    def r(self): return len(self.letters)
    @property
    def V(self): return sum(self.letters)
    @property
    def C(self):
        c=b=0
        for a in self.letters:
            c=3*c+2**b; b+=a
        return c
    @property
    def L(self): return Q(3**self.r,2**self.V)
    @property
    def beta(self): return Q(self.C,2**self.V)
    @property
    def g(self): return self.r%2,self.V%2
    @property
    def phase(self): return PHASE[modq(self.L,77)]
    @property
    def cylinder(self):
        m=2**(self.V+1)
        return ((2**self.V-self.C)*pow(3**self.r,-1,m))%m,m
    def apply(self,n):
        residue,m=self.cylinder
        if n<=0 or n%2!=1 or n%m!=residue: raise ValueError("unpaid tape domain")
        z=3**self.r*n+self.C
        assert z%2**self.V==0
        return z//2**self.V
    def then(self,b):
        w=Tape(self.letters+b.letters)
        assert w.C==3**b.r*self.C+2**self.V*b.C
        return w

def max_rail(n):
    if n==1: raise ValueError("root: infinite B run; stop or mark root self-edge")
    _,a=step(n)
    d=2**a-3; M=d*n-1
    r=(v(M,2)-1)//a
    w=Tape((a,)*r)
    end=w.apply(n)
    assert d*end-1==3**r*M//2**(a*r)
    assert step(end)[1]!=a
    return w,end

def rail_endpoint(n,a,r):
    d=2**a-3
    z=Q(1,d)+Q(3,2**a)**r*(n-Q(1,d))
    return z

def tower(x,h):
    if x<0 or h<1: raise ValueError("tower uses positive depth")
    y=4**(h+1)*x+(4**h-1)//3
    N=y+1
    assert 3*N-2==4**h*(12*x+1)
    return y,N,12*x+1

@dataclass(frozen=True)
class Port:
    """Multiplicative nonzero rational port, including nonunits via valuations."""
    vals:tuple
    units:tuple
    @property
    def phase(self):
        return PHASE[(22*self.units[0]+56*self.units[1])%77]
    @property
    def g(self): return self.phase[:2]
    def __mul__(self,b):
        return Port(tuple(a+c for a,c in zip(self.vals,b.vals)),
                    tuple(a*c%p for a,c,p in zip(self.units,b.units,P)))

def port(x):
    x=Q(x)
    if not x: raise ValueError("zero is not a multiplicative port")
    vals=tuple(v(x.numerator,p)-v(x.denominator,p) for p in P)
    units=tuple(modq(x/Q(p)**a,p) for p,a in zip(P,vals))
    return Port(vals,units)

def carry_ratio(w,n):
    # Exact source-sensitive factor; applies also to the empty tape.
    w.apply(n)
    return Q(3**w.r*n+w.C,3**w.r*n)

def H(a,n):
    return 1-Q(1,(2**a-3)*n)

def frame_carry(w,n):
    if not w.r or len(set(w.letters))!=1:
        raise ValueError("constant nonempty run required")
    z=w.apply(n); a=w.letters[0]
    if not H(a,n) or not H(a,z):
        raise ValueError("singular root frame")
    return H(a,n)/H(a,z)

def switch_product(rails):
    """List of (actual source, constant tape); no independent resampling."""
    if not rails: return Q(1)
    for (n,w),(m,b) in zip(rails,rails[1:]):
        if w.apply(n)!=m: raise ValueError("unsewn switch")
    a=rails[0][1].letters[0]
    n=rails[0][0]
    m,w=rails[-1]; b=w.letters[0]; z=w.apply(m)
    out=H(a,n)/H(b,z)
    for (n,w),(m,b) in zip(rails,rails[1:]):
        out*=H(b.letters[0],m)/H(w.letters[0],m)
    return out

@dataclass(frozen=True)
class Frame:
    h:Q=Q(0)
    d:Q=Q(1)
    def __post_init__(self):
        object.__setattr__(self,"h",Q(self.h))
        object.__setattr__(self,"d",Q(self.d))
        if not self.d: raise ValueError("nonzero frame scale")
    def coord(self,n): return (Q(n)-self.h)/self.d
    def realize(self,u): return self.h+self.d*u

def frame_map(w,f,g):
    return w.L*f.d/g.d,(w.L*f.h+w.beta-g.h)/g.d

def reframe(f,g):
    return f.d/g.d,(f.h-g.h)/g.d

@dataclass(frozen=True)
class Mono:
    """Exact rational coefficient times a symbolic integer power of 16."""
    q:Q
    e:int=0
    def __mul__(self,b): return Mono(self.q*b.q,self.e+b.e)
    def inv(self): return Mono(1/self.q,-self.e)
    def valuation(self,p): return v(self.q.numerator,p)-v(self.q.denominator,p)
    def unit(self,p):
        t=self.valuation(p)
        z=self.q/(Q(p)**t)
        return modq(z,p)*pow(16,self.e,p)%p
    def sector(self): return tuple(chi(self.unit(p),p) for p in P)
    def poly(self): return {self.e:self.q} if self.q else {}

def chart(n,kind):
    if n<=0 or n%2!=1: raise ValueError("positive odd chart")
    if kind=="P": return (n-1)//2,4,4
    if kind!="S": raise ValueError("unknown chart")
    return ((n-3)//4,6,2) if n%4==3 else (n//8,n%8,1)

def pole(n,kind):
    k,j,s=chart(n,kind)
    assert 8*k+j==s*n
    return Mono(Q(COEFF[j],s*n),-k)

@dataclass(frozen=True)
class Mark:
    run:str
    tick:int
    n:int
    kind:str
    def __post_init__(self):
        if self.tick<0: raise ValueError("negative time")
        chart(self.n,self.kind)

@dataclass(frozen=True)
class Edge:
    src:Mark
    dst:Mark
    w:Tape
    def __post_init__(self):
        if self.src.run!=self.dst.run or self.dst.tick!=self.src.tick+self.w.r:
            raise ValueError("different occurrence or clock")
        if self.w.apply(self.src.n)!=self.dst.n: raise ValueError("false endpoint")
        if not self.w.r and self.src==self.dst:
            raise ValueError("nontrivial chart rebase or actual tape required")
    @property
    def weight(self): return pole(self.dst.n,self.dst.kind)*pole(self.src.n,self.src.kind).inv()
    @property
    def g(self): return self.w.g
    @property
    def carry(self): return carry_ratio(self.w,self.src.n)
    @property
    def actual_shift(self): return xorm(self.g,port(self.carry).g)
    def actual_chars(self):
        return tuple(chi(self.src.n,p) for p in P),tuple(chi(self.dst.n,p) for p in P)
    def carry_chars(self):
        # For source units only. Zero is a nonunit flag, never a sign.
        x=self.src.n
        return tuple(chi(1+self.w.C*pow(3**self.w.r*x,-1,p),p)
                     if x%p else None for p in P)
    def then(self,b):
        if self.dst!=b.src: raise ValueError("unsewn middle occurrence")
        return self.w.then(b.w),self.weight*b.weight

def addpoly(a,b):
    out=a.copy()
    for k,z in b.items():
        out[k]=out.get(k,Q(0))+z
        if not out[k]: del out[k]
    return out

def scalepoly(a,c):
    return {k:v*c for k,v in a.items() if v*c}

def mulmono(a,w):
    return {k+w.e:z*w.q for k,z in a.items() if z*w.q}

def insert(out,key,p):
    out[key]=addpoly(out.get(key,{}),p)
    if not out[key]: del out[key]

def edge_shift(e,mode):
    if mode=="homogeneous": return e.g
    if mode=="actual": return e.actual_shift
    if mode=="identity": return (0,0)
    raise ValueError("unknown transfer mode")

def state_gauge(vec):
    out={}
    for (m,g),p in vec.items():
        insert(out,(m,xorm(g,port(m.n).g)),p)
    return out

def transfer4(edges,vec,mode="homogeneous"):
    """The block matrix is implicit: W_g marks each source/destination occurrence."""
    out={}
    for e in edges:
        for h in G:
            p=vec.get((e.src,h),{})
            insert(out,(e.dst,xorm(h,edge_shift(e,mode))),mulmono(p,e.weight))
    return out

def walsh(vec):
    out={}
    for (m,g),p in vec.items():
        for h in G:
            insert(out,(m,h),scalepoly(p,char(g,h)))
    return out

def fourier_transfer(edges,vec,mode="homogeneous"):
    out={}
    for e in edges:
        for h in G:
            p=vec.get((e.src,h),{})
            insert(out,(e.dst,h),scalepoly(mulmono(p,e.weight),char(edge_shift(e,mode),h)))
    return out

def gauge(vec,inverse=False):
    out={}
    for (m,g),p in vec.items():
        w=pole(m.n,m.kind)
        insert(out,(m,g),mulmono(p,w.inv() if inverse else w))
    return out

def unweighted4(edges,vec,mode="homogeneous"):
    out={}
    for e in edges:
        for h in G:
            insert(out,(e.dst,xorm(h,edge_shift(e,mode))),vec.get((e.src,h),{}))
    return out

def same_rail_history(seed,limit=12,run="h"):
    n=seed; tick=0; edges=[]
    for _ in range(limit):
        if n==1: break
        w,z=max_rail(n)
        # Allow different charts on both ends, explicitly rebase between runs.
        src=Mark(run,tick,n,"S")
        dst=Mark(run,tick+w.r,z,"P")
        if edges:
            edges.append(Edge(edges[-1].dst,src,Tape(())))
        edges.append(Edge(src,dst,w))
        n=z; tick+=w.r
    return edges
