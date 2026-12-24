"""Bernoulli Green budgets on the authentic Euler-cyclotomic CRT charts.
All finite certificates are rational intervals; no outside digit input.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import importlib.util
import json

p=Path(__file__).resolve().parents[1]/'principia_euleri_cyclotomica/probe.py'
s=importlib.util.spec_from_file_location('bern_eul',p);E=importlib.util.module_from_spec(s);s.loader.exec_module(E)
SIXTH=Q(1,6)


def B2(x):
    t=x%1
    return t*t-t+SIXTH


def green(phases):
    """Exact pairwise B2 sum, evaluated by sorting and two prefix moments."""
    y=sorted(x%1 for x in phases)
    n=len(y)
    if not n:raise ValueError('empty empirical law')
    a=b=linear=quad=Q()
    for k,x in enumerate(y):
        linear+=k*x-a
        quad+=k*x*x-2*x*a+b
        a+=x;b+=x*x
    return SIXTH+2*(quad-linear)/(n*n)


def direct_green(phases):
    return sum((B2(x-y) for x in phases for y in phases),Q())/len(phases)**2


def mean(xs):
    return sum(xs,Q())/len(xs)


def interval(center,error,lower,upper):
    lo=max(lower,center-error);hi=min(upper,center+error)
    assert lo<=hi
    return lo,hi


def green_interval(phases,errors):
    return interval(green(phases),2*mean(errors),Q(),SIXTH)


def budget(phases,errors,m):
    """Exact orthogonal spectral budget of the empirical centered phases.
    For true uniform vacuum of order m, folded energy is that of mR.
    """
    if m<1 or len(phases)!=len(errors):raise ValueError('invalid budget')
    j=green(phases)
    f=green([m*y for y in phases])/m**2
    t=j-f
    assert 0<=f<=SIXTH/m**2 and 0<=t<=SIXTH*(1-Q(1,m*m))
    J=green_interval(phases,errors)
    fold=interval(f,2*mean(errors)/m,Q(),SIXTH/m**2)
    cross=(max(Q(),J[0]-fold[1]),min(SIXTH*(1-Q(1,m*m)),J[1]-fold[0]))
    assert cross[0]<=cross[1]
    tr=mean([B2(y) for y in phases])
    trf=mean([B2(m*y) for y in phases])/m**2
    trB=interval(tr,mean(errors),-Q(1,12),SIXTH)
    trF=interval(trf,mean(errors)/m,-Q(1,12)/m**2,SIXTH/m**2)
    assert (tr-trf)**2<=SIXTH*(1-Q(1,m*m))*t
    return {'m':m,'center_green':str(j),'center_folded':str(f),'center_transverse':str(t),
            'green':[str(x) for x in J],'folded':[str(x) for x in fold],
            'transverse':[str(x) for x in cross],'pure_ceiling':str(SIXTH/m**2),
            'exceeds_pure_ceiling':J[0]>SIXTH/m**2,
            'signed_trace':[str(x) for x in trB],'folded_trace':[str(x) for x in trF]}


def conditional_cost(residual,coords,axes,errors):
    """Green variance under conditional averaging along declared axes."""
    gs=defaultdict(list)
    for x,r in zip(coords,residual):
        gs[tuple(t for i,t in enumerate(x) if i not in axes)].append(r)
    cost=SIXTH-sum((Q(len(v),len(residual))*green(v) for v in gs.values()),Q())
    return cost,interval(cost,2*mean(errors),Q(),SIXTH)


def jordan2(n):
    if n<1:raise ValueError('positive required')
    return prod(p**(2*s)-p**(2*s-2) for p,s,_ in E.U.powers(n))


def euler_bound(D):
    return Q(sum(Q(jordan2(a),a) for a in E.divisors(D)),D*D)


def fold_mean(K,D):
    if K<2 or D<1:raise ValueError('invalid fold mean')
    direct=sum((Q((K-d)*gcd(D,d)**2,D**2) for d in range(1,K)),Q())*Q(2,K*(K-1))
    div=sum((jordan2(a)*E.folded_pairs(K,a) for a in E.divisors(D)),Q())/D**2
    assert direct==div<=euler_bound(D)
    return direct


def sqrt_upper(x,scale=10**12):
    if x<0:raise ValueError('negative')
    v=x*scale**2
    r=isqrt(v.numerator//v.denominator)
    if Q(r*r)<v:r+=1
    return Q(r,scale)


def native_case(bank,fresh,K,offset=0):
    c=E.chart(bank,fresh)
    L,M=c['L'],c['M'];D=c['fold_modulus']
    n0=c['start']+offset*M
    # Materialize only the authentic endpoints needed for this window.
    raw=[];ys=[];es=[];xs=[];ws=[]
    for i in range(L+K-1):
        n=n0+i*M;x=E.coords(c,offset+i);w=E.value(c,x)
        floor,err=E.floor_phase(n)
        y=Q(floor,E.C.SCALE)
        raw.append([n,list(x),floor,str(err)])
        ys.append(y);es.append(err);xs.append(x);ws.append(w)
    assert len(set(xs[:L]))==L
    phase=budget(ys[:L],es[:L],L)
    phase_cost=[]
    for axis,a in enumerate(c['atoms']):
        q=a['L'];cost,B=conditional_cost([y-w for y,w in zip(ys[:L],ws[:L])],xs[:L],(axis,),es[:L])
        assert Q(phase['center_green'])<=SIXTH/q**2+cost
        phase_cost.append({'p':a['p'],'m':q,'cost':[str(x) for x in B]})
    pairs=[];tr_upper=Q();tr_exact=Q();coercive_upper=Q();transverse_upper=Q()
    for i in range(K):
        for j in range(i+1,K):
            d=j-i;m=D//gcd(D,d)
            dy=[ys[t+j]-ys[t+i] for t in range(L)]
            de=[es[t+j]+es[t+i] for t in range(L)]
            dw=[ws[t+j]-ws[t+i] for t in range(L)]
            # Native delta W distribution is uniform on exact coset of order m.
            hx=defaultdict(int)
            for w in dw:hx[w%1]+=1
            assert len(hx)==m and len(set(hx.values()))==1
            z=min(hx);assert set(hx)=={(z+Q(a,m))%1 for a in range(m)}
            b=budget(dy,de,m)
            cost,CI=conditional_cost([y-w for y,w in zip(dy,dw)],xs[i:i+L],tuple(range(len(fresh))),de)
            assert Q(b['center_transverse'])<=cost
            tr_exact+=mean([B2(y) for y in dy])
            tr_upper+=Q(b['signed_trace'][1])
            T=Q(b['transverse'][1]);transverse_upper+=T
            coercive_upper+=SIXTH/m**2+sqrt_upper(SIXTH*(1-Q(1,m*m))*T)
            pairs.append({'i':i,'j':j,'pure_coset_size':m,
                'pure_green':str(SIXTH/m**2),'conditional_residual_cost':[str(x) for x in CI],**b})
    A=SIXTH/K+2*tr_exact/K**2
    # Independent finite Hilbert Gram calculation, same actual approximated path.
    direct=mean([sum((B2(ys[t+i]-ys[t+j]) for i in range(K) for j in range(K)),Q())/K**2 for t in range(L)])
    assert A==direct>=0
    boundary=sqrt_upper(SIXTH)*Q(K-1,L)
    bound=boundary+sqrt_upper(SIXTH/K+2*coercive_upper/K**2)
    signed_bound=boundary+sqrt_upper(max(Q(),SIXTH/K+2*tr_upper/K**2))
    assert Q(phase['green'][0])<=bound**2
    assert Q(phase['green'][0])<=signed_bound**2
    return {**c,'start':n0,'offset':offset,'K':K,'phase':phase,'phase_axis_costs':phase_cost,
        'pairs':pairs,'fold_mean':str(fold_mean(K,D)),'uniform_euler_bound':str(euler_bound(D)),
        'mean_transverse_upper':str(2*transverse_upper/(K*(K-1))),
        'signed_window_J_upper':str(min(SIXTH,signed_bound**2)),
        'coercive_window_J_upper':str(min(SIXTH,bound**2)),
        'raw_n_coords_floor_error':raw}


def controls():
    L=15;w=[Q(i,L) for i in range(L)];zero=[Q()]*L
    out={}
    for key,r in [('constant',[Q()]*L),('coherent',[-x for x in w]),('reinforce',w)]:
        y=[x+t for x,t in zip(w,r)]
        out[key]=budget(y,zero,L)
    # Exact independently sampled product of a 15-grid and a nontrivial
    # residual law; contrast this declared reference with native coupling.
    y=[x+r for x,r in product(w,(Q(1,7),Q(3,7)))]
    out['product']=budget(y,[Q()]*len(y),L)
    return out


def run():
    E.C.calibrate()
    cases=[native_case([],[(3,3),(5,3)],4),
           native_case([(3,1)],[(3,4),(5,3)],4),
           native_case([],[(3,3),(5,2)],5,45)]
    return {'scope':'exact Bernoulli sums and rational native interval budgets, no normality claim',
        'controls':controls(),'native':cases,'floor_scale':E.C.SCALE,
        'euler_factors':[{ 'D':D,'K':K,'fold_mean':str(fold_mean(K,D)),
           'uniform_bound':str(euler_bound(D))} for D,K in [(15,16),(15,31),(5,16),(225,40),(81,19)]]}

if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
