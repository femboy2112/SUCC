"""Euler-Green and Newton current transport of the native selected Aphex rail.
All numerical certificates are exact rational. No normality limit assumed.
"""
from fractions import Fraction as Q
from math import floor
from pathlib import Path
from functools import lru_cache
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("umbra_selective",HERE.parent/"principia_vacui_selectivi/selective.py")
S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
V=S.V;B=S.B

def ngrid(M):
    V.S.nat(M,2)
    return M

def zeros(M):return [Q() for _ in range(M)]
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),Q())
def norm1(a):return sum(map(abs,a),Q())

@lru_cache(None)
def green(M):
    """Kernel of H_M^-1 with counting measure normalized by 1/M."""
    ngrid(M)
    return tuple(Q(a*a,M*M)-Q(a,M)+Q(M*M-1,6*M*M) for a in range(M))

def lap(a):
    return [2*x-a[(i-1)%len(a)]-a[(i+1)%len(a)] for i,x in enumerate(a)]

def vertex_hamiltonian(a):
    M=ngrid(len(a))
    return scale(lap(a),Q(M*M,2))

def deposit(x,M):
    """Continuous two-vertex partition of unity. Raw x is kept by callers."""
    ngrid(M);z=M*Q(x);k=floor(z);t=z-k;a=k%M
    out=zeros(M);out[a]+=1-t;out[(a+1)%M]+=t
    return out

def spline(x,M):
    return dot(green(M),deposit(x,M))

def euler_chart(M):
    G=green(M);assert sum(G,Q())==0
    assert vertex_hamiltonian(G)==[Q(M-1)]+[Q(-1)]*(M-1)
    rows=[]
    for a,g in enumerate(G):
        for t in (Q(0),Q(2,7),Q(1,2),Q(13,17),Q(1)):
            x=Q(a+t,M)
            # General Bernoulli-scale Aphex identity by independent formula.
            b2=lambda q:(q%1)**2-(q%1)+Q(1,6)
            assert spline(x,M)==b2(x)-b2(M*x)/M**2
        rows.append(dict(a=a,green=g,forward_difference=G[(a+1)%M]-g,
                         hamiltonian_charge=M-1 if a==0 else -1))
    return dict(M=M,trace=G[0],zero_mean=sum(G,Q()),vertices=rows)

def kinetic_mass(p):
    """Poisson solve and exact Newton primitive for one probability histogram."""
    M=ngrid(len(p));p=list(map(Q,p));assert sum(p,Q())==1
    u=[x-Q(1,M) for x in p];rho=scale(u,M)
    G=green(M)
    psi=[sum((G[(a-v)%M]*u[v] for v in range(M)),Q()) for a in range(M)]
    assert vertex_hamiltonian(psi)==rho and sum(psi,Q())==0
    primitive=[];c=Q()
    for x in u:c+=x;primitive.append(c)
    assert c==0
    mean=sum(primitive,Q())/M;current=[x-mean for x in primitive]
    ds=[psi[(a+1)%M]-psi[a] for a in range(M)]
    assert ds==scale(current,Q(-2,M))
    energy=dot(u,psi)
    assert energy==Q(M,2)*dot(ds,ds)==Q(2,M)*dot(current,current)
    assert energy>=0
    collision=M*dot(p,p)-1
    # lambda_max<=2M², lambda_min>=8 (sin(pi/M)>=2/M).
    assert Q(collision,2*M*M)<=energy<=Q(collision,8)
    return dict(p=p,rho_defect=rho,potential=psi,cumulative=primitive,
                current=current,edge_gradient=ds,energy=energy,collision=collision)

def pair_deposit(turns,M):
    """Actual pair correlation of a single phase cloud."""
    z=list(map(Q,turns));N=len(z)
    if N==0:raise ValueError("nonempty cloud")
    p=zeros(M)
    for x in z:
        for y in z:p=add(p,deposit(x-y,M))
    return scale(p,Q(1,N*N))

