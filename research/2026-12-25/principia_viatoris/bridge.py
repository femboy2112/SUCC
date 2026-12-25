"""VIATORIS: native marked Euler/Gamma/attention observer bridge.
No independent source draws, external digit oracle or normality assertion.
"""
from fractions import Fraction as F
from pathlib import Path
from math import prod
from collections import defaultdict
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("viator_attention",HERE.parent/"principia_attentionis_causalis/attention.py")
A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)
G,D,I,B,Q=A.G,A.D,A.I,A.B,A.Q
SRC=A.SOURCE
LANES=((0,4),(3,-2),(4,-1),(5,-1))


def factors(d):
    x=d;p=2;out={}
    while p*p<=x:
        while x%p==0:
            out[p]=out.get(p,0)+1;x//=p
        p+=1
    if x>1:out[x]=out.get(x,0)+1
    assert prod(p**a for p,a in out.items())==d
    return out


def marked_lanes(H):
    out=[]
    for n in range(1,H+1):
        row=[]
        for i,(off,c) in enumerate(LANES):
            a=8*n-7+off;fac=factors(a)
            prim={p:G.DG.project_primary(F(c,a),p) for p in fac}
            deck=F(c,a)-sum(prim.values())
            assert deck.denominator==1
            row.append(dict(tick=n,lane=i,address=a,coefficient=c,powers=fac,
                            primary=prim,integer=deck,raw=F(c,a)))
        assert sum(r["raw"] for r in row)==SRC.forcing(n)
        out+=row
    return out


def poly_mul(a,b):
    out=[F()]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out


def lagrange(addresses,a):
    z=[F(1)]
    for b in addresses:
        if b!=a:z=poly_mul(z,[F(-b,a-b),F(1,a-b)])
    return z


def evaluate(poly,x):
    return sum((v*x**i for i,v in enumerate(poly)),F())


def euler_jet(H,p,order=F(1,2)):
    """EG-03 on one FIXED union address bank with zero prebirth coefficients.
    Decode real rational lift before CRT projection, then exact Gamma transport.
    """
    rows=marked_lanes(H)
    bank=[r for r in rows if p in r["powers"]]
    if not bank:raise ValueError("empty primary bank")
    addresses=[r["address"] for r in bank];d=len(bank)
    assert len(set(addresses))==d
    polynomials=[lagrange(addresses,a) for a in addresses]
    assert all(evaluate(f,a)==int(i==j) for i,f in enumerate(polynomials)
               for j,a in enumerate(addresses))
    decode=[sum((f[m]/(r["address"]*r["powers"][p]) for r,f in zip(bank,polynomials)),F())
            for m in range(d)]
    jet=[[F() for _ in range(d)]];lift=[F()];raw=[F()];pulse=[]
    for n in range(1,H+1):
        current=[r for r in bank if r["tick"]==n]
        force=[sum((r["coefficient"]*r["powers"][p]*r["address"]**m for r in current),F())
                for m in range(d)]
        pulse.append(force)
        jet.append([B*x+y for x,y in zip(jet[-1],force)])
        raw.append(B*raw[-1]+SRC.forcing(n))
        coeffs=[F(r["coefficient"]*B**(n-r["tick"])) if r["tick"]<=n else F() for r in bank]
        assert all(A.dot(f,jet[-1])==c*r["powers"][p] for f,c,r in zip(polynomials,coeffs,bank))
        direct=sum((c/r["address"] for c,r in zip(coeffs,bank)),F())
        assert A.dot(decode,jet[-1])==direct
        assert G.DG.project_primary(direct,p)==G.DG.project_primary(raw[-1],p)
        lift.append(direct)
    # Both anchored recurrence representations of each complete Euler jet column.
    for m,col in enumerate(zip(*jet)):
        past=[F()]+[r[m] for r in pulse]
        future=[-Q*r[m] for r in pulse]+[col[-1]]
        assert G.apply(1,B,past)==list(col)==G.apply(1,Q,future,False)
    # Common mark fixed across the entire horizon; use both GC order directions.
    transported={}
    for label,q,forward in (("forward",F(B),True),("reciprocal",Q,False)):
        J=list(zip(*(G.apply(order,q,list(col),forward) for col in zip(*jet))))
        ordered=G.apply(order,q,lift,forward)
        assert [A.dot(decode,row) for row in J]==ordered
        assert G.apply(-order,q,ordered,forward)==lift
        # Store complete unwrapped order, reduced primary and integer tail of
        # the rational chart separately; CRT projection is not a linear lift.
        transported[label]=dict(jets=J,lift=ordered,
            phase=[x%1 for x in ordered],integer=[x-x%1 for x in ordered])
    return dict(H=H,p=p,order=order,bank=bank,decode=decode,lagrange=polynomials,
                jets=jet,pulses=pulse,lift=lift,raw=raw,
                primary=[G.DG.project_primary(x,p) for x in lift],transported=transported)


