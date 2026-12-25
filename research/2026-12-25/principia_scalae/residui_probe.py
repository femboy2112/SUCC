"""Forward-born primary jets, exact birth/CRT/Gamma replay, age diagnostics.

Integers/Fractions give exact transport and weights. Complex Fourier, Gram and
rank outputs are explicitly approximate finite diagnostics, not certificates.
No external digits or random seeds.
"""
from fractions import Fraction as F
from math import comb, lcm, log, sqrt
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("capitalis_probe",HERE/"capitalis_probe.py")
CP=importlib.util.module_from_spec(spec);spec.loader.exec_module(CP)
PV=CP.PV
DC=CP.DC
b=16


def frac(x):
    return x-x.__floor__()


def ppart(x,p):
    """Canonical primary of exact rational, modulo integer winding."""
    q=x.denominator;Q=p**CP.vp(q,p)
    return F(x.numerator*pow(q//Q,-1,Q)%Q,Q) if Q>1 else F(0)


def lane_primary(d,w,p):
    """Signed lift with unit factor inverted; no absolute phase samples."""
    Q=p**CP.vp(d,p)
    return F(w*pow(d//Q,-1,Q),Q) if Q>1 else F(0)


def group_transport(a,j,p):
    a=frac(a);q=a.denominator
    if q==1:
        return F(0)
    if q!=p**CP.vp(q,p):
        raise ValueError("not a p-primary group element")
    return F(a.numerator*pow(b,j,q)%q,q)


def literal_lane_ports(N,p,D):
    if D<1 or D!=p**CP.vp(D,p):
        raise ValueError("deep cutoff must be p-power")
    P=[F(0)]; deep=[F(0)]; all_lanes=[F(0)];events=[False]
    for v in range(1,N+1):
        terms=[(8*v-i,w) for i,w in DC.POLES]
        delivery=sum((lane_primary(d,w,p) for d,w in terms if d%D==0),F(0))
        total=sum((lane_primary(d,w,p) for d,w in terms),F(0))
        deep.append(delivery);all_lanes.append(total)
        events.append(any(d%D==0 for d,w in terms))
        P.append(b*P[-1]+delivery)
    return P,deep,all_lanes,events


def gauge_identity(U,N,p,D):
    P,delta,all_lanes,events=literal_lane_ports(N,p,D)
    # Recursively transport all terminal primary backward by modular inverse.
    tail=[F(0)]*(N+1); past=[F(0)]*(N+1)
    for n in range(N-1,-1,-1):
        tail[n]=group_transport(all_lanes[n+1]+tail[n+1],-1,p)
    for n in range(1,N+1):
        past[n]=frac(b*past[n-1]+all_lanes[n]-delta[n])
    Q=ppart(U[N],p)
    for n in range(N+1):
        terminal=group_transport(Q,n-N,p)
        assert frac(terminal-P[n]-past[n]-tail[n])==0
        assert frac(ppart(U[n],p)-P[n]-past[n])==0
        if n:
            assert U[n]-P[n]==b*(U[n-1]-P[n-1])+DC.r(n)-delta[n]
    return P,delta,all_lanes,events,past,tail


def raw_cofactor(U):
    """Exact independent NC-01 recurrence vs full rational history."""
    H=1;theta=F(0);k=0;m=0
    records=[(H,theta,k,m,False,0)]
    for n in range(1,len(U)):
        old=H;H=lcm(H,2*n-1);lam=H//old; L=b*lam
        v=L*theta+H*DC.r(n);c=v.__floor__();theta=v-c
        m=L*m+c;k=(L*k+c)%H
        event=(lam!=1 or any(H%d for d in (2*n-1,4*n-1,8*n-7,8*n-3)))
        assert H*U[n]==m+theta
        assert frac(U[n])==F(k,H)+theta/H
        if not event:
            assert c==H*DC.r(n)+(b*records[-1][1]).__floor__()
            assert theta==frac(b*records[-1][1])
        if lam!=1:
            assert k%lam==c%lam
        records.append((H,theta,k,m,event,c))
    return records


def fleet(M):
    """Authentic VI-06 rational shape mixture and paid retained mass."""
    if M<2:
        raise ValueError("M>=2")
    orders=(15*M)//2
    vals=[sum((F(comb(s+j-1,j)*15**s,16**(s+j))
               for s in range(1,orders+1)),F(0))/orders for j in range(M)]
    retained=sum(vals,F(0)); tau=1-retained
    assert 0<=tau<=F(32,15*M)
    assert max(vals)<=F(15,orders)
    w=[x/retained for x in vals]
    assert sum(w)==1
    return w,tau,orders


def good_mask(B,J,M,events,struct,eps):
    out=[]
    for t in range(B,2*B):
        n=t-J
        ok=t+M<=2*B and not any(events[v] or struct[v]
                     for v in range(n+1,n+M))
        ok=ok and all(eps[v]==eps[t-J] for v in range(t-J,min(t+M+1,len(eps))))
        out.append(bool(ok))
    return out


def threshold(B,p):
    bound=max(1,B//max(1,int(log(2+B))));D=1
    while D*p<=bound:
        D*=p
    return D


def shift(a,j):
    return a[j:]+a[:j]


def mean(a):
    return sum(a)/len(a)


def inner(a,b):
    return mean([x.conjugate()*y for x,y in zip(a,b)])


def norm(a):
    return sqrt(max(0,inner(a,a).real))


def columns(A,Y,w,g):
    """Weighted centered columns, row mask retained without renormalizing."""
    As=[shift(A,j) for j in range(len(w))]
    Ys=[shift(Y,j) for j in range(len(w))]
    abar=[sum(float(x)*a[t] for x,a in zip(w,As)) for t in range(len(A))]
    ybar=[sum(float(x)*y[t] for x,y in zip(w,Ys)) for t in range(len(A))]
    U=[[sqrt(float(x))*on*(a[t]-abar[t]).conjugate() for t,on in enumerate(g)]
          for x,a in zip(w,As)]
    V=[[sqrt(float(x))*on*(y[t]-ybar[t]) for t,on in enumerate(g)]
          for x,y in zip(w,Ys)]
    direct=mean([on*sum(float(x)*(a[t]-abar[t])*(y[t]-ybar[t])
                for x,a,y in zip(w,As,Ys)) for t,on in enumerate(g)])
    fact=mean([on*a*y for on,a,y in zip(g,abar,ybar)])
    shared=mean([on*sum(float(x)*a[t]*y[t] for x,a,y in zip(w,As,Ys))
                 for t,on in enumerate(g)])
    assert abs(direct-(shared-fact))<1e-10
    assert abs(direct-sum(inner(u,v) for u,v in zip(U,V)))<1e-10
    return U,V,direct,fact,shared,norm(abar)


def adaptive_basis(V,r):
    """Simple data-selected row directions, not a claimed optimal SVD."""
    basis=[]
    pending=sorted(V,key=norm,reverse=True)
    for col in pending:
        q=col.copy()
        for u in basis:
            c=inner(u,q);q=[a-c*x for a,x in zip(q,u)]
        n=norm(q)
        if n>1e-10:
            basis.append([x/n for x in q])
        if len(basis)>=r:
            break
    return basis


def projected_pair(U,V,basis):
    return sum(inner(u,a)*inner(a,v) for u,v in zip(U,V) for a in basis)


def max_offdiag(A,M):
    return max(abs(inner(A,shift(A,d))) for d in range(1,M))


def diag(B,J,H,M,K):
    N=2*B+1
    U=CP.rational_history(N)
    u,raw=PV.native_fractional(N)
    eps=PV.completed_carries(u,raw,N)
    z=[a%b for a in raw]
    assert raw==DC.raw_digits(N)
    records=raw_cofactor(U);struct=[r[4] for r in records]
    P3,_,_,e3,_,_=gauge_identity(U,N,3,threshold(B,3))
    P5,_,_,e5,_,_=gauge_identity(U,N,5,threshold(B,5))
    coeff,score,bad=CP.coefficients(z,eps,B,J,H,1/(8*b**(J+1)))
    w,tau,orders=fleet(M)
    results={}
    for name,P,events in (("3",P3,e3),("5",P5,e5),
                           ("35",[a+c for a,c in zip(P3,P5)],
                            [a or c for a,c in zip(e3,e5)])):
        g=good_mask(B,J,M,events,struct,eps)
        pa=[P[t-J] for t in range(B,2*B)]
        co=[U[t-J]-P[t-J] for t in range(B,2*B)]
        full=low=high=0j;fullcov=factor=good_cov=good_fact=0j
        rankpart=0j;maxgram=0;maxmean=0;relative=[0j]*(2*M-1)
        for h,c in enumerate(coeff,1):
            A=[CP.char(h*x) for x in pa];Fv=[CP.char(h*x) for x in co]
            lo=CP.vlow(Fv,K)
            Y=[a*(x-y) for a,x,y in zip(c,Fv,lo)]
            full+=mean([a*x*y for a,x,y in zip(c,A,Fv)])
            low+=mean([a*x*y for a,x,y in zip(c,A,lo)])
            high+=mean([a*y for a,y in zip(A,Y)])
            us,vs,cov,fact,shared,abar=columns(A,Y,w,[True]*B)
            assert abs(shared-mean([a*y for a,y in zip(A,Y)]))<1e-10
            fullcov+=cov;factor+=fact
            ug,vg,cg,fg,sg,_=columns(A,Y,w,g)
            good_cov+=cg;good_fact+=fg
            basis=adaptive_basis(vs,1)
            rankpart+=projected_pair(us,vs,basis)
            maxgram=max(maxgram,max_offdiag(A,M))
            maxmean=max(maxmean,abar)
            # Full-bank reference: frozen complement, no new predictor.
            for i,d in enumerate(range(-M+1,M)):
                shifted=shift(A,d%B)
                relative[i]+=mean([a*y for a,y in zip(shifted,Y)])
        assert abs(full-low-high)<1e-9
        assert abs(high-fullcov-factor)<1e-9
        # Coherent phase-port control using the exact born primary.
        A=[CP.char(x) for x in pa]
        Y=[a.conjugate() for a in A]
        ue,ve,cov,fact,shared,abar=columns(A,Y,w,[True]*B)
        basis=adaptive_basis(ve,1)
        mut_rank=projected_pair(ue,ve,basis)
        assert abs(shared-1)<1e-10 and abs(cov+fact-1)<1e-10
        results[name]={"deep_switches":sum(events[B-J:2*B-J]),
                      "good_rows":sum(g),"full_current_approx":round(2*full.real,10),
                      "low_current_approx":round(2*low.real,10),
                      "high_current_approx":round(2*high.real,10),
                      "full_bank_centered_approx":round(2*fullcov.real,10),
                      "full_bank_factorized_approx":round(2*factor.real,10),
                      "good_bank_centered_approx":round(2*good_cov.real,10),
                      "good_bank_factorized_approx":round(2*good_fact.real,10),
                      "full_bank_rank1_selected_approx":round(2*rankpart.real,10),
                      "max_age_gram_offdiag_approx":round(maxgram,10),
                      "max_primary_fleet_l2_approx":round(maxmean,10),
                      "full_bank_relative_age_rms_positive_h_approx":round(
                          sqrt(sum(abs(x)**2 for x in relative)/len(relative)),10),
                      "coherent_control_centered_approx":round(cov.real,10),
                      "coherent_control_factorized_approx":round(fact.real,10),
                      "coherent_control_rank1_approx":round(mut_rank.real,10)}
    assert abs(results["3"]["full_current_approx"]-results["35"]["full_current_approx"])<1e-8
    assert abs(results["5"]["full_current_approx"]-results["35"]["full_current_approx"])<1e-8
    return {"B":B,"J":J,"H":H,"M":M,"K":K,
            "threshold3":threshold(B,3),"threshold5":threshold(B,5),
            "structural_events":sum(struct[B-J:2*B-J]),"dirty_rows":bad,
            "fleet_orders":orders,"omitted_age_exact":str(tau),
            "max_age_weight_exact":str(max(w)),"charts":results}


def receipt():
    return {"source":"exact signed BBP lane bank, zero origin, actual raw cofactor and forward-born CRT; no random digits",
            "scope":"finite parameters explicitly distinct from asymptotic schedule; approximate complex age Gram/DFT/covariance/rank outputs, rational source/age weights exact; good-bank retains original B denominator",
            "shells":[diag(128,0,12,4,4),diag(256,1,16,2,8),
                      diag(512,1,16,6,16)]}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
