"""Exact marked Eisenstein exterior transport. No quotient-to-origin shortcut.

Coordinates use (1, omega), omega^2=-1-omega, e=1 wedge omega.
All raw local operands and chronological marks are retained.
The actual SF/PP and J*0/RZ adapters are checked in the separate probes.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd, lcm


@dataclass(frozen=True)
class E:
    a: Q = Q(0)
    b: Q = Q(0)

    def __post_init__(self):
        object.__setattr__(self, "a", Q(self.a))
        object.__setattr__(self, "b", Q(self.b))

    def __add__(self, y): return E(self.a+y.a,self.b+y.b)
    def __neg__(self): return E(-self.a,-self.b)
    def __sub__(self,y): return self+-y
    def scale(self,k): return E(k*self.a,k*self.b)
    def __mul__(self,y):
        return E(self.a*y.a-self.b*y.b,self.a*y.b+self.b*y.a-self.b*y.b)
    def conj(self): return E(self.a-self.b,-self.b)
    def norm(self): return self.a*self.a-self.a*self.b+self.b*self.b
    def wedge(self,y): return self.a*y.b-self.b*y.a
    def trace(self): return 2*self.a-self.b
    def mod(self,q):
        if type(q) is not int or q<1:raise ValueError("positive modulus")
        return tuple(residue(t,q) for t in (self.a,self.b))


U=E(1,1)     # -omega^2
V=E(0,-1)    # -omega
ONE=E(1,0)
ZERO=E()
BETA=E(1,-1)


def chiral(a,b): return U.scale(a)+V.scale(b)
def unchiral(z): return (z.a,z.a-z.b)


def vp(z,p):
    z=Q(z)
    if p not in (2,3):raise ValueError("declared place")
    if not z:return None
    def f(a):
        a=abs(a);k=0
        while a%p==0:a//=p;k+=1
        return k
    return f(z.numerator)-f(z.denominator)


def residue(x,q):
    x=Q(x)
    if gcd(x.denominator,q)!=1:raise ValueError("nonunit denominator at aperture")
    return x.numerator*pow(x.denominator,-1,q)%q if q>1 else 0


def beta_depth(z):
    if z==ZERO:return None
    k=min(vp(t,3) for t in (z.a,z.b) if t)
    a=z.a/Q(3)**k;b=z.b/Q(3)**k
    return 2*k+int((residue(a,3)+residue(b,3))%3==0)


def multiplication(z):
    """Columns of multiplication by z in the integral coefficient basis."""
    return ((z.a,-z.b),(z.b,z.a-z.b))


def determinant(M):return M[0][0]*M[1][1]-M[0][1]*M[1][0]


def act(M,z):
    return E(M[0][0]*z.a+M[0][1]*z.b,M[1][0]*z.a+M[1][1]*z.b)


def norm_marks(z):
    N=z.norm()
    if z==ZERO:return dict(z=z,norm=N,beta=None,binary=None)
    d=beta_depth(z);b=min(vp(t,2) for t in (z.a,z.b) if t)
    assert vp(N,3)==d and vp(N,2)==2*b
    assert determinant(multiplication(z))==N
    return dict(z=z,norm=N,beta=d,binary=b)


def deck_wedge(z,w,m,*,odd=False):
    """Exterior of the lattice/deck quotient, NOT wedge of arbitrary torus points.

    At 3^m O and 3^m beta O the scalar exterior conductor is 3^m.
    Odd layer has Smith (3^m,3^(m+1)), hence no extra determinant digit.
    """
    if type(m) is not int or m<0:raise ValueError("nonnegative level")
    if any(t.denominator%3==0 for t in (z.a,z.b,w.a,w.b)):raise ValueError("deck operand")
    q=3**m;a=z.mod(q);b=w.mod(q)
    value=(a[0]*b[1]-a[1]*b[0])%q
    assert value==residue(z.wedge(w),q)
    return dict(level=m,odd=bool(odd),modulus=q,determinant=value,
                smith=(q,3*q if odd else q))


def paired_cover(z,m):
    """SF-01 horizontal/deck/paired marked representatives, coefficientwise."""
    if type(m) is not int or m<0 or any(t.denominator%3==0 for t in (z.a,z.b)):
        raise ValueError("paired rational with 3-unit denominators required")
    q=3**m;r=z.mod(q)
    arch=E(z.a%q,z.b%q);deck=E((-r[0])%q,(-r[1])%q)
    paired=E((z.a-r[0])%q,(z.b-r[1])%q)
    def order(t):return q*t.denominator//gcd(abs(t.numerator),q*t.denominator)
    out=dict(m=m,modulus=q,raw=z,residue=r,arch=arch,deck=deck,paired=paired,
             orders=tuple(lcm(order(a.a),order(a.b)) for a in (arch,deck,paired)))
    assert out["orders"][2]==lcm(z.a.denominator,z.b.denominator)
    return out


@dataclass(frozen=True)
class Central:
    z: E=ZERO
    s: Q=Q(0)
    def __post_init__(self):object.__setattr__(self,"s",Q(self.s))
    def then(self,v):return Central(self.z+v.z,self.s+v.s+self.z.wedge(v.z))
    def scale(self,h):return Central(self.z.scale(h),h*h*self.s)
    def inverse(self):return Central(-self.z,-self.s)


def central_convolution(left,right):
    """Full ordered bilinear journal and exact folded lifted measure."""
    j=tuple((a,b,Q(c),Q(d)) for a,c in left for b,d in right)
    out={}
    for a,b,c,d in j:
        k=a.then(b);out[k]=out.get(k,Q(0))+c*d
    return tuple((k,v) for k,v in out.items() if v),j


def split_translation(r,orientation=1):
    """A chosen chiral realization of a scalar translation, not a native orientation measurement."""
    r=Q(r);a,b=Central(U.scale(r)),Central(V.scale(r))
    if orientation==-1:a,b=b,a
    elif orientation!=1:raise ValueError("declared orientation +/-1")
    c=a.then(b)
    assert c.z==ONE.scale(r) and c.s==-orientation*r*r
    return a,b,c


@dataclass(frozen=True)
class Word:
    labels: tuple=()
    P:int=1
    H:int=1
    C:int=0
    B:int=0
    D:int=0
    S:Q=Q(0)  # raw ordered central area; primitive impulses have S=0

    @property
    def z(self):return chiral(self.B,self.D)
    @property
    def normalized(self):return Central(self.z.scale(Q(1,self.P)),Q(self.S,self.P*self.P))
    @property
    def h(self):return Q(self.H,self.P)
    @property
    def n(self):return len(self.labels)

    def then(self,v):
        p,h=self.P*v.P,self.H*v.H
        c=v.H*self.C+self.P*v.C
        b=v.H*self.B+self.P*v.B;d=v.H*self.D+self.P*v.D
        s=v.H**2*self.S+self.P**2*v.S+v.H*self.P*self.z.wedge(v.z)
        out=Word(self.labels+v.labels,p,h,c,b,d,s)
        assert b+d==c and d-b==p-h
        assert out.normalized==self.normalized.scale(v.h).then(v.normalized)
        return out

    @classmethod
    def letter(cls,a):
        if type(a) is not int or a<1:raise ValueError("positive letter")
        p=2**a;return cls((a,),p,3,1,(4-p)//2,(p-2)//2)

    @classmethod
    def from_labels(cls,labels):
        w=cls()
        for a in labels:w=w.then(cls.letter(a))
        return w

    def compare_native(self,mark):
        assert (self.n,self.P,self.H,self.C,self.B,self.D)==(mark.n,mark.P,mark.H,mark.C,mark.B,mark.D)
        return self


def order_seam(w,v):
    a=w.z.wedge(v.z);ab=w.then(v);ba=v.then(w)
    assert 2*a==ab.C-ba.C
    assert 2*a==(w.P-w.H)*v.C-(v.P-v.H)*w.C
    return dict(left=w,right=v,ab=ab,ba=ba,raw=a,
                commutator=ab.C-ba.C,normalized=a/(w.P*v.P))


def equal_rank(w,v):
    """Source-gap certificate for same rank words; actual replay remains external."""
    if (w.n,w.P,w.H)!=(v.n,v.P,v.H) or not w.n:raise ValueError("nonempty equal rank")
    G=w.P-w.H;a=w.z.wedge(v.z);d=v.C-w.C
    assert 2*a==G*d and G%2 and G%3
    assert a.denominator==1
    a=int(a);compatible=a%w.H==0
    assert compatible==(d%w.H==0)
    if d:assert vp(a,3)==vp(d,3) and vp(a,2)==vp(d,2)-1
    return dict(left=w,right=v,area=a,raw_carry_delta=d,G=G,compatible=compatible,
                source_gap=d//w.H if compatible else None,depth=vp(a,3))


def origin_exterior(left,right):
    """Actual co-terminal EA pair, including arbitrary unequal time/rank.

    Source gap is the signed area in the inverse-origin homogeneous chart,
    not the area of an unmarked local pair of endpoint states.
    """
    if left.x!=right.x:raise ValueError("must have common actual endpoint")
    for f in (left,right):
        f.verify()
        if f.word.replay(f.q)!=f.live:raise ValueError("unrealized word")
    w,v=left.word,right.word;y=left.x
    a=chiral(w.H,w.P*y-w.C);b=chiral(v.H,v.P*y-v.C)
    raw=a.wedge(b)
    gap=left.x0-right.x0
    assert raw==w.H*v.H*gap and gap%2==0
    return dict(left=left,right=right,origin_left=a,origin_right=b,raw=raw,
                ramified_scale=w.H*v.H,source_gap=gap,credit=gap//2)


def decode_origin(raw_residue,n,m,cap):
    """Unique signed CRT-free ternary lift of source gap when independently capped.

    n is the known summed chronology; aperture is n+m. This is a decoder,
    not authentication of the raw operand or of its source cap.
    """
    if any(type(k) is not int or k<0 for k in (raw_residue,n,m,cap)):
        raise ValueError("nonnegative declared input")
    q=3**m;H=3**n
    if q<=2*cap or raw_residue>=H*q or raw_residue%H:raise ValueError("unpaid or inconsistent")
    d=raw_residue//H
    if d>q//2:d-=q
    if abs(d)>cap:raise ValueError("outside independent cap")
    return d


def shells(a,p,depth):
    a=Q(a)
    if a.denominator!=1 or p not in (2,3) or type(depth) is not int or depth<0:
        raise ValueError("integer exterior aperture")
    a=int(a);I=lambda j:int(a%p**j==0)
    return tuple(p**j*I(j)-p**(j-1)*I(j-1) for j in range(1,depth+1))


def pp_crossing(e,binary_depth=6,ternary_depth=4):
    """Exterior on realized lag/pair arrow; no new trajectory selected."""
    a,b=e.left["a"],e.right["a"];P,Q0=2**a,2**b;c=min(a,b)
    before=chiral(1,e.x).wedge(chiral(1,e.y))
    after=chiral(1,e.X).wedge(chiral(1,e.Y))
    raw=chiral(P,3*e.x+1).wedge(chiral(Q0,3*e.y+1))
    assert before==e.delta and after==e.next_delta and raw==P*Q0*after
    assert 2**c*after==3*before+e.carry
    R=Q(2**c*after,3*before)
    assert R==e.correction
    z0,z1=chiral(e.x,e.y),chiral(e.X,e.Y)
    assert (z0-z0.conj()).norm()==3*before**2
    assert (z1-z1.conj()).norm()==3*after**2
    out=dict(crossing=e,before=before,after=after,raw=raw,before_chiral=z0,after_chiral=z1,
             anti_before=norm_marks(z0-z0.conj()),anti_after=norm_marks(z1-z1.conj()),
             multiplier=R,orientation=(R>0)-(R<0),local_area=R*R,
             before2=shells(before,2,binary_depth),after2=shells(after,2,binary_depth),
             before3=shells(before,3,ternary_depth),after3=shells(after,3,ternary_depth))
    if R:
        assert vp(R*R,2)==2*e.binary_recharge and vp(R*R,3)==-2*e.ternary_loss
    else:assert e.merged
    return out


def pp_tape(t):
    marks=tuple(pp_crossing(e) for e in t.steps)
    live=tuple(x for x in marks if x["multiplier"])
    A=Q(1)
    for r in live:A*=r["local_area"]
    assert A==t.correction_product**2
    assert vp(A,2)==2*t.recharge2 and vp(A,3)==-2*t.signed_loss3
    h=max(abs(A.numerator),A.denominator)
    assert h==t.correction_height**2
    return dict(source=t.source,rival=t.rival,lag=t.lag,stop=t.stopped,
                marks=marks,area=A,height=h,recharge=t.recharge2,signed_loss=t.signed_loss3,
                C_delta=t.C_delta,B_delta=t.B_delta,
                C_impulse_delta=t.C_impulse_delta,B_impulse_delta=t.B_impulse_delta)


def rz_pair(a,b):
    """Actual RZ Word(D, scaled, M, quotient, remainder, residue) adapter.

    All carried integers retained; normalized area is a rational, not
    silently reduced in the ramified deck when D has a 3-factor.
    """
    if a.M!=b.M or a.D%2==0 or b.D%2==0 or min(a.D,b.D)<1:
        raise ValueError("common odd conductor chart required")
    M=a.M;d=0;q=M
    while q>1 and q%16==0:q//=16;d+=4
    if q!=1 or d<4:raise ValueError("native positive radix aperture")
    for w in (a,b):
        if (w.M*w.scaled!=w.D*w.quotient+w.remainder
                or not 0<=w.remainder<w.D or w.residue!=w.quotient%M):
            raise ValueError("unpaid Word carry")
    A=chiral(a.D,a.remainder);B=chiral(b.D,b.remainder)
    D=A.wedge(B)
    source=M*(b.D*a.scaled-a.D*b.scaled)
    winding=a.D*b.D*(b.quotient-a.quotient)
    assert D==source+winding
    cut=1+min(d, vp(D,2) if D else d)
    assert shells(D,2,d)==shells(b.residue-a.residue,2,d)
    return dict(left=a,right=b,frame_left=A,frame_right=B,determinant=D,
                source_term=source,winding_term=winding,
                normalized=D/(a.D*b.D),cut=cut,shells=shells(D,2,d))


def rz_pair_transport(a,b,A,B,force_a,force_b):
    """Two adjacent historical charts; exact native mixed quotient impulse."""
    old,new=rz_pair(a,b),rz_pair(A,B)
    forces=tuple(map(Q,(force_a,force_b)));k=[]
    for x,y,f in ((a,A,forces[0]),(b,B,forces[1])):
        if y.clock!=x.clock+1 or y.D%x.D or x.M!=y.M:
            raise ValueError("adjacent chart")
        if Q(y.scaled,y.D)!=16*Q(x.scaled,x.D)+f:raise ValueError("wrong force")
        carry=y.quotient-16*x.quotient
        assert Q(y.remainder,y.D)==16*Q(x.remainder,x.D)+x.M*f-carry
        k.append(carry)
    impulse=a.M*(forces[0]-forces[1])-(k[0]-k[1])
    assert new["normalized"]==16*old["normalized"]+impulse
    return dict(before=old,after=new,forces=forces,carries=tuple(k),signed_impulse=impulse)


def ramified_kernel(z,ell):
    """Multiplication kernel on the FULL O/beta^ell O (not scalar RZ)."""
    if type(ell) is not int or ell<0 or any(t.denominator!=1 for t in (z.a,z.b)):
        raise ValueError("integral Eisenstein endomorphism, finite level")
    d=beta_depth(z)
    lost=ell if d is None else min(d,ell)
    k=3**lost
    return dict(z=z,level=ell,depth=d,kernel=k,image=3**ell//k,
                norm=z.norm(),scalar_conductor=3**((ell+1)//2),
                restriction_multiplicity=3**(ell//2))


def ramified_shell(z,ell):
    """Full Eisenstein neutral-character shell, indexed by beta powers."""
    if type(ell) is not int or ell<1 or any(t.denominator%3==0 for t in (z.a,z.b)):
        raise ValueError("nontrivial local deck aperture")
    d=beta_depth(z)
    I=lambda j:int(d is None or d>=j)
    return 3**ell*I(ell)-3**(ell-1)*I(ell-1)


def ramified_transport(mult,delta,ell):
    """Exact conductor shift, not a stochastic law for selected pairs."""
    r=ramified_kernel(mult,ell)
    if any(t.denominator%3==0 for t in (delta.a,delta.b)):raise ValueError("deck operand")
    d=beta_depth(delta);j=beta_depth(mult*delta)
    shift=r["depth"]
    if d is not None and shift is not None:assert j==d+shift
    horizon=shift is None or d is None or d>=max(0,ell-shift)
    assert horizon==(j is None or j>=ell)
    return dict(kernel=r,delta=delta,after=mult*delta,before_depth=d,after_depth=j,
                collision=horizon,after_shell=ramified_shell(mult*delta,ell) if ell else None)


def jstar_arrow(a,orientation=1):
    """Declared chiral realization of the actual PE Arrow translations.

    Projection to scalar exactly recovers the native convolution journal.
    It does not infer chirality from BBP: the two choices have opposite center.
    """
    h=a.m-a.n
    if h<1 or len(a.signed_lanes)!=4:raise ValueError("marked four-lane arrow required")
    cur=Central(ONE.scale(16**h*a.start))
    rows=[]
    for r in a.signed_lanes:
        x,y,c=split_translation(r,orientation)
        old=cur;cur=cur.then(x).then(y)
        assert cur==old.then(c)
        rows.append(dict(before=old,first=x,second=y,after=cur,lane=r))
    assert cur.z==ONE.scale(a.predicted)
    assert a.end-a.predicted==a.residual
    assert cur.s==-orientation*sum(r*r for r in a.signed_lanes)
    return dict(arrow=a,orientation=orientation,steps=tuple(rows),lift=cur,
                residual=ONE.scale(a.residual))


def word_area_tape(labels,source=None):
    """Native central Gamma rate 9 and exact real area integration by parts.

    If source is given independently replay its actual integer valuation word.
    This gives a REAL area bound, not a bound on rational height.
    """
    ws=[Word()];imp=[Q(0)];poly=[Q(0)];ss=[Q(0)];rho=[Q(1)]
    states=None
    if source is not None:
        if type(source) is not int or source<1 or source%2==0:raise ValueError("positive odd source")
        states=[source]
    for a in labels:
        w=ws[-1];v=Word.letter(a);z=w.then(v)
        force=3*w.P*w.z.wedge(v.z)
        assert z.S==9*w.S+force
        ws.append(z);imp.append(force)
        old=w.z.scale(Q(1,w.H));new=z.z.scale(Q(1,z.H))
        poly.append(poly[-1]+old.wedge(new))
        assert poly[-1]==Q(z.S,z.H*z.H)
        ss.append(Q(z.C,z.H));rho.append(Q(z.P,z.H))
        assert ss[-1]-ss[-2]==rho[-2]/3
        if states is not None:
            x=states[-1];y,r=divmod(3*x+1,2**a)
            if r or y%2!=1:raise ValueError("unrealized valuation word")
            states.append(y)
            assert rho[-1]*y==source+ss[-1]
    mass=sum(((a+b)*(t-s) for a,b,s,t in zip(rho,rho[1:],ss,ss[1:])),Q(0))
    assert poly[-1]==(mass-(1+rho[-1])*ss[-1])/2
    bound=None
    if source is not None:
        bound=(source+ss[-1])*ss[-1]+(1+source+ss[-1])*ss[-1]/2
        assert abs(poly[-1])<=bound
    return dict(words=tuple(ws),impulses=tuple(imp),area=tuple(poly),
                trace=tuple(ss),rho=tuple(rho),states=states,bound=bound)
