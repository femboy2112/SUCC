"""Root-centered Collatz signal and exact 2/3-adelic compensation gates."""
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
import sys
from observational_succ.cucc import actual_step
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.ascensio_observers import gamma, first_birth, masked_family, decode_signed

CL=Path(__file__).resolve().parents[1]/"principia_clausurae_chronologicae"
sys.path.insert(0,str(CL))
from closure import averaged_tail
sys.path.remove(str(CL))

def v(n,p):
    if not n:raise ValueError("zero has infinite valuation")
    x=Q(n)
    def vi(a):
        a=abs(a);k=0
        while a%p==0:a//=p;k+=1
        return k
    return vi(x.numerator)-vi(x.denominator)

def abs_p(n,p):
    return Q(p)**(-v(n,p)) if n else Q()

def critical(a):
    if type(a) is not int or a<1:raise ValueError("positive valuation")
    return 2-2**(a-1),2**(a-1)-1

@dataclass(frozen=True)
class Signal:
    """Native word affine coordinates in k=(x-1)/2, with complementary carry."""
    w:tuple=()
    n:int=0
    V:int=0
    C:int=0
    B:int=0
    D:int=0
    @property
    def P(self):return 2**self.V
    @property
    def H(self):return 3**self.n
    @property
    def center(self):return Q(-self.B,self.H)
    @property
    def growth_center(self):return Q(-self.D,self.H)
    def append(self,a):
        b,d=critical(a)
        s=Signal(self.w+(a,),self.n+1,self.V+a,3*self.C+self.P,
                 3*self.B+self.P*b,3*self.D+self.P*d)
        assert s.B+s.D==s.C and s.D-s.B==s.P-s.H
        return s
    def then(self,later):
        p,h=self.P,later.H
        s=Signal(self.w+later.w,self.n+later.n,self.V+later.V,
                 h*self.C+p*later.C,h*self.B+p*later.B,h*self.D+p*later.D)
        assert s.center==self.center+Q(self.P,self.H)*later.center
        assert s.B+s.D==s.C
        return s
    @classmethod
    def word(cls,w):
        out=cls()
        for a in w:out=out.append(a)
        return out
    def canonical(self):
        """Exact two-place complementary source/endpoint deck."""
        U=(-self.B*pow(self.H,-1,self.P))%self.P
        W=(self.H*U+self.B)//self.P
        assert self.P*W==self.H*U+self.B and 0<=W<self.H
        assert W==(self.B*pow(self.P,-1,self.H))%self.H
        q=MarkedPath(diagonal(2*U+1,"affine-signal",0),self.w).replay()
        assert int(q[-1].arch)==2*W+1
        return U,W
    def native(self):
        A=Affine23.word(self.w)
        assert (A.n,A.V,A.C)==(self.n,self.V,self.C)
        assert 2*self.B==self.H+self.C-self.P
        assert 2*self.D==self.P+self.C-self.H
        return A

def root_contact(w):
    """No seed needed: integral root center iff lawful positive root source exists."""
    s=Signal.word(w)
    U,W=s.canonical()
    assert (s.B%s.H==0)==(W==0)==(s.center.denominator==1)
    if W==0:assert s.center==U and U>=0
    assert (s.B==0)==all(a==2 for a in w)
    assert (s.D==0)==all(a==1 for a in w)
    return s,U,W

