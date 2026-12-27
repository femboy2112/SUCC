"""Exact arithmetic receipts for MO. No external digit/phase inputs."""
import hashlib
import importlib.util
import itertools
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("go", HERE.parent/"principia_genesis_observatoris"/"probe.py")
go=importlib.util.module_from_spec(spec)
spec.loader.exec_module(go)
b=16
DS=((3,6),(4,4),(5,5))


def conv(P,Q):
    z=[0]*(len(P)+len(Q)-1)
    for i,a in enumerate(P):
        for j,c in enumerate(Q):
            z[i+j]+=a*c
    return z


def delta(d):
    return [(-1)**i*math.comb(d,i) for i in range(d+1)]


def val(P,x):
    return sum(c*x**i for i,c in enumerate(P))


def dot(P,X):
    return sum((c*x for c,x in zip(P,X)),F(0))


def raw_prefix(last,source=go.forcing,seed=F(0)):
    U=[seed]
    for j in range(1,last+1):
        U.append(b*U[-1]+source(j))
    return U


def fold_record(N,t,Q,U,events):
    P=conv([-b,1],Q)
    L=len(P)
    Z=[b**t*x for x in U[N:N+L]]
    I=[Z[i+1]-b*Z[i] for i in range(L-1)]
    anchor=Z[0]
    rebuilt=[anchor]
    for x in I:
        rebuilt.append(b*rebuilt[-1]+x)
    assert rebuilt==Z and val(P,b)==0
    assert dot(P,Z)==dot(Q,I)
    marks=[]
    for i,h in enumerate(Q):
        row=events[N+i+1]
        lanes=[]
        for lane in row["lanes"]:
            c,d=lane["c"],lane["d"]
            assert sum(m[2] for m in lane["marks"])+lane["deck"]==F(c,d)
            weight=b**t*h
            lanes.append(dict(raw=lane,weight=weight,
                 weighted_marks=[weight*m[2] for m in lane["marks"]],
                 weighted_deck=weight*lane["deck"]))
        marks.append(dict(row=N+i+1,lanes=lanes))
    sewn=sum((sum(z["weighted_marks"])+z["weighted_deck"]
              for row in marks for z in row["lanes"]),F())
    assert sewn==dot(P,Z)
    # Shared future cutoff: exact signed tail projection, no independent errors.
    end=N+L+max(8,t+4)
    tails=[go.tail_interval(N+i,end-N-i) for i in range(L)]
    assert -b**t*dot(P,[x[0] for x in tails])==sewn
    assert -b**t*dot(P,[x[1] for x in tails])==sewn
    return dict(N=N,t=t,P=P,Q=Q,anchor=anchor,Z=Z,I=I,marks=marks,
                tail_cut=end,tails=tails,result=sewn)


def fake_tail(n):
    return F(1,64*(n+1)**2)


def fake_force(j):
    return b*fake_tail(j-1)-fake_tail(j)


def max_arc(phases,width):
    points=sorted(x%1 for x in phases)
    xs=points+[x+1 for x in points]
    j=0;cap=0
    for i in range(len(points)):
        j=max(i,j)
        while j<i+len(points) and xs[j]-xs[i]<=width:
            j+=1
        cap=max(cap,j-i)
    return cap


