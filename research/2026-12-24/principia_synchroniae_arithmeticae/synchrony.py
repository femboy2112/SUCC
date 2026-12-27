"""Native marked BBP/Gamma/Aphex transport; exact rational probes, no digit oracle.

All phase arguments are in turns on a lift, not silently reduced torus characters.
All kinetic metrics are arithmetic model metrics, not physical EHHS units.
"""
from fractions import Fraction as Q
from math import factorial, floor, gcd, prod
from pathlib import Path
from functools import lru_cache
import importlib.util
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

D = load("syn_duck", ROOT/"observational_succ/duck_bbp.py")
C = load("syn_cyclotomic", HERE.parent/"principia_cyclotomiae_reciprocae/cyclotomic.py")
RG = load("syn_rg", ROOT/"research/2026-12-23/principia_reciprocitatis_geometricae/probe.py")
I, N = RG.I, RG.N
IR = HERE.parent/"principia_redistributionis_informationis"
sys.path.insert(0, str(IR))
try:
    P = load("syn_poles", IR/"poles.py")
finally:
    sys.path.pop(0)
B = 16

def nat(n, minimum=0):
    if type(n) is not int or n < minimum:
        raise ValueError("integer domain")
    return n

def bounded_source(J):
    nat(J, 1)
    lo, hi = D.tail_interval(0, J)
    assert lo == sum((C.force(j)/B**(j+1) for j in range(J)), Q())
    return lo, hi-lo

def mellin_exchange(n,k,g,q,p):
    """Exact integer moments of the signed *measure* transfer.
    For real Mellin frequency omega, the identical measure is evaluated
    at (a*x)^(i*omega), not replaced by its zero moment.
    """
    nat(n);nat(k,1);nat(g,1);nat(p);q=Q(q)
    out=[]
    for d,c in P.LANES:
        values=[Q(factorial(p)*c*B**(g-1-j),B)*(
                    Q(1,(8*(n+j)+d+1)**(p+1))-
                    Q(1,(8*(n+j+k)+d+1)**(p+1)))
                for j in range(g)]
        v=sum(values,Q())
        assert v*c>0
        out.append(dict(offset=d,weight=c,block_moments=values,
                        source_moment=v,SUCC=-q*v,FUCC=q*v))
    total=sum((row["source_moment"] for row in out),Q())
    assert total==P.weighted_mellin(n,k,g,p)
    assert sum((r["SUCC"]+r["FUCC"] for r in out),Q())==0
    return dict(power=p,lanes=out,source_moment=total,SUCC=-q*total,FUCC=q*total)

def phase_block(n, k, g, h, J):
    """RG convention: source, U and X are 1/16 of canonical Duck values."""
    nat(n); nat(k,1); nat(g,1); nat(J,n+k+g)
    h = Q(h); q = h/B**g
    A, eps = bounded_source(J)
    mass = P.weighted_mellin(n,k,g)
    strict = I.block(n,k,g)["signed"]
    assert mass == -strict == RG.rectangle(n,k,g)["mass"] > 0
    def endpoint(t):
        return D.lifted_orbit(t)/B, A*Q(B)**t/B
    def lag(t):
        a,c = endpoint(t); b,d = endpoint(t+k)
        return b-a, (d-c)-(b-a), d-c, (B**(t+k)-B**t)*Q(1,B)
    s,f,x,e = lag(n)
    s1,f1,x1,e1 = lag(n+g)
    assert s1 == B**g*s+strict and f1 == B**g*f-strict
    assert q*x1 == h*x and q*e1 == h*e
    assert q*s1-h*s == -q*mass and q*f1-h*f == q*mass
    # Exact full phase equality for every shared future in the certified interval.
    # Keep coefficient signed even when h<0, and individual signed lane boxes.
    per_lane=[]
    for d,c in P.LANES:
        low, high = P.lane_box(0,J,d,c)
        partial = sum((Q(c,8*j+d+1)/B**(j+1) for j in range(J)),Q())
        per_lane.append(dict(offset=d,weight=c,partial=partial,
                             future_box=[low-partial,high-partial]))
    return dict(n=n,k=k,g=g,h=h,q=q,J=J,source_partial=A,
                shared_unknown=[Q(),eps],lane_residuals=per_lane,
                marked_block=[C.lanes(n+j) for j in range(g)]+[C.lanes(n+k+j) for j in range(g)],
                raw_lags=[s,s1],raw_decks=[floor(s),floor(s1)],
                future_lag_centers=[f,f1],complete_lag_centers=[x,x1],
                lag_future_coefficients=[e,e1],
                completed_phase=h*x,phase_unknown_coefficient=h*e,
                accrued_phase_increment=-q*mass,future_phase_increment=q*mass,
                gamma_mass=mass, signed_block=strict,
                mellin_exchange=[mellin_exchange(n,k,g,q,p) for p in range(4)],
                signed_source_ticks=I.block(n,k,g)["raw"])

