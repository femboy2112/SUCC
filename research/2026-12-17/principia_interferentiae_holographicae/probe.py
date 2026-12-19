"""Exact envelope receipts and character algebra for the native Weyl bridge.

Trigonometric gate evaluations in tests are calibration only.
Receipts use integer/fraction envelopes, not floating estimates.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, prod
from itertools import product, combinations
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('rank_parent',
    Path(__file__).resolve().parent.parent/'principia_rank_adelici/probe.py')
ar=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)
pl=ar.pl
E=(1,2,4,8)
SCALE=10**9


def aperture(B):
    K=1
    while K<B*B*B.bit_length()**2:
        K*=16
    return K


def upper_ppb(num,den,K):
    # ||phase|| = num/den; rigorous sin(pi x)>=2x.
    if num==0:
        return SCALE
    a=den*den*SCALE
    b=4*K*K*num*num
    return min(SCALE,(a+b-1)//b)


def lower_ppb(num,den,K):
    # Using cos x>=1-x²/2 and pi<22/7.
    # 1-Phi <= 4*pi²*K²*dist² (conservative).
    a=4*22**2*K*K*num*num*SCALE
    b=7**2*den*den
    return max(0,SCALE-(a+b-1)//b)


def nearest_rational(num,den,Q):
    x=F(num,den)
    f=x.limit_denominator(Q)
    return abs(x-f)


def grid_harmonics(K,M):
    """Exact averaged Fourier polynomial numerator, denominator K².
    Only surviving frequencies are listed; they are not evaluated
    at a fitted phase. Uniform grid projection is a geometric sum."""
    return {h:K-abs(h) for h in range(-(K-1),K) if h%M==0}


def phase_rows(B):
    ps,M=ar.bank(B)
    z=pl.literal(B)[1][B:2*B]
    y=ar.shadow_y(B,M)
    ar.verify_shadow(B,y,ps,M)
    return ps,M,z,ar.shifted(z,M,y)


def shell(z,K,Q):
    B=len(z)
    D=lcm(*(x.denominator for x in z))
    cuts=[[s*int(x*D)%D for s in E] for x in z]
    bright0=brightbank=coarse_lo=0
    count=16*B*B
    full=bright_abs=0
    for n,row in enumerate(cuts):
        for m in range(n,B):
            mul=(1 if n==m else 2)
            exposure=mul*(B-m)
            for x,w in product(row,cuts[m]):
                p=(x-w)%D
                d=min(p,D-p)
                l=D-4*d
                full+=exposure*l
                gate=upper_ppb(d,D,K)
                near=nearest_rational(p,D,Q)
                best=upper_ppb(near.numerator,near.denominator,K)
                bright0+=mul*gate
                brightbank+=mul*best
                coarse_lo+=mul*lower_ppb(d,D,16)
                bright_abs+=exposure*abs(l)*gate
    def ceildiv(a,b): return (a+b-1)//b
    return {
      'zero_center_fine_bright_mean_upper_ppb':ceildiv(bright0,count),
      'any_rational_center_fine_bright_mean_upper_ppb':ceildiv(brightbank,count),
      'zero_center_coarse_bright_mean_lower_ppb':coarse_lo//count,
      'normalized_full_action_floor_ppb':full*SCALE//(4*D*B**3),
      'normalized_bright_abs_action_upper_ppb':ceildiv(bright_abs,4*D*B**3),
    }


def top_bound(ps,squared=False):
    return prod((1+F(1,p*p if squared else p) for p in ps),start=F(1))-1


def receipt():
    out=[]
    for B in (16,32,64,128,256):
        ps,M,z,shadow=phase_rows(B)
        K=aperture(B)
        Q=isqrt(isqrt(B**3))
        gmax,_=ar.order_receipt(B,ps,M)
        assert M//gmax>=K or B==16 # tiny finite bank need not reach aperture
        out.append(dict(B=B,primes=len(ps),K=K,Q=Q,
            minimum_active_grid_bits=(M//gmax).bit_length(),
            reference_bright_exactly_1_over_K=(M//gmax>=K),
            rank_full_order_remainder_upper_ppb=pl.ceilppb(top_bound(ps)),
            pair_active_order_remainder_upper_ppb=pl.ceilppb(top_bound(ps,True)/4),
            literal=shell(z,K,Q),null_anchor_preserving_shadow=shell(shadow,K,Q)))
    return out


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
