"""Native shooting, wall mutations and exact Haar/clock checks. Python + scipy + sympy."""
import cmath
import json
from math import exp, log, sqrt, sin, atan2
from fractions import Fraction as Q

import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import loggamma, digamma


def exact():
    y, yp, a, ap, k = sp.symbols("y yp a ap k", positive=True)
    E = yp**2/k**2 + a*y*y
    diff = lambda f: sp.diff(f,y)*yp - sp.diff(f,yp)*a*k*k*y + sp.diff(f,a)*ap
    J = y*yp/k**2
    assert sp.simplify(diff(E)-ap*y*y) == 0
    assert sp.simplify(diff(J)-E+2*a*y*y) == 0
    assert sp.simplify(diff(E/sp.sqrt(a))+ap*diff(J)/(2*a**sp.Rational(3,2))) == 0
    s, delta = sp.symbols("s delta", real=True)
    f = sp.Function("d")(k)
    Y = 2*sp.cos(k*s-f/2)
    wr = Y*Y.diff(k,s)-Y.diff(s)*Y.diff(k)
    assert sp.trigsimp(wr/(2*k)-f.diff(k)+2*s+sp.sin(2*k*s-f)/k) == 0
    # Native asymptotic constant, using Y-h as variable, not Y.
    t, h, mu = sp.symbols("t h mu", positive=True)
    D = t*t+2*h*t+sp.Rational(1,4)
    V = 2*mu**2*t+t*t/D+2*(t+h)*t*(h*t+sp.Rational(1,4))/D**2
    assert sp.limit(V-2*mu**2*t,t,sp.oo)==1
    assert sp.limit(t**2*(sp.sqrt(D)/(t+h)-1),t,sp.oo)==-(h*h-sp.Rational(1,4))/2
    cases = 0
    for rho in [Q(1,2),Q(7,8),Q(19,20)]:
        for L,b in [(2,3),(6,4),(24,5)]:
            T=rho**L
            lens=[(1-T)*T**j for j in range(b)]
            assert 1-sum(lens)==T**b
            left = Q(0)
            for j in range(b):
                assert abs(left-(1-T**j))<=T**b
                left += lens[j]/(1-T**b)
                cases += 1
            assert sum(x*x for x in lens)+(1-T)/(1+T)*T**(2*b)==(1-T)/(1+T)
            assert 1-(1-T)/(1+T)==2*T/(1+T)
            assert 1-Q(1)**2==0 < 2*T/(1+T)  # repeated edge vs distinct control
    return dict(symbolic=6, child_bound=cases, exact_layouts=9)


def shoot(d, mu, k, factor, model=False):
    # u = log(Y-h), choose a_+=1. Dirichlet in forbidden region.
    h = d-.5
    B = sqrt(2)*mu
    lo,hi = -28., 2*log(factor*k/B)
    def speed(u):
        t = exp(u)
        return sqrt(.25+t*(t+2*h))/(2*(t+h))
    s0 = .5*lo + quad(lambda u: .5-speed(u),lo,40.,epsabs=2e-13,epsrel=2e-13)[0]
    def rhs(u,z):
        t=exp(u)
        D=.25+t*(t+2*h)
        V=2*mu*mu*t+t*t/D+2*(t+h)*t*(h*t+.25)/D**2
        speed0 = speed(u)
        if model:
            speed0,V=.5,B*B*t
        f,p,I=z
        return speed0*k*p, speed0*(V/k-k)*f,-speed0*f*f
    if model:
        s0 = .5*lo
    sol=solve_ivp(rhs,(hi,lo),(0.,-1.,0.),rtol=2e-11,atol=2e-12,method="DOP853")
    assert sol.success
    y,p,I=sol.y[:,-1]
    z = atan2(-p,y)
    R=cmath.exp(2j*(k*s0-z))
    return R, 4*I/(y*y+p*p)+2*s0+sin(2*z)/k


def run():
    out=[]
    for d,mu in [(2,1.),(4,.45)]:
        for k in (8.,16.,32.,64.,128.):
            B=sqrt(2)*mu
            R0=cmath.exp(2j*(loggamma(1j*k).imag-k*log(B/2)))
            delay0=2*(digamma(1j*k).real-log(B/2))
            Ra,da=shoot(d,mu,k,1.8)
            R,delay=shoot(d,mu,k,2.3)
            Rb,db=shoot(d,mu,k,2.3,True)
            e=.001
            fm=shoot(d,mu,k-e,2.3)[0]
            fp=shoot(d,mu,k+e,2.3)[0]
            fd=cmath.phase(fp/fm)/(2*e)
            row=dict(grade=d,mu=mu,k=k,phase_error=cmath.phase(R/R0),delay=delay,
                     delay_minus_asymptotic=delay-2*log(2*k/B),
                     wall_change=abs(Ra-R),wall_delay_change=abs(da-delay),
                     bessel_phase_chord=abs(Rb-R0),bessel_delay_error=db-delay0,
                     finite_difference_error=fd-delay,wrong_orientation_error=-fd-delay)
            assert max(abs(Rb-R0),abs(db-delay0),abs(fd-delay))<1.e-4
            assert abs(fd+delay)>1.
            out.append(row)
    return out


if __name__ == "__main__":
    print(json.dumps(dict(exact=exact(),diagnostics=run()),indent=2,sort_keys=True))
