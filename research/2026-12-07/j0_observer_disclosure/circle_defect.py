"""Audit the two real channels against independently calculated BBP signals."""
from fractions import Fraction as F
import json


def pair(a,t):
    q = 1-t+a*t*t
    p = 1+(a-1)*t*t
    return p/q, ((2*(a-1)*t)*q-p*(2*a*t-1))/q


def run():
    authentic = F(1,2)
    params = {F(i,j) for j in (2,3,5,7,11,17) for i in range(1,3*j) if 4*i>j}
    clock_grid = {F(0),F(1)} | {F(i,j) for j in (7,13,37) for i in range(1,j)}
    interior_tests = endpoint_tests = 0
    for a in params:
        for t in clock_grid:
            f, g = pair(a,t)
            defect = f*f+g*g-2
            assert defect == 2*(1-2*a)*(f-1)**2
            assert g*g+(4*a-1)*(f-(4*a-2)/(4*a-1))**2 == 4*a/(4*a-1)
            if 0 < t < 1:
                assert (defect==0) == (a==authentic)
                assert 2*defect/(f-1)**2 == 4*(1-2*a)
                interior_tests += 1
            else:
                assert f==1 and g==1-2*t and defect==0
                endpoint_tests += 1
    for t in clock_grid:
        f,g = pair(authentic,t)
        x=t-1
        re = (1-x*x)/(1+x*x)
        im = 2*x/(1+x*x)
        assert (f-g)/2 == re and -(f+g)/2 == im
        assert f*f<=2
    squared_maxima = 0
    for s in (F(2,3),F(5,7),F(1),F(4),F(7,9)):
        t=1/(1+s)
        f,g=pair(s*s,t)
        assert g==0 and f==1+1/(1+2*s)
        squared_maxima += 1
    assert pair(authentic,F(1,2))==(F(7,5),F(1,5))
    assert pair(F(1),F(1,2))==(F(4,3),F(0))
    assert pair(F(3,4),F(1,2))==(F(15,11),F(1,11))
    return {"interior_discriminations":interior_tests, "neutral_aliases":endpoint_tests,
            "exact_oriented_Cayley_points":len(clock_grid),
            "rational_turning_point_checks":squared_maxima, "midpoint_genuine":["7/5","1/5"]}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
