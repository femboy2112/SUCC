"""Native BBP upper-boundary phase rigidity and arithmetic vacuum diagnostics.
All probe receipts rational. No source-hypothesis average is identified with
the actual selected path. No physical clock or noise model is asserted.
"""
from fractions import Fraction as Q
from math import floor, ceil, gcd, lcm
from pathlib import Path
from functools import lru_cache
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("vac_spectro",HERE.parent/"principia_spectroscopiae_causalis/spectroscopy.py")
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
S=C.S;B=C.B;K0=C.K0;L=C.L

@lru_cache(None)
def upper(J):
    a,d=C.aperture(J)
    return a+d

def v2_int(x):
    if type(x) is not int or x==0:raise ValueError("nonzero integer valuation")
    x=abs(x);return (x&-x).bit_length()-1

def v2(x):
    x=Q(x)
    if not x:raise ValueError("zero has infinite valuation")
    return v2_int(x.numerator)-v2_int(x.denominator)

def resid(x,mod):
    x=Q(x);S.nat(mod,1)
    if gcd(x.denominator,mod)!=1:raise ValueError("nonintegral modular coordinate")
    return x.numerator*pow(x.denominator,-1,mod)%mod if mod>1 else 0

def real_defect_bound(J):
    S.nat(J);a=8*J+1
    c=Q(16,(B-1)*a)
    second=(Q(40,B-1)+Q(192*(B+1),(B-1)**2))/a**2
    return max(Q(),c-second),min(Q(1),c)

def endpoint_box(J,depth):
    """Actual normalized upper gap, enclosed by common source interval and
    first-order rational asymptotics; no center treated as exact A."""
    S.nat(J);S.nat(depth,1)
    a,d=C.aperture(J);low,width=C.aperture(J+depth)
    assert a<=low<=low+width<=a+d
    g=upper(J)
    box=[(g-low-width)/d,(g-low)/d]
    analytic=real_defect_bound(J)
    final=[max(box[0],analytic[0]),min(box[1],analytic[1])]
    assert 0<=final[0]<=final[1]<=1
    r=S.D.forcing(J+1);r1=S.D.forcing(J+2)
    ratio=r1/(B*r)
    assert low>=a+Q(B-1,B)*d and C.aperture(J+1)[1]==ratio*d
    assert C.aperture(J+1)[0]-a==Q(B-1,B)*d
    assert upper(J)-upper(J+1)==d/B*(1-r1/r)
    # Retain signed lane partials of the common unresolved future.
    lanes=[]
    for off,c in S.P.LANES:
        lo,hi=S.P.lane_box(0,J+depth,off,c)
        part=sum((Q(c,8*j+off+1)/B**(j+1) for j in range(J+depth)),Q())
        lanes.append(dict(offset=off,weight=c,partial=part,future=[lo-part,hi-part]))
    return dict(J=J,depth=depth,A_J=a,delta=d,upper=g,refinement_offset=Q(B-1,B),
                refinement_ratio=ratio,common_cut=J+depth,source_lower=low,
                source_unknown=[Q(),width],signed_lane_remainders=lanes,
                normalized_upper_gap_range=final,analytic_gap_range=analytic,
                next_upper=upper(J+1),upper_motion=g-upper(J+1))

def lane_condition(J):
    S.nat(J);a=8*J+1;r=S.D.forcing(J+1)
    marks=[Q(c,a+d) for d,c in S.P.LANES]
    masses=[Q(c,B)*(Q(1,a+d)-Q(1,a+d+8)) for d,c in S.P.LANES]
    assert sum(marks,Q())==r and sum(masses,Q())==C.mass(J,1)
    return dict(J=J,a=a,forces=marks,aggregate=r,masses=masses,
                aggregate_mass=C.mass(J,1),source_condition=sum(map(abs,marks),Q())/r,
                gamma_condition=sum(map(abs,masses),Q())/C.mass(J,1),
                scaled_source=a*a*r,scaled_gamma=a**3*C.mass(J,1))

@lru_cache(None)
def upper_raw(J):
    u=S.D.lifted_orbit(J)+S.D.source_tail_budget(J)
    assert u==B**J*upper(J)
    assert v2(u)==0
    return u

