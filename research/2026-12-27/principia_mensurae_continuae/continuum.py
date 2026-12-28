"""Continuum address disintegration on the authentic marked integer carrier.

Exact marks, phase labels, rational bounds and Gamma/Talisman receipts.
Floating spectral evaluations are illustrative, not proof certificates.
All shortened histories are uncut; accelerated cylinders include next odd bit.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import sin, pi, gcd, ceil
from pathlib import Path
import cmath
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from observational_succ.marked_affine import Affine23
from observational_succ.ascensio_observers import gamma, masked_family, first_birth
for path in (HERE.parent / "principia_reticuli_pascaliani",
             HERE.parent / "principia_fibrationis_adelicae",
             ROOT / "research/2026-12-11/oily_macaroni_collatz_moonshot"):
    sys.path.insert(0, str(path))
from extremal_pascal import bucket, carry, safe_interval, safe_extremal
from fibration import Signal, deck
from om_core import T, parity_word, P_word, orbit
for _ in range(4):
    sys.path.pop(0)


@dataclass(frozen=True)
class Cylinder:
    bits: tuple
    r: int
    s: int
    L: int
    H: int
    C: int

    def __post_init__(self):
        mark = Affine23.parity(self.bits)
        if (self.L, self.H, self.C) != (2**mark.V, 3**mark.n, mark.C):
            raise ValueError("inconsistent chronological mark")
        if not 0 <= self.r < self.L or self.L*self.s != self.H*self.r+self.C:
            raise ValueError("invalid affine cylinder")

    @classmethod
    def word(cls, bits):
        mark = Affine23.parity(bits)
        L, H, C = 2**mark.V, 3**mark.n, int(mark.C)
        r = (-C * pow(H, -1, L)) % L
        return cls(bits, r, (H*r+C)//L, L, H, C)

    def then(self, later):
        """Composition of labelled partial affine maps, not label erasure."""
        return Cylinder.word(self.bits + later.bits)

    def extend(self, b):
        if type(b) is not int or b not in (0, 1):
            raise ValueError("binary letter required")
        d = (b-self.s) % 2
        return Cylinder(self.bits+(b,), self.r+self.L*d,
                        (3**b*(self.s+self.H*d)+b)//2,
                        2*self.L, 3**b*self.H, 3**b*self.C+b*self.L)

    def replay(self, x):
        if type(x) is not int or (x-self.r)%self.L:
            raise ValueError("source outside lawful cylinder")
        k = (x-self.r)//self.L
        return self.s+self.H*k

    def coordinate(self, t):
        return (Q(t)-self.r)/self.L

    def weight(self, t):
        return mask(t, self.r, self.L)


@dataclass(frozen=True)
class OddCylinder:
    """Exactly n accelerated steps, including the terminal odd-domain check."""
    word: tuple
    r: int
    s: int
    L: int
    H: int
    C: int
    B: int
    D: int

    @classmethod
    def from_word(cls, w):
        w = tuple(w)
        native = deck(w)
        sig = native.s
        bits = tuple(b for a in w for b in (1,)+(0,)*(a-1))
        c = Cylinder.word(bits)
        terminal = c.extend(1)
        assert (c.L,c.H,c.C)==(sig.P,sig.H,sig.C)
        assert terminal.r==2*native.U+1
        r=terminal.r
        s=(sig.H*r+sig.C)//sig.P
        assert s==2*native.W+1
        return cls(w,r,s,2*sig.P,2*sig.H,sig.C,sig.B,sig.D)

    def weight(self,t):
        return mask(t,self.r,self.L)


def kernel(u):
    if u == 0:
        return 1.0
    if u == int(u):
        return 0.0
    v=float(u)
    return (sin(pi*float(Q(u)-round(Q(u))))/(pi*v))**2


def mask(t,r,L):
    """Periodic Fejer/L mask; exact at integer sources, float elsewhere."""
    if type(L) is not int or L<1 or not 0<=r<L:
        raise ValueError("canonical residue and positive period required")
    u=Q(t)-r
    if u.denominator==1:
        return float(int(u)%L==0)
    u=(u+Q(L,2))%L-Q(L,2)
    return kernel(u)/kernel(u/L)


def coefficients(L,r):
    """Finite exact frequency, amplitude, phase-turn triples."""
    if type(L) is not int or L<1 or not 0<=r<L:
        raise ValueError("canonical residue and positive period required")
    return tuple((Q(j,L),Q(L-abs(j),L*L),Q(-j*r,L)%1)
                 for j in range(1-L,L))


def phase_terms(u,theta,base=0):
    """Exact two-line interpolation of a discrete character.
    theta is the fractional frequency; base is the retained origin turn.
    Returns (positive amplitude, phase turn), NOT a paid instrument reading.
    """
    theta=Q(theta)%1
    u,base=Q(u),Q(base)
    return ((1-theta,(base+theta*u)%1),
            (theta,(base+(theta-1)*u)%1))


def rail_character(t, rail, alpha=0, beta=0):
    """Joint exp(2pi i(alpha X + beta Y)), with one shared k."""
    u=(Q(t)-rail.r)/rail.L
    if Q(t).denominator==1 and u.denominator!=1:
        raise ValueError("conditioning on zero mass")
    alpha,beta=Q(alpha),Q(beta)
    return phase_terms(u,alpha*rail.L+beta*rail.H,
                       alpha*rail.r+beta*rail.s)


def complex_terms(terms):
    return sum(float(a)*cmath.exp(2j*pi*float(p)) for a,p in terms)


def visibility_sq(u,theta):
    theta=Q(theta)%1
    return 1-4*float(theta*(1-theta))*sin(pi*float(Q(u)%1))**2


def paid_turns(depth, operands, epoch=None):
    """Actual TL paired-comparison adapter on supplied integer operands.
    The finite menu is a simulation of paid turns, not infinite physical reads.
    """
    need=first_birth(3,depth)
    epoch=need if epoch is None else epoch
    result=masked_family(epoch,((3,depth),),dict(enumerate(operands)))
    d=3**depth
    receipts=[]
    for (i,x),(turn,) in result.rows:
        assert turn==Q(x%d,d)
        receipts.append(dict(operand=x,turn=str(turn),epoch=epoch,
                             earliest_epoch=need,depth=depth,index=i))
    return receipts


def gamma_lanes(bits, order=Q(3,2), rho=3):
    """Chronological Gamma on bounded-at-fixed-horizon complete raw lanes."""
    c=Cylinder.word(())
    marks=[c]
    for b in bits:
        c=c.extend(b);marks.append(c)
    lanes=dict(P=tuple(m.L for m in marks),H=tuple(m.H for m in marks),
               C=tuple(m.C for m in marks),r=tuple(m.r for m in marks),
               s=tuple(m.s for m in marks),bits=(0,)+bits)
    out={}
    for label,raw in lanes.items():
        dressed=gamma(raw,order,rho)
        assert gamma(dressed,-order,rho)==raw
        out[label]=dict(raw=raw,dressed=dressed)
    return out


def address_prefix(x,n):
    """Exact finite Cantor address, with tail uncertainty <=3^-n."""
    w=parity_word(x,n)
    return sum((Q(2*b,3**(j+1)) for j,b in enumerate(w)),Q())


def survivor_cells(n,floor=13):
    """Disjoint accelerated source rails of the RP safe maximum-carry tree.

    Enumerate all lawful candidates under the inherited FR strict rank bound
    55*j-34*V>0 for x>=13. No arbitrary source cap or floating comparisons.
    """
    if type(n) is not int or n<0 or floor<13:
        raise ValueError("nonnegative depth and certified floor>=13 required")
    layer=[((),0,0,safe_interval((),floor))]
    for j in range(1,n+1):
        nxt=[]
        for w,V,C,_ in layer:
            for a in range(1,(55*j-1)//34-V+1):
                u=w+(a,);v=V+a;c=3*C+2**V
                record=bucket(j,v,c%3**j)
                if record is None or record.carry!=c:
                    continue
                I=safe_interval(u,floor)
                if I is not None:
                    nxt.append((u,v,c,I))
        layer=nxt
    for w,V,C,I in layer:
        rail=OddCylinder.from_word(w)
        assert rail.L==I["stride"] and rail.r==I["t"] and rail.C==C
        yield w,I


def points_through(cells, cap):
    """All actual source integers in the disjoint cylinders through cap."""
    out=set()
    for _,I in cells:
        q=I["lower"]
        end=(cap-I["t"])//I["stride"]
        if I["upper"] is not None:end=min(end,I["upper"])
        for k in range(q,end+1):
            x=I["t"]+I["stride"]*k
            if x in out:raise AssertionError("cylinder overlap")
            out.add(x)
    return out


def reciprocal_bounds(first,stride,count=None,terms=8,power=2):
    """Exact integral-test bounds on sum (2(first+stride*j)-1)^(-power).

    count=None means an infinite progression. Bounds are rational, with
    no zeta evaluation or floating precision needed.
    """
    if first<1 or stride<1 or terms<0 or type(power) is not int or power<2 or (count is not None and count<0):
        raise ValueError("positive source/stride and nonnegative counts")
    m=terms if count is None else min(terms,count)
    total=sum((Q(1,(2*(first+stride*j)-1)**power) for j in range(m)),Q())
    if count==m:return total,total
    a=2*(first+stride*m)-1;b=2*stride
    if count is None:
        integral=Q(1,b*(power-1)*a**(power-1))
        return total+integral,total+Q(1,a**power)+integral
    k=count-m
    lo=Q(1,b*(power-1))*(Q(1,a**(power-1))-Q(1,(a+b*k)**(power-1)))
    hi=Q(1,a**power)+Q(1,b*(power-1))*(Q(1,a**(power-1))-Q(1,(a+b*(k-1))**(power-1)))
    return total+lo,total+hi


def survivor_mass(cells,terms=8,bits=64,power=2):
    """Certified interval in Q for W_{n,p}=sum_{x in S_n}(2x-1)^(-p).
    Round each interval OUTWARD to a dyadic grid before addition.
    """
    grid=2**bits;lo=hi=0
    for _,I in cells:
        count=None if I["upper"] is None else I["upper"]-I["lower"]+1
        L,U=reciprocal_bounds(I["first"],I["stride"],count,terms,power)
        lo+=(L*grid).__floor__();hi+=ceil(U*grid)
    return Q(lo,grid),Q(hi,grid)


def cap_excluded(upper,cap):
    """A strict aperture: any survivor <=cap contributes >= (2cap-1)^-2."""
    if cap<1:raise ValueError("positive cap")
    return upper<Q(1,(2*cap-1)**2)

def odd_tail_upper(m,power):
    """Upper bound for every subset of odd integers >=m, m odd."""
    if m<1 or m%2!=1 or type(power) is not int or power<2:
        raise ValueError("odd positive floor and integer power>=2 required")
    a=2*m-1
    return Q(1,a**power)+Q(1,4*(power-1)*a**(power-1))


def pin_minimum(lo,hi,power,floor=13,cap=1001):
    """Decode the unique smallest surviving odd seed from analytic bounds only.

    Assume the measured positive moment belongs to an arbitrary subset of
    odd integers >= floor. None means inadequate bounds/aperture, not empty.
    No knowledge of the underlying enumerated cell or seed is used here.
    """
    if floor%2!=1 or floor<1 or cap<floor or not 0<=lo<=hi:
        raise ValueError("valid interval and odd positive floor required")
    for m in range(floor,cap+1,2):
        if (m==floor or hi<Q(1,(2*m-5)**power)) and lo>odd_tail_upper(m+2,power):
            return m
    return None
