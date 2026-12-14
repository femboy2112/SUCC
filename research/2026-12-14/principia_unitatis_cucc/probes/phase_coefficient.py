"""NS-08 to NS-10. Exact identities, archived diagnostics and new shots."""
from pathlib import Path
import cmath
import json
import math
import sympy as sp
from scipy.special import loggamma
from native_delay import shoot


def symbolic():
    Y,h,m = sp.symbols("Y h m", positive=True)
    r = sp.Symbol("r", positive=True)
    X = sp.sqrt(Y**2-r**2)
    A = sp.atan(X/r)
    mass = m*m*(X-r*A)
    geom = (sp.acosh(Y/r)-h*A/r)/2
    assert sp.simplify(mass.diff(Y)-m*m*X/Y)==0
    assert sp.simplify((geom.diff(Y)-(Y-h)/(2*X*Y)).rewrite(sp.sqrt)
                       .subs(sp.sqrt(Y-r)*sp.sqrt(Y+r),X))==0
    v = sp.Symbol("v", positive=True)
    R = sp.sqrt(v*v-sp.Rational(1,4))
    angle=sp.atan(2*R)
    assert sp.simplify((v*angle/R).diff(v)-(2*R-angle)/(4*R**3))==0
    assert sp.simplify((v-R*angle).diff(v)-1+v*angle/R+1/(2*v))==0
    for sign,func in [(1,sp.atanh),(-1,sp.atan)]:
        a=sign*v*v
        f=-func(v)/(2*v)
        assert sp.simplify((2*a*f.diff(v)+a.diff(v)*f)*(-2*(1-a)/a.diff(v))-1)==0
    a,ap,w,wp,g,gp,k,y,p=sp.symbols("a ap w wp g gp k y p")
    b=a-w/k**2
    bp=ap-wp/k**2
    energy=p*p/k**2+b*y*y
    jp=p*p/k**2-b*y*y
    assert sp.expand(gp*energy+g*bp*y*y-gp*jp-
                     ((2*a*gp+ap*g)-(2*w*gp+wp*g)/k**2)*y*y)==0
    return 7


def prediction(grade,mu,origin=1.):
    h=grade-.5
    r=math.sqrt(h*h-.25)
    alpha=math.atan(2*r)
    return (1+mu**2*(h-.5-r*alpha)
            +.5*(math.log(2*origin/(h+.5))-h*alpha/r))


def compare(d,m,k,phase_residual,delay_residual):
    L=math.log(2*k/(math.sqrt(2)*m))
    A=prediction(d,m)
    phase=-k*phase_residual-L
    delay=k*k*delay_residual-L+5/6
    return dict(grade=d,mu=m,k=k,exact_formula=A,phase=phase,delay=delay,
                phase_error=phase-A,delay_error=delay-A)


def run():
    old=json.loads((Path(__file__).resolve().parents[1]/"receipts"/"native_delay.json").read_text())
    archived=[compare(x["grade"],x["mu"],x["k"],x["phase_error"],x["delay_minus_asymptotic"])
              for x in old["diagnostics"]]
    for x in archived:
        if x["k"]==128:
            assert max(abs(x["phase_error"]),abs(x["delay_error"]))<.002
    d,m=3,.73
    fresh=[]
    for k in (96.,144.):
        B=math.sqrt(2)*m
        ref=cmath.exp(2j*(loggamma(1j*k).imag-k*math.log(B/2)))
        R,delay=shoot(d,m,k,2.3)
        row=compare(d,m,k,cmath.phase(R/ref),delay-2*math.log(2*k/B))
        # Distinguish the coefficient to .005 and reject a shifted constant.
        for field in ["phase_error","delay_error"]:
            assert abs(row[field])<.005<abs(row[field]+.05)
        fresh.append(row)
    for grade in range(2,20):
        assert prediction(grade,m)>prediction(grade+1,m)
        assert abs(prediction(grade,m,math.exp(-1.4))+.7-prediction(grade,m))<1e-13
    return dict(identities=symbolic(),archived=archived,fresh=fresh,grade_and_shift_checks=18)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
