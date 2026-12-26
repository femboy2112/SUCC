"""Augmented literal primary numerator and exact finite ancestral capacity.

The local carry law is not a normality theorem. All foreign suffix histories
are comparison witnesses with an explicitly illegal earlier ancestor.
"""
from fractions import Fraction as F
from pathlib import Path
from math import lcm, floor, prod, gcd, isqrt
from collections import Counter
from itertools import product
import importlib.util
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("aa_dc",HERE.parent/"principia_defectus_chronologici/defect.py")
DC=importlib.util.module_from_spec(spec);spec.loader.exec_module(DC)
HC=DC.HC; CT=DC.CT; NC=DC.NC; P=HC.P; LANES=CT.LANES

def local_mod(x,p,k):
    x=F(x);q=p**k
    if x.denominator%p==0:raise ValueError("nonintegral local correction")
    return x.numerator*pow(x.denominator,-1,q)%q

def augmented_delivery(n,p,k,cut):
    """Signed inverse to depth v+k, no rounding or integer-carry deletion."""
    out=[]
    for off,w in LANES:
        den=8*(n-1)+off;v=CT.val(den,p)
        if not v or p**v<cut:continue
        pv=p**v;u=den//pv
        old=F(w*pow(u,-1,pv),pv)
        new=F(w*pow(u,-1,p**(v+k)),pv)
        exact=F(w,den)
        assert (new-old).denominator==1
        assert local_mod(exact-new,p,k)==0
        out.append(dict(den=den,weight=w,depth=v,old=old,new=new,exact=exact,
                        integer_extra=int(new-old)))
    return out

def augmented_bank(start,end,depths,cutoffs):
    primes=tuple(depths); assert set(primes)==set(cutoffs)
    A={p:F() for p in primes};old=A.copy();direct=A.copy();raw=F();out=[]
    epoch=0
    parent=CT.bank(start,end,cutoffs,{})
    for n in range(1,end+1):
        force=sum((F(w,8*(n-1)+off) for off,w in LANES),F())
        raw=16*raw+force
        deliveries={p:augmented_delivery(n,p,depths[p],cutoffs[p]) for p in primes}
        if any(deliveries.values()):epoch+=1
        for p in primes:
            A[p]=16*A[p]+sum((d["new"] for d in deliveries[p]),F())
            old[p]=16*old[p]+sum((d["old"] for d in deliveries[p]),F())
            direct[p]=16*direct[p]+sum((d["exact"] for d in deliveries[p]),F())
            assert (A[p]-old[p]).denominator==1
            assert local_mod(direct[p]-A[p],p,depths[p])==0
        if n>=start:
            z=parent[n-start]
            assert z["raw"]==raw and z["deep"]==old
            C=raw-sum(A.values(),F())
            assert raw==C+sum(A.values(),F())
            out.append(dict(n=n,raw=raw,force=force,augmented=A.copy(),old=old.copy(),direct=direct.copy(),
                            deliveries=deliveries,epoch=epoch,complement=C,
                            old_complement=z["complement"]))
    return out

def clock_label(A,p,k,M=4,scale=1):
    """Grid factorization into retained integer residue and original phase bin."""
    if k<0 or M<1 or scale%p==0:raise ValueError("scope")
    Q=p**k;a=scale*A; y=(a/Q)%1
    c=floor(a)%Q;x=a%1
    assert y==F(c+x,Q)
    cell=floor(M*Q*y);phase=floor(M*x)
    assert cell==M*c+phase
    return dict(y=y,phase=x,integer_residue=c,phase_bin=phase,cell=cell,modulus=Q,grid=M*Q)

def audit_lattice(s,u,Q,P_report=1):
    if not 0<=u<=s or Q%2==0 or gcd(Q,P_report)!=1:raise ValueError("odd coprime audit lattice")
    A=s-u
    return dict(start=s,earliest=u,length=A,Q=Q,report_factor=P_report,step=F(16**A*P_report,Q))

def envelope(u):
    """Literal raw odd denominator envelope; includes all actual source addresses."""
    if u<0:raise ValueError("clock")
    return lcm(1,*(d for n in range(1,u+1) for d in NC.addresses(n)))

def prime_support(u):
    """Check exact prime support, independent of any asymptotic prime theorem."""
    M=envelope(u);pr=[]
    for p in range(2,8*u):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
        expected=p!=2 and (p<=4*u-1 or (p%4==1 and p<=8*u-3))
        assert (M%p==0)==expected
        if expected:pr.append(p)
    return dict(u=u,prime_count=len(pr),bits=M.bit_length(),max_prime=max(pr,default=0))

