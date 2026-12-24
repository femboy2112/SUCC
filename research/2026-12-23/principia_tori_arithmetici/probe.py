"""Exact marked torus / connection / return-window checks. No float or pi oracle."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from pathlib import Path
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from observational_succ.integer_bbp_carrier import IntegerState, step
from observational_succ.reciprocal_succ_fucc import mixed_radix, prime

P = Path(__file__).resolve().parents[2] / '2026-12-22/principia_umbrae/probe.py'
spec = importlib.util.spec_from_file_location('tori_umbra', P)
U = importlib.util.module_from_spec(spec)
spec.loader.exec_module(U)


def valid(x):
    if type(x) is not int or x < 2:
        raise ValueError('integer modulus >= 2 required')
    return x


def radial_deck(a, x):
    """a = x**j * v, 1 <= v < x; exact even for rational and negative j."""
    valid(x)
    a = Q(a)
    if a <= 0:
        raise ValueError('positive radial input required')
    j = 0
    while a >= x:
        a /= x
        j += 1
    while a < 1:
        a *= x
        j -= 1
    return j, a


def report(m, x):
    valid(x)
    if type(m) is not int or m < 1:
        raise ValueError('positive integer mark required')
    winding, k = divmod(m-1, x)
    j, u = radial_deck(m, x)
    return winding, k, j, u


def reconstruct(mark, x):
    winding, k, j, u = mark
    m = winding*x+k+1
    if report(m, x) != mark or Q(x)**j*u != m:
        raise ValueError('inconsistent same-source marks')
    return m


def cocycle(a, b, x):
    """Central extension with integer exponents; reduce only at readout."""
    valid(x)
    i,j,k = a
    l,m,n = b
    return i+l, j+m, k+n+j*l


def operator_action(a, k, x):
    """S^i F^j phase^c on a basis label; exact cyclotomic exponent."""
    i,j,c = a
    return (k+i)%x, (c+j*k)%x


def operator_pair(a,b,k,x):
    k1,c1 = operator_action(b,k,x)
    k2,c2 = operator_action(a,k1,x)
    return k2,(c1+c2)%x


def rectangle_action(x, ds, dt):
    """Oriented phase in turns, vertical then horizontal minus reverse."""
    return valid(x)*Q(ds)*Q(dt)


def path_ratio(values):
    vals = tuple(Q(v) for v in values)
    if not vals or any(v <= 0 for v in vals):
        raise ValueError('positive marked radial history required')
    return prod((v/u for u,v in zip(vals, vals[1:])), start=Q(1))


def mod_returns(x, A, B):
    return sum(a*b%x==0 for a in range(1,min(A,x-1)+1)
               for b in range(1,min(B,x-1)+1))


def all_returns(x):
    return sum(a*b%x==0 for a,b in product(range(x),repeat=2))


def window(x,t,lam=Q(3,2)):
    valid(x); t,lam=Q(t),Q(lam)
    if t<=0 or not 1<lam<2:
        raise ValueError('positive aspect and 1<lambda<2 required')
    return mod_returns(x,int(t),int(lam*x/t))


def window_volume(x,lam=Q(3,2)):
    """No factor input: exact partition at all possible a or lambda*x/b thresholds.
    Expensive enumeration, not an efficient algorithm."""
    valid(x); lam=Q(lam)
    if not 1<lam<2:
        raise ValueError('1<lambda<2 required')
    cuts=sorted({Q(a) for a in range(1,x)} |
                {lam*x/b for b in range(1,x)})
    return sum((b-a)*window(x,(a+b)/2,lam)
                for a,b in zip(cuts,cuts[1:]))


def split_node_points(p):
    """Enumerated projective points on y^2+zy=z^3, excluding node."""
    if not prime(p):
        raise ValueError('genuine prime required')
    return {None} | {(z,y) for z,y in product(range(p),repeat=2)
                     if (z,y)!=(0,0) and (y*y+z*y-z**3)%p==0}


def node_chart(u,p):
    """u=s/(s+1), infinity u=1, node omitted."""
    if not prime(p) or not 1<=u<p:
        raise ValueError('unit of actual prime field required')
    if u==1:
        return None
    s=u*pow((1-u)%p,-1,p)%p
    z=s*(s+1)%p
    return z,s*z%p


def node_add(P,R,p):
    """Independent chord/tangent addition on smooth nodal Weierstrass locus."""
    if P is None: return R
    if R is None: return P
    z,y=P; w,v=R
    if z==w:
        if (y+v+z)%p==0: return None
        if P!=R: raise ValueError('not on common curve')
        den=(2*y+z)%p
        if den==0: return None
        m=(3*z*z-y)*pow(den,-1,p)%p
    else:
        m=(v-y)*pow((w-z)%p,-1,p)%p
    b=(y-m*z)%p
    t=(m*m+m-z-w)%p
    return t,(-m*t-b-t)%p


def deck_budget(x, factors, arch, local):
    """Exact product-formula change from independently proposed deck lifts."""
    valid(x)
    if any(not prime(p) or e<1 for p,e in factors.items()) or prod(p**e for p,e in factors.items())!=x:
        raise ValueError('complete genuine prime-power labels required')
    if set(local)!=set(factors):
        raise ValueError('missing or extraneous place: retain residual')
    return Q(x)**arch / prod((Q(p)**(factors[p]*local[p]) for p in factors),start=Q(1))


def native_bbp(x, indices, future_cut):
    """Actual raw UMBRA four-lane marks and integer-native BBP state.
    Chosen radial observable 1+X_n, X=U/16; no logarithm evaluated.
    The shadow is interval-certified, NOT claimed evaluated to infinity."""
    valid(x)
    if not indices or any(type(n) is not int or n<0 for n in indices) or any(b!=a+1 for a,b in zip(indices,indices[1:])) or future_cut<indices[-1]:
        raise ValueError('consecutive actual source chronology and future cutoff required')
    state=IntegerState()
    rows=[]
    raw=[]
    for n in range(future_cut+1):
        carry=None
        if n:
            state,carry=step(state)
            marks=[[lane,p,s,str(v)] for (lane,p,s),v in U.tick_atoms(n)]
            lanes=[[a,d] for a,d in U.lanes(n)]
            assert sum((Q(v) for _,_,_,v in marks),Q())==U.native_force(n)
            raw.append(dict(n=n,lanes=lanes,atoms=marks,literal_carry=carry,
                            conductor=state.conductor,numerator=state.numerator))
        if n in indices:
            X=Q(state.numerator,16*state.conductor)
            assert X==U.direct_prefix(n,n)
            partial=U.completed_prefix(n,future_cut)
            total=sum(partial.values(),Q())
            assert total==U.direct_prefix(n,future_cut)
            w,k=divmod(n,x)
            j,v=radial_deck(1+X,x)
            rows.append(dict(n=n,clock=[w,k],deck=[j,str(v)],state=[state.conductor,state.numerator],
                             X=str(X),signed_shadow=str(total-X),absolute_tail=str(U.absolute_remainder_bound(n,future_cut)),
                             signed_tail=str(U.native_remainder_bound(n,future_cut)),
                             completed_atoms=[[list(key),str(f)] for key,f in sorted(partial.items(),key=lambda item:str(item[0]))]))
    for a,b in zip(rows,rows[1:]):
        a['next_holonomy_log_argument']=str((1+Q(b['X']))/(1+Q(a['X'])))
        a['next_conductor_ratio']=str(Q(b['state'][0],a['state'][0]))
    ratio=path_ratio([1+Q(row['X']) for row in rows])
    assert ratio==prod((Q(a['next_holonomy_log_argument']) for a in rows[:-1]),start=Q(1))
    return dict(x=x,rows=rows,raw=raw,future_cut=future_cut,
                raw_role='formula-generated marks; for each row only j<=n is forward; j>n is formal shadow',
                exact_holonomy_log_argument=str(ratio),
                unknown_unknown='unmodeled sources/contexts not assigned a probability or identified')


def run():
    pairs=[(2,3),(3,5),(5,7),(7,7),(11,13),(3,17)]
    windows=[]
    for p,q in pairs:
        x=p*q; c=all_returns(x)
        assert c==sum(gcd(a,x) for a in range(x))
        assert c==(4*x-2*(p+q)+1 if p!=q else 3*x-2*p)
        for lam in (Q(3,2),Q(7,5)):
            v=window_volume(x,lam)
            assert v==(lam-1)*(p+q if p!=q else p)
            windows.append(dict(x=x,lambda_=str(lam),returns=c,volume=str(v)))
    nodes=[]
    for p in (2,3,5,7,11,19,31):
        s=split_node_points(p)
        assert s=={node_chart(u,p) for u in range(1,p)}
        for u,v in product(range(1,p),repeat=2):
            assert node_add(node_chart(u,p),node_chart(v,p),p)==node_chart(u*v%p,p)
        nodes.append(dict(p=p,smooth_count=len(s),chord_checks=(p-1)**2))
    extension_checks=0
    for x in (2,3,4,6,15):
        for a,b in product(product(range(-1,2),repeat=3),repeat=2):
            assert all(operator_pair(a,b,k,x)==operator_action(cocycle(a,b,x),k,x) for k in range(x))
            extension_checks+=1
        for m in range(1,3*x+1):
            assert reconstruct(report(m,x),x)==m
        assert report(x,x)[1::2]==report(x*x,x)[1::2] # same projected mark, different lift
    for x in (15,35):
        for a,b in product(range(-3,4),repeat=2):
            assert rectangle_action(x,Q(a,x),Q(b,x))==Q(a*b,x)
    for m in range(1,120):
        for p,q in ((3,5),(5,7),(7,7)):
            a,b=mixed_radix(m,p,q)
            assert a[0]==b[0]
            assert p*a[1]+a[2]==q*b[1]+b[2]==(m-1)%(p*q)
    assert path_ratio(range(5,30))==Q(29,5)
    assert deck_budget(45,{3:2,5:1},-2,{3:-2,5:-2})==1
    assert deck_budget(45,{3:2,5:1},-2,{3:-1,5:-2})==Q(1,9)
    return dict(windows=windows,nodes=nodes,operator_composition_checks=extension_checks,
                native=[native_bbp(15,list(range(0,9)),12),
                        native_bbp(35,list(range(8,15)),18)],
                control_alias='x and x^2 equal on unmarked torus, differ in winding/deck',
                mixed_place_budget_mutation='1/9, not 1')


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
