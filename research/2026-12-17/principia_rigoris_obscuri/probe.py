"""Exact source/Gamma moments and conservative dark transport envelopes."""
from fractions import Fraction as F
from math import lcm,isqrt
from itertools import product
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('hi_parent',
    Path(__file__).resolve().parent.parent/'principia_interferentiae_holographicae/probe.py')
hi=importlib.util.module_from_spec(spec)
spec.loader.exec_module(hi)
ar=hi.ar
pl=hi.pl
E=hi.E
SCALE=hi.SCALE
POLES=((F(3,8),2),(F(4,8),1),(F(5,8),1))


def force_mix(n):
    a=F(n)-F(7,8)
    rows=[(a,a+d,F(w,8)*(1/a-1/(a+d))) for d,w in POLES]
    r=sum(x[2] for x in rows)
    assert r==pl.r(n)
    return r,[(a,b,w/r) for a,b,w in rows]


def gamma_moments(n):
    _,rows=force_mix(n)
    mean=sum(p*n*(1/a+1/b) for a,b,p in rows)
    second=sum(p*n*n*(2/a**2+2/b**2+2/(a*b)) for a,b,p in rows)
    # Convolution contracts L1, exponential density derivative
    # integrates at most 2/lambda. Rates lambda=a/n,b/n <=1.
    l1=min(F(2),sum(p*2*((n-a)/a+(n-b)/b) for a,b,p in rows))
    return mean,second-mean**2,l1


def gamma_envelope_ppb(num,den,K):
    # From e<16 and geometric denominator, |G|<=min(1,1/K²dist²).
    if num==0:
        return SCALE
    a=den*den*SCALE
    b=K*K*num*num
    return min(SCALE,(a+b-1)//b)


def dark_envelope_ppb(num,den,J):
    return SCALE-hi.lower_ppb(num,den,J)


def shell(z,K,Q):
    B=len(z)
    D=lcm(*(x.denominator for x in z))
    cuts=[[s*int(x*D)%D for s in E] for x in z]
    full=gamma_upper=gamma_mean=defect_upper=late_upper=0
    for n,row in enumerate(cuts):
        for m in range(n,B):
            mul=1 if n==m else 2
            exposure=mul*(B-m)
            for i,j in product(range(4),repeat=2):
                p=(row[i]-cuts[m][j])%D
                d=min(p,D-p)
                l=D-4*d
                full+=exposure*l
                near=hi.nearest_rational(p,D,Q)
                gate=gamma_envelope_ppb(near.numerator,near.denominator,K)
                dark=dark_envelope_ppb(d,D,K)
                gamma_mean+=mul*gate
                # Integer scaled |L| times upper bound on dark factor
                # times upper bound on the maximum Gamma packet.
                gamma_upper+=exposure*abs(l)*dark*gate
                late_upper+=exposure*abs(l)*hi.upper_ppb(d,D,K)
                if m+1<B:
                    child=(cuts[n+1][i]-cuts[m+1][j])%D
                    q=16*p%D
                    # |E|<=|L|*(Phi_K(theta')+Phi_K(16 theta)),
                    # additionally <=|L| because both Phi in [0,1].
                    cost=min(SCALE,hi.upper_ppb(min(child,D-child),D,K)
                                      +hi.upper_ppb(min(q,D-q),D,K))
                    defect_upper+=exposure*abs(l)*cost
    def ceildiv(a,b): return (a+b-1)//b
    return dict(full_action_floor_ppb=full*SCALE//(4*D*B**3),
        gamma_packet_mean_envelope_upper_ppb=ceildiv(gamma_mean,16*B*B),
        gamma_resolved_dark_abs_action_upper_ppb=ceildiv(gamma_upper,4*D*B**3*SCALE),
        selected_transport_defect_abs_upper_ppb=ceildiv(defect_upper,4*D*B**3),
        selected_late_record_abs_upper_ppb=ceildiv(late_upper,4*D*B**3))


def receipt():
    result=[]
    for B in (16,32,64,128,256):
        ps,M,z,shadow=hi.phase_rows(B)
        K=hi.aperture(B)
        Q=isqrt(isqrt(B**3))
        r,rows=force_mix(B)
        mu,var,l1=gamma_moments(B)
        result.append(dict(B=B,K=K,Q=Q,
            n_squared_force_floor_ppb=pl.floors(B*B*r),
            scaled_source_mean_floor_ppb=pl.floors(mu),
            scaled_source_variance_floor_ppb=pl.floors(var),
            gamma_density_l1_upper_ppb=pl.ceilppb(l1),
            literal=shell(z,K,Q),null_anchor_preserving_shadow=shell(shadow,K,Q)))
    return result


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
