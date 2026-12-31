"""Native Collatz Riemann--Zappa horizon crossings; exact marked ledgers.

Direct child of arithmetic evaporation. RZ is a read-only sister; the
finite character identity is independently implemented in both places.
No infinite orbit, measure-to-point or termination oracle.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
spec = spec_from_file_location("rhb_native_evaporation",
    ROOT / "research/2026-12-28/principia_evaporationis_arithmeticae/evaporation.py")
EA = module_from_spec(spec)
sys.modules[spec.name] = EA
spec.loader.exec_module(EA)
PP = EA.PP
from observational_succ.ascensio_observers import gamma, first_birth, masked_family


def vp(x, p):
    """None is the exact zero operand, not a finite unresolved aperture."""
    if type(x) is not int or p not in (2,3):
        raise ValueError("signed integer at binary or ternary place")
    if x == 0: return None
    x = abs(x)
    if p == 2:return (x & -x).bit_length()-1
    v = 0
    while x % 3 == 0:
        x //= 3;v += 1
    return v


def odd(x):
    if type(x) is not int or x < 1 or x%2 != 1:
        raise ValueError("positive odd source")
    return x


def shells(delta, p, depth):
    """Character shell of exact conductor p**j, from the neutral pair current."""
    if type(depth) is not int or depth < 0 or p not in (2,3) or type(delta) is not int:
        raise ValueError("finite aperture")
    v = vp(delta,p)
    out=[]
    for j in range(1,depth+1):
        q=p**(j-1)
        out.append(q*((p-1) if v is None or j<=v else -1 if j==v+1 else 0))
    assert sum(out)==p**depth*int(delta%p**depth==0)-1
    return tuple(out)


def temporal_current(before, after, p, depth):
    """Temporal change of normalized collision mass at each common aperture."""
    a,b=shells(before,p,depth),shells(after,p,depth)
    return gamma(tuple(y-x for x,y in zip(a,b)),1,1) if depth else ()


@dataclass(frozen=True)
class Crossing:
    x: int
    y: int
    left: dict
    right: dict
    X: int
    Y: int
    delta: int
    next_delta: int
    common_rank: int
    carry: int
    correction: F                   # exactly zero only for genuine merger
    binary: int
    ternary: int
    next_binary: int | None
    next_ternary: int | None
    ternary_lte: int | None
    binary_recharge: int | None
    ternary_loss: int | None

    @property
    def switched(self):return self.left["a"]!=self.right["a"]
    @property
    def merged(self):return self.next_delta==0

    def aperture(self, b, t):
        return dict(binary=temporal_current(self.delta,self.next_delta,2,b),
                    ternary=temporal_current(self.delta,self.next_delta,3,t),
                    before2=shells(self.delta,2,b),after2=shells(self.next_delta,2,b),
                    before3=shells(self.delta,3,t),after3=shells(self.next_delta,3,t))


def crossing(x,y):
    """Actual pair of PP arrows, not a comparison of invented branches."""
    x,y=odd(x),odd(y)
    if x==y:raise ValueError("pair already merged; preserve stopping mark")
    l,r=PP.turn((x-1)//2),PP.turn((y-1)//2)
    a,b=l["a"],r["a"]
    X,Y=2*l["end"]+1,2*r["end"]+1
    delta,delta1=x-y,X-Y;c=min(a,b)
    K=(2**b-2**c)*Y-(2**a-2**c)*X
    assert 2**c*delta1==3*delta+K
    R=F(3*delta+K,3*delta)
    u,v=vp(delta,2),vp(delta,3)
    U,V=vp(delta1,2),vp(delta1,3)
    k3=None
    if a==b:
        assert K==0 and R==1 and U==u-a and V==v+1
        r2=r3=0
    else:
        assert u==c and K and vp(K,2)==c
        gap=abs(a-b)
        k3=0 if gap%2 else 1+vp(gap//2,3)
        assert vp(K,3)==k3
        if delta1:
            if v+1!=k3:assert V==min(v+1,k3)
            else:assert V>=k3
            r2=U;r3=v+1-V
        else:
            assert v+1==k3
            r2=r3=None
    if delta1:
        assert vp(R.numerator,2)-vp(R.denominator,2)==r2
        assert vp(R.numerator,3)-vp(R.denominator,3)==-r3
    else:
        assert R==0 and a!=b
    return Crossing(x,y,l,r,X,Y,delta,delta1,c,K,R,u,v,U,V,k3,r2,r3)


@dataclass(frozen=True)
class PairTape:
    source: int
    rival: int
    lag: int | None
    left_frames: tuple
    right_frames: tuple
    left_rows: tuple
    right_rows: tuple
    chronological_frames: tuple | None
    chronological_rows: tuple | None
    steps: tuple
    stopped: int | None
    C_delta: tuple
    B_delta: tuple
    C_impulse_delta: tuple
    B_impulse_delta: tuple
    rank_sum: int
    recharge2: int
    signed_loss3: int
    positive_loss3: int
    negative_loss3: int
    correction_product: F
    prefix_nonmerge: int

    @property
    def correction_height(self):
        return max(abs(self.correction_product.numerator),self.correction_product.denominator)


def _tape(x,y,n,lag=None,full=None,full_rows=None):
    if type(n) is not int or n<0:raise ValueError("finite cut")
    x,y=odd(x),odd(y)
    l,lr=EA.history((x-1)//2,n)
    r,rr=EA.history((y-1)//2,n)
    if full is not None:
        assert lag is not None and len(full)==n+lag+1
        assert full_rows is not None and len(full_rows)==n+lag
        anchor=full[lag]
        for i,(a,b) in enumerate(zip(l,r)):
            c=full[i+lag]
            assert a==full[i] and b.x==c.x
            assert c.word.P==anchor.word.P*b.word.P
            assert c.word.H==anchor.word.H*b.word.H
            assert c.word.C==b.word.H*anchor.word.C+anchor.word.P*b.word.C
            assert c.B==b.word.H*anchor.B+anchor.word.P*b.B
    # Both distinct Gamma lanes, including the origin/entry.  No quotient
    # comparison can be substituted for their full signed carry.
    ci=tuple(a.c_impulse-b.c_impulse for a,b in zip(l,r))
    bi=tuple(a.b_impulse-b.b_impulse for a,b in zip(l,r))
    C=gamma(ci,1,3);B=gamma(bi,1,3)
    assert gamma(C,-1,3)==ci and gamma(B,-1,3)==bi
    for a,b,c,d in zip(l,r,C,B):
        assert c==a.word.C-b.word.C and d==a.B-b.B
        assert a.word.H==b.word.H
        assert a.word.P*a.x-b.word.P*b.x==a.word.H*(x-y)+c
        assert a.word.P*a.live-b.word.P*b.live==a.word.H*((x-y)//2)+d
    stop=0 if x==y else None
    s=[]
    for j in range(n):
        if stop is not None:break
        e=crossing(l[j].x,r[j].x)
        assert (e.X,e.Y)==(l[j+1].x,r[j+1].x)
        s.append(e)
        if e.merged:stop=j+1
    live=[e for e in s if not e.merged]
    N=len(live);R=prod((e.correction for e in live),start=F(1))
    Cn=sum(e.common_rank for e in live)
    R2=sum(e.binary_recharge for e in live)
    D3=sum(e.ternary_loss for e in live)
    P3=sum(max(0,e.ternary_loss) for e in live)
    N3=sum(max(0,-e.ternary_loss) for e in live)
    assert D3==P3-N3
    # Positive/negative corrections stay distinct through Gamma.
    for vals,total in [(tuple(e.binary_recharge for e in live),R2),
                       (tuple(max(0,e.ternary_loss) for e in live),P3),
                       (tuple(max(0,-e.ternary_loss) for e in live),N3)]:
        if vals:
            g=gamma(vals,1,1)
            assert g[-1]==total and gamma(g,-1,1)==vals
    if x!=y:
        u,v=vp(x-y,2),vp(x-y,3)
        delta=l[N].x-r[N].x
        U,V=vp(delta,2),vp(delta,3)
        assert U is not None and V is not None
        assert U==u-Cn+R2 and V==v+N-D3
        assert F(delta,x-y)==F(3**N,2**Cn)*R
        assert vp(R.numerator,2)-vp(R.denominator,2)==R2
        assert vp(R.numerator,3)-vp(R.denominator,3)==-D3
        # Strict exact height inequality (no log/floating numerical certificate).
        assert F((max(x,y)+1))*F(3)**D3 > 3**v*2**(N+U)
        assert R2>=N-u+U
        # Sharper cancellation: use the actual endpoint of the larger state,
        # not a separate uncorrelated bound for the slope and the height.
        A,B0=l[N],r[N]
        f=A if A.x>=B0.x else B0
        assert 2**Cn <= f.word.P
        assert 2**Cn*abs(delta) < f.word.H*f.x0*f.correction
        assert 2**(R2+u) <= 4**N*max(x,y)
    return PairTape(x,y,lag,l,r,lr,rr,full,full_rows,tuple(s),stop,
                    tuple(C),tuple(B),ci,bi,Cn,R2,D3,P3,N3,R,N)


def comparison(x,y,n):
    """Two marked, separately realized finite source controls."""
    return _tape(x,y,n)


def self_lag(x,h,n):
    """Two suffix presentations of ONE marked source at absolute lag h."""
    x=odd(x)
    if type(h) is not int or h<1 or type(n) is not int or n<0:
        raise ValueError("positive lag and finite cut")
    full,rows=EA.history((x-1)//2,n+h)
    return _tape(x,full[h].x,n,lag=h,full=full,full_rows=rows)


def shared_prefix(tape):
    """Binary reserve is consumed exactly up to the first unequal letter."""
    if tape.source==tape.rival:raise ValueError("no distinct source pair")
    u=vp(tape.source-tape.rival,2)
    rank=0;turns=0
    for e in tape.steps:
        if e.switched:
            assert rank+e.common_rank==u
            return dict(turns=turns,rank=rank,crossing_rank=e.common_rank,initial=u,
                        resolved=True,step=e)
        rank+=e.common_rank;turns+=1
        assert rank<u
    return dict(turns=turns,rank=rank,crossing_rank=None,initial=u,
                resolved=False,step=None)


def dirichlet(tape,s=0,*,channel="binary"):
    """Exact finite stopped Dirichlet polynomial at integral time exponent."""
    if type(s) is not int or channel not in ("binary","ternary","ternary_positive"):
        raise ValueError("exact integer exponent and declared channel")
    out=F(0)
    for j,e in enumerate(tape.steps,1):
        if e.merged:break
        w=e.binary_recharge if channel=="binary" else e.ternary_loss
        if channel=="ternary_positive":w=max(0,w)
        out+=w*F(j)**(-s)
    return out


def repeated_block(x,labels,repeats):
    """Actual consecutive block repeats; return exact fixed-return reserve."""
    x=odd(x);labels=tuple(labels)
    if not labels or type(repeats) is not int or repeats<1:
        raise ValueError("nonempty repeated word")
    w=PP.word(labels);h=w.n;P,H,C=w.P,w.H,w.C
    f,_=EA.history((x-1)//2,h*repeats)
    if f[-1].word.labels!=labels*repeats:raise ValueError("not a performed repeated block")
    D=P-H;E=D*x-C
    out=tuple(D*f[k*h].x-C for k in range(repeats+1))
    assert all(P*b==H*a for a,b in zip(out,out[1:]))
    if E:
        assert vp(E,2)>=repeats*w.V+1
        assert vp(out[-1],3)==vp(E,3)+repeats*h
    else:
        assert all(z==0 for z in out)
    return dict(word=w,repeats=repeats,D=D,E=E,reserves=out,
                cut=vp(E,2),cycle=E==0,frames=f)


def paid_aperture(e, binary_depth, ternary_depth, epoch):
    """Historical TL odd read, EXTERNAL binary read, same realized pair.

    With a finite all-zero residue report return a censored depth, not
    an infinite valuation. A separate authenticated raw mark proves merger.
    """
    if e!=crossing(e.x,e.y):raise ValueError("altered marked crossing")
    if (any(type(t) is not int or t<0 for t in (binary_depth,ternary_depth,epoch))
            or (ternary_depth and epoch<first_birth(3,ternary_depth))):
        raise ValueError("unpaid aperture")
    operands={"left":e.x,"right":e.y,"next_left":e.X,"next_right":e.Y,
              "delta":e.delta,"next_delta":e.next_delta,"switch_carry":e.carry}
    q2,q3=2**binary_depth,3**ternary_depth
    binary={k:z%q2 for k,z in operands.items()}
    if ternary_depth:
        family=masked_family(epoch,((3,ternary_depth),),operands)
        ternary={k:int(t[0]*q3) for (k,z),t in family.rows}
        assert ternary=={k:z%q3 for k,z in operands.items()}
        context=family.context
    else:
        ternary={k:0 for k in operands};context=None
    assert ternary["delta"]==(ternary["left"]-ternary["right"])%q3
    assert ternary["next_delta"]==(ternary["next_left"]-ternary["next_right"])%q3
    assert (2**e.common_rank*ternary["next_delta"]-3*ternary["delta"]-ternary["switch_carry"])%q3==0
    assert (2**e.common_rank*binary["next_delta"]-3*binary["delta"]-binary["switch_carry"])%q2==0
    a=e.aperture(binary_depth,ternary_depth)
    assert a["before2"]==shells(binary["delta"],2,binary_depth)
    assert a["after2"]==shells(binary["next_delta"],2,binary_depth)
    assert a["before3"]==shells(ternary["delta"],3,ternary_depth)
    assert a["after3"]==shells(ternary["next_delta"],3,ternary_depth)
    def resolve(z,p,cap):
        k=vp(z,p)
        return dict(depth=cap if k is None else k,censored=k is None)
    return dict(binary=binary,ternary=ternary,context=context,epoch=epoch,
                binary_external=True,aperture=a,
                before2=resolve(binary["delta"],2,binary_depth),
                after2=resolve(binary["next_delta"],2,binary_depth),
                before3=resolve(ternary["delta"],3,ternary_depth),
                after3=resolve(ternary["next_delta"],3,ternary_depth),
                authenticated_merger=e.merged)
