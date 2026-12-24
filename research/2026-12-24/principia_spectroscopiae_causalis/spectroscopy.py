"""Selected Aphex, native Gamma inversion, return torsion and winding debt.

Rational exact receipts. Uniform hypothesis-interval averaging is a declared
diagnostic, NOT a probability law of the actual native completion.
"""
from fractions import Fraction as Q
from math import floor, ceil, gcd, isqrt, factorial
from pathlib import Path
from functools import lru_cache
import importlib.util

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("spectro_sa",HERE.parent/"principia_synchroniae_arithmeticae/synchrony.py")
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
B=S.B
K0=S.N.cap(B)
L=Q(B-1,B)

@lru_cache(None)
def mass(n,k):
    S.nat(n);S.nat(k,1)
    x=S.P.weighted_mellin(n,k,1)
    assert x==(S.D.forcing(n+1)-S.D.forcing(n+k+1))/B
    assert x==S.RG.rectangle(n,k,1)["mass"]>0
    a=8*n+1
    assert Q(15*k,(a+5+8*k)**3)<=x<=Q(15*k,a**3)
    return x

def reconstruct(J):
    """Fixed k=g=1 complete marked mass chain plus literal terminal anchor."""
    S.nat(J,1)
    lanes=[]
    for d,c in S.P.LANES:
        a=Q(c,8*J+d+1)
        rows=[Q(c,B)*(Q(1,8*n+d+1)-Q(1,8*(n+1)+d+1)) for n in range(J)]
        r=a
        rev=[]
        for value in reversed(rows):
            r+=B*value;rev.append(r)
        forces=rev[::-1]
        assert forces==[Q(c,8*n+d+1) for n in range(J)]
        lanes.append(dict(offset=d,weight=c,anchor=a,mass_rows=rows,reconstructed=forces,
                          accrued=sum((v/B**(i+1) for i,v in enumerate(forces)),Q())))
    r=[sum((x["reconstructed"][n] for x in lanes),Q()) for n in range(J)]
    for n in range(J):
        assert sum((x["mass_rows"][n] for x in lanes),Q())==mass(n,1)
        assert r[n]==S.D.forcing(n+1)
    A=sum((x["accrued"] for x in lanes),Q())
    eps=sum((x["anchor"] for x in lanes),Q())/((B-1)*B**J)
    assert (A,eps)==S.bounded_source(J)
    return dict(J=J,marked=lanes,forces=r,A=A,unknown=[Q(),eps])

def lag_tail(n,k,depth):
    """Canonical lag T_(n+k)-T_n via future native Gamma masses."""
    S.nat(n);S.nat(k,1);S.nat(depth,1)
    rows=[mass(n+j,k) for j in range(depth)]
    p=-sum((v/B**j for j,v in enumerate(rows)),Q())
    eps=mass(n+depth,k)*Q(B,B-1)/B**depth
    lane_rows=[]
    for d,c in S.P.LANES:
        v=[Q(c,B)*(Q(1,8*(n+j)+d+1)-Q(1,8*(n+j+k)+d+1)) for j in range(depth+1)]
        partial=-sum((v[j]/B**j for j in range(depth)),Q())
        rem=-v[-1]*Q(B,B-1)/B**depth
        lane_rows.append(dict(offset=d,weight=c,rows=v[:-1],next=v[-1],
                              tail_center=partial,tail_box=sorted([partial,partial+rem])))
    assert sum((v["tail_center"] for v in lane_rows),Q())==p
    assert -Q(B,B-1)*rows[0]<=p-eps<=p<0
    return dict(n=n,k=k,depth=depth,mass_rows=rows,next_mass=mass(n+depth,k),
                tail_center=p,tail_box=[p-eps,p],lanes=lane_rows)

def kernel(x):
    return S.C.B2(x)-S.C.B2(B*x)/B**2

def b3(x):
    t=x%1
    return t*(t-1)*(t-Q(1,2))

def primitive(x):
    return (b3(x)-b3(B*x)/B**3)/3

def pair_average(q,a,width):
    if type(q) is not int or q<=0 or width<=0:raise ValueError("positive degree and interval")
    x,y=q*a,q*(a+width)
    z=(primitive(y)-primitive(x))/(q*width)
    assert abs(z)<=K0
    return dict(q=q,lower=x,upper=y,winding=floor(y)-floor(x),
                lower_fraction=x%1,upper_fraction=y%1,average=z)

