"""Finite receipts for APT; complex DFT values are diagnostic only."""
from fractions import Fraction as F
from math import sqrt,log
from pathlib import Path
import importlib.util
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from permutative_attention import MarkedAttention,MarkedEdge,affine_character_turn,affine_inject,affine_inverse
spec=importlib.util.spec_from_file_location("cofactoris_probe",HERE/"cofactoris_probe.py")
CN=importlib.util.module_from_spec(spec);spec.loader.exec_module(CN)
RP=CN.RP;CP=CN.CP;PV=CN.PV;DC=CN.DC
b=16


def general_probe():
    edges=[MarkedEdge("ab0","x","a",F(1,8)),MarkedEdge("ab1","x","b",F(3,8)),
           MarkedEdge("ac","z","a",F(1,4)),MarkedEdge("cc","z","c",F(1,4)),
           MarkedEdge("unavailable","unused","unused",F(0))]
    C=MarkedAttention(edges)
    f={"a":F(3),"b":F(-1),"c":F(4)}
    g={"a":F(-2),"b":F(5),"c":F(3)}
    u={"x":F(2),"z":F(-3)}
    kg=C.pullback(g);Dg=C.return_attention(g)
    assert C.pair(u,g)==C.inner(C.mu_x,u,kg)==C.inner(C.mu_y,C.adjoint(u),g)
    direct=C.inner(C.mu_y,f,{a:g[a]-Dg[a] for a in Dg})
    assert direct==C.laplacian_pair(f,g)
    loss=C.conditional_loss(g)
    assert loss==C.inner(C.mu_y,g,g)-C.inner(C.mu_x,kg,kg)
    # A second declared arithmetic carrier: shortened Collatz finite step.
    xs=tuple(range(1,25))
    C2=MarkedAttention([MarkedEdge((x,x%2),x,(3*x+1)//2 if x%2 else x//2,F(1,len(xs))) for x in xs])
    values={x:F(x) for x in xs}
    rev=C2.adjoint(values)
    assert rev[5]==F(3+10,2)
    assert C2.return_attention({y:F(y) for y in C2.mu_y})=={y:F(y) for y in C2.mu_y}
    return {"marks":len(C.edges),"positive_support":len([w for w in C.joint.values() if w]),
            "polarized_laplacian":str(direct),"conditional_loss":str(loss),
            "collatz_finite_fiber_5_reciprocal_mean":str(rev[5]),"collatz_global_claim":False}


def completed_finite(U,n,N):
    return U[N]/b**(N-n)


def chart(U,R,t,J,h,d,N):
    """Exact rational finite analytic completion. Remaining real tail charged."""
    q=h*b**d;n=t-J-d
    assert 1<=n<=t-J<=N
    H,theta,k,m,event,c=R[n]
    Hp,thetap,kp,mp,_,_=R[n-1]
    T=completed_finite(U,n,N)-U[n]
    S=DC.r(n)+T
    A=F(q)*(F(c,H)+theta/H+T)
    Fn=F(q*b*kp,Hp)
    target=F(h)*completed_finite(U,t-J,N)
    assert (A+Fn-target).denominator==1
    assert A==q*(S+b*thetap/Hp)
    # Finite forward source and exact omitted analytic tail bound.
    error=F(abs(q),b**(N-n)*(8*N+1)**2)
    return n,q,A,Fn,target,S,error


def finite_lift(B,h,kind):
    """Use exact radix lift. The 'calibration' band avoids tiny-horizon alias."""
    if kind=="calibration":
        d=0
        while abs(h)*b**(d+1)*8<=B**3:
            d+=1
    else:
        M=max(2,int(log(2+B)**(2/3)))
        d=0
        while (abs(h)*b**d)**2*M<B**6:
            d+=1
    return d


def project(v,bins):
    f=CP.IR.fft(v)
    return CP.IR.fft([a if k in bins else 0j for k,a in enumerate(f)],inverse=True)


def rms(v):
    return sqrt(sum(abs(x)**2 for x in v)/len(v))


def mean(v):
    return sum(v)/len(v)


def actual_coefficient(B,J,H):
    N=2*B+1;u,z=PV.native_fractional(N);eps=PV.completed_carries(u,z,N)
    coeff,_,_=CP.coefficients([v%b for v in z],eps,B,J,H,1/(8*b**(J+1)))
    return coeff


def finite_band_probe(B,M,Kc):
    J=1;h=1;d=finite_lift(B,h,"calibration");N=2*B+12
    U=CP.rational_history(N);R=RP.raw_cofactor(U)
    rows=[chart(U,R,t,J,h,d,N) for t in range(B,2*B)]
    A=[CP.char(v[2]) for v in rows];Fv=[CP.char(v[3]) for v in rows]
    target=[CP.char(v[4]) for v in rows]
    assert max(abs(x*y-z) for x,y,z in zip(A,Fv,target))<1e-10
    slope=[rows[i+1][1]*(rows[i+1][5]-rows[i][5]) for i in range(B-1)]
    # Finite band from rational slope range, padded by FIVE bins; NOT
    # inferred from Fourier output, and NOT the asymptotic APT-05 band.
    lo=(B*min(slope)).__floor__()-5
    hi=(B*max(slope)).__ceil__()+5
    I={k%B for k in range(lo,hi+1)}
    Opp={(-k-l)%B for k in I for l in range(-2*Kc,2*Kc+1)}
    Ah=project(A,I);Fhit=project(Fv,Opp)
    c=actual_coefficient(B,J,3)[0];clo=CP.vlow(c,Kc)
    cA=[x*y for x,y in zip(c,A)]
    bandproduct=[x*y for x,y in zip(clo,Ah)]
    outside=[x-y for x,y in zip(Fv,Fhit)]
    exact_zero=mean([x*y for x,y in zip(bandproduct,outside)])
    assert abs(exact_zero)<1e-10
    full=mean([x*y for x,y in zip(cA,Fv)])
    inside=mean([x*y for x,y in zip(cA,Fhit)])
    bound=rms([x-y for x,y in zip(cA,bandproduct)])*rms(outside)
    assert abs(full-inside)<=bound+1e-10
    # Coherent control obtains unit full product, mass in opposite band.
    lock=[x.conjugate() for x in A];lockhit=project(lock,Opp)
    assert abs(mean([x*y for x,y in zip(A,lock)])-1)<1e-10
    # True local plateau force banks with actual contextual variations.
    w,_,_=RP.fleet(M);assert all(w[i]>=w[i+1] for i in range(M-1))
    betas=[1+x.real/4 for x in c];vals=[]
    for i,row in enumerate(rows):
        n,q=row[:2]
        if i+M>B or any(R[v][4] for v in range(n,n+M)):
            continue
        H=R[n][0]
        assert all(R[v][0]==H==R[v-1][0] for v in range(n,n+M))
        weights=[float(wj)*betas[i+j] for j,wj in enumerate(w)]
        sym=sum(v*CP.char(F(q*R[n+j][5],H)) for j,v in enumerate(weights))/sum(weights)
        vals.append(abs(sym))
    return {"B":B,"finite_age_bank":M,"lift":d,"q":rows[0][1],"finite_band_kind":"rational_slope_calibration",
            "slope_min":float(min(slope)),"slope_max":float(max(slope)),
            "force_bins":len(I),"matched_bins":len(Opp),"force_outside_l2":rms([x-y for x,y in zip(A,Ah)]),
            "matched_cofactor_l2":rms(Fhit),"full_signed_real":full.real,"matched_signed_real":inside.real,
            "outside_abs":abs(full-inside),"outside_bound":bound,"coherent_matched_real":mean([x*y for x,y in zip(A,lockhit)]).real,
            "true_plateau_rows":len(vals),"plateau_gamma_symbol_mean_on_original_shell":sum(vals)/B,
            "max_analytic_turn_debt":float(max(r[6] for r in rows)),
            "max_analytic_turn_debt_exact":str(max(r[6] for r in rows))}


def local_ridge_probe(B=256,blocks=4,K=2):
    """Local tone ridge from exact finite S increments (calibration only)."""
    J=1;h=1;d=finite_lift(B,h,"calibration");N=2*B+12
    U=CP.rational_history(N);R=RP.raw_cofactor(U)
    rows=[chart(U,R,t,J,h,d,N) for t in range(B,2*B)]
    A=[CP.char(v[2]) for v in rows];Fv=[CP.char(v[3]) for v in rows]
    c=actual_coefficient(B,J,3)[0];D=B//blocks;assert 8*K<D
    full=0j;matched=0j;err2=0.;matched_count=0;control=0.
    for l in range(0,B,D):
        aa=A[l:l+D];ff=Fv[l:l+D];cc=c[l:l+D]
        # finite difference of literal analytic force at the first row;
        # the asymptotic proof uses the true derivative S'.
        nu=rows[l][1]*(rows[l+1][5]-rows[l][5])
        center=(nu*D).__floor__()
        E={k%D for k in range(center-K,center+K+2)}
        Jset={(-k-e)%D for k in E for e in range(-2*K,2*K+1)}
        matched_count+=len(Jset)
        ap=project(aa,E);clo=CP.vlow(cc,K);hit=project(ff,Jset)
        ca=[a*b for a,b in zip(cc,aa)];cal=[a*b for a,b in zip(clo,ap)]
        out=[a-b for a,b in zip(ff,hit)]
        assert abs(mean([a*b for a,b in zip(cal,out)]))<1e-10
        full+=D/B*mean([a*b for a,b in zip(ca,ff)])
        matched+=D/B*mean([a*b for a,b in zip(ca,hit)])
        err2+=D/B*rms([a-b for a,b in zip(ca,cal)])**2
        lock=project([a.conjugate() for a in aa],Jset)
        control+=D/B*mean([a*b for a,b in zip(aa,lock)]).real
    assert abs(full-matched)<=sqrt(err2)+1e-10
    return {"B":B,"blocks":blocks,"local_grid_length":D,"matched_bins_total":matched_count,
            "kind":"finite rational slope calibration; not asymptotic schedule",
            "outside_abs":abs(full-matched),"outside_bound":sqrt(err2),"coherent_matched_real":control}


def main():
    U=CP.rational_history(550);R=RP.raw_cofactor(U)
    lifts=[]
    for B,h in ((128,1),(256,-3),(256,5)):
        d=finite_lift(B,h,"asymptotic");q=h*b**d
        M=max(2,int(log(2+B)**(2/3)));assert q*q*M>=B**6 and q*q*M<b*b*B**6
        rows=[chart(U,R,t,1,h,d,550) for t in range(B,2*B)]
        assert any(R[v[0]][4] for v in rows)
        lifts.append({"B":B,"h":h,"d":d,"q":q,"rows":B,"structural_event_rows":sum(R[v[0]][4] for v in rows),
                      "max_tail_debt_exact":str(max(v[6] for v in rows))})
    out={"status":"finite exact identities and numerical diagnostics; normality open",
         "general_cucc":general_probe(),"exact_lifts":lifts,
         "band_diagnostics":[finite_band_probe(B,M,K) for B,M,K in ((128,2,3),(256,2,5),(512,3,9))],
         "local_ridge":local_ridge_probe()}
    print(json.dumps(out,sort_keys=True,indent=2))


if __name__=="__main__":
    main()