def bank(B,t,Q,source=go.forcing):
    U=raw_prefix(2*B+len(Q),source)
    P=conv([-b,1],Q)
    Z=[b**t*x for x in U]
    vals=[]
    for N in range(B,2*B):
        direct=dot(P,Z[N:N+len(P)])
        local=b**t*dot(Q,[source(N+j+1) for j in range(len(Q))])
        assert direct==local
        vals.append(local)
    C=F(b**t,B**2)
    # Finite exact uniform-center cap by raw min gap and span.
    # MO-7 upper bound specialized to each tested lag, using no asymptotics.
    width=F(1,B);L=min(5,B)
    pair_caps=[]
    for ell in range(1,L):
        w=[Z[n+ell]-b**ell*Z[n] for n in range(B,2*B-ell)]
        assert all(x>y for x,y in zip(w,w[1:]))
        gap=min((x-y for x,y in zip(w,w[1:])),default=F(1))
        span=w[0]-w[-1]
        arc=min(F(1),(1+b**ell)*width)
        cap=min(len(w),(go.cs.ceil(span)+2)*(1+go.cs.floor(arc/gap)))
        # Enumerate contacts at all centers of *W*, not candidate Z seeds.
        assert max_arc(w,arc)<=cap
        pair_caps.append(dict(ell=ell,gap=gap,span=span,arc=arc,cap=cap))
    count=max_arc(Z[B:2*B],width)
    blockcap=min(B,math.ceil(B/L)+sum(x["cap"] for x in pair_caps))
    assert count<=blockcap
    return dict(B=B,t=t,C=C,Q=Q,P=P,values=vals,phases=[x%1 for x in Z[B:2*B]],
                anchor=Z[B],last=Z[2*B-1],width=width,maximum=count,
                blockcap=blockcap,pair_caps=pair_caps,
                character=go.mean_character([go.point(v) for v in vals]))


def boxes(N,d,mesh=3):
    """Certified interval integration of MO-9 on rectangular parameter boxes.
    No quadrature point is treated as an exact value; densities monotone.
    Normalize by the exact original signed source difference.
    """
    a=8*N+1;m=d+2
    # K_d = 8^d (m-1)! * sum c int p^-m dv
    K=dot(delta(d),[go.forcing(N+i+1) for i in range(d+1)])
    assert K>0
    norm=K/(8**d*math.factorial(m-1))
    bins=[]
    for q,c in DS:
        for index in itertools.product(range(mesh), repeat=d+1):
            p0=F(a)+F(q*index[0]+8*sum(index[1:]),mesh)
            p1=p0+F(q+8*d,mesh)
            volume=F(c,mesh**(d+1))
            mass=[volume/p1**m,volume/p0**m]
            bins.append((p0,p1,mass))
    assert sum(z[2][0] for z in bins)<=norm<=sum(z[2][1] for z in bins)
    # Densities and observables are positive. Bounding their products
    # independently gives rigorous outer sums (not a high-precision quadrature).
    def expectation(fn):
        lo=F();hi=F()
        for p0,p1,mass in bins:
            f0,f1=fn(p0,p1)
            lo+=mass[0]*f0;hi+=mass[1]*f1
        return [lo/norm,hi/norm]
    # For the fixed point exploit L(s)=1/(1+s)+ E[as(p-a)/((p+as)(a+as))].
    # This isolates the constant part exactly and bounds just the small correction.
    vmax=5+8*d
    mu0=F(59,30)+4*d
    var0=sum((F(c*q*q,45) for q,c in DS),F())-F(59,30)**2+F(16*d,3)
    # Covariance(f(chi),chi) is nonpositive and absolute value is
    # <= m/a Var(chi); denominator E f >= (1+vmax/a)^(-m).
    mean_bound=[max(F(0),mu0-F(m,a)*var0*(1+F(vmax,a))**m),mu0]
    def L(s):
        base=1/(1+s)
        extra=expectation(lambda p0,p1:[a*s*(p0-a)/((p0+a*s)*(a+a*s)),
                                        a*s*(p1-a)/((p1+a*s)*(a+a*s))])
        coeff=s/(a*(1+s)**2)
        aux=[coeff*mean_bound[0]/(1+F(vmax,a)/(1+s)),coeff*mean_bound[1]]
        return [base+max(extra[0],aux[0]),base+min(extra[1],aux[1])]
    # Root endpoints certified independently; split with lower upper envelopes.
    def root_side(which):
        lo,hi=F(0),F(1)
        for _ in range(27):
            mid=(lo+hi)/2
            if L(mid)[which]>mid:lo=mid
            else:hi=mid
        return lo if which==0 else hi
    root=[root_side(0),root_side(1)]
    assert root[0]<=root[1]
    # log(1+x) in [x-x²/2,x] avoids costly log quadrature.
    mu=expectation(lambda p0,p1:[p0-a,p1-a])
    mu=[max(mu[0],mean_bound[0]),min(mu[1],mean_bound[1])]
    assert mu[0]<=mu[1]
    logs=[max(F(),mu[0]/a-F(vmax*vmax,2*a*a)),mu[1]/a]
    golden=[F(6180339887498948,10**16),F(6180339887498949,10**16)]
    assert golden[0]**2+golden[0]<1<golden[1]**2+golden[1]
    # gamma cancels exactly in the difference of Oily offsets.
    correction=go.scale(go.sub(go.sub(root,golden),logs),a)
    goldgamma=go.sub(golden,go.gamma_bracket())
    oily=go.add(goldgamma,go.scale(correction,F(1,a)))
    return dict(N=N,d=d,a=a,m=m,K=K,norm=norm,mesh=mesh,
                mean_v=mu,baseline=F(59,30)+4*d,root=root,logs=logs,
                correction=correction,oily=oily,
                total_boxes=len(bins))


