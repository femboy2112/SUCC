"""Marked arithmetic/modular common refinement, not a physical string model."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd, factorial
from pathlib import Path
import importlib.util
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m

FR = load("cordarum_fibren", HERE.parent / "principia_renormalizationis_fibonaccianae/fibren.py")
GT, GC = FR.GT, FR.GC
CU = load("cordarum_native_cucc", ROOT / "observational_succ/cucc.py")

I=(1,0,0,1); S=(0,-1,1,0); T=(1,1,0,1); R=(0,-1,1,1)
FIB=(1,1,1,0)

def mm(a,b):
    p,q,r,s=a; u,v,w,z=b
    return p*u+q*w,p*v+q*z,r*u+s*w,r*v+s*z

def mpow(a,k):
    if type(k) is not int or k<0: raise ValueError("nonnegative power")
    out=I
    while k:
        if k&1: out=mm(out,a)
        a=mm(a,a); k>>=1
    return out

@dataclass(frozen=True)
class Lift:
    """Mp2(Z) normal form u^c alternating s/r syllables; u=s²=r³, |u|=4."""
    c:int=0
    runs:tuple=()
    def __post_init__(self):
        if type(self.c) is not int or not 0<=self.c<4 or type(self.runs) is not tuple:
            raise ValueError("canonical central exponent and syllables")
        last=None
        for g,k in self.runs:
            if g not in ("s","r") or g==last or type(k) is not int or not 1<=k<(2 if g=="s" else 3):
                raise ValueError("noncanonical syllable")
            last=g
    def mul(self,other):
        c=self.c+other.c; a=list(self.runs)
        for g,k in other.runs:
            order=2 if g=="s" else 3
            if a and a[-1][0]==g:
                k+=a.pop()[1]
            z,k=divmod(k,order); c+=z
            if k: a.append((g,k))
        return Lift(c%4,tuple(a))
    def power(self,k):
        if type(k) is not int or k<0: raise ValueError("nonnegative power")
        out=Lift();a=self
        while k:
            if k&1:out=out.mul(a)
            a=a.mul(a);k>>=1
        return out
    def char(self):
        """Exponent in mu_24 for Dedekind eta, canonical lifted roots."""
        return (-6*self.c-sum((3 if g=="s" else 2)*k for g,k in self.runs))%24
    def matrix(self):
        ans=mpow((-1,0,0,-1),self.c)
        for g,k in self.runs:ans=mm(ans,mpow(S if g=="s" else R,k))
        return ans

s=Lift(0,(("s",1),)); r=Lift(0,(("r",1),)); u=Lift(1)

def lift(word):
    """Apply the arrow R S^a on the left, preserving chronological convention."""
    out=Lift()
    for a in word:
        if type(a) is not int or a<1:raise ValueError("positive valuation")
        out=r.mul(s.power(a)).mul(out)
    return out

def direct_matrix(word):
    out=I
    for a in word:out=mm(mm(R,mpow(S,a)),out)
    return out

def phase_pair(V,n):
    return 3*V+2*n,5*V+3*n

def rank_pair(L,L1):
    if type(L) is not int or type(L1) is not int:raise ValueError("unwrapped integers required")
    return -3*L+2*L1,5*L-3*L1

def rank_from_residues(L,L1,mod=24):
    return tuple(v%mod for v in rank_pair(L,L1))

def phase_orbit(V,n,mod=24):
    out=[]
    for _ in range(24):
        out.append((3*V+2*n)%mod);V,n=V+n,V
    return tuple(out)

def sigma(word):
    """Full word Fibonacci embedding: a -> 2 followed by a-1 ones."""
    out=[]
    for a in word:
        if type(a) is not int or a<1:raise ValueError("positive valuation")
        out.extend((2,)+(1,)*(a-1))
    return tuple(out)

def unsigma(word):
    a=[]
    for v in word:
        if type(v) is not int or v not in (1,2):raise ValueError("not in substitution image")
        if v==2:a.append(1)
        elif a:a[-1]+=1
        else:raise ValueError("image begins with a two")
    return tuple(a)

def sigma_mark(mark):
    """Compute blocks by closed carry formula, independent of expanded image."""
    out=GT.Mark()
    for a in GT.decode(mark):
        out=out.then(GT.Mark(a+1,a,5*3**(a-1)-2**(a+1)))
    return out

def iter_sigma(word,k):
    if type(k) is not int or k<0:raise ValueError("nonnegative block depth")
    out=tuple(word)
    for _ in range(k):out=sigma(out)
    return out

def carrier(word):
    word=tuple(word);m=GT.mark(word);a=lift(word);L,L1=phase_pair(m.V,m.n)
    assert a.char()==(-L)%24 and a.matrix()==direct_matrix(word)
    assert rank_pair(L,L1)==(m.V,m.n)
    assert GT.decode(m)==word
    return dict(mark=m,lift=a,L=L,L1=L1,word=word,ramified=GT.ramified(m))

def report(word,q):
    """Two reports from a *single* declared positive PP cylinder and payload."""
    if type(q) is not int or q<0:raise ValueError("nonnegative payload")
    w=tuple(word); c=carrier(w);m=c["mark"]
    if not w:raise ValueError("nonempty event")
    a=GT.address(m)
    return (c["L"],a["U"],q),(c["L1"],a["W"],q)

def decode_reports(left,right):
    """Faithful joint report via 2/3 CRT, not via arbitrary product support."""
    L,U,q=left; L1,W,q1=right
    if any(type(b) is not int for b in (L,U,q,L1,W,q1)) or q<0 or q!=q1:
        raise ValueError("unaligned or nonintegral reports")
    V,n=rank_pair(L,L1)
    if not 1<=n<=V:raise ValueError("illegal ranks")
    P,H=2**V,3**n
    if not (0<=U<P and 0<=W<H):raise ValueError("outside aperture")
    m=GT.recover_carry(V,n,(-H*(2*U+1))%P,(P*(2*W+1))%H)
    a=GT.address(m);w=GT.decode(m)
    if (a["U"],a["W"])!=(U,W):raise ValueError("noncanonical pair")
    x,y=2*(P*q+U)+1,2*(H*q+W)+1
    if CU.actual_word(x,n)!=(w,y) or m.on(x)!=y or CU.word_map(w)(x)!=y:
        raise ValueError("not authentic positive replay")
    return dict(word=w,mark=m,q=q,x=x,y=y,L=L,L1=L1)

def sheet(events):
    events=tuple((tuple(w),q) for w,q in events)
    return CU.CouplingSheet(CU.Context("PP valuation cylinders","FR #1121","unwrapped-eta/CRT"),
                            tuple((event,*report(*event)) for event in events))

def gamma_tape(word,shape=Q(1,2),discount=Q(1,3)):
    """Original causal chronology (not renormalization index). Keep all carry."""
    w=tuple(word);ms=[GT.Mark()]
    for a in w:ms.append(ms[-1].then(GT.Mark.step(a)))
    lifts=[GT.ramified(m) for m in ms]
    raw={"L":[],"L1":[],"V":[],"n":[],"C":[],"F0":[]}
    for m in ms:
        a,b=phase_pair(m.V,m.n)
        for k,v in zip(raw,(a,b,m.V,m.n,m.C,m.F0)):raw[k].append(v)
    for k in ("g","e","cross","direct"):
        for j in range(4):raw[k+str(j)]=[r0[k][j] for r0 in lifts]
    fil={k:GC.apply(shape,discount,v) for k,v in raw.items()}
    out={k:GC.apply(-shape,discount,v) for k,v in fil.items()}
    assert out==raw
    assert all((-3*a+2*b,5*a-3*b)==(v,n) for a,b,v,n in zip(fil["L"],fil["L1"],fil["V"],fil["n"]))
    for a,b,C,m in zip(out["L"],out["L1"],out["C"],ms):
        V,n=rank_pair(int(a),int(b))
        assert GT.Mark(V,n,int(C))==m
    # Use the inherited noncommutative moving frame, not merely scalar filtering.
    vecs=[GT.gauge(m,z,(GT.ONE,GT.ONE)) for m,z in zip(ms,lifts)]
    gv=GT.covariant_gamma(ms,lifts,vecs,shape,discount)
    assert GT.covariant_gamma(ms,lifts,gv,-shape,discount)==vecs
    return raw,fil,out

def native_source():
    return list(FR.DB.CC.talisman_rows(FR.DB.TC.SK.CT.birth_bound(4)))[-1]

def port(word,source):
    m=GT.mark(word)
    if m.n<=4:p=GT.native_port(m,source)
    else:
        _,bound=GT.extremes(m.V,m.n)
        p=FR.DB.masked_seam(m.C,bound,source,81,(2*bound).bit_length()+1)
    root=FR.DB.masked_seam(m.F0,abs(m.F0),source,81,(2*abs(m.F0)).bit_length()+1)
    assert p["decoded"]==m.C and root["decoded"]==m.F0
    return dict(p,root_defect=root)

def fock(d,N):
    """Coefficients of product (1-q^h)^(-d) up to N, direct occupation DP."""
    if type(d) is not int or d<1 or type(N) is not int or N<0:raise ValueError("positive rank and nonnegative cutoff")
    z=[1]+[0]*N
    for h in range(1,N+1):
        for _ in range(d):
            for j in range(h,N+1):z[j]+=z[j-h]
    return tuple(z)

def fock_log(d,N):
    """Independent exact log-derivative recurrence."""
    if type(d) is not int or d<1 or type(N) is not int or N<0:raise ValueError("positive rank and nonnegative cutoff")
    sig=[0]*(N+1)
    for k in range(1,N+1):
        for j in range(k,N+1,k):sig[j]+=k
    a=[1]
    for n in range(1,N+1):
        z=d*sum(sig[k]*a[n-k] for k in range(1,n+1))
        k,e=divmod(z,n);assert not e;a.append(k)
    return tuple(a)

def vacuum(d):
    """Finite Laurent term of 1/(e^t+e^-t-2), half per oscillator."""
    if type(d) is not int or d<1:raise ValueError("positive rank")
    return -Q(d,2)*Q(2,factorial(4))

def neutral(d):
    """Uniform scalar chiral character neutrality on all legal words."""
    if type(d) is not int or d<1:raise ValueError("positive rank")
    return (d*lift((1,)).char())%24==0

def trace_square(a):
    """Trace² of native determinant-normalized single-turn Möbius arrow."""
    if type(a) is not int or a<1:raise ValueError("positive valuation")
    P=2**a; H=3
    return Q((P+H)**2,P*H)

def fib_monodromy():
    """Canonical product lift of F²=T S T^-1 S^-1 with neutral character."""
    t=s.power(7).mul(r);ti=r.power(11).mul(s)
    assert t.mul(ti)==Lift()
    a=t.mul(s).mul(ti).mul(s.power(7))
    assert a.matrix()==mm(FIB,FIB) and a.char()==0
    return a

def renorm_product(left,right):
    """Semidirect marked word × nonnegative renormalization depth."""
    w,k=left;v,j=right
    if type(k) is not int or type(j) is not int or min(k,j)<0:
        raise ValueError("nonnegative renormalization depth")
    w,v=tuple(w),tuple(v)
    if any(type(a) is not int or a<1 for a in w+v):raise ValueError("positive finite labels")
    return w+iter_sigma(v,k),k+j

def matched_fock(events,d,N):
    """Auxiliary level matching on retained same-world sectors, not a native CFT."""
    t=sheet(events)
    a=fock(d,N);W=len(t.rows)
    return dict(worlds=W,coefficients=a,
                same_world=tuple(W*x*x for x in a),
                unrestricted_equal_level=tuple(W*W*x*x for x in a))
