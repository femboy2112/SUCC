"""Norm-six marked Pisot compiler for the authentic positive Collatz carrier.

No point-identification or fixed-source conjugacy is assumed. Integer
arithmetic throughout; the quadratic field is represented as a+b*beta.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from pathlib import Path
from itertools import accumulate
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.ascensio_observers import (
    gamma, gamma_input_depths, first_birth, masked_family, talisman_turn,
)
OM_PATH = ROOT / "research/2026-12-11/oily_macaroni_collatz_moonshot"
sys.path.insert(0, str(OM_PATH))
from om_core import orbit, parity_word, P_word, v2
sys.path.remove(str(OM_PATH))


@dataclass(frozen=True)
class ZBeta:
    """Exact Z[beta], beta^2=7 beta+6. Conjugation beta -> 7-beta."""
    a: int = 0
    b: int = 0

    def __post_init__(self):
        if type(self.a) is not int or type(self.b) is not int:
            raise ValueError("integral coefficients required")

    def __add__(self, other):
        return ZBeta(self.a+other.a, self.b+other.b)

    def __sub__(self, other):
        return ZBeta(self.a-other.a, self.b-other.b)

    def __mul__(self, other):
        a,b,c,d = self.a,self.b,other.a,other.b
        return ZBeta(a*c+6*b*d, a*d+b*c+7*b*d)

    def conj(self):
        return ZBeta(self.a+7*self.b, -self.b)

    def norm(self):
        return self.a*self.a+7*self.a*self.b-6*self.b*self.b

    def div_beta(self):
        q,r = divmod(self.a,6)
        if r:
            raise ValueError("not divisible by beta")
        return ZBeta(self.b-7*q,q)

    def digits(self, k):
        """Least-significant first; return fixed-depth digits AND exact tail."""
        depth(k)
        z=self; ds=[]
        for _ in range(k):
            d=z.a%6
            ds.append(d)
            z=(z-ZBeta(d)).div_beta()
        return tuple(ds),z

    @classmethod
    def from_digits(cls, digits, tail):
        if not isinstance(tail,ZBeta):
            raise ValueError("unwrapped tail required")
        z=tail
        for d in reversed(digits):
            if type(d) is not int or not 0<=d<6:
                raise ValueError("canonical sextary digit required")
            z=BETA*z+cls(d)
        return z


BETA=ZBeta(0,1)
BETA_BAR=ZBeta(7,-1)


def depth(k):
    if type(k) is not int or k<0:
        raise ValueError("nonnegative integral precision required")


def ordp(z,p):
    if p not in (2,3):
        raise ValueError("selected norm-six port required")
    z=Q(z)
    if not z:
        return None
    def v(a):
        a=abs(a);k=0
        while a%p==0:
            a//=p;k+=1
        return k
    return v(z.numerator)-v(z.denominator)


def root(p,k):
    """Unique Hensel root 0 mod p of t^2-7t-6, at precision p^k."""
    depth(k)
    if p not in (2,3):
        raise ValueError("selected port required")
    r,q=0,p
    for _ in range(max(0,k-1)):
        candidates=[r+j*q for j in range(p) if ((r+j*q)**2-7*(r+j*q)-6)%(p*q)==0]
        if len(candidates)!=1:
            raise ArithmeticError("Hensel uniqueness failed")
        r=candidates[0];q*=p
    return r


def crt(r2,r3,k2,k3):
    depth(k2);depth(k3)
    a,b=2**k2,3**k3
    if not 0<=r2<a or not 0<=r3<b:
        raise ValueError("canonical local residues required")
    return r2+a*((r3-r2)*pow(a,-1,b)%b)


def ports(z,k2,k3):
    return ((z.a+z.b*root(2,k2))%2**k2,
            (z.a+z.b*root(3,k3))%3**k3)


def integer_class(z,k):
    """The canonical INTEGER representative mod beta^k, not base-6 digits."""
    return crt(*ports(z,k,k),k,k)


def exact_div_pow(z,k):
    depth(k)
    for _ in range(k):
        z=z.div_beta()
    return z


def signed_lift(r2,r3,k2,k3,bound):
    if type(bound) is not int or bound<0:
        raise ValueError("nonnegative integer bound required")
    r=crt(r2,r3,k2,k3);m=2**k2*3**k3
    if m<=2*bound:
        raise ValueError("unpaid signed interval aperture")
    if r>m//2:
        r-=m
    if abs(r)>bound:
        raise ValueError("residue outside certified bound")
    return r


def rank_element(V,n):
    """Growing eigen-coordinate; its conjugate is the real differential."""
    if type(V) is not int or type(n) is not int:
        raise ValueError("unwrapped ranks required")
    return ZBeta(V-7*n,n)


def unrank(z):
    return z.a+7*z.b,z.b


def sigma(word):
    out=[]
    for a in word:
        if type(a) is not int or a<1:
            raise ValueError("positive valuation label required")
        out.extend((13,)+(7,)*(a-1))
    return tuple(out)


def unsigma(word):
    out=[]
    for a in word:
        if type(a) is not int or a not in (7,13):
            raise ValueError("outside substitution alphabet")
        if a==13:
            out.append(1)
        elif out:
            out[-1]+=1
        else:
            raise ValueError("missing delimiter")
    return tuple(out)


def sigma_mark(word):
    """Closed block formula, independent of expanded-word carry."""
    out=Affine23()
    for a in word:
        if type(a) is not int or a<1:
            raise ValueError("positive valuation required")
        q,r=divmod(128**(a-1)-3**(a-1),125)
        if r:
            raise ArithmeticError("geometric sum failed")
        out=out.then(Affine23(a,7*a+6,3**(a-1)+8192*q))
    return out


def bits(word):
    out=[]
    for a in word:
        if type(a) is not int or a<1:
            raise ValueError("positive valuation required")
        out.extend((1,)+(0,)*(a-1))
    return tuple(out)


def decode(n,V,C):
    """Inverse full positive carry: strip first valuation; last uses budget."""
    if any(type(z) is not int for z in (n,V,C)) or not 0<=n<=V:
        raise ValueError("bad integer rank")
    if n==0:
        if V or C:
            raise ValueError("invalid empty mark")
        return ()
    w=[]
    while n>1:
        r=C-3**(n-1)
        if r<=0:
            raise ValueError("invalid carry")
        a=v2(r)
        if a<1 or V-a<n-1:
            raise ValueError("carry outside valuation budget")
        w.append(a);V-=a;n-=1;C=r//2**a
    if C!=1 or V<1:
        raise ValueError("invalid final letter")
    return tuple(w+[V])


def pair_normalized(C,n,V,k2,k3):
    """Independent unit transports on the TWO selected beta-adic ports."""
    depth(k2);depth(k3)
    if type(C) is not int or not 0<=n<=V:
        raise ValueError("positive carry rank required")
    return (C*pow(3**n,-1,2**k2)%2**k2,
            C*pow(2**V,-1,3**k3)%3**k3)


def undo_normalized(r2,r3,n,V,k2,k3):
    if not 0<=r2<2**k2 or not 0<=r3<3**k3:
        raise ValueError("canonical residues required")
    return crt(r2*3**n%2**k2,r3*2**V%3**k3,k2,k3)


def carry_max(n,V):
    if not 0<=n<=V or (n==0 and V):
        raise ValueError("bad rank")
    return 0 if n==0 else 3**(n-1)+2**(V-n+1)*(3**(n-1)-2**(n-1))


def replay_ports(n,V,normalized):
    """Rectangular full rank aperture (V,n), not necessarily minimal."""
    r2,r3=normalized
    C=undo_normalized(r2,r3,n,V,V,n)
    if C>carry_max(n,V):
        raise ValueError("carry exceeds rank bound")
    w=decode(n,V,C)
    if Affine23.word(w)!=Affine23(n,V,C):
        raise ValueError("not an authentic formal word")
    return C,w


def source_cylinder(word):
    """Smallest positive odd source for this word and an odd terminal."""
    bits(word)
    m=Affine23.word(word)
    q=2**(m.V+1)
    return ((2**m.V-int(m.C))*pow(3**m.n,-1,q))%q


def actual(source,word,source_id="Pisot audit",epoch=0):
    """Full marked replay and independent shortened Oily-Macaroni verification."""
    word=tuple(word)
    if not word:
        raise ValueError("nonempty history required")
    path=MarkedPath(diagonal(source,source_id,epoch),word)
    lifts=path.replay()
    if any(s.arch.denominator!=1 or s.loc!=(s.arch,s.arch) for s in lifts):
        raise ArithmeticError("nonintegral or off-diagonal marked replay")
    states=tuple(int(s.arch) for s in lifts)
    w=bits(word); cropped=tuple(orbit(source,len(w)))
    m=Affine23.word(word)
    C=int(m.C);n,V=m.n,m.V
    if (parity_word(source,V)!=w or P_word(w,3)!=C or
            Affine23.parity(w)!=m or
            tuple(cropped[i] for i in (0,*accumulate(word)))!=states):
        raise ArithmeticError("authentic shortened replay mismatch")
    # Chronological Gamma raw carry lane, including zero at clock 0.
    prefix=0;impulses=[0]
    for a in word:
        impulses.append(2**prefix)
        prefix+=a
    lane=gamma(tuple(impulses),1,3)
    if gamma(lane,-1,3)!=tuple(impulses):
        raise ArithmeticError("Gamma inverse failed")
    x=states[0];y=states[-1]
    if 2**V*y != 3**n*x+C or lane[-1]!=C:
        raise ArithmeticError("source and Gamma endpoints differ")
    pair=pair_normalized(C,n,V,V,n)
    if pair!=((-x)%2**V,y%3**n) or replay_ports(n,V,pair)!=(C,word):
        raise ArithmeticError("rectangular carry decoder failed")
    return dict(source_id=source_id,epoch=epoch,states=states,word=word,
                n=n,V=V,C=C,impulses=tuple(impulses),gamma=tuple(map(int,lane)),
                ports=pair,rank=rank_element(V,n))


def paid_ternary(C,k,epoch):
    """Actual TL mask on RAW integer carry; normalize only after observing."""
    depth(k)
    if k==0:
        return 0
    family=masked_family(epoch,((3,k),),{"raw carry":C})
    (((_,operand),(turn,)),)=family.rows
    if operand!=C or (3**k*turn).denominator!=1:
        raise ArithmeticError("mask provenance mismatch")
    return int(3**k*turn)


def gamma_precision(length):
    """Growing diagonal aperture 1..length. Native gamma sees unequal ports."""
    if length<1:
        raise ValueError("nonempty tape required")
    schedule=tuple(range(1,length+1))
    return (gamma_input_depths(schedule,2,1,3),
            gamma_input_depths(schedule,3,1,3))
