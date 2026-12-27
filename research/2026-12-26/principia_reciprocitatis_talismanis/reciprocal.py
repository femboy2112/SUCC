"""Exact marked split/inert transport. Finite projections are not stopping oracles."""
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
from collections import deque
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("reciprocal_dimensionis",HERE.parent/"principia_dimensionis_tertiae_decimae/dimensionis.py")
DT=importlib.util.module_from_spec(spec);sys.modules[spec.name]=DT;spec.loader.exec_module(DT)
CA,GT,GC,FR=DT.C,DT.GT,DT.GC,DT.C.FR

@dataclass(frozen=True)
class Field:
    p:int
    d:int
    def __post_init__(self):
        if self.p not in (11,13) or pow(self.d%self.p,(self.p-1)//2,self.p)!=self.p-1:
            raise ValueError("declared quadratic field needs a nonsquare")
    def scalar(self,x):
        x=Q(x)
        if x.denominator%self.p==0:raise ValueError("nonintegral local coefficient")
        return x.numerator*pow(x.denominator,-1,self.p)%self.p,0
    def add(self,a,b):return ((a[0]+b[0])%self.p,(a[1]+b[1])%self.p)
    def neg(self,a):return (-a[0]%self.p,-a[1]%self.p)
    def mul(self,a,b):
        x,y=a;z,t=b
        return ((x*z+self.d*y*t)%self.p,(x*t+y*z)%self.p)
    def pow(self,a,k):
        if k<0:return self.pow(self.inv(a),-k)
        b=(1,0)
        while k:
            if k&1:b=self.mul(b,a)
            a=self.mul(a,a);k//=2
        return b
    def inv(self,a):
        if a==(0,0):raise ZeroDivisionError
        x,y=a;r=pow((x*x-self.d*y*y)%self.p,-1,self.p)
        return (x*r%self.p,-y*r%self.p)
    def div(self,a,b):return self.mul(a,self.inv(b))
    def conj(self,a):return (a[0],-a[1]%self.p)
    def elements(self):return ((a,b) for a in range(self.p) for b in range(self.p))
    def eval(self,coeff,z):
        ans=(0,0)
        for a in reversed(coeff):ans=self.add(self.mul(ans,z),self.scalar(a))
        return ans

F11=Field(11,-1);F13=Field(13,2)

def clocks(f):
    i,w=((0,1),(5,8)) if f.p==11 else ((8,0),(3,0))
    z=f.neg(f.mul(i,w))
    assert f.pow(i,2)==f.scalar(-1) and f.add(f.add(f.pow(w,2),w),(1,0))==(0,0)
    assert f.pow(z,12)==(1,0) and all(f.pow(z,k)!=(1,0) for k in (1,2,3,4,6))
    # Fixed orientation convention: lexicographically first root of z.
    eta=next(t for t in f.elements() if f.pow(t,2)==z)
    assert f.pow(eta,12)==f.scalar(-1) and f.pow(eta,8)!=(1,0)
    return i,w,z,eta

def eval_gauss(f,a,conjugate=False):
    i,w,_,_=clocks(f)
    if conjugate:i=f.neg(i);w=f.pow(w,2)
    v=(0,0)
    for c,b in zip(a,((1,0),i,w,f.mul(i,w))):v=f.add(v,f.mul(f.scalar(c),b))
    return v

def phase_coordinates(f,z):
    inv=f.inv(z)
    return f.add(z,inv),f.add(z,f.neg(inv))

def restore(f,t,s):
    return f.mul(f.add(t,s),f.scalar(Q(1,2)))

def phase_product(f,ts,uv):
    t,s=ts;u,v=uv;half=f.scalar(Q(1,2))
    return (f.mul(f.add(f.mul(t,u),f.mul(s,v)),half),
            f.mul(f.add(f.mul(t,v),f.mul(s,u)),half))

def cayley(x):
    """P^1(F11) -> norm-one torus; None denotes infinity."""
    if x is None:return (1,0)
    if not 0<=x<11:raise ValueError("projective address")
    return F11.div((x,10),(x,1))

def uncayley(z):
    if z==(1,0):return None
    if F11.pow(z,12)!=(1,0):raise ValueError("not norm one")
    # x=i(1+z)/(1-z)
    a=F11.div(F11.mul((0,1),F11.add((1,0),z)),F11.add((1,0),F11.neg(z)))
    assert a[1]==0
    return a[0]

def phase_record(mark):
    L,L1=CA.phase_pair(mark.V,mark.n);ram=GT.ramified(mark)
    out={}
    for f in (F11,F13):
        _,_,z,eta=clocks(f);chi=f.pow(eta,-L)
        square=f.pow(chi,2)
        cross=eval_gauss(f,ram["cross"])
        opposite=eval_gauss(f,ram["cross"],True)
        assert f.div(cross,opposite)==f.pow(z,L)==f.inv(square)
        assert f.pow(chi,f.p)==f.pow(eta,-L*f.p)
        if f.p==11:assert f.pow(chi,11)==f.mul(f.scalar((-1)**(L%2)),f.inv(chi))
        else:assert f.pow(chi,13)==f.mul(f.scalar((-1)**(L%2)),chi)
        t,s=phase_coordinates(f,square)
        assert restore(f,t,s)==square
        out[f.p]=dict(chi=chi,square=square,trace=t,orientation=s)
    return dict(L=L,L1=L1,mark=mark,phase=out)

def galois(v,k):
    if k not in (1,11,13,23):raise ValueError("declared reciprocal Klein four")
    ans=DT.ZERO
    for j,c in enumerate(v):
        ans=tuple(x+c*y for x,y in zip(ans,DT.zeta(k*j)))
    return ans

def reduction(v,p):
    f={11:F11,13:F13}[p]
    return f.eval(v,clocks(f)[3])

def comp(a,b,m=None):
    r=(a[0]*b[0],a[0]*b[1]+a[1]) # a after b
    return tuple(x%m for x in r) if m else r

def inverse(a,m=None):
    if m:
        h=pow(a[0],-1,m);return h,-h*a[1]%m
    return 1/a[0],-a[1]/a[0]

def comm(a,b,m=None):
    return comp(comp(comp(a,b,m),inverse(a,m),m),inverse(b,m),m)

def aff(mark,p):
    if p is None:return mark.affine()
    i=pow(mark.P,-1,p)
    return mark.H*i%p,mark.C*i%p

def group(mod):
    a,b=(aff(GT.Mark.step(v),mod) for v in (1,2))
    seen={(1,0)};todo=deque(seen)
    while todo:
        x=todo.popleft()
        for g in (a,b):
            y=comp(g,x,mod)
            if y not in seen:seen.add(y);todo.append(y)
    return seen

def order(a,p):
    q=(1,0)
    for k in range(1,p*p+1):
        q=comp(a,q,p)
        if q==(1,0):return k
    raise AssertionError("not a finite affine unit")

def holonomy(tape):
    out=[]
    for prev,row in zip(tape,tape[1:]):
        a,b=row["mark"],prev["mark"]
        h,c=aff(a,None);g,d=aff(b,None)
        k=row["k"];t=Q((-1)**(k+1),4)
        assert comm((h,c),(g,d))==(1,t)
        assert c*(1-g)-d*(1-h)==t
        assert a.C*(b.P-b.H)-b.C*(a.P-a.H)==t*a.P*b.P
        for p in (11,13,143):
            assert comm(aff(a,p),aff(b,p),p)==(1,t.numerator*pow(t.denominator,-1,p)%p)
        out.append((k,t))
    return out

def perm_state(mark,state):
    h,c=aff(mark,13)
    if any(not 0<=i<26 or n<1 for i,n in state):raise ValueError("13 paired colors")
    return tuple(sorted((2*((h*(i//2)+c)%13)+i%2,n) for i,n in state))

def polar_action(mark,state,power=1):
    # power=11,13,23 applies declared Galois transport to phase, not perm.
    if power not in (1,11,13,23):raise ValueError("reciprocal automorphism")
    L=CA.phase_pair(mark.V,mark.n)[0]
    return perm_state(mark,state),DT.zeta(-power*L*DT.V.charge(state))

def oscillator_intertwiner(mark,state,m,power=1):
    """Exact conjugate-phase action on inherited fixed 13-pair Virasoro module."""
    v,z=polar_action(mark,state,power)
    left={a:tuple(c*t for t in z) for a,c in DT.V.matter_L(26,m,v,True).items()}
    right={}
    for a,c in DT.V.matter_L(26,m,state,True).items():
        b,y=polar_action(mark,a,power)
        right[b]=tuple(c*t for t in y)
    assert left==right
    return left

def marked_polar(event,state,power=1):
    if not isinstance(event,DT.Event) or event!=DT.event(event.word,event.q):
        raise ValueError("spoofed common source")
    a,z=polar_action(GT.Mark(event.V,event.n,event.C),state,power)
    return event,a,z

def gamma(word,q,s=Q(3,2),rho=Q(2,7)):
    state=((0,1),(2,2),(3,1));data=DT.signed_gamma(word,q,state,s,rho)
    L=data["raw"]["L"];v=[DT.reduce24((j+1,(-1)**j,j)) for j in range(len(L))]
    charge=DT.V.charge(state);u=DT.phase_gamma(L,v,charge,s,rho)
    for k in (11,13,23):
        target=DT.phase_gamma([k*l for l in L],[galois(x,k) for x in v],charge,s,rho)
        assert [galois(x,k) for x in u]==target
    assert DT.phase_gamma(L,u,charge,-s,rho)==v
    # Verify local reduction only on p-integral coefficients (no silent division).
    for p in (11,13):
        for x in v:
            f={11:F11,13:F13}[p]
            assert reduction(galois(x,p),p)==f.pow(reduction(x,p),p)
    return data

def source():
    q=81*143
    for row in FR.DB.CC.talisman_rows(200):
        if row[2]%q==0:return row
    raise AssertionError("no adequate actual source row")

def ports(word,q,row):
    if row[2]%(81*143):raise ValueError("missing cofinal source conductor")
    e=DT.event(word,q);DT.signed_ports(word,q,row)
    m=GT.Mark(e.V,e.n,e.C)
    result={}
    for key,value in (("C",e.C),("F0",m.F0),("L",e.L),("L1",e.L1),("E",e.E),("q",q),("x",e.states[0]),("y",e.states[-1])):
        bound=abs(value);depth=(2*bound).bit_length()+1
        r=FR.DB.masked_seam(value,bound,row,81*143,depth)
        assert r["odd"]%11==value%11 and r["odd"]%13==value%13 and r["decoded"]==value
        result[key]=r["decoded"]
    return result

def root_alias():
    a=(1,3)*15;b=(2,2)*15;m,n=GT.mark(a),GT.mark(b)
    assert (m.V,m.n)==(n.V,n.n) and m.C!=n.C
    assert aff(m,143)==aff(n,143)==(1,0)
    assert DT.word_anomaly(a)==DT.word_anomaly(b)
    assert DT.loop(a) is None and DT.loop(b)["x"]==1
    return a,b,m,n

def birth(p,r):
    """Guaranteed actual BBP conductor contact, not necessarily its first."""
    if p not in (11,13) or type(r) is not int or r<1:raise ValueError("prime and positive depth")
    power=p**r; j=(pow(power,-1,8)*power+7)//8
    g=sum(FR.DB.CC.poles(j))
    assert g.denominator%power==0 and g.denominator%(power*p)!=0
    return j

def odd_source(r,s):
    N=max(birth(11,r),birth(13,s))
    row=list(FR.DB.CC.talisman_rows(N))[-1]
    assert row[2]%(11**r*13**s)==0
    return row

def odd_decode(value,bound,r,s,row):
    """Same-source masked odd residue and exact signed CRT with no binary lane."""
    if any(type(k) is not int or k<1 for k in (r,s)) or type(value) is not int or type(bound) is not int or bound<0:
        raise ValueError("integer lane and positive depths required")
    mod=11**r*13**s
    if abs(value)>bound or row[2]%mod or mod<=2*bound:
        raise ValueError("insufficient or nonnative odd aperture")
    a=FR.DB.TC.SK.CT.masked_ternary(row[1],value,11**r)
    b=FR.DB.TC.SK.CT.masked_ternary(row[1],value,13**s)
    z=GT.crt(a,11**r,b,13**s)
    return FR.DB.CC.signed_decode(z,mod,bound)

def joint_frequency_orbits():
    """Dual translations CRT chart; the same h acts at both primes."""
    remaining=set((a,b) for a in range(11) for b in range(13));orbits=[]
    while remaining:
        seed=min(remaining);a,b=seed;cur=[]
        while (a,b) not in cur:
            cur.append((a,b));a,b=2*a%11,2*b%13
        assert (a,b)==seed
        remaining.difference_update(cur);orbits.append(tuple(cur))
    return orbits

def legendre_pair(a,b):
    if not a or not b:raise ValueError("mixed nonzero Fourier character")
    return (1 if pow(a,5,11)==1 else -1)*(1 if pow(b,6,13)==1 else -1)