def shifted_histogram(turns,M,retain=True):
    """Exactly integrate the common shift u in [0,1) grid-cell units.
    Independent sorted-event implementation, not a pairwise sum."""
    ngrid(M);z=list(map(Q,turns));N=len(z)
    if not N:raise ValueError("nonempty cloud")
    events={Q(0):[],Q(1):[]};counts=[0]*M;marks=[]
    for i,x in enumerate(z):
        y=M*x;k=floor(y);t=y-k;a=k%M
        counts[a]+=1;marks.append(dict(i=i,raw=x,cell=k,a=a,t=t))
        if t:events.setdefault(1-t,[]).append(a)
    cuts=sorted(events);energy=collision=Q();averaged=zeros(M);charts=[]
    for left,right in zip(cuts,cuts[1:]):
        for a in events[left]:
            counts[a]-=1;counts[(a+1)%M]+=1
        p=[Q(c,N) for c in counts];w=right-left
        q=kinetic_mass(p)
        cor=[sum((p[(i+d)%M]*p[i] for i in range(M)),Q()) for d in range(M)]
        assert dot(green(M),cor)==q["energy"]
        averaged=add(averaged,scale(cor,w))
        energy+=w*q["energy"];collision+=w*q["collision"]
        if retain:charts.append(dict(left=left,right=right,event_cells=events[left],
                                     correlation=cor,**q))
    assert averaged==pair_deposit(z,M)
    assert energy==dot(green(M),averaged) and collision==M*averaged[0]-1
    return dict(M=M,N=N,marks=marks,charts=charts,pair_distribution=averaged,
                energy=energy,collision=collision)

def native_distribution(native,M):
    N=native["N"];p=scale(deposit(0,M),N);error=Q()
    for row in native["rows"]:
        for pair in row["pairs"]:
            x=pair["phase"];p=add(p,add(deposit(x,M),deposit(-x,M)))
            error+=min(Q(1),M*pair["selected_phase_error"][1])
    p=scale(p,Q(1,N*N));err=2*error/N**2
    assert sum(p,Q())==1 and all(p[v]==p[-v%M] for v in range(M))
    return dict(M=M,P=p,energy=dot(green(M),p),collision=M*p[0]-1,
                coordinate_error=err,l1_error=2*err,collision_error=M*err)

def selected_window(s,N,k,M=B):
    """Native one-cut-per-row distribution against a single certified cloud."""
    n=V.boundary_energy(s,N,k);p=native_distribution(n,M)
    m=B**k-1;A=n["source_partial"];delta=n["shared_unknown"][1]
    z=[m*B**(s+i)*A for i in range(N)]
    a=shifted_histogram(z,M)
    # Both common source and independent selected row reference are bounded.
    ec=Q()
    for j in range(1,N):
        for i in range(j):
            ec+=min(Q(1),M*m*(B**(s+j)-B**(s+i))*delta)
    ec*=Q(2,N*N)
    for x,y in zip(p["P"],a["pair_distribution"]):
        assert abs(x-y)<=p["coordinate_error"]+ec
    lo=max(Q(),p["collision"]-p["collision_error"],a["collision"]-M*ec)
    hi=min(Q(M-1),p["collision"]+p["collision_error"],a["collision"]+M*ec)
    assert lo<=hi
    if M==B:assert p["energy"]==n["boundary_energy"] and a["energy"]==V.S.aphex(z)
    return dict(s=s,N=N,k=k,M=M,reference=p,certified_cloud=a,
                common_cut=n["J_cert"],common_partial=A,common_unknown=n["shared_unknown"],
                common_signed_lanes=V.endpoint_box(n["J_cert"],1),
                common_coordinate_error=ec,selected_collision_range=[lo,hi],
                selected_aphex_range=n["selected_range"],native_source=n)

def edge_primitive(x,M,a):
    """Integral of M*1_cell_a along the raw turn from 0 to x."""
    x=Q(x);q=floor(x);r=M*(x-q)
    return q+max(Q(),min(Q(1),r-a))

def current(x,y,M):
    """Exact finite Newton flux, including complete turns and subcell crossings."""
    x=Q(x);y=Q(y);J=[edge_primitive(y,M,a)-edge_primitive(x,M,a) for a in range(M)]
    v=sub(deposit(y,M),deposit(x,M))
    assert v==[J[(a-1)%M]-J[a] for a in range(M)]
    assert sum(J,Q())==M*(y-x)
    assert norm1(J)==M*abs(y-x)
    g=green(M);work=sum((J[a]*(g[(a+1)%M]-g[a]) for a in range(M)),Q())
    assert work==spline(y,M)-spline(x,M)
    return dict(x=x,y=y,raw_displacement=y-x,current=J,divergence=v,
                green_work=work,integer_decks=[floor(x),floor(y)])

