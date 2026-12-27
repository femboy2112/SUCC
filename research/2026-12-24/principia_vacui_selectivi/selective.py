"""Exact modular primitives and signed branch/carry transport on native BBP cuts."""
from fractions import Fraction as Q
from math import floor, gcd
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("selective_vacuum",HERE.parent/"principia_vacui_arithmetici/vacuum.py")
V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)
B=V.B;K0=V.K0;SIGMA=Q(B*B-1,12)

def centered(a):
    V.S.nat(a)
    if a>=B:raise ValueError("branch out of range")
    return a-Q(B-1,2)

def primitive(a):
    """The unique zero-mean continuous sewn primitive of 2*c in t."""
    c=centered(a)
    return c*c-SIGMA

def branch_potential(a):
    """Cyclic discrete primitive of the integration constants."""
    V.S.nat(a)
    if a>B:raise ValueError("branch out of range")
    return sum((primitive(t) for t in range(a)),Q())

def shadow_chart():
    rows=[]
    for a in range(B):
        c=centered(a);n=centered((a+1)%B);C=primitive(a)
        assert C+c==primitive((a+1)%B)-n
        assert primitive((a+1)%B)-C==c+n
        assert branch_potential(a+1)-branch_potential(a)==C
        rows.append(dict(a=a,c=c,slope=2*c,integration_constant=C,
                         left=C-c,right=C+c,potential=branch_potential(a)))
    assert sum((r["integration_constant"] for r in rows),Q())==0
    assert branch_potential(B)==branch_potential(0)==0
    return rows

def occupancy_divergence(turns):
    """Exact cyclic summation by parts and Stieltjes integration by parts.
    Unnormalized finite empirical measure, including atoms at t=0."""
    count=[0]*B;cdf_integral=[Q() for _ in range(B)]
    v=m=Q()
    for x in turns:
        z=V.branch_moments(x);a=z["a"];t=z["t"]
        count[a]+=1;cdf_integral[a]+=1-t
        v+=z["variance_excess"];m+=z["mixed_debt"]
    dv=-sum((branch_potential(a)*(count[a]-count[(a-1)%B]) for a in range(B)),Q())
    dm=sum((centered(a)*(count[a]-2*cdf_integral[a]) for a in range(B)),Q())
    assert (dv,dm)==(v,m)
    return dict(count=count,cdf_integral=cdf_integral,variance=v,mixed=m,
                cyclic_divergence=dv,phase_divergence=dm)

def crt_fold(mark):
    u=Q(mark["phase2"]);o=Q(mark["phaseodd"])
    raw=Q(mark["numerator"],mark["denominator"])
    assert raw==mark["deck"]+u+o
    a2=floor(B*u);ao=floor(B*o);t2=B*u-a2;to=B*o-ao
    k0=floor(u+o);k1=floor(t2+to)
    a=a2+ao+k1-B*k0;t=t2+to-k1
    assert 0<=a<B and 0<=t<1
    z=V.branch_moments(raw)
    assert (a,t)==(z["a"],z["t"])
    return dict(raw=raw,crt=mark,u=u,o=o,a2=a2,ao=ao,t2=t2,to=to,
                whole_wrap=k0,radix_wrap=k1,combined_integer_deck=mark["deck"]+k0,
                a=a,t=t,c=z["centered_branch"],variance=z["variance_excess"],mixed=z["mixed_debt"])

def gamma_force(j):
    V.S.nat(j)
    return (V.S.D.forcing(j+1)-V.S.D.forcing(j+2))/(B-1)

def gamma_lanes(j):
    """Signed native four-pole contributions, before aggregation."""
    V.S.nat(j)
    out=[dict(offset=off,weight=c,force=Q(c,B-1)*(Q(1,8*j+off+1)-Q(1,8*(j+1)+off+1)))
         for off,c in V.S.P.LANES]
    assert sum((x["force"] for x in out),Q())==gamma_force(j)
    return out

def native_digit(J,d,k):
    """Recover (not randomize) the binary numerator from the last d Gamma forces."""
    V.S.nat(J,1);V.S.nat(d,1);V.S.nat(k,1)
    if d>J:raise ValueError("not yet a mature Gamma history")
    m=B**k-1;M=B**d
    forces=[gamma_force(J-1-l) for l in range(d)]
    contributions=[m*B**l*g for l,g in enumerate(forces)]
    raw= sum(contributions,Q())
    residues=[V.resid(x,M) for x in contributions]
    addr=V.resid(raw,M)
    assert addr==sum(residues)%M==V.resid(-m*V.upper_raw(J),M)
    assert -m*V.upper_raw(J)==raw-m*B**d*V.upper_raw(J-d)
    assert gcd(addr,M)==1
    assert V.resid(forces[0],B)==(13 if (J-1)%2==0 else 1)
    assert addr%B==(3 if J%2 else 15)
    return dict(J=J,d=d,k=k,modulus=M,forces=forces,signed_lanes=[gamma_lanes(J-1-l) for l in range(d)],contributions=contributions,
                modular_terms=residues,integer_modular_carry=sum(residues)//M,
                unreduced_sum=raw,initial_term=-m*B**d*V.upper_raw(J-d),
                address=addr,least_digit=addr%B)