def wall_count(x,y):
    """Strict interior folds on a lifted interval with x<=y."""
    if x>y:raise ValueError("ordered interval")
    return max(0,ceil(B*y)-floor(B*x)-1)

def wall_points(x,y):
    return [Q(j,B) for j in range(floor(B*x)+1,ceil(B*y))]

def integral_independent(q,a,width,limit=4096):
    x,y=q*a,q*(a+width)
    if wall_count(x,y)>limit:raise ValueError("unresolved fold enumeration, keep primitive route")
    knots=[x]+wall_points(x,y)+[y]
    return sum(((v-u)*(kernel(u)+kernel(v))/2 for u,v in zip(knots,knots[1:])),Q())/(y-x)

def winding_chart(a,width,start,N,k,near=2,limit=10000):
    """Exact interval-averaged and interval-swept selected Aphex, with signed debt."""
    a,width=Q(a),Q(width)
    S.nat(start);S.nat(N,1);S.nat(k,1);S.nat(near)
    if width<=0:raise ValueError("nonzero diagnostic aperture")
    m=B**k-1
    pairs=[];knots={a,a+width};enumerated=0;complete=True
    inv_sum=Q()
    for i in range(N):
        for j in range(i+1,N):
            q=m*B**(start+i)*(B**(j-i)-1)
            r=pair_average(q,a,width)
            wc=wall_count(r["lower"],r["upper"])
            if wc<=32:
                assert r["average"]==integral_independent(q,a,width,32)
            if complete and enumerated+wc<=limit:
                knots.update(w/q for w in wall_points(r["lower"],r["upper"]))
                enumerated+=wc
            else:
                complete=False
            r.update(i=i,j=j,gap=j-i,fold_count=wc,selected_center=kernel(q*a),
                     center_defect=kernel(q*a)-r["average"],
                     local_debt_bound=min(Q(1,4),L*q*width))
            pairs.append(r);inv_sum+=Q(1,q)
    assert len({p["q"] for p in pairs})==len(pairs)
    assert inv_sum<=Q(B**2,m*B**start*(B-1)**3)
    factor=Q(2,N*N)
    mean=K0/N+factor*sum((r["average"] for r in pairs),Q())
    center=K0/N+factor*sum((r["selected_center"] for r in pairs),Q())
    assert center==S.aphex([m*B**(start+i)*a for i in range(N)])
    cap=min(K0,K0/N+Q(B**3+1,B**3)*Q(B**2,m*B**start*(B-1)**3)/(6*N*N*width))
    assert 0<=mean<=cap
    nearD=factor*sum((r["center_defect"] for r in pairs if r["gap"]<=near),Q())
    farD=factor*sum((r["center_defect"] for r in pairs if r["gap"]>near),Q())
    near_cap=Q(near,2*N)
    assert abs(nearD)<=near_cap
    assert center==mean+nearD+farD
    debt_cap=factor*sum((r["local_debt_bound"] for r in pairs),Q())
    if complete:
        vals=[(x,K0/N+factor*sum((kernel(r["q"]*x) for r in pairs),Q())) for x in sorted(knots)]
        lo=min(v for x,v in vals);hi=max(v for x,v in vals)
        # Continuous piecewise affine interpolation: exact interval extrema.
        integral=sum(((y-x)*(u+v)/2 for (x,u),(y,v) in zip(vals,vals[1:])),Q())/width
        assert integral==mean
    else:
        vals=[];lo=max(Q(),mean-debt_cap);hi=min(K0,mean+debt_cap)
    assert lo<=center<=hi and lo<=mean<=hi
    return dict(a=a,width=width,start=start,N=N,k=k,near=near,m=m,
                pairs=pairs,reciprocal_sum=inv_sum,mean=mean,mean_cap=cap,
                centered_selected=center,near_defect=nearD,far_defect=farD,
                near_cap=near_cap,all_debt_cap=debt_cap,
                selected_range=[lo,hi],exact_range=complete,
                sweep_vertices=vals,folds_total=sum(r["fold_count"] for r in pairs))

def native_winding(J,start,N,k,near=2,limit=10000):
    source=reconstruct(J)
    a,width=source["A"],source["unknown"][1]
    r=winding_chart(a,width,start,N,k,near,limit)
    if start+N-1+k<=J:
        assert all(p["upper"]-p["lower"]<1 for p in r["pairs"])
        # Less than one turn of length does not rule out crossing an integer.
    return dict(source=source,chart=r,scaled_aperture=B**start*width)