def fold_push(fine,M,b=B):
    assert len(fine)==b*M
    p=zeros(M)
    for a,x in enumerate(fine):p[a%M]+=x
    return p

def restrict(fine,M,b=B):
    assert len(fine)==b*M
    p=zeros(M)
    for a,x in enumerate(fine):p=add(p,scale(deposit(Q(a,b*M),M),x))
    return p

def compare_cut_transport(s,N,k,M=B,retain=True):
    """Exact distributional Newton equation on the native triangular cut array."""
    n=V.boundary_energy(s,N,k);P=native_distribution(n,M);F=native_distribution(n,B*M)
    assert restrict(F["P"],M)==P["P"]
    push=fold_push(F["P"],M)
    by={r["j"]:r for r in n["rows"]};first=zeros(M);last=zeros(M);Jsum=zeros(M)
    total_kick=Q();rows=[]
    for j in range(1,N):
        ps=by[j]["pairs"];x=ps[0]["phase"]
        first=add(first,add(deposit(x,M),deposit(-x,M)))
        if j==N-1:
            for p in ps:
                x=B*p["phase"];last=add(last,add(deposit(x,M),deposit(-x,M)))
            continue
        ladder=S.ladder_step(s,k,j);H=ladder["endpoint_kick"]
        assert H>=0
        # VA's critical width and normalized upper-gap bound.
        assert H<=Q(20736,j)
        for i,p in enumerate(ps):
            old=B*p["phase"];new=by[j+1]["pairs"][i+1]["phase"]
            kick=H*(1-Q(1,B**(j-i)))
            assert new==old-kick
            jp=current(old,new,M);jm=current(-old,-new,M)
            Jsum=add(Jsum,add(jp["current"],jm["current"]));total_kick+=kick
            if retain:rows.append(dict(i=i,j=j,source_cut=ladder["J"],next_cut=ladder["J1"],
                                      endpoint_kick=H,signed_lanes=ladder["signed_gamma_lanes"],
                                      raw_kick=kick,old_crt=p["crt"],new_crt=by[j+1]["pairs"][i+1]["crt"],
                                      positive=jp,negative=jm))
    div=[Jsum[(a-1)%M]-Jsum[a] for a in range(M)]
    rhs=scale(add(sub(first,last),div),Q(1,N*N))
    assert sub(P["P"],push)==rhs
    cap=Q(4*(N-1),N*N)+4*M*total_kick/N**2
    assert norm1(rhs)<=cap<=Q(4+4*M*20736,N)
    return dict(s=s,N=N,k=k,M=M,coarse=P,fine=F,pushed=push,first_boundary=first,
                last_boundary=last,raw_current=Jsum,current_divergence=div,
                signed_difference=rhs,l1=norm1(rhs),exact_cap=cap,total_kick=total_kick,
                uniform_cap=Q(4+4*M*20736,N),rows=rows)

def periodic_control(M=B,cycles=4):
    """Nonlocked two-cycle under x -> b*x on the circle; defeats stationarity."""
    V.S.nat(cycles,1)
    z=[Q(1,B+1),Q(B,B+1)]*cycles
    a=shifted_histogram(z,M)
    f=pair_deposit(z,B*M)
    assert fold_push(f,M)==a["pair_distribution"]
    assert a["collision"]>0 and a["energy"]>0
    return dict(phases=z,coarse=a,fine=f,push=fold_push(f,M))

# Exact Q(zeta_16) arithmetic: zeta^8=-1. No floating FFT certificate.
def root(h):
    k=h%16;p=zeros(8);p[k%8]=Q(1 if k<8 else -1)
    return p

def mul(a,b):
    p=zeros(8)
    for i,x in enumerate(a):
        for j,y in enumerate(b):p[(i+j)%8]+=x*y*(1 if i+j<8 else -1)
    return p