def restart(B,A,k=2,clock=12,mode="circle",beta=None):
    """Same-force restart legal through A predecessor steps and all declared abs digits.

    Circle mode uses a congruence, permits arbitrary signed absolute winding.
    Absolute mode approximates the unwrapped target itself.
    Both are illegal at clock u-1. No change to literal forcing.
    """
    if not 0<=A<B or k<1 or clock not in (12,24):raise ValueError("scope")
    s=B;u=s-A;N=2*B+20
    M=envelope(u);Q=M;report=19**k
    for p in set(P)|{2,3}:
        while Q%p==0:Q//=p
    assert Q>1 and Q%2 and M%Q==0
    rs=NC.journal(N);G=rs[N]["raw"]*F(16)**(s-N)
    target=F(1,16**clock-1) if beta is None else F(beta)
    step=16**A*report
    if mode=="absolute":
        z=floor(Q*(target-G)/step)
        if z%2==0:z-=1
        ds=F(step*z,Q);wrap=0
        err0=F(2*step,Q)
    elif mode=="circle":
        nearest=floor(Q*(target-G)+F(1,2))
        residue=nearest%Q
        z=residue*pow(step,-1,Q)%Q
        if z%2==0:z+=Q
        ds=F(step*z,Q)
        wrap=int((step*z-nearest)//Q)
        assert (step*z-nearest)%Q==0
        err0=F(1,2*Q)
    else:raise ValueError("mode")
    assert z%2 and abs(G+ds-target-wrap)<=err0
    initial=F(report*z,Q)
    assert ds==16**A*initial
    assert initial.numerator%2 and initial.denominator%2
    assert (initial/16).denominator%2==0
    checked=0;angular_matches=0;max_phase_error=F()
    prev=None
    for n in range(u,2*B):
        delta=16**(n-u)*initial;U=rs[n]["raw"];V=U+delta
        assert envelope(n)%V.denominator==0
        assert all(DC.T.depth(delta,p)==0 for p in P)
        assert local_mod(delta,19,k)==0
        if prev is not None:assert V-16*prev==rs[n]["force"]
        prev=V;checked+=1
        if n>=s:
            d=DC.same_force_compare(U,delta)
            assert d["absolute_difference"]==0
            angular_matches+=local_mod(delta-d["winding_difference"],19,k)==0
            x=F(16)**(n-N)*rs[N]["raw"]+delta-16**(n-s)*(target+wrap)
            max_phase_error=max(max_phase_error,abs(x))
    cap=NC.SRC.forcing(N+1)/15
    error=16**(B-1)*err0+F(16)**(2*B-1-N)*cap
    assert max_phase_error<=16**(B-1)*err0
    return dict(B=B,mode=mode,audit=A,earliest=u,depth=k,clock=clock,Q_bits=Q.bit_length(),
                shift_at_audit=initial,shift_at_shell=ds,integer_wrap=wrap,approx_error=err0,
                uniform_error=error,checked_rows=checked,abs_matches=checked,angular_matches=angular_matches,
                predecessor_rejected_at=u-1,
                primitive_lower=HC.CC.periodic_counter(clock)["coefficient_modulus_lower"])

def exact_boundary_identity(x,s,L,k):
    """Independent full source cochain: absolute part cancels exactly, no estimate."""
    rs=[r["records"]["P"] for r in x["ledger"]];q=19**k
    start=rs[s-1]["absolute"]["defect"]%q if s else 0
    end=rs[s+L-1]["absolute"]["defect"]%q
    inject=0
    for r in rs[s:s+L]:
        inject=(16*inject+DC.mod19(r["integral_force"],k)+sum(r["carries"]))%q
    assert (pow(16,L,q)*start+inject-end)%q==0
    w=DC.word_from_endpoints(x,s,L,k)
    assert w["transported_injection"]==inject
    return dict(start=s,L=L,k=k,absolute_boundary=0,angular_boundary=w["word"])

def finite_product_cells(rows,depths,M=2,scale=1):
    """Sparse finite diagnostic, not an asymptotic law. Full row carry retained separately."""
    c=Counter()
    for z in rows:
        marks=tuple(clock_label(z["augmented"][p],p,depths[p],M,scale)["cell"] for p in depths)
        c[marks]+=1
    N=len(rows);K=prod(p**depths[p]*M for p in depths)
    l1=sum(abs(F(v,N)-F(1,K)) for v in c.values())+F(K-len(c),K)
    return dict(rows=N,alphabet=K,occupied=len(c),l1=l1,counts=sorted(c.items()))

def frame_label(xi,bound):
    """Earliest legal rational frame cut up to a supplied denominator-envelope bound."""
    xi=F(xi)
    if not xi:return dict(seed=xi,dyadic_cut=0,odd_birth=0,earliest=0)
    def valuation(x,p):
        return CT.val(x.numerator,p)-CT.val(x.denominator,p)
    v2=valuation(xi,2);dyadic=max(0,(-v2+3)//4)
    d=xi.denominator
    while d%2==0:d//=2
    if envelope(bound)%d:raise ValueError("odd denominator not born at bound")
    lo,hi=0,bound
    while lo<hi:
        m=(lo+hi)//2
        if envelope(m)%d==0:hi=m
        else:lo=m+1
    earliest=max(lo,dyadic)
    assert envelope(earliest)%(16**earliest*xi).denominator==0
    if earliest:
        assert envelope(earliest-1)%(16**(earliest-1)*xi).denominator!=0
    return dict(seed=xi,v2=v2,dyadic_cut=dyadic,odd_birth=lo,
                odd_denominator=d,earliest=earliest,v19=valuation(xi,19))

def classify_restart(r):
    u=r["earliest"]
    xi=r["shift_at_audit"]/16**u
    result=frame_label(xi,u)
    assert result["earliest"]==u and result["dyadic_cut"]==u
    assert result["v2"]==-4*u and result["v19"]>=r["depth"]
    return result

def frame_transport_check(N=24,xi=F(19**2,7*16**8)):
    """True two-rail, common-frame translation, exact path conjugacy."""
    _,null,births,v,_=HC.quintuple_ledger(N)
    tests=0
    for i in range(N):
        for j in range(i+1,N+1):
            for W in ("P","Q"):
                a=v[i][W];z=v[j][W];b=16**(j-i)
                Fij=z-b*a
                ai=a+16**i*xi;zj=z+16**j*xi
                assert b*ai+Fij==zj
                tests+=1
            assert (v[j]["P"]+16**j*xi)-(v[j]["Q"]+16**j*xi)==v[j]["P"]-v[j]["Q"]
    return dict(N=N,seed=xi,null_records=len(null),births=len(births),path_checks=tests)
