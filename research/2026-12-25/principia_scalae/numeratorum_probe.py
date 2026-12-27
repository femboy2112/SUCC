"""Finite exact comparator/lift and mixed Gram/quadratic ridge diagnostics.

No finite FFT is a certificate of the asymptotic exponential-sum theorem.
All rational numerator/denominator, cofactor, difference and tail tests
are exact, with distinct finite calibration settings.
"""
from fractions import Fraction as F
from math import factorial,gcd,sqrt
from pathlib import Path
from itertools import product
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("permutativae_probe",HERE/"permutativae_probe.py")
AP=importlib.util.module_from_spec(spec);spec.loader.exec_module(AP)
CN=AP.CN;RP=AP.RP;CP=AP.CP;DC=AP.DC;PV=AP.PV
b=16


def dist(x):
    y=RP.frac(x)
    return min(y,1-y)


def prime_powers(Q):
    """Exact finite trial division for the declared denominator (not fast factoring)."""
    if Q<1:
        raise ValueError("positive denominator required")
    out=[];p=2
    while p*p<=Q:
        if Q%p==0:
            pk=1
            while Q%p==0:
                Q//=p;pk*=p
            out.append((p,pk))
        p+=1 if p==2 else 2
    if Q>1:
        out.append((Q,Q))
    return out


