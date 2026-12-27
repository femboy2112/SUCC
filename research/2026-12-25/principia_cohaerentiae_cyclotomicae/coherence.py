"""Native 13 extension, carried three-primary source and selected-clock rigidity."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import gcd,isqrt,ceil,floor,lcm
import importlib.util
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("cc_geminae",HERE.parent/"principia_cyclotomiae_geminae/geminae.py")
G=importlib.util.module_from_spec(sp);sp.loader.exec_module(G)
T=G.T; C=T.C
P=(5,11,13); B=16
# One actual chronological stream. 120 is lcm(24, 5, 3).
STEP=120
BETA=B**STEP
S={p:T.val(BETA-1,p) for p in P}
assert S=={5:2,11:1,13:1}
def vpos(x,p):
    if x==0:raise ValueError("zero depth")
    return T.val(x,p)

def twelfth_field():
    p=13
    roots=[x for x in range(p) if (x**4-x*x+1)%p==0]
    assert roots==[2,6,7,11]
    # Cayley x->(x+i)/(x-i) in F_11[i], i²=-1:
    def mul(a,b):
        return ((a[0]*b[0]-a[1]*b[1])%11,(a[0]*b[1]+a[1]*b[0])%11)
    disk=[(1,0)]
    for x in range(11):
        a=pow((x*x+1)%11,-1,11)
        disk.append(((x*x-1)*a%11,2*x*a%11))
    norm=[(x,y) for x in range(11) for y in range(11) if (x*x+y*y)%11==1]
    assert len(set(disk))==12 and set(disk)==set(norm)
    g=next(z for z in norm if len({power_pair(z,k,mul) for k in range(12)})==12)
    one=(1,0)
    assert power_pair(g,12,mul)==one
    split_gen=2
    assert len({pow(split_gen,k,13) for k in range(12)})==12
    return dict(norm11=norm,cayley11=disk,generator11=g,split13=list(range(1,13)),
                generator13=split_gen,primitive_roots13=roots,
                comparison=[(power_pair(g,k,mul),pow(2,k,13)) for k in range(12)],
                nonprime_center_control=[23,24,25])
def power_pair(z,k,mul):
    x=(1,0)
    for _ in range(k):x=mul(x,z)
    return x

@lru_cache(None)
def golden_return13():
    r=T.multiple(7,T.P)
    assert T.multiple(7,(5,11),T.GOLD,13) is None
    assert all(T.multiple(k,(5,11),T.GOLD,13) is not None for k in range(1,7))
    assert T.val(T.formal_parameter(r),13)==1
    return r
@lru_cache(None)
def native13(n,e):
    if not e:return (0,)
    p=13;q=p**e
    f=T.differential_series(n,p,2*e)
    co=[0]+[T.modfrac(a/(i+1),p,e) for i,a in enumerate(f)]
    unit=sum(co)%q
    return tuple(x*pow(unit,-1,q)%q for x in co)
@lru_cache(None)
def golden13(e):
    if not e:return (0,)
    p=13;q=p**e
    g=T.golden_log_scaled(p,e)
    u=T.modfrac(T.formal_parameter(golden_return13())/p,p,e)
    unit=T.poly_eval(g,u,q)
    return tuple(x*pow(unit,-1,q)%q for x in g)
def encode13(n,e,a):
    p=13;q=p**e
    z=T.inv_digit(native13(n,e),p,e,a)
    u=T.inv_digit(golden13(e),p,e,a)
    assert T.poly_eval(native13(n,e),z,q)==T.poly_eval(golden13(e),u,q)==a
    return dict(base=n,depth=e,charge=a,native_disk=z,golden_t=p*u,
                return_period=7,clock7=n%7,clock12=n%12,clock24=n%24)

def triple_ledger(end):
    rows,null,births,v,old=T.actual_ledger(end)
    out=[];D=0;prev={"P":0,"Q":0}
    for n,z in enumerate(old,1):
        # preserve every parent 5/11 field and derive the new register only.
        r={W:v[n][W]-B*v[n-1][W] for W in ("P","Q")}
        E=max(D,*(T.depth(x,13) for x in r.values()))
        q=13**E;reg={};comp={}
        for W in ("P","Q"):
            f=T.primary(r[W],13,E);raw=B*13**(E-D)*prev[W]+f
            a=raw%q
            assert a==T.primary(v[n][W],13,E)
            k=encode13(n,E,a)
            k.update(force=r[W],force_numerator=f,raw=raw,old_depth=D,
                     old_charge=prev[W],integer_carry=raw//q)
            comp[W]=z["complement"][W]-F(a,q)
            assert all(T.depth(comp[W],p)==0 for p in P)
            assert comp[W]+F(a,q)+sum(F(z["marks"][p][W]["charge"],p**z["marks"][p]["depth"]) for p in (5,11))==v[n][W]
            reg[W]=k;prev[W]=a
        out.append(dict(n=n,depth=E,marks13=reg,complement=comp,clock24=n%24,
                        chronological_winding=n//24,parent=z))
        D=E
    return rows,null,births,v,out

def signed_lane_ports(start,end,cutoffs):
    """No fake residues: literal signed canonical per-lane inverse modulo actual p^v."""
    if not 1<=start<=end:raise ValueError("range")
    lanes=G.LANE_SOURCE.LANES
    D={p:0 for p in P};a={p:0 for p in P};raw=F(0);out=[]
    for n in range(1,end+1):
        rr=[(8*(n-1)+off,w) for off,w in lanes]
        force=sum((F(w,d) for d,w in rr),F())
        raw=B*raw+force
        oldD=D.copy();oldA=a.copy()
        deliveries={p:[] for p in P}
        for p in P:
            for i,(d,w) in enumerate(rr):
                if d%cutoffs[p]:continue
                e=T.depth(F(1,d),p)
                if not e:continue
                f=F(w*pow(d//p**e,-1,p**e),p**e)
                deliveries[p].append(dict(lane=i,den=d,weight=w,depth=e,force=f))
                D[p]=max(D[p],e)
            f=sum((x["force"] for x in deliveries[p]),F())
            aj=f*p**D[p];assert aj.denominator==1
            a[p]=B*p**(D[p]-oldD[p])*oldA[p]+int(aj)
        if n>=start:
            ports={p:F(a[p],p**D[p]) for p in P}
            comp=raw-sum(ports.values(),F())
            out.append(dict(n=n,raw=raw,force=force,lanes=rr,depth=D.copy(),
                            numerator=a.copy(),ports=ports,deliveries=deliveries,
                            complement=comp,clock24=n%24,clock7=n%7))
    return out

def epoch_scan(p,end,maxd):
    # Full source modular stream, independent of Fraction cumulative primary ledger.
    q=p**maxd;u=0;xs=[];events=[]
    for n in range(1,end+1):
        f=0;ev=0
        for off,w in G.LANE_SOURCE.LANES:
            d=8*(n-1)+off;e=T.depth(F(1,d),p);assert e<=maxd
            if e:ev=max(ev,e);f+=w*pow(d//p**e,-1,p**e)*p**(maxd-e)
        u=(16*u+f)%q
        xs.append(maxd-T.val(u,p) if u else 0);events.append(ev)
    return xs,events
def epoch_certificate(p,end,maxd):
    x,ev=epoch_scan(p,end,maxd);checks=[]
    for d in range(1,maxd+1):
        if p**d<55:continue
        cuts=[i for i,j in enumerate(ev) if j>=d]
        bad=[]
        for a,b in zip(cuts,cuts[1:]):
            s=x[a]<d;assert all((k<d)==s for k in x[a:b]);bad.append(s)
        assert not any(a and b for a,b in zip(bad,bad[1:]))
        checks.append(dict(depth=d,events=len(cuts),bad_rows=sum(k<d for k in x),
                           full_bad_epochs=sum(bad),full_epochs=len(bad)))
    return checks

def conductor(p,a,lag):
    """Exact exponent after one vdc differencing in STEP coset."""
    if lag==0:return 0
    return max(0,a-S[p]-vpos(lag,p))
def complete_orbit(p,a):
    q=p**a;t=p**max(0,a-S[p])
    orbit=[pow(BETA,j,q) for j in range(t)]
    assert len(set(orbit))==t
    if a>S[p]:assert set(orbit)=={1+p**S[p]*i for i in range(t)}
    count=0
    for j in range(t):
        # exact Ramanujan-style character sum condition
        r=(orbit[j]-1)%q
        ok=(r==0 or vpos(r,p)>=a-S[p])
        count+=ok
    assert count<=p**S[p]
    return dict(p=p,depth=a,period=t,nonzero_correlations=count,
                dft_square_bound=t*count,conductor=q)
def split_plan(B0,exponents):
    """Select the two proven conductor branches; integer tests of exponents."""
    ps=sorted(P,key=lambda p:p**exponents[p],reverse=True)
    q=[p**exponents[p] for p in ps]
    if (q[0]*q[1]*q[2])**4<=B0**7:return dict(case=0,primes=[])
    # if residual product <= B^(3/2), one step; else two
    k=1 if (q[1]*q[2])**2<=B0**3 else 2
    return dict(case=k,primes=ps[:k])
def floor_log_power(p,B0):
    # p^floor((7/8)log_p B0) via exact integer comparison
    a=1
    while (a*p)**8<=B0**7:a*=p
    return a
def vdc_controls(B0,exponents):
    h=1
    while (h+1)**8<=B0:h+=1
    plan=split_plan(B0,exponents);result=[]
    for j in range(1,h):
        if not plan["case"]:break
        p=plan["primes"][0];L=floor_log_power(p,B0);a1={q:conductor(q,exponents[q],j*L) for q in P}
        # explicit modular check at every p, not just LTE
        for q in P:
            mod=q**exponents[q]
            if mod>1:
                z=(pow(BETA,j*L,mod)-1)%mod
                assert a1[q]==(0 if not z else exponents[q]-vpos(z,q))
        if plan["case"]==2:
            p2=plan["primes"][1];L2=floor_log_power(p2,B0)
            for k in range(1,h):
                a2={q:conductor(q,a1[q],k*L2) for q in P}
                for q in P:
                    mod=q**exponents[q]
                    if mod>1:
                        z=(pow(BETA,j*L,mod)-1)*(pow(BETA,k*L2,mod)-1)%mod
                        assert a2[q]==(0 if not z else exponents[q]-vpos(z,q))
                result.append((j,k,a2))
        else:result.append((j,a1))
    return dict(scale=B0,exponents=exponents,plan=plan,H=h,derivatives=result)

def primitive_matrix():
    w=[c for x,c in G.POLES];K=[[sum(c*G.B2(x-y+F(r,12)) for r,c in enumerate(G.projector(12))) for y,b in G.POLES] for x,a in G.POLES]
    def E(w):return sum(w[i]*w[j]*K[i][j] for i in range(4) for j in range(4))
    assert E(w)==F(65,12)
    mutation=[3,-1,-1,-1];assert sum(mutation)==0
    return dict(matrix=K,weights=w,energy=E(w),mutation=mutation,mutation_energy=E(mutation))

def gap_lower(q,k):
    # |lambda^16-lambda|²: for primitive q=12, 2 exactly;
    # for primitive q=24 it is >= 2-sqrt(2) > 1/2.
    if gcd(q,k)!=1:raise ValueError("primitive clock")
    if q==12:return F(2)
    if q==24:return F(1,2)
    raise ValueError("declared clock")
def gap(q,k,w):
    w=list(map(F,w))
    if any(z<0 for z in w) or sum(w)!=1:raise ValueError("probability weights")
    m=sum(min(w[j:j+3]) for j in range(len(w)-2))
    return gap_lower(q,k)*m/1638
def selected_gap_receipts():
    """Exact rational upper/lower chord bracket via the inherited outward interval tool."""
    IO=C.IO;I,D,N=IO.I,IO.D,IO.N
    # actual analytic completion alpha lies in [U_J/16^J, (U_J+tailcap)/16^J]
    # T.P contains the native upper/lower rational Talisman rails, not analytic points.
    # Independently apply a certified rational interval to completed phases via source tail.
    _,_,_,v=C.recover(120)
    # P rail has exact BBP partial sum by inherited support, remainder <= forcing(J+1)/15.
    J=120
    SRC=IO.SRC
    cap=SRC.forcing(J+1)/15
    out=[]
    for q in (12,24):
        for k in (1,5,11):
            if gcd(q,k)!=1:continue
            for start in (20,60):
                w=[F(1,12)]*12;records=[];errs=[]
                for j in range(12):
                    t=start+j
                    x=v[J]["P"]*F(16)**(t-J)-F(k*t,q)
                    err=cap*F(16)**(t-J)
                    records.append(dict(turns=x,weight=w[j]));errs.append(err)
                box=C.phase_box(records)
                # |e(x+e)-e(x)| <=7|e|; squared modulus Lipschitz <=2
                error=14*sum(a*b for a,b in zip(w,errs))
                g=gap(q,k,w)
                assert box[1]+error<=1-g
                out.append(dict(q=q,k=k,start=start,weights=w,turns=records,
                                errors=errs,energy_box=box,energy_error=error,gap=g))
    return out

def periodic_counter(q):
    """A nonzero primitive mod-q Fourier coefficient of a periodic radix orbit."""
    if q not in (12,24):raise ValueError("clock")
    a=F(1,16**q-1);last=a*16**(q-1)
    # sum lambda^-j=0; last chord >=4 last, prior chord sum <=7 last/15.
    lower=(4-F(7,15))*last/q
    assert lower>0
    return dict(clock=q,seed=a,last=last,coefficient_modulus_lower=lower,
                period=q,not_native_origin=True)

def crew_gap(width):
    # Same inherited VIATORIS/IMMUNITATIS prior; normalize retained
    # mass only to apply CC-8, with its original missing mass returned.
    d=C.IO.V.crew_prior(width);w=d["weights"];s=sum(w)
    assert s+d["tail"]==1
    assert all(a>=b for a,b in zip(w,w[1:]))
    m=sum(min(w[j:j+3]) for j in range(width-2))
    assert m==s-w[0]-w[1]
    return dict(width=width,weights=w,retained=s,tail=d["tail"],
                gap12=gap(12,1,[a/s for a in w]),gap24=gap(24,1,[a/s for a in w]),
                raw_gap12=s*s*gap(12,1,[a/s for a in w]))
