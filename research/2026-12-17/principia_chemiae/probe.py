"""Exact source/weighted-ring controls, plus labeled theta numerical diagnostics."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('du_parent',
    Path(__file__).resolve().parent.parent/'principia_dualitatis_causalis/probe.py')
du=importlib.util.module_from_spec(spec)
spec.loader.exec_module(du)


def direct_force(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def odd_force(n):
    return F(4,8*n-7)-F(1,8*n-3)-F(3*n-1,(2*n-1)*(4*n-1))


def source(N=32):
    row,_,_,err=du.transcript(N)
    force,_=du.decode(row,N,err)
    raw,_,_=du.sew(force)
    u=F(); out=[]
    for n,r in enumerate(force,1):
        assert r==direct_force(n)==odd_force(n)
        assert r.denominator%2==1
        fprev=u%1
        u=16*u+r
        assert u==raw[n] and u.denominator%2==1
        carry=(16*fprev+r)//1; m=u//1
        assert (m-carry)%16==0
        for h in (1,2,3,7):
            mark=(h*u)%2
            assert mark.denominator%2==1
            order=2*mark.denominator//gcd(mark.numerator,2*mark.denominator)
            assert order%4!=0
            eta=(-1)**(h*m)
            assert eta==(-1)**(h*carry)
            assert (h*(u%1)+(0 if eta==1 else 1))%2==mark
            out.append(dict(n=n,h=h,rotor_mark=str(mark),order=order,
                            carry=carry,eta=eta,odd_denominator=u.denominator%2==1))
    return out


def ring_matrix(resistance,sign):
    """Exact conductance quadratic form on discrete ring, scalar ± winding."""
    import sympy as s
    n=len(resistance); assert n>=2 and sign in (-1,1)
    K=s.zeros(n)
    for i,r in enumerate(resistance):
        j=(i+1)%n; t=sign if i==n-1 else 1
        d=s.zeros(n,1);d[i]=-1;d[j]=t
        K+=d*d.T/s.Rational(r.numerator,r.denominator)
    return K


def ring_control(mass,resistance):
    import sympy as s
    from itertools import combinations
    assert len(mass)==len(resistance)
    n=len(mass); M=sum(mass,F()); R=sum(resistance,F())
    W=s.diag(*(s.Rational(x.numerator,x.denominator) for x in mass))
    P=ring_matrix(resistance,1); T=ring_matrix(resistance,-1)
    assert P*s.ones(n,1)==s.zeros(n,1)
    assert P.rank()==n-1 and T.is_positive_definite
    bound=F(4,M*R); D=T-s.Rational(bound.numerator,bound.denominator)*W
    # Exact principal-minor PSD criterion for a real symmetric finite matrix.
    for k in range(1,n+1):
        for J in combinations(range(n),k):
            assert D.extract(J,J).det()>=0
    return dict(mass=[str(x) for x in mass],resistance=[str(x) for x in resistance],
                sign_positive_nullity=1,sign_negative_nullity=0,lower=str(bound),
                paired_independent_lower=str(2*bound),determinant_sign=(-1)*(-1))


def diagnostics(dps):
    """Non-certified decimal quadrature, not an interval proof."""
    import mpmath as mp
    with mp.workdps(dps):
        def w(u):
            u=abs(u); a=mp.pi*mp.exp(2*u)
            return mp.exp(u/2)*mp.fsum((4*(a*n*n)**2-6*a*n*n)*mp.exp(-a*n*n)
                                      for n in range(1,13))
        def xi(z):
            s=mp.mpf('0.5')+z
            return s*(s-1)*mp.gamma(s/2)*mp.pi**(-s/2)*mp.zeta(s)/2
        M=xi(0)
        rows=[]
        for z in (mp.mpf(0),mp.mpf('0.25'),mp.mpf('1.5')):
            integral=2*mp.quad(lambda u:w(u)*mp.cosh(z*u),[0,.5,1,2,3])
            rows.append(dict(z=str(z),integral=mp.nstr(integral,15),xi=mp.nstr(xi(z),15),
                             rounded_agreement=abs(integral-xi(z))<mp.mpf('1e-25')))
        cycles=[]
        for L0 in (1,2):
            L=mp.mpf(L0)
            def wrapped(u):return mp.fsum(w(u+k*L) for k in range(-5,6))
            R=2*mp.quad(lambda u:1/wrapped(u),[0,L/4,L/2])
            mass=2*mp.quad(wrapped,[0,L/4,L/2])
            cycles.append(dict(L=L0,mass=mp.nstr(mass,15),resistance=mp.nstr(R,15),
                         stiffness=mp.nstr(1/(M*R),15),
                         anti_lower=mp.nstr(4/(M*R),15),anti_upper=mp.nstr(mp.pi**2/(M*R),15)))
        return dict(xi_mass=mp.nstr(M,15),mellin_checks=rows,cycles=cycles)


def receipt():
    records=source()
    assert any(r['eta']==-1 for r in records) and any(r['eta']==1 for r in records)
    a=diagnostics(40); b=diagnostics(60)
    assert a==b and all(r['rounded_agreement'] for r in a['mellin_checks'])
    controls=[ring_control([F(x) for x in A],[F(x) for x in B]) for A,B in
              [([1,1],[1,1]),([1,2,3],[1,3,2]),([1,F(1,3),5,2],[F(2,3),3,4,1]),
               ([1,3,4,8,2],[2,1,F(1,5),F(3,7),6])]]
    return dict(source=records,exact_discrete_control=controls,
                numerical_status="exploratory: finite sums/quadrature, 40/60 digit replay, not intervals",
                theta_diagnostics=a)


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