def dft16(a,h):
    if len(a)!=16:raise ValueError("sixteen-channel witness")
    p=zeros(8)
    for i,x in enumerate(a):p=add(p,scale(root(h*i),x))
    return p

def alias_channels(hist):
    """Exact Fourier positivity witnesses and inverse-Hamiltonian spectral sum.
    hist is the genuine common-shift cloud, never the inconsistent row cloud."""
    assert hist["M"]==16 and hist["charts"]
    P=hist["pair_distribution"];total=zeros(8);channels=[]
    for h in range(16):
        amplitude=dft16(P,h)
        witness=zeros(8)
        for r in hist["charts"]:
            mag=mul(dft16(r["p"],h),dft16(r["p"],-h))
            witness=add(witness,scale(mag,r["right"]-r["left"]))
        assert amplitude==witness
        inv=scale(dft16(green(16),h),Q(1,16))
        if h:
            lam=scale(sub(scale(root(0),2),add(root(h),root(-h))),Q(16**2,2))
            assert mul(inv,lam)==root(0)
        else:assert inv==zeros(8)
        value=mul(amplitude,inv);total=add(total,value)
        channels.append(dict(h=h,positive_square_integral=amplitude,
                             inverse_kinetic=inv,energy=value))
    assert total==scale(root(0),hist["energy"])
    assert sum((r["positive_square_integral"][0] for r in channels),Q())==16*P[0]
    return dict(channels=channels,total=total,energy=hist["energy"])

def modular_charge_chart():
    """Boundary-centered primitive = midpoint of the adjacent vertex Green values."""
    G=green(B);rows=[]
    for a in range(B):
        C=S.primitive(a);c=S.centered(a)
        assert C==B**2*(G[a]+G[(a+1)%B])/2
        assert 2*c==B**2*(G[(a+1)%B]-G[a])
        rows.append(dict(a=a,C=C,c=c,left=G[a],right=G[(a+1)%B]))
    assert lap([r["C"] for r in rows])==[Q(B-2)]+[Q(-2)]*(B-2)+[Q(B-2)]
    assert lap([r["c"] for r in rows])==[Q(-B)]+[Q()]*(B-2)+[Q(B)]
    return rows

def collision_bounds(s,N,k):
    """Rational source-selected lower/upper bounds via single collision rail.
    This never claims the collision defect tends to zero."""
    a=selected_window(s,N,k);lo,hi=a["selected_collision_range"]
    energy_range=[lo/(2*B*B),hi/8]
    orig=a["selected_aphex_range"]
    intersection=[max(energy_range[0],orig[0]),min(energy_range[1],orig[1])]
    assert intersection[0]<=intersection[1]
    a.update(collision_energy_range=energy_range,combined_energy_range=intersection)
    return a

def chronological_refinement(alpha,s,N,k,r):
    """Exact Euler refinement ladder on one completed rational source cloud.
    Uniform-in-r boundary estimate extends identically to every real alpha."""
    V.S.nat(s);V.S.nat(N,1);V.S.nat(k,1);V.S.nat(r,1)
    m=B**k-1
    z=[m*B**(s+i)*Q(alpha) for i in range(N)]
    b2=lambda q:(q%1)**2-(q%1)+Q(1,6)
    # No array of size b^r required; evaluate B2 directly.
    E=lambda M,zz:sum((b2(x-y)-b2(M*(x-y))/M**2 for x in zz for y in zz),Q())/N**2
    base=E(B,z);terms=[E(B,[B**l*x for x in z]) for l in range(r)]
    direct=E(B**r,z);normalizer=sum((Q(1,B**(2*l)) for l in range(r)),Q())
    assert direct==sum((Q(t,B**(2*l)) for l,t in enumerate(terms)),Q())
    cap=sum((Q(4)*green(B)[0]*min(Q(l,N),Q(1))/B**(2*l) for l in range(r)),Q())
    assert abs(direct-normalizer*base)<=cap<=Q(4)*green(B)[0]*B**2/(N*(B**2-1)**2)
    return dict(s=s,N=N,k=k,r=r,alpha=Q(alpha),base=base,terms=terms,
                direct=direct,normalizer=normalizer,boundary_cap=cap)
