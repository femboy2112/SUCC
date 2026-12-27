"""Exact marked cofactor restarts, literal denominator shadows, local crew probes.

The shadow is EXPLICITLY not BBP: only exact denominators and selected
birth reports agree. Fractions/integers for all source and floor tests.
Complex conditional/Gram outputs are finite diagnostics, not certificates.
"""
from fractions import Fraction as F
from math import gcd,lcm,log,sqrt
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("residui_probe",HERE/"residui_probe.py")
RP=importlib.util.module_from_spec(spec);spec.loader.exec_module(RP)
CP=RP.CP
DC=RP.DC
PV=RP.PV
b=16


def envelope(n):
    return lcm(2*n-1,4*n-1,8*n-7,8*n-3)


def odd_factors(n):
    return (2*n-1,4*n-1,8*n-7,8*n-3)


def denominator_class(n):
    e=envelope(n);q=DC.r(n).denominator
    assert e%q==0 and 15%(e//q)==0
    return q,e


def marked_restart(records,s,t):
    """Independent affine composition; exact inverse on marked image."""
    if not 0<=s<=t<len(records):
        raise ValueError("bad cut")
    H,theta,k,m,_,_=records[s]
    HT,thetaT,kT,mT,_,_=records[t]
    a=b**(t-s)*(HT//H)
    d=sum(b**(t-v)*(HT//records[v][0])*records[v][5]
          for v in range(s+1,t+1))
    force=sum((b**(t-v)*DC.r(v) for v in range(s+1,t+1)),F(0))
    assert mT==a*m+d and kT==(a*k+d)%HT
    assert thetaT==a*theta+HT*force-d
    lam=HT//H
    assert (kT-d)%lam==0
    inv=(pow(b,t-s,H) if H>1 else 0)
    recovered_k=((kT-d)//lam*pow(inv,-1,H))%H if H>1 else 0
    recovered_m=(mT-d)//a
    recovered_theta=(thetaT+d-HT*force)/a
    assert (recovered_k,recovered_m,recovered_theta)==(k,m,theta)
    if not any(records[v][4] for v in range(s+1,t+1)):
        assert H==HT and d==H*force+(b**(t-s)*theta).__floor__()
        assert thetaT==RP.frac(b**(t-s)*theta)
    return a,d,force


def edit_spacing(n,records):
    return F(1,gcd(DC.r(n).denominator,records[n-1][0]))


def verify_edit_tape(U,records,edits,require_exact_denominator=True):
    """Replay altered origin, preserving only the declared marks."""
    diff=F(0);counts={"births":0,"edits":0,"changed_cofactors":0}
    mutated=[U[0]]
    for n in range(1,len(U)):
        delta=edits.get(n,F(0))
        diff=b*diff+delta
        force=DC.r(n)+delta
        H,theta,k,m,_,_=records[n]
        prev=records[n-1][0];lam=H//prev
        if delta:
            counts["edits"]+=1
            assert delta/edit_spacing(n,records)==(delta/edit_spacing(n,records)).__floor__()
        assert DC.r(n).denominator%force.denominator==0
        if require_exact_denominator:
            assert force.denominator==DC.r(n).denominator
        state=U[n]+diff
        assert state==b*mutated[-1]+force
        mutated.append(state)
        v=H*state;mi=v.__floor__()
        assert v-mi==theta
        if lam>1:
            counts["births"]+=1
            assert mi%lam==m%lam
        counts["changed_cofactors"]+=int(mi%H!=k)
    return mutated,counts


def nearest(x):
    return (x+F(1,2)).__floor__()


def unit_round(dstar,numerator,q):
    """Brute local search for a unit (certificate: gcd), no prime oracle."""
    center=nearest(dstar)
    radius=0
    while True:
        candidates=(center,) if radius==0 else (center-radius,center+radius)
        for d in candidates:
            if d and gcd(numerator+d,q)==1:
                return d,radius
        radius+=1


def ceil_log_b(B):
    ell=0;c=1
    while c<B:
        ell+=1;c*=b
    return ell


def build_shadow(B,U,records,prior=None):
    """One finite PREFIX of CFN-06 algorithm. Not a normality experiment."""
    ell=ceil_log_b(B);L=ell//2
    if not L:
        raise ValueError("need lock length")
    edits=dict(prior or {});locks=[];skipped=0
    if any(v>=B for v in edits):
        raise ValueError("prior edits must precede shell")
    for start in range(B,2*B-8*ell+1,8*ell):
        s=next((s for s in range(start,start+ell) if not records[s][4]),None)
        if s is None:
            skipped+=1;continue
        n=s+3*ell
        q=DC.r(s).denominator;N=DC.r(s).numerator
        assert records[s][0]==records[s-1][0] and records[s-1][0]%q==0
        g0=U[n+ell]/b**ell+sum((b**(n-v)*d for v,d in edits.items()),F(0))
        target=nearest(g0);dstar=F(q,b**(3*ell))*(target-g0)
        d,radius=unit_round(dstar,N,q)
        delta=F(d,q)
        assert (DC.r(s)+delta).denominator==q
        assert abs(delta)<=F(1,2*b**(3*ell))+(radius+1)*F(1,q)
        rounding=abs(F(d)-dstar)/q
        # T_(n+ell) <= 1/(8(n+ell)+1)^2 (CAP); positive future tail.
        eps=F(1,b**ell*(8*(n+ell)+1)**2)
        err=eps+b**(3*ell)*rounding
        # Exact offset from rounded target using the independently reconstructed rational g0.
        assert abs(g0+b**(3*ell)*delta-target)<=err
        locks.append((s,n,L,target,err,radius))
        edits[s]=delta
    mutated,counts=verify_edit_tape(U,records,edits)
    max_bound,max_observed=replay_locks(mutated,edits,locks)
    return edits,locks,{"B":B,"ell":ell,"lock_rows":sum(l[2] for l in locks),
                        "skipped_blocks":skipped,"total_blocks":B//(8*ell),
                        "max_bound":float(max_bound),"max_rational_error":float(max_observed),
                        "max_abs_relative_force_error":max((float(abs(d/DC.r(s))) for s,d in edits.items() if s>=B),default=0),
                        "max_unit_round_radius":max((l[5] for l in locks),default=0),
                        **counts}


def replay_locks(mutated,edits,locks):
    # At t, use known finite edits, original unknown analytic tail.
    max_bound=F(0);max_observed=F(0)
    for s,n,L,target,err,radius in locks:
        ell=(n-s)//3
        for j in range(L):
            t=n+j
            approx=mutated[t+ell]/b**ell
            extra=sum((b**(t-v)*abs(d) if v<=t else abs(d)/b**(v-t)
                       for v,d in edits.items() if v>s),F(0))
            bound=b**j*err+extra+F(1,b**ell*(8*(t+ell)+1)**2)
            actual=abs(approx-b**j*target)
            assert actual<=bound
            max_bound=max(max_bound,bound);max_observed=max(max_observed,actual)
    return max_bound,max_observed


def joined_shadow(shells,U,records):
    """One chronological finite prefix with later edits replayed on earlier locks."""
    edits={};all_locks=[];receipts=[]
    for B in shells:
        edits,locks,receipt=build_shadow(B,U,records,edits)
        all_locks.extend(locks);receipts.append(receipt)
    mutated,counts=verify_edit_tape(U,records,edits)
    rb,ra=replay_locks(mutated,edits,all_locks)
    shift=sum((d/b**s for s,d in edits.items()),F(0))
    assert shift!=0
    return {"shells":list(shells),"prefix_edits":len(edits),
            "locked_rows":sum(l[2] for l in all_locks),
            "past_lock_error_bound":float(rb),"past_lock_rational_error":float(ra),
            "analytic_endpoint_shift_nonzero":True,
            "shell_receipts":receipts,**counts}


def restart_word(P,records,n,M,m):
    x=RP.frac(P[n]);H,theta,k,_,_,_=records[n]
    z=F(k,H);W=b**(M+m)
    u=(W*x).__floor__();v=(W*z).__floor__()
    dx=x-F(u,W);dz=z-F(v,W)
    assert 0<=dx<F(1,W) and 0<=dz<F(1,W)
    return x,z,u,v,W,dx,dz


def mean_cell_projection(cols,groups):
    """Row projection, groups contain disjoint subsets; missing rows stay zero."""
    if not cols:
        return []
    out=[[0j]*len(cols[0]) for _ in cols]
    for ids in groups:
        assert ids
        for j,col in enumerate(cols):
            avg=sum(col[t] for t in ids)/len(ids)
            for t in ids:
                out[j][t]=avg
    return out


def pair(U,V):
    return sum(RP.inner(u,v) for u,v in zip(U,V))


def subtract(U,V):
    return [[u-v for u,v in zip(a,c)] for a,c in zip(U,V)]


def within_pairs(U,V,groups):
    """Independent pair-difference route, original normalizer."""
    n=len(U[0]);acc=0j
    for ids in groups:
        sub=0j
        for t in ids:
            for s in ids:
                sub+=sum((u[t]-u[s]).conjugate()*(v[t]-v[s]) for u,v in zip(U,V))
        acc+=sub/(2*n*len(ids))
    return acc


def state_columns(A,Fv,w,c,mask):
    """A,Fv each age-major; use the actual row-frozen receiver."""
    n=len(c)
    AA=[sum(float(wj)*A[j][t] for j,wj in enumerate(w)) for t in range(n)]
    FF=[sum(float(wj)*Fv[j][t] for j,wj in enumerate(w)) for t in range(n)]
    U=[[sqrt(float(wj))*mask[t]*(A[j][t]-AA[t]).conjugate()
        for t in range(n)] for j,wj in enumerate(w)]
    V=[[sqrt(float(wj))*mask[t]*c[t]*(Fv[j][t]-FF[t])
        for t in range(n)] for j,wj in enumerate(w)]
    rawU=[[sqrt(float(wj))*mask[t]*A[j][t].conjugate()
           for t in range(n)] for j,wj in enumerate(w)]
    return U,V,rawU


def partition_rows(code,mask,r):
    groups={}
    for t,(v,on) in enumerate(zip(code,mask)):
        if on:
            groups.setdefault(v%r,[]).append(t)
    return list(groups.values())


def cell_probe(B,M,m,r):
    N=2*B+1
    raw=CP.rational_history(N);records=RP.raw_cofactor(raw)
    u,digits=PV.native_fractional(N)
    e=PV.completed_carries(u,digits,N) # native fractional and clipped-digit correction
    J=1; Hh=3
    coeff,_,_=CP.coefficients([d%b for d in digits],e,B,J,Hh,1/(8*b**(J+1)))
    w,_,_=RP.fleet(M)
    out={}
    for name,p in (("3",3),("5",5),("35",None)):
        if p:
            P,_,_,ev=RP.literal_lane_ports(N,p,RP.threshold(B,p))
        else:
            X,_,_,ex=RP.literal_lane_ports(N,3,RP.threshold(B,3))
            Y,_,_,ey=RP.literal_lane_ports(N,5,RP.threshold(B,5))
            P=[x+y for x,y in zip(X,Y)];ev=[x or y for x,y in zip(ex,ey)]
        mask=RP.good_mask(B,J,M,ev,[v[4] for v in records],e)
        words=[restart_word(P,records,t-J,M,m) for t in range(B,2*B)]
        valid=sum(mask)
        max_word_error=0.;full=between=within=control=0j;energies=0.
        # two explicitly finite intervals; asymptotic min length NOT claimed.
        for start,end in ((0,B//2),(B//2,B)):
            ms=mask[start:end];ww=words[start:end];L=end-start
            c=coeff[0][start:end];h=1
            A=[[CP.char(h*b**j*x) for x,z,u,v,W,dx,dz in ww] for j in range(M)]
            Fv=[[CP.char(h*b**j*(z-x)) for x,z,u,v,W,dx,dz in ww] for j in range(M)]
            Aq=[[CP.char(F(h*b**j*u,W)) for x,z,u,v,W,dx,dz in ww] for j in range(M)]
            Fq=[[CP.char(F(h*b**j*(v-u),W)) for x,z,u,v,W,dx,dz in ww] for j in range(M)]
            for j in range(M):
                for t,on in enumerate(ms):
                    if on:
                        i=B+start+t-J+j
                        assert abs(A[j][t]-CP.char(h*P[i]))<1e-10
                        assert abs(Fv[j][t]-CP.char(h*(raw[i]-P[i]))) <= min(2.,7*h*b**M*(1/records[i-j][0]+1/(B-J)**2))+1e-10
                        max_word_error=max(max_word_error,abs(Aq[j][t]-A[j][t]),abs(Fq[j][t]-Fv[j][t]))
            U,V,Ur=state_columns(Aq,Fq,w,c,ms)
            groups=partition_rows([v//(W//b) for x,z,u,v,W,dx,dz in ww],ms,r)
            QV=mean_cell_projection(V,groups)
            QUr=mean_cell_projection(Ur,groups)
            obs=pair(U,V);bt=pair(U,QV);wt=pair(U,subtract(V,QV))
            assert abs(wt-within_pairs(U,V,groups))<1e-10
            assert abs(obs-bt-wt)<1e-10
            energy=pair(QUr,QUr).real
            # Locked complementary signal; same group, diagnostic only.
            U0,V0,_=state_columns(Aq,[[v.conjugate() for v in a] for a in Aq],w,[1]*L,ms)
            lock=pair(U0,subtract(V0,mean_cell_projection(V0,groups)))
            assert lock.real>=-1e-10 and abs(lock.imag)<1e-10
            full+=L/B*obs;between+=L/B*bt;within+=L/B*wt;control+=L/B*lock;energies+=L/B*energy
        assert abs(full-between-within)<1e-10
        out[name]={"good_rows":valid,"max_word_error":max_word_error,
              "full_real":full.real,"between_real":between.real,"within_real":within.real,
              "conditional_primary_energy":energies,"coherent_within_real":control.real}
    return out


def joint_bank_probe():
    """Finite alias/Gram bound on actual based primary frequencies."""
    B=128;M=4;H=18
    w,_,_=RP.fleet(M)
    P,_,_,_=RP.literal_lane_ports(2*B,5,25)
    idx=[(h,j) for h in range(-H+1,H) if h for j in range(M)]
    aliases={}
    for h,j in idx:
        aliases.setdefault(h*b**j,[]).append((h,j))
    raw={k:[CP.char(k*P[t]) for t in range(B,2*B)] for k in aliases}
    ks=list(raw)
    gram=max(abs(RP.inner(raw[a],raw[c])) for i,a in enumerate(ks) for c in ks[i+1:])
    dup=max(len(ages) for ages in aliases.values())
    max_mass=max(sum(w[j] for _,j in ages) for ages in aliases.values())
    mask=[int(t%13!=0) for t in range(B)]
    groups=partition_rows([t//3 for t in range(B)],mask,3)
    Uall=[]
    for h,j in idx:
        Uall.append([sqrt(float(w[j]))*mask[t]*raw[h*b**j][t].conjugate()
                      for t in range(B)])
    QU=mean_cell_projection(Uall,groups)
    energy=pair(QU,QU).real
    cap=float(max_mass)*(1+(len(ks)-1)*gram)
    assert energy<=len(groups)*cap+1e-9
    return {"harmonic_ceiling":H,"ages":M,"pair_columns":len(idx),
            "distinct_frequencies":len(ks),"max_alias":dup,
            "max_alias_weight":float(max_mass),"finite_max_gram":gram,
            "projected_primary_energy":energy,"observed_gram_bound":len(groups)*cap}


def main():
    U=CP.rational_history(1030);records=RP.raw_cofactor(U)
    den_ratios={}
    for n in range(1,len(U)):
        q,E=denominator_class(n);den_ratios[str(E//q)]=den_ratios.get(str(E//q),0)+1
    for s,t in ((0,31),(11,70),(73,130),(256,383),(511,650)):
        marked_restart(records,s,t)
    shadows=joined_shadow((128,256,512),U,records)
    cells=[{"B":B,"M":M,"m":m,"r":r,"charts":cell_probe(B,M,m,r)}
           for B,M,m,r in ((128,2,3,4),(256,2,3,4),(512,3,3,4))]
    result={"status":"finite diagnostics; no asymptotic proof by computation",
            "literal_denominator_ratios_1_to_1030":den_ratios,
            "native_restart_exact":True,"shadow_not_literal_BBP":True,
            "joined_finite_shadow_prefix":shadows,"conditional_cells":cells,"joint_bank":joint_bank_probe()}
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__=="__main__":
    main()
