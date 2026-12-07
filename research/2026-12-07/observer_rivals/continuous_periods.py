"""Exact interpolation and discrete Fourier checks for the real period curve."""
from fractions import Fraction
import json

from mirror_energy_probe import arbitrary_period_minimum


def fold(value):
    u = value % 1
    return u * (1-u)


def periodic_part(x, radix):
    ratio = Fraction(2,radix)
    u, weight, acc = x % 1, Fraction(1), Fraction(0)
    visited = {}
    while u and u not in visited:
        visited[u] = (acc,weight)
        acc += weight * fold(u)
        weight *= ratio
        u = (radix*u) % 1
    if not u:
        return acc
    before, startweight = visited[u]
    if startweight == weight:
        raise ValueError("noncontracting, nonzero periodic tail")
    return before+(acc-before)/(1-weight/startweight)


def summed(x, radix):
    """Evaluate the all-scale series directly on a rational argument."""
    total = periodic_part(x,radix)
    j = 1
    while x >= radix**j:
        total += Fraction(radix,2)**j * fold(x / radix**j)
        j += 1
    return (total + x*Fraction(2,2**j)
            - x*x*Fraction(2*radix,(2*radix-1)*(2*radix)**j))


def curve(x, radix):
    x = Fraction(x)
    return (1-Fraction(1,2*radix))*summed(x,radix)/x**2


def finite_transform(radix, depth):
    n = radix**depth
    data = [periodic_part(Fraction(k,n),radix) for k in range(n)]
    checks = {}
    for denominator, cosines, sine_squared in [(2,[1,-1],1),(4,[1,0,-1,0],Fraction(1,2))]:
        if n%denominator:
            continue
        index = n//denominator
        observed = sum(v*cosines[j%denominator] for j,v in enumerate(data))/n
        numerator, power, scale = 1, radix, 2*radix
        while index%power == 0:
            numerator += scale
            power *= radix
            scale *= 2*radix
        predicted = -Fraction(numerator,2*n*n) / sine_squared
        assert observed == predicted
        checks[str(index)] = str(observed)
    return checks


def run():
    base = 16
    integers = 300
    for p in range(1,integers+1):
        assert curve(Fraction(p),base) == arbitrary_period_minimum(p,base)
    rescalings = 0
    for p in (1,5,37,43,73,255,256,257,272):
        for k in range(8):
            x = Fraction(p,base**k)
            assert curve(x,base) == (2*base)**k * arbitrary_period_minimum(p,base)
            rescalings += 1
    repeating = {}
    for x in (Fraction(1,3),Fraction(37,43),Fraction(73,37),Fraction(42,43)):
        y = curve(x,base)
        assert curve(base*x,base) == y/(2*base)
        repeating[str(x)] = str(y)
    cusp_checks = 0
    for x0,m in ((Fraction(1),0),(Fraction(37,16),1),(Fraction(73,256),2)):
        for length in range(m+1,20):
            h = Fraction(1,base**length)
            linear = Fraction(2*base-2,2*base-1)*Fraction(2,base)**length
            bound = 2**(m+1)*h+Fraction((2*base)**m,2*base-1)*h*h
            changes = [summed(x0+sign*h,base)-summed(x0,base) for sign in (-1,1)]
            assert all(abs(c-linear)<=bound for c in changes)
            if length>=m+4:
                assert all(c>0 for c in changes)
            cusp_checks += 2
    for length in range(3,22):
        h=Fraction(1,2**length)
        for sign in (-1,1):
            # Grid values forced by the discrete table without requiring series convergence.
            forced = 4**length * arbitrary_period_minimum(2**length+sign,2)
            assert forced == curve(1+sign*h,2)
            assert abs(forced-1)<=8*h
    return {"radix":base,"integer_interpolations":integers,"terminating_rescalings":rescalings,
            "repeating_rational_values":repeating,"two_sided_cusp_enclosures":cusp_checks,
            "binary_discontinuity_grid_checks":38,
            "exact_discrete_fourier":{str(base**k):finite_transform(base,k) for k in (1,2,3)}}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
