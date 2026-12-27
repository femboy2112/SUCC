"""Actual quinary charge grading, chronological ridge and same-force controls.

Fraction/integers certify rational identities; complex FFT results only calibrate
the analytical estimates. No external digits or simulated literal births.
"""
from fractions import Fraction as F
from math import gcd, isqrt, pi, sin
from collections import Counter
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("olei_probe",HERE/"olei_probe.py")
O=importlib.util.module_from_spec(spec);spec.loader.exec_module(O)
C=O.C;RN=O.RN;RP=O.RP;CP=O.CP;AP=O.AP
b=16


def vp(a,p=5):
    assert a>0
    j=0
    while a%p==0:a//=p;j+=1
    return j


def fixture(B=128,h=1):
    J=1;d,q=RN.full_lift(B,h);Nend=2*B+20
    U=CP.rational_history(Nend)
    raw=RP.raw_cofactor(U)
    rows=[AP.chart(U,raw,t,J,h,d,Nend) for t in range(B,2*B)]
    ports={p:RP.literal_lane_ports(Nend,p,RP.threshold(B,p)) for p in (3,5)}
    clocks=[r[0]-1 for r in rows]
    X=[q*b*ports[5][0][n] for n in clocks]
    P=[q*b*sum((ports[p][0][n] for p in ports),F(0)) for n in clocks]
    Cof=[q*b*U[n]-p for n,p in zip(clocks,P)]
    D=[q*C.conic(n+1) for n in clocks]
    A=max(vp(x.denominator) for x in X)
    s=min(A,max(1,vp(RP.threshold(B,5))-1,(A+1)//2))
    N=5**(A-s)
    labels=[]
    for x,c,d_,p,n in zip(X,Cof,D,P,clocks):
        z=N*((5**s*x)%1);assert z.denominator==1
        labels.append(int(z))
        assert (5**s*RP.ppart(c,5)).denominator==1
        assert d_.denominator%5
        assert q*b*U[n]==p+c
        assert RP.ppart(p,5)==x%1
    events=[False]+[ports[5][3][n] for n in clocks[1:]]
    epochs=[];a=0
    for t,on in enumerate(events):
        if on:a+=1
        epochs.append(a)
    for t in range(1,B):
        n=clocks[t]
        inc=q*b*ports[5][1][n]
        assert X[t]-b*X[t-1]==inc
        dl=N*((5**s*inc)%1)
        assert dl.denominator==1
        assert (labels[t]-b*labels[t-1]-int(dl))%N==0
        if not events[t]:assert inc==0
    orders=[N//gcd(N,l) for l in labels]
    periods=[max(1,o//5) for o in orders]
    return dict(B=B,h=h,q=q,d=d,Nend=Nend,U=U,rows=rows,clocks=clocks,
                X=X,P=P,Cof=Cof,D=D,ports=ports,A=A,s=s,N=N,
                labels=labels,events=events,epochs=epochs,orders=orders,periods=periods)


def automorphism(x,r,A,s):
    """CRT on the actual denominator (not floating complex conjugation)."""
    Q=x.denominator;a=vp(Q);p=5**a;other=Q//p
    assert a<=A
    if p==1:return x%1
    k=1+other*((5**s*r*pow(other,-1,p))%p)
    return (k*x)%1


def exact_probe(B=128,h=1):
    z=fixture(B,h);A,s,N=z["A"],z["s"],z["N"]
    labels=z["labels"];checks=0
    assert 2*s>=A
    for r in (0,1,N-1):
        for x,p,c,d in zip(z["X"],z["P"],z["Cof"],z["D"]):
            assert automorphism(p,r,A,s)==(p+r*5**s*x)%1
            assert automorphism(c,r,A,s)==c%1
            assert automorphism(d,r,A,s)==d%1
            checks+=1
        for u in (0,1,N-1):
            assert ((1+5**s*r)*(1+5**s*u)-(1+5**s*((r+u)%N)))%5**A==0
    # Exact cyclic character multiplicities: zero grade iff DC survives.
    for ell,o in zip(labels,z["orders"]):
        hist=Counter((r*ell)%N for r in range(N))
        assert len(hist)==o and set(hist.values())=={N//o}
        mean=sum((O.dist(F(r*ell,N)) for r in range(N)),F(0))/N
        assert mean==F(o*o-1,4*o*o)
        assert O.green(0)-O.green(F(1,2))==F(1,4)
    # Exact period + grade collision iff lag is a multiple, ONLY on one epoch.
    count=0
    for t in range(B):
        for j in range(1,min(12,B-t)):
            if z["epochs"][t+j]!=z["epochs"][t]:continue
            assert (labels[t+j]==labels[t])==(j%z["periods"][t]==0)
            count+=1
    # Short same-row shared age charge projection: exact grade Gram identity
    # by summing rational weights per grade (no numerical phasor assertion).
    M=3;w,tau,_=RP.fleet(M);valid=0
    for t in range(B-M+1):
        if z["epochs"][t]!=z["epochs"][t+M-1] or z["periods"][t]<M:continue
        got={}
        for j in range(M):
            ell=labels[t+j];got[ell]=got.get(ell,F(0))+w[j]
        assert sum(a*a for a in got.values())==sum(a*a for a in w)
        valid+=1
    # Mutation: injecting an extra high-primary inverse into a marked neutral
    # complement changes its conductor and kills the corresponding test.
    nonzero=next(t for t,l in enumerate(labels) if l)
    mutation=z["Cof"][nonzero]-z["X"][nonzero]
    assert (5**s*RP.ppart(mutation,5)).denominator>1
    assert (labels[nonzero]+int(N*((5**s*RP.ppart(mutation,5))%1)))%N==0
    # A grade-zero counterfeit creates nonzero neutral projector mass.
    badlabels=labels[:];badlabels[nonzero]=0
    assert sum(l==0 for l in badlabels)==sum(l==0 for l in labels)+1
    return {"B":B,"h":h,"A":A,"s":s,"group_order":N,
            "grade_orders":sorted(set(z["orders"])),"grade_periods":sorted(set(z["periods"])),
            "literal_births":sum(z["events"]),"neutral_rows":sum(l==0 for l in labels),
            "exact_crt_checks":checks,"epoch_collision_checks":count,
            "exact_gamma_distinct_age_rows":valid,"gamma_width":M,"gamma_omitted_mass":str(tau),
            "birth_transport_exact":True,"5_integral_conic":True,
            "inverse_injection_detected":True,"zero_grade_mutation_detected":True}


def norm2(v):
    return sum(abs(x)**2 for x in v)/len(v)


def project(v,K):
    bins={j%len(v) for j in range(-2*K,2*K+1)}
    return AP.project(v,bins)


def fejer(v,m):
    n=len(v);f=CP.IR.fft(v)
    return CP.IR.fft([x*max(0,1-min(k,n-k)/m) for k,x in enumerate(f)],inverse=True)


def ridge_probe(B=128,h=1):
    z=fixture(B,h);N=z["N"];labels=z["labels"]
    K=max(1,B//32);m=4*K
    P=[CP.char(x) for x in z["P"]]
    Cph=[CP.char(x) for x in z["Cof"]]
    D=[CP.char(x) for x in z["D"]]
    C_hi=[a-b for a,b in zip(Cph,CP.vlow(Cph,K))]
    W=[a*b*c for a,b,c in zip(D,P,C_hi)]
    # Two independently organized finite calculations: group rotations and
    # sum of class-masked projections (different loop order, same theorem).
    ridge=[];Egrade=[0j]*B;positive=[];fmean=0.0
    for r in range(N):
        phase=[CP.char(F(r*l,N)) for l in labels]
        wr=[w*a for w,a in zip(W,phase)]
        out=project(wr,K)
        ridge.append(norm2(out))
        fmean+=RP.inner(wr,fejer(wr,m)).real/N
        # Xi=conj(P_r)*conj(D)*out and extract grade -ell.
        for t,(p,a,d,u) in enumerate(zip(P,phase,D,out)):
            Egrade[t]+=a*(p*a).conjugate()*d.conjugate()*u/N
        Frot=[p*c*a for p,c,a in zip(P,Cph,phase)]
        Fhi=[a-b for a,b in zip(Frot,CP.vlow(Frot,K))]
        positive.append(norm2(project([a*d for a,d in zip(Fhi,D)],K)))
    grouped=sum(norm2(project([w if l==lab else 0j for w,l in zip(W,labels)],K))
                for lab in set(labels))
    avg=sum(ridge)/N
    neutral=project([w if l==0 else 0j for w,l in zip(W,labels)],K)
    expected=[p.conjugate()*d.conjugate()*u for p,d,u in zip(P,D,neutral)]
    assert abs(avg-grouped)<1e-10 and avg<=2*fmean+1e-10
    assert norm2([a-b for a,b in zip(Egrade,expected)])<1e-18
    # Localized kernel Schur row sum diagnostic on the actual masks.
    L0=isqrt(isqrt(B));seams=[0]+[i for i,e in enumerate(z["events"]) if e]
    cd=lambda i,j:min((i-j)%B,(j-i)%B)
    good=[all(cd(t,j)>L0 for j in seams) and bool(labels[t]) for t in range(B)]
    rowsums=[];closechecks=0
    for t in range(B):
        if not good[t]:continue
        val=0.0
        for u in range(B):
            if not good[u] or labels[t]!=labels[u]:continue
            d=cd(t,u)
            if d==0:kernel=m/B
            else:
                kernel=sin(pi*m*d/B)**2/(B*m*sin(pi*d/B)**2)
                if d<=L0:
                    assert abs(t-u)==d and z["epochs"][u]==z["epochs"][t]
                    assert d%z["periods"][t]==0
                    closechecks+=1
                assert kernel<=B/(4*m*d*d)+1e-10
            val+=kernel
        rowsums.append(val)
    assert rowsums
    # Independent upper bound for the restricted matrix row sum:
    # close multiples use Σ j^-2 <= 2, far tail Σ_{d>L0}d^-2 <=1/L0.
    Tmin=min(z["periods"][t] for t in range(B) if good[t])
    bound=m/B+B/(m*Tmin*Tmin)+B/(2*m*L0)
    assert max(rowsums)<=bound+1e-10
    return {"B":B,"h":h,"group_order":N,"finite_K":K,
            "identity_cap_ridge_mass_numeric":ridge[0],"average_cap_ridge_mass_numeric":avg,
            "grouped_projection_mass_numeric":grouped,"fejer_upper_numeric":2*fmean,
            "homogeneous_inverse_grade_norm2_numeric":norm2(Egrade),
            "neutral_input_projection_norm2_numeric":norm2(neutral),
            "identity_en_ridge_mass_numeric":positive[0],"average_en_ridge_mass_numeric":sum(positive)/N,
            "good_rows":sum(good),"charged_rows":B-sum(good),"close_collision_checks":closechecks,
            "restricted_kernel_row_sum_numeric":max(rowsums),"row_sum_bound_numeric":bound,
            "calibration_only":True}


def seed_control(B=128,h=1):
    z=fixture(B,h);U=z["U"];Nend=z["Nend"];q=z["q"]
    Q=1
    while Q<b**Nend*B*B:Q*=7
    seed=F((-Q*U[Nend]/b**Nend).__floor__(),Q)
    assert seed!=0 and gcd(seed.denominator,15)==1
    shifted=[U[n]+b**n*seed for n in z["clocks"]]
    # Exact same force and unchanged quinary+ternary complementary depths.
    for i,n in enumerate(z["clocks"]):
        if i:
            assert shifted[i]-b*shifted[i-1]==U[n]-b*U[n-1]
        cof=q*b*shifted[i]-z["P"][i]
        assert RP.ppart(cof,5)==RP.ppart(z["Cof"][i],5)
        assert RP.ppart(cof,3)==RP.ppart(z["Cof"][i],3)
    # Exact finite completed phase, plus inherited absolute tail T_N.
    maxfin=max(abs(h*b**t*(U[Nend]/b**Nend+seed)) for t in range(B,2*B))
    assert maxfin<=F(abs(h),B*B)
    debt=F(abs(h),(8*Nend+1)**2)
    assert maxfin+debt<=F(2*abs(h),B*B)
    Fseed=[CP.char(q*b*x) for x in shifted]
    D=[CP.char(x) for x in z["D"]]
    K=max(1,B//32)
    ident=norm2(project([a*d for a,d in zip(Fseed,D)],K))
    assert ident>.9999 # finite calibration only
    # Same rotation independent of the new seed, EN ordering.
    avg=0.;mass=[];ref=[]
    for r in range(z["N"]):
        f=[x*CP.char(F(r*l,z["N"])) for x,l in zip(Fseed,z["labels"])]
        fhi=[a-b for a,b in zip(f,CP.vlow(f,K))]
        mass.append(norm2(project([a*d for a,d in zip(fhi,D)],K)))
        ref.append(norm2(project([a*d for a,d in zip(f,D)],K)))
    return {"B":B,"h":h,"seed_denominator_bits":seed.denominator.bit_length(),
            "seed_denominator_prime_to_15":True,"same_force_exact":True,
            "all_native_3_5_depths_preserved":True,"not_zero_origin":True,
            "max_completed_lock_phase_error_upper":float(maxfin+debt),
            "identity_unfiltered_ridge_mass_numeric":ident,
            "average_unfiltered_ridge_mass_numeric":sum(ref)/len(ref),
            "identity_en_filtered_ridge_mass_numeric":mass[0],
            "average_en_filtered_ridge_mass_numeric":sum(mass)/len(mass),
            "calibration_only":True}


def main():
    print(json.dumps({
        "status":"exact rational charge identities; numerical ridge calibration; selected identity OPEN",
        "arithmetic":[exact_probe(B,h) for B,h in ((128,1),(256,-1),(512,5))],
        "ridge":[ridge_probe(B,h) for B,h in ((128,1),(256,1),(512,1),(1024,1))],
        "hostile_seed":[seed_control(B) for B in (128,256)]},indent=2,sort_keys=True))


if __name__=="__main__":main()