def divisor_operator(address):
    """Finite truncated Euler operator on the actual lane's divisor lattice."""
    fac=factors(address)
    divisors=[1]
    for p,a in fac.items():divisors=[d*p**j for d in divisors for j in range(a+1)]
    divisors=sorted(divisors)
    delta={d:F(int(d==1)) for d in divisors}
    def push(v,p):return {d:v.get(d//p,F()) if d%p==0 else F() for d in divisors}
    def inverse_factor(v,p,a):
        z=dict(v);u=dict(v)
        for _ in range(a):
            u={d:p*x for d,x in push(u,p).items()}
            z={d:z[d]+u[d] for d in divisors}
        return z
    def factor(v,p):
        z=push(v,p);return {d:v[d]-p*z[d] for d in divisors}
    z=dict(delta)
    for p,a in fac.items():z=inverse_factor(z,p,a)
    assert all(z[d]==d for d in divisors)
    inv=dict(z)
    for p in reversed(fac):inv=factor(inv,p)
    assert inv==delta
    mu=dict(delta)
    for p in fac:mu=factor(mu,p)
    assert all(mu[d]==(0 if any(a>1 for a in factors(d).values()) else d*(-1)**len(factors(d))) for d in divisors)
    return dict(address=address,divisors=divisors,incidence=[z[d] for d in divisors],
                signed=[mu[d] for d in divisors],restored=[inv[d] for d in divisors])


def normalized_order(s,q,x):
    return [(1-q)**s*y for y in G.apply(s,q,x)]


def clock_dilate(x,p):
    return [x[(n+1)//p-1] if (n+1)%p==0 else F() for n in range(len(x))]


def strided_order(s,q,x,p):
    a,tail=A.age_prior(s,q,len(x))
    z=[sum((a[j]*x[n-p*j] for j in range(n//p+1)),F()) for n in range(len(x))]
    return z


def switch_bridge(H,p,s=3,depth=1,mode="cumulative"):
    """Actual depth mask and signed Gamma/attention switch transport."""
    rows=marked_lanes(H)
    # Full force marks retained even when the observer views only a depth threshold.
    maxdepth=0;mask=[];local=[]
    for n in range(1,H+1):
        event=max((r["powers"].get(p,0) for r in rows if r["tick"]==n),default=0)
        local.append(event);maxdepth=max(maxdepth,event)
        if mode not in ("cumulative","local"):raise ValueError("mask mode")
        mask.append(F(int((maxdepth if mode=="cumulative" else event)>=depth)))
    payload=[SRC.forcing(n) for n in range(1,H+1)]
    fmax=max(map(abs,payload))
    # Native integer-birth mask should not be conflated with multiplicative index dilation.
    q=Q;gf=normalized_order(s,q,payload);gmf=normalized_order(s,q,[a*b for a,b in zip(mask,payload)])
    comm=[a*b-c for a,b,c in zip(mask,gf,gmf)]
    weights,tail=A.age_prior(s,q,H)
    direct=[sum((weights[a]*(mask[t]-mask[t-a])*payload[t-a] for a in range(t+1)),F())
            for t in range(H)]
    switch=[mask[i]-(mask[i-1] if i else F()) for i in range(H)]
    # Initial birth at i=0 does not contribute across retained pairs.
    expanded=[sum((switch[l]*sum((weights[t-j]*payload[j] for j in range(l)),F())
                   for l in range(1,t+1)),F()) for t in range(H)]
    assert comm==direct==expanded
    variation=sum(map(abs,switch[1:]))
    cap=fmax*variation*s*q/(1-q)/H
    assert sum(map(abs,comm))/H<=cap
    # Clock dilation is a separate operator proof, checked on the actual force carrier.
    assert clock_dilate(gf,p)==strided_order(s,q,clock_dilate(payload,p),p)
    # Native ACa row, using actual source upper references, not a synthetic sample.
    v=[G.V.upper_raw(n) for n in range(1,H+1)]
    t=H-1;r=A.row(v,t,s);pweight=r["p"]
    # Cemetery is EXPLICIT in the model; chosen zero mark for omitted payload.
    f=[F()]+payload;m=[F()]+mask
    increments=[m[j]-m[j-1] for j in range(1,len(m))]
    terms=[]
    for l,jump in enumerate(increments,1):
        indicator=[F(int(j>=l)) for j in range(len(m))]
        g=A.dot(pweight,indicator)
        cov=A.cross(pweight,f,indicator)
        if 0<g<1:
            high=sum(w*x for w,x,k in zip(pweight,f,indicator) if k)/g
            low=sum(w*x for w,x,k in zip(pweight,f,indicator) if not k)/(1-g)
            assert cov==g*(1-g)*(high-low)
        terms.append(jump*cov)
    response=A.cross(pweight,f,m)
    assert response==sum(terms)
    A.secant(pweight,m,F(1,3))
    return dict(H=H,p=p,s=s,depth=depth,mode=mode,local_depths=local,mask=mask,switch=switch,
                payload=payload,gamma=gf,comm=comm,switch_terms=expanded,comm_bound=cap,
                attention=r,response=response,threshold_terms=terms)


def mean(v):return sum(v,F())/len(v)


def inner(x,y):
    assert len(x)==len(y)
    return mean([a*b for a,b in zip(x,y)])


def dual_frame(tests):
    """Orthogonalize exact finite test rows, retain original dual coefficients."""
    n=len(tests[0]);k=len(tests);ones=[F(1)]*n
    basis=[]
    for i,t in enumerate(tests):
        u=list(map(F,t));c=[F(int(i==j)) for j in range(k)]
        for v,d in basis:
            coeff=inner(u,v)/inner(v,v)
            u=[x-coeff*y for x,y in zip(u,v)]
            c=[x-coeff*y for x,y in zip(c,d)]
        if inner(u,u):basis.append((u,c))
    approx=[F()]*n;c=[F()]*k
    for u,d in basis:
        coeff=inner(ones,u)/inner(u,u)
        approx=[x+coeff*y for x,y in zip(approx,u)]
        c=[x+coeff*y for x,y in zip(c,d)]
    residual=[1-x for x in approx]
    assert all(inner(residual,t)==0 for t in tests)
    assert approx==[sum(c[i]*tests[i][j] for i in range(k)) for j in range(n)]
    assert inner(residual,residual)+inner(approx,approx)==1
    return dict(rank=len(basis),coefficients=c,residual=residual,l1=mean(list(map(abs,residual))),
                l2_squared=inner(residual,residual))


def cell_partition(labels):
    cells=defaultdict(list)
    for i,c in enumerate(labels):cells[c].append(i)
    return list(cells.values())


def bridge_partition(values,labels,resolved):
    cells=cell_partition(labels);n=len(values)
    out=[];reported=F();debt=F()
    for i,ix in enumerate(cells):
        w=F(len(ix),n);mu=mean([values[j] for j in ix])
        if i in resolved:reported+=w*mu
        else:debt+=w
        out.append(dict(indices=ix,mass=w,mean=mu,status="reported" if i in resolved else "carry"))
    assert sum(x["mass"]*x["mean"] for x in out)==mean(values)
    assert abs(mean(values)-reported)<=debt # |values|<=1
    return dict(cells=out,reported=reported,debt=debt,actual=mean(values))


def bridge_controls():
    # Complete tied marginals conceal a relational signal.
    a=[F(-1),F(-1),F(1),F(1)];b=[F(-1),F(1),F(-1),F(1)]
    f=[x*y for x,y in zip(a,b)]
    assert mean(f)==0 and all(mean([f[j] for j in ix])==0 for v in (a,b) for ix in cell_partition(v))
    joint=cell_partition(list(zip(a,b)));assert all(len(c)==1 for c in joint)
    centered=dual_frame([a,b,f])
    assert centered["l1"]==centered["l2_squared"]==1
    union=dual_frame([[F(1),F(1),F(),F()],[F(),F(),F(1),F()]])
    assert union["l1"]==union["l2_squared"]==F(1,4)
    # Non-nested conditional expectation products need not commute.
    def conditional(x,labels):
        out=[F()]*len(x)
        for ix in cell_partition(labels):
            v=mean([x[j] for j in ix])
            for j in ix:out[j]=v
        return out
    x=[F(1),F(),F()]
    P=[0,0,1];Qlabels=[0,1,1]
    pq=conditional(conditional(x,Qlabels),P)
    qp=conditional(conditional(x,P),Qlabels)
    assert pq==[F(1,2),F(1,2),F()] and qp==[F(1,2),F(1,4),F(1,4)]
    # A simple CRT projection/winding alias under fractional linear transport.
    x=[F(),F(1)];y=[F(),F()]
    assert [v%1 for v in x]==[v%1 for v in y]
    assert G.apply(1,Q,x,False)[0]-G.apply(1,Q,y,False)[0]==Q
    # Two opposite heads must keep their different normalizers: synthetic exact control.
    w=[F(1,2)]*2;k=[F(1,3),F()];v=[F(1),F(-1)]
    zp=A.dot(w,[1+x for x in k]);zm=A.dot(w,[1-x for x in k])
    np=A.dot(w,[(1+x)*y for x,y in zip(k,v)])
    nm=A.dot(w,[(1-x)*y for x,y in zip(k,v)])
    response=A.dot(w,[x*y for x,y in zip(k,v)])
    assert (np-nm)/2==response and (np/zp-nm/zm)/2!=response
    return dict(centered=centered,partial_frame=union,relational=f,
                head_denominators=[zp,zm],demodulated=response,noncommuting=[pq,qp])


def crew_prior(width,q=Q):
    """Mixture of integer Gamma orders, one common age and explicit tail.
    Sum over ALL shapes at a fixed age is (1-q)/q, by the binomial series.
    """
    if width<2 or not 0<q<=F(1,16):raise ValueError("native small contraction, width>=2")
    S=int(F(width,2)*(1-q)/q)
    bank=[]
    for s in range(1,S+1):
        w,t=A.age_prior(s,q,width)
        bank.append(dict(shape=s,weights=w,tail=t))
    weights=[mean(xs) for xs in zip(*(r["weights"] for r in bank))]
    tau=mean([r["tail"] for r in bank])
    cap=(1-q)/(q*S);l2=sum(x*x for x in weights)
    assert max(weights)<=cap and l2<=cap and sum(weights)+tau==1
    assert tau<=F(2,width)/(1-q)
    return dict(width=width,q=q,shape_count=S,weights=weights,tail=tau,
                max_cap=cap,l2=l2,tail_cap=F(2,width)/(1-q),per_shape=bank)


def pi_coeff(h):
    l,u=I.SC.pi_box()
    return ((F(1,2*h*h)/u**2,F(1,2*h*h)/l**2) if h%B else (F(),F()))


def heterodyne(start,count,first_age,width,h,seed_shift=F(),crew=True):
    """Native FO accrued deck payload + independently bounded virtual tail score.
    Shared omitted-age uncertainty; two heads retain normalizers.
    """
    if first_age<0 or first_age+width>start or h==0:raise ValueError("valid age bank")
    s=max(1,round(F(width-1,2)*(1-Q)/Q))
    fleet=crew_prior(width) if crew else None
    weights,tau=(fleet["weights"],fleet["tail"]) if crew else A.age_prior(s,Q,width)
    bound=F(B*B+1,6*B*B)
    cut=start+count+10
    al,ah=SRC.tail_interval(0,cut)
    U=[F(seed_shift)]
    for j in range(1,start+count):U.append(B*U[-1]+SRC.forcing(j))
    data=[]
    for n in range(start,start+count):
        raw=[]
        for j,w in enumerate(weights):
            a=first_age+j;birth=n-a
            yl,yh=SRC.tail_interval(birth,a+10);yl*=B**a;yh*=B**a
            z=B**a*U[birth];glo=B**n*(al+seed_shift);ghi=B**n*(ah+seed_shift)
            assert max(z+yl,glo)<=min(z+yh,ghi)
            mid=(yl+yh)/2;rad=(yh-yl)/2
            k=I.kernel(mid);lip=(1+Q)*rad
            kb=(max(-bound,k-lip),min(bound,k+lip))
            raw.append(dict(age=a,birth=birth,deck=z,winding=z-z%1,virtual=[yl,yh],
                      score=kb,phase=I.unit(h*z),weight=w))
        unweighted=I.sum_boxes([D.scale(r["phase"],r["weight"]) for r in raw])
        signed=I.sum_boxes([D.scale(r["phase"],(r["weight"]*r["score"][0],
                                              r["weight"]*r["score"][1])) for r in raw])
        heads=[]
        for sign in (1,-1):
            weighted=[]
            for r in raw:
                l,u=r["score"];a,b=sorted((1+sign*l,1+sign*u))
                weighted.append((r,(r["weight"]*a,r["weight"]*b)))
            numerator=I.sum_boxes([D.scale(r["phase"],w) for r,w in weighted])
            zl=sum(w[0] for _,w in weighted);zu=sum(w[1] for _,w in weighted)
            zl+=(1-bound)*tau;zu+=(1+bound)*tau
            completed=D.pad(numerator,(1+bound)*tau)
            heads.append(dict(sign=sign,known_num=numerator,complete_num=completed,
                              Z=[zl,zu],report=D.scale(completed,(1/zu,1/zl))))
        via_heads=D.scale(D.sub(heads[0]["known_num"],heads[1]["known_num"]),F(1,2))
        joined=D.intersect(signed,via_heads)
        # The shared missing term is no larger than bound*tau, not two independent tails.
        completed=D.pad(joined,bound*tau)
        target=D.pad(I.unit(h*(glo+ghi)/2),7*abs(h)*(ghi-glo)/2)
        c=pi_coeff(h);predict=D.scale(target,c)
        data.append(dict(n=n,ages=raw,heads=heads,signed_known=joined,
                         signed_completed=completed,unweighted=D.pad(unweighted,tau),
                         target=target,coefficient=c,error=D.sub(completed,predict)))
    return dict(start=start,count=count,first_age=first_age,width=width,h=h,
                shift=F(seed_shift),shape=s,crew=fleet,weights=weights,tail=tau,source=[al,ah],
                rows=data,means={k:D.avg([r[k] for r in data]) for k in
                                  ("signed_known","signed_completed","unweighted","target","error")})


def all_prime_sew(H):
    """Full literal rational prefix journal, not an independent CRT distribution."""
    rows=marked_lanes(H);out=[]
    primes=sorted(set(p for r in rows for p in r["powers"]))
    for n in range(1,H+1):
        active=[r for r in rows if r["tick"]<=n]
        raw=SRC.lifted_orbit(n)
        byp={p:sum((B**(n-r["tick"])*r["primary"].get(p,F()) for r in active),F())
             for p in primes}
        integers=sum((B**(n-r["tick"])*r["integer"] for r in active),F())
        assert raw==sum(byp.values())+integers
        prim={p:y%1 for p,y in byp.items()}
        assert all(x==G.DG.project_primary(raw,p) for p,x in prim.items())
        wraps={p:byp[p]-prim[p] for p in primes}
        assert all(x.denominator==1 for x in wraps.values())
        assert raw==sum(prim.values())+sum(wraps.values())+integers
        out.append(dict(n=n,raw=raw,unreduced=byp,primary=prim,
                        wraps=wraps,lane_integer=integers))
    return dict(H=H,rows=rows,prefix=out)


def native_frame(H,primes=(3,5,11)):
    """Declared coarse observer partition; finite diagnostic, not Weyl proof."""
    source=all_prime_sew(H)
    labels=[tuple(x["primary"].get(p,F()) != 0 for p in primes) for x in source["prefix"]]
    f=[2*(x["raw"]%1)-1 for x in source["prefix"]]
    tests=[]
    for p in primes:
        v=[F(int(x["primary"].get(p,F())!=0)) for x in source["prefix"]]
        tests.append([x-mean(v) for x in v])
    centered=dual_frame(tests)
    assert centered["l1"]==1
    cells=cell_partition(labels);resolved=list(range(max(1,len(cells)-1)))
    pol=bridge_partition(f,labels,resolved)
    masks=[[F(int(i in cells[j])) for i in range(H)] for j in resolved]
    dual=dual_frame(masks)
    assert dual["l1"]==pol["debt"]==dual["l2_squared"]
    return dict(H=H,primes=primes,labels=labels,payload=f,
                centered=centered,partial=dual,partition=pol)


def origin_mutation(start,count,first_age,width,h,primes=(2,3,5,7,11)):
    """DGm-style finite one-source shift; forbidden alternative, not a new BBP seed."""
    l,u=SRC.tail_interval(0,start+count+10);m=prod(primes)
    denom=m*(1000*B**(start+count)+1)+1
    delta=F(round(-(l+u)*denom/2),denom)
    assert delta!=0 and all(delta.denominator%p for p in primes)
    cap=B**(start+count-1)*max(abs(l+delta),abs(u+delta))
    assert cap<F(1,1000)
    a=heterodyne(start,count,first_age,width,h)
    b=heterodyne(start,count,first_age,width,h,delta)
    for row,mut in zip(a["rows"],b["rows"]):
        for x,y in zip(row["ages"],mut["ages"]):
            assert x["virtual"]==y["virtual"] and x["score"]==y["score"]
            assert y["deck"]-x["deck"]==B**row["n"]*delta
            assert all(G.DG.project_primary(x["deck"],p)==G.DG.project_primary(y["deck"],p)
                       for p in primes)
    return dict(delta=delta,selected_turn_cap=cap,primes=primes,native=a,mutant=b)