def actual_history(x,n,full_native=True):
    if type(x) is not int or x<1 or x%2!=1 or n<0:
        raise ValueError("positive odd source and nonnegative budget")
    k0=(x-1)//2;k=k0
    states=[x];sig=[Signal()];raw=[]
    for i in range(n):
        a,y=actual_step(states[-1]);l=(y-1)//2
        b,d=critical(a);P=sig[-1].P
        raw.append((P,P*b,P*d))
        s=sig[-1].append(a)
        if full_native:s.native()
        assert s.P*l==s.H*k0+s.B
        assert s.P*(l+1)==s.H*(k0+1)+s.D
        assert s.center-sig[-1].center==-Q(P*b,s.H)
        # Exact denominator escape and product formula for the SAME error.
        e=Q(k0)-s.center
        assert e==Q(s.P*l,s.H)
        if l:
            assert abs_p(e,2)<=Q(1,s.P)
            assert abs_p(e,3)>Q(2**s.n,k0+1)
            assert abs_p(e,3)<=s.H
            assert e>=Q(2*k0+1,3)
            if abs_p(e,3)>1:
                assert abs_p(s.center,3)==abs_p(e,3)
            unit=l//(2**v(l,2)*3**v(l,3))
            assert abs(e)*abs_p(e,2)*abs_p(e,3)==unit
            assert Q(l+1)<=Q(3,2)**s.n*(k0+1)
        else:
            assert e==0 and s.center==k0
        if s.P>k0 and s.center.denominator==1:
            assert l==0
        assert (s.B==0)==all(z==2 for z in s.w)
        assert (s.D==0)==all(z==1 for z in s.w)
        # Dividing both polar carries does not discard the exact state.
        assert 2**a*l==3*k+b and 2**a*(l+1)==3*(k+1)+d
        states.append(y);sig.append(s);k=l
    if n and full_native:
        for j,field in enumerate(("C","B","D")):
            lane=tuple(row[j] for row in raw)
            observed=tuple(getattr(s,field) for s in sig[1:])
            assert gamma(lane,1,3)==observed
            assert gamma(observed,-1,3)==lane
            assert gamma(gamma(observed,Q(3,2),16),Q(-3,2),16)==observed
        marks=MarkedPath(diagonal(x,"affine-signal",0),sig[-1].w).replay()
        assert tuple(int(c.arch) for c in marks)==tuple(states)
    return tuple(states),tuple(sig)

def ternary_reset(k,a,l):
    b,_=critical(a)
    if 2**a*l!=3*k+b:raise ValueError("not the centered step")
    if a%2:
        assert l%3!=0
        return ("odd-reset",0)
    d=a//2-1
    t=2*(4**d-1)//3
    assert 2**a*l==3*(k-t)
    if k==t:
        assert l==0
        return ("root-contact",None)
    assert v(l,3)==1+v(k-t,3)
    return ("even-contact",v(l,3))

def s_integer(q):
    d=Q(q).denominator
    for p in (2,3):
        while d%p==0:d//=p
    return d==1

def adelic_energy(residual):
    """Exact residual-specific S-integer clearing, not a chain-denominator bound."""
    r={k:Q(c) for k,c in residual.items() if c}
    if not all(s_integer(c) for c in r.values()):
        raise ValueError("outside declared Z[1/6] compensation carrier")
    if sum(r.values()):raise ValueError("nonzero augmentation")
    if not r:return Q(0),Q(0),Q(0),Q(0),{}
    m2=max(abs_p(c,2) for c in r.values());m3=max(abs_p(c,3) for c in r.values())
    D=m2*m3
    normalized={k:D*c for k,c in r.items()}
    assert all(c.denominator==1 for c in normalized.values())
    e=sum((c*c for c in r.values()),Q())
    E=D*D*e
    assert E.denominator==1 and E>=2
    return e,m2,m3,E,{k:int(c) for k,c in normalized.items()}

def paid_adelic_residual(N):
    r,chain=averaged_tail(1,N)
    e,m2,m3,E,scaled=adelic_energy(r)
    bank=((3,2),(7,1))
    epoch=max(first_birth(p,k) for p,k in bank)
    family=masked_family(epoch,bank,scaled)
    bound=max(map(abs,scaled.values()))
    decoded={k[0]:decode_signed(tuple(zip((9,7),turns)),bound)
             for k,turns in family.rows}
    assert decoded==scaled
    for _,edge in chain:edge.native(epoch)
    return e,m2,m3,E,epoch

def paid_root_contacts(words):
    bank=((3,2),(7,1))
    epoch=max(first_birth(p,k) for p,k in bank)
    sigs=[Signal.word(w) for w in words]
    if any(s.n!=2 for s in sigs):raise ValueError("this aperture checks length two")
    bound=max(abs(s.B) for s in sigs)
    family=masked_family(epoch,bank,{i:s.B for i,s in enumerate(sigs)})
    answer=[]
    for key,turns in family.rows:
        i=key[0]
        B=decode_signed(tuple(zip((9,7),turns)),bound)
        assert B==sigs[i].B
        answer.append((i,B,B%3==0,B%9==0))
    return epoch,tuple(answer)