def adelic(J,depth):
    S.nat(J);S.nat(depth,1)
    a=8*J+1
    r=S.D.forcing(J+1);rnext=S.D.forcing(J+2)
    g=(r-rnext)/(B-1)
    assert v2(g)==0 and g==B*C.mass(J,1)/(B-1)
    assert upper_raw(J+1)==B*upper_raw(J)-g
    assert g>0
    # Mass <=15/a^3; factor b/(b-1) => g<=16/a^3.
    assert g<=Q(16,a**3)
    m=min(J,depth);mod=B**m
    last=[(S.D.forcing(j+1)-S.D.forcing(j+2))/(B-1) for j in range(J-m,J)]
    reconstruct=-sum((B**d*x for d,x in enumerate(reversed(last))),Q())
    exact=upper_raw(J)
    assert resid(reconstruct,mod)==resid(exact,mod)
    residue=resid(exact,B**depth)
    # The full raw lift is still needed for the larger-depth query.
    return dict(J=J,a=a,raw=exact,raw_next=upper_raw(J+1),gamma_force=g,
                real_force_cap=Q(16,a**3),v2_force=v2(g),v2_raw=v2(exact),
                source_binary_denominator=B**J,depth=depth,raw_residue=residue,
                last_forces=last,last_modulus=mod,last_residue=resid(reconstruct,mod))

def phase_box(q,J):
    S.nat(q,1);S.nat(J)
    a,d=C.aperture(J);turn=q*upper(J)
    u=upper_raw(J)
    assert v2(u)==0
    f=turn
    mark=S.C.crt_fraction(f.numerator,f.denominator)
    v2q=v2_int(q)
    expected=2**max(4*J-v2q,0)
    assert mark["two"]==expected
    # Raw cofinal gap from endpoint, not a zeroed residue.
    gaplo,gaphi=real_defect_bound(J)
    return dict(q=q,J=J,phase=turn,phase_mod=turn%1,deck=floor(turn),lambda_turn=q*d,
                selected_phase_error=[q*d*gaplo,q*d*gaphi],crt=mark,
                binary_order=expected,raw_upper=u)

def row_pair(s,k,j,i,J):
    S.nat(i);S.nat(j,i+1)
    m=B**k-1;q=m*(B**(s+j)-B**(s+i))
    r=phase_box(q,J)
    dep=max(J-s-i,0)
    assert r["binary_order"]==B**dep
    if dep and J<=s+j:
        # Coherent dyadic numerator on the row, q/m's b^j term vanishes.
        r2=resid(-m*upper_raw(J),B**dep)
        assert r2==r["crt"]["r2"]
        r["coherent_row_binary_residue"]=r2
    else:r["coherent_row_binary_residue"]=None
    r.update(i=i,j=j,dyadic_depth=dep)
    return r

def critical_motion(s,k,j):
    S.nat(s);S.nat(k,1);S.nat(j,1)
    m=B**k-1;q=m*B**(s+j);J=C.critical(q);J1=C.critical(B*q)
    assert J is not None and J1-J in (0,1)
    a=8*J+1
    d=C.aperture(J)[1];nu=q*d
    assert 1<=nu<B*(1+Q(8,a))**2
    old=q*upper(J);successor=B*q*upper(J1)
    correction=successor-B*old
    expected=B*q*(upper(J1)-upper(J))
    assert correction==expected<=0
    cap=B*(1+Q(8,a))**2*Q(16,a)
    assert -cap<=correction
    return dict(s=s,k=k,j=j,J=J,J1=J1,q=q,lambda_turn=nu,old_phase=old,
                successor_phase=successor,transported_phase=B*old,
                frame_correction=correction,correction_cap=cap,
                gauge_residual_cap=nu*real_defect_bound(J)[1])