def raw_transfer(start,N,k,J,depth):
    """Actual selected finite center plus Gamma-tail cross-check and paid correction."""
    S.nat(start);S.nat(N,1);S.nat(k,1);S.nat(J,start+N-1+k)
    A,eps=S.bounded_source(J)
    m=B**k-1
    raw=[];center=[];tail=[]
    for n in range(start,start+N):
        u=S.D.lifted_orbit(n+k)-S.D.lifted_orbit(n)
        x=m*B**n*A
        g=lag_tail(n,k,depth)
        box=[x-u,x-u+m*B**n*eps]
        assert max(box[0],g["tail_box"][0])<=min(box[1],g["tail_box"][1])
        raw.append(u);center.append(x);tail.append(dict(gamma=g,shared_box=box,
                                                        coefficient=m*B**n))
    T0=S.aphex(raw);T1=S.aphex(center)
    local=2*L*Q(B,B-1)*sum((mass(n,k) for n in range(start,start+N)),Q())/N
    telescoping=2*L*k*S.D.source_tail_budget(start)/N
    lower=max(Q(),T0-min(local,telescoping))
    upper=min(K0,T0+min(local,telescoping))
    # This range covers the true selected energy, not necessarily its center.
    uncertainty=2*L*m*eps*sum((B**n for n in range(start,start+N)),Q())/N
    assert max(lower,T1-uncertainty)<=min(upper,T1+uncertainty)
    return dict(start=start,N=N,k=k,J=J,raw=raw,completed_centers=center,
                source_unknown=[Q(),eps],tail_rows=tail,raw_energy=T0,center_energy=T1,
                actual_energy_range=[max(lower,T1-uncertainty),min(upper,T1+uncertainty)],
                gamma_transport_bound=local,telescoping_bound=telescoping,
                center_error=uncertainty)

def topology(k):
    S.nat(k,1);m=B**k-1
    # Cellular d_2: Z -> Z^2; d_1=0. Smith nonzero invariant is m.
    assert gcd(B,m)==1
    return dict(k=k,m=m,chain_boundary=[1-B**k,0],smith=gcd(B**k-1,0),
                H0_rank=1,H1_free_rank=1,H1_torsion=m,H2_rank=0,
                radix_inverse_mod_m=pow(B,-1,m) if m>1 else 0)

def torsion_energy(z,k):
    """Exact pair-kernel proof of the finite cover conditional expectation."""
    m=topology(k)["m"];z=list(map(Q,z))
    if not z:raise ValueError("nonempty")
    retained=S.green([m*x for x in z])/m**2
    total=S.green(z)
    complement=total-retained
    assert 0<=retained<=total and complement>=0
    # Independent fiber-average route, small m only: average one translate per
    # pair rather than double averaging all m^2 translates.
    if m<=255:
        r=sum((S.C.B2(x-y+Q(j,m)) for x in z for y in z for j in range(m)),Q())/(len(z)**2*m)
        assert r==retained
    return dict(k=k,m=m,green=total,retained=retained,complement=complement)

def primitive_label(h):
    if type(h) is not int or not h:raise ValueError("nonzero signed integer")
    v=0
    while h%B==0:h//=B;v+=1
    return h,v

