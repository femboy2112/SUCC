"""Exact rational checks of GCF-01–06. No zeta-zero or digit inputs."""
from fractions import Fraction as F
import json
from pathlib import Path

C = {1: 4, 4: -2, 5: -1, 6: -1}
D = {1: 4, 2: 4, 3: 4, 4: 2, 5: 1}
K = 16

def block_direct(x, k):
    return sum((F(c, 16**(k+1)) / (x+8*k+j) for j,c in C.items()), F(0))

def block_mixture(x, k, p=2):
    # Integrate (x+8k+j+u)^(-p) exactly with respect to u in [0,1].
    return sum((F(d, 16**(k+1)*(p-1)) *
                ((x+8*k+j)**(1-p) - (x+8*k+j+1)**(1-p))
                for j,d in D.items()), F(0))

def bracket(x, p=2, kmax=K):
    lo = sum((block_mixture(x,k,p) for k in range(kmax)),F(0))
    return lo, lo + F(1,16**kmax)/(x+8*kmax+1)**p

def factor_and_moments():
    poly = {}
    for j,d in D.items():
        poly[j] = poly.get(j,0)+d
        poly[j+1] = poly.get(j+1,0)-d
    assert {j:c for j,c in poly.items() if c} == C
    # BF-08's two observer charts evaluated independently of C.
    for z in (F(0),F(1,19),F(1,3),F(1,2),F(7,8),F(23,29),F(1)):
        h=z**2-2*z+2
        alpha=1/(4*h)
        qrad=(1-z)/(4*h)
        prad=z/(4*(2-z*z))
        assert z*(alpha+qrad-prad)==sum(c*z**j for j,c in C.items())/(16-z**8)
    c_mom = [sum(c*j**i for j,c in C.items()) for i in range(3)]
    assert c_mom == [0,-15,-89]
    q = F(1,16)
    geo0 = 1/(1-q)
    geo1 = q/(1-q)**2
    geo2 = q*(1+q)/(1-q)**3
    assert -240*geo1-89*geo0 == -112
    # Independent unnormalized raw second moment expansion, not variance addition.
    gmean, g2 = (1-q)*geo1, (1-q)*geo2
    jmean = sum(F(j*d,15) for j,d in D.items())
    j2 = sum(F(j*j*d,15) for j,d in D.items())
    umean, u2 = F(1,2), F(1,3)
    mean=8*gmean+jmean+umean
    second=64*g2+j2+u2+16*gmean*jmean+16*gmean*umean+2*jmean*umean
    assert (mean, second, second-mean**2)==(F(7,2),F(55,3),F(73,12))
    return {"signed_moments":[0,-112], "c_moments":c_mom,"BF_chart_exact_points":7,
            "mean":str(mean),"second":str(second),"variance":str(second-mean**2)}

def check_resolvent():
    xs = [F(0),F(1,17),F(1),F(5,2),F(8),F(32),F(512),F(8192)]
    points=[]
    counts=0
    for x in xs:
        for k in range(K):
            assert block_direct(x,k)==block_mixture(x,k)
            counts+=1
        lo,hi=bracket(x)
        # Sufficient interval inclusion for both analytic bounds.
        assert lo >= 1/(x+F(7,2))**2
        assert hi <= 1/(x+1)**2
        point={"x":str(x),"T_mid_decimal":format(float((lo+hi)/2),".16g"),
               "T_rational_width_decimal":format(float(hi-lo),".6g")}
        if x:
            clo,chi=bracket(x,3)
            dl,dh=4*x*clo/hi,4*x*chi/lo
            assert dl>=4*x/(x+F(7,2))
            assert dh<=4*x/(x+1)
            # Taylor alternating through first and second moments.
            assert lo >= 1/x**2-7/x**3
            assert hi <= 1/x**2-7/x**3+55/x**4
            assert hi <= 1/x**2
            assert 1-x*x*lo <= 7/x
            point["dimension_mid_decimal"]=format(float((dl+dh)/2),".12g")
        points.append(point)
    # Independent scalar reference: Machin formula for pi (classical);
    # alternating arctan bounds, not a proof of the BBP identity.
    def atan_bracket(z, n=40):
        partial=sum(((-1)**k*z**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
        other=partial+(-1)**n*z**(2*n+1)/F(2*n+1)
        return min(partial,other),max(partial,other)
    l5,h5=atan_bracket(F(1,5))
    l239,h239=atan_bracket(F(1,239))
    pi_lo,pi_hi=16*l5-4*h239,16*h5-4*l239
    lo,hi=bracket(F(0))
    assert lo <= pi_lo/16 <= pi_hi/16 <= hi
    return {"partial_blocks_exact": counts,"rational_points":points,
            "machin_interval_inside_tail_interval": True}

def check_radial():
    # For r^b, -Delta_(2+2m)r^b = -b(b+2m)r^(b-2).
    # Under W_m, the planar angular operator has coefficient
    # -(b+m)^2 + m². Check both without numerical differentiation.
    cases=0
    for m in range(7):
        for b in range(-5,13):
            assert -b*(b+2*m)==-(b+m)**2+m*m
            cases+=1
    # Check source cancellation order by exact first nonzero derivatives.
    mutations = [{1:1}, C, {1:1,2:-2,3:1}]
    dims=[]
    for poly in mutations:
        moments=[sum(c*(-j)**i for j,c in poly.items()) for i in range(5)]
        first=next(i for i,m in enumerate(moments) if m)
        assert moments[first]>0
        dims.append(2*(first+1))
    assert dims==[2,4,6]
    return {"radial_coefficient_cases":cases,"mutant_dimensions":dims}

def receipt():
    return {"status":"exact rational identities and finite interval controls",
            "factor_and_moments":factor_and_moments(),
            "resolvent":check_resolvent(),"radial":check_radial(),
            "limitations":"Point certificates do not prove universal arithmetic conjectures; proofs in MANUSCRIPT.md. Display decimals only."}

if __name__ == "__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
