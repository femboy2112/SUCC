"""Exact native Aphex Gram spectral transport and signed fold-work receipts.

No digit oracle. Rounded phase centers retain exact forward integer lift, full
finite CRT journal, positive native analytic tail and absolute omitted-atom bound.
The force is the variation of a declared all-mode Green functional, not GR stress.
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, floor, ceil
from pathlib import Path
import importlib.util
import json

path = Path(__file__).resolve().parents[1] / "principia_formarum_mobilium/probe.py"
spec = importlib.util.spec_from_file_location("nexus_mobile", path)
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
B, V, U = M.B, M.V, M.U
SCALE = 10**12

def mean(xs):
    xs = list(xs)
    if not xs:
        raise ValueError("empty aperture")
    return sum(xs, Q()) / len(xs)

def cap(m):
    if m < 1:
        raise ValueError("positive fold order")
    return (1-Q(1,m*m))/6

def kernel(x, m):
    return B.B2(x)-B.B2(m*x)/m**2

def slope(x, m):
    """Classical derivative only away from the fold wall (m=1 is identically zero)."""
    if m < 1:
        raise ValueError("positive fold order")
    if m == 1:
        return Q()
    y = (Q(x)%1)*m
    if y.denominator == 1:
        raise ValueError("nondifferentiable wall")
    return Q(2*floor(y)+1-m,m)

def slope_range(x, error, m):
    """All adjoining chamber slopes on the closed uncertainty interval."""
    if m < 1 or error < 0:
        raise ValueError("invalid interval")
    if m == 1:
        return Q(),Q()
    low, high = m*(x-error),m*(x+error)
    a,b=ceil(low)-1,floor(high)
    if b-a+1>=m:
        return -Q(m-1,m),Q(m-1,m)
    values=[Q(2*(j%m)+1-m,m) for j in range(a,b+1)]
    return min(values),max(values)

def transverse(z,m):
    return B.green(z)-B.green([m*x for x in z])/m**2

def budget(z,m):
    """Weighted harmonic linear entropy and the harmonic-discard variance debt."""
    c=cap(m)
    if not c:
        raise ValueError("no transverse harmonic band at m=1")
    t=transverse(z,m)
    a=mean(kernel(x,m) for x in z)
    assert 0<=t<=c and a*a<=c*t
    return dict(cap=c,transverse=t,signed_trace=a,mean_conditional_linear_entropy=1-t/c,
                mixed_register_linear_entropy=1-(a/c)**2,
                harmonic_discard_debt=t/c-(a/c)**2)

def intervals(z,es,m):
    """Sharper exact Lipschitz constant, no unverified phase signs."""
    if len(z)!=len(es) or any(e<0 for e in es):
        raise ValueError("bad error ledger")
    c=cap(m);L=Q(m-1,m);avg=mean(es)
    q=budget(z,m);t=q["transverse"];a=q["signed_trace"]
    tb=(max(Q(),t-2*L*avg),min(c,t+2*L*avg))
    ab=(max(-c,a-L*avg),min(c,a+L*avg))
    abslo=Q() if ab[0]<=0<=ab[1] else min(map(abs,ab))
    abshi=max(map(abs,ab))
    return dict(transverse=tb,signed_trace=ab,
                harmonic_discard_debt=(max(Q(),tb[0]/c-(abshi/c)**2),
                                       min(Q(1),tb[1]/c-(abslo/c)**2)),
                conditional_entropy=(1-tb[1]/c,1-tb[0]/c),
                mixed_register_entropy=(1-(abshi/c)**2,1-(abslo/c)**2))

def gradient_boxes(z,errors,m):
    """Equal-and-opposite pair stress; interval at possible walls, never fake derivative."""
    n=len(z)
    if not n or len(errors)!=n:
        raise ValueError("shape")
    lo=[Q()]*n;hi=lo.copy();ambiguous=0;factor=Q(2,n*n)
    for i in range(n):
        for j in range(i):
            a,b=slope_range(z[i]-z[j],errors[i]+errors[j],m)
            ambiguous+=a!=b
            lo[i]+=factor*a;hi[i]+=factor*b
            lo[j]-=factor*b;hi[j]-=factor*a
    assert sum(lo,Q())<=0<=sum(hi,Q())
    if not ambiguous:
        assert lo==hi and sum(lo,Q())==0
    return lo,hi,ambiguous

def pair_work(x,y,m):
    """Independent exact chamber-integrated work on a declared straight lift.
    Whole integer turns have zero net work; retain their signed count.
    """
    delta=y-x
    turns=floor(delta) if delta>=0 else ceil(delta)
    remain=delta-turns
    if not remain:
        return Q(),turns,0
    end=x+remain
    a,b=sorted((x,end))
    walls=[Q(k,m) for k in range(floor(a*m)+1,ceil(b*m)) if a<Q(k,m)<b]
    cuts=[a]+walls+[b]
    work=sum((slope((s+t)/2,m)*(t-s) for s,t in zip(cuts,cuts[1:])),Q())
    if remain<0:
        work=-work
    assert work==kernel(y,m)-kernel(x,m)
    return work,turns,len(walls)

def chart_work(z,y,m):
    if not z or len(z)!=len(y):
        raise ValueError("same marked source needed")
    work=Q();turns=0;walls=0
    for i in range(len(z)):
        for j in range(i):
            w,k,n=pair_work(z[i]-z[j],y[i]-y[j],m)
            work+=w;turns+=abs(k);walls+=n
    work*=Q(2,len(z)**2)
    assert work==transverse(y,m)-transverse(z,m)
    return dict(work=work,absolute_pair_integer_turns=turns,partial_wall_crossings=walls)

def successor_budget(z,m):
    """Root of the native radix spectral flux (same m when gcd(16,m)=1)."""
    if gcd(16,m)!=1 or m<2:
        raise ValueError("unfolded order must be prime to radix")
    t=transverse(z,m);next_t=transverse([16*x for x in z],m)
    selected=next_t/256
    other=t-selected
    assert other>=0
    assert next_t-t==255*selected-other
    # independent B2 root filter, averaging T of all 16 translated copies
    # of each marked phase, with equal weights (diagnostic, not native source).
    selected_oracle=transverse([x+Q(k,16) for x in z for k in range(16)],m)
    assert selected==selected_oracle
    return dict(selected=selected,other=other,delta=next_t-t,successor=next_t)

def uv_metric(velocities,m,H):
    """Cutoff weighted Fubini--Study norm; paired harmonics, no fit."""
    if m<2 or H<1:
        raise ValueError("nonempty nonfolded band")
    vbar=mean(velocities)
    var=mean((v-vbar)**2 for v in velocities)
    count=2*(H-H//m)
    raw=2*count*var
    return dict(cutoff=H,mode_count=count,raw=raw,per_twice_mode=raw/(2*count))

def flrw_initial(z,y,m,errors,H=Q(2,7),kappa=Q(1),loading=Q(1)):
    """Exact algebra of DECLARED homogeneous scalar model on a certified chamber.

    H here is a test value for the vector field, not the constrained initial
    Hubble rate. The exact constraint dictates H0^2=kappa*rho/3.
    """
    if len(z)!=len(y) or kappa<=0 or loading<0:
        raise ValueError("invalid model parameters")
    lo,hi,amb=gradient_boxes(z,errors,m)
    if amb:
        raise ValueError("uncertified chamber")
    n=len(z);raw=[b-a for a,b in zip(z,y)]
    common=mean(raw);v=[x-common for x in raw]
    kinetic=mean(x*x for x in v)/2
    potential=loading*transverse(z,m)
    rho=kinetic+potential;pressure=kinetic-potential
    accel=[-3*H*w-loading*n*g for w,g in zip(v,lo)]
    assert sum(v,Q())==sum(accel,Q())==0
    dK=mean(a*b for a,b in zip(v,accel))
    dV=loading*sum((a*b for a,b in zip(v,lo)),Q())
    dR=dK+dV
    dH=-kappa*kinetic
    assert dR==-3*H*(rho+pressure)
    assert 2*H*dH-kappa*dR/3==0
    return dict(raw_common_phase_velocity=common,centered_velocities=v,
                test_H=H,kappa=kappa,loading=loading,kinetic=kinetic,
                potential=potential,rho=rho,pressure=pressure,constrained_H_squared=kappa*rho/3,
                accelerations=accel,rho_derivative=dR,H_derivative=dH,
                ward_residual=dR+3*H*(rho+pressure),
                constraint_derivative=2*H*dH-kappa*dR/3,
                quantum_metric=[uv_metric(v,m,h) for h in (4,16,64,256)])

def source_journal(N):
    """All literal lane numerators, unreduced denominators and signed CRT lifts."""
    prefix=[Q()];force=[Q()];journal=[]
    for n in range(1,N+1):
        lanes=[]
        for a,d in U.lanes(n):
            atoms=U.lane_atoms(a,d)
            assert sum(atoms.values(),Q())==Q(a,d)
            lanes.append([a,d,[[p,s,str(v)] for (p,s),v in atoms.items()]])
        f=sum((Q(a,d) for a,d,_ in lanes),Q())
        # Independent literal signed four-pole evaluation.
        assert f==(Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2))/16
        force.append(f);prefix.append(16*prefix[-1]+f)
        journal.append([n,lanes])
    return prefix,force,journal

def source_endpoint(n,prefix,force,extra=5):
    J=n+extra
    # Full unwrapped rational prefix plus finite analytic shadow.
    x=prefix[n]+sum((Q(16)**(n-j)*force[j] for j in range(n+1,J+1)),Q())
    assert x==prefix[J]/16**extra
    integer=floor(x)
    f=floor((x-integer)*SCALE)
    e=Q(1,SCALE)+U.native_remainder_bound(n,J)
    # Exact integer part of finite completed prefix, not necessarily of infinite completion.
    return dict(n=n,J=J,finite_integer_hex=hex(integer),floor=f,error=e,
                signed_future_bound=U.native_remainder_bound(n,J),
                absolute_future_atom_bound=U.absolute_remainder_bound(n,J))

def unique_alias(x,y,e,f):
    """16*x-y is integer for completed phases; infer it from two independent intervals."""
    d=16*x-y;eps=16*e+f
    lo,hi=ceil(d-eps),floor(d+eps)
    assert lo<=hi
    return [lo,hi]

def native(fresh,offset,lags):
    c=V.parameters([],fresh,max(lags)+1)
    n0=c["b"]+offset;M0=c["M"];L=c["L"]
    end=n0+M0*(L-1+max(lags))+1
    prefix,force,journal=source_journal(end+5)
    ep={}
    def endpoint(n):
        if n not in ep:
            ep[n]=source_endpoint(n,prefix,force)
        a=ep[n]
        return Q(a["floor"],SCALE),a["error"]
    rows=[]
    for d in lags:
        k=M0*d;m=c["D"]//gcd(c["D"],d)
        z=[];y=[];es=[];fs=[];w=[];w1=[];marks=[];aliases=[]
        ticks=[n0+M0*t for t in range(L)]
        coords=[V.coord(c,n) for n in ticks]
        assert len(set(coords))==L
        for n in ticks:
            a,ae=endpoint(n);b,be=endpoint(n+k)
            aa,aae=endpoint(n+1);bb,bbe=endpoint(n+k+1)
            x=b-a;xx=bb-aa
            e=ae+be;f=aae+bbe
            wax=V.vacuum(c,n+k)-V.vacuum(c,n)
            way=V.vacuum(c,n+k+1)-V.vacuum(c,n+1)
            assert (way-16*wax)%1==0
            alias=unique_alias(x,xx,e,f)
            # Exact true real lift satisfies C(n+1)=16 C(n); centered alias is a report.
            z.append(x);y.append(xx);es.append(e);fs.append(f)
            w.append(wax);w1.append(way);aliases.append(alias)
            marks.append([n,n+k,n+1,n+k+1,list(V.coord(c,n)),list(V.coord(c,n+1)),
                          str(wax),str(way),str(x-wax),str(xx-way),alias])
        for vac in (w,w1):
            hist=Counter(x%1 for x in vac)
            assert len(hist)==m and len(set(hist.values()))==1
        if m==1:
            rows.append(dict(d=d,lag=k,m=m,fold_only=True,marks=marks,
                             full_green_before=B.green(z),full_green_after=B.green(y),
                             full_green_before_interval=B.green_interval(z,es),
                             full_green_after_interval=B.green_interval(y,fs),
                             unique_aliases=sum(a==b for a,b in aliases),
                             transverse=Q()))
            continue
        b0,b1=budget(z,m),budget(y,m)
        i0,i1=intervals(z,es,m),intervals(y,fs,m)
        transported=successor_budget(z,m)
        ti=intervals([16*x for x in z],[16*e for e in es],m)
        assert max(i1["transverse"][0],ti["transverse"][0])<=min(i1["transverse"][1],ti["transverse"][1])
        assert max(i1["signed_trace"][0],ti["signed_trace"][0])<=min(i1["signed_trace"][1],ti["signed_trace"][1])
        lo,hi,amb=gradient_boxes(z,es,m)
        work=chart_work(z,y,m)
        work_box=[i1["transverse"][0]-i0["transverse"][1],i1["transverse"][1]-i0["transverse"][0]]
        # (4) is exact for the authentic sources, not just rounded centers.
        select_box=[i1["transverse"][0]/256,i1["transverse"][1]/256]
        rest_box=[max(Q(),i0["transverse"][0]-select_box[1]),
                  i0["transverse"][1]-select_box[0]]
        assert 0<=rest_box[0]<=rest_box[1]
        assert work_box[0]<=work["work"]<=work_box[1]
        rows.append(dict(d=d,lag=k,m=m,before=b0,after=b1,before_intervals=i0,
                         after_intervals=i1,transported_intervals=ti,center_spectral_flux=transported,
                         work=work,work_interval=work_box,selected_band_interval=select_box,remaining_band_interval=rest_box,stress_lo=lo,stress_hi=hi,
                         declared_local_dynamics=flrw_initial(z,y,m,es) if amb==0 else None,
                         ambiguous_pairs=amb,unique_aliases=sum(a==b for a,b in aliases),
                         marks=marks))
    return dict(parameters=c,start=n0,endpoint_scale=SCALE,rows=rows,
                endpoints=[ep[n] for n in sorted(ep)],source_journal=journal)

def controls():
    m=3
    z=[Q(),Q(1,32)]
    inc=[Q(k,16) for k in range(16)]
    a,b=successor_budget(z,m),successor_budget(inc,m)
    assert a["delta"]<0<b["delta"]
    # Same T and same entropy of each harmonic, different signed trace (the pair force itself is translation invariant).
    r=[Q(),Q(1,7),Q(3,7)]
    shift=[x+Q(1,5) for x in r]
    assert transverse(r,m)==transverse(shift,m)
    assert budget(r,m)["signed_trace"]!=budget(shift,m)["signed_trace"]
    # Gram average fails if harmonic variance is silently erased.
    s=budget([Q(1,7)]*3,m)
    assert s["mean_conditional_linear_entropy"]==0 and s["harmonic_discard_debt"]>0
    # A slope interval crossing a positive fold or a negative origin cusp.
    pos=slope_range(Q(1,3),Q(1,100),m);neg=slope_range(Q(),Q(1,100),m)
    assert pos==(Q(-2,3),Q()) and neg==(Q(-2,3),Q(2,3))
    # Chamber exact affine work, then outside chamber failure of frozen derivative.
    x=Q(1,9);y=Q(2,9)
    assert kernel(y,m)-kernel(x,m)==slope(x,m)*(y-x)
    y=Q(5,9)
    assert kernel(y,m)-kernel(x,m)!=slope(x,m)*(y-x)
    return dict(decrease=a,increase=b,phase_translation=[budget(r,m),budget(shift,m)],
                deterministic_phase=s,positive_wall=pos,negative_wall=neg)

def run():
    return dict(scope="source-marked Gram entropy, radix spectral flux and signed fold stress; not physical EHHS",
                controls=controls(),native=[native([(3,3),(5,2)],7,[1,2,3]),
                        native([(3,2),(5,3)],11,[1,2,5]),
                        native([(3,3),(5,3)],17,[1])])

if __name__=="__main__":
    print(json.dumps(run(),default=str,sort_keys=True,separators=(",",":")))