def boundary_energy(s,N,k,J_cert=None,low_depth=2):
    """One cut per row. All selected pair phases via rational upper envelope.
    Preserve exact CRT and common unknown; no replacement of the selected
    signed sum by a positive or averaged measure."""
    S.nat(s);S.nat(N,1);S.nat(k,1);S.nat(low_depth)
    m=B**k-1
    rows=[];signed=Q();err=Q();near=Q();far=Q();near_count=0;near_err=Q()
    maxJ=0
    for j in range(1,N):
        qj=m*B**(s+j);J=C.critical(qj)
        assert J is not None and J>=j//2
        maxJ=max(maxJ,J);a=8*J+1
        qdelta=qj*C.aperture(J)[1]
        assert 1<=qdelta<B*(1+Q(8,a))**2
        cap=min(Q(1,4),L*qdelta*real_defect_bound(J)[1])
        if j>=2:assert cap<=Q(64,j)
        row=[];value=Q();rowerr=Q()
        for i in range(j):
            p=row_pair(s,k,j,i,J)
            p["kernel"]=C.kernel(p["phase"])
            p["kernel_error"]=min(Q(1,4),L*p["selected_phase_error"][1])
            assert p["kernel_error"]<=cap
            value+=p["kernel"];rowerr+=p["kernel_error"]
            if p["dyadic_depth"]<=low_depth:
                near+=p["kernel"];near_count+=1;near_err+=p["kernel_error"]
            else:far+=p["kernel"]
            row.append(p)
        signed+=value;err+=rowerr
        rows.append(dict(j=j,cut=J,degree=qj,critical_width=qdelta,row_error_cap=cap,
                         raw_upper=upper_raw(J),pairs=row,row_signed=value,row_error=rowerr))
    f=Q(2,N*N);E=K0/N+f*signed;Eerr=f*err
    assert Eerr<=Q(128,N)
    assert E==K0/N+f*(near+far)
    if J_cert is None:J_cert=max(s+N+k+5,maxJ+5)
    S.nat(J_cert,max(s+N-1+k,maxJ))
    a,d=C.aperture(J_cert)
    z=[m*B**(s+i)*a for i in range(N)]
    center=S.aphex(z)
    cerr=2*L*m*d*sum((B**(s+i) for i in range(N)),Q())/N
    assert abs(center-E)<=Eerr+cerr
    lo=max(Q(),E-Eerr,center-cerr);hi=min(K0,E+Eerr,center+cerr)
    assert lo<=hi
    return dict(s=s,N=N,k=k,J_cert=J_cert,source_partial=a,shared_unknown=[Q(),d],
                rows=rows,boundary_energy=E,boundary_error=Eerr,universal_cap=Q(128,N),
                selected_center=center,center_error=cerr,selected_range=[lo,hi],
                low_depth=low_depth,near_count=near_count,near_signed=f*near,
                high_signed=f*far,near_abs_cap=f*K0*near_count,
                near_error=f*near_err)

def virtual_field(q,J,H):
    """Resolution-dependent norm/projection certificates for e(q(A_J+delta*xi)).
    The Hilbert coordinate xi is declared uniform for this diagnostic; it is
    not the native selected normalized coordinate.
    """
    S.nat(q,1);S.nat(J);S.nat(H)
    a,d=C.aperture(J);nu=q*d
    near=floor(nu+Q(1,2))
    # pi>3, pi<4 used for rational upper/lower caps.
    weak_cap=min(Q(1),Q(2*H+1,9)/(nu-H)**2) if nu>H else Q(1)
    # squared-norm difference to the phase-corrected constant <=4 pi² nu² /3.
    const_cap=min(Q(4),Q(64,3)*nu**2)
    nearest_cap=Q(1,4) if abs(near)<=H else Q()
    return dict(q=q,J=J,H=H,source_center_turn=q*a,nu=nu,unit_norm=1,
                kinetic_div_2pi2=nu**2,fixed_band_mass_cap=weak_cap,
                nearest_integer=near,nearest_band_mass_lower=nearest_cap,
                constant_residual_norm_squared_cap=const_cap,
                native_gauge_residual_turn_cap=nu*real_defect_bound(J)[1])

def locked_binary(s,N,k,depth):
    """Wrong center 1/b^J, exact same critical cut and 2-primary orders.
    For far pairs when J<=s+j the root approaches 1, not Haar."""
    S.nat(s);S.nat(N,1);S.nat(k,1);S.nat(depth,1)
    m=B**k-1;rows=[]
    for j in range(1,N):
        J=C.critical(m*B**(s+j))
        for i in range(j):
            d=J-s-i
            if d<depth or J>s+j:continue
            q=m*(B**(s+j)-B**(s+i))
            turn=Q(q,B**J);assert v2(turn)==-4*d
            assert turn%1==(-Q(m,B**d))%1
            rows.append(dict(i=i,j=j,J=J,depth=d,turn=turn,phase=turn%1,
                             locked_distance_cap=Q(m,B**d),kernel=C.kernel(turn)))
    return dict(s=s,N=N,k=k,depth=depth,rows=rows,count=len(rows),
                average_kernel=(sum((r["kernel"] for r in rows),Q())/len(rows)) if rows else None)

