"""Marked root skeleton, induced inverse-return map, primal carrier and Gamma ports."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sceleti_spline",
    HERE.parent / "principia_convolutionis_ternariae" / "spline.py")
CT = importlib.util.module_from_spec(spec)
spec.loader.exec_module(CT)
CC = CT.CC


def S(x, k=1):
    if type(k) is not int or k < 0:
        raise ValueError("nonnegative integral sibling height")
    return (4**k*(3*x+1)-1)//3 if type(x) is int else (4**k*(3*x+1)-1)/3


def I(y):
    if type(y) is not int or y <= 0 or y % 2 == 0 or y % 3 == 0:
        raise ValueError("positive odd ternary unit required")
    a=2 if y%3==1 else 1
    return (2**a*y-1)//3,a


def sibling_mod(c,k,h):
    if k < 0 or h < 0:
        raise ValueError("nonnegative index and depth")
    Q=3**h
    return ((pow(4,k,3*Q)*(3*c+1)-1)%(3*Q))//3


def index_mod(c,x,h):
    """Exact ternary digit lift, not enumeration of the whole aperture."""
    if h < 0:
        raise ValueError("nonnegative depth")
    k=0
    for j in range(h):
        choices=[k+t*3**j for t in range(3)
                 if sibling_mod(c,k+t*3**j,j+1)==x%3**(j+1)]
        if len(choices)!=1:
            raise ArithmeticError("broken ternary chart")
        k=choices[0]
    return k


def height_address(x, cap):
    """Return exact root-to-leaf sibling heights, or None if not witnessed."""
    if x <= 0 or x%2==0 or cap<0:
        raise ValueError("positive odd source and nonnegative budget")
    out=[]
    seen=set()
    while x!=1 and len(out)<cap and x not in seen:
        seen.add(x)
        y,a=CC.step(x)
        c,a0=I(y)
        h=(a-a0)//2
        assert a==a0+2*h and S(c,h)==x
        out.append(h);x=y
    return tuple(reversed(out)) if x==1 else None


def from_address(address):
    x=1; trail=[x]
    for j,h in enumerate(address):
        if type(h) is not int or h<0 or (j==0 and h==0):
            raise ValueError("noncanonical root word")
        c,a=I(x)
        x=S(c,h);trail.append(x)
    return x,tuple(trail)


def marked_block(anchor,cap=1000):
    """S jump followed by minimal I until a ternary-zero leaf; retain all marks."""
    if anchor<=0 or anchor%2==0 or (anchor!=1 and anchor%3!=0) or cap<0:
        raise ValueError("root or positive odd ternary-zero anchor")
    y=S(anchor);path=[y];a=[]
    while y%3 and len(a)<cap:
        y,v=I(y);path.append(y);a.append(v)
    done=y%3==0
    word=tuple(reversed(a))
    n,A,C,_,_=CC.mark(word)
    assert CC.apply(word,y)==path[0]
    return dict(anchor=anchor,path=tuple(path),inverse_depths=tuple(a),
                forward_word=word,A=A,C=C,complete=done,
                next_anchor=y if done else None)


def return_cylinder(b):
    """After the compulsory I_2(S(3u))=16u+1, marked minimal depths b.
    Terminal multiple of 3 imposes one exact residue u mod 3^(len(b)+1).
    """
    b=tuple(b)
    if any(a not in (1,2) for a in b):
        raise ValueError("minimal depths only")
    n,A,C,_,_=CC.mark(tuple(reversed(b)))
    Q=3**(n+1)
    r=((C-2**A)*pow(16*2**A,-1,Q))%Q
    # induced quotient coordinate of the new anchor, including affine shift
    intercept=(2**A*(16*r+1)-C)//Q
    assert (2**A*(16*r+1)-C)%Q==0
    return dict(residue=r,modulus=Q,slope=16*2**A,intercept=intercept,
                A=A,C=C)


def return_from_word(u,b):
    info=return_cylinder(b)
    if u<=0 or u%2==0 or u%info["modulus"]!=info["residue"]:
        raise ValueError("outside legal positive anchor cylinder")
    t=(u-info["residue"])//info["modulus"]
    return info["slope"]*t+info["intercept"]


def return_mass(r):
    if r<0:
        raise ValueError("nonnegative number of extra inverses")
    return F(2**r,3**(r+1))


def primal_coefficients(n):
    """Exact PQ angular transfer 2/(1-t+t²/2)."""
    if n<0:raise ValueError("nonnegative count")
    out=[]
    for j in range(n):
        out.append(F(2) if j<2 else out[-1]-out[-2]/2)
    return out


def primal_rail_coefficient(c,k,j):
    if k<0 or not 0<=j<4:
        raise ValueError("block address")
    return F((-1)**k*(3*c+1),3*S(c,k)+1)*(F(2),F(2),F(1),F(0))[j]


def primal_potential(x):
    x=F(x)
    if x<1:raise ValueError("positive arithmetic chart x>=1")
    return (x*x+2*x-1)/(x*x+1)


def primal_forms(x):
    x=F(x)
    if x<1:raise ValueError("positive arithmetic chart x>=1")
    return 4/(1+x*x), 2*((2*x+2)/(x*x+2*x-1)-2*x/(x*x+1))


def primal_phase(x):
    x=F(x)
    if x<1:raise ValueError("positive arithmetic chart x>=1")
    a=(1-x*x)/(1+x*x);b=2*x/(1+x*x)
    return b*b-a*a,-2*a*b


def gaussian_product(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def phase_difference(x,y):
    a=primal_phase(y);b=primal_phase(x)
    return gaussian_product(a,(b[0],-b[1]))


def cyclic_gamma(Q,q,s):
    """Exact finite cyclic GC normalized order, s nonnegative integer."""
    q=F(q)
    if Q<1 or not 0<q<1 or type(s) is not int or s<0:
        raise ValueError("finite clock, contracting parameter, integer order")
    kernel=[(1-q)*q**j/(1-q**Q) for j in range(Q)]
    out=[F(1)]+[F(0)]*(Q-1)
    for _ in range(s):
        out=[sum(out[j]*kernel[(k-j)%Q] for j in range(Q)) for k in range(Q)]
    return out


def signed_gamma(Q,q,s):
    """Anti-periodic projection of doubled 2Q clock, preserving the two rails."""
    full=cyclic_gamma(2*Q,q,s)
    return [full[j]-full[j+Q] for j in range(Q)]


def marked_turn(R,v,h):
    Q=3**h
    return CT.masked_ternary(R,v,Q)


def margin_cone(w,x,eta=1):
    n,A,C,_,_=CC.mark(w)
    return (2**A-3**n)*x-C*eta


def certified_interval(w,lo,hi):
    """Same actual word at BOTH endpoints; tests exact cylinder, not all odds."""
    if lo>hi or lo<=0 or lo%2==0 or hi%2==0:
        raise ValueError("ascending positive odd interval")
    r,M=CC.cylinder(w)
    if lo%M!=r or hi%M!=r:
        raise ValueError("endpoints not in common legal word cylinder")
    return min(margin_cone(w,lo),margin_cone(w,hi))>0,M


def primal_source_rows(n):
    """Authentic PQ-03/04 eight-tap angular and radial projections, zero origins."""
    p_ang=(F(2),F(2),F(1),F(0),F(-1,2),F(-1,2),F(-1,4),F(0))
    p_rad=(F(2),F(-2),F(-1),F(-2),F(-1,2),F(-1,2),F(1,4),F(0))
    Y=Z=F()
    for j in range(1,n+1):
        angle=tuple(v/(8*(j-1)+i+1) for i,v in enumerate(p_ang))
        radial=tuple(v/(8*(j-1)+i+1) for i,v in enumerate(p_rad))
        Y=16*Y+sum(angle);Z=16*Z+sum(radial)
        yield j,Y,Z,angle,radial


def compose_returns(words):
    """Exact ordered joining of labelled full-branch return cylinders."""
    r,Q,a,d=0,1,1,0
    journal=[]
    for b in words:
        c=return_cylinder(b)
        R,P,A,D=c['residue'],c['modulus'],c['slope'],c['intercept']
        t0=((R-d)*pow(a,-1,P))%P
        high=(a*t0+d-R)//P
        assert (a*t0+d-R)%P==0
        r,Q,a,d=r+Q*t0,Q*P,A*a,A*high+D
        journal.append(dict(word=tuple(b),local=c,join_digit=t0,
                            residue=r,modulus=Q,slope=a,intercept=d))
    return dict(residue=r,modulus=Q,slope=a,intercept=d,journal=journal)