def row_transport(s,k,j,J=None,mutation=Q()):
    """Retain an entire affine row, endpoint included, and every CRT/wrap carry.
    mutation=0 is native; nonzero odd-denominator source shift is a control."""
    V.S.nat(s);V.S.nat(k,1);V.S.nat(j,1)
    mutation=Q(mutation)
    if mutation.denominator%2==0:raise ValueError("control must preserve binary phase")
    m=B**k-1
    if J is None:J=V.C.critical(m*B**(s+j))
    U=V.upper(J)+mutation;T=m*B**(s+j)*U
    omega=(B-1)*T;gamma=omega%1
    rows=[]
    for i in range(j+1):
        q=m*(B**(s+j)-B**(s+i));p=q*U
        mark=V.S.C.crt_fraction(p.numerator,p.denominator)
        f=crt_fold(mark);x=p%1
        f.update(i=i,q=q,x=x,w=x-Q(1,2),depth=max(J-s-i,0) if i<j else 0)
        if i<j and J<=s+j and f["depth"]:
            d=f["depth"]
            addr=V.resid(-m*V.upper_raw(J),B**d)
            assert mark["r2"]==addr and mark["two"]==B**d
            assert addr%B==(3 if J%2 else 15)
            f["native_binary_address"]=addr
        rows.append(f)
    for i in range(j):
        a,n=rows[i],rows[i+1];t=a["t"];x1=n["x"]
        ell=int(t<gamma);h=floor(B*a["x"]-gamma)
        assert n["raw"]==B*a["raw"]-omega
        assert x1==t-gamma+ell
        # All integer windings, including offsets absorbed in the cell address.
        assert h==a["a"]-ell
        assert n["combined_integer_deck"]==B*a["combined_integer_deck"]-floor(omega)+h
        d=a["c"]+gamma-ell
        assert B*a["w"]==d+n["w"]
        if J<=s+j:
            assert omega.denominator%2==1
            assert (B*a["u"]-n["u"])%1==0
            assert (B*a["o"]-n["o"]-omega)%1==0
        a.update(phase_wrap=ell,integer_step=h,drift=gamma-ell,corrected_digit=d,
                 successor_w=n["w"])
    assert rows[-1]["raw"]==0 and rows[-1]["w"]==-Q(1,2)
    return dict(s=s,k=k,j=j,J=J,mutation=mutation,upper=U,raw_endpoint=T,
                omega=omega,gamma=gamma,odd_mature=J<=s+j,rows=rows)

def lag_integral(row,R):
    """Exact lag expansion with terminal remnant even at depth zero."""
    V.S.nat(R)
    j=row["j"];a=row["rows"];output=[]
    for i in range(j):
        ci=a[i]["c"];r=min(R,j-i-1)
        immediate=2*ci*a[i]["drift"]
        lag_branch=[2*ci*a[i+l]["c"]/B**l for l in range(1,r+1)]
        lag_drift=[2*ci*a[i+l]["drift"]/B**l for l in range(1,r+1)]
        tail=2*ci*a[i+r+1]["w"]/B**r
        assert abs(tail)<=Q(B-1,2*B**r)
        reconstructed=a[i]["variance"]+immediate+sum(lag_branch,Q())+sum(lag_drift,Q())+tail
        assert reconstructed==B**2*V.C.kernel(a[i]["raw"])
        output.append(dict(i=i,R=r,variance=a[i]["variance"],immediate_drift=immediate,
                           lag_branch=lag_branch,lag_drift=lag_drift,tail=tail,
                           signed=reconstructed,short=r<R))
    return output

