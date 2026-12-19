"""Rational interval comparisons. No zero coordinates, no RH assumption."""
from fractions import Fraction as F
from math import comb, factorial, ceil
from functools import lru_cache
import importlib.util
import sys
from pathlib import Path
import json
spec = importlib.util.spec_from_file_location("vol_scaling_source", Path(__file__).resolve().parents[1]/"principia_frobenii_scaling_site/probe.py")
P = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = P
spec.loader.exec_module(P)
I, S = P.I, P.S


@lru_cache(None)
def polynomial(m):
    """Normalized C(2Rv) in v on [0,1] using centered overlap."""
    coeff = [F(0)]*(4*m+2)
    for j in range(m+1):
        w = 2*sum((F((-1)**(i+j)*comb(m,i)*comb(m,j),2*i+2*j+1)
                   for i in range(m+1)), F(0))
        a,b=2*m+2*j+1,2*m-2*j
        for k in range(a+1):
            for l in range(b+1):
                coeff[k+l] += w*(-1)**k*comb(a,k)*comb(b,l)
    z=coeff[0]
    return tuple(t/z for t in coeff)


def poly_eval(c,v):
    y=I.of(0)
    for t in reversed(c):
        y=y*v+t
    return y


@lru_cache(None)
def moment(c,j):
    return sum((t/F(k+j+1) for k,t in enumerate(c)),F(0))


def laplace(c,t):
    """Integral_0^1 C(v) exp(-t v) dv, t>=0, 0<=C<=1."""
    t=F(t)
    bound=sum(abs(x) for x in c)
    if t<16:
        s=F(0);power=F(1)
        for j in range(160):
            s+=power*moment(c,j)
            power*=-t/(j+1)
            if abs(power)*bound<F(1,10**27):
                return I.bounds(s-abs(power)*bound,s+abs(power)*bound)
        raise AssertionError("Taylor precision")
    exp=P.exponential(-t)
    s=F(0);correction=F(0);partial=F(0)
    for j,cj in enumerate(c):
        partial+=t**j/F(factorial(j))
        if cj:
            weight=cj*F(factorial(j))/t**(j+1)
            s+=weight
            correction+=weight*partial
    return I.of(s)-exp*correction


def pole_integral(c,R):
    # C normalized. 8R * integral_0^1 cosh(Rv) C(v) dv.
    s=F(0)
    for j in range(40):
        s+=R**(2*j)*moment(c,2*j)/factorial(2*j)
    tail=sum(abs(x) for x in c)*R**80/F(factorial(80))/(1-R**2/F(81*82))
    return 8*R*I.bounds(s-tail,s+tail)


def source(c,R,mode="original"):
    out=I.of(0);contacts=[]
    H=2*R
    for p in P.primes(3**ceil(H)):
        k=1
        while True:
            u=k*P.logint(p)
            if u.lo>H*S:break
            assert u.hi<H*S
            weight=P.logint(p)*P.invsqrt(p)**k if mode!="wrong_half" else P.logint(p)*F(1,p**k)
            out+=2*weight*poly_eval(c,u/H)
            contacts.append(p**k)
            k+=1
    return out,sorted(contacts)


def fake6_delta(c,R):
    assert P.logint(6).hi<2*R*S
    return -2*P.logint(6)*P.invsqrt(6)*poly_eval(c,P.logint(6)/(2*R))


def matched_delta(c,R):
    # Entire conductor-25 odd Gamma^2 matched pair FS-09, Q_M - Q_E.
    # Only here: 7<exp(2R)<8 => all n=2..7 accounted for.
    assert P.logint(7).hi<2*R*S<P.logint(8).lo
    re=((5+I.of(5).sqrt())/10).sqrt()
    k2=(1-re)/(1+re);k=k2.sqrt()
    coef={2:2*k,3:-2*k,4:-1-k2,5:I.of(0),6:2*(1+k2),7:2*k}
    delta={n:-2*b*P.logint(n)*P.invsqrt(n)*poly_eval(c,P.logint(n)/(2*R)) for n,b in coef.items()}
    return sum(delta.values(),I.of(0)),delta


