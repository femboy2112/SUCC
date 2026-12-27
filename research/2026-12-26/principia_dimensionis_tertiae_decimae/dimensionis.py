"""Marked 13-pair loop model, geometric fold and arithmetic/oscillator bridge."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import importlib.util
import sys
HERE=Path(__file__).resolve().parent
def load(name,path):
    sp=importlib.util.spec_from_file_location(name,path)
    x=importlib.util.module_from_spec(sp);sys.modules[name]=x;sp.loader.exec_module(x)
    return x
C=load("dimensionis_cordarum",HERE.parent/"principia_cordarum_arithmeticarum/cordarum.py")
V=load("dimensionis_virasoro",HERE/"virasoro.py")
GT,GC=C.GT,C.GC

def signed_trace(x,n):
    if type(x) is not int or not x%2 or type(n) is not int or n<0:
        raise ValueError("signed odd integer and nonnegative clock")
    xs=[x];w=[]
    for _ in range(n):
        t=3*x+1;a=(abs(t)&-abs(t)).bit_length()-1
        x=t//2**a;w.append(a);xs.append(x)
    return tuple(w),tuple(xs)

def signed_report(word,q):
    if type(q) is not int:raise ValueError("integral signed deck")
    l,r=C.report(word,0)
    return (*l[:2],q),(*r[:2],q)

def decode_signed(left,right):
    L,U,q=left;L1,W,r=right
    if type(q) is not int or type(r) is not int or q!=r:raise ValueError("signed deck mismatch")
    z=C.decode_reports((L,U,0),(L1,W,0))
    m=z["mark"];w=z["word"]
    x=z["x"]+2*m.P*q;y=z["y"]+2*m.H*q
    a,xs=signed_trace(x,m.n)
    if a!=w or xs[-1]!=y or m.on(x)!=y:raise ValueError("signed replay mismatch")
    E=55*m.n-34*m.V
    assert E==377*L-233*L1 and E+L1==29*(2*m.n-m.V)
    return dict(z,q=q,x=x,y=y,states=xs,E=E)

def loop(word):
    """Exact signed integer periodic-word test, if any. No exclusion assumed."""
    m=GT.mark(word)
    if not m.n:raise ValueError("nonempty word")
    D=m.P-m.H
    if m.C%D:return None
    x=m.C//D
    w,xs=signed_trace(x,m.n)
    assert w==tuple(word) and xs[-1]==x
    a=GT.address(m);q=((x-1)//2-a["U"])//m.P
    z=decode_signed(*signed_report(word,q));assert z["x"]==z["y"]==x
    assert m.V<=2*m.n
    assert (m.V==2*m.n)==(x==1)==(z["L1"]==-z["E"])
    return z

def root_lift(k):
    if type(k) is not int:raise ValueError("integer deck winding")
    # Negative k is the inverse arrow in the auxiliary based-loop cover,
    # not a negative Collatz orbit.
    P,H=Q(4)**k,Q(3)**k
    return dict(winding=k,P=P,H=H,C=P-H,L=8*k,L1=13*k,E=-13*k)

def root_then(a,b):
    k=a["winding"]+b["winding"]
    r=root_lift(k)
    assert (a["P"]*b["P"],a["H"]*b["H"],b["H"]*a["C"]+a["P"]*b["C"])==(r["P"],r["H"],r["C"])
    return r

def anomaly(p,lam=2):return 2*p+V.ghost_charge(lam)

def rank_compat(a):
    if type(a) is not int or a<1:raise ValueError("positive valuation")
    longitude=5*a+3;half_ghost=-V.ghost_charge(a)//2
    assert half_ghost-longitude==(a-2)*(6*a+1)
    return longitude,half_ghost

def pair_charge_phase(state,L):
    """Exact exponent in mu_24, with raw L retained by the record."""
    return V.charge(state)*L%24

# Q(zeta_24) exact cyclotomic coefficients (Phi_24=x^8-x^4+1).
def reduce24(a):
    a=list(map(Q,a))
    a.extend([Q()] * max(0,8-len(a)))
    for j in range(len(a)-1,7,-1):
        a[j-4]+=a[j];a[j-8]-=a[j]
    return tuple(a[:8])
ONE=reduce24((1,));ZERO=reduce24(())
def mul24(a,b):
    z=[Q()]*15
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return reduce24(z)
def zeta(k):
    if type(k) is not int:raise ValueError("integer phase winding")
    return reduce24([0]*(k%24)+[1])
def phase_gamma(longitudes,values,charge,s=Q(1,2),rho=Q(1,3)):
    """Nontrivial phase-gauge conjugation of actual inherited chronological GC."""
    if not values or len(longitudes)!=len(values):raise ValueError("finite aligned tape")
    raw=[mul24(zeta(-charge*L),v) for L,v in zip(longitudes,values)]
    f=[GC.apply(s,rho,[a[j] for a in raw]) for j in range(8)]
    return [mul24(zeta(charge*L),tuple(f[j][i] for j in range(8))) for i,L in enumerate(longitudes)]

def signed_gamma(word,q,state,s=Q(1,2),rho=Q(1,3)):
    out=decode_signed(*signed_report(word,q))
    raw,fil,inv=C.gamma_tape(word,s,rho)
    signed={"q":[q]*len(out["states"]),"x":list(out["states"])}
    a={k:GC.apply(s,rho,v) for k,v in signed.items()}
    assert all(GC.apply(-s,rho,v)==signed[k] for k,v in a.items())
    # Phase-dressed chronological lag sum acts in a fixed charge sector.
    vec=[reduce24((i+1,(-1)**i)) for i in range(len(out["states"]))]
    f=phase_gamma(raw["L"],vec,V.charge(state),s,rho)
    assert phase_gamma(raw["L"],f,V.charge(state),-s,rho)==vec
    return dict(record=out,raw=raw,filtered=fil,signed=signed,signed_filtered=a,phase=f)

def signed_ports(word,q,source):
    z=decode_signed(*signed_report(word,q))
    p=C.port(word,source)
    assert p["decoded"]==z["mark"].C and p["root_defect"]["decoded"]==z["mark"].F0
    result={}
    for k,v in (("q",q),("x",z["x"]),("y",z["y"]),("E",z["E"]),("L",z["L"]),("L1",z["L1"])):
        r=C.FR.DB.masked_seam(v,abs(v),source,81,(2*abs(v)).bit_length()+1)
        assert r["decoded"]==v;result[k]=r["decoded"]
    return result

def fold_pair(a,b):
    """Unnormalized even/odd algebraic fold, metric factor 1/2."""
    return a+b,a-b
def unfold_pair(e,o):return Q(e+o,2),Q(e-o,2)

def word_anomaly(word):
    """Declared additive chiral sector: L1 matter pairs, one bc(2,-1) per turn."""
    m=GT.mark(word);L,L1=C.phase_pair(m.V,m.n)
    E=55*m.n-34*m.V;c=2*L1+m.n*V.ghost_charge(2)
    assert c==10*(m.V-2*m.n) and 29*c==-10*(E+L1)
    return dict(n=m.n,V=m.V,L=L,L1=L1,E=E,c=c)

def word_L(word,m,state):
    """Additive oscillator realization; the full word is a separate fixed tag."""
    rank=word_anomaly(word);a,ghosts=state
    if len(ghosts)!=rank["n"]:raise ValueError("one ghost module per declared turn")
    z={(k,ghosts):v for k,v in V.matter_L(2*rank["L1"],m,a,True).items()} if rank["L1"] else {}
    for j,g in enumerate(ghosts):
        z=V.add(z,{(a,ghosts[:j]+(k,)+ghosts[j+1:]):v for k,v in V.ghost_L(m,g,2).items()})
    return z

def word_vacuum(word):return ((),tuple(() for _ in word))

from dataclasses import dataclass
@dataclass(frozen=True)
class Event:
    word:tuple
    q:int
    V:int
    n:int
    C:int
    L:int
    L1:int
    E:int
    states:tuple

def event(word,q):
    z=decode_signed(*signed_report(word,q));m=z["mark"]
    return Event(z["word"],q,m.V,m.n,m.C,z["L"],z["L1"],z["E"],z["states"])

def marked_L(m,state):
    """Sector tag is explicit and replayed; no alias merging on a modular quotient."""
    e,v=state
    if not isinstance(e,Event) or e!=event(e.word,e.q):
        raise ValueError("spoofed or incomplete marked event")
    return {(e,k):co for k,co in word_L(e.word,m,v).items()}

def marked_seam(m,state):
    """Two opposite orientation copies on the same *replayed* signed mark."""
    left,right,a,b=state
    if not isinstance(left,Event) or left!=right or left!=event(left.word,left.q):
        raise ValueError("not a common marked source")
    return {(left,right,x,y):v for (x,y),v in
            V.tensor_matter(left.L1,right.L1,m,(a,b)).items()}
