"""Algebraic checks for the radial current, cut weight and mass/area response."""
from fractions import Fraction as Q
import json
from random import Random
import sympy as s

f,p,g,q = s.symbols("f p g q", real=True)
k = s.symbols("k",positive=True)
F,G=(f+s.I*p/k)/2,(g+s.I*q/k)/2
# +k and conjugate -k. Spectral basis real, common phase cancels.
assert s.simplify(4*s.re(s.conjugate(F)*(-s.I*k)*G)-(f*q-p*g))==0
assert s.simplify(2*k*s.Abs(F)**2-(k*f*f+p*p/k)/2)==0
assert s.simplify(2*k*k*s.Abs(F)**2-(k*k*f*f+p*p)/2)==0
x,a,kap = s.symbols("x a kap",positive=True)
v = s.log(a+s.exp(kap*x))/kap
assert s.simplify(v.diff(x)-(1-a*s.exp(-kap*v)))==0
# Dropping the derivative or a frequency factor violates the symplectic pairing.
assert (4*s.re(s.conjugate(F)*G)).subs({f:1,p:0,g:0,q:1,k:2})==0
rng=Random(4717)
wrong=0
for j in range(100):
    pulses=[(Q(n),Q(rng.randrange(1,6),101)) for n in range(1,17)]
    slope=Q(j%5-2,29)
    def M(a):
        return sum(w*(1-a/V) for V,w in pulses if V>a)
    def S(a):
        return 7+slope*a-M(a)
    def deriv(a):
        return slope+sum(w/V for V,w in pulses if V>a)
    for i in range(17):
        a=Q(i,2)
        b=a+Q(15,2)
        assert S(b)-S(a)==(b-a)*deriv(b)+sum((1-a/V)*w for V,w in pulses if a<V<=b)
        assert S(b)-b*deriv(b)-S(a)+a*deriv(a)==sum(w for V,w in pulses if a<V<=b)
        assert M(a)>=M(b)>=0
        wrong += int(M(a)!=sum(w for V,w in pulses if V>a))
    for V,w in pulses:
        assert V*(deriv(V-Q(1,2))-deriv(V))==w
assert wrong==1600
print(json.dumps(dict(symplectic_and_clock=4,cut_pairs=1700,
     recovered_atoms=1600,unweighted_rejections=wrong,zero_cut_agreements=100),indent=2))