@lru_cache(None)
def geom_moment(p):
    """E[(8 ell)^p], ell geometric on {0,1,...}, exact memoryless moments."""
    S.nat(p)
    if p==0:return Q(1)
    from math import comb
    return sum((comb(p,j)*8**(p-j)*geom_moment(j) for j in range(p)),Q())/(B-1)

@lru_cache(None)
def gauge(J,p):
    """All-order rational Taylor control of actual normalized FUCC aperture.
    The signed expansion is from the positive split of the original poles.
    Original negative lane marks still live in the source record.
    """
    S.nat(J);S.nat(p)
    a=8*J+1
    components=[(3,6),(4,4),(5,5)]
    r=S.D.forcing(J+1)
    weights=[Q(c,a*(a+d))/r for d,c in components]
    assert sum(weights,Q())==1
    co=[]
    for n in range(p+2):
        v=sum((w*sum((Q(1,a**j*(a+d)**(n-j)) for j in range(n+1)),Q())
               for (d,c),w in zip(components,weights)),Q())
        co.append(geom_moment(n)*v)
    P=sum(((-1)**j*co[j] for j in range(p+1)),Q())
    P1=P+(-1)**(p+1)*co[p+1]
    lo,hi=sorted([P,P1]);lo=max(Q(),lo);hi=min(Q(1),hi)
    assert 0<=lo<=hi<=1
    cap=Q(p+2)*geom_moment(p+1)/a**(p+1)
    assert hi-lo<=co[-1]<=cap
    xi_ref=min(Q(1),max(Q(),P))
    A,d=C.aperture(J)
    assert lo<=xi_ref<=hi
    return dict(J=J,p=p,a=a,coefficients=co,weights=weights,
                partial=P,next_partial=P1,xi_ref=xi_ref,xi_range=[lo,hi],
                normalized_error_cap=hi-lo,analytic_error_cap=cap,
                reference=A+d*xi_ref,upper=upper(J),
                signed_upper_correction=A+d*xi_ref-upper(J))

def refined_energy(s,N,k,p,J_cert=None):
    S.nat(s);S.nat(N,1);S.nat(k,1);S.nat(p)
    m=B**k-1;rows=[];total=Q();err=Q();maxJ=0
    for j in range(1,N):
        J=C.critical(m*B**(s+j));assert J is not None and J>=j//2
        maxJ=max(J,maxJ);g=gauge(J,p);delta=C.aperture(J)[1]
        values=[];row=Q();rowerr=Q()
        for i in range(j):
            q=m*(B**(s+j)-B**(s+i));mark=phase_box(q,J)
            correction=q*g["signed_upper_correction"]
            phase=mark["phase"]+correction;assert phase==q*g["reference"]
            v=C.kernel(phase);e=min(Q(1,4),L*q*delta*g["normalized_error_cap"])
            row+=v;rowerr+=e
            values.append(dict(i=i,q=q,raw_upper=mark["phase"],crt=mark["crt"],
                               correction=correction,corrected_phase=phase,kernel=v,kernel_error=e))
        total+=row;err+=rowerr
        rows.append(dict(j=j,J=J,gauge=g,values=values,row_sum=row,row_error=rowerr))
    f=Q(2,N*N);selected=K0/N+f*total;e=f*err
    if p>=2:
        cap=f*(Q(1,4)+64*L*(p+2)*geom_moment(p+1)/(p-1))
        assert e<=cap
    elif p==1:
        cap=f*(Q(1,4)+64*L*3*geom_moment(2)*(N.bit_length()))
        assert e<=cap
    else:cap=Q(128,N)
    assert e<=cap
    if J_cert is None:J_cert=max(s+N+k+6,maxJ+6)
    S.nat(J_cert,max(s+N-1+k,maxJ))
    a,d=C.aperture(J_cert)
    z=[m*B**(s+i)*a for i in range(N)]
    center=S.aphex(z)
    cerr=2*L*m*d*sum((B**(s+i) for i in range(N)),Q())/N
    lo=max(Q(),selected-e,center-cerr);hi=min(K0,selected+e,center+cerr)
    assert lo<=hi
    return dict(s=s,N=N,k=k,p=p,J_cert=J_cert,source_partial=a,source_unknown=[Q(),d],
                rows=rows,selected_reference=selected,reference_error=e,
                analytic_global_cap=cap,selected_center=center,center_error=cerr,
                selected_range=[lo,hi])

