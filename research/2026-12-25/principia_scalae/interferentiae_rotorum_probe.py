"""Native historical attention and signed prequential collision diagnostics.

Exact integer/Fraction record and count identities. Complex FFT values in
reference_rotation_receipt are explicitly finite floating diagnostics,
not proof certificates; the arithmetic bound is proved in the manuscript.
Standard library only.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import pi, log
from cmath import exp
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def sibling(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

DC=sibling("dissipationis_probe")
TG=DC.TG


def classes(labels):
    out=defaultdict(list)
    for i,k in enumerate(labels):
        out[k].append(i)
    return list(out.values())


def project(labels, values):
    out=[None]*len(values)
    for cell in classes(labels):
        mean=sum(values[i] for i in cell)/len(cell)
        for i in cell:
            out[i]=mean
    return out


def past(labels, values):
    """Ordered by caller's original chronological starts."""
    sums=defaultdict(int)
    cnt=Counter()
    out=[]
    for key,v in zip(labels,values):
        out.append(sums[key]/cnt[key] if cnt[key] else 0*v)
        sums[key]+=v
        cnt[key]+=1
    return out


def prequential(symbols,N,T):
    """Integer orthogonality, exact temporal collision and signed ledger."""
    if len(symbols)<N+T-1:
        raise ValueError("insufficient symbol tape")
    lab=[()]*N
    rows=[]
    for j in range(T):
        parent=Counter()
        joint=Counter()
        c_parent=c_child=signed=0
        missing=0
        for n,key in enumerate(lab):
            v=symbols[n+j]
            if not 0<=v<16:
                raise ValueError("requires clipped alphabet")
            c=parent[key]
            k=joint[(key,v)]
            c_parent+=c
            c_child+=k
            signed+=16*k-c
            missing+=not c
            parent[key]+=1
            joint[key,v]+=1
        C=F(N+2*c_parent,N*N)
        Cn=F(N+2*c_child,N*N)
        assert C==F(sum(v*v for v in parent.values()),N*N)
        assert Cn==F(sum(v*v for v in joint.values()),N*N)
        eta=16*Cn/C-1
        diagonal=F(15,N)/C
        off=F(2*signed,N*N)/C
        assert eta==diagonal+off>=0
        rows.append({"j":j,"classes":len(parent),"first_occurrences":missing,
                     "C":str(C),"next_C":str(Cn),"eta":str(eta),
                     "diagonal":str(diagonal),"signed_past":str(off)})
        lab=[key+(symbols[n+j],) for n,key in enumerate(lab)]
    return rows


def vp_part(q,p):
    out=1
    while q%p==0:
        q//=p
        out*=p
    return out


def terminal_split(B,ell=1):
    """Exact CM-05 split via modular TG state, on scaled beta=15 alpha.
    R=15 U_(2B+1) mod 16**B, preserving all required integer carry.
    t=1..B in *reverse* chronological order.
    """
    mod=16**B
    L,S=None,None
    for L,S in TG.states(2*B+1,mod):
        pass
    R=F((15*S)%(mod*L),L)
    A,q=R.numerator,R.denominator
    Q3,Q5=vp_part(q,3),vp_part(q,5)
    Q=Q3*Q5
    E=q//Q
    c=A*pow(E,-1,Q)%Q if Q>1 else 0
    u=A*pow(Q,-1,E)%E if E>1 else 0
    z,rem=divmod(A-c*E-u*Q,q)
    assert rem==0
    w=(z+c*pow(Q,-1,mod))%mod
    p=[]; f=[]
    for t in range(1,B+1):
        p.append(F(c*pow(16,-t,Q)%Q,Q) if Q>1 else F(0))
        f.append(F(w%16**t,16**t))
    return p,f,F(u,E),Q3,Q5,R


def fft(xs,inverse=False):
    """Radix-two FFT for finite diagnostic only."""
    a=list(xs)
    n=len(a)
    if n==0 or n&(n-1):
        raise ValueError("power-of-two length required")
    j=0
    for i in range(1,n):
        bit=n>>1
        while j&bit:
            j^=bit
            bit>>=1
        j^=bit
        if i<j:
            a[i],a[j]=a[j],a[i]
    m=2
    while m<=n:
        roots=[exp((2j if inverse else -2j)*pi*k/m) for k in range(m//2)]
        for i in range(0,n,m):
            for k,r in enumerate(roots):
                u=a[i+k];v=a[i+k+m//2]*r
                a[i+k]=u+v
                a[i+k+m//2]=u-v
        m*=2
    return [v/n for v in a] if inverse else a


def norm2(v):
    return sum(abs(x)**2 for x in v)/len(v)


def phase(x):
    return exp(2j*pi*float(x%1))


def reference_mean(a,f,labels,order):
    """Use finite correlation expansion; labels/values stay fixed.
    'order' gives chronological indices into reverse terminal t array.
    """
    B=len(a)
    powers=[abs(u/B)**2 for u in fft(a)]
    D=sum(p*p for p in powers)
    corr=[B*u for u in fft(powers,True)]
    cells=defaultdict(list)
    for i in order:
        cells[labels[i]].append(i)
    proj=0.0;online=0.0;hs=0.0
    for cell in cells.values():
        prev=[]
        acc=0.0
        for i in cell:
            if prev:
                online+=acc/len(prev)**2
                hs+=1/len(prev)
            acc+=abs(f[i])**2*corr[0].real+2*sum(
                (f[i]*f[k].conjugate()*corr[(i-k)%B]).real for k in prev)
            prev.append(i)
        proj+=acc/len(cell)
    return proj/B,online/B,D,hs


def history_labels(B,T):
    # use actual q tape in increasing chronological n=B+1,..,2B
    q=DC.raw_digits(2*B+T)
    return [DC.transcript(q[n:n+T],2,255) for n in range(B+1,2*B+1)]


def reference_rotation_receipt(B,T=2,ell=1):
    p,f,comp,Q3,Q5,R=terminal_split(B,ell)
    a=[phase(ell*x) for x in p]
    u=[phase(ell*x) for x in f]
    g=[x*y for x,y in zip(a,u)]
    labs_inc=history_labels(B,T)
    labs=labs_inc[::-1]
    order=list(range(B-1,-1,-1))
    selected=norm2(project(labs,g))
    selected_past=norm2(past(labs_inc,g[::-1]))
    ref,ref_past,D,hs=reference_mean(a,u,labs,order)
    rank=len(set(labs))
    return {"B":B,"T":T,"ell":ell,"Q3":Q3,"Q5":Q5,"rank":rank,
            "fft_D_approx":round(D,10),
            "selected_projection_approx":round(selected,9),
            "reference_projection_approx":round(ref,9),
            "projection_reference_bound_approx":round((rank*D)**.5,9),
            "selected_past_approx":round(selected_past,9),
            "reference_past_approx":round(ref_past,9),
            "past_hs_squared_approx":round(hs,9)}


def receipt():
    B=1024; T=5
    q=DC.raw_digits(2*B+T)
    clipped=[v%16 for v in q[B:2*B+T]]
    return {"scope":"exact source states and integer collision ledger; FFT/complex energies approximate diagnostics only, not proof certificates",
            "conditional_signed_ledger":{"start":B,"N":B,
                                         "rows":prequential(clipped,B,T)},
            "reference_rotation_diagnostics":[reference_rotation_receipt(B,2,1)
                                               for B in (256,1024,4096)]}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
