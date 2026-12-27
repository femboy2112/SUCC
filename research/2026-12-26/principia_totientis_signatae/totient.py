"""Signed Cayley/totient transport on authenticated accelerated Collatz words."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import prod
from pathlib import Path
import importlib.util
import sys

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location(
    "totient_limitis", HERE.parent / "principia_limitis_causalis/limitis.py")
LC = importlib.util.module_from_spec(sp)
sys.modules[sp.name] = LC
sp.loader.exec_module(LC)
PP, DB, GC = LC.PP, LC.DB, LC.GC


def cayley(q):
    q = F(q)
    if q <= 0:
        raise ValueError("positive ratio")
    return (1-q)/(1+q)


def add(b, d):
    b, d = F(b), F(d)
    if abs(b) >= 1 or abs(d) >= 1:
        raise ValueError("open Cayley interval")
    return (b+d)/(1+b*d)


@dataclass(frozen=True)
class Chart:
    b: F = F(0)
    k: F = F(0)

    def __post_init__(self):
        if abs(self.b) >= 1:
            raise ValueError("open slope chart")

    @classmethod
    def of(cls, P, H, C):
        if min(P, H) <= 0:
            raise ValueError("positive diagonal")
        return cls(F(P-H, P+H), F(C, P+H))

    def affine(self):
        return (1-self.b)/(1+self.b), 2*self.k/(1+self.b)

    def then(self, other):
        """Earlier chart followed by later chart, with transported affine carry."""
        b, k, d, l = self.b, self.k, other.b, other.k
        den = 1+b*d
        return Chart((b+d)/den, ((1-d)*k+(1+b)*l)/den)

    def inverse(self):
        return Chart(-self.b, -self.k)

    def signed(self, x):
        x = F(x)
        h, c = self.affine()
        if min(x, h*x+c) <= 0:
            raise ValueError("positive endpoint chart")
        return (self.b*x-self.k)/(x+self.k)


def word_chart(w):
    return Chart.of(w.P, w.H, w.C)


def prime_factors(N):
    if type(N) is not int or N < 1:
        raise ValueError("positive integer")
    out = []
    p = 2
    while p*p <= N:
        if N % p == 0:
            out.append(p)
            while N % p == 0:
                N //= p
        p += 1
    if N > 1:
        out.append(N)
    return tuple(out)


def phi_psi(N):
    ps = prime_factors(N)
    phi = N*prod((F(p-1,p) for p in ps), start=F(1))
    psi = N*prod((F(p+1,p) for p in ps), start=F(1))
    return int(phi), int(psi)


def parity_bank(N, s=1, t=1):
    """Independent prime-clock parity law; t is Euler exponent, s Gamma shape."""
    if type(s) is not int or s < 1 or type(t) is not int or t < 1:
        raise ValueError("positive integer shape and Euler exponent")
    ps = prime_factors(N)
    local = {}
    joint = {(): F(1)}
    for p in ps:
        q = F(1,p**t)
        b = cayley(q)
        local[p] = b**s
        even, odd = LC.cyclic_gamma(q,2,s)
        assert even-odd == b**s
        joint = {key+(a,): v*w for key,v in joint.items()
                 for a,w in enumerate((even,odd))}
    signed = sum(((-1)**sum(key)*v for key,v in joint.items()),F())
    collision = prod((GC.bilateral_integer(s,F(1,p**t),0) for p in ps),start=F(1))
    assert signed == prod(local.values(),start=F(1))
    if s == t == 1:
        phi, psi = phi_psi(N)
        assert signed == F(phi,psi) == collision
    return dict(primes=ps,local=local,joint=joint,signed=signed,collision=collision)


def history(x,n,s=F(1,2),q=F(1,3)):
    """Full signed transport, native Gamma inversion, rooted wrapping and quotient."""
    xs, aa = LC.raw_history(x,n)
    rows = PP.journal((x-1)//2,n,False)
    w = PP.Word()
    charts = [Chart()]
    P,H,C = [1],[1],[0]
    rho = F(1)
    local_actual = F()
    local_slope = F()
    local_carry = F()
    carries = [F()]
    for i,r in enumerate(rows):
        a = aa[i]
        w = r["word"]
        charts.append(charts[-1].then(Chart.of(2**a,3,1)))
        assert charts[-1] == word_chart(w)
        P.append(w.P); H.append(w.H); C.append(w.C)
        y,z = xs[i:i+2]
        rho *= F(3*y+1,3*y)
        local_actual = add(local_actual,cayley(F(z,y)))
        local_slope = add(local_slope,cayley(F(3,2**a)))
        local_carry = add(local_carry,cayley(F(3*y+1,3*y)))
        assert local_slope == charts[-1].b
        assert local_carry == cayley(rho)
        assert local_actual == add(local_slope,local_carry) == charts[-1].signed(x)
        assert F(z,x) == F(w.H,w.P)*rho
        carries.append(rho-1)
    # Native affine Gamma forcing, exact integer carry at each chronology.
    assert GC.apply(1,F(3),[0]+P[:-1]) == C
    D = [(p-h)*x-c for p,h,c in zip(P,H,C)]
    S = [(p+h)*x+c for p,h,c in zip(P,H,C)]
    R = [p*(y-1) for p,y in zip(P,xs)]
    raw = dict(P=P,H=H,C=C,D=D,S=S,R=R,rho_minus_one=carries,
               b=[c.b for c in charts],k=[c.k for c in charts])
    raw = {k:list(map(F,v)) for k,v in raw.items()}
    transformed = {k:GC.apply(s,F(q),v) for k,v in raw.items()}
    assert all(GC.apply(-F(s),F(q),v)==raw[k] for k,v in transformed.items())
    assert all(d==p*(x-y) and z==p*(x+y) and d% (2*p)==0
               for d,z,p,y in zip(D,S,P,xs))
    assert all(F(d,z)==c.signed(x) for d,z,c in zip(D,S,charts))
    assert R==LC.wrapping(x,n)["scaled_residue"]
    return dict(x=xs,labels=aa,word=w,rows=rows,charts=charts,
                rho=rho,D=D,S=S,R=R,raw=raw,transformed=transformed,
                quotient=PP.gamma_channels(rows,s,q))


def talisman(h,source,odd_q=81):
    """Decode actual signed numerator, not a scalar-only proxy."""
    D,S=h["D"][-1],h["S"][-1]
    packet=DB.masked_seam(D,S,source,odd_q,(2*S).bit_length()+1)
    assert packet["decoded"] == D
    if h["x"][0]%3:
        native=PP.anchor_bridge((h["x"][0]-1)//2,h["rows"])
        assert native["margin"] == D and native["C"] == h["word"].C
    else:
        native=None
    return dict(packet=packet,native=native,signed=F(D,S))


def co_terminal(left,right,q):
    r=PP.merger_at(left,right,q)
    if r is None:
        return None
    x,y,z=2*r["left"]+1,2*r["right"]+1,2*r["end"]+1
    b,d=word_chart(left).signed(x),word_chart(right).signed(y)
    mark=add(b,-d)
    assert mark==F(x-y,x+y)
    return dict(r,x=x,y=y,z=z,signed=mark)


def tail_threshold(w):
    """Least nonnegative payload for which strict descent holds on the whole tail."""
    A,B=w.P-w.H,w.U-w.W
    if A<=0:
        return None
    return max(0,(-B)//A+1)


def finite_descent(x,budget):
    """Bounded exact check for strict descent, or the already-known root."""
    if x==1:
        return 0
    y=x
    for j in range(1,budget+1):
        y,_=LC.literal(y)
        if y<x:
            return j
    return None


def cylinder_certificate(w,exception_cap,budget):
    """Uniform least-counterexample exclusion, patching only finite exceptional seeds."""
    t=tail_threshold(w)
    if t is None or t>exception_cap:
        return None
    exceptions=[]
    for q in range(t):
        x=2*w.source(q)+1
        k=finite_descent(x,budget)
        if k is None:
            return None
        exceptions.append((q,x,k))
    return dict(threshold=t,exceptions=exceptions)


def cover(depth,cap,exception_cap,budget):
    """Prefix-free bounded valuation tree. Omitted children retain exact mass."""
    front=[PP.Word()]
    hits=[];rounds=[];mass=F();omitted=F()
    for d in range(1,depth+1):
        new=[];patches=0;hit=0;dmass=F()
        for w in front:
            omitted+=F(1,w.P*2**cap)
            for a in range(1,cap+1):
                v=w.extend(a)[0]
                cert=cylinder_certificate(v,exception_cap,budget)
                if cert is None:
                    new.append(v)
                else:
                    hit+=1;patches+=len(cert["exceptions"])
                    dmass+=F(1,v.P)
                    hits.append((v,cert))
        mass+=dmass
        live=sum((F(1,w.P) for w in new),F())
        assert mass+omitted+live==1
        rounds.append(dict(depth=d,hits=hit,patched_seeds=patches,
                           mass=mass,omitted=omitted,live=live,live_words=len(new)))
        front=new
    return hits,rounds


def projective_counts(N):
    """Oriented projective chart counts, via local prime-power charts."""
    ps=prime_factors(N)
    bank={():1}
    for p in ps:
        m=p
        while N%(m*p)==0:
            m*=p
        # (a:1) with a arbitrary; (1:b) with b in pR.
        bank={key+(a,): v*c for key,v in bank.items()
              for a,c in enumerate((m,m//p))}
    plus=sum(v for k,v in bank.items() if sum(k)%2==0)
    minus=sum(v for k,v in bank.items() if sum(k)%2)
    phi,psi=phi_psi(N)
    assert plus-minus==phi and plus+minus==psi
    assert F(plus-minus,plus+minus)==parity_bank(N)["signed"]
    return dict(bank=bank,plus=plus,minus=minus,phi=phi,psi=psi)


def haar_gamma_signs(q,s=1):
    """Haar initial binary index, independent exogenous Gamma turn budget.
    Not a stochastic model of a fixed ordinary integer's future.
    """
    q=F(q)
    if not 0<q<1 or type(s) is not int or s<1:
        raise ValueError("positive integral shape, geometric discount")
    n=cayley(q)**s
    V=((1-q)/(1+q/3))**s
    joint=((1-q)/(1-q/3))**s
    # Inverse Walsh for bits (V mod 2, n mod 2).
    cells={(a,b):(1+(-1)**a*V+(-1)**b*n+(-1)**(a+b)*joint)/4
           for a in (0,1) for b in (0,1)}
    assert min(cells.values())>=0 and sum(cells.values())==1
    return dict(V=V,n=n,joint=joint,cells=cells,independent=V*n)


def haar_finite_probe(q,s,depth,cap):
    """Exhaustive exact finite cylinder bank with unresolved mass."""
    q=F(q)
    front=[PP.Word()]
    cells={(a,b):F() for a in (0,1) for b in (0,1)}
    for n,c in enumerate(GC.coefficients(s,depth+1)):
        wgt=(1-q)**s*c*q**n
        for w in front:
            cells[w.V%2,n%2]+=wgt/w.P
        if n<depth:
            front=[w.extend(a)[0] for w in front for a in range(1,cap+1)]
    tail=1-sum(cells.values())
    exact=haar_gamma_signs(q,s)["cells"]
    assert all(cells[k]<=exact[k]<=cells[k]+tail for k in cells)
    return cells,tail