def poly_mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r

def gamma_signature(n,k,g,scale):
    """Exact exponents of a normalized native density up to its leading scalar.

    The observed x is scale*x_native. First exponent a/scale, first gap
    3/scale. The remaining polynomial retains every source mark via inputs.
    """
    nat(n);nat(k,1);nat(g,1); scale=Q(scale)
    if scale<=0: raise ValueError("positive calibration")
    P0=[4,0,0,-2,-1,-1]
    lag=[1]+[0]*(8*k-1)+[-1]
    block=[0]*(8*(g-1)+1)
    for j in range(g):block[8*j]=B**(g-1-j)
    p=poly_mul(poly_mul(P0,lag),block)
    out=[(Q(8*n+1+i)/scale,Q(v,p[0])) for i,v in enumerate(p) if v]
    assert out[1][0]-out[0][0]==3/scale and out[1][1]==Q(-1,2)
    return out

def gamma_calibration(n,k,g,powers=(1,2,3)):
    """Certified TV cap and integer moments of the literal calibrated Gamma filter."""
    nat(n);nat(k,1);nat(g,1)
    a=8*n+1; c=8*(g-1)+5+8*k
    mass=P.weighted_mellin(n,k,g)
    rect=RG.rectangle(n,k,g)
    assert mass==rect["mass"]==-I.block(n,k,g)["signed"]
    # Rectangle probability before x integration. Lambda mass = 2V/(16 a^3) Z.
    volume=sum(w*d*K for _,d,K,w in RG.components(k,g))
    z=mass*8*a**3/volume
    assert Q(a,a+c)**3<=z<=1
    out=[]
    for p in powers:
        nat(p,1)
        m=P.integer_response(n,k,g,p)
        parent,_=RG.integer_mellin(n,k,g,p)
        assert m==parent and Q(a,a+c)**p<=m<=1
        out.append([p,m])
    return dict(n=n,k=k,g=g,a=a,C=c,mass=mass,rectangle_volume=volume,
                rectangle_mean=rect["mean"],Z=z,TV_cap=1-z,
                universal_TV_cap=1-Q(a,a+c)**3,
                log_variance_debt_bound="(log(1+C/a))^2/4",
                integer_moment_ratios=out,signature=gamma_signature(n,k,g,a))

def gamma(n,k):
    nat(n);nat(k,1)
    return factorial(n)*factorial(n+k)

def shift_bank(state,n,k,g):
    """Raw Gamma coefficient transport, bilateral signed labels (u,d).
    Phases are separately exact unit-modulus turns; no complex rounding.
    """
    nat(n);nat(k,1);nat(g)
    ratio=Q(gamma(n,k),gamma(n+g,k))
    return {(u,d-g):(ratio*x,ratio*y) for (u,d),(x,y) in state.items()}

def energy(state,n,k):
    """K/(2*pi^2), imported continuum circle normalization.
    The invariant signed harmonic is h*=u*16^(n+d), not the readout u*16^d.
    """
    G=gamma(n,k)
    if any(type(u) is not int or not u or u%B==0 or type(d) is not int for u,d in state):
        raise ValueError("primitive signed labels")
    return sum(((u*Q(B)**(n+d))**2*G**2*(x*x+y*y)
                for (u,d),(x,y) in state.items()),Q())