@lru_cache(None)
def gamma_constant():
    # Same elementary harmonic bound as FS-03, refined independently in n.
    pi=16*P.atan(F(1,5))-4*P.atan(F(1,239))
    logpi=I(P.log_ratio(F(pi.lo,2*S)).lo,P.log_ratio(F(pi.hi,2*S)).hi)+P.logint(2)
    n=65536
    hn=sum((I.of(F(1,k)) for k in range(1,n+1)),I.of(0))
    euler=hn-16*P.logint(2)+I.bounds(-F(1,2*n),-F(1,2*(n+1)))
    return -euler-pi/2-3*P.logint(2)-logpi


def evaluate(m,R,K=2048):
    R=F(R);H=2*R;c=polynomial(m)
    assert m>=2
    E1=-2*c[2]/H**2
    E2=24*c[4]/H**4
    assert E1>0 and E2>0
    d=tuple(-j*t for j,t in enumerate(c)) # dilation variation at fixed u
    pole=pole_integral(c,R)
    dpole=pole_integral(d,R)
    arch=gamma_constant()
    darch=I.of(0)
    for k in range(K):
        a=F(4*k+1,2)
        arch+=F(2)/a-2*H*laplace(c,a*H)
        darch-=2*H*laplace(d,a*H)
    a=F(4*K+1,2)
    # 2 sum (E1/a^3 - E2/a^5) <= remainder <= 2 sum E1/a^3.
    low=E1/(2*a*a)-2*E2*(1/a**5+1/(8*a**4))
    high=2*E1*(1/a**3+1/(4*a*a))
    arch+=I.bounds(max(F(0),low),high)
    darch+=I.bounds(-4*E1*(1/a**3+1/(4*a*a)), -E1/(a*a)+8*E2*(1/a**5+1/(8*a**4)))
    prime,marks=source(c,R)
    dprime,_=source(d,R)
    wrong,_=source(c,R,"wrong_half")
    return dict(m=m,R=str(R),K=K,E1=str(E1),E2=str(E2),marks=marks,
                pole=pole,arch=arch,prime=prime,value=pole+arch-prime,
                wrong_half_delta=prime-wrong,fake6_delta=fake6_delta(c,R),
                aperture_stress=dpole+darch-dprime,stress_terms=[dpole.display(12),darch.display(12),dprime.display(12)])


def render(record):
    return {k:v.display(12) if isinstance(v,I) else v for k,v in record.items()}


def run():
    # Predeclared discriminators: same-aperture rival, changed aperture,
    # and source mutation positive/negative/null. No positivity inferred globally.
    rows=[evaluate(m,R) for m,R in [(3,1),(6,1),(3,F(39,40)),(2,1)]]
    base,deep,narrow,_=rows
    assert base["value"].lo>0 and deep["value"].lo>0
    assert base["aperture_stress"].lo>0
    assert deep["value"].hi<base["value"].lo
    assert narrow["value"].hi<base["value"].lo
    assert all(r["fake6_delta"].hi<0<r["wrong_half_delta"].lo for r in rows)
    # Exact equal L2 variance: m=6, R*=sqrt(9/5), versus m=3,R=1.
    # Rational enclosure and conservative derivative budget on [1,3/2].
    R0=F(134164078649987,10**14)
    dr=F(1,10**14)
    assert (R0-dr)**2<F(9,5)<(R0+dr)**2
    row=evaluate(6,R0)
    # |D_R c(u)| <= u^2 E1 <= 7 u^2, support u<=3.
    # Pole<=2268, Gamma<=158, prime<=9450, so |partial_R E|<12000.
    err=12000*dr
    equal_width=row["value"]+I.bounds(-err,err)
    assert 0<equal_width.lo<equal_width.hi<base["value"].lo
    md,terms=matched_delta(polynomial(3),F(1))
    assert terms[6].hi<0 and terms[5].lo==terms[5].hi==0
    return dict(rows=[render(r) for r in rows],
                comparison_deep_minus_cubic=(deep["value"]-base["value"]).display(12),
                comparison_narrow_minus_cubic=(narrow["value"]-base["value"]).display(12),
                equal_L2_variance=dict(rational_probe=render(row),radius_error=str(dr),energy_error=str(err),exact_radius="sqrt(9/5)",value=equal_width.display(12)),
                matched_conductor25=dict(delta=md.display(12),terms={n:t.display(12) for n,t in terms.items()}),
                RH_PROVED=False)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
