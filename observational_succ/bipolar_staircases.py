"""Exact maximal a=1/a=2 staircases and their marked affine seam.

The rational commutator acts on a formal affine localization. Its legal
comparison uses a sibling re-gating and two inverse-even shortcut arrows.
It is never a performed all-odd translation.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
from .virtual_diagrams import WordDiagram, Worldline, valuation
from .ternary_charges import integer, odd
from .klein_collatz import gamma_port
from .ascensio_observers import gamma
from .quartic_coercivity import Bank, paid_read
from .cucc import Context


def next_exponent(x):
    odd(x)
    return valuation(3*x+1,2)


def maximal_block(x):
    """Full next nonroot block; high valuations are individual discharges."""
    odd(x)
    if x==1:
        raise ValueError("root has infinite a=2 tail, not a finite maximal block")
    a=next_exponent(x)
    if a==1:
        r=valuation(x+1,2)-1
        word=(1,)*r
    elif a==2:
        r=(valuation(x-1,2)-1)//2
        word=(2,)*r
    else:
        word=(a,)
    w=WordDiagram(word).bind(x)
    if a in (1,2) and next_exponent(w.states[-1])==a:
        raise AssertionError("nonmaximal staircase")
    return w


@dataclass(frozen=True)
class Block:
    start:int
    length:int
    kind:int   # 1 expansion, 2 contraction, 3 higher discharge
    a:int
    source:int
    endpoint:int
    complete:bool
    carry:int
    ticks:int


def blocks(world):
    """Canonical partition of *executed* arrows; final cut may be censored."""
    if not isinstance(world,Worldline):
        raise ValueError("literal marked worldline required")
    a=world.diagram.word
    out=[]
    i=0
    while i<len(a):
        s=i
        k=a[i]
        i+=1
        if k in (1,2):
            while i<len(a) and a[i]==k:
                i+=1
        w=WordDiagram(a[s:i]).bind(world.states[s])
        if w.states!=world.states[s:i+1]:
            raise AssertionError("block cut mismatch")
        out.append(Block(s,i-s,min(k,3),k,w.source,w.states[-1],
                         k>=3 or next_exponent(w.states[-1])!=k,
                         w.carries[-1],sum(w.diagram.word)))
    return tuple(out)


def switch_law(x):
    """Maximal staircase, core and exact next switch/discharge exponent."""
    w=maximal_block(x)
    a=w.diagram.word[0]
    n=len(w.diagram.word)
    y=w.states[-1]
    if a==1:
        u=(x+1)//2**(n+1)
        p=3**n*u
        d=valuation(p-1,2)
        if y!=2*p-1 or u%2!=1:
            raise AssertionError("expansion core")
        if d>=2:
            nxt=2
            length=d//2
            eps=1+d-2*length
            if maximal_block(y).diagram.word!=(2,)*length:
                raise AssertionError("expansion to contraction")
        else:
            nxt=1+valuation(3*p-1,2)
            length=1
            eps=0
    elif a==2:
        t=valuation(x-1,2)
        eps=t-2*n
        u=(x-1)//2**t
        p=3**n*u
        if y!=1+2**eps*p or eps not in (1,2):
            raise AssertionError("contraction core")
        if eps==1:
            nxt=1
            length=valuation(1+p,2)
            if maximal_block(y).diagram.word!=(1,)*length:
                raise AssertionError("contraction to expansion")
        else:
            nxt=2+valuation(1+3*p,2)
            length=1
    else:
        return {"world":w,"next_a":next_exponent(y),"next_length":None,
                "core":None,"epsilon":None}
    if nxt!=next_exponent(y):
        raise AssertionError("switch gate mismatch")
    return {"world":w,"next_a":nxt,"next_length":length,"core":u,"epsilon":eps}


def odd_residue(r,m):
    r%=m
    return r if r%2 else r+m


def pair_core_residue(kind,r,s,eps=1):
    integer(r,1)
    integer(s,1)
    if kind=="AB":
        if eps not in (1,2):raise ValueError("invalid contraction exit")
        m=3**r
        t=-pow(2,-(2*s+eps-1),m)
    elif kind=="BA":
        if eps!=1:raise ValueError("BA requires expansion exit")
        m=3**s
        t=pow(2,-r,m)
    else:raise ValueError("AB or BA required")
    return odd_residue(t,m),2*m


def pair_from_core(kind,r,s,v,eps=1):
    """All maximal two-block pairs, parametrized by final transferred odd core."""
    odd(v)
    z,m=pair_core_residue(kind,r,s,eps)
    if v%m!=z%m:
        raise ValueError("wrong ternary core class")
    if kind=="AB":
        u=(1+2**(2*s+eps-1)*v)//3**r
        x=2**(r+1)*u-1
        word=(1,)*r+(2,)*s
        target=1+2**eps*3**s*v
    else:
        u=(2**r*v-1)//3**s
        x=1+2**(2*s+1)*u
        word=(2,)*s+(1,)*r
        target=2*3**r*v-1
    w=WordDiagram(word).bind(x)
    if w.states[-1]!=target or tuple(b.length for b in blocks(w))!=((r,s) if kind=="AB" else (s,r)) or not all(b.complete for b in blocks(w)):
        raise AssertionError("maximal pair core mismatch")
    return w


def pair_window(kind,r,s,eps=1):
    """Exact nondecrease window for subcritical pair gain, in core coordinates."""
    v0,period=pair_core_residue(kind,r,s,eps)
    A=3**(r+s)
    B=2**(r+2*s)
    D=B-A
    if D<=0:
        return {"least_core":v0,"period":period,"gap":D,"cap":None,
                "count":None,"strict_growth":None,"equal":None}
    if kind=="AB":
        c=3**r-2**r
        d=D*2**(eps-1)
    else:
        c=4**s-3**s
        d=D
    cap=c//d
    count=max(0,(cap-v0)//period+1)
    eq=int(c%d==0 and c//d>=v0 and (c//d-v0)%period==0)
    grow=max(0,count-eq)
    if kind=="AB" and grow:
        raise AssertionError("subcritical AB cannot strictly grow")
    return {"least_core":v0,"period":period,"gap":D,"cap":cap,
            "count":count,"strict_growth":grow,"equal":eq}


def pair_descent(world,kind,r,s):
    """Exact signed margin and forced next contraction shortening, if triggered."""
    integer(r,1)
    integer(s,1)
    if kind=="AB":
        word=(1,)*r+(2,)*s
    elif kind=="BA":
        word=(2,)*s+(1,)*r
    else:raise ValueError("AB or BA required")
    if not isinstance(world,Worldline) or world.diagram.word!=word:
        raise ValueError("specified literal pair required")
    bs=blocks(world)
    if not all(b.complete for b in bs):
        raise ValueError("complete maximal pair required")
    x,z=world.source,world.states[-1]
    A,C,_,B=world.diagram.matrix
    margin=B*(z-x)
    if margin!=(A-B)*x+C:
        raise AssertionError("pair carry margin")
    threshold=None
    next_length=None
    if A<B:
        if kind=="AB" and z>x:
            raise AssertionError("integer AB crossing rigidity")
        if kind=="BA" and z>x:
            threshold=Q(2)*(Q(4,3)**s-1)
            if z-x>=threshold:
                raise AssertionError("BA small-gap rigidity")
            if next_exponent(z)==2:
                next_length=(valuation(z-1,2)-1)//2
                if 4**next_length>=Q(4,3)**s-1:
                    raise AssertionError("BA next contraction not shortened")
    return {"margin":margin,"gap":B-A,"delta":z-x,
            "strict_BA_gap_cap":threshold,"next_contraction_length":next_length}


def triple_core_cylinder(kind,r,s,t,eps=1):
    """Exact CRT class of cores of a maximal ABA or BAB triple.

    For ABA eps is necessarily 1. For BAB eps labels the last B exit.
    Returns canonical residue and complete period, not a selected source.
    """
    integer(t,1)
    if kind=="ABA":
        if eps!=1:raise ValueError("ABA longer expansion requires odd exit depth")
        a,m=pair_core_residue("AB",r,s,1)
        B=2**(t+1)
        b=(2**t-1)*pow(3,-s,B)%B
    elif kind=="BAB":
        if eps not in (1,2):raise ValueError("last B exit must be 1 or 2")
        a,m=pair_core_residue("BA",r,s)
        B=2**(2*t+eps)
        b=(1+2**(2*t+eps-1))*pow(3,-r,B)%B
    else:raise ValueError("ABA or BAB required")
    # Both exact reports prescribe odd core. Remove shared parity before CRT.
    m//=2
    c=(b+B*((a-b)*pow(B,-1,m)%m))%(B*m)
    if c%2!=1:
        raise AssertionError("CRT lost odd core")
    return c,B*m


def bind_triple(kind,r,s,t,j=0,eps=1):
    integer(j)
    c,P=triple_core_cylinder(kind,r,s,t,eps)
    v=c+P*j
    if kind=="ABA":
        p=pair_from_core("AB",r,s,v,1)
        w=p.diagram.then(WordDiagram((1,)*t)).bind(p.source)
    else:
        p=pair_from_core("BA",r,s,v)
        w=p.diagram.then(WordDiagram((2,)*t)).bind(p.source)
    if not all(b.complete for b in blocks(w)):
        raise AssertionError("CRT triple not maximal")
    return w


@dataclass(frozen=True)
class Affine:
    slope:Q
    shift:Q

    def __post_init__(self):
        if not isinstance(self.slope,(Q,int)) or not isinstance(self.shift,(Q,int)) or self.slope==0:
            raise ValueError("nondegenerate rational affine map")
        object.__setattr__(self,"slope",Q(self.slope))
        object.__setattr__(self,"shift",Q(self.shift))

    def __call__(self,x):
        return self.slope*x+self.shift

    def compose(self,other):
        """self after other."""
        return Affine(self.slope*other.slope,self.slope*other.shift+self.shift)

    def inverse(self):
        return Affine(1/self.slope,-self.shift/self.slope)

    def mod(self,M):
        if any(gcd(v.denominator,M)!=1 for v in (self.slope,self.shift)):
            raise ValueError("unpaid affine denominator")
        return tuple(v.numerator*pow(v.denominator,-1,M)%M for v in (self.slope,self.shift))


R=Affine(4,1)
B=Affine(Q(3,4),Q(1,4))
TRANSLATE=Affine(1,1)


def branch(a):
    integer(a,1)
    return Affine(Q(3,2**a),Q(1,2**a))


def commutator(a=2):
    f=branch(a)
    return R.compose(f).compose(R.inverse()).compose(f.inverse())


def lawful_boundary(x):
    """Actual source-paired histories plus two inverse-even arrows.

    Endpoints are 4y+1 and 4y, not two odd outputs of the same word.
    """
    odd(x)
    a=next_exponent(x)
    w=WordDiagram((a,)).bind(x)
    y=w.states[-1]
    sibling=4*x+1
    w2=WordDiagram((a+2,)).bind(sibling)
    if w2.states[-1]!=y or commutator(a)!=TRANSLATE:
        raise AssertionError("regated comparison")
    if (R.compose(branch(a))(x),branch(a).compose(R)(x))!=(4*y+1,4*y):
        raise AssertionError("formal boundary mismatch")
    # 4y -> 2y -> y in the shortened integer map.
    return {"source":x,"a":a,"y":y,"sibling":sibling,"sibling_a":a+2,
            "odd_endpoint":4*y+1,"even_endpoint":4*y,
            "even_forward":(4*y,2*y,y),"difference":1}


def affine_group(M):
    """Enumerate finite formal group for small paid good-prime bank."""
    integer(M,5)
    if gcd(M,6)!=1:
        raise ValueError("modulus must be prime to six")
    gens=(R.mod(M),B.mod(M))
    seen={(1,0)}
    stack=[(1,0)]
    while stack:
        a,b=stack.pop()
        for c,d in gens:
            g=(c*a%M,(c*b+d)%M)
            if g not in seen:
                seen.add(g)
                stack.append(g)
    return frozenset(seen)


def seven_group_formula(j):
    integer(j,1)
    M=7**j
    return {"modulus":M,"R_order":3*7**(j-1),"B_order":2*7**(j-1),
            "commutator_order":M,"group_order":6*7**(2*j-1)}


def block_lanes(world):
    N=len(world.diagram.word)
    lanes={key:[0]*N for key in ("kind","length","extra","complete")}
    for b in blocks(world):
        lanes["kind"][b.start]=b.kind
        lanes["length"][b.start]=b.length
        lanes["extra"][b.start]=b.a-3 if b.kind==3 else 0
        lanes["complete"][b.start]=int(b.complete)
    return {key:tuple(t) for key,t in lanes.items()}


def decode_blocks(source,N,V,M,kind,length,extra,complete):
    """Read full history from four sparse, microstep-indexed integer lanes."""
    odd(source)
    integer(N)
    integer(V)
    integer(M,5)
    if V<N or (N==0 and V!=0) or M<=max(N,max(0,V-N-2)):
        raise ValueError("unpaid block range or impossible ranks")
    lanes={"kind":kind,"length":length,"extra":extra,"complete":complete}
    if any(type(t) is not tuple or len(t)!=N for t in lanes.values()):
        raise ValueError("incomplete block lanes")
    if any(type(x) is not int or not 0<=x<M for t in lanes.values() for x in t):
        raise ValueError("noncanonical block residue")
    i=0
    word=[]
    while i<N:
        k,l,e,c=kind[i],length[i],extra[i],complete[i]
        if k not in (1,2,3) or not 1<=l<=N-i or c not in (0,1):
            raise ValueError("invalid staircase header")
        if (k==3 and (l!=1 or c!=1)) or (k!=3 and e!=0):
            raise ValueError("invalid discharge or staircase")
        if any(any(t[i+1:i+l]) for t in lanes.values()):
            raise ValueError("interior record not zero")
        word.extend([k if k<3 else 3+e]*l)
        i+=l
    if sum(word)!=V:
        raise ValueError("clock mismatch")
    w=WordDiagram(tuple(word)).bind(source)
    if block_lanes(w)!=lanes:
        raise ValueError("noncanonical block partition")
    return w


def paid_staircases(world,context,bank,epoch,order):
    """Native Gamma/Talisman at the actual microstep clock; all carries retained."""
    if not isinstance(world,Worldline) or not isinstance(context,Context) or not isinstance(bank,Bank) or type(order) is not int:
        raise ValueError("native context, world, bank and shape required")
    integer(epoch)
    if epoch<bank.epoch:
        raise ValueError("unpaid epoch")
    raw=block_lanes(world)
    raw={k:t for k,t in raw.items() if t}
    raw.update({"states":world.states,"carries":world.carries,
                "ticks":tuple(B0.bit_length()-1 for A,B0,C in world.diagram.prefixes),
                "center_plus":tuple(C+A-B0 for A,B0,C in world.diagram.prefixes),
                "center_minus":tuple(C-A+B0 for A,B0,C in world.diagram.prefixes),
                "root":tuple(int(x==1) for x in world.states),
                "depth_plus":tuple(valuation(x-1,2) if x!=1 else 0 for x in world.states),
                "depth_minus":tuple(valuation(x+1,2) for x in world.states)})
    n=len(world.diagram.word)
    V=sum(world.diagram.word)
    if n:
        raw.update({"exponent":world.diagram.word,
                    "regated_exponent":tuple(a+2 for a in world.diagram.word),
                    "odd_lift":tuple(4*y+1 for y in world.states[1:]),
                    "even_lift":tuple(4*y for y in world.states[1:]),
                    "sibling":tuple(4*x+1 for x in world.states[:-1])})
    M=bank.modulus
    dressed={k:tuple(map(int,gamma(t,order,16))) for k,t in raw.items()}
    reports={k:paid_read(bank,epoch,t) for k,t in dressed.items()}
    read={k:gamma_port(tuple(bank.sew(r) for r in t),-order,M) for k,t in reports.items()}
    if read!={k:tuple(v%M for v in t) for k,t in raw.items()}:
        raise AssertionError("native staircase readback")
    for i,(H,P,C) in enumerate(world.diagram.prefixes):
        if ((P*read["states"][i]-H*world.source-read["carries"][i])%M or
            (read["center_plus"][i]-read["carries"][i]-H+P)%M or
            (read["center_minus"][i]-read["carries"][i]+H-P)%M or
            (read["ticks"][i]-(P.bit_length()-1))%M):
            raise AssertionError("paid original-source carry residual")
    for i,a in enumerate(world.diagram.word):
        x,y=read["states"][i:i+2]
        A0,B0,C0=world.diagram.prefixes[i]
        if ((2**a*y-3*x-1)%M or
            (2**(a+2)*y-3*read["sibling"][i]-1)%M or
            (read["odd_lift"][i]-read["even_lift"][i]-1)%M or
            (read["center_plus"][i+1]-3*read["center_plus"][i]-B0*(4-2**a))%M or
            (read["center_minus"][i+1]-3*read["center_minus"][i]-B0*(2**a-2))%M):
            raise AssertionError("paid bipolar or seam residual")
    decoded=None
    if M>max(n,max(0,V-n-2)):
        decoded=decode_blocks(world.source,n,V,M,*(read.get(k,()) for k in ("kind","length","extra","complete")))
        if decoded!=world:
            raise AssertionError("four-lane staircase reconstruction")
    return {"context":context,"source":world.source,"n":n,"ticks":V,"epoch":epoch,
            "order":order,"modulus":M,"raw":raw,"dressed":dressed,"reports":reports,
            "recovered":read,"decoded":decoded}


def slope_group(M):
    """Common slope subgroup without materializing the full affine group."""
    integer(M,5)
    if gcd(M,6)!=1:
        raise ValueError("good-prime bank required")
    seen={1}
    todo=[1]
    while todo:
        a=todo.pop()
        for b in (3,4):
            c=a*b%M
            if c not in seen:
                seen.add(c)
                todo.append(c)
    return frozenset(seen)


def first_subcritical(r):
    """Least s>=1 with (3/2)^r (3/4)^s<1, exact integer comparisons."""
    integer(r,1)
    s=1
    while 3**(r+s)>=2**(r+2*s):
        s+=1
    return s


def paid_commutator(a,bank,epoch,order):
    """Formal affine seam clock, separate from performed Collatz time."""
    from math import lcm
    if not isinstance(bank,Bank) or type(order) is not int:
        raise ValueError("native bank and integral shape required")
    f=branch(a)
    maps=[Affine(1,0)]
    for g in (f.inverse(),R.inverse(),f,R):
        maps.append(g.compose(maps[-1]))
    if maps[-1]!=TRANSLATE:
        raise AssertionError("exact seam commutator")
    denominators=tuple(lcm(g.slope.denominator,g.shift.denominator) for g in maps)
    raw={"den":denominators,
         "slope_num":tuple(int(d*g.slope) for d,g in zip(denominators,maps)),
         "shift_num":tuple(int(d*g.shift) for d,g in zip(denominators,maps))}
    M=bank.modulus
    dressed={k:tuple(map(int,gamma(t,order,16))) for k,t in raw.items()}
    reports={k:paid_read(bank,epoch,t) for k,t in dressed.items()}
    read={k:gamma_port(tuple(bank.sew(r) for r in t),-order,M) for k,t in reports.items()}
    if read!={k:tuple(v%M for v in t) for k,t in raw.items()}:
        raise AssertionError("formal seam paid replay")
    out=tuple((u*pow(d,-1,M)%M,v*pow(d,-1,M)%M)
              for d,u,v in zip(read["den"],read["slope_num"],read["shift_num"]))
    if out!=tuple(g.mod(M) for g in maps) or out[-1]!=(1,1):
        raise AssertionError("formal paid commutator residual")
    return {"clock":"formal affine word, NOT actual chronological Collatz",
            "a":a,"epoch":epoch,"order":order,"raw":raw,"dressed":dressed,
            "reports":reports,"recovered":read,"affine_mod":out}
