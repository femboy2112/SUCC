"""Locally finite algebraic BRST and same-world constraints; no physical identification."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import importlib.util
import sys
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("cv_dimensionis",HERE.parent/"principia_dimensionis_tertiae_decimae/dimensionis.py")
D=importlib.util.module_from_spec(sp);sys.modules[sp.name]=D;sp.loader.exec_module(D)
V,C,GC=D.V,D.C,D.GC
add,scale,apply,ket=V.add,V.scale,V.apply,V.ket

@dataclass(frozen=True)
class Rank:
    native:int
    added:int
    surplus:int
    @property
    def pairs(self):return self.native+self.added
    @property
    def c(self):return 2*(self.pairs-self.surplus)

def rank(a,compensate=True):
    if type(a) is not int or a<1:raise ValueError("positive valuation")
    p=5*a+3
    return Rank(p,max(13-p,0) if compensate else 0,max(p-13,0) if compensate else 0)

def vacuum(r):return ((),((),)*r.surplus,())

def ext_degree(g):return sum(1 if k=="c" else -1 for k,_ in g)
def parity(s):return (sum(map(len,s[1]))+len(s[2]))%2
def grade(s):return V.level(s[0])+sum(V.ghost_level(g) for g in s[1])+V.ghost_level(s[2])

def check(r,s):
    a,gs,g=s
    if tuple(sorted(a))!=a or any(not(0<=i<2*r.pairs and h>0) for i,h in a):raise ValueError("matter basis")
    if len(gs)!=r.surplus:raise ValueError("internal count")
    for z,lam in [(x,1) for x in gs]+[(g,2)]:
        if tuple(sorted(set(z)))!=z or any(not V.creates(k,n,lam) for k,n in z):raise ValueError("ghost basis")

def mat_L(r,m,s):
    """Effective matter (original+deficit oscillators, internal bc(1,0))."""
    a,gs,g=s
    out={(t,gs,g):v for t,v in V.matter_L(2*r.pairs,m,a,True).items()}
    for j,z in enumerate(gs):
        out=add(out,{(a,gs[:j]+(t,)+gs[j+1:],g):v for t,v in V.ghost_L(m,z,1).items()})
    return out

def gauge(r,k,n,s):
    a,gs,g=s
    return {(a,gs,t):(-1)**sum(map(len,gs))*v for t,v in V.ghost_mode(k,n,g,2).items()}

def total_L(r,m,s):
    a,gs,g=s
    return add(mat_L(r,m,s),{(a,gs,t):v for t,v in V.ghost_L(m,g,2).items()})

def normal_modes(modes,g):
    """Independent stable partition (creators first); exterior permutation sign."""
    flags=[V.creates(k,n,2) for k,n in modes]
    sign=(-1)**sum(not flags[i] and flags[j] for i in range(len(modes)) for j in range(i+1,len(modes)))
    ordered=[x for x,f in zip(modes,flags) if f]+[x for x,f in zip(modes,flags) if not f]
    out=ket(g)
    for k,n in reversed(ordered):
        out=apply(lambda t:V.ghost_mode(k,n,t,2),out)
        if not out:break
    return scale(out,sign)

@lru_cache(maxsize=4096)
def cubic(g):
    # Each surviving annihilator contracts a label of input g; each
    # creator has index <=1. All three indices sum to zero.
    B=max((2,*(abs(n) for _,n in g)))
    out={}
    for m in range(-B,2*B+1):
        for n in range(-B,m):
            out=add(out,scale(normal_modes((("c",-m),("c",-n),("b",m+n)),g),n-m))
    return out

def Q(r,s,shift=0):
    """Plane-vacuum Q; shift is an explicit -shift*c_0 mutation."""
    check(r,s)
    a,gs,g=s
    M=V.level(a)+sum(V.ghost_level(z) for z in gs)
    # c_-m creates for m>=-1; matter L_m lowers grade by m.
    # When m<-1, c_-m must remove an occupied b_m.
    ms=set(range(-1,M+1))|{j for k,j in g if k=="b"}
    out={}
    for m in ms:
        cg=gauge(r,"c",-m,s)
        if cg:out=add(out,apply(lambda t:mat_L(r,m,t),cg))
    out=add(out,{(a,gs,t):(-1)**sum(map(len,gs))*v for t,v in cubic(g).items()})
    if shift:out=add(out,scale(gauge(r,"c",0,s),-shift))
    return out

def anomaly(r,s,shift=0):
    """Independent predicted Q², locally finite c-mode sum."""
    g=s[2]
    # c_-m c_m nonzero only if one annihilator meets a b, or both
    # creators m=-1,0,1. m>0 after CAR antisymmetrization.
    ms={1}|{abs(n) for k,n in g if k=="b" and n}
    return add(*(scale(apply(lambda t:gauge(r,"c",-m,t),gauge(r,"c",m,s)),
                         F((r.c-26)*(m**3-m),12)+2*shift*m) for m in ms))

def K(r,s):
    """Internal quartet differential: sum_i,h x_ih ∂b + h c_ih ∂y."""
    check(r,s)
    a,gs,g=s;out={}
    for j,z in enumerate(gs):
        i=2*(13+j);sign=(-1)**sum(map(len,gs[:j]))
        for k,n in z:
            if k=="b":
                assert n<0
                for zz,t in V.ghost_mode("c",-n,z,1).items():
                    aa=tuple(sorted(a+((i,-n),)))
                    out=add(out,{(aa,gs[:j]+(zz,)+gs[j+1:],g):sign*t})
        for ii,h in set(a):
            if ii==i+1:
                aa=list(a);aa.remove((ii,h))
                for zz,t in V.ghost_mode("c",-h,z,1).items():
                    out=add(out,{(tuple(aa),gs[:j]+(zz,)+gs[j+1:],g):sign*t*h*a.count((ii,h))})
    return out

def H(r,s):
    """Contracting homotopy on nonzero quartet modes."""
    check(r,s)
    a,gs,g=s;out={}
    for j,z in enumerate(gs):
        i=2*(13+j);sign=(-1)**sum(map(len,gs[:j]))
        for ii,h in set(a):
            if ii==i:
                aa=list(a);aa.remove((ii,h))
                for zz,t in V.ghost_mode("b",-h,z,1).items():
                    out=add(out,{(tuple(aa),gs[:j]+(zz,)+gs[j+1:],g):sign*t*a.count((ii,h))})
        for k,n in z:
            if k=="c" and n<0:
                for zz,t in V.ghost_mode("b",-n,z,1).items():
                    aa=tuple(sorted(a+((i+1,-n),)))
                    out=add(out,{(aa,gs[:j]+(zz,)+gs[j+1:],g):F(sign*t,-n)})
    return out

def occupation(r,s):
    return sum(i>=26 for i,_ in s[0]) + sum(n!=0 for z in s[1] for _,n in z)

def full_Q(r,s):return add(K(r,s),Q(r,s))

def word_vacuum(word):return tuple(vacuum(rank(a)) for a in word)
def prefix_Q(word,i,state):
    """Graded tensor sum, first i completed turns, whole word common domain."""
    if not len(word)==len(state) or not 0<=i<=len(word):raise ValueError("clock/domain")
    out={};sign=1
    for j,(a,s) in enumerate(zip(word,state)):
        if j<i:
            out=add(out,{state[:j]+(t,)+state[j+1:]:sign*v for t,v in full_Q(rank(a),s).items()})
        sign*=(-1)**parity(s)
    return out

def validate(e):
    if not isinstance(e,D.Event) or e!=D.event(e.word,e.q):raise ValueError("unreplayed mark")
    return e

def marked_Q(e,i,state):
    validate(e)
    return {(e,t):v for t,v in prefix_Q(e.word,i,state).items()}

def marked_lanes(e,source,shape=F(1,2),rho=F(1,3)):
    """Literal signed source and chronology; native Talisman per full turn + debt innovation."""
    validate(e)
    z=D.signed_gamma(e.word,e.q,(),shape,rho)
    ports=D.signed_ports(e.word,e.q,source)
    raw=z["raw"]
    debt=[13*i-L for i,L in zip(raw["n"],raw["L1"])]
    increments=[b-a for a,b in zip(debt,debt[1:])]
    assert increments==[5*(2-a) for a in e.word]
    def port(v):
        rec=C.FR.DB.masked_seam(v,abs(v),source,81,(2*abs(v)).bit_length()+1)
        assert rec["decoded"]==v
        return rec["decoded"]
    assert [port(v) for v in debt]==debt
    assert [port(v) for v in increments]==increments
    fil=GC.apply(shape,rho,debt)
    assert GC.apply(-shape,rho,fil)==debt
    # Complete prefix carry and signed states are retained, not merely debt.
    assert [port(v) for v in raw["C"]]==raw["C"]
    assert [port(v) for v in e.states]==list(e.states)
    return dict(record=e,raw=raw,signed=z["signed"],filtered=z["filtered"],debt=debt,
                innovations=increments,filtered_debt=fil,ports=ports)

def gamma_vec(tape,s,rho):
    """Apply actual scalar chronological Gamma to every sparse coefficient lane."""
    labels=set().union(*(v.keys() for v in tape))
    out=[{} for _ in tape]
    for k in labels:
        for i,x in enumerate(GC.apply(s,rho,[v.get(k,0) for v in tape])):
            if x:out[i][k]=x
    return out

def gamma_Q(e,tape,s=F(1,2),rho=F(1,3)):
    validate(e)
    if len(tape)!=e.n+1:raise ValueError("unaligned clock")
    raw=gamma_vec(tape,-s,rho)
    q=[apply(lambda v:prefix_Q(e.word,i,v),x) for i,x in enumerate(raw)]
    return gamma_vec(q,s,rho)

def same_world(left,right,source):
    """Talisman-decoded native abelian constraint vector, not a Virasoro generator."""
    validate(left);validate(right)
    out=[]
    for v,w in zip((left.V,left.n,left.C,left.q),(right.V,right.n,right.C,right.q)):
        d=v-w
        rec=C.FR.DB.masked_seam(d,abs(v)+abs(w),source,81,(2*(abs(v)+abs(w))).bit_length()+1)
        assert rec["decoded"]==d
        out.append(d)
    assert (not any(out))==(left==right)
    return tuple(out)

def seam_delta(res,mask):
    """Degree +1 Koszul/abelian BRST: wedge exact residual, no modulus-only quotient."""
    return {mask|1<<j:F(d*(-1)**((mask&((1<<j)-1)).bit_count()))
            for j,d in enumerate(res) if d and not(mask>>j&1)}

def seam_H(res,mask):
    """Contraction by first nonzero residual inverse."""
    for j,d in enumerate(res):
        if d:
            if mask>>j&1:return {mask^(1<<j):F((-1)**((mask&((1<<j)-1)).bit_count()),d)}
            return {}
    raise ValueError("diagonal seam is not contractible")

def charge(s):
    # b has + polar charge, c has -, so K is neutral.
    return V.charge(s[0])-sum(ext_degree(z) for z in s[1])

def phase_gamma_vec(e,tape,s,rho):
    validate(e)
    if len(tape)!=e.n+1:raise ValueError("unaligned clock")
    L=[0]
    for a in e.word:L.append(L[-1]+3*a+2)
    labels=set().union(*(v.keys() for v in tape));out=[{} for _ in tape]
    for k in labels:
        f=D.phase_gamma(L,[v.get(k,D.ZERO) for v in tape],sum(map(charge,k)),s,rho)
        for i,x in enumerate(f):
            if x!=D.ZERO:out[i][k]=x
    return out

def phase_gamma_Q(e,tape,s=F(1,2),rho=F(1,3)):
    raw=phase_gamma_vec(e,tape,-s,rho)
    q=[]
    for i,v in enumerate(raw):
        out={}
        for k,x in v.items():
            for t,a in prefix_Q(e.word,i,k).items():
                assert sum(map(charge,t))==sum(map(charge,k))
                out[t]=tuple(y+a*z for y,z in zip(out.get(t,D.ZERO),x))
        q.append({k:x for k,x in out.items() if x!=D.ZERO})
    return phase_gamma_vec(e,q,s,rho)

def seam_total(left,right,res,state):
    """Fixed marked source pair; left word complex plus same-world Koszul."""
    # validate once per action; residual cannot be detached from actual events.
    validate(left);validate(right)
    if res!=tuple(a-b for a,b in zip((left.V,left.n,left.C,left.q),(right.V,right.n,right.C,right.q))):
        raise ValueError("detached seam residual")
    w,mask=state
    out={(t,mask):v for t,v in prefix_Q(left.word,left.n,w).items()}
    sign=(-1)**sum(map(parity,w))
    return add(out,{(w,k):sign*v for k,v in seam_delta(res,mask).items()})

def seam_total_H(res,state):
    w,mask=state
    return {(w,k):(-1)**sum(map(parity,w))*v for k,v in seam_H(res,mask).items()}

def quartet_L(r,m,s):
    """Surplus pair stress plus its bc(1,0) stress."""
    a,gs,g=s
    if not r.surplus:return {}
    low=tuple(x for x in a if x[0]<26)
    high=tuple((i-26,h) for i,h in a if i>=26)
    out={(tuple(sorted(low+tuple((i+26,h) for i,h in t))),gs,g):v
         for t,v in V.matter_L(2*r.surplus,m,high,True).items()}
    for j,z in enumerate(gs):
        out=add(out,{(a,gs[:j]+(t,)+gs[j+1:],g):v for t,v in V.ghost_L(m,z,1).items()})
    return out

def G(r,m,s):
    """Odd spin-two partner G_m=sum :b_(m-k) a^-_k: of quartet stress."""
    a,gs,g=s;out={}
    for j,z in enumerate(gs):
        i=2*(13+j);sign=(-1)**sum(map(len,gs[:j]))
        ks=set(range(m+1,0))|{h for ii,h in a if ii==i}|{m+n for k,n in z if k=="c"}
        for k in ks:
            if not k:continue
            aa=V.matter_mode(i+1,k,a,True)
            if not aa:continue
            zz=V.ghost_mode("b",m-k,z,1)
            out=add(out,{(t,gs[:j]+(u,)+gs[j+1:],g):sign*v*w for t,v in aa.items() for u,w in zz.items()})
    return out

def ext_coupling(r,s,operator):
    a,gs,g=s;M=V.level(a)+sum(V.ghost_level(z) for z in gs)
    ms=set(range(-1,M+1))|{j for k,j in g if k=="b"}
    return add(*(apply(lambda t:gauge(r,"c",-m,t),operator(r,m,s)) for m in ms))

def R(r,s):return ext_coupling(r,s,G)
def A(r,s):return ext_coupling(r,s,quartet_L)

def retained_Q(r,s):
    """Independent 13-pair Q on low modes, with graded ghost sign."""
    assert r.c==26
    a,gs,g=s
    low=tuple(x for x in a if x[0]<26);high=tuple(x for x in a if x[0]>=26)
    return {(tuple(sorted(t+high)),gs,u):(-1)**sum(map(len,gs))*v
            for (t,_,u),v in Q(Rank(13,0,0),(low,(),g)).items()}

def exp_R(r,v,sign=1):
    """Finite exponential: R preserves grade and raises external ghost degree."""
    out=v;term=v;k=0
    while term:
        k+=1
        term=scale(apply(lambda t:R(r,t),term),F(sign,k))
        out=add(out,term)
    return out

def fibonacci_block(a,s):
    """Chain map to substituted block, keeping exterior zero modes separately.
    Output zero-mode factor is BEFORE the block, with its Koszul sign.
    """
    r=rank(a);out={}
    for t,v in exp_R(r,ket(s),-1).items():
        if occupation(r,t):continue
        x,gs,g=t
        zeros=tuple(j for j,z in enumerate(gs) if z)
        assert all(z in ((),(("c",0),)) for z in gs)
        block=( (x,(),g), ) + tuple(vacuum(rank(1)) for _ in range(a-1))
        out=add(out,{(zeros,block):v})
    return out

def fibonacci_target_Q(a,out):
    zeros,block=out
    return {(zeros,t):(-1)**len(zeros)*v for t,v in prefix_Q((2,)+(1,)*(a-1),a,block).items()}

def substitution_tags(e):
    validate(e)
    w=C.sigma(e.word);f=D.event(w,e.q)
    assert C.unsigma(w)==e.word and C.sigma_mark(D.GT.mark(e.word))==D.GT.mark(w)
    return (e,f)
