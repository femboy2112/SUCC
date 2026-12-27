"""Exact source conic/curvature and Gamma-tail receipts.
Complex Fourier outputs are finite calibration, not asymptotic certificates.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt, sqrt
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("numeratorum_probe",HERE/"numeratorum_probe.py")
RN=importlib.util.module_from_spec(spec);spec.loader.exec_module(RN)
AP=RN.AP;CP=RN.CP;RP=RN.RP;DC=RN.DC;CN=RN.CN
b=16
MU=F(9,16);D=F(73,256);KAPPA=D/2
LANES=((F(1,2),2),(F(3,8),1),(F(1,4),1))


def geometric_moment(k):
    # Stirling conversion from independently known factorial moments
    stir=[1]
    for m in range(1,k+1):
        nxt=[0]*(m+1)
        for i,v in enumerate(stir):
            nxt[i]+=i*v;nxt[i+1]+=v
        stir=nxt
    return sum((F(v*factorial(i),15**i) for i,v in enumerate(stir)),F(0))


def u_moment(k):
    return sum((w*(F(7,8)**(k+1)-a**(k+1))/F(k+1) for a,w in LANES),F(0))/F(15,8)


def y_moment(k):
    return sum((comb(k,i)*u_moment(i)*(-1)**(k-i)*geometric_moment(k-i) for i in range(k+1)),F(0))


def centered_moment(k):
    return sum((comb(k,i)*(-MU)**(k-i)*y_moment(i) for i in range(k+1)),F(0))


def signed_coefficient(k):
    """Independent expansion of the original four signed reciprocal lanes."""
    return sum((F(w,8)*sum((comb(k-1,j)*F(o,8)**(k-1-j)*(-1)**j*geometric_moment(j)*F(16,15)
                             for j in range(k)),F(0)) for o,w in DC.POLES),F(0))


def conic(x,a=MU,d=D):
    return 1/(4*((F(x)-a)**2-d))


def source_bounds(x,terms=24):
    """Literal finite source sum; positive mixture bounds remaining tail."""
    x=F(x)
    assert x>F(7,8)
    lo=sum((sum((F(w,1)/(8*(x+j)-o) for o,w in DC.POLES),F(0))/b**j for j in range(terms)),F(0))
    hi=lo+F(1,4*b**terms)/(x+terms-F(7,8))**2
    assert 0<lo<hi
    return lo,hi


def sqrt_bounds(t,digits=38):
    assert t>=0
    scale=10**digits
    floor=isqrt((t.numerator*scale**2)//t.denominator)
    lo=F(floor,scale);hi=F(floor+1,scale)
    assert lo*lo<=t<hi*hi
    return lo,hi


def clock_bounds(x,terms=24):
    s0,s1=source_bounds(x,terms)
    return sqrt_bounds(1/(4*s1))[0],sqrt_bounds(1/(4*s0))[1]


def delta_bounds(x,terms=24):
    L0,L1=clock_bounds(x,terms);X=F(x)-MU
    return X-L1,X-L0


def signed_squared_defect(x):
    s0,s1=source_bounds(x)
    exact=(F(x)-MU)**2-D
    return 1/(4*s1)-exact,1/(4*s0)-exact


def m_bounds(x,k,terms=24):
    # m_k from derivative of original source; derivative tail positive
    v,debt=RN.S_derivative(x,k-2,terms)
    f=F(4*(-1)**(k-2),factorial(k-1))
    # derivative tail sign known by positive mixture, and sharp tail
    lo=f*v
    hi=lo+F(1,16**terms)/(F(x+terms)-F(7,8))**k
    assert lo>0
    return lo,hi


def log_small(v,terms=36):
    """Exact rational enclosure for log(v), 1<=v<=2."""
    assert 1<=v<=2
    z=(v-1)/(v+1)
    lo=2*sum((z**(2*k+1)/F(2*k+1) for k in range(terms)),F(0))
    hi=lo+2*z**(2*terms+1)/(F(2*terms+1)*(1-z*z))
    return lo,hi


def log_bounds(n):
    k=0;v=F(n)
    while v>2:
        v/=2;k+=1
    a,c=log_small(v);b,d=log_small(F(2))
    return a+k*b,c+k*d


def interval_decimal(lo,hi,digits=20):
    """Outward decimal rationals, never rounded floating endpoints."""
    scale=10**digits
    a=(lo*scale).__floor__();b=(hi*scale).__ceil__()
    def fmt(n):
        sign="-" if n<0 else ""
        n=abs(n);return sign+str(n//scale)+"."+str(n%scale).zfill(digits)
    return [fmt(a),fmt(b)]


def gamma_probe(A,N):
    total0=F(0);total1=F(0);harm=F(0);products={z:[F(1),F(1)] for z in (1,2)}
    for n in range(1,N+1):
        lo,hi=delta_bounds(A*n,32)
        lo*=A/KAPPA;hi*=A/KAPPA
        assert lo>0
        err=F(1,1)/(KAPPA*A*n*n)
        assert lo>=F(1,n)-err and hi<=F(1,n)+err
        total0+=lo;total1+=hi;harm+=F(1,n)
        for z in products:
            products[z][0]*=1+z*lo
            products[z][1]*=1+z*hi
    log0,log1=log_bounds(N+1)
    # Finite normalized curvature deficit and actual correction
    low=total0-log1;high=total1-log0
    correction0=total0-harm;correction1=total1-harm
    assert max(abs(correction0),abs(correction1))<=2/(KAPPA*A)
    assert high-low<F(1,10**15)
    return {"dilation":A,"N":N,"finite_part_interval":interval_decimal(low,high),
            "exact_enclosure_width_lt":"1e-15",
            "correction_interval":interval_decimal(correction0,correction1),
            "gamma_product_intervals":{str(z):interval_decimal(bounds[0]/N**z,bounds[1]/N**z) for z,bounds in products.items()},
            "proved_correction_bound":str(2/(KAPPA*A)),
            "harmonic_tail_bound":str(F(1,2*N))}


def phase_rigidity_probe(B):
    d,q=RN.full_lift(B,1)
    good=[];wrong_d=[];wrong_a=[];max_error=F(0)
    for n in range(B,2*B):
        lo,hi=source_bounds(n);sc=conic(n)
        max_error=max(max_error,abs(q*(lo-sc)),abs(q*(hi-sc)))
        good.append(CP.char(q*(lo-sc)))
        wrong_d.append(CP.char(q*(lo-conic(n,MU,F(0)))))
        wrong_a.append(CP.char(q*(lo-conic(n,F(0),D))))
    return {"B":B,"q":q,"max_conic_turn_error_upper":interval_decimal(max_error,max_error)[1],
            "authentic_conic_coherence":abs(AP.mean(good)),
            "zero_offset_coherence":abs(AP.mean(wrong_d)),
            "wrong_shift_coherence":abs(AP.mean(wrong_a)),
            "complex_coherence_numeric_only":True}


def shadow_probe(B=256):
    N=2*B+40;U=CP.rational_history(N);R=RP.raw_cofactor(U)
    edits,_,_=CN.build_shadow(B,U,R)
    mutated,counts=CN.verify_edit_tape(U,R,edits)
    eps=lambda n:sum((v/F(b**(k-n)) for k,v in edits.items() if k>=n),F(0))
    worst=None
    for n,delta in edits.items():
        assert delta and eps(n)-eps(n+1)/b==delta
        assert (DC.r(n)+delta).denominator==DC.r(n).denominator
        # Exact analytic cofactor difference and future tail difference.
        delta_g=sum((v*b**(n-k) if k<=n else v/F(b**(k-n)) for k,v in edits.items()),F(0))
        assert delta_g==mutated[n]-U[n]+eps(n+1)/b
        hits=[]
        for t in (n,n+1):
            lo,hi=source_bounds(t)
            e=eps(t)
            assert lo+e>0
            hits.append(abs(e)/(4*hi*(hi+e)))
        pair=max(hits)
        assert pair>0
        worst=pair if worst is None else min(worst,pair)
    return {"B":B,"edits":len(edits),"all_adjacent_witnesses":True,
            "minimum_pair_squared_clock_defect_lower":interval_decimal(worst,worst)[0],
            "birth_marks_checked":counts["births"],
            "changed_cofactor_rows":counts["changed_cofactors"],
            "analytic_endpoint_and_inherited_carry_replayed":True}


def global_project(v,Dvec,K):
    bins={k%len(v) for k in range(-2*K,2*K+1)}
    demod=[x*d for x,d in zip(v,Dvec)]
    return [u*d.conjugate() for u,d in zip(AP.project(demod,bins),Dvec)]


def global_ridge_probe(B=256,bank=(3,5)):
    J=1;h=1;d,q=RN.full_lift(B,h);N=2*B+20
    U=CP.rational_history(N);R=RP.raw_cofactor(U)
    rows=[AP.chart(U,R,t,J,h,d,N) for t in range(B,2*B)]
    A=[CP.char(row[2]) for row in rows]
    Dvec=[CP.char(q*conic(row[0])) for row in rows]
    c=AP.actual_coefficient(B,J,3)[0]
    P=[F(0)]*(N+1)
    for p in bank:
        hist,_,_,_=RP.literal_lane_ports(N,p,RP.threshold(B,p))
        P=[x+y for x,y in zip(P,hist)]
    Pph=[];Cph=[]
    for row in rows:
        n=row[0];Pph.append(CP.char(q*b*P[n-1]));Cph.append(CP.char(q*b*(U[n-1]-P[n-1])))
        H,theta,k,_,_,_=R[n-1]
        assert (q*b*(U[n-1]-theta/H)-row[3]).denominator==1
    lo=CP.vlow(Cph,max(1,B//32))
    joined=[p*(x-y) for p,x,y in zip(Pph,Cph,lo)]
    K=max(1,B//32) # finite calibration only
    hit=global_project(joined,Dvec,K)
    hit2=global_project(hit,Dvec,K)
    assert AP.rms([x-y for x,y in zip(hit,hit2)])<1e-10
    c_low=CP.vlow(c,K)
    outside=[x-y for x,y in zip(joined,hit)]
    assert abs(AP.mean([x*d*z for x,d,z in zip(c_low,Dvec,outside)]))<1e-10
    bound=AP.rms([x*a-y*d for x,a,y,d in zip(c,A,c_low,Dvec)])*AP.rms(outside)
    full=AP.mean([x*a*z for x,a,z in zip(c,A,joined)])
    matched=AP.mean([x*a*z for x,a,z in zip(c,A,hit)])
    assert abs(full-matched)<=bound+1e-10
    Z=[a*p for a,p in zip(A,Pph)];Y=[x*p.conjugate()*z for x,p,z in zip(c,Pph,hit)]
    assert abs(AP.mean([z*y for z,y in zip(Z,Y)])-matched)<1e-10
    w,_,_=RP.fleet(4);Uc,Vc,cov,fact,shared,_=RP.columns(Z,Y,w,[True]*B)
    assert abs(shared-matched)<1e-10
    basis=RP.adaptive_basis(Vc,2);proj=RP.projected_pair(Uc,Vc,basis)
    gram=RP.max_offdiag(Z,4);cap=float(max(w))*(1+3*gram)
    bound_rank=sqrt(len(basis)*cap)*sqrt(sum(RP.norm(v)**2 for v in Vc))
    assert abs(proj)<=bound_rank+1e-10
    lock=[x.conjugate() for x in Dvec]
    assert AP.rms([x-y for x,y in zip(lock,global_project(lock,Dvec,K))])<1e-10
    # Finite direct dictionary calibration with exact rational twists.
    twisted=[]
    for a,l in ((0,0),(F(1,7),F(2,9)),(F(-3,17),F(5,13))):
        v=[z*CP.char(a*t*t+l*t) for t,z in enumerate(Z)]
        twisted.append(abs(AP.mean(v)))
    return {"B":B,"bank":list(bank),"q":q,"finite_K":K,"rank":4*K+1,
            "conic_source_l2_error":AP.rms([x-y for x,y in zip(A,Dvec)]),
            "outside_abs":abs(full-matched),"outside_bound":bound,
            "matched_real":matched.real,"centered_real":cov.real,"factored_real":fact.real,
            "rank_deleted_abs":abs(proj),"rank_bound":bound_rank,
            "quadratic_twist_finite_means":twisted,"coherent_conic_lock_norm":AP.rms(lock),
            "calibration_only":True}


def main():
    for m in range(2,9):
        assert signed_coefficient(m)==F(m-1,4)*y_moment(m-2)
    assert y_moment(1)==MU and 3*centered_moment(2)==D
    assert centered_moment(3)==F(-21,256) and centered_moment(4)==F(42001,327680)
    curvatures=[]
    for n in (1,2,8,32,128,512):
        m2,m3,m4=(m_bounds(n,k) for k in (2,3,4))
        assert m2[0]*m4[0]>m3[1]**2
        delta=delta_bounds(n);assert delta[0]>0
        gap=signed_squared_defect(n)
        curvatures.append({"n":n,"positive_curvature_gap":True,"n_delta_interval":interval_decimal(n*delta[0],n*delta[1]),"n_squared_conic_defect_interval":interval_decimal(n*gap[0],n*gap[1])})
    print(json.dumps({"status":"exact rational brackets and finite complex diagnostics; selected sign OPEN",
                      "moments":[str(y_moment(k)) for k in range(5)],"variance":str(centered_moment(2)),
                      "mu":str(MU),"D":str(D),"kappa":str(KAPPA),
                      "curvature":curvatures,
                      "gamma":[gamma_probe(A,128) for A in (16,256,65536)],
                      "phase":[phase_rigidity_probe(B) for B in (128,256,512)],
                      "shadow":shadow_probe(),
                      "global_ridge":[global_ridge_probe(128,(3,)),global_ridge_probe(256,(3,5))]},
                      indent=2,sort_keys=True))

if __name__=="__main__": main()
