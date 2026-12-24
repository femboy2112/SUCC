"""Certified finite native shadow-character boxes; no external digit input.

Default includes two calibration cohorts and a larger untouched depth.
The raw phase floors, strict interval bounds and vacuum order are retained.
"""
from fractions import Fraction as Q
from math import factorial
import json
import probe as u

SCALE=2**48
P=Q(3141592653589793,10**15)
DEC=10**9


def atan_bounds(z):
    s=sum(((-1)**k*z**(2*k+1)/ (2*k+1) for k in range(16)),Q())
    return s,s+z**33/33


def verify_pi():
    a,b=atan_bounds(Q(1,5))
    c,d=atan_bounds(Q(1,239))
    assert P-Q(1,10**15)<16*a-4*d<16*b-4*c<P+Q(1,10**15)


def floor_phase(n):
    # Discard only integer parts of each already transported source term.
    # The sum of downward floor errors is in [0,4n/SCALE).
    total=0
    for j in range(1,n+1):
        for a,d in u.lanes(j):
            total+=((a*pow(16,n-j,d)%d)*SCALE)//d
    return total%SCALE, Q(4*n,SCALE)+u.native_remainder_bound(n,n)


def trig(z):
    # z measured in turns. Taylor in [-pi,pi], certified by |x|<4.
    z=(z+Q(1,2))%1-Q(1,2)
    x=2*P*z
    c=sum(((-1)**k*x**(2*k)/factorial(2*k) for k in range(13)),Q())
    s=sum(((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(12)),Q())
    # Taylor degree 24 for both (sin's degree 24 coefficient is zero).
    return c,s,Q(4**25,factorial(25))+Q(1,10**15)


def char_box(phases,h):
    x=y=err=Q()
    for z,delta in phases:
        c,s,e=trig(h*z)
        x+=c;y+=s;err+=e+7*abs(h)*delta
    A=len(phases)
    x,y,err=x/A,y/A,err/A
    def bracket(v):
        lo=(v-err)*DEC
        hi=(v+err)*DEC
        return [lo.numerator//lo.denominator, -((-hi.numerator)//hi.denominator)]
    re,im=bracket(x),bracket(y)
    def minabs(a):
        return 0 if a[0]<=0<=a[1] else min(abs(a[0]),abs(a[1]))
    def maxabs(a):
        return max(abs(a[0]),abs(a[1]))
    return {"re":re,"im":im,"scale":DEC,
            "modulus_squared":[minabs(re)**2+minabs(im)**2,maxabs(re)**2+maxabs(im)**2],
            "modulus_squared_scale":DEC**2}


def calibrate():
    verify_pi()
    for n in (1,2,3,7,13,31):
        lo,delta=floor_phase(n)
        x=u.direct_prefix(n,n)%1
        gap=(x-Q(lo,SCALE))%1
        assert gap <= Q(4*n,SCALE) < delta
    for z,c0,s0 in ((Q(),1,0),(Q(1,4),0,1),(Q(1,2),-1,0),(Q(3,4),0,-1)):
        c,s,e=trig(z)
        assert abs(c-c0)<=e and abs(s-s0)<=e
    assert char_box([(Q(),Q())],1)["modulus_squared"][0] <= DEC**2
    assert char_box([(Q(),Q()),(Q(1,2),Q())],1)["modulus_squared"][1] <= 8


def run():
    calibrate()
    # M and starts fixed by native activation, not selected from phase results.
    M=u.cohort_bank([(3,1)])
    old=u.periodic_shadow(lambda j:u.shell_force(j,3,1),9)
    results=[]
    for q in (81,729,6561):
        first=(q+7)//8+M
        g,L,v=u.vacuum_labels(q,M,first)
        omega=Q(v[0]%g,q)
        O=pow(16,first,old.denominator)*old%1
        rows=[]
        native=[]
        residual=[]
        for i,w in enumerate(v):
            n=first+i*M
            lo,delta=floor_phase(n)
            phase=Q(lo,SCALE)
            j=(w-v[0]%g)//g
            # Complete all unselected real-lifted source, including binary
            # and integer carries, by subtracting exact selected completion.
            r=(phase-O-Q(w,q))%1
            resonant=(r+Q(j,L))%1
            assert (phase-O-omega)%1==resonant
            native.append((phase,delta))
            residual.append((resonant,delta))
            rows.append([n,w,j,lo,str(delta)])
        results.append({"q":q,"g":g,"L":L,"start":first,"M":M,
                        "old_completed_phase":str(O),"omega":str(omega),
                        "native_coefficients":{str(h):char_box(native,h) for h in (1,2,3)},
                        "resonant_coefficients":{str(h):char_box(residual,h) for h in (1,2,3)},
                        "rows_n_w_j_floor_error":rows})
    return {"scale":SCALE,"method":"exact modular floors + signed native tail + rational Taylor boxes",
            "holdout":"q=6561 was fixed before the common run, no fitting; shared source","cohorts":results}


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
