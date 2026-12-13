"""Independent completed log-xi diagnostic and exact rational carry integrals.
No nontrivial zero positions. mpmath comparisons are diagnostic, not intervals.
"""
import json
from fractions import Fraction as Q
import mpmath as mp

mp.mp.dps = 80
lam = (mp.sqrt(5)-1)/2
ell = mp.log(1+lam)
pi0 = lam**2/(1+lam**2)
B = ell*(mp.mpf('0.5')+pi0)
vals = {'lambda':lam, 'binary_B':mp.log(2)/2, 'golden_B':B,
        'golden_boundary':B-mp.euler, 'Oily':lam-mp.euler, 'delay':lam-B}
a = mp.mpf(3)/2
A = a*a

def xi(s):
    return s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)

L = mp.taylor(lambda v:mp.log(xi(mp.mpf('0.5')+a*mp.sqrt(1-v))/xi(2)),0,13)
h = [-(k+1)*L[k+1]/A for k in range(13)]
rows = []
for w in [(Q(1,2),Q(1,2)),(Q(1,3),Q(2,3)),(Q(1,4),Q(1,4),Q(1,2))]:
    T=128
    cuts=sorted(set([Q(1),Q(T)]+[Q(k) for k in range(1,T+1)]+[Q(k)/b for b in w for k in range(1,int(b*T)+1) if 1<=Q(k)/b<=T]))
    value=Q(0)
    for low,high in zip(cuts,cuts[1:]):
        mid=(low+high)/2
        carry=int(mid)-sum(int(z*mid) for z in w)
        assert 0<=carry<len(w)
        value+=Q(carry,2)*(low**-2-high**-2)
    upper=value+Q(len(w)-1,2*T*T)
    f=lambda q:mp.mpf(q.numerator)/q.denominator
    # Use the classical pi^2/6 identity for zeta(2); mpmath comparison is diagnostic.
    target=(1-sum(f(b)**2 for b in w))*mp.pi**2/12
    assert f(value)<=target<=f(upper)
    rows.append(dict(weights=list(map(str,w)),cells=len(cuts)-1,lower=str(value),upper=str(upper),target=mp.nstr(target,65)))
print(json.dumps(dict(dps=mp.mp.dps,constants={k:mp.nstr(v,65) for k,v in vals.items()},moments=[mp.nstr(v,65,min_fixed=-100,max_fixed=100) for v in h],integrals=rows),indent=2))