def sqrt_upper(q,places=12):
    q=Q(q)
    if q<0:raise ValueError("nonnegative")
    scale=10**places
    r=isqrt(q.numerator*scale**2//q.denominator)
    if Q(r*r,scale**2)<q:r+=1
    return Q(r,scale)

def lift_bound(T,N,k,h,R):
    """Quantitative selected Fourier lift via return torsion and radix shifts.
    pi<4 gives a purely rational upper bound; sqrt rounded upward.
    """
    T=Q(T);S.nat(N,1);S.nat(k,1);S.nat(R,1)
    if not 0<=T<=K0:raise ValueError("Aphex energy domain")
    u,v=primitive_label(h);m=B**k-1
    rows=[];sc=Q()
    for d in range(1,R):
        ell=u*(B**(k*d)-1)//m
        assert ell*m==u*(B**(k*d)-1) and ell%B!=0
        cap=min(Q(1),4*abs(ell)*sqrt_upper(T))
        sc+=(R-d)*cap
        rows.append(dict(d=d,primitive_lag_harmonic=ell,multiplicity=R-d,character_cap=cap))
    err=Q(2*k*(R-1)*(R-2),3*N*R)
    rad=Q(1,R)+2*sc/R**2+err
    edge=Q(2*v+k*(R-1),N)
    return dict(T=T,N=N,k=k,h=h,u=u,v=v,R=R,m=m,rows=rows,
                shift_error=edge,variance_shift_error=err,radicand=rad,
                character_bound=min(Q(1),edge+sqrt_upper(rad)))

def polynomial_control(J):
    """Monic orthogonal perturbation of the positive source density P(t).
    Preserves the first J source moments per lane if assigned to the +4 lane.
    Exact rational Gram solve, no numerical inverse.
    """
    S.nat(J,1)
    def moment(n):return S.D.forcing(n+1)
    a=[[moment(i+j) for j in range(J)]+[-moment(i+J)] for i in range(J)]
    for i in range(J):
        z=next(j for j in range(i,J) if a[j][i]);a[i],a[z]=a[z],a[i]
        p=a[i][i];a[i]=[v/p for v in a[i]]
        for j in range(J):
            if j!=i:
                p=a[j][i];a[j]=[x-p*y for x,y in zip(a[j],a[i])]
    c=[row[-1] for row in a]+[Q(1)]
    assert all(not sum((v*moment(i+j) for j,v in enumerate(c)),Q()) for i in range(J))
    norm=sum((x*y*moment(i+j) for i,x in enumerate(c) for j,y in enumerate(c)),Q())
    val=sum((v*B**i for i,v in enumerate(c)),Q())
    assert norm>0 and val!=0
    # q(16) * integral P*q/(16-y) = integral P*q^2/(16-y)>0
    cap=Q(1,2)/sum(map(abs,c),Q())
    return dict(J=J,coefficients=c,orthogonal_norm=norm,q16=val,
                completion_variation_abs_lower=norm/(B*abs(val)),
                allowed_parameter=[-cap,cap])

# Diagonal address: actual Gamma-reconstructed source aperture, not a free
# selection map. J=0 is the initial null-accrual cut.
@lru_cache(None)
def aperture(J):
    S.nat(J)
    A=S.D.tail_interval(0,J)[0]
    width=S.D.source_tail_budget(J)/B**J
    if J:
        assert (A,width)==S.bounded_source(J)
    return A,width

def critical(q):
    """Unique J with q*delta_J >= 1 > q*delta_(J+1)."""
    S.nat(q,1)
    if q*aperture(0)[1]<1:return None
    lo,hi=0,1
    while q*aperture(hi)[1]>=1:lo,hi=hi,2*hi
    while hi-lo>1:
        j=(lo+hi)//2
        if q*aperture(j)[1]>=1:lo=j
        else:hi=j
    assert q*aperture(lo)[1]>=1>q*aperture(lo+1)[1]
    assert B**lo*(8*lo+1)**2<=q<B**(lo+1)*(8*lo+14)**2
    return lo

CP=Q(B**3+1,12*B**3) # oscillation upper bound for periodic primitive
def diagonal_band(start,N,k,W,J=None):
    """Selected Aphex equals *source-directed* signed diagonal flux plus
    quantified off-band tails. Each row uses the same critical source cut.
    """
    S.nat(start);S.nat(N,1);S.nat(k,1);S.nat(W)
    m=B**k-1
    rows=[];total=Q();clips=Q();clipped_signed=Q();max_J=0;last=None
    for j in range(1,N):
        Qj=m*B**(start+j)
        c=critical(Qj);assert c is not None
        if last is not None:assert c-last in (0,1)
        last=c
        lo=max(0,c-W);hi=c+W+1
        max_J=max(max_J,hi)
        A0,d0=aperture(lo);A1,d1=aperture(hi)
        assert A0<=A1<=A1+d1<=A0+d0
        pairs=[];flux=Q()
        for i in range(j):
            q=Qj-m*B**(start+i)
            cq=critical(q)
            assert cq is not None and c-1<=cq<=c
            if c>=W:assert q*d0>=Q(B-1,B)*B**W
            else:clips+=CP/(q*d0)
            assert q*d1<Q(1,B**W)
            lower=pair_average(q,A0,d0)
            upper=pair_average(q,A1,d1)
            v=upper["average"]-lower["average"]
            if c<W:clipped_signed+=lower["average"]
            flux+=v
            pairs.append(dict(i=i,j=j,q=q,pair_critical=cq,lower=lower,upper=upper,flux=v))
        rows.append(dict(j=j,row_degree=Qj,row_critical=c,lower_cut=lo,upper_cut=hi,pairs=pairs,flux=flux))
        total+=flux
    factor=Q(2,N*N)
    flux=factor*total
    clipping_cap=2*CP*Q(B**2,m*B**start*(B-1)**3)/(N*N*aperture(0)[1])
    assert factor*clips<=clipping_cap
    cap=(CP/L+L)/B**W
    corrected_flux=flux+factor*clipped_signed
    # Selected source certificate, independent exact finite common-cut interval.
    if J is None:J=max(start+N+k+3,max_J)
    S.nat(J,max(start+N+k,max_J))
    A,eps=aperture(J)
    z=[m*B**(start+i)*A for i in range(N)]
    t=S.aphex(z)
    error=2*L*m*eps*sum((B**(start+i) for i in range(N)),Q())/N
    assert abs(t-K0/N-corrected_flux)<=cap+error
    assert abs(t-K0/N-flux)<=cap+clipping_cap+error
    return dict(start=start,N=N,k=k,W=W,J=J,m=m,rows=rows,
                diagonal_flux=corrected_flux,raw_band_flux=flux,clipped_initial_boundary=factor*clipped_signed,
                offband_cap=cap,clipping_cap=clipping_cap,
                selected_center=t,selected_center_error=error,
                selected_flux_range=[max(Q(),K0/N+corrected_flux-cap),min(K0,K0/N+corrected_flux+cap)],
                selected_center_range=[max(Q(),t-error),min(K0,t+error)])

def locked_diagonal(start,N,k,W):
    """Control: identical Gamma-derived widths, degrees, and critical staircase,
    but wrong interval centers, all anchored at the locked point 0.
    """
    m=B**k-1;z=Q()
    for j in range(1,N):
        Qj=m*B**(start+j);c=critical(Qj);assert c is not None
        lo=max(0,c-W);hi=c+W+1
        for i in range(j):
            q=Qj-m*B**(start+i)
            low=pair_average(q,Q(),aperture(lo)[1])["average"]
            high=pair_average(q,Q(),aperture(hi)[1])["average"]
            z+=high-low+(low if c<W else 0)
    z*=Q(2,N*N);cap=(CP/L+L)/B**W
    assert abs(K0-K0/N-z)<=cap
    return dict(start=start,N=N,k=k,W=W,diagonal_flux=z,offband_cap=cap,
                locked_energy=K0)

def atan_box(x,terms):
    partial=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(terms)),Q())
    next_term=(-1)**terms*x**(2*terms+1)/(2*terms+1)
    return sorted([partial,partial+next_term])

