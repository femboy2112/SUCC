"""Native predecessor cones, sparse seam and pure cofactor conic-ridge exposure."""
import importlib.util
from pathlib import Path
from fractions import Fraction as F
from math import floor,ceil,pi
import cmath
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("en_ra",HERE.parent/"principia_reactionis_absolutae/reaction.py")
RA=importlib.util.module_from_spec(spec);spec.loader.exec_module(RA)
IM,E,B,SRC,IO=RA.IM,RA.E,RA.B,RA.SRC,RA.IO

def power_depth(q):
    L=0
    while q>1 and q%B==0:q//=B;L+=1
    if q!=1:raise ValueError("radix power required")
    return L

def seam_ledger(path,delta=None):
    q=path["q"];L=power_depth(q)
    rr=path["records"];ts=[r["t"] for r in rr[1:]]
    sign=1 if all(t>0 for t in ts) else -1 if all(t<0 for t in ts) else 0
    observed=max(map(abs,ts),default=F());delta=observed if delta is None else F(delta)
    if not sign or not 0<delta<1 or observed>delta:raise ValueError("late same-sign force")
    g=-1
    while delta*B**(g+2)<=F(1,4):g+=1
    gap=max(1,g+2)
    seams=[];ordinary=[]
    for a,z in zip(rr,rr[1:]):
        v=z["v"];extra=(v==B if sign>0 else v==-1)
        assert 0<=v<B or extra
        if extra:
            if seams:assert z["n"]-seams[-1]>=gap
            assert (z["xi"]<=delta if sign>0 else 1-z["xi"]<=delta)
            seams.append(z["n"])
        else:
            assert a["cell"]%(q//B)==z["cell"]//B
            ordinary.append(z["n"])
    bad=set();ok=0
    for i in range(len(rr)):
        for r in range(1,min(L,len(rr)-i)):
            ni,nj=rr[i]["n"],rr[i+r]["n"]
            if any(ni<s<=nj for s in seams):
                bad.add(ni);continue
            assert rr[i]["cell"]%(q//B**r)==rr[i+r]["cell"]//B**r
            ok+=1
    assert len(bad)<=L*len(seams)
    return dict(delta=delta,observed=observed,sign=sign,L=L,gap_lower=gap,seams=seams,
                ordinary=ordinary,bad_starts=sorted(bad),clean_overlap_checks=ok)

def cone(z,t,r,q,full=False):
    """All r-step outcomes of one interval, without conditioning intermediate observations."""
    b=B**r;lo,hi=(F(),F(1)) if full else (z["lo"],z["hi"])
    left=b*(z["cell"]+lo)+t;right=b*(z["cell"]+hi)+t
    out={};ledger=[]
    for k in range(floor(left),ceil(right)):
        l=max(left,F(k));u=min(right,F(k+1))
        if l>=u:continue
        a=k%q;p=(u-l)/(right-left)
        out[a]=out.get(a,F())+p
        ledger.append(dict(cell=a,integer_cell=k,left=l,right=u,p=p))
    assert sum(out.values())==1
    return dict(left=left,right=right,weights=out,unwrapped=ledger)

def mask_risk(left,right,q,mask):
    """Exact periodic antiderivative; no enumeration of full revolutions."""
    if not left<right:raise ValueError("positive interval")
    def primitive(x,a):
        k=floor((x-a)/q)
        return k+min(F(1),x-a-q*k)
    mass=sum((primitive(right,a)-primitive(left,a) for a in set(mask)),F())
    rho=mass/(right-left);beta=F(len(set(mask)),q)
    assert 0<=rho<=min(F(1),beta*(1+F(q)/(right-left)))
    return rho

def horizon_case(path,bank,lags=None):
    q=path["q"];L=power_depth(q);rr=path["records"];outer=set(bank["outer"])
    out=[]
    for r in (L-1,L) if lags is None else lags:
        if r<1:continue
        b=B**r
        for i in range(r,len(rr)):
            a,z=rr[i-r],rr[i];t=q*(z["raw"]-b*a["raw"])
            lo=b*(a["cell"]+a["lo"])+t;hi=b*(a["cell"]+a["hi"])+t
            rho=mask_risk(lo,hi,q,outer)
            l0=b*a["cell"]+t;u0=l0+b
            p0=mask_risk(l0,u0,q,outer)
            if r>=L:assert p0==bank["beta"]
            assert rho*(a["hi"]-a["lo"])<=p0
            out.append(dict(n=z["n"],lag=r,lo=lo,hi=hi,rho=rho,full_cell_risk=p0,
                            beta=bank["beta"],posterior_length=a["hi"]-a["lo"],
                            cap=min(F(1),bank["beta"]*(1+q/(hi-lo)))))
    return dict(records=out)

def oscillation(weights,L,r):
    """Analytic energy bound for all possible images of one b^-L cell."""
    if not 1<=r<=len(weights) or L<len(weights):raise ValueError("scope")
    a=max(weights)
    return 2*a*(2*r+F(7,B-1)*F(B)**(len(weights)-L))

def cone_case(path,bank,masks,lags=(1,2)):
    q=path["q"];L=power_depth(q);rr=path["records"];w=bank["weights"]
    if len(masks)!=len(rr):raise ValueError("length")
    outer=set(bank["outer"]);obs=[]
    for r in lags:
        if not 1<=r<L or r>len(w):continue
        om=oscillation(w,L,r);static_count=adaptive_count=0;hot_forced=0
        for i in range(r,len(rr)):
            a,z=rr[i-r],rr[i]
            f=z["raw"]-B**r*a["raw"];t=q*f
            c=cone(a,t,r,q);c0=cone(a,t,r,q,True)
            assert z["cell"] in c["weights"]
            # True r-step forecast: freeze the mark at earlier time; no intervening lookahead.
            mask=set(masks[i] if r==1 else masks[i-r])
            assert mask<=outer
            risk=sum((v for k,v in c["weights"].items() if k in outer),F())
            adaptive=sum((v for k,v in c["weights"].items() if k in mask),F())
            p0=sum((v for k,v in c0["weights"].items() if k in outer),F())
            ell=a["hi"]-a["lo"]
            assert risk*ell<=p0 and adaptive<=risk
            assert risk==mask_risk(c["left"],c["right"],q,outer)
            assert adaptive==mask_risk(c["left"],c["right"],q,mask)
            actual=IM.energy(z["raw"]%1,w)
            if risk:
                static_count+=1
                assert actual[1]>=bank["v"]-bank["margin"]-om
            if adaptive:adaptive_count+=1
            if actual[0]>=bank["v"]+om:assert risk==1;hot_forced+=1
            # Independently test phase-energy interval on two reachable rational endpoints/interior.
            for pt in (c["left"]/q,(c["left"]+c["right"])/(2*q)):
                box=IM.energy(pt%1,w)
                assert box[0]<=actual[1]+om and actual[0]<=box[1]+om
            obs.append(dict(n=z["n"],lag=r,earlier=a["n"],previous_cell=a["cell"],
                prev_interval=(a["lo"],a["hi"]),t=t,selected_cell=z["cell"],selected_phase=z["raw"],
                static_risk=risk,frozen_adaptive_risk=adaptive,full_cell_risk=p0,
                actual_energy=actual,oscillation=om,mask=sorted(mask),branches=c))
    return dict(q=q,M=len(w),margin=bank["margin"],records=obs)

def lift_setup(rows,X,N,h,depth=24):
    """Exact phase interval/force/absolute cofactor with one common lift q~X^4."""
    if h==0 or X<3 or abs(h)>=B*X**4:raise ValueError("late nonzero lift")
    d=0;k=h
    while abs(k)<X**4:d+=1;k*=B
    if X<=d+2 or h==0:raise ValueError("late nonzero lift")
    assert abs(k)<B*X**4
    out=[]
    for t in range(X,X+N):
        n=t-d;o=rows[n-1]
        slo,shi=SRC.tail_interval(n,depth)
        slo+=rows[n]["force"];shi+=rows[n]["force"]
        qS=sorted((k*slo,k*shi))
        g=SRC.tail_interval(t,depth)
        actual=sorted((h*(rows[t]["raw"]+g[0]),h*(rows[t]["raw"]+g[1])))
        # No phase wrapping before checking the complete analytic lift.
        full=k*B*o["raw"];transport=(full+qS[0],full+qS[1])
        assert IO.overlaps(actual,transport)
        core=F(k*B*o["k"],o["H"])
        anchor=F(k*B)*o["theta"]/o["H"]
        wind=full-core-anchor;assert wind.denominator==1
        mu,D=F(9,16),F(73,256)
        C=1/(4*((F(n)-mu)**2-D))
        qc=k*C
        out.append(dict(t=t,n=n,q=k,d=d,source_force=rows[n]["force"],
                        force_interval=qS,conic_phase=qc,conic_discrepancy=(qS[0]-qc,qS[1]-qc),
                        phase_interval=actual,transported_interval=transport,prior_raw=full,
                        primary_cofactor=core,anchor=anchor,winding=int(wind),n_cofactor=(o["H"],o["k"],o["theta"],o["m"])))
    return out

# Floating complex checks are explicitly calibration; exact proof is in README.
def phase(x):return cmath.exp(2j*pi*float(x%1))
def mid(x):return (x[0]+x[1])/2
def mean(z):return sum(z)/len(z)
def norm2(z):return mean([abs(v)**2 for v in z]).real
def shift(z,j):return [z[(i+j)%len(z)] for i in range(len(z))]
def smooth(z,w,sgn=1):
    return [sum(float(a)*z[(i+sgn*j)%len(z)] for j,a in enumerate(w)) for i in range(len(z))]
def fourier(z):
    n=len(z);return [mean([v*cmath.exp(-2j*pi*k*j/n) for j,v in enumerate(z)]) for k in range(n)]
def inverse(f):
    n=len(f);return [sum(v*cmath.exp(2j*pi*k*j/n) for k,v in enumerate(f)) for j in range(n)]
def band(z,K,flat=False):
    n=len(z);f=fourier(z)
    for k in range(n):
        a=min(k,n-k)
        w=(max(0,1-a/(2*K))*2-max(0,1-a/K)) if flat else int(a<=K)
        f[k]*=w
    return inverse(f)
def mul(x,y):return [a*b for a,b in zip(x,y)]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def conjugate(x):return [a.conjugate() for a in x]

def ridge(lift,weights,K,mweights,lock=False):
    N=len(lift)
    if not 0<2*K<N//2:raise ValueError("finite Fourier scope")
    A=[phase(mid(r["force_interval"])) for r in lift]
    D=[phase(r["conic_phase"]) for r in lift]
    # Same-force completed lock: exact full cofactor equals conjugate A; not zero seed.
    F0=conjugate(A) if lock else [phase(r["prior_raw"]) for r in lift]
    z=mul(A,F0)
    observed=[1+0j]*N if lock else [phase(mid(r["phase_interval"])) for r in lift]
    err=max(abs(a-b) for a,b in zip(z,observed));assert err<1e-8
    y=smooth(smooth(z,weights),weights,-1)
    c=conjugate(y);heat=norm2(smooth(z,weights))
    assert abs(mean(mul(c,z))-heat)<1e-9
    lo=band(F0,K,True);hi=sub(F0,lo)
    Rhi=mul(conjugate(D),band(mul(D,hi),2*K))
    outside=sub(hi,Rhi)
    L=mean(mul(c,mul(A,lo)));R=mean(mul(c,mul(A,Rhi)));O=mean(mul(c,mul(A,outside)))
    assert abs(L+R+O-heat)<1e-8
    assert abs(mean(mul(conjugate(Rhi),outside)))<1e-8
    # Orthogonal global matched projection; positive heat upper via actual receiver norm.
    assert abs(R)<=norm2(c)**.5*norm2(Rhi)**.5+1e-9
    # Same-current smaller-age centering; record one rank-one age deletion.
    w=[float(v/sum(mweights)) for v in mweights];Y=mul(c,Rhi)
    am=smooth(A,w);ym=smooth(Y,w)
    factored=mean(mul(am,ym));components=[]
    for j,v in enumerate(w):
        components.append(v*mean(mul(sub(shift(A,j),am),sub(shift(Y,j),ym))))
    assert abs(sum(components)+factored-R)<1e-8
    return dict(N=N,K=K,rank=4*K+1,heat=heat,ridge_mass=norm2(Rhi),receiver_norm2=norm2(c),
                low=[L.real,L.imag],outside=[O.real,O.imag],retained=[R.real,R.imag],
                analytic_phase_discrepancy=max(abs(a-b) for a,b in zip(A,D)),lift_error=err,
                factored=[factored.real,factored.imag],age0=[components[0].real,components[0].imag],
                rest_age=[sum(components[1:]).real,sum(components[1:]).imag],
                actual_vs_lock="same force comparison lock" if lock else "literal zero seed")
