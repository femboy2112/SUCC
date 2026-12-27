"""Exact chronological Gamma order and clock-normalized bidirectional spectral deficit."""
from fractions import Fraction as F
from functools import lru_cache
from math import floor, ceil, comb, isqrt
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
IApath=HERE.parent.parent/"2026-12-24/principia_impulsus_adelici/impulse.py"
sp=importlib.util.spec_from_file_location("comp_ia",IApath)
IA=importlib.util.module_from_spec(sp);sp.loader.exec_module(IA)
DA=IA.DA;B=IA.B;V=IA.V;DG=IA.DG

def coefficients(s,n):
    if n<1:raise ValueError("positive history")
    s=F(s);a=[F(1)]
    for j in range(1,n):a.append(a[-1]*(s+j-1)/j)
    return a

def apply(s,q,values,forward=True):
    """Finite polynomial in the nilpotent shift; no normalization implied."""
    n=len(values);a=coefficients(s,n);a=[x*q**j for j,x in enumerate(a)]
    if forward:return [sum((a[j]*values[i-j] for j in range(i+1)),F()) for i in range(n)]
    return list(reversed(apply(s,q,list(reversed(values)),True)))

def poly_product(a,b,n):
    c=[F(0)]*n
    for i,u in enumerate(a[:n]):
        for j,v in enumerate(b[:n-i]):c[i+j]+=u*v
    return c

def poly_power(a,s,n):
    """(1+v)^s, v nilpotent. Exact binomial with all signs."""
    if a[0]!=1:raise ValueError("unit-constant series")
    v=list(a);v[0]=0
    r=[F(1)]+[F(0)]*(n-1);p=r[:];c=F(1)
    for j in range(1,n):
        p=poly_product(p,v,n);c=c*(F(s)-j+1)/j
        r=[x+c*y for x,y in zip(r,p)]
    return r