def enc(x):
    return go.encode(x)


def digest(x):
    return hashlib.sha256(enc(x).encode()).hexdigest()


def run():
    controls=[(0,0,[1]),(17,4,[1,-2,1]),(73,8,[3,0,-2,1]),(257,11,delta(4))]
    last=max(N+len(Q) for N,t,Q in controls)
    U=raw_prefix(last)
    ev={j:go.event(j) for j in range(1,last+1)}
    folds=[fold_record(N,t,Q,U,ev) for N,t,Q in controls]
    # Non-overlapping holdout shells, a short/critical/high-order age probe.
    banks=[bank(64,2,[1]),bank(113,4,delta(1)),bank(257,5,[1]),bank(521,8,delta(1)),
           bank(1021,11,delta(2)),bank(79,7,[2,0,1])]
    fake=bank(127,7,delta(1),fake_force)
    fake_U=raw_prefix(253,fake_force)
    for N in range(127,254):
        assert (fake_U[N]+fake_tail(N))*b**7==b**(N+7)*fake_tail(0)
        assert (b**(N+7)*fake_tail(0)).denominator==1
    oil=[boxes(n,d,4) for n,d in ((17,0),(129,1),(1021,2),(2053,3))]
    return dict(scope="exact native inherited deck quotient; finite samples not asymptotic estimates",
                folds=folds,events=list(ev.values()),banks=banks,rational_control=fake,oily=oil)


def compact(d):
    def small(x):
        return dict(B=x["B"],t=x["t"],C=x["C"],P=x["P"],Q=x["Q"],
                    char={k:go.outward(v) for k,v in x["character"].items() if k!="error"},
                    width=x["width"],max_arc=x["maximum"],blockcap=x["blockcap"],
                    value_sha256=digest(x["values"]),phase_sha256=digest(x["phases"]),
                    sha256=digest(x))
    return dict(scope=d["scope"],full_sha256=digest(d),folds=[dict(N=x["N"],t=x["t"],
                 P=x["P"],Q=x["Q"],sha256=digest(x)) for x in d["folds"]],
                event_count=len(d["events"]),banks=[small(x) for x in d["banks"]],
                rational_control=small(d["rational_control"]),
                oily=[dict(N=x["N"],d=x["d"],boxes=x["total_boxes"],
                          mean_v=go.outward(x["mean_v"]),root=go.outward(x["root"]),
                          correction=go.outward(x["correction"]),oily=go.outward(x["oily"]),
                          sha256=digest(x)) for x in d["oily"]])


if __name__=="__main__":
    result=run()
    print(enc(result if "--full" in sys.argv else compact(result)))
