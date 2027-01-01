"""Marked rail-unit cylinders, repeated affine blocks and exact expansion debt."""
from fractions import Fraction as F
from math import gcd, comb
from dataclasses import dataclass
from pathlib import Path
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("exoneration_rail",
    HERE.parent/"principia_renormalizationis_ferroviarum/rail.py")
R=importlib.util.module_from_spec(spec);sys.modules[spec.name]=R;spec.loader.exec_module(R)
GC,PP,DB=R.GC,R.PP,R.DB

@dataclass(frozen=True)
class Mark:
    r:int
    a:int
    c:int
    residue:int
    def __post_init__(self):
        if any(type(x) is not int for x in (self.r,self.a,self.c,self.residue)):
            raise ValueError("integer marks")
        if min(self.r,self.a)<1 or self.c<0 or self.residue not in (1,5):
            raise ValueError("admitted positive ranks and unit mod6")
    @property
    def L(self):return self.a+self.c

def congruence(A,B,m):
    """A*x=B mod m, returns least x and effective modulus or None."""
    g=gcd(A,m)
    if B%g:return None
    d=m//g
    return ((B//g)*pow(A//g,-1,d)%d if d>1 else 0,d)

def merge(x,y):
    if x is None or y is None:return None
    a,m=x;b,n=y;g=gcd(m,n)
    if (b-a)%g:return None
    z=n//g;k=((b-a)//g)*pow(m//g,-1,z)%z if z>1 else 0
    return ((a+m*k)%(m*z),m*z)

def affine(L0,marks):
    if type(L0) is not int or L0<1:raise ValueError("positive starting rail length")
    L=L0;P=Q=1;C=V=B=T=0;rows=[]
    for mark in marks:
        if not isinstance(mark,Mark):raise ValueError("fully marked word")
        r,a,c=mark.r,mark.a,mark.c
        C=3**L*C+P*(2**r-1)
        P*=2**(r+a)*3**c;Q*=3**L
        V+=r+a;B+=c;T+=L
        rows.append(dict(P=P,Q=Q,C=C,V=V,B=B,T=T,S=T-B,L=L,next_L=a+c,mark=mark))
        L=a+c
    return dict(P=P,Q=Q,C=C,V=V,B=B,T=T,S=T-B,L0=L0,L=L,rows=rows)

def cylinder(L0,initial,marks):
    """Compile all feasible positive unit sources, with exact prefix moduli."""
    if initial not in (1,5):raise ValueError("initial unit residue mod6")
    marks=tuple(marks);f=affine(L0,marks)
    z2=(1,2);z3=(initial%3,3);depth=1
    for row in f["rows"]:
        P,Q,C,V,B,S=row["P"],row["Q"],row["C"],row["V"],row["B"],row["S"]
        v=row["mark"].residue
        a=congruence(Q,P*v-C,2**(V+1))
        b=congruence(Q,P*v-C,3**(B+1))
        z2=merge(z2,a);z3=merge(z3,b);depth=max(depth,1-S)
        if z2 is None or z3 is None:return None
        assert z2[1]==2**(V+1) and z3[1]==3**depth
    U,M=merge(z2,z3);P,Q,C=f["P"],f["Q"],f["C"]
    bu=(Q*U+C)//P;au=Q*M//P
    assert (Q*U+C)%P==0 and Q*M%P==0 and U>0 and gcd(bu,6)==1
    assert M==2**(f["V"]+1)*3**depth
    assert au==2*3**(depth+f["S"])
    return dict(**f,initial=initial,marks=marks,U=U,M=M,H=depth,
                binary=z2,ternary=z3,unit_slope=au,unit_offset=bu)

def replay(deck,q):
    if type(q) is not int or q<0:raise ValueError("nonnegative quotient")
    u=deck["U"]+deck["M"]*q;L=deck["L0"];source=u;out=[]
    for row in deck["rows"]:
        e=R.transition(u*2**L-1);m=row["mark"]
        assert (e["r"],e["a_next"],e["c_next"],e["u_next"]%6)==(m.r,m.a,m.c,m.residue)
        u=e["u_next"];L=e["L_next"]
        assert row["P"]*u==row["Q"]*source+row["C"]
        out.append(e)
    assert u==deck["unit_slope"]*q+deck["unit_offset"]
    return dict(source=source,end=u,L=L,edges=out)

def mark_source(h,N):
    v=R.rail(h)
    if v["c"] or N<0:raise ValueError("canonical head and nonnegative horizon")
    marks=[];x=h
    for _ in range(N):
        e=R.transition(x)
        marks.append(Mark(e["r"],e["a_next"],e["c_next"],e["u_next"]%6));x=e["h_next"]
    f=cylinder(v["L"],v["u"]%6,marks)
    assert f is not None
    q,s=divmod(v["u"]-f["U"],f["M"]);assert not s and q>=0
    assert replay(f,q)["end"]==R.rail(x)["u"]
    return f,q,x

def pair_cylinder(deck,r,a):
    """Exact conditional rank pair among next q-addresses; c and sign not preselected."""
    if type(r) is not int or type(a) is not int or min(r,a)<1:raise ValueError("positive pair")
    L=deck["L"]; A=3**L*deck["unit_slope"]
    B=1+2**r*(2**a-1)-3**L*deck["unit_offset"]
    x=congruence(A,B,2**(r+a+1))
    assert x is not None and x[1]==2**(r+a)
    return x

def gamma_marks(deck):
    """Expand each rail into actual-length forcing slots; exact native Gamma carry."""
    tape=[];ends=[];P=1
    for row in deck["rows"]:
        m=row["mark"];L=row["L"]
        tape.extend([0]*(L-1)+[P*(2**m.r-1)])
        ends.append(len(tape)-1);P=row["P"]
    if not tape:return dict(raw=[],filtered=[],ports=[])
    filtered=GC.apply(1,F(3),tape)
    assert [filtered[k] for k in ends]==[x["C"] for x in deck["rows"]]
    assert GC.apply(-1,F(3),filtered)==list(map(F,tape))
    # Each derived integer carry and clock is read through authentic admitted ports.
    ports=[]
    for row in deck["rows"]:
        p={k:R.exact_port(row[k]) for k in ("P","Q","C","V","S")}
        assert all(p[k]["decoded"]==row[k] for k in p)
        ports.append(p)
    return dict(raw=tape,filtered=filtered,ends=ends,ports=ports)

def repetition_bound(u,L0,marks):
    """Pointwise bound for repeating a marked label block that returns its L."""
    if type(u) is not int or u<1 or gcd(u,6)!=1:raise ValueError("positive unit")
    f=affine(L0,tuple(marks))
    if not f["rows"] or f["L"]!=L0:raise ValueError("nonempty closed-length word")
    P,Q,C,V=f["P"],f["Q"],f["C"],f["V"]
    d=(Q-P)*u+C
    if not d:return dict(d=0,fixed=F(-C,Q-P),max_repetitions=None,expanding=Q>P)
    v=R.valuation(abs(d),2);assert v>=1
    return dict(d=d,fixed=F(-C,Q-P),max_repetitions=(v-1)//V,expanding=Q>P,V=V)

def expansion_debt(h,N):
    if R.rail(h)["c"] or h<7 or N<1:raise ValueError("nonroot canonical head >=7, finite horizon")
    t=R.history(h,N)
    A=sum(e["a_next"] for e in t["edges"]);D=5*t["R"]-3*A;L=R.rail(h)["L"]
    surviving=all(e["h_next"]>=h for e in t["edges"])
    if surviving:
        assert F(2)**(D-3*L)<=t["carry_product"]**5
        assert t["carry_product"]**5 < 2**N
        assert D<N+3*L
    return dict(h=h,N=N,L=L,D=D,R=t["R"],A_next=A,surviving=surviving,
                final_head=t["final_head"],min_head=min(e["h_next"] for e in t["edges"]))

def density_constants():
    q=F(19,20)
    mgf=q**5/(2-q**5)*q**(-3)/(2-q**(-3))
    theta=mgf/q;K=1/(2*q**3-1)
    assert 0<theta<1 and K>0
    return dict(q=q,mgf=mgf,theta=theta,K=K)

def descent_density_bound(N,L=None):
    if type(N) is not int or N<1 or (L is not None and (type(L) is not int or L<1)):raise ValueError("positive depth")
    c=density_constants()
    return min(F(1),(c["K"] if L is None else c["q"]**(-3*L))*c["theta"]**N)

def cycle_jet(period,k):
    """Coefficient presentation at epsilon=t-1, truncation epsilon^k.
    period=None denotes the free Laurent cyclic module, not an observed orbit."""
    if type(k) is not int or k<1 or (period is not None and (type(period) is not int or period<1)):raise ValueError("invalid jet")
    # Columns for epsilon^j*((1+epsilon)^period-1), truncated.
    cols=[]
    if period is not None:
        for j in range(k-1):
            cols.append(tuple(comb(period,i-j) if 1<=i-j<=period else 0 for i in range(k)))
    return tuple(cols)

def prime_jet_dimension(period,k,p):
    if type(p) is not int or p<2 or any(p%d==0 for d in range(2,p//2+1)):raise ValueError("prime required")
    if period is None:return k
    if period<1 or k<1:raise ValueError("positive period and depth")
    a=1
    while period%p==0:period//=p;a*=p
    return min(k,a)

def unit_center(deck,q):
    """Same-source unit-frame center, deliberately NOT a root-contact detector."""
    r=replay(deck,q);xi=F(-deck["C"],deck["Q"])
    err=F(r["source"])-xi
    assert err==F(deck["P"]*r["end"],deck["Q"])
    return dict(center=xi,error=err,norm2=F(1,2**deck["V"]),norm3=F(3)**deck["S"])
