"""Native 2/3-adic Gamma charts; finite source, no Q3 infinite BBP sum."""
from fractions import Fraction as Q
from math import comb, prod
from functools import lru_cache
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("reciprocity_ds",HERE.parent/"principia_distributionis_selectivae/distribution.py")
DS=importlib.util.module_from_spec(sp);sp.loader.exec_module(DS)
E,DG,V,C,B=DS.E,DS.DG,DS.V,DS.C,DS.B
POLES=(0,3,4,5,8,11,12,13)
COEFF=(137280,115432,36657,5464,381,10) # ascending P

def val(x,p):
    x=Q(x)
    if not x:raise ValueError("valuation infinity")
    def vi(n):
        v=0
        while n%p==0:n//=p;v+=1
        return v
    return vi(abs(x.numerator))-vi(x.denominator)

def horner(co,x):
    s=0
    for a in reversed(co):s=s*x+a
    return s

def P(a):return horner(COEFF,a)
def den(a):return prod(a+d for d in POLES)

def chart_coeff(c):
    if c not in (0,1,2):raise ValueError("residue chart")
    scale=3 if c==0 else 9
    z=[0]+[3**k*sum(COEFF[i]*comb(i,k)*c**(i-k) for i in range(k,len(COEFF))) for k in range(1,len(COEFF))]
    assert all(v%scale==0 for v in z)
    return tuple(v//scale for v in z)

def chart(c,z):return horner(chart_coeff(c),z)
def derivative(c,z):return horner(tuple(i*v for i,v in enumerate(chart_coeff(c)))[1:],z)

def lift_root(f,prime,n,target=0):
    if n<1:raise ValueError("positive precision")
    x=0;q=1
    for _ in range(n):
        xs=[x+q*d for d in range(prime) if (f(x+q*d)-target)%(q*prime)==0]
        if len(xs)!=1:raise ValueError("not an isometric coordinate")
        x=xs[0];q*=prime
    return x

@lru_cache(None)
def root(n):
    # Unique a in 3Z3; P(3z)/3 is globally isometric.
    if n<1:raise ValueError("positive precision")
    if n==1:return 0
    return 3*lift_root(lambda z:P(3*z)//3,3,n-1)

@lru_cache(None)
def critical(c,n):
    if c not in (1,2):raise ValueError("quadratic chart")
    return lift_root(lambda z:derivative(c,z),3,n)

def fold(c,z,n):
    """Exact mod 3^n Morse coordinate of the quadratic polynomial chart.
    Center precision >= n, H from binomial Taylor beyond linear.
    """
    q=3**n;alpha=critical(c,n)
    cf=chart_coeff(c);lam=1 if c==1 else -1
    H=sum(sum(cf[i]*comb(i,k)*alpha**(i-k) for i in range(k,len(cf)))*(z-alpha)**(k-2)
          for k in range(2,len(cf)))
    # unit square root congruent to 1, not arbitrary sign
    unit=lam*H%q
    assert unit%3==1
    # ordinary digit lift on 1+3Z_3
    t=1;m=3
    for _ in range(1,n):
        cand=[t+m*k for k in range(3) if ((t+m*k)**2-unit)%(3*m)==0]
        assert len(cand)==1
        t=cand[0];m*=3
    w=(z-alpha)*t%q
    assert (chart(c,z)-chart(c,alpha)-lam*w*w)%q==0
    return w

def chart_census(c,n,h=1):
    """Exhaustive finite chart counts and exact squared character norm certificate."""
    q=3**n
    if q>3**7:raise ValueError("finite census cap")
    ys=[chart(c,z)%q for z in range(q)]
    if c==0:assert len(set(ys))==q
    else:
        ws=[fold(c,z,n) for z in range(q)]
        assert len(set(ws))==q
    counts=[0]*q
    for y in ys:counts[y]+=1
    # Character sums: use exact cyclotomic reduction of S and |S|² via autocorrelation.
    # Strip h's 3-primary factor; multiplier otherwise arbitrary.
    exps=[(h*y)%q for y in ys];amp=[0]*q
    for u in exps:amp[u]+=1
    # For n<=7 direct sparse convolution with integer multiplicities.
    nz=[(i,v) for i,v in enumerate(amp) if v]
    auto=[0]*q
    for i,v in nz:
        for j,w in nz:auto[(i-j)%q]+=v*w
    m=q//3;reduced=[auto[i]-auto[i+2*m] for i in range(m)]+[auto[i+m]-auto[i+2*m] for i in range(m)]
    if h%q==0:expected=q*q
    elif c==0:expected=0
    else:expected=q*3**val(h,3)
    assert reduced==[expected]+[0]*(2*m-1)
    return dict(c=c,n=n,h=h,largest_fiber=max(counts),squared_character_abs=expected,counts=counts)

def force(j):
    a=8*j+1;g=DG.S.gamma_force(j)
    assert g==Q(8*P(a),5*den(a))
    return g

def force_chart(j):
    a=8*j+1;g=force(j)
    vp=val(P(a),3);poles=[val(a+d,3) for d in POLES]
    assert val(g,3)==vp-sum(poles)
    v=val(g,3)
    # Root congruence and pole tail cover all deep precision.
    assert (v>=0)==(a%3**5==root(5))
    if v>=0:assert a%3**(v+5)==root(v+5) and a%3**(v+6)!=root(v+6)
    if v<=-4:assert max(poles)==-v-1
    else:assert max(poles)<=2
    return dict(J=j,a=a,force=g,numerator=P(a),denominator=den(a),valuation=v,
                numerator_v=vp,pole_depths=poles,lanes=DG.S.gamma_lanes(j))

def progression_count(start,L,x,q):
    if L<0 or q<1:raise ValueError("range")
    return (start+L-1-x)//q-(start-1-x)//q

def crt(a,m,b,n):
    if m==1:return b%n
    if n==1:return a%m
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)

def event_classes(kind,depth):
    if kind=="integral":
        if depth<0:raise ValueError("nonnegative depth")
        q=3**(depth+5);aa=[root(depth+5)]
    elif kind=="pole":
        if depth<4:raise ValueError("deep negative valuation >=4")
        q=3**(depth-1);aa=[-d%q for d in POLES]
    else:raise ValueError("event")
    return q,sorted((a-1)*pow(8,-1,q)%q for a in aa)

def cross_lag(c,z,r):
    if c not in (0,1,2) or r<1:raise ValueError("chart/lag")
    a=c+3*z;c1=(c+8*r)%3
    if (c==0)==(c1==0):raise ValueError("lag must cross linear chart")
    t=P(a+8*r)-P(a)
    assert t%3==0
    return t//3

def lag_for(c):return 2 if c==2 else 1

def mixed_address(j,n,m):
    if min(n,m)<1:raise ValueError("positive precisions")
    a=8*j+1;c=a%3;z=(a-c)//3;r=lag_for(c)
    u=DG.lag_coordinate(j,r,n);t=cross_lag(c,z,r)%3**m
    return dict(J=j,c=c,r=r,dyadic=u,ternary=t,n=n,m=m)

def native_mixed_audit(j,n,m):
    x=mixed_address(j,n,m);r=x["r"];shift=3+val(r,2)
    if 4*j<n+shift:raise ValueError("dyadic history not mature at requested resolution")
    direct=Q(V.upper_raw(j+r)-V.upper_raw(j)-4*r*r,8*r)
    assert V.resid(direct,2**n)==x["dyadic"]
    x["actual_normalized_lag"]=direct
    x["signed_local_forces"]=[force_chart(j),force_chart(j+r)]
    return x

def mixed_inverse(c,u,t,n,m):
    r=lag_for(c)
    j2=lift_root(lambda j:DG.lag_coordinate(j,r,n),2,n,u)
    z=lift_root(lambda z:cross_lag(c,z,r),3,m,t)
    q=3**(m+1);j3=(c+3*z-1)*pow(8,-1,q)%q
    return crt(j2,2**n,j3,q)

def mixed_census(n,m):
    N=2**n*3**(m+1)
    if N>10000:raise ValueError("finite census cap")
    seen=set()
    for j in range(N):
        x=mixed_address(j,n,m)
        key=(x["c"],x["dyadic"],x["ternary"])
        assert key not in seen;seen.add(key)
    assert len(seen)==N
    return dict(n=n,m=m,period=N,per_chart=N//3,bijective=True)

def joint_events(start,L,r,n,u,kind,depth):
    j2=lift_root(lambda j:DG.lag_coordinate(j,r,n),2,n,u)
    q,classes=event_classes(kind,depth)
    period=2**n*q
    js=[crt(j2,2**n,k,q) for k in classes]
    count=sum(progression_count(start,L,j,period) for j in js)
    return dict(start=start,L=L,r=r,n=n,u=u,kind=kind,depth=depth,period=period,
                classes=js,count=count,expected=Q(L*len(js),period),absolute_error_bound=len(js))

def geom(n):return (B**n-1)//(B-1)

def geometric_check(n,m):
    if n==m:raise ValueError("distinct")
    u=geom(n)-geom(m)
    assert val(u,2)==4*min(n,m) and val(u,3)==val(n-m,3)
    return dict(n=n,m=m,difference=u,v2=val(u,2),v3=val(u,3))

def scaled_residue(x,e,p=3):
    q=p**e;z=p**e*Q(x)
    if z.denominator%p==0:raise ValueError("insufficient scaling")
    return V.resid(z,q) if q>1 else 0

def ternary_rail(J,s=0,k=1):
    """Actual 3-primary generator via a modular original source recurrence.
    No direct real upper or selected rational reference evaluated.
    """
    L,PJ,M=E.odd_lattice(J);e=val(M,3);q=3**e
    u=0;terms=[]
    for n in range(1,J+1):
        r=scaled_residue(V.S.D.forcing(n),e)
        u=(B*u+r)%q;terms.append(dict(tick=n,residue=r,accumulated=u))
    correction=scaled_residue(V.S.D.forcing(J+1)/15,e)
    u=(u+correction)%q
    x=u*pow(B,-J,q)*(B**k-1)*(B-1)*pow(B,s,q)%q if q>1 else 0
    return dict(J=J,e=e,modulus=q,scaled_upper=u,component=Q(x,q),
                upper_component=Q(u*pow(B,-J,q)%q,q) if q>1 else Q(),
                residual=M//q,L=L,protected=PJ,scaled_history=terms,scaled_upper_correction=correction)

def refined_row(s,k,j,a=0,edges=None):
    J=V.C.critical((B**k-1)*B**(s+j));r=E.rails(s,k,J);t=ternary_rail(J,s,k);z=E.screen(s,k,j,J)
    if edges is None:edges=j-a
    if not 0<=a<a+edges<=j:raise ValueError("invalid real screen window")
    base=(r["base"]+t["component"])%1
    old=E.decode(r["base"],r["M"],z["centers"][a:a+edges+1],z["radii"][a:a+edges+1],a,j)
    new=E.decode(base,t["residual"],z["centers"][a:a+edges+1],z["radii"][a:a+edges+1],a,j)
    raw=(B**k-1)*(B-1)*B**s*V.upper(J)
    assert DG.project_primary(raw,3)==t["component"]
    assert DG.project_primary(V.upper(J),3)==t["upper_component"]
    assert (t["residual"]*(raw-base)).denominator==1
    if new["status"]=="unique":assert new["selected"]==raw%1
    if old["status"]=="unique":assert old["selected"]==raw%1
    # Winding and full source lanes retained separately.
    c=(B**k-1)*(B-1)*B**s*z["center"];e=(B**k-1)*(B-1)*B**s*z["radius"]
    from math import ceil,floor
    if new["status"]=="unique":
        new["winding_range"]=[ceil(c-e-new["selected"]),floor(c+e-new["selected"])]
    lanes=[]
    for off,w in V.S.P.LANES:
        lo,hi=V.S.P.lane_box(0,z["K"],off,w)
        p=sum((Q(w,8*n+off+1)/B**(n+1) for n in range(z["K"])),Q())
        lanes.append(dict(offset=off,weight=w,partial=p,future=[lo-p,hi-p]))
    return dict(s=s,k=k,j=j,J=J,a=a,edges=edges,binary_and_packet=r,ternary=t,screen=z,
                old=old,new=new,raw_audit=raw,signed_lane_remainders=lanes)

def birth(a):
    if a<1:raise ValueError("positive birth depth")
    N=(3**a+7)//8 if a%2==0 else (3**a+1)//4
    J=N-1
    r=V.S.D.forcing(N);v=V.upper_raw(J)
    assert val(r,3)==-a and V.resid(3**a*r,3)==1
    assert val(v,3)==-a-1 and V.resid(3**(a+1)*v,3)==2
    now=V.upper_raw(N)
    if a>=3:assert val(now,3)==-a and V.resid(3**a*now,3)==1
    return dict(a=a,first_raw_tick=N,first_upper_cut=J,force=r,upper=v,upper_next=now,
                upper_depth=-val(v,3),next_depth=-val(now,3))

def phase_depth(J,s,k,j,i):
    raw=V.upper(J);d=max(0,-val(raw,3));q=(B**k-1)*(B**(s+j)-B**(s+i))
    expected=max(0,d-2-val(k,3)-val(j-i,3))
    actual=max(0,-val(q*raw,3))
    assert expected==actual
    return dict(J=J,s=s,k=k,i=i,j=j,reference_depth=d,primary_depth=actual,component=DG.project_primary(q*raw,3))

def finite_memory(J,r):
    v=V.upper_raw(J);w=V.upper_raw(J+r);gs=[force(t) for t in range(J,J+r)]
    E3=max([0,-val(v,3),-val(w,3)]+[-val(g,3) for g in gs])
    block=sum((B**(r-1-i)*g for i,g in enumerate(gs)),Q())
    assert w==B**r*v-block
    return dict(J=J,r=r,initial=v,terminal=w,forces=gs,block=block,scale=E3,
                signed_lanes=[DG.S.gamma_lanes(t) for t in range(J,J+r)],
                scaled_initial=3**E3*v,scaled_terminal=3**E3*w,
                perturbation_v2_gain=4*r,perturbation_v3_gain=0)

def chars(p):
    g=0 if p%2==0 else (1 if p%4==1 else -1)
    e=0 if p%3==0 else (1 if p%3==1 else -1)
    return 1,g,e,g*e

def poly_mul(xs,ys):
    out=[0]*(len(xs)+len(ys)-1)
    for i,x in enumerate(xs):
        for j,y in enumerate(ys):out[i+j]+=x*y
    return out

def euler_factor(p):
    cs=chars(p);out=[1]
    for c in cs:out=poly_mul(out,[1,-c] if c else [1])
    expect=[1,0,-1] if p in (2,3) else ([1,-4,6,-4,1] if p%12==1 else [1,0,-2,0,1])
    assert out==expect
    return dict(p=p,characters=cs,denominator_polynomial=out)

def zeta_packet(J,r=0):
    bins={c:[] for c in (1,5,7,11)}
    for z in DG.prime_packet(J,r):
        p=z["p"];_,g,e,ge=chars(p);rho=DS.birth_residue(z)
        assert 16*rho%p==(1+3*g)%p
        bins[p%12].append(dict(**z,characters=(g,e,ge),signed_weight=(1+3*g)//2))
    signed=[sum((Q(z["signed_weight"]*w,z["p"]) for xs in bins.values() for z in xs
                 for w in [1 if k==0 else z["characters"][k-1]]),Q()) for k in range(4)]
    return dict(J=J,r=r,bins=bins,products={c:prod(z["p"] for z in xs) for c,xs in bins.items()},
                reciprocal_character_sums=signed,local_euler=[euler_factor(p) for p in DG.primes_to(30)])

def norm_counts(N):
    """Independent Gaussian/Eisenstein lattice enumeration and divisor formula."""
    if N<1:raise ValueError("positive bound")
    from math import isqrt
    gs=[0]*(N+1);es=[0]*(N+1);lim=isqrt(2*N)+1
    for a in range(-lim,lim+1):
        for b in range(-lim,lim+1):
            g=a*a+b*b;e=a*a-a*b+b*b
            if 0<g<=N:gs[g]+=1
            if 0<e<=N:es[e]+=1
    for n in range(1,N+1):
        divs=[d for d in range(1,n+1) if n%d==0]
        assert gs[n]==4*sum(chars(d)[1] for d in divs)
        assert es[n]==6*sum(chars(d)[2] for d in divs)
    return dict(N=N,gaussian=gs,eisenstein=es)

def refined_fiber_control(s,k,j,margin=4):
    """Quarantined wrong residual index retaining BOTH local primary rails."""
    x=refined_row(s,k,j);r=x["binary_and_packet"];t=x["ternary"];M=t["residual"]
    if M<2:raise ValueError("trivial fiber")
    base=(r["base"]+t["component"])%1
    i=round(-base*M)%M;z=(base+Q(i,M))%1;actual=x["raw_audit"]%1
    if z==actual:i=(i+1)%M;z=(base+Q(i,M))%1
    a=z-round(z)
    assert z!=actual and abs(a)<=Q(3,2*M)
    assert DG.project_primary(z,2)==r["dyadic"] and DG.project_primary(z,3)==t["component"]
    assert all(DG.project_primary(z,p["p"])==p["component"] for p in r["marks"])
    ell=0
    while ell<j and B**(ell+margin)<=M:ell+=1
    center=Q(B**j,B-1)*a%1;radius=Q(3,2*(B-1)*B**margin)
    for k0 in range(ell):assert E.circ((B**j-B**k0)//(B-1)*z-center)<=radius
    scr=x["screen"]
    rejected=[k0 for k0 in range(j+1) if E.circ((B**j-B**k0)//(B-1)*z-scr["centers"][k0])>scr["radii"][k0]]
    assert rejected if x["new"]["status"]=="unique" else True
    return dict(j=j,J=x["J"],residual=M,candidate=z,actual=actual,clustered=ell,
                center=center,radius=radius,rejected=rejected,ternary=t["component"])
