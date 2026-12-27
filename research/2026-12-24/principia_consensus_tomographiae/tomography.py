"""Exact source moments and spectral jet algebra; numerical diagnostics separate."""
from fractions import Fraction as Q
from math import factorial,comb
import sympy as S

LANES=((3,2),(4,1),(5,1))


def components(k,g):
    if type(k) is not int or type(g) is not int or min(k,g)<1:raise ValueError("positive lag/block")
    return [(8*j,d,8*k,w*16**(g-1-j)) for j in range(g) for d,w in LANES]


def rate_moment(k,g,r):
    if type(r) is not int or r<0:raise ValueError("nonnegative order")
    den=num=Q()
    for off,d,K,w in components(k,g):
        den+=w*d*K
        # Independent antiderivative rectangle evaluation, not parent multinomial.
        num+=Q(w*((off+d+K)**(r+2)-(off+d)**(r+2)-(off+K)**(r+2)+off**(r+2)),(r+1)*(r+2))
    return num/den


def rising_coeffs(r):
    # Coefficients of (3+x)_r in increasing degree.
    p=[1]
    for j in range(r):
        q=[0]*(len(p)+1)
        for i,c in enumerate(p):
            q[i]+=(3+j)*c
            q[i+1]+=c
        p=q
    return p


def exact(z):
    return S.cancel(z)


def jet_coeffs(k,g,nodes,weights,last):
    """Weighted moments with nodes x=i*omega and weights G(omega)*mass.
    Exact Gaussian-rational controls are synthetic weighted measure algebra;
    they do not approximate actual complex Gamma weights by rationals.
    """
    if len(nodes)!=len(weights) or not nodes or last<0:raise ValueError("shape")
    out=[]
    for r in range(last+1):
        poly=rising_coeffs(r)
        moment=sum(w*sum(c*x**j for j,c in enumerate(poly)) for x,w in zip(nodes,weights))
        out.append(exact(S.Rational((-1)**r,factorial(r))*S.Rational(rate_moment(k,g,r))*moment))
    return out


def weighted_moments(k,g,jet):
    result=[]
    for r,coefficient in enumerate(jet):
        poly=rising_coeffs(r)
        value=S.Rational((-1)**r*factorial(r),1)*coefficient/S.Rational(rate_moment(k,g,r))
        result.append(exact(value-sum(c*x for c,x in zip(poly[:-1],result))))
    return result


def prony(moments,s):
    """Exactly s distinct atoms, all weighted masses nonzero, 2s moments."""
    if type(s) is not int or s<1 or len(moments)<2*s:raise ValueError("2s moments")
    a=S.Matrix([[moments[i+j] for j in range(s)] for i in range(s)])
    if exact(a.det())==0:raise ValueError("rank deficient")
    c=[exact(v) for v in a.inv()*-S.Matrix(moments[s:2*s])]
    x=S.Symbol("x")
    p=S.Poly(x**s+sum(w*x**j for j,w in enumerate(c)),x)
    roots=S.roots(p)
    if len(roots)!=s or any(v!=1 for v in roots.values()):raise ValueError("non-distinct/unresolved roots")
    nodes=list(roots)
    vand=S.Matrix([[v**j for v in nodes] for j in range(s)])
    weights=[exact(v) for v in vand.inv()*S.Matrix(moments[:s])]
    if any(v==0 for v in weights):raise ValueError("zero weight")
    if any(exact(m-sum(w*x**r for w,x in zip(weights,nodes)))!=0 for r,m in enumerate(moments)):
        raise ValueError("inconsistent extra moments")
    return dict(zip(nodes,weights))


def rectangle_factor(n,k,g,omega,mp):
    """Analytic integral of (1+c/a)^(-3-i*omega) against rate law."""
    z=mp.mpf(1)/(8*n+1)
    power=-1-mp.j*omega
    total=mp.mpc(0);den=0
    for off,d,K,w in components(k,g):
        f=lambda c: mp.power(1+z*c,power)
        total+=w*(f(off+d+K)-f(off+d)-f(off+K)+f(off))/(z*z*power*(power-1))
        den+=w*d*K
    return total/den


def response(n,k,g,omega,mp):
    return mp.gamma(3+mp.j*omega)/2*rectangle_factor(n,k,g,omega,mp)/rectangle_factor(n,k,g,0,mp)


def numeric_finite_alias(k,g,indices,mp):
    """Numerical witness only: different measures, same finite probes/strobe.
    Universal existence follows by real dimension, not this solve.
    """
    s=2*len(indices)+2
    freqs=[2*mp.pi*(i-s//2)/mp.log(16) for i in range(s)]
    values=[[response(n,k,g,o,mp) for o in freqs] for n in indices]
    rows=[[mp.mpf(1)]*s]
    for row in values: rows.extend([[z.real for z in row],[z.imag for z in row]])
    a=mp.matrix([row[:-1] for row in rows])
    vec=list(mp.lu_solve(a,mp.matrix([-row[-1] for row in rows])))+[mp.mpf(1)]
    pos=[max(v,0) for v in vec];neg=[max(-v,0) for v in vec]
    pos=[v/sum(pos) for v in pos];neg=[v/sum(neg) for v in neg]
    err=[abs(sum((p-q)*v for p,q,v in zip(pos,neg,row))) for row in values]
    assert max(err)<mp.mpf("1e-50") and abs(sum(pos)-1)<mp.mpf("1e-60") and abs(sum(neg)-1)<mp.mpf("1e-60")
    assert all(p*q==0 for p,q in zip(pos,neg))
    return freqs,pos,neg,err
