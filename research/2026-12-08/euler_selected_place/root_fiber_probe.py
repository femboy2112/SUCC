"""Exact finite controls for the aperture on one mixed-difference clock fiber."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm
import json


def forcing(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def window_energy(points,width):
    shorter = min(width,1-width)
    total = 0
    for p in points:
        for q in points:
            d = abs(p-q)
            total += max(0,shorter-min(d,1-d))
    return total/len(points)**2-shorter*shorter


def finite_control():
    b,L = 256,16
    points = [F(i,L)+F(j,L*b) for i in range(L) for j in range(L)]
    observed = Counter((b*x)%1 for x in points)
    assert observed==Counter({F(i,L):L for i in range(L)})
    blind = window_energy(points,F(1,L))
    visible = window_energy(points,F(1,b))
    assert blind==0 and visible>0
    # At frequency L all the positive-index factors have phases in [0,1/17].
    assert F(L-1,b-1)<F(1,6)
    return {"states":len(points),"wrong_aperture_energy":str(blind),
            "stride_aperture_energy":str(visible),"frequency_16_phase_bound":"1/17"}


def authentic_shells():
    width=2**80
    low=isqrt(5*width**2)
    small_lo=F(3*width-low-1,2*width)
    small_hi=F(3*width-low,2*width)
    phase=[F(0)]
    history=[1]
    lowbits=[0]
    shifted=0
    for n in range(1,520):
        r=forcing(n)
        shifted=(16*shifted+r)%1
        h=lcm(history[-1],3,2*n-1)
        phase.append(F((h*shifted).__floor__(),h))
        history.append(h)
        residue=r.numerator*pow(r.denominator,-1,128)%128
        lowbits.append((16*lowbits[-1]+residue)%128)
    results=[]
    for B in (65,127,193,257):
        picked=[n for n in range(B,2*B)
                if (lowbits[n+3]-lowbits[n+2]-lowbits[n+1]+lowbits[n])%128==0]
        assert picked==[n for n in range(B,2*B) if n%8==5]
        grid=history[2*B-1]
        vals=[int(phase[n]*grid) for n in picked]
        distances=[min(abs(p-q),grid-abs(p-q)) for p in vals for q in vals]
        def mean_overlap(c):
            threshold=c.numerator*grid
            return F(sum(max(0,threshold-c.denominator*z) for z in distances),
                     len(distances)*c.denominator*grid)
        lo=mean_overlap(small_lo)-small_hi**2
        hi=mean_overlap(small_hi)-small_lo**2
        assert 0<lo<=hi and hi-lo<F(1,10**18)
        results.append({"B":B,"selected_clocks":len(picked),"energy_millionths":[
            (10**6*lo).__floor__(),(10**6*hi).__ceil__()]})
    return results


if __name__=='__main__':
    print(json.dumps({"rational_negative_control":finite_control(),
                      "one_root_class_golden_energy":authentic_shells()},indent=2))