def crt_numerator(r):
    Q=r.denominator
    parts=[(p,d,F((r.numerator*pow(Q//d,-1,d))%d,d))
           for p,d in prime_powers(Q)]
    winding=r-sum((v for p,d,v in parts),F(0))
    assert winding.denominator==1
    return winding,parts


def code_offsets(Q):
    J=CN.ceil_log_b(Q)+1
    return [b**j for j in range(J+1)]


def code_witness(delta,A):
    """Exact modular witness for two DIFFERENT fractional labels."""
    if A<1:
        raise ValueError("positive reference frequency")
    delta=F(delta);Q=delta.denominator
    if Q==1:
        raise ValueError("integer edit needs winding ledger")
    assert Q>=2
    for j,f in enumerate(code_offsets(Q)):
        ratio=RP.frac((A+f)*delta-A*delta)
        assert ratio==RP.frac(f*delta)
        if dist(ratio)>=F(1,2*b):
            return j,A,A+f,ratio
    raise AssertionError("phase code failed")


def comparator(U,R,mut,n,frequencies):
    """Compare adjacent cofactor transports of two full marked histories."""
    assert n>0
    H,theta,k,m,_,c=R[n];Hp,tp,kp,mp,_,_=R[n-1]
    v=H*mut[n];vv=Hp*mut[n-1]
    assert RP.frac(v)==theta and RP.frac(vv)==tp
    mm=v.__floor__();mmp=vv.__floor__()
    lam=H//Hp
    delta=(mut[n]-b*mut[n-1])-DC.r(n)
    assert F(mm-m-b*lam*(mmp-mp),H)==delta
    out=[]
    for a in frequencies:
        diff=F(a*((mm%H)-k),H)-F(a*b*((mmp%Hp)-kp),Hp)
        assert (diff-a*delta).denominator==1
        out.append(RP.frac(diff))
    return delta,out


def full_lift(B,h):
    d=0
    while abs(h)*b**d<B**4:
        d+=1
    q=h*b**d
    assert B**4<=abs(q)<b*B**4
    return d,q


def S_derivative(x,k,terms=16):
    """Exact partial analytic force/derivative and uniform omitted tail bound."""
    val=sum((F((-1)**k*factorial(k)*8**k*w,b**j*(8*(x+j)-off)**(k+1))
             for j in range(terms) for off,w in DC.POLES),F(0))
    # Every denominator at all later ages is >= 8x-7, geometric tail.
    debt=F(sum(abs(w) for _,w in DC.POLES)*factorial(k)*8**k*b,
           (b-1)*b**terms*(8*x-7)**(k+1))
    return val,debt


def finite_diff(func,t,shifts):
    vals=F(0);s=len(shifts)
    for bits in product((0,1),repeat=s):
        vals+=(-1)**(s-sum(bits))*func(t+sum(a*j for a,j in zip(shifts,bits)))
    return vals


def prime_difference_probe(B=256):
    # Finite strides, not the asymptotic B^(1-epsilon) schedule.
    primes=(3,5);strides=(3,5);lag=2;N=2*B+40
    P={p:RP.literal_lane_ports(N,p,p**(4 if p==3 else 3)) for p in primes}
    shifts=(lag,)+strides;span=sum(shifts)
    s=next(n for n in range(B,2*B-span)
           if all(not any(P[p][3][v] for v in range(n+1,n+span+1)) for p in primes)
           and all(P[p][0][n].denominator>1 for p in primes))
    d,q=full_lift(B,1);parts={}
    for p,L in zip(primes,strides):
        hist=P[p][0]
        direct=finite_diff(lambda n:q*b*hist[n],s,shifts)
        multiplier=q*b
        for r in shifts:
            multiplier*=b**r-1
        predicted=multiplier*hist[s]
        assert direct==predicted
        original=RP.frac(q*b*hist[s]).denominator
        reduced=RP.frac(direct).denominator
        assert original%reduced==0
        assert reduced<=max(1,original//p)
        parts[str(p)]={"before":original,"after_all_differences":reduced}
    # Compare real and prime phases on EXACT rational finite force.
    f=lambda n:S_derivative(n,0)[0]
    direct=finite_diff(lambda n:q*b*sum((P[p][0][n] for p in primes),F(0))+q*f(n),s,shifts)
    predicted=q*finite_diff(f,s,shifts)+sum((finite_diff(lambda n:q*b*P[p][0][n],s,shifts) for p in primes),F(0))
    assert direct==predicted
    # Real leaf second derivative integral has the negative sign for
    # lag + two differences. Use explicit tail debt for sign fixture.
    dd=q*finite_diff(lambda n:S_derivative(n,2)[0],s,shifts)
    debt=abs(q)*sum((S_derivative(s+sum(a*j for a,j in zip(shifts,bits)),2)[1]
                    for bits in product((0,1),repeat=len(shifts))),F(0))
    assert dd+debt<0
    return {"B":B,"finite_epoch_anchor":s,"finite_strides":list(strides),"lift":d,"q":q,
            "primary_conductors":parts,"real_leaf_curvature_sign":-1,
            "real_leaf_curvature":float(dd),"real_leaf_curvature_tail_bound":str(debt)}


def code_shadow_probe(B=256):
    N=2*B+40;U=CP.rational_history(N);R=RP.raw_cofactor(U)
    edits,locks,_=CN.build_shadow(B,U,R);mut,counts=CN.verify_edit_tape(U,R,edits)
    assert edits
    detected=0;max_j=0;min_distance=F(1)
    for n in range(1,N+1):
        actual=(mut[n]-b*mut[n-1])-DC.r(n)
        if actual:
            j,A,Aplus,val=code_witness(actual,B**4)
            delta,turns=comparator(U,R,mut,n,[A,Aplus])
            assert delta==actual and RP.frac(turns[1]-turns[0])==val
            detected+=1;max_j=max(max_j,j);min_distance=min(min_distance,dist(val))
        else:
            delta,turns=comparator(U,R,mut,n,[B**4,B**4+1])
            assert delta==0 and turns==[0,0]
    assert detected==len(edits)
    return {"B":B,"edition_not_literal_BBP":True,"actual_edits":len(edits),
            "detected_nonintegral_edits":detected,"max_radix_index":max_j,
            "min_witness_distance":str(min_distance),"birth_marks_checked":counts["births"],
            "changed_cofactor_rows":counts["changed_cofactors"]}


def ridge_projector(v,Dvec,block,K):
    # Symmetric local Fourier mask; K=0 is a valid finite calibration.
    assert len(v)==len(Dvec) and len(v)%block==0
    bins={k%block for k in range(-2*K,2*K+1)}
    out=[]
    for i in range(0,len(v),block):
        z=[a*d for a,d in zip(v[i:i+block],Dvec[i:i+block])]
        hit=AP.project(z,bins)
        out.extend(a*d.conjugate() for a,d in zip(hit,Dvec[i:i+block]))
    return out


def finite_ridge_probe(B=256,block=4,Klocal=0,M=4,bank=(3,5)):
    J=1;h=1;d,q=full_lift(B,h);N=2*B+18
    U=CP.rational_history(N);R=RP.raw_cofactor(U)
    rows=[AP.chart(U,R,t,J,h,d,N) for t in range(B,2*B)]
    A=[CP.char(row[2]) for row in rows];Fc=[CP.char(row[3]) for row in rows]
    c=AP.actual_coefficient(B,J,3)[0]
    Dvec=[];max_turn_debt=F(0)
    for i in range(0,B,block):
        n=rows[i][0]
        deriv=[S_derivative(n,k) for k in (0,1,2)]
        for j in range(block):
            val=q*(deriv[0][0]+j*deriv[1][0]+F(j*j,2)*deriv[2][0])
            Dvec.append(CP.char(val))
            max_turn_debt=max(max_turn_debt,abs(q)*(deriv[0][1]+j*deriv[1][1]+F(j*j,2)*deriv[2][1]))
    P=[F(0)]*(N+1)
    for p in bank:
        hist,_,_,_=RP.literal_lane_ports(N,p,RP.threshold(B,p))
        P=[x+y for x,y in zip(P,hist)]
    Pph=[];Cph=[]
    for row in rows:
        n=row[0];Pph.append(CP.char(q*b*P[n-1]));Cph.append(CP.char(q*b*(U[n-1]-P[n-1])))
        H,theta,k,_,_,_=R[n-1]
        assert (q*b*(U[n-1]-theta/H)-row[3]).denominator==1
    Kprimary=max(1,B//32)
    lo=CP.vlow(Cph,Kprimary);hi=[x-y for x,y in zip(Cph,lo)]
    joined=[x*y for x,y in zip(Pph,hi)]
    hit=ridge_projector(joined,Dvec,block,Klocal)
    hit2=ridge_projector(hit,Dvec,block,Klocal)
    assert AP.rms([a-b for a,b in zip(hit,hit2)])<1e-10
    assert AP.rms(hit)<=AP.rms(joined)+1e-10
    # Direct local symmetric-band bilinear identity with frozen low receiver.
    cl=[]
    for i in range(0,B,block):
        v=c[i:i+block]
        cl.extend([AP.mean(v)]*block if Klocal==0 else CP.vlow(v,Klocal))
    zero=AP.mean([x*d*(y-z) for x,d,y,z in zip(cl,Dvec,joined,hit)])
    assert abs(zero)<1e-10
    full=AP.mean([a*x*y for a,x,y in zip(c,A,joined)])
    inside=AP.mean([a*x*y for a,x,y in zip(c,A,hit)])
    outside_bound=AP.rms([x*a-y*d for x,a,y,d in zip(c,A,cl,Dvec)])*AP.rms([y-z for y,z in zip(joined,hit)])
    assert abs(full-inside)<=outside_bound+1e-10
    # Combined same ridge and mixed Gamma rank response.
    Z=[a*p for a,p in zip(A,Pph)];Xi=[p.conjugate()*u for p,u in zip(Pph,hit)]
    Y=[x*y for x,y in zip(c,Xi)]
    assert abs(AP.mean([z*y for z,y in zip(Z,Y)])-inside)<1e-10
    assert AP.rms(Xi)<=1+1e-10
    w,_,_=RP.fleet(M);mask=[True]*B
    Uc,Vc,cov,fact,shared,abar=RP.columns(Z,Y,w,mask)
    assert abs(shared-inside)<1e-10
    assert abs(cov+fact-inside)<1e-10
    basis=RP.adaptive_basis(Vc,2)
    proj=RP.projected_pair(Uc,Vc,basis)
    gram=RP.max_offdiag(Z,M)
    cap=float(max(w))*(1+(M-1)*gram)
    hs=sqrt(sum(RP.norm(v)**2 for v in Vc))
    assert abs(proj)<=sqrt(len(basis)*cap)*hs+1e-10
    lock=[v.conjugate() for v in Dvec]
    lockhit=ridge_projector(lock,Dvec,block,Klocal)
    assert AP.rms([a-b for a,b in zip(lock,lockhit)])<1e-10
    return {"B":B,"fixed_bank":list(bank),"q":q,"lift":d,"local_grid":block,
            "local_K":Klocal,"ridge_rank":B//block*min(block,4*Klocal+1),
            "calibration":"finite full lift; local K=0 can occur ONLY at finite fixture",
            "max_derivative_turn_debt":str(max_turn_debt),
            "force_quadratic_fit_l2":AP.rms([a-d for a,d in zip(A,Dvec)]),
            "outside_abs":abs(full-inside),"outside_bound":outside_bound,
            "matched_real":inside.real,"mixed_max_offdiag":gram,
            "factored_real":fact.real,"centered_real":cov.real,
            "rank_deleted_abs":abs(proj),"rank_bound":sqrt(len(basis)*cap)*hs,
            "quadratic_lock_norm":AP.rms(lockhit)}


def main():
    U=CP.rational_history(540);R=RP.raw_cofactor(U)
    lifts=[]
    for B,h in ((128,1),(256,-3),(256,5)):
        d,q=full_lift(B,h);rows=[AP.chart(U,R,t,1,h,d,540) for t in range(B,2*B)]
        lifts.append({"B":B,"h":h,"d":d,"q":q,"rows":B,
                      "structural_event_rows":sum(R[v[0]][4] for v in rows),
                      "max_exact_tail_debt":str(max(v[6] for v in rows))})
    primary_tests=0
    for n in range(1,257):
        r=DC.r(n);integer,parts=crt_numerator(r)
        for p,d,v in parts:
            assert RP.frac(v)==RP.frac(sum((RP.lane_primary(8*n-off,w,p) for off,w in DC.POLES),F(0)))
        primary_tests+=len(parts)
    out={"status":"exact finite identities plus approximate phasor diagnostics; normality OPEN",
         "literal_primary_checks":primary_tests,"adversary":code_shadow_probe(),
         "exact_full_lifts":lifts,"mixed_difference":prime_difference_probe(),
         "quadratic_ridge":[finite_ridge_probe(B,4,0,4,bank) for B,bank in ((128,(3,)),(256,(3,5)))]}
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
