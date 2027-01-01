"""Native retrospective charts, exact chronological jets and finite module certificates."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, comb
from pathlib import Path
import importlib.util
import sys

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ratification_native_pp",
    HERE.parents[1] / "2026-12-26/principia_pingpong_arithmetici/pingpong.py")
PP = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = PP
spec.loader.exec_module(PP)
GC, DB = PP.GC, PP.DB

def jet(values, i, k):
    if i < 0 or k < 0 or i + k >= len(values):
        raise ValueError("jet outside marked window")
    return sum((-1)**(k-j)*comb(k,j)*values[i+j] for j in range(k+1))

def chart(labels):
    """All states m_i = b_i*q + c_i for the *same final quotient* q."""
    w = PP.word(tuple(labels))
    rows = PP.journal(w.U, w.n, stop_root=False)
    if tuple(r["turn"]["a"] for r in rows) != w.labels:
        raise ValueError("illegal selected word")
    offsets = (w.U,) + tuple(r["turn"]["end"] for r in rows)
    V = (0,) + tuple(r["word"].V for r in rows)
    slopes = tuple(3**i * 2**(w.V-v) for i,v in enumerate(V))
    assert offsets[-1] == w.W and slopes[-1] == w.H
    return dict(word=w, V=V, slopes=slopes, offsets=offsets, journal=rows)

def jet_chart(c, i, k):
    b, d = jet(c["slopes"],i,k), jet(c["offsets"],i,k)
    w = c["word"]
    assert b and DB.CC.valuation(b,2)==w.V-c["V"][i+k]
    assert DB.CC.valuation(b,3)==i
    return b,d

@dataclass(frozen=True)
class Report:
    """One supplied measurement of an integer linear readout of the common q."""
    slope: int
    offset: int
    modulus: int
    residue: int

    def __post_init__(self):
        if any(type(v) is not int for v in (self.slope,self.offset,self.modulus,self.residue)):
            raise ValueError("exact integer report")
        if self.modulus < 1 or not 0 <= self.residue < self.modulus:
            raise ValueError("noncanonical residue")

    def rebase(self, a, k):
        if type(a) is not int or a < 1 or type(k) is not int or not 0<=k<2**a:
            raise ValueError("illegal shared quotient rebase")
        return Report(self.slope*2**a,self.offset+self.slope*k,self.modulus,self.residue)

def report_for(c, i, k, modulus, residue):
    b,d = jet_chart(c,i,k)
    return Report(b,d,modulus,residue)

def reduce_report(r):
    """Solve slope*q+offset == residue (mod modulus); exact effective aperture."""
    g = gcd(r.slope,r.modulus)
    v = r.residue-r.offset
    if v%g:
        return None
    m = r.modulus//g
    return ((v//g)*pow(r.slope//g,-1,m)%m if m>1 else 0,m)

def crt_pair(x, y):
    a,m=x; b,n=y
    g=gcd(m,n)
    if (b-a)%g: return None
    h=n//g
    k=((b-a)//g)*pow(m//g,-1,h)%h if h>1 else 0
    return ((a+m*k)%(m*h),m*h)

def fiber(c, source_bound, reports):
    """Exact source-index fibre in [0,B]; report consistency is not event provenance."""
    if type(source_bound) is not int or source_bound<0: raise ValueError("source bound")
    w=c["word"]
    Q=(source_bound-w.U)//w.P
    r,M=0,1
    if Q<0: return dict(status="nullified",count=0)
    for report in reports:
        s=reduce_report(report)
        if s is None:return dict(status="nullified",count=0)
        pair=crt_pair((r,M),s)
        if pair is None:return dict(status="nullified",count=0)
        r,M=pair
    count=max(0,1+(Q-r)//M)
    return dict(status="ratified" if count==1 else "ambiguous" if count else "nullified",
                count=count,residue=r,modulus=M,qmax=Q,
                first_source=w.source(r) if count else None,
                step=w.P*M)

def extend_chart(c,a,reports):
    """One marked twist: q_old = 2^a q_new + k; no forgotten high quotient."""
    w,k,h=c["word"].extend(a)
    d=chart(w.labels)
    assert d["word"]==w
    assert d["slopes"][:-1]==tuple(b*2**a for b in c["slopes"])
    assert d["offsets"][:-1]==tuple(d0+b*k for d0,b in zip(c["offsets"],c["slopes"]))
    return d,tuple(r.rebase(a,k) for r in reports),dict(k=k,h=h,a=a)

def talisman_jet_report(c,i,k,jet_value,source_row,odd_modulus,binary_depth):
    """Use actual paired TL row; jet_value is a supplied operand, not an oracle."""
    if type(jet_value) is not int or type(binary_depth) is not int or binary_depth<0:
        raise ValueError("integer jet and binary aperture")
    N,R,D,K,lanes=source_row
    if odd_modulus<1 or odd_modulus%2==0 or D%odd_modulus:
        raise ValueError("unadmitted odd port")
    odd=DB.TC.SK.CT.masked_ternary(R,jet_value,odd_modulus)
    m=2**binary_depth;binary=jet_value%m
    value,modulus=crt_pair((binary,m),(odd,odd_modulus))
    assert value==jet_value%modulus
    return dict(report=report_for(c,i,k,modulus,value),source_row=source_row,
                binary=binary,odd=odd,operand=jet_value)

def gamma_completion(m,labels,rho=F(3,4),shape=F(1,2)):
    """Native forward/backward Gamma on exact chronological common-frame tape."""
    rho=F(rho);shape=F(shape)
    if not rho:raise ValueError("invertible analytic twist required")
    w=PP.word(tuple(labels))
    if type(m) is not int or m<0 or m%w.P!=w.U:raise ValueError("source not in cylinder")
    rows=PP.journal(m,w.n,stop_root=False)
    xs=(2*m+1,)+tuple(2*r["turn"]["end"]+1 for r in rows)
    V=(0,)+tuple(r["word"].V for r in rows)
    z=[F(x*2**v,3**i) for i,(x,v) in enumerate(zip(xs,V))]
    kicks=[F(2**V[j],3**(j+1)) for j in range(w.n)]
    f=[z[0]]+kicks
    b=[-v for v in kicks]+[z[-1]]
    assert GC.apply(1,F(1),f)==z==GC.apply(1,F(1),b,False)
    def twist(v):return [rho**j*x for j,x in enumerate(v)]
    tz=twist(z);tf=twist(f);tb=twist(b)
    assert GC.apply(1,rho,tf)==tz==GC.apply(1,1/rho,tb,False)
    past=GC.apply(shape,rho,tf);future=GC.apply(shape,1/rho,tb,False)
    assert GC.apply(-shape,rho,past)==tf
    assert GC.apply(-shape,1/rho,future,False)==tb
    # Full native PP lanes too, not just the normalized scalar.
    channels=PP.gamma_channels(rows,shape,rho)
    return dict(states=xs,V=V,z=z,kicks=kicks,forward=f,backward=b,
                twisted_states=tz,past=past,future=future,
                twist=rho,shape=shape,word=w,rows=rows,channels=channels)

def reverse_extension(values,new_value,s,rho):
    """Exact contribution of the one extra future row to each old reverse report."""
    values=list(map(F,values));s=F(s);rho=F(rho);new_value=F(new_value)
    if not values:raise ValueError("nonempty previous tape")
    old=GC.apply(s,rho,values,False)
    new=GC.apply(s,rho,values+[new_value],False)
    coeff=GC.coefficients(s,len(values)+1)
    correction=[coeff[len(values)-i]*rho**(len(values)-i)*new_value
                for i in range(len(values))]
    assert new[:-1]==[a+b for a,b in zip(old,correction)]
    return dict(old=old,new=new,correction=correction,anchor=new_value)

def co_terminal(m,labels,z,alternate,source_row,odd_modulus=81):
    """Lifted polynomial relation t^a e_m=t^b e_z from verified legal paths."""
    w=PP.word(tuple(labels));v=PP.word(tuple(alternate))
    if not 0<=z<m:raise ValueError("strict smaller source required")
    if m%w.P!=w.U or z%v.P!=v.U:raise ValueError("wrong source cylinder")
    q=(m-w.U)//w.P;p=(z-v.U)//v.P
    y=w.replay(q);yy=v.replay(p)
    delta=v.P*(w.H*(2*m+1)+w.C)-w.P*(v.H*(2*z+1)+v.C)
    bound=v.P*(w.H*(2*m+1)+w.C)+w.P*(v.H*(2*z+1)+v.C)
    aperture=(2*bound).bit_length()+1
    receipt=DB.masked_seam(delta,bound,source_row,odd_modulus,aperture)
    if receipt["decoded"] or y!=yy:raise ValueError("nonzero exact endpoint seam")
    return dict(m=m,z=z,a=w.n,b=v.n,end=y,delta=delta,receipt=receipt,
                left=PP.journal(m,w.n,False),right=PP.journal(z,v.n,False),
                labels=w.labels,alternate=v.labels)

def witness(m,cap,tables):
    """Observed selected prefix; search shorter alternatives first, then direct descent."""
    if type(m) is not int or m<=0 or cap<0:raise ValueError("positive index, finite cap")
    for row in PP.journal(m,cap,stop_root=True):
        w=row["word"];q=row["q"];y=w.target(q)
        for n in range(min(w.n,len(tables)-1)+1):
            for v in tables[n].get(w.W%3**n,()):
                r=PP.merger_at(w,v,q)
                if r is not None and r["smaller"]:
                    return dict(m=m,z=r["right"],labels=w.labels,alternate=v.labels)
        # Direct descent remains available regardless of bank length.
        if y<m:return dict(m=m,z=y,labels=w.labels,alternate=())
    return None

def certify_window(B,cap,alternative_depth=3,alternative_cap=6,port_depth=4):
    """Finite triangular presentation. Unresolved generators are not counterexamples."""
    if type(B) is not int or B<0:raise ValueError("finite nonnegative index bound")
    tables=PP.inverse_bank(alternative_depth,alternative_cap)
    source_row=list(DB.CC.talisman_rows(DB.TC.SK.CT.birth_bound(port_depth)))[-1]
    odd=3**port_depth
    powers={0:0};relations={};free={};representatives={0:None}
    for m in range(1,B+1):
        w=witness(m,cap,tables)
        if w is None:
            free[m]=m;representatives[m]=(m,0);continue
        cert=co_terminal(m,w["labels"],w["z"],w["alternate"],source_row,odd)
        z,a,b=cert["z"],cert["a"],cert["b"]
        relations[m]=cert
        if z in powers:
            powers[m]=a+max(0,powers[z]-b)
            representatives[m]=None
        else:
            k,lag=representatives[z]
            representatives[m]=(k,lag+b-a)
    return dict(B=B,relations=relations,powers=powers,free=free,
                representatives=representatives)