def strobe(s,q,Q,n):
    if min(Q,n)<1:raise ValueError("resolution")
    q=F(q);unit=[q**j if j<Q else F(0) for j in range(n)]
    coarse=[F(0)]*n
    for j,c in enumerate(coefficients(s,(n-1)//Q+1)):coarse[Q*j]=c*q**(Q*j)
    fine=[c*q**j for j,c in enumerate(coefficients(s,n))]
    residual=poly_power(unit,s,n)
    assert poly_product(coarse,residual,n)==fine
    # Full residue decomposition; not only the multiple-of-Q class.
    rails=[[fine[i] for i in range(a,n,Q)] for a in range(Q)]
    assert all(rails[i%Q][i//Q]==v for i,v in enumerate(fine))
    return dict(s=F(s),q=q,Q=Q,fine=fine,coarse=coarse,fold=residual,rails=rails)

def source_history(J,r,s):
    if J<0 or r<1:raise ValueError("window")
    g=[DG.S.gamma_force(j) for j in range(J,J+r)]
    lanes=[DG.S.gamma_lanes(j) for j in range(J,J+r)]
    v=[V.upper_raw(j) for j in range(J,J+r+1)]
    assert all(y==B*x-f for x,y,f in zip(v,v[1:],g))
    q=F(1,B);past=[v[0]]+[-x for x in g];future=[q*x for x in g]+[v[-1]]
    assert apply(1,B,past)==v==apply(1,q,future,False)
    assert apply(-1,B,v)==past and apply(-1,q,v,False)==future
    p=apply(s,B,v);f=apply(s,q,v,False)
    assert p==apply(F(s)+1,B,past) and f==apply(F(s)+1,q,future,False)
    assert apply(-s,B,p)==v==apply(-s,q,f,False)
    gauge=lambda x:list(reversed([F(z)*q**(2*i) for i,z in enumerate(x)]))
    assert gauge(p)==apply(s,q,gauge(v),False)
    # Every signed Gamma lane retained; forward/backward origin are not reset.
    return dict(J=J,r=r,s=F(s),v=v,g=g,lanes=lanes,past=past,future=future,
                past_order=p,future_order=f,gauged=gauge(v),gauged_order=gauge(p))

def lift_cell(bank,cell,p,rows):
    """Actual rational complementary phase; all integer floor carries."""
    z=cell["receipt"];v=z["complement"];ix=cell["indices"];n=len(ix)
    Q=rows[ix[1]]["J"]-rows[ix[0]]["J"] if n>1 else bank["Q"]
    assert Q==bank["Q"]
    M=B**Q;deltas=[];wind=[]
    for t,(i,j) in enumerate(zip(ix,ix[1:])):
        kick=rows[j]["ref"]-M*rows[i]["ref"]
        w=M*v[t]+kick-v[t+1]
        assert w.denominator==1 and (M*v[t]+kick)%1==v[t+1]
        deltas.append(kick);wind.append(int(w))
    force=[x-w for x,w in zip(deltas,wind)]
    past=[v[0]]+force;future=[-x/M for x in force]+[v[-1]]
    assert apply(1,M,past)==v==apply(1,F(1,M),future,False)
    # No wrap in source: seam is explicitly a computational endpoint.
    return dict(p=p,Q=Q,turns=v,indices=ix,delta=deltas,winding=wind,
                past=past,future=future,seam=v[0],masked_last=True,
                order_half=apply(F(1,2),F(1,M),v,False))

def interval_power(lo,hi,s):
    """Outward rational power with O(log s) fixed-point multiplications.
    Adapt precision to the exact exponent, so huge native shapes are legal.
    """
    if not 0<=lo<=hi<=1 or type(s) is not int or s<0:raise ValueError("power domain")
    P=10**(24+len(str(s)))
    l=floor(lo*P);u=ceil(hi*P);a=b=P
    while s:
        if s&1:a=a*l//P;b=ceil(F(b*u,P))
        l=l*l//P;u=ceil(F(u*u,P));s//=2
    return F(a,P),F(b,P)

def shape(n,Q,K):
    if min(n,Q,K)<1:raise ValueError("clock")
    q=F(1,B**Q);c=q/(1-q)**2
    # Integer shape for certified finite execution; theorem allows exact real shape.
    lam=F(n*n,K*K);s=ceil(lam/c)
    return q,c,s,s*c

@lru_cache(maxsize=1024)
def cyclic_kernel(n,Q,K):
    q,c,s,lam=shape(n,Q,K);w=[]
    for l in range(n):
        lo,hi,_,_=IA.unit(F(l,n));lo=F(lo,IA.SCALE);hi=F(hi,IA.SCALE)
        # Symmetric Gamma transfer = (1+2c(1-cos))^(-s).
        a=1/(1+2*c*(1-max(F(-1),lo)))
        b=1/(1+2*c*(1-min(F(1),hi)))
        w.append(interval_power(a,b,s))
    assert w[0]==(1,1)
    # Inverse DFT yields positive folded law. Certify via real interval arithmetic.
    weights=[]
    for j in range(n):
        l=h=F(0)
        for i,(a,b) in enumerate(w):
            x,y,_,_=IA.unit(F(i*j,n));x,y=F(x,IA.SCALE),F(y,IA.SCALE)
            v=[a*x,a*y,b*x,b*y];l+=min(v);h+=max(v)
        weights.append((max(F(0),l/n),min(F(1),h/n)))
    assert sum(x[0] for x in weights)<=1<=sum(x[1] for x in weights)
    boundary=min(F(1),IA.sqrt_hi(2*lam)/n)
    return dict(n=n,Q=Q,K=K,q=q,c=c,s=s,lambda_actual=lam,
                multiplier=w,weights=weights,boundary_fraction_cap=boundary)

def deficit(turns,energies,kernel):
    n=len(turns);w=kernel["multiplier"];p=kernel["weights"]
    assert n==len(w)==len(energies)
    a=sum((x[0]*v[0] for x,v in zip(w,energies)),F())
    b=min(F(1),sum((x[1]*v[1] for x,v in zip(w,energies)),F()))
    # Independent time-domain correlation enclosure, not a reused DFT product.
    corr=[]
    for j in range(n):
        z=IA.divide(IA.sum_boxes([IA.unit(turns[(t+j)%n]-turns[t]) for t in range(n)]),n)
        corr.append((F(z[0],IA.SCALE),F(z[1],IA.SCALE)))
    lo=hi=F(0)
    for (u,v),(a0,b0) in zip(p,corr):
        x=[u*a0,u*b0,v*a0,v*b0];lo+=min(x);hi+=max(x)
    lo=max(F(0),lo);hi=min(F(1),hi)
    assert max(a,lo)<=min(b,hi)
    retention=(max(a,lo),min(b,hi))
    return dict(spectral=(a,b),chronological=(lo,hi),retention=retention,
                deficit=(1-retention[1],1-retention[0]),correlations=corr)

def measure(bank,block,n2,n3,K):
    ia=IA.measure(bank,block,n2,n3,1);L=ia["L"];Q=ia["Q"];W=ia["W"]
    if not W:return dict(status="empty surviving packet",IA=ia)
    cells=[];ar=bd=necessary=cap=boundary=F(0)
    for mark in ia["surviving"]:
        for cell in mark["cells"]:
            r=cell["receipt"];n=r["n"];ker=cyclic_kernel(n,Q,K)
            primary=deficit(r["primary"],r["primary_energy"],ker)
            comp=deficit(r["complement"],r["complementary_energy"],ker)
            t=IA.sqrt_hi(primary["retention"][1])
            rhs=min(F(1),t+IA.sqrt_hi(comp["deficit"][1]))
            debt=max(F(0),IA.sqrt_lo(r["mean_energy"][0])-t)**2
            assert r["mean_energy"][0]<=rhs*rhs and debt<=comp["deficit"][1]
            wt=mark["weight"]*n
            ar+=wt*primary["retention"][1];bd+=wt*comp["deficit"][1]
            necessary+=wt*debt;cap+=wt*rhs;boundary+=wt*ker["boundary_fraction_cap"]
            lift=lift_cell(ia,cell,mark["p"],ia["rows"])
            cells.append(dict(p=mark["p"],weight=wt,label=cell["label"],kernel=ker,
                              primary=primary,complement=comp,necessary=debt,cap=rhs,lift=lift))
    Z=W*L;ar/=Z;bd/=Z;necessary/=Z;cap/=Z;boundary/=Z
    aggregate=min(F(1),IA.sqrt_hi(ar)+IA.sqrt_hi(bd))
    assert ia["reference_energy"][0]<=cap*cap and necessary<=bd
    return dict(status="certified",IA=ia,cells=cells,K=K,Q=Q,L=L,W=W,
                primary_retention_upper=ar,complement_defect_upper=bd,
                inverse_debt_lower=necessary,reference_cap=cap,aggregate_cap=aggregate,
                selected_cap=min(F(1),cap+ia["source_error"]),boundary_fraction_cap=boundary)

def bilateral_integer(s,q,j):
    """Unfolded symmetric law by exact Newton differences of a polynomial."""
    if type(s) is not int or s<1:raise ValueError("integer order")
    q=F(q);j=abs(j);N=2*s-1;z=q*q
    diffs=[F(comb(s+r-1,s-1)*comb(s+r+j-1,s-1)) for r in range(N)]
    total=F(0);k=0
    while diffs:
        total+=diffs[0]*z**k/(1-z)**(k+1)
        diffs=[b-a for a,b in zip(diffs,diffs[1:])];k+=1
    return (1-q)**(2*s)*q**j*total

def exact_boundary(s,q,n):
    c=q/(1-q)**2
    mass=sum((bilateral_integer(s,q,j)*F(n-abs(j),n) for j in range(1-n,n)),F())
    missing=1-mass
    assert 0<=missing<=1 and missing**2<=2*s*c/n**2
    return missing

def controls():
    q=F(1,16);n=8;s=12
    # Shared shift of two opposite modes is identity, independent shifts attenuate.
    m=((1-q)/(1+q))**s
    assert m*m<1
    # Chirp has the same primary in both rivals; source-free adversary only.
    p=17;u=[F(j*j,p) for j in range(p)]
    ker=cyclic_kernel(p,1,1);_,a=IA.spectrum(u);d=deficit(u,a,ker)
    _,b=IA.spectrum([F(0)]*p);smooth=deficit([F(0)]*p,b,ker)
    _,b=IA.spectrum([(-x)%1 for x in u]);aligned=deficit([(-x)%1 for x in u],b,ker)
    assert smooth["deficit"][1]<=F(1,100000)
    assert aligned["deficit"][0]>F(3,4)
    return dict(shared_zero_mode=F(1),independent_zero_mode=m*m,order=s,
                primary=d,constant_complement=smooth,aligned_complement=aligned,
                exact_boundary=exact_boundary(4,q,n),kernel=ker)

def cycle_weights(s,q,n):
    """Exact folded negative binomial weights, modest integer s."""
    if type(s) is not int or s<0 or n<1:raise ValueError("integer shape")
    q=F(q)
    def conv(a,b):return [sum((a[j]*b[(i-j)%n] for j in range(n)),F()) for i in range(n)]
    w=[(1-q)*q**j/(1-q**n) for j in range(n)]
    a=[F(1)]+[F(0)]*(n-1)
    while s:
        if s&1:a=conv(a,w)
        w=conv(w,w);s//=2
    assert sum(a)==1
    return a

def shared_history(s,q,columns):
    """Exact rational tensor diagonal vs independent ages; arbitrary marked values."""
    n=len(columns[0])
    if any(len(c)!=n for c in columns):raise ValueError("shape")
    w=cycle_weights(s,q,n)
    def prod(a):
        r=F(1)
        for x in a:r*=x
        return r
    joint=[sum((w[j]*prod(c[(i+j)%n] for c in columns) for j in range(n)),F()) for i in range(n)]
    independent=[prod(sum((w[j]*c[(i+j)%n] for j in range(n)),F()) for c in columns) for i in range(n)]
    direct=[prod(c[i] for c in columns) for i in range(n)]
    assert sum(joint)==sum(direct)
    return dict(weights=w,joint=joint,independent=independent,direct=direct)

def unfold_mutation():
    x=[F(0),F(0)];y=[F(0),F(1)];q=F(1,B)
    assert [v%1 for v in x]==[v%1 for v in y]
    a=apply(1,q,x,False);b=apply(1,q,y,False)
    assert (b[0]-a[0])%1==q
    return dict(x=x,y=y,output_x=a,output_y=b)

def recover_correlations(q,observations):
    """Exact inversion of oriented computational Gamma responses at s=0..n-1."""
    n=len(observations)
    if not n:raise ValueError("empty response")
    a=[cycle_weights(j,q,n)+[F(observations[j])] for j in range(n)]
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]),None)
        if pivot is None:raise ValueError("singular response")
        a[j],a[pivot]=a[pivot],a[j]
        z=a[j][j];a[j]=[v/z for v in a[j]]
        for i in range(n):
            if i==j:continue
            z=a[i][j];a[i]=[x-z*y for x,y in zip(a[i],a[j])]
    return [x[-1] for x in a]

def response_control(q=F(1,16)):
    corr=[F(2),F(-1),F(4,3),F(5),F(1,7)]
    n=len(corr);reverse=[corr[-j%n] for j in range(n)]
    weights=[cycle_weights(j,q,n) for j in range(n)]
    dot=lambda x,y:sum((a*b for a,b in zip(x,y)),F())
    r=[dot(w,corr) for w in weights];rr=[dot(w,reverse) for w in weights]
    assert recover_correlations(q,r)==corr and recover_correlations(q,rr)==reverse and r!=rr
    sym=[]
    for w in weights:
        p=[sum((w[i]*w[(i-j)%n] for i in range(n)),F()) for j in range(n)]
        assert dot(p,corr)==dot(p,reverse)
        sym.append(dot(p,corr))
    return dict(q=q,correlation=corr,reversed=reverse,oriented=r,reversed_oriented=rr,symmetric=sym)
