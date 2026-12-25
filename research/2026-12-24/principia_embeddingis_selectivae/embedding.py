"""Selected rational real embedding, exact CRT + Gamma real-screen decoder.
No true selected rational phase is passed to the decoder.
"""
from fractions import Fraction as Q
from math import ceil, floor, gcd, lcm, prod
from functools import lru_cache
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("embedding_parent", HERE.parent/"principia_decorrelationis_gammae/decorrelation.py")
DG = importlib.util.module_from_spec(sp)
sp.loader.exec_module(DG)
V, C, B = DG.V, DG.C, DG.B

def oddpart(n):
    return n // (n & -n)

def circ(x):
    return abs(Q(x)-round(Q(x)))

@lru_cache(None)
def odd_lattice(J):
    V.S.nat(J, 1)
    L = lcm(*(oddpart(8*n+a) for n in range(J) for a in (1,4,5,6)),
            *(15*oddpart(8*J+a) for a in (1,4,5,6)))
    packet = DG.prime_packet(J, 0)
    P = prod(z["p"] for z in packet)
    assert L%P == 0 and gcd(P,L//P)==1
    return L, P, L//P

def rails(s,k,J):
    m=B**k-1
    D=B**max(J-s,0)
    u=Q(m*(B-1)*C.U(J,4*(J-s))%D,D) if D>1 else Q()
    packet=[dict(**z, component=Q(m*(B-1)*pow(B,s,z["p"])*z["residue"]%z["p"],z["p"]))
            for z in DG.prime_packet(J,0)]
    L,P,M=odd_lattice(J)
    return dict(D=D, dyadic=u, L=L, P=P, M=M, marks=packet,
                base=(u+sum((z["component"] for z in packet),Q()))%1)

def screen(s,k,j,J):
    # A separate real source certificate; do not use upper(J) to center it.
    h=0
    while B**h<j+1:h+=1
    K=J+2*h+4
    low,width=V.C.aperture(K)
    d=V.C.aperture(J)[1]
    lo,hi=V.real_defect_bound(J)
    c=low+width/2+d*(lo+hi)/2
    e=(width+d*(hi-lo))/2
    m=B**k-1
    q=[m*(B**(s+j)-B**(s+i)) for i in range(j+1)]
    return dict(K=K, source_lower=low, source_unknown=[Q(),width],
                normalized_gap=[lo,hi], delta=d, center=c, radius=e,
                centers=[qi*c for qi in q], radii=[qi*e for qi in q])

def decode(base,M,centers,radii,a,j):
    """Decode x in base+Z/M from consecutive screens i=a..a+L.
    Each screen concerns H_i x mod 1, H_i=(b^j-b^i)/(b-1).
    Return explicit non-certification, not a guessed branch.
    """
    base=Q(base)%1
    if len(centers)!=len(radii) or len(centers)<2 or not 0<=a<=j-len(centers)+1:
        raise ValueError("consecutive nonempty edge window")
    if M<1 or gcd(B,M)!=1 or min(radii)<0:
        raise ValueError("invalid odd residual or radius")
    L=len(centers)-1
    R=max(radii)
    result=dict(a=a,edges=L,max_radius=R,wrap_bound=4*R*(B+1),
                gap_left=4*R*M,gap_right=B**(L-1),wraps=[])
    if result["wrap_bound"]>=1:
        return dict(**result,status="uncertified_wrap")
    intervals=[]
    for i in range(L):
        c=(centers[i]-centers[i+1])%1
        e=radii[i]+radii[i+1]
        intervals.append((c-e,c+e))
    l,u=intervals[-1]
    for i in range(L-2,-1,-1):
        l0,u0=intervals[i]
        n0,n1=ceil(B*l0-u),floor(B*u0-l)
        if n0!=n1:
            return dict(**result,status="inconsistent" if n0>n1 else "uncertified_wrap")
        n=n0
        l,u=max(l0,(l+n)/B),min(u0,(u+n)/B)
        if l>u:return dict(**result,status="inconsistent")
        result["wraps"].append((a+i,n))
    shift=(B**a*base)%1
    z0,z1=ceil(M*(l-shift)),floor(M*(u-shift))
    result.update(refined=[l,u], lattice_range=[z0,z1])
    if z0!=z1:
        return dict(**result,status="inconsistent" if z0>z1 else "uncertified_lattice")
    t=(z0*pow(B**a,-1,M))%M if M>1 else 0
    x=(base+Q(t,M))%1
    errors=[circ((B**j-B**i)//(B-1)*x-c) for i,c in enumerate(centers,a)]
    if any(e>r for e,r in zip(errors,radii)):
        return dict(**result,status="inconsistent")
    return dict(**result,status="unique",selected=x,unknown_odd_index=t,errors=errors,
                uniform_gap_certified=4*R*M<B**(L-1))

def row(s,k,j,a=0,L=None):
    V.S.nat(s);V.S.nat(k,1);V.S.nat(j,1)
    if L is None:L=j-a
    if not 0<=a<a+L<=j:raise ValueError("invalid window")
    m=B**k-1
    J=V.C.critical(m*B**(s+j))
    if J is None or J<1:raise ValueError("positive critical cut required")
    r=rails(s,k,J); z=screen(s,k,j,J)
    d=decode(r["base"],r["M"],z["centers"][a:a+L+1],z["radii"][a:a+L+1],a,j)
    # DIRECT AUDIT ONLY, after decode. Preserve unobserved complementary marks.
    raw=m*(B-1)*B**s*V.upper(J)
    actual=raw%1
    assert (r["D"]*r["L"]*actual).denominator==1
    assert DG.project_primary(actual,2)==r["dyadic"]
    assert all(DG.project_primary(actual,p["p"])==p["component"] for p in r["marks"])
    assert (r["M"]*(actual-r["base"])).denominator==1
    assert abs(V.upper(J)-z["center"])<=z["radius"]
    if d["status"]=="unique":
        assert d["selected"]==actual
        center=m*(B-1)*B**s*z["center"]
        radius=m*(B-1)*B**s*z["radius"]
        n0,n1=ceil(center-radius-actual),floor(center+radius-actual)
        assert n0<=floor(raw)<=n1
        d["raw_winding_range"]=[n0,n1]
        if n0==n1:d["raw_selected"]=actual+n0
    # Unselected alternative is a mathematical control, never a source mutation.
    mutant=(actual+Q(1,r["M"]))%1
    mismatch=[i for i in range(a,a+L+1)
              if circ((B**j-B**i)//(B-1)*mutant-z["centers"][i])>z["radii"][i]]
    if r["M"]>1 and d.get("uniform_gap_certified"):assert mismatch
    # Independent signed source lanes, not merged into an invented point tail.
    lanes=[]
    for off,w in V.S.P.LANES:
        lo,hi=V.S.P.lane_box(0,z["K"],off,w)
        p=sum((Q(w,8*n+off+1)/B**(n+1) for n in range(z["K"])),Q())
        lanes.append(dict(offset=off,weight=w,partial=p,future=[lo-p,hi-p]))
    return dict(s=s,k=k,j=j,J=J,rails=r,screen=z,decode=d,audit_raw=raw,
                audit_selected=actual,unselected_control=mutant,control_rejected_at=mismatch,
                signed_lane_remainders=lanes)

def lag(s,k,j,r,h=1):
    """Sew actual chronological rows with J'−J=r, and i'−i=r at fixed depth."""
    V.S.nat(r,1)
    if h==0:raise ValueError("nonzero harmonic")
    x=row(s,k,j)
    jp=j+1
    while V.C.critical((B**k-1)*B**(s+jp))<x["J"]+r:jp+=1
    y=row(s,k,jp)
    assert y["J"]==x["J"]+r
    if any(z["decode"]["status"]!="unique" or "raw_selected" not in z["decode"] for z in (x,y)):
        return dict(status="uncertified_rows",rows=[x,y])
    i=max(0,j//2-r); ip=i+r
    H=lambda j,i:(B**j-B**i)//(B-1)
    xp=H(j,i)*x["decode"]["raw_selected"]
    yp=H(jp,ip)*y["decode"]["raw_selected"]
    phase=h*(yp-xp)
    J=x["J"];m=B**k-1;mult=h*m*(B**(j-i)*(B**(jp-j)-1)-(B**r-1))
    packet=DG.phase_packet(J,r,phase,mult,s+i)
    depth=J-s-i
    assert depth==y["J"]-s-ip
    if depth>0:
        D=B**depth
        assert Q(packet["crt"]["phase2"])==Q(-h*m*(C.U(J+r,4*depth)-C.U(J,4*depth))%D,D)
    qx=m*(B**(s+j)-B**(s+i));qy=m*(B**(s+jp)-B**(s+ip))
    force_rows=[dict(J=t,force=DG.S.gamma_force(t),lanes=DG.S.gamma_lanes(t)) for t in range(J,J+r)]
    upper_motion=-sum((z["force"]/B**(z["J"]+1) for z in force_rows),Q())
    decoded_upper=x["decode"]["raw_selected"]/(m*(B-1)*B**s)
    gamma_block=(qy-B**r*qx)*decoded_upper+qy*upper_motion
    assert yp==B**r*xp+gamma_block
    lo0,hi0=x["screen"]["normalized_gap"];lo1,hi1=y["screen"]["normalized_gap"]
    # Actual lag = decoded lag - h*(qy*d1*g1-qx*d0*g0), gaps correlated.
    dx=x["screen"]["delta"];dy=y["screen"]["delta"]
    e0=qx*dx*lo0-qy*dy*hi1;e1=qx*dx*hi0-qy*dy*lo1
    errors=sorted([h*e0,h*e1])
    assert phase==h*(qy*V.upper(y["J"])-qx*V.upper(J))
    return dict(status="unique",s=s,k=k,j=j,next_j=jp,i=i,next_i=ip,r=r,h=h,
                raw_lag=phase,mod_lag=phase%1,dyadic_depth=depth,packet=packet,
                signed_source_lag_correction=errors, gamma_block=gamma_block,
                gamma_forces=force_rows,upper_motion=upper_motion,rows=[x,y])
