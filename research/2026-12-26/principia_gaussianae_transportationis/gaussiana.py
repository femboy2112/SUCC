"""Exact ramified, split-norm, Gauss and chronological carry transport."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("gaussiana_totient",
    HERE.parent/"principia_totientis_signatae/totient.py")
TS=importlib.util.module_from_spec(sp)
sys.modules[sp.name]=TS
sp.loader.exec_module(TS)
PP,LC,DB,GC=TS.PP,TS.LC,TS.DB,TS.GC

# Q(i,omega), basis 1,i,omega,i*omega; i^2=-1, omega^2=-1-omega.
# Independent basis from PCC's powers of zeta_12.
ZERO=(0,0,0,0);ONE=(1,0,0,0);II=(0,1,0,0);W=(0,0,1,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,k):return tuple(x*k for x in a)
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):
    out=[0]*4
    for k,u in enumerate(a):
        for l,v in enumerate(b):
            r=k%2+l%2;s=k//2+l//2
            coef=u*v*(-1 if r==2 else 1);r%=2
            for t,c in (((0,-1),(1,-1)) if s==2 else ((s,1),)):
                out[r+2*t]+=c*coef
    return tuple(out)
def power(a,n):
    if type(n) is not int or n<0:raise ValueError("nonnegative exponent")
    z=ONE
    while n:
        if n%2:z=mul(z,a)
        a=mul(a,a);n//=2
    return z
def conj(a):
    # Simultaneous complex conjugation i->-i, omega->omega^2.
    u,v,w,z=a
    return (u-w,-v+z,-w,z)
def real(a):
    if a[1:]!=(0,0,0):raise ValueError("not a rational scalar")
    return a[0]
def inverse_clock(a):
    norm=real(mul(a,conj(a)))
    if norm==0:raise ValueError("zero norm clock")
    return scale(conj(a),F(1,norm))
ALPHA=add(ONE,II);BETA=sub(ONE,W);ZETA=scale(mul(II,W),-1)

@dataclass(frozen=True)
class Mark:
    V:int=0
    n:int=0
    C:int=0
    def __post_init__(self):
        if not all(type(x) is int for x in (self.V,self.n,self.C)) or not 0<=self.n<=self.V:
            raise ValueError("nonnegative count, legal exponent budget")
    @property
    def P(self):return 2**self.V
    @property
    def H(self):return 3**self.n
    @property
    def F0(self):return self.H+self.C-self.P
    def then(self,other):
        return Mark(self.V+other.V,self.n+other.n,other.H*self.C+self.P*other.C)
    def affine(self):
        return F(self.H,self.P),F(self.C,self.P)
    def chart(self):return TS.Chart.of(self.P,self.H,self.C)
    def on(self,x):return F(self.H*x+self.C,self.P)
    def gauss(self):
        # M = diag(H,P)/sqrt(PH) * upper-unipotent(C/H).
        # Store exact numerator matrix and squared normalization, no roundoff.
        return dict(diagonal=(self.H,self.P),norm2=self.P*self.H,
                    shear=F(self.C,self.H),root_shear=F(self.F0,self.H),
                    fixed=F(self.C,self.P-self.H) if self.P!=self.H else None)
    @classmethod
    def step(cls,a):
        if type(a) is not int or a<1:raise ValueError("positive exponent")
        return cls(a,1,1)

def mark(labels):
    w=Mark()
    for a in labels:w=w.then(Mark.step(a))
    return w

def v2(x):
    if x<=0:raise ValueError("positive valuation argument")
    return (x&-x).bit_length()-1

def decode(m):
    """Recover full exact valuation order from primitive (P,H,C), or reject."""
    if m.n==0:
        if m!=Mark():raise ValueError("invalid empty word")
        return ()
    C=m.C;budget=m.V;labels=[]
    for n in range(m.n,1,-1):
        d=C-3**(n-1)
        if d<=0:raise ValueError("invalid carry")
        a=v2(d)
        if a<1 or budget-a<n-1:raise ValueError("invalid valuation budget")
        labels.append(a);budget-=a;C=d>>a
    if C!=1 or budget<1:raise ValueError("invalid final carry")
    labels.append(budget)
    if mark(labels)!=m:raise ValueError("invalid mark")
    return tuple(labels)

def ramified(m):
    """Exact clock norms, full unwrapped counts, split norm and Bloch sphere."""
    g=power(ALPHA,m.V);e=power(BETA,m.n)
    P,H=m.P,m.H
    assert mul(g,conj(g))==scale(ONE,P)
    assert mul(e,conj(e))==scale(ONE,H)
    assert mul(power(scale(II,-1),m.V),power(g,2))==scale(ONE,P)
    assert mul(power(scale(power(W,2),-1),m.n),power(e,2))==scale(ONE,H)
    # W = g*conj(e), W/conj(W)=zeta^(3V+2n) (squared phase).
    cross=mul(g,conj(e));direct=mul(g,e)
    assert mul(cross,conj(cross))==scale(ONE,P*H)
    assert mul(power(ZETA,(3*m.V+2*m.n)%12),conj(cross))==cross
    assert mul(power(ZETA,(3*m.V-2*m.n)%12),conj(direct))==direct
    u,v=F(P+H,2),F(P-H,2)
    b=F(P-H,P+H);xi=scale(cross,F(2,P+H))
    assert u*u-v*v==P*H
    assert add(scale(ONE,b*b),mul(xi,conj(xi)))==ONE
    return dict(g=g,e=e,cross=cross,direct=direct,split=(u,v),b=b,xi=xi,
                P=P,H=H,phase24_cross=(3*m.V+2*m.n)%24,
                phase24_product=(3*m.V-2*m.n)%24,
                phase12_cross=(3*m.V+2*m.n)%12,gauss=m.gauss())

def swap_delta(a,b,prefix=(),suffix=()):
    """C(a,b)-C(b,a), with the complete common exterior transport."""
    x=mark(tuple(prefix)+(a,b)+tuple(suffix))
    y=mark(tuple(prefix)+(b,a)+tuple(suffix))
    d=mark(prefix).P*mark(suffix).H*(2**a-2**b)
    assert (x.P,x.H)==(y.P,y.H) and x.C-y.C==d
    return d

def extremes(V,n):
    """Inherited CC extremes; reconstruct extremizing words and exact bounds."""
    if n==0:
        if V:raise ValueError("invalid empty")
        return 0,0
    if not 1<=n<=V:raise ValueError("valuation budget")
    lo=mark((1,)*(n-1)+(V-n+1,)).C
    hi=mark((V-n+1,)+(1,)*(n-1)).C
    assert (lo,hi)==DB.CC.extremes(n,V)
    assert 0<lo<=hi and 2*hi<2**V*3**n
    return lo,hi

def crt(a,p,b,h):
    return (a+p*((b-a)*pow(p,-1,h)%h))%(p*h) if h>1 else a%p

def recover_carry(V,n,r2,r3):
    m=Mark(V,n,0)
    lo,hi=extremes(V,n)
    C=crt(r2,m.P,r3,m.H)
    if not lo<=C<=hi:raise ValueError("outside carry interval")
    m=Mark(V,n,C);decode(m)
    return m

def address(m):
    labels=decode(m)
    w=PP.word(labels)
    assert w.C==m.C and w.P==m.P and w.H==m.H
    x,y=2*w.U+1,2*w.W+1
    # Binary cylinder encoded mod 2P, and both residues modulo P,H determine C.
    assert (m.P-m.H*x-m.C)%(2*m.P)==0
    assert (m.P*y-m.C)%m.H==0
    assert recover_carry(m.V,m.n,(-m.H*x)%m.P,(m.P*y)%m.H)==m
    return dict(U=w.U,W=w.W,x=x,y=y,word=w)

def cycle(m):
    """Exact closure test for a nonempty formal valuation word, no stopping oracle."""
    if not m.n:raise ValueError("empty word")
    labels=decode(m)
    den=m.P-m.H
    if den<=0:return dict(candidate=None,denominator=None,cycle=False)
    x=F(m.C,den)
    # Rational fixed point denominators preserved under legal-form cyclic rotation.
    shifted=mark(labels[1:]+labels[:1])
    assert 2**labels[0]*shifted.C==3*m.C+den
    assert gcd(m.C,den)==gcd(shifted.C,den)
    if x.denominator!=1:return dict(candidate=x,denominator=x.denominator,cycle=False)
    assert x>0 and x.numerator%2==1 and x.numerator%3
    w=PP.word(labels);q,r=divmod((x.numerator-1)//2-w.U,m.P)
    assert r==0 and q>=0 and w.replay(q)==w.source(q)
    return dict(candidate=x,denominator=1,cycle=True,root=x==1)

def rooted_stabilizer(m):
    a=decode(m)
    result=m.F0==0
    assert result==all(v==2 for v in a)
    return result

def native_port(m,source):
    """Direct native word aperture, ramified exponents V,n retained.
    Requires supplied genuine Talisman conductor divisible by 3^n.
    """
    if not m.n:return dict(decoded=0)
    lo,hi=extremes(m.V,m.n)
    r=DB.masked_seam(m.C,hi,source,m.H,m.V)
    assert r["modulus"]==m.P*m.H and r["decoded"]==m.C
    assert recover_carry(m.V,m.n,r["binary"],r["odd"])==m
    return r

def gauge(m,r,vector):
    """B_i = diag(e_i,g_i) [[H_i,C_i],[0,P_i]], over Q(i,omega)."""
    a,b=vector
    return mul(r["e"],add(scale(a,m.H),scale(b,m.C))),mul(r["g"],scale(b,m.P))
def ungauge(m,r,vector):
    a,b=vector
    y=scale(mul(b,inverse_clock(r["g"])),F(1,m.P))
    x=scale(sub(mul(a,inverse_clock(r["e"])),scale(y,m.C)),F(1,m.H))
    return x,y

def vector_gamma(s,q,vs):
    lanes=[[v[i][j] for v in vs] for i in range(2) for j in range(4)]
    out=[GC.apply(s,F(q),v) for v in lanes]
    return [tuple(tuple(out[4*i+j][k] for j in range(4)) for i in range(2))
            for k in range(len(vs))]
def covariant_gamma(marks,lifts,vs,s,q,check=True):
    """Exact finite (I-q L)^(-s), L_i=B_i B_{i-1}^{-1} shift.
    Uses actual inherited GC on all 8 undressed lanes.
    """
    if not len(marks)==len(lifts)==len(vs) or not vs:raise ValueError("finite matching tape")
    raw=[ungauge(m,r,v) for m,r,v in zip(marks,lifts,vs)]
    filtered=vector_gamma(s,q,raw)
    out=[gauge(m,r,v) for m,r,v in zip(marks,lifts,filtered)]
    if check:
        # Independent explicit transported-lag sum (not GC.apply).
        weights=[c*F(q)**i for i,c in enumerate(GC.coefficients(s,len(vs)))]
        for i,(m,r) in enumerate(zip(marks,lifts)):
            v=(ZERO,ZERO)
            for j in range(i+1):
                t=gauge(m,r,ungauge(marks[j],lifts[j],vs[j]))
                v=tuple(add(a,scale(b,weights[i-j])) for a,b in zip(v,t))
            assert v==out[i]
    return out

def history(x,n,s=F(1,2),q=F(1,3),covariance=True):
    h=TS.history(x,n,s,q)
    marks=[Mark()];rs=[ramified(marks[0])]
    for a,row in zip(h["labels"],h["rows"]):
        m=marks[-1].then(Mark.step(a));w=row["word"]
        assert (m.P,m.H,m.C)==(w.P,w.H,w.C)
        assert decode(m)==w.labels and m.chart()==TS.word_chart(w)
        marks.append(m);rs.append(ramified(m))
    raw=dict(F0=[m.F0 for m in marks],
             shear=[F(m.C,m.H) for m in marks],
             root_shear=[F(m.F0,m.H) for m in marks])
    for key in ("g","e","cross","direct"):
        for j in range(4):raw[key+str(j)]=[r[key][j] for r in rs]
    # Divide by the ternary diagonal: exact additive Gauss/shear cocycles.
    u=[F(m.C,m.H) for m in marks];rho=[F(m.P,m.H) for m in marks]
    g=[F(0)]+[r/3 for r in rho[:-1]]
    kicks=[F(0)]+[r*F(4-2**a,3) for r,a in zip(rho,h["labels"])]
    assert GC.apply(1,F(1),g)==u
    assert GC.apply(1,F(1),kicks)==raw["root_shear"]
    assert all(F(x-1)+k==F(m.P,m.H)*(y-1)
               for k,m,y in zip(raw["root_shear"],marks,h["x"]))
    filtered={k:GC.apply(s,F(q),v) for k,v in raw.items()}
    assert all(GC.apply(-F(s),F(q),v)==raw[k] for k,v in filtered.items())
    for m,y,R in zip(marks,h["x"],h["R"]):
        assert m.P*(y-1)==m.H*(x-1)+m.F0==R
    vectors=None;transported=None
    if covariance:
        # Independent varying signal, with an explicit carried origin.
        signal=[(scale(ONE,y-1),scale(ONE,m.C+1)) for m,y in zip(marks,h["x"])]
        vectors=[gauge(m,r,v) for m,r,v in zip(marks,rs,signal)]
        transported=covariant_gamma(marks,rs,vectors,s,q)
        assert covariant_gamma(marks,rs,transported,-F(s),q)==vectors
    return dict(history=h,marks=marks,lifts=rs,raw=raw,filtered=filtered,
                vectors=vectors,transported=transported)

def sew(sources,terminal,s=F(1,2),q=F(1,3)):
    """PCC seam current adapted to one accelerated turn, including cancellation."""
    sources=list(sources)
    if not sources or any(type(x) is not int or x<=0 or x%2!=1 for x in sources+[terminal]):
        raise ValueError("positive odd supplied points")
    M=Mark();J=[0];delta=[];bounds=[0];terms=[];marks=[M]
    for x,z in zip(sources,sources[1:]+[terminal]):
        y,a=LC.literal(x);M=M.then(Mark.step(a));d=z-y
        terms=[3*t for t in terms]+[M.P*d]
        J.append(3*J[-1]+M.P*d);delta.append(d);marks.append(M)
        bounds.append(sum(abs(t) for t in terms))
        assert J[-1]==M.P*z-M.H*sources[0]-M.C==sum(terms)
    impulse=[0]+[m.P*d for m,d in zip(marks[1:],delta)]
    assert GC.apply(1,F(3),impulse)==J
    out=GC.apply(s,F(q),J)
    assert GC.apply(-F(s),F(q),out)==J
    return dict(marks=marks,J=J,delta=delta,bounds=bounds,filtered=out,
                faithful=not any(delta),energy=sum(j*j for j in J))


def compositions(V,n):
    if n==1:
        if V>=1:yield (V,)
        return
    for a in range(1,V-n+2):
        for tail in compositions(V-a,n-1):yield (a,)+tail

def canonical_cycle_word(a):
    """Choose one lexicographically least orbit representative (periods retained)."""
    return all(a<=a[j:]+a[:j] for j in range(1,len(a)) if a[j]==a[0]) and a[0]==min(a)

def cycle_bank(cap):
    """Independent finite cyclic-word divisor sieve using minimum >=5.
    This is not an improved record on the inherited period exclusion.
    """
    rows=[]
    for n in range(1,cap+1):
        H=3**n;v=n;tested=0;necklaces=0;min_d=None;bad=[];budgets=[]
        while 2**v*5**n<=16**n:
            P=2**v
            if P>H:
                budgets.append(v)
                for a in compositions(v,n):
                    tested+=1
                    if not canonical_cycle_word(a):continue
                    necklaces+=1
                    # Direct Horner carry, independent of Mark/PP composition.
                    C=0;p=1
                    for k in a:C=3*C+p;p<<=k
                    assert p==P
                    d=(P-H)//gcd(P-H,C)
                    min_d=d if min_d is None else min(d,min_d)
                    if d==1:
                        m=mark(a);c=cycle(m)
                        assert c["cycle"]
                        bad.append((a,c["candidate"].numerator))
            v+=1
        rows.append(dict(n=n,budgets=budgets,words=tested,necklaces=necklaces,
                         min_denominator=min_d,integer_cycles=bad))
    return rows


def envelope(labels,m):
    """Exact shifted (+1) height bounds under target floor m.
    Grouped, balanced, linear-in-rank and old per-division envelopes.
    """
    a=tuple(labels)
    if type(m) is not int or m<1 or any(type(v) is not int or v<1 for v in a):
        raise ValueError("positive floor and valuation labels")
    n,V=len(a),sum(a)
    h=F(3**n,2**V)
    def B(k):return F(m+1)/(m+F(1,2**(k-1)))
    grouped=h*prod((B(k) for k in a),start=F(1))
    if n:
        l,r=divmod(V,n)
        balanced=h*B(l)**(n-r)*B(l+1)**r
    else:balanced=F(1)
    uniform=F(3,2)**n*F(m+1,2*m+1)**(V-n)
    coarse=F(3,2)**n*F(m+2,2*(m+1))**(V-n)
    assert grouped<=balanced<=uniform<=coarse
    out=dict(n=n,V=V,m=m,grouped=grouped,balanced=balanced,
             uniform=uniform,coarse=coarse)
    if m>=11:
        debt=13*n-8*V;factor=F(6377292,6436343)
        exact11=F(3,2)**n*F(12,23)**(V-n)
        assert uniform<=exact11 and exact11**8==factor**n*F(23,12)**debt
        out.update(debt=debt,upper_eighth=factor**n*F(23,12)**debt)
    return out

def descent_probe(x,n):
    xs,a=LC.raw_history(x,n)
    e=envelope(a,x)
    actual=F(xs[-1]+1,x+1)
    floor_ok=all(y>=x for y in xs[1:])
    if floor_ok:assert actual<=e["grouped"]
    if e["grouped"]<1:assert not floor_ok or xs[-1]<x
    # unconditional exact shifted carry product, independent of floor.
    actual_product=F(3**n,2**sum(a))*prod(
        (F(y+1)/(y+F(1,2**(k-1))) for y,k in zip(xs[1:],a)),start=F(1))
    assert actual_product==actual
    return dict(x=x,terminal=xs[-1],labels=a,actual=actual,
                margin=e,first_descent=next((i for i,y in enumerate(xs) if y<x),None))
