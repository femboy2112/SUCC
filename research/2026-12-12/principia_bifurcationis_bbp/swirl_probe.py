"""Exact rational checks and separate high-precision endpoint smoke tests."""
from fractions import Fraction as F
from math import comb
import json
import mpmath as mp


def beta_int(m, k):
    # integral_0^1 t^m (1-t)^(k-1) dt, m>=0, k>=1
    v = F(1,m+1)
    for j in range(1,k):
        v *= F(j,m+j+1)
    return v


def mass_bounds(m, J=32):
    p = sum((F(1,8*2**j*(m+2*j+2)) for j in range(J)),F(0))
    p_hi = p + F(1,4*2**J*(m+2*J+2))
    q = sum(((-1)**j*beta_int(m,2*j+2)/4 for j in range(J)),F(0))
    rem = beta_int(m,2*J+2)/4
    return p,p_hi,q,q+rem # J even: alternating lower bound


def root_bounds(m):
    p0,p1,q0,q1 = mass_bounds(m)
    r0,r1=q0/p1,q1/p0
    assert 0<r0<=r1<1
    D=2**30
    def locate(r):
        a,b=0,D
        while b-a>1:
            c=(a+b)//2
            if c**m*r.denominator <= D**m*r.numerator:
                a=c
            else:
                b=c
        return a,b
    lo,_=locate(r0); _,hi=locate(r1)
    v0,v1=F(lo,D),F(hi,D)
    assert v0**m<=r0<=r1<=v1**m
    return v0,v1


def exact():
    checks=0
    for d in range(1,121):
        for j in range(d+1):
            v=F(j,d); t=2*v/(1+v*v); s=2*v*v/(1+v*v)
            assert s==v*t and t*t+(1-s)**2==1
            assert 2*(1-t)-(1-s)**2==(1-t)**2
            assert 2*s-t*t==s*s
            assert (t-s)**2+2*(t-s)==2*t*(1-s)
            # square proof of the sharp separation upper bound
            assert (1+t-s)**2<=2
            # reflected pairing: parameter (1-v)/(1+v)
            v2=(1-v)/(1+v)
            assert 2*v2/(1+v2*v2)==1-s
            assert 2*v2*v2/(1+v2*v2)==1-t
            # ratios for depth tilts are v^m (including endpoints)
            for m in (1,2,5,12):
                assert s**m==v**m*t**m
            checks+=1
    roots=[]
    for m in (1,2,4,16,64,256,1024,4096):
        v0,v1=root_bounds(m)
        roots.append(dict(m=m,lower=str(v0),upper=str(v1),width=str(v1-v0)))
    return dict(rational_parameter_cases=checks,tilt_ratio_checks=checks*4,root_brackets=roots)


def smoke():
    mp.mp.dps=50
    P=lambda t:t/(4*(2-t*t))
    Q=lambda t:(1-t)/(4*(1+(1-t)**2))
    out=[]
    for m in (4,16,64,256,1024,4096,16384,65536,262144,1048576):
        m=mp.mpf(m)
        # For x=m(1-t), t^m <= exp(-x). Beyond 200 the omitted
        # integrals are below the displayed numerical precision.
        end=min(m,mp.mpf(200))
        def moment(f,a,b):
            cuts=sorted(set([a,b]+[mp.mpf(x) for x in (1,4,16,64,128) if a<x<b]))
            return mp.quad(lambda x:mp.power(1-x/m,m)*f(1-x/m),cuts)/m
        pm=moment(P,mp.mpf(0),end); qm=moment(Q,mp.mpf(0),end)
        v=mp.exp(mp.log(qm/pm)/m)
        t=2*v/(1+v*v); s=v*t
        xp=m*(1-t); xq=m*(1-s)
        ov=moment(P,mp.mpf(0),xp)/pm+moment(Q,xq,end)/qm
        assert 0<ov<1 and xp<xq<end
        out.append(dict(m=int(m),m_mass_ratio=mp.nstr(m*qm/pm,13),v=mp.nstr(v,16),
                        overlap=mp.nstr(ov,13),scaled_overlap=mp.nstr(2*m*ov/mp.log(m)**2,13)))
    return out

if __name__=='__main__':
    print(json.dumps(dict(**exact(),smoke=smoke()),indent=2))