def selective_window(s,N,k,R,retain_rows=True):
    """Source-selected signed correlation identity, exact error budgets."""
    V.S.nat(R);V.S.nat(N,1)
    native=V.boundary_energy(s,N,k)
    scale=Q(2,N*N*B**2)
    variance=immediate=tail=short_tail=long_tail=Q()
    branch=[Q() for _ in range(R)];drift=[Q() for _ in range(R)]
    short=0;rows=[]
    for nr in native["rows"]:
        r=row_transport(s,k,nr["j"],nr["cut"])
        for p,z in zip(nr["pairs"],r["rows"]):
            assert p["phase"]==z["raw"] and p["crt"]==z["crt"]
        lags=lag_integral(r,R)
        for v in lags:
            variance+=v["variance"];immediate+=v["immediate_drift"];tail+=v["tail"]
            if v["short"]:short+=1;short_tail+=v["tail"]
            else:long_tail+=v["tail"]
            for ell,x in enumerate(v["lag_branch"]):branch[ell]+=x
            for ell,x in enumerate(v["lag_drift"]):drift[ell]+=x
        if retain_rows:
            r["lag_integral"]=lags
            r["occupancy"]=occupancy_divergence([z["raw"] for z in r["rows"][:-1]])
            rows.append(r)
    diagonal=K0/N
    local=scale*(variance+immediate+sum(branch,Q())+sum(drift,Q()))
    remainder=scale*tail
    assert diagonal+local+remainder==native["boundary_energy"]
    long_cap=Q(B-1,2*B**(R+2))
    short_cap=Q((B-1)*short,N*N*B**2)
    assert abs(scale*long_tail)<=long_cap and abs(scale*short_tail)<=short_cap
    assert short<=R*N
    assert abs(remainder)<=long_cap+short_cap
    return dict(s=s,N=N,k=k,R=R,diagonal=diagonal,variance=scale*variance,
                immediate_odd_phase=scale*immediate,lag_branch=[scale*x for x in branch],
                lag_odd_phase=[scale*x for x in drift],tail=remainder,
                long_tail=scale*long_tail,short_tail=scale*short_tail,short_count=short,
                long_tail_cap=long_cap,short_tail_cap=short_cap,
                local_signed=local,reconstructed_energy=diagonal+local+remainder,
                source_error=native["boundary_error"],common_source_cut=native["J_cert"],
                common_source_partial=native["source_partial"],common_source_unknown=native["shared_unknown"],
                common_signed_lane_refinement=V.endpoint_box(native["J_cert"],1),
                source_selected_range=native["selected_range"],rows=rows)

def ladder_step(s,k,j):
    """One authentic diagonal step: the SAME Gamma force drives dyadic lift
    and the odd-clock integration constant. No independently chosen drift."""
    a=row_transport(s,k,j);b=row_transport(s,k,j+1)
    J=a["J"];J1=b["J"];m=B**k-1
    step=J1-J
    assert step in (0,1)
    g=gamma_force(J) if step else Q()
    kick=m*Q(B)**(s+j-J)*g
    assert b["raw_endpoint"]==B*a["raw_endpoint"]-kick
    raw_odd_kick=(B-1)*kick
    assert b["omega"]==B*a["omega"]-raw_odd_kick
    z=B*a["gamma"]-raw_odd_kick
    winding=floor(z)
    assert b["gamma"]==z-winding
    assert floor(b["omega"])==B*floor(a["omega"])+winding
    lifts=[]
    if a["odd_mature"] and b["odd_mature"]:
        assert kick.denominator%2==1
        for i in range(j):
            p=a["rows"][i];q=b["rows"][i];d=p["depth"];d1=q["depth"]
            if not d:continue
            assert d1==d+step
            M=B**d1;old=p["crt"]["r2"];new=q["crt"]["r2"]
            force=V.resid(m*g,M)
            lift=B**step*old+force
            assert new==lift%M
            lifts.append(dict(i=i,old_depth=d,new_depth=d1,old_address=old,
                              new_address=new,force_residue=force,unreduced_lift=lift,
                              lift_carry=lift//M))
    return dict(s=s,k=k,j=j,J=J,J1=J1,step=step,gamma_force=g,signed_gamma_lanes=gamma_lanes(J) if step else [],
                endpoint_old=a["raw_endpoint"],endpoint_new=b["raw_endpoint"],
                endpoint_kick=kick,omega_old=a["omega"],omega_new=b["omega"],
                odd_kick=raw_odd_kick,gamma_old=a["gamma"],gamma_new=b["gamma"],
                drift_winding=winding,binary_lifts=lifts,
                mature=a["odd_mature"] and b["odd_mature"])

def gamma_period(j,d,shift=1):
    """Exact 2-adic period at finite depth; not a period of the real/odd lane."""
    V.S.nat(j);V.S.nat(d,1);V.S.nat(shift,1)
    M=B**d
    a=gamma_force(j);b=gamma_force(j+shift*M)
    assert V.resid(a,M)==V.resid(b,M)
    return dict(j=j,d=d,shift=shift,modulus=M,g=a,g_shift=b,
                residue=V.resid(a,M),difference=b-a)

def odd_mutation_control(s,k,j,mutation=Q(1,7)):
    """Algebraic wrong-source control: odd-only perturbation, same dyadic
    address at every i and same row recurrence form, generally different K."""
    a=row_transport(s,k,j);b=row_transport(s,k,j,a["J"],mutation)
    differences=[]
    for p,q in zip(a["rows"][:-1],b["rows"][:-1]):
        assert p["u"]==q["u"]
        assert p["crt"]["two"]==q["crt"]["two"]
        v=V.C.kernel(q["raw"])-V.C.kernel(p["raw"])
        differences.append(dict(i=p["i"],binary=p["u"],odd_native=p["o"],
                                odd_mutant=q["o"],native_branch=p["a"],
                                mutant_branch=q["a"],kernel_difference=v))
    return dict(s=s,k=k,j=j,J=a["J"],shift=mutation,native_drift=a["gamma"],
                mutated_drift=b["gamma"],pairs=differences,
                signed_change=sum((x["kernel_difference"] for x in differences),Q()))