def vacuum_covariance(a,start,N,h,lags):
    """Declared deterministic-character covariance identity, exact finite
    certified Fourier enclosures. Does not assert selected covariance tends 0."""
    S.nat(start);S.nat(N,1)
    if type(h) is not int or h==0:raise ValueError("nonzero signed harmonic")
    z=[B**(start+i)*Q(a) for i in range(N)]
    mean=C.fourier_abs_square_box(z,h)
    rows=[]
    for k in lags:
        S.nat(k,1)
        q=h*(B**k-1)
        dif=[B**(start+i+k)*a-B**(start+i)*a for i in range(N)]
        assert all(h*x==q*y for x,y in zip(dif,z))
        a1=C.fourier_abs_square_box(dif,h);b1=C.fourier_abs_square_box(z,q)
        assert a1==b1
        rows.append(dict(k=k,original_character=q,covariance_abs_squared=a1))
    return dict(start=start,N=N,h=h,mean_abs_squared=mean,unit_character_energy=1,
                offlag_covariance=rows,
                deterministic_relation="e(h X_(n+1))=e(h X_n)^16, no independence")

def branch_moments(turn):
    """Exact selected deviation from the uniform b-branch gauge reference."""
    x=Q(turn)%1
    a=floor(B*x);t=B*x-a;c=a-Q(B-1,2)
    variance=c*c-Q(B*B-1,12)
    mixed=c*(2*t-1)
    assert (variance+mixed)/B**2==C.kernel(turn)
    return dict(a=a,t=t,centered_branch=c,variance_excess=variance,
                mixed_debt=mixed,kernel=C.kernel(turn))

def fiber_vacuum(turn,crt=None):
    """All b siblings, same bth power, exact vanishing transverse mean.
    When supplied native primitive 2-part depth>=2, every sibling retains
    exact binary order. No assertion that all siblings are actual source rows."""
    turn=Q(turn)
    values=[]
    for i in range(B):
        child=turn+Q(i,B)
        b=branch_moments(child)
        b["child_turn"]=child
        if crt is not None:
            H=crt["two"];assert H>=B**2 and H%B==0
            q=(crt["r2"]+i*H//B)%H
            assert gcd(q,H)==1
            b["binary_residue"]=q;b["binary_order"]=H
        assert B*(child-turn)%1==0
        values.append(b)
    assert sum((r["kernel"] for r in values),Q())==0
    assert sum((r["variance_excess"] for r in values),Q())==0
    assert sum((r["mixed_debt"] for r in values),Q())==0
    return dict(selected=turn,selected_kernel=C.kernel(turn),b_power=(B*turn)%1,
                siblings=values,mean_kernel=Q())

def branch_debt(receipt):
    """Moments of EXACT p=0 upper-center pairs; both low/high sectors retained."""
    N=receipt["N"];factor=Q(2,N*N*B*B)
    variance=mixed=Q()
    high_v=high_m=near_v=near_m=Q()
    rows=[]
    for r in receipt["rows"]:
        v=c=Q();a_list=[]
        for p in r["pairs"]:
            a=branch_moments(p["phase"])
            v+=a["variance_excess"];c+=a["mixed_debt"]
            if p["dyadic_depth"]<=receipt["low_depth"]:
                near_v+=a["variance_excess"];near_m+=a["mixed_debt"]
            else:high_v+=a["variance_excess"];high_m+=a["mixed_debt"]
            a_list.append(dict(i=p["i"],j=p["j"],depth=p["dyadic_depth"],**a))
        variance+=v;mixed+=c
        rows.append(dict(j=r["j"],J=r["cut"],variance=v,mixed=c,addresses=a_list))
    assert receipt["boundary_energy"]==K0/N+factor*(variance+mixed)
    assert variance==near_v+high_v and mixed==near_m+high_m
    assert receipt["high_signed"]==factor*(high_v+high_m)
    return dict(N=N,s=receipt["s"],k=receipt["k"],rows=rows,
                variance_excess=factor*variance,mixed_debt=factor*mixed,
                high_variance=factor*high_v,high_mixed=factor*high_m,
                low_variance=factor*near_v,low_mixed=factor*near_m,
                diagonal=K0/N,reference_error=receipt["boundary_error"])
