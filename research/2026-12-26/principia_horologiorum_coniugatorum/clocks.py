"""Actual five-primary ledger, two norm clocks, branch-aware 19 and mixed contrasts."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import Counter, defaultdict
from math import lcm, prod
from pathlib import Path
import importlib.util
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("hc_parent",HERE.parent/"principia_compensationis_triplicis/cofactor.py")
CT=importlib.util.module_from_spec(spec);spec.loader.exec_module(CT)
CC=CT.CC; T=CC.T; G=CC.G
P=(5,11,13,17,19)
FIELDS={17:-3,19:-1}

def mul(a,b,p,D):
    return ((a[0]*b[0]+D*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def norm(a,p,D):return (a[0]**2-D*a[1]**2)%p
def power(a,k,p,D):
    z=(1,0)
    while k:
        if k&1:z=mul(z,a,p,D)
        a=mul(a,a,p,D);k//=2
    return z

def field_clock(p):
    D=FIELDS[p]; els=[(x,y) for x in range(p) for y in range(p) if x or y]
    squares={i*i%p for i in range(1,p)}
    assert D%p not in squares
    normone=[a for a in els if norm(a,p,D)==1]
    assert len(normone)==p+1
    g=next(a for a in normone if len({power(a,j,p,D) for j in range(p+1)})==p+1)
    s=next(i for i in range(1,p) if len({pow(i,j,p) for j in range(p-1)})==p-1)
    eta=next(a for a in els if norm(a,p,D) not in squares)
    q=(p+1)//2
    # Canonical reps: norm-one phase modulo sign, scalar phase, nonsquare norm seam.
    # k+q produces exactly the missing scalar sign; do not erase it.
    assert power(g,q,p,D)==(p-1,0)
    table={}
    for seam,i,k in product(range(2),range(p-1),range(q)):
        z=mul((pow(s,i,p),0),power(g,k,p,D),p,D)
        if seam:z=mul(eta,z,p,D)
        assert z not in table
        table[z]=(seam,i,k)
        assert int(norm(z,p,D) not in squares)==seam
    assert set(table)==set(els)
    # Verify multiplication repairs BOTH carries: reduced phase exponents and eta^2.
    eta2=mul(eta,eta,p,D); zero,ei,ek=table[eta2]; assert zero==0
    for z,(a,i,k) in table.items():
        for w,(b,j,l) in table.items():
            k0=k+l+(ek if a+b==2 else 0)
            i0=i+j+(ei if a+b==2 else 0)+(p-1)//2*(k0//q)
            assert table[mul(z,w,p,D)]==((a+b)%2,i0%(p-1),k0%q)
    return dict(p=p,D=D,split_order=p-1,norm_order=p+1,quotient_order=q,
                scalar_generator=s,norm_generator=g,seam_generator=eta,
                eta2_carry=(ei,ek),sign_carry=(p-1)//2,states=len(table),
                addresses=[(z,a) for z,a in sorted(table.items())])

@lru_cache(None)
def golden_return(p):
    count=T.count(T.GOLD,p); order=next(k for k in range(1,count+1) if T.multiple(k,(5,11),T.GOLD,p) is None)
    R=T.multiple(order,T.P); direct=None
    for _ in range(order):direct=T.add(direct,T.P)
    assert direct==R
    t=T.formal_parameter(R); v=T.val(t,p)
    assert (count,order,v)==({17:(18,9,1),19:(19,19,2)}[p])
    return dict(p=p,count=count,talisman_count=T.count(T.TAL,p),order=order,return_parameter=t,valuation=v,
                unit_mod_p=T.modfrac(t/p**v,p,1),t_mod_p3=T.modfrac(t,p,3))

def return_order(p,k):
    d=golden_return(p)
    return d["order"]*p**max(0,k-d["valuation"])

@lru_cache(None)
def native_poly(n,p,e):
    if not e:return (0,)
    if any(a%p==0 for a in T.radicands(n)):raise ValueError("branch seam: native unit chart illegal")
    f=T.differential_series(n,p,2*e)
    co=[0]+[T.modfrac(a/(j+1),p,e) for j,a in enumerate(f)]
    q=p**e;c=pow(sum(co)%q,-1,q)
    return tuple(x*c%q for x in co)

@lru_cache(None)
def golden_poly(p,e):
    if not e:return (0,)
    r=golden_return(p); v=r["valuation"]; q=p**e
    # log(p^v u)/p^v, use existing log(p u)/p then scale term m by p^((v-1)(m-1)).
    co=T.golden_log_scaled(p,e)
    g=tuple(0 if m==0 else c*p**((v-1)*(m-1))%q for m,c in enumerate(co))
    u=T.modfrac(r["return_parameter"]/p**v,p,e)
    scale=pow(T.poly_eval(g,u,q),-1,q)
    return tuple(x*scale%q for x in g)

def radical(n,p):
    records=[]
    for a in T.radicands(n):
        v=CT.val(a,p);u=(a//p**v)%p
        chi=1 if pow(u,(p-1)//2,p)==1 else -1
        records.append(dict(radicand=a,valuation=v,unit=u,legendre=chi,
                            extension=("ramified" if v%2 else "scalar" if chi==1 else "unramified"),
                            parity=v%2,sign_labels=(-1,1)))
    return records

def encode(n,p,e,a):
    q=p**e; gp=golden_poly(p,e);u=T.inv_digit(gp,p,e,a)
    r=golden_return(p); rec=dict(p=p,base=n,charge=a,depth=e,golden_t=p**r["valuation"]*u,
                                 golden_clock=n%r["order"],golden_valuation=r["valuation"],
                                 radix_clock=n%16,phase_clock=n%48,radicals=radical(n,p))
    assert T.poly_eval(gp,u,q)==a
    if any(x["valuation"] for x in rec["radicals"]):
        rec.update(native_disk=None,native_chart="branch seam: retain exact radicand and signs; no unit chart")
    else:
        np=native_poly(n,p,e);z=T.inv_digit(np,p,e,a)
        assert T.poly_eval(np,z,q)==a
        rec.update(native_disk=z,native_chart="regular unit disk")
    return rec

def quintuple_ledger(end):
    rows,null,births,vertices,old=CC.triple_ledger(end)
    out=[]; D={p:0 for p in (17,19)}; prev={p:{"P":0,"Q":0} for p in D}
    for n,parent in enumerate(old,1):
        forces={W:vertices[n][W]-16*vertices[n-1][W] for W in ("P","Q")}
        comp=parent["complement"].copy(); new={}
        for p in D:
            E=max(D[p],*(T.depth(f,p) for f in forces.values()));q=p**E; marks={}
            for W in ("P","Q"):
                f=T.primary(forces[W],p,E); raw=16*p**(E-D[p])*prev[p][W]+f;a=raw%q
                assert a==T.primary(vertices[n][W],p,E)
                z=encode(n,p,E,a)
                z.update(force=forces[W],old_charge=prev[p][W],old_depth=D[p],force_numerator=f,raw=raw,integer_carry=raw//q)
                comp[W]-=F(a,q);marks[W]=z;prev[p][W]=a
            new[p]=marks;D[p]=E
        for W in ("P","Q"):
            assert all(T.depth(comp[W],p)==0 for p in P)
            assert comp[W]+sum(F(new[p][W]["charge"],p**new[p][W]["depth"]) for p in new)==parent["complement"][W]
        out.append(dict(n=n,marks=new,complement=comp,parent=parent,clock48=n%48,winding48=n//48,clock10=n%10))
    return rows,null,births,vertices,out

def kernel_plan(B,exponents):
    primes=tuple(exponents);r=len(primes)
    if r not in (4,5) or any(p not in P for p in primes):raise ValueError("declared bank")
    den=8 if r==4 else 12
    L=lcm(48,20,*(CT.order(p) for p in primes));s={p:CT.val(16**L-1,p) for p in primes}
    Q=prod(p**a for p,a in exponents.items())
    if Q**4<=B**7:return dict(L=L,s=s,H=1,strides={},survivor=None)
    survivor=max(primes,key=lambda p:p**exponents[p])
    H=CT.int_power_floor(2,B,1,den)
    strides={p:CT.int_power_floor(p,B,den-1,den) for p in primes if p!=survivor}
    result=[]
    for js in product(range(1,H),repeat=len(strides)):
        d=exponents.copy()
        for p,j in zip(strides,js):
            delta=j*strides[p]
            for q in d:
                a=d[q];mod=q**a
                z=(pow(16,L*delta,mod)-1)%mod if mod>1 else 0
                d[q]=max(0,a-s[q]-CT.val(delta,q))
                assert d[q]==(a-CT.val(z,q) if z else 0)
        result.append(d)
    return dict(L=L,s=s,H=H,strides=strides,survivor=survivor,derivatives=result)

def add(a,b):return CT.cadd(a,b)
def scale(a,b):return CT.cscale(a,b)
def sumc(xs):return CT.csum(xs)
def chi(b,K,h):return CT.root4(h*sum(b)*4//K)

def contrast(samples,K=2,h=1):
    """Uniform-product comparison after exact actual cell means, arbitrary fixed core."""
    if K not in (2,4) or h%K==0 or not samples:raise ValueError("nontrivial root grid")
    r=len(samples[0][2]); m=len(samples[0][1]); N=len(samples); assert r>=1
    bins=list(product(range(K),repeat=r)); ys=list(product(range(K),repeat=m))
    counts=Counter();groups=Counter();sums=defaultdict(lambda:(F(),F()))
    for R,y,b,w in samples:
        assert len(b)==r and len(y)==m
        counts[R,y,b]+=1;groups[R]+=1;sums[R,y,b]=add(sums[R,y,b],w)
    delta=F();response=(F(),F());dn=F();raw=(F(),F());actual=(F(),F())
    for R,n in groups.items():
        mass=F(n,N*K**(r+m))
        for y in ys:
            g={b:scale(sums[R,y,b],F(1,counts[R,y,b])) if counts[R,y,b] else (F(),F()) for b in bins}
            d=g.copy()
            for i in range(r):
                d={b:CT.csub(d[b],scale(sumc([d[b[:i]+(j,)+b[i+1:]] for j in range(K)]),F(1,K))) for b in bins}
            for b in bins:
                z=chi(b,K,h)
                delta+=abs(F(counts[R,y,b],N)-mass)
                response=add(response,scale(CT.cmul(z,d[b]),mass))
                raw=add(raw,scale(CT.cmul(z,g[b]),mass))
                actual=add(actual,scale(CT.cmul(z,sums[R,y,b]),F(1,N)))
                dn+=mass*CT.norm2(d[b])
    assert response==raw and CT.norm2(response)<=dn
    return dict(rank=r,actual=actual,reference=response,norm_squared=dn,discrepancy=delta,rows=N,cells=len(counts))

def literal_probe(B=32,rank=5,width=4,K=2):
    primes=P[:rank];cuts={p:p for p in primes}; shallow={2:3,3:1}
    rs=CT.bank(B,2*B-1,cuts,shallow)
    parent=CC.signed_lane_ports(B,2*B-1,{p:p for p in CC.P})
    assert all(x["raw"]==y["raw"] and all(x["deep"][p]==y["ports"][p] for p in CC.P) for x,y in zip(rs,parent))
    d=0
    while 16**d<B**4:d+=1
    high=16**(d+1);N=2*B+d+width+16
    raw=CT.bank(N,N,cuts,shallow)[0]["raw"]; cap=CC.C.IO.SRC.forcing(N+1)/15
    weights=CC.C.IO.V.crew_prior(width)["weights"]
    z=[];v=[];err=F()
    for row in rs:
        t=row["n"]+d+1;u=raw*F(16)**(t-N)
        port=high*sum(row["deep"].values(),F())
        a,ea=CT.unit(u);b,eb=CT.unit(u-port)
        z.append(a);v.append(b);err=max(err,max(ea,eb)+7*cap*F(16)**(t-N))
    filt=[sumc([scale(z[(t-j)%B],w) for j,w in enumerate(weights)]) for t in range(B)]
    adj=[sumc([scale(filt[(t+j)%B],w) for j,w in enumerate(weights)]) for t in range(B)]
    samples=[];gamma=[]
    for row,V,c in zip(rs,v,adj):
        bins=tuple(int(K*((high*row["deep"][p])%1)) for p in primes)
        R=row["n"]%2
        samples.append((R,(),bins,V))
        gamma.append((R,(),bins,CT.cmul(CT.cconj(c),V)))
    return dict(B=B,rank=rank,K=K,primes=primes,lift=16**d,missing=1-sum(weights),
                weights=weights,error=2*err+err**2,gamma_energy=sum(CT.norm2(x) for x in filt)/B,
                literal=contrast(samples,K),gamma=contrast(gamma,K))

def projective_control(r):
    """All ranks consistent under V_S=chi_new V_(S+new); all proper subsets invisible."""
    data=[]
    for b in product(range(2),repeat=r):
        for s in (1,1,1,-1):
            data.append((0,(),b,(F(s*(-1)**sum(b)),F())))
    a=contrast(data,2)
    # Promote one further port and contract it exactly into the lower-rank response.
    upper=[]
    for R,y,b,w in data:
        for k in (0,1):
            upper.append((R,y,b+(k,),scale(w,(-1)**k)))
    u=contrast(upper,2)
    assert a["actual"]==u["actual"]==(F(1,2),0)
    assert a["norm_squared"]==u["norm_squared"]==F(1,4)
    return dict(rank=r,lower=a,upper=u)

def balanced_trits(x,k):
    """Centered residue, little-endian, plus exact discarded winding."""
    trits=[];q=x
    for _ in range(k):
        r=(q+1)%3-1;trits.append(r);q=(q-r)//3
    assert x==sum(r*3**i for i,r in enumerate(trits))+3**k*q
    return tuple(trits),q

def chrono_bridge(delta,a=4,b=2):
    """Relative signed clock: joint CRT label plus exact integer winding."""
    if a<1 or b<1:raise ValueError("positive clock depths")
    B=2**a;T3=3**b;Q=B*T3
    u=delta%B;trits,w3=balanced_trits(delta,b)
    v=sum(r*3**i for i,r in enumerate(trits))
    crt=(u+B*((v-u)*pow(B,-1,T3)%T3))%Q
    c=crt-Q if crt>=Q//2 else crt
    winding=(delta-c)//Q
    assert delta==c+Q*winding
    orientation=(delta>0)-(delta<0)
    return dict(delta=delta,binary=u,trits=trits,ternary_winding=w3,centered=c,
                joint_winding=winding,orientation=orientation,
                orientation_from_local_ternary=0 if v==0 else (1 if v>0 else -1),
                in_ternary_aperture=abs(delta)<=((T3-1)//2))

def sign_bridge(k,ten_steps):
    """17 norm clock -> 19 scalar clock; 19 ten-clock wraps into shared sign."""
    # Full 18 phase at 17 transferred g17^k -> s19^k; quotient 9 carries sign.
    t=k%9;sign=(k//9)%2
    scalar=(t+9*sign)%18
    assert scalar==k%18
    # 19 quotient ten-clock increment: g19^20=1, g19^10=-1.
    q=ten_steps%10;car=(ten_steps//10)%2
    scalar_after=(scalar+9*car)%18
    assert scalar_after%9==scalar%9
    assert scalar_after%2==(scalar%2)^car
    trits,w=balanced_trits(t,2)
    center=sum(x*3**i for i,x in enumerate(trits))
    centered_sign=(sign+w)%2
    assert (center+9*centered_sign)%18==scalar
    return dict(k=k,ternary=(trits,w),norm17_sign=sign,centered_norm17_sign=centered_sign,
                scalar19=scalar,ten_address=q,ten_crt=(q%2,q%5),
                ten_sign=car,scalar19_after=scalar_after,
                parity=scalar_after%2,ternary_residue=scalar_after%9)
