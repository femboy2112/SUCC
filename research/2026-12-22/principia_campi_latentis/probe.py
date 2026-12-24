"""Exact Green-energy and native deck-kick audits. No pi digits or floats."""
from fractions import Fraction as Q
from collections import Counter
from math import gcd, lcm
from itertools import product
from pathlib import Path
import importlib.util
import json

_path=Path(__file__).resolve().parents[1]/"principia_horologii_polorum/probe.py"
_spec=importlib.util.spec_from_file_location("latent_poles",_path)
poles=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(poles)
front=poles.front


def law(items):
    out=Counter()
    for y,w in items:
        w=Q(w)
        if w<0:
            raise ValueError("negative weight")
        if w:
            out[Q(y)%1]+=w
    if sum(out.values())!=1:
        raise ValueError("not a probability")
    return dict(out)


def point(x):
    return {Q(x)%1:Q(1)}


def mixture(items):
    return law((x, Q(w)*v) for mu,w in items for x,v in mu.items())


def shift(mu,t):
    return law((x+Q(t),w) for x,w in mu.items())


def push(mu,b=16):
    return law((b*x,w) for x,w in mu.items())


def convolution(mu,rho):
    return law((x+y,w*v) for x,w in mu.items() for y,v in rho.items())


def uniform_deck(q):
    if q<1:
        raise ValueError("invalid deck")
    return {Q(a,q):Q(1,q) for a in range(q)}


def B2(x):
    x=Q(x)%1
    return x*x-x+Q(1,6)


def cross(mu,nu):
    return sum((w*v*B2(x-y) for x,w in mu.items() for y,v in nu.items()),Q())


def green(mu):
    """Independent sorted-prefix exact O(n log n) Bernoulli energy.

    B2 symmetric. Accumulate unordered pairs using prefix moments.
    """
    W=S=SS=Q()
    ans=Q()
    for x,w in sorted(mu.items()):
        ans+=w*w/6 + 2*w*((x*x-x+Q(1,6))*W+(1-2*x)*S+SS)
        W+=w
        S+=w*x
        SS+=w*x*x
    return ans


def distance(mu,nu):
    if mu==nu:
        return Q()
    return green(mu)+green(nu)-2*cross(mu,nu)


def clock_graph(period):
    if period<1:
        raise ValueError("invalid period")
    q=16**period-1
    return [point(Q(pow(16,n,q),q)) for n in range(period)]


def coarsen(mus,M):
    N=len(mus)
    if M<1 or N%M:
        raise ValueError("invalid quotient")
    return [mixture((mus[n],Q(M,N)) for n in range(a,N,M)) for a in range(M)]


def invariant(mus):
    return all(push(mu)==mus[(i+1)%len(mus)] for i,mu in enumerate(mus))


def mean_green(mus):
    return sum(map(green,mus),Q())/len(mus)


def smooth(mus,q):
    rho=uniform_deck(q)
    return [convolution(mu,rho) for mu in mus]


def response(mu,rho):
    """Exact polarization identity; return both independently calculated sides."""
    lhs=green(mu)-green(convolution(mu,rho))
    rhs=sum((w*v*distance(shift(mu,a),shift(mu,b))/2
             for a,w in rho.items() for b,v in rho.items()),Q())
    return lhs,rhs


def finite_deck_class(labels,q=16):
    labels=tuple(labels)
    if not labels:
        raise ValueError("empty injection")
    step=gcd(q,*(x-labels[0] for x in labels))
    return q//step


def cantor_prefix(r,L):
    """Exact finite prefix approximation, not a stationary circle law."""
    if not 0<=r<=3 or L<0:
        raise ValueError("invalid depth")
    D=2**r
    return law((Q(sum(a*(16//D)*16**(L-j-1) for j,a in enumerate(word)),16**L),
                Q(1,D**L)) for word in product(range(D),repeat=L))


def native_impulses(N,kicks):
    """Add integer innovations to exact source; retain all odd carry phase."""
    U=[Q()]
    Uprime=[Q()]
    rows=[]
    for n in range(1,N+1):
        j=kicks.get(n,0)
        if type(j) is not int:
            raise ValueError("integer deck impulse only")
        U.append(16*U[-1]+front.force(n))
        Uprime.append(16*Uprime[-1]+front.force(n)+j)
        z=front.z(n)
        zp=front.mod(Uprime[-1],16)
        c=(U[-1]-z)/16%1
        cp=(Uprime[-1]-zp)/16%1
        assert (Uprime[-1]-U[-1])/16%1==Q(j,16)%1
        assert zp==(z+j)%16 and cp==c
        rows.append(dict(n=n,j=j,z=z,zp=zp,carry_equal=cp==c))
    return rows


def diagnostic():
    mus=clock_graph(4)
    assert invariant(mus)
    energy=[]
    for M in (1,2,4):
        a=coarsen(mus,M)
        J=mean_green(a)
        sm1=mean_green(smooth(a,16))
        sm2=mean_green(smooth(a,256))
        assert sm1==J/256 and sm2==J/256**2
        rho=law(((0,Q(1,2)),(Q(1,16),Q(1,2))))
        rs=[response(mu,rho) for mu in a]
        assert all(x==y for x,y in rs)
        energy.append(dict(M=M,J=str(J),deck1=str(sm1),deck2=str(sm2),
                           mixed_kick_loss=str(sum((x for x,y in rs),Q())/M)))
    rows=native_impulses(180,{1:1,3:-7,17:8,18:3,55:16,97:15,180:-2})
    for r in range(4):
        a=cantor_prefix(r,3)
        assert shift(a,Q(1,2**r))==a and push(a)==cantor_prefix(r,2)
    return dict(graph_clock_period=4,conditional_green=energy,
                max_green="1/6",native_impulse_rows=len(rows),
                kicked=[r for r in rows if r["j"]],
                finite_subdeck_prefix_controls=4)


if __name__=="__main__":
    print(json.dumps(diagnostic(),sort_keys=True,indent=2))
