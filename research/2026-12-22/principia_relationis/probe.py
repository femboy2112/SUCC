"""Synthetic condition-sensor inference and rational circle Green diagnostics.

No network I/O, packet simulations, communication encoders, rate estimates,
or synchronization procedures. All probability laws are fixed model controls.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
import math


def b2(x):
    x %= 1
    return x*x-x+F(1, 6)


def green(p, q):
    """Exact circle Green norm for normalized rational atomic laws."""
    if any(v < 0 for v in (*p.values(), *q.values())) or sum(p.values()) != 1 or sum(q.values()) != 1:
        raise ValueError('expected probabilities')
    d = {x: p.get(x, F(0))-q.get(x, F(0)) for x in p.keys() | q.keys()}
    return sum((a*b*b2(x-y) for x,a in d.items() for y,b in d.items()), F(0))


def tv(p, q):
    return sum(abs(p.get(x, F(0))-q.get(x, F(0))) for x in p.keys() | q.keys())/2


def binary_green(p, q):
    return (p-q)**2/2  # antipodal, not a canonical state embedding


def binary_kl(p, q):
    return sum(float(a)*math.log(float(a/b)) for a,b in ((p,q),(1-p,1-q)) if a)


def law(x, initial, transition):
    """Fixed conditional sensor law: first two samples independently initialized.

    First-order controls use transition probabilities depending only on the last
    sample, and initialize only the first sample (order inferred from table size).
    """
    order = len(next(iter(transition)))
    prob = F(1)
    for i,v in enumerate(x):
        r = initial if i < order else transition[x[i-order:i]]
        prob *= r if v else 1-r
    return prob


MODELS = {
    'first_order': ((F(1,5), {(0,):F(1,8),(1,):F(2,5)}),
                    (F(2,5), {(0,):F(1,3),(1,):F(3,4)})),
    'second_order': ((F(1,5), {(0,0):F(1,10),(0,1):F(2,5),(1,0):F(1,4),(1,1):F(3,5)}),
                     (F(2,5), {(0,0):F(1,4),(0,1):F(3,5),(1,0):F(2,5),(1,1):F(4,5)})),
    'iid': ((F(1,5), {(0,):F(1,5),(1,):F(1,5)}),
            (F(2,5), {(0,):F(2,5),(1,):F(2,5)})),
}
MODELS['null'] = (MODELS['first_order'][0],)*2


def counts(x, k):
    return tuple(sum(x[i:i+k] == w for i in range(len(x)-k+1)) for w in product((0,1),repeat=k))


def reports(x):
    v = (sum(x),)
    pair = (v, x[:1], counts(x,2))
    triple = (pair, x[:2], counts(x,3))
    return ((), v, pair, triple, x)


def study(n, models):
    """Finite diagnostic inference experiment; exact rational joint probabilities.

    Every projection is retained via nested keys. Shannon uses floating-point
    natural logs for descriptive values only. The Green identities are exact.
    """
    if n < 3:
        raise ValueError('need at least three samples')
    tables = [defaultdict(lambda:[F(0),F(0)]) for _ in range(5)]
    edges = [defaultdict(lambda:[F(0),F(0)]) for _ in range(4)]
    for x in product((0,1),repeat=n):
        weights = [law(x,*m)/2 for m in models]
        rr = reports(x)
        for k,key in enumerate(rr):
            for s,w in enumerate(weights):
                tables[k][key][s] += w
        for k in range(4):
            for s,w in enumerate(weights):
                edges[k][(rr[k],rr[k+1])][s] += w
    if any(sum(a+b for a,b in t.values()) != 1 for t in tables):
        raise AssertionError('missing probability mass')
    def posterior(v):
        a,b=v
        return b/(a+b)
    info=[]; energy=[]
    prior=F(1,2)
    for t in tables:
        info.append(sum(float(a+b)*binary_kl(posterior((a,b)),prior) for a,b in t.values()))
        energy.append(sum((a+b)*binary_green(posterior((a,b)),prior) for a,b in t.values()))
    inc=[]
    for k,e in enumerate(edges):
        direct=sum((a+b)*binary_green(posterior((a,b)),posterior(tables[k][parent])) for (parent,_),(a,b) in e.items())
        expected=energy[k+1]-energy[k]
        assert direct == expected and direct >= 0
        direct_i=sum(float(a+b)*binary_kl(posterior((a,b)),posterior(tables[k][parent])) for (parent,_),(a,b) in e.items())
        assert abs(direct_i-(info[k+1]-info[k])) < 1e-11
        assert direct_i+1e-11 >= 4*float(direct)
        inc.append({'green_exact':str(direct),'green':float(direct),'information_nats':direct_i})
    return {'n':n,'histories':2**n,'labels':['none','histogram','marked_pairs','marked_triples','full'],'information_nats':info,'green_exact':[str(v) for v in energy], 'green':[float(v) for v in energy], 'increments':inc, 'report_classes':[len(t) for t in tables]}


def sharpness():
    vals=[]
    for n in (4,16,64,256):
        e=F(1,n); p=F(1,2)+e; q=F(1,2)
        J=green({F(0):1-p,F(1,2):p},{F(0):1-q,F(1,2):q})
        assert J==binary_green(p,q)==e*e/2
        vals.append({'epsilon':str(e),'J_exact':str(J),'KL_over_J_nats':binary_kl(p,q)/float(J)})
    return vals


def atomic_controls():
    pts=[F(i,8) for i in range(8)]
    p={x:F(i+1,36) for i,x in enumerate(pts)}; q={x:F(1,8) for x in pts}
    J=green(p,q); V=tv(p,q)
    assert 0<J<=V*V/2
    assert green(p,p)==0
    for x,y in product(pts, repeat=2):
        assert green({x:F(1)},{y:F(1)})==2*((x-y)%1)*(1-((x-y)%1))<=F(1,2)
    return {'green_exact':str(J),'tv_exact':str(V),'half_tv_squared_exact':str(V*V/2),'antipodal_energy':'1/2'}


def receipt():
    return {'scope':'synthetic condition-sensor inference; no communication mechanism, packet model, or bandwidth estimate','units':'nats; Green normalization H=-(1/2)d²/dx²','sharpness':sharpness(),'atomic':atomic_controls(),'models':{name:study(8,model) for name,model in MODELS.items()},'holdout_second_order_n10':study(10,MODELS['second_order'])}

if __name__=='__main__':
    print(json.dumps(receipt(),indent=2,sort_keys=True))