def phase_twists(state,n,k,g,J):
    """Phase arguments for diagonal source rotations, kept as exact turns."""
    return {key:phase_block(n,k,g,Q(key[0])*Q(B)**key[1],J)["accrued_phase_increment"]
            for key in state}

def bank_receipt(state,n,k,g,J):
    nat(g,1)
    v=shift_bank(state,n,k,g)
    assert Q(gamma(n+g,k),gamma(n,k))==1/I.gamma_pair_ratio(n,k,g)
    assert energy(v,n+g,k)==energy(state,n,k)
    assert {(u,d+g):(x*Q(gamma(n+g,k),gamma(n,k)),y*Q(gamma(n+g,k),gamma(n,k)))
            for (u,d),(x,y) in v.items()}==state
    readout={key:p for key,p in v.items() if key[1]>=0}
    memory={key:p for key,p in v.items() if key[1]<0}
    E=energy(v,n+g,k); R=energy(readout,n+g,k); M=energy(memory,n+g,k)
    assert E==R+M
    return dict(n=n,k=k,g=g,initial=state,final=v,phase_turns=phase_twists(state,n,k,g,J),
                invariant_energy_div_2pi2=E,readout_energy=R,memory_energy=M)

def tick_signature(h,D):
    nat(D,1)
    if type(h) is not int:raise ValueError("signed integer harmonic")
    a=Q(h,D)
    return dict(h=h,D=D,turn=a,observed_turn=a%1,order=D//gcd(h,D),winding=floor(a))

def atom_pair(h,D,L):
    nat(L,1)
    a=tick_signature(h,D);b=tick_signature(L*h,L*D)
    assert a["observed_turn"]==b["observed_turn"] and a["order"]==b["order"]
    # The fixed domain metric H_D has D^2 in front of the *same* chord.
    return dict(a=a,b=b,fixed_h_refinement=tick_signature(h,L*D),
                same_angle_kinetic_multiplier=L*L,
                same_angle_inverse_green_multiplier=Q(1,L*L),
                aliased_atom=tick_signature(h+D,D))

def green(z):
    z=list(z)
    if not z:raise ValueError("nonempty empirical population")
    return sum((C.B2(x-y) for x in z for y in z),Q())/len(z)**2

def aphex(z):
    return green(z)-green([B*x for x in z])/B**2

def lag_chart(start,N0,k,J):
    nat(start);nat(N0,1);nat(k,1);nat(J,start+N0+k)
    A,eps=bounded_source(J)
    z=[(B**k-1)*B**(start+i)*A for i in range(N0)]
    error=[(B**k-1)*B**(start+i)*eps for i in range(N0)]
    nextrow=(B**k-1)*B**(start+N0)*A
    assert [B*x for x in z]==z[1:]+[nextrow]
    G=green(z); T=aphex(z); G1=green(z[1:]+[nextrow])
    assert T==N.transverse(z,B)
    edge=Q(N0-1,2*N0*N0)
    assert abs(G1-G)<=edge
    assert abs(T-(1-Q(1,B*B))*G)<=edge/B**2
    err=2*sum(error,Q())/N0
    terr=Q(15,16)*err
    return dict(start=start,N=N0,k=k,J=J,source_partial=A,shared_unknown=[Q(),eps],
                lag_centers=z,lag_errors=error,last_center=nextrow,
                last_error=(B**k-1)*B**(start+N0)*eps,
                global_green=G,aphex_transverse=T,shifted_green=G1,
                green_interval=[max(Q(),G-err),min(Q(1,6),G+err)],
                aphex_interval=[max(Q(),T-terr),min(N.cap(B),T+terr)],
                boundary_cap=edge/B**2)

def serial(x):
    if isinstance(x,Q):return str(x)
    if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [serial(v) for v in x]
    return x