@lru_cache(None)
def pi_box():
    # Machin identity and alternating-series remainder, independent of BBP.
    a,b=atan_box(Q(1,5),16);c,d=atan_box(Q(1,239),6)
    return 16*a-4*d,16*b-4*c

def unit_circle_box(turn):
    """Independent certified rational Fourier oracle, not used in the proof."""
    t=(Q(turn)+Q(1,2))%1-Q(1,2);lo,hi=pi_box()
    scale=10**12
    phase=Q(floor(t*scale),scale)
    a=Q(floor((lo+hi)*phase*scale),scale)
    # phase and angle rounding + pi error. |a|<4.
    assert abs(a)<4
    radius=Q(9,scale)+(hi-lo)+Q(4**29,factorial(29))
    x=sum(((-1)**j*a**(2*j)/factorial(2*j) for j in range(15)),Q())
    y=sum(((-1)**j*a**(2*j+1)/factorial(2*j+1) for j in range(14)),Q())
    # cos Taylor to degree 28, sin to degree 28 (zero coefficient).
    return x,y,radius

def fourier_abs_square_box(z,h):
    vals=[unit_circle_box(h*x) for x in z]
    if not vals:raise ValueError("nonempty")
    x=sum((v[0] for v in vals),Q())/len(vals)
    y=sum((v[1] for v in vals),Q())/len(vals)
    e=sum((v[2] for v in vals),Q())/len(vals)
    # Compact certified endpoints, outward rounded.
    low=max(Q(),abs(x)-e)**2+max(Q(),abs(y)-e)**2
    high=min(Q(1),(abs(x)+e)**2+(abs(y)+e)**2)
    scale=10**12
    return Q(floor(low*scale),scale),Q(ceil(high*scale),scale)
