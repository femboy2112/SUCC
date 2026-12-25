"""Native 2-adic Gamma fold, stationary phase, and selected collision budgets."""
from fractions import Fraction as Q
from math import floor
from functools import lru_cache
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("collision_umbra",HERE.parent/"principia_integrationis_umbralis/umbra.py")
I=importlib.util.module_from_spec(sp);sp.loader.exec_module(I)
S=I.S;V=I.V;B=I.B

def v2(x):
    if x==0:raise ValueError("infinite valuation at zero")
    return V.v2_int(x)

def rp(j,M,deriv=False):
    """Z_2 rational interpolation; j may be negative. Not a real BBP tail."""
    p=120*j*j-89*j+16
    terms=[2*j-1,4*j-1,8*j-7,8*j-3];D=1
    for a in terms:D*=a
    q=pow(D,-1,M)
    if not deriv:return p*q%M
    Dp=sum(c*(D//a) for a,c in zip(terms,(2,4,8,8)))
    return ((240*j-89)*D-p*Dp)*q*q%M

def gp(j,M,deriv=False):
    return (rp(j+1,M,deriv)-rp(j+2,M,deriv))*pow(15,-1,M)%M

@lru_cache(None)
def U(j,n,deriv=False):
    """Restricted analytic extension of the stable dyadic numerator modulo 2^n."""
    V.S.nat(n,1);M=2**n
    return -sum(B**l*gp(j-1-l,M,deriv) for l in range((n+3)//4))%M

def F(j,n):
    w=U(j,n+3,True)
    assert w%8==0
    return w//8

@lru_cache(None)
def alpha(n):
    V.S.nat(n,1);x=0
    for h in range(1,n+1):
        if F(x,h):x+=2**(h-1)
        assert F(x,h)==0
    return x

def critical_chart(n):
    a=alpha(n);u=U(a,n)
    return dict(n=n,modulus=2**n,critical_address=a,critical_value=u,
                derivative=U(a,n,True),lift=alpha(n+1))

def local_fold(x,y,n):
    """Finite-resolution witness of the scaled isometry, no exact 2-adic root needed."""
    d=v2(y-x);a=alpha(n)
    r=v2((x-a)%2**n) if (x-a)%2**n else n
    if d<r+2 or n<=3+r+d:raise ValueError("insufficient precision or different local ball")
    actual=v2((U(y,n)-U(x,n))%2**n)
    assert actual==3+r+d
    return dict(x=x,y=y,n=n,r=r,d=d,address_x=U(x,n),address_y=U(y,n),valuation=actual)

def fold_fiber(n,y):
    """Explicit fiber decomposition via valuation around the unique critical point.
    A list of disjoint residue classes modulo <=2^n; no large period scan."""
    V.S.nat(n,1);q=2**n;y%=q;a=alpha(n);u=U(a,n);delta=(y-u)%q
    if not delta:
        t=max(0,(n-1)//2)  # ceil((n-2)/2) = (n-1)//2
        mod=2**t;classes=[(a%mod,mod)]
    else:
        w=v2(delta)
        if w<2 or w%2:classes=[]
        else:
            r=(w-2)//2;classes=[];t=r+2
            for odd in (1,3):
                x=(a+odd*2**r)%2**t
                if (U(x,n)-y)%2**min(n,2*r+5):continue
                final=max(t,n-r-3)
                for l in range(t+1,final+1):
                    if (U(x,n)-y)%2**(l+r+3):x+=2**(l-1)
                    assert (U(x,n)-y)%2**(l+r+3)==0
                assert U(x,n)==y
                classes.append((x%2**final,2**final))
    count=sum(q//m for x,m in classes)
    assert count<=2**(1+(n+1)//2)
    return dict(n=n,target=y,alpha=a,critical_value=u,classes=classes,count=count)

def interval_fiber(fiber,start,length):
    V.S.nat(length)
    return sum((start+length-1-x)//m-(start-1-x)//m for x,m in fiber["classes"])

def stationary(n,h,a,retain=True):
    """Exact mod-2^n stationary-phase reduction for odd h, arbitrary linear twist."""
    V.S.nat(n,1)
    if h%2!=1:raise ValueError("odd harmonic")
    q=2**n;t=max(0,(n-1)//2);L=2**(n-t)
    if n<7:
        # Direct small-conductor exact count, not an asymptotic assertion.
        seeds=list(range(q));exponents=[(h*U(x,n)+a*x)%q for x in seeds]
        bound=q
        return dict(n=n,h=h,a=a,t=n,seeds=seeds,exponents=exponents,
                    multiplicity=1,bound=bound)
    assert 2+2*t>=n
    if a%8:seeds=[]
    else:
        p=n-t-3;root=(-a//8)*pow(h,-1,2**p)%2**p
        # F is bijective; unique residue root recovered by bit lifting.
        x=0
        for k in range(1,p+1):
            if (F(x,k)-root)%2**k:x+=2**(k-1)
            assert (F(x,k)-root)%2**k==0
        seeds=list(range(x,2**t,2**p))
    assert all((h*U(x,n,True)+a)%L==0 for x in seeds)
    bound=min(q,8*2**t)
    assert len(seeds)*L<=bound
    exponents=[(h*U(x,n)+a*x)%q for x in seeds]
    return dict(n=n,h=h,a=a,t=t,seeds=seeds if retain else [],
                exponents=exponents if retain else [],multiplicity=L,bound=bound,
                surviving_seed_count=len(seeds))

def cyclo_counts(exponents,q,weight=1):
    out=[0]*(q//2)
    for e in exponents:
        e%=q;out[e%(q//2)]+=weight*(1 if e<q//2 else -1)
    return out

def gauss_check(n,h,a):
    q=2**n;c=stationary(n,h,a)
    direct=cyclo_counts(((h*U(x,n)+a*x)%q for x in range(q)),q)
    reduced=cyclo_counts(c["exponents"],q,c["multiplicity"])
    assert direct==reduced and sum(map(abs,reduced))<=c["bound"]
    c["cyclotomic_l1"]=sum(map(abs,reduced));c["nonzero_terms"]=[(i,v) for i,v in enumerate(reduced) if v]
    return c

def incomplete_bound(n,L):
    """Bound all prefixes of an interval of length L (odd harmonic)."""
    V.S.nat(n);V.S.nat(L)
    if not n:return L
    q=2**n;t=max(0,(n-1)//2)
    C=q if n<7 else min(q,8*2**t)
    return min(L,C*(L//q+n+2))

def circ(x):
    x=Q(x)%1
    return min(x,1-x)

def crt(p):
    p=Q(p);return V.S.C.crt_fraction(p.numerator,p.denominator)

def odd_fixed_depth_step(a,b,m,s):
    """Exact same-depth Gamma step across first representatives of successive cuts.
    j can advance more than one tick across a plateau."""
    J=a["J"];assert b["J"]==J+1 and b["i"]==a["i"]+1
    t=b["j"]-a["j"];assert t>=1
    g=S.gamma_force(J);T=m*B**(s+a["j"])*V.upper(J)
    kick=m*(Q(B)**(s+b["j"]-J-1)-Q(1,B**a["depth"]))*g
    extra=(B**t-B)*T
    delta=extra-kick
    assert b["raw"]==B*a["raw"]+delta
    mark=crt(delta);u=Q(mark["phase2"]);o=Q(mark["phaseodd"])
    assert (b["u"]-B*a["u"]-u)%1==0 and (b["o"]-B*a["o"]-o)%1==0
    return dict(J=J,t=t,extra_endpoint=extra,gamma_kick=kick,
                signed_gamma_lanes=S.gamma_lanes(J),delta=delta,crt=mark,
                odd_variation=circ(b["o"]-a["o"]))

def native_cohorts(s,N,k,retain=True):
    """All native pairs: mature depth strands, duplicated cut visits, and unresolved complement."""
    native=V.boundary_energy(s,N,k);m=B**k-1;groups={};other=[];counts={}
    for row in native["rows"]:
        J=row["cut"];j=row["j"];counts[J]=counts.get(J,0)+1
        assert counts[J]<=3 and (J==0 or counts[J]<=2)
        for p in row["pairs"]:
            d=p["dyadic_depth"];mark=p["crt"]
            item=dict(i=p["i"],j=j,J=J,depth=d,raw=p["phase"],crt=mark,
                      u=Q(mark["phase2"]),o=Q(mark["phaseodd"]),
                      source_error=p["selected_phase_error"],
                      near_collision=max(Q(),1-B*circ(p["phase"])))
            if d and J<=s+j:
                assert item["u"]==Q((-m*U(J,4*d))%B**d,B**d)
                groups.setdefault(d,{}).setdefault(J,[]).append(item)
            else:other.append(item)
    cohorts=[]
    for d,by in sorted(groups.items()):
        js=sorted(by);first=[by[J][0] for J in js]
        duplicates=[p for J in js for p in by[J][1:]]
        # Consecutive cut coverage in mature region: allow holes explicitly.
        runs=[]
        for a in first:
            if not runs or a["J"]!=runs[-1][-1]["J"]+1:runs.append([])
            runs[-1].append(a)
        transitions=[odd_fixed_depth_step(a,b,m,s) for run in runs for a,b in zip(run,run[1:])]
        # At this depth, exact fiber count of dyadic numerators on selected span.
        n=4*d;span=js[-1]-js[0]+1
        deep=(2**((n-2)//2)>span)
        # Each noncritical fiber has up to two balls; critical fiber up to one,
        # all periods > span under the indicated conservative condition.
        if deep:
            tally={}
            for J,ps in by.items():
                y=(-m*U(J,n))%2**n
                tally.setdefault(y,[]).append(J)
            assert max(map(len,tally.values()))<=2
        else:tally={}
        cohorts.append(dict(d=d,n=n,span=span,first=first,duplicates=duplicates,runs=runs,
                            transitions=transitions,deep=deep,deep_fibers=tally,
                            count=len(first)+len(duplicates)))
    Npairs=N*(N-1)//2
    assert sum(c["count"] for c in cohorts)+len(other)==Npairs
    deep_pairs=[p for c in cohorts if c["deep"] for p in c["first"]+c["duplicates"]]
    # Signed dyadic last digits are disjoint; differing depths have distinct order.
    atoms={};binary={}
    for p in deep_pairs:
        for sign in (1,-1):
            x=(sign*p["raw"])%1;u=(sign*p["u"])%1
            atoms[x]=atoms.get(x,0)+1;binary[u]=binary.get(u,0)+1
    assert max(binary.values(),default=0)<=6 and max(atoms.values(),default=0)<=6
    return dict(s=s,N=N,k=k,native=native,cohorts=cohorts,other=other,
                critical_cut_counts=counts,common_signed_lane_refinement=V.endpoint_box(native["J_cert"],1),
                native_binary_history=[S.native_digit(J,J-s,k) for J in sorted(counts) if J>s],
                deep_count=len(deep_pairs),
                deep_exact_max=max(atoms.values(),default=0),
                deep_binary_exact_max=max(binary.values(),default=0),
                deep_ordered_atom_square=sum((Q(c,N*N)**2 for c in atoms.values()),Q()))

def harmonic_budget(cohort,h):
    V.S.nat(h,1);n=max(0,cohort["n"]-v2(h));terms=[]
    for run in cohort["runs"]:
        L=len(run)
        variation=sum((min(Q(2),8*h*circ(b["o"]-a["o"])) for a,b in zip(run,run[1:])),Q())
        base=incomplete_bound(n,L)
        cap=min(Q(L),base*(1+variation))
        terms.append(dict(start=run[0]["J"],length=L,odd_variation_cap=variation,
                          unweighted_prefix_cap=base,weighted_cap=cap))
    cap=sum((r["weighted_cap"] for r in terms),Q())+len(cohort["duplicates"])
    assert cap<=cohort["count"]
    return dict(h=h,d=cohort["d"],effective_bits=n,terms=terms,
                duplicate_charge=len(cohort["duplicates"]),bound=cap)

def knockout(s,N,k,H):
    """Rigorous finite native Fourier/Abel upper bound. May be vacuous."""
    V.S.nat(H,1);a=native_cohorts(s,N,k);n=a["native"];p=I.native_distribution(n,B)
    harmonic=[]
    for h in range(1,H+1):
        rows=[harmonic_budget(c,h) for c in a["cohorts"]]
        bound=sum((r["bound"] for r in rows),Q())+len(a["other"])
        # sinc²(pi h/b), use rational upper bound; exactly zero for b|h.
        w=Q() if h%B==0 else min(Q(1),Q(B*B,9*h*h))
        harmonic.append(dict(h=h,weight_cap=w,cohorts=rows,complement=len(a["other"]),bound=bound))
    tail=Q(2*B*B,9*H)
    cap=Q(B-1,N)+Q(4,N*N)*sum((r["weight_cap"]*r["bound"] for r in harmonic),Q())+tail
    assert abs(p["collision"])<=cap
    selected_cap=min(Q(B-1),cap+p["collision_error"])
    # Also exact native tent identity; not proof of limit.
    allpairs=[p for c in a["cohorts"] for p in c["first"]+c["duplicates"]]+a["other"]
    selected=Q(B-1,N)+Q(2*B,N*N)*sum((p["near_collision"]-Q(1,B) for p in allpairs),Q())
    assert selected==p["collision"]
    return dict(s=s,N=N,k=k,H=H,cohorts=a,reference_collision=selected,
                source_coordinate_error=p["collision_error"],
                harmonic=harmonic,tail_cap=tail,reference_cap=cap,selected_cap=selected_cap)

def odd_alignment_control(s,N,k):
    """Wrong-source odd-only rotation. High dyadic exact uniqueness can coexist with total clustering."""
    a=native_cohorts(s,N,k);ps=[p for c in a["cohorts"] if c["deep"] for p in c["first"]+c["duplicates"]]
    if not ps:raise ValueError("need a deep cohort")
    M=2*max(p["u"].denominator for p in ps)+1
    out=[]
    for p in ps:
        u=p["u"];o=Q(floor(M*((-u)%1)),M);x=u+o
        assert circ(x)<Q(1,M)
        mark=crt(x);assert Q(mark["phase2"])==u
        out.append(dict(i=p["i"],j=p["j"],d=p["depth"],u=u,native_odd=p["o"],
                        mutant_odd=o,mutant_phase=x,crt=mark,tent=1-B*circ(x)))
    assert min(r["tent"] for r in out)>1-Q(B,M)
    return dict(s=s,N=N,k=k,odd_modulus=M,rows=out,count=len(out),
                mutant_mean=sum((r["tent"] for r in out),Q())/len(out))

def complete_discrepancy(n,arcs):
    """Exact small complete-period witnesses and analytic annulus bound.
    Arc starts in [0,1); length in [0,1]."""
    V.S.nat(n,1);q=2**n
    if n>16:raise ValueError("finite complete witness capped at 2^16")
    rs=[Q(U(j,n),q) for j in range(q)]
    R=(n-5)//2
    bound=Q(1) if R<0 else min(Q(1),Q(2**(R+5),q)+Q(1,2**(R+1)))
    out=[]
    for left,length in arcs:
        left=Q(left);length=Q(length);assert 0<=left<1 and 0<=length<=1
        mass=Q(sum((x-left)%1<length for x in rs),q)
        assert abs(mass-length)<=bound
        out.append(dict(left=left,length=length,mass=mass,discrepancy=mass-length))
    return dict(n=n,annulus_cut=R,bound=bound,arcs=out)

def differencing(s,N,k,h,R):
    """Padded-run van der Corput with the *signed* aggregate lag witness.
    All phase differences retain the authentic Gamma block and plateau terms."""
    V.S.nat(h,1);V.S.nat(R,1)
    a=native_cohorts(s,N,k)
    runs=[(c["d"],run) for c in a["cohorts"] for run in c["runs"]]
    num=sum(len(run) for d,run in runs);C0=len(runs)
    if not num:return dict(s=s,N=N,k=k,h=h,R=R,representatives=0,
                            excluded=N*(N-1)//2,lag=[],squared_cap=Q())
    lag=[]
    for r in range(1,R):
        phases=[];records=[]
        for d,run in runs:
            for pos in range(len(run)-r):
                old=run[pos];new=run[pos+r];steps=[]
                for l in range(r):
                    step=odd_fixed_depth_step(run[pos+l],run[pos+l+1],B**k-1,s)
                    steps.append(step)
                accumulated=sum((B**(r-1-l)*step["delta"] for l,step in enumerate(steps)),Q())
                phase=(B**r-1)*old["raw"]+accumulated
                assert phase==new["raw"]-old["raw"]
                phases.append(phase)
                records.append(dict(depth=d,J=old["J"],J_next=new["J"],phase=phase,
                                    transported_difference=(B**r-1)*old["raw"],
                                    gamma_block=accumulated,steps=steps))
        upper=Q();lower=Q()
        for phase in phases:
            re,im,e=V.C.unit_circle_box(h*phase)
            upper+=min(Q(1),re+e);lower+=max(Q(-1),re-e)
        scale=10**12;lower=Q(floor(lower*scale),scale);upper=Q(-floor(-upper*scale),scale)
        lag.append(dict(r=r,count=len(phases),real_range=[lower,upper],records=records))
    bracket=num+2*sum((Q(R-z["r"],R)*z["real_range"][1] for z in lag),Q())
    assert bracket>=0
    cap=min(Q(num*num),Q(num+(R-1)*C0,R)*bracket)
    phases=[p["raw"] for d,run in runs for p in run]
    direct=V.C.fourier_abs_square_box(phases,h)
    assert direct[0]*num*num<=cap
    return dict(s=s,N=N,k=k,h=h,R=R,representatives=num,runs=C0,
                excluded=N*(N-1)//2-num,lag=lag,squared_cap=cap,
                direct_mean_square_range=direct)
