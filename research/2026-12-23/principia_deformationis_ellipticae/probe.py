"""Exact residual jets, source lift and algebraic Gauss-Manin receipts."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
import importlib.util
import json

P = Path(__file__).resolve().parents[1]/'principia_tori_arithmetici'
spec=importlib.util.spec_from_file_location('deform_tori',P/'probe.py')
T=importlib.util.module_from_spec(spec);spec.loader.exec_module(T)


def jets(x,z,y):
    x,z,y=map(Q,(x,z,y))
    if x==0 or x==Q(-1,432) or z==0 or z**3+x==0 or y*y+z*y!=z**3+x:
        raise ValueError('smooth curve and regular slope/log chart required')
    t=y/z; e=x/z**3
    j1=(1-2*e)/(1+e)
    j2=9*e*(2*t+1)/(1+e)**2
    # An independent calculation using the polynomial invariant vector field.
    Dz=2*y+z; Dy=3*z*z-y
    Dt=(Dy*z-y*Dz)/z**2
    De=-3*x*Dz/z**4
    assert Dt/(t*(t+1))==j1
    assert -3*De/(1+e)**2==j2
    return j1,j2


def reconstruct(j1,j2):
    """Two rational invariant jets determine even x, in the regular chart."""
    j1,j2=Q(j1),Q(j2)
    if j1 in (1,-2):
        raise ValueError('degenerate or missing chart')
    e=(1-j1)/(j1+2)
    t=(j2/((1-j1)*(j1+2))-1)/2
    z=t*(t+1)/(1+e)
    x=e*z**3; y=t*z
    if z==0 or x in (0,Q(-1,432)) or z**3+x==0:
        raise ValueError('not a regular source point')
    if jets(x,z,y)!=(j1,j2):
        raise ValueError('inconsistent data')
    return x,z,y


def vp(a,p):
    a=Q(a)
    if a==0 or not T.prime(p):
        raise ValueError('nonzero exact rational, genuine prime')
    n,d=abs(a.numerator),a.denominator;out=0
    while n%p==0:n//=p;out+=1
    while d%p==0:d//=p;out-=1
    return out


def cubic(x,t,z):
    return z**3-t*(t+1)*z*z+x


def bisect(x,t,a,b,steps=30):
    a,b=Q(a),Q(b)
    fa,fb=cubic(x,t,a),cubic(x,t,b)
    if fa==0:return a,a
    if fb==0:return b,b
    if fa*fb>0:raise ValueError('no certified bracket')
    for _ in range(steps):
        m=(a+b)/2;fm=cubic(x,t,m)
        if fm==0:return m,m
        if fa*fm<0:b,fb=m,fm
        else:a,fa=m,fm
    return a,b


def lift(x,t,steps=36):
    """Full three-sheet fibre; nonreal pair retained by exact polynomial."""
    x,t=Q(x),Q(t)
    if x<=0 or t<0 or steps<1:
        raise ValueError('positive real deformation, nonnegative clock')
    A=t*(t+1);disc=x*(4*A**3-27*x)
    neg=bisect(x,t,-(A+x+1),0,steps)
    out={'negative':neg}
    if disc==0:
        out['fold']=(2*A/3,2*A/3)
    elif disc>0:
        out['small']=bisect(x,t,0,2*A/3,steps)
        out['large']=bisect(x,t,2*A/3,A,steps)
    return {'x':x,'t':t,'A':A,'discriminant':disc,
            'real':out,'nonreal_pair':disc<0,
            'multiplicity':{'negative':1,**({'fold':2} if disc==0 else {'small':1,'large':1} if disc>0 else {})},
            'polynomial':(Q(1),-A,Q(0),x)}


def epsilon_interval(info,branch):
    if branch not in info['real']:
        raise ValueError('requested real branch is unavailable; retain full fibre')
    lo,hi=info['real'][branch]
    if lo<=0:
        raise ValueError('positive interval required')
    x=info['x'];return x/hi**3,x/lo**3


def correction_density(info):
    """Enclose (omega-dlog rho)/dt on the large real successor sheet."""
    lo,hi=epsilon_interval(info,'large')
    if hi>=Q(1,2):raise ValueError('refine bracket beyond fold')
    A=info['A']
    return 3*lo/((1-2*lo)*A),3*hi/((1-2*hi)*A)


def edge(x,m):
    x,m=Q(x),Q(m)
    a,b=lift(x,m),lift(x,m+1)
    u,v=correction_density(a),correction_density(b)
    # density strictly decreases on this entire real branch.
    return v[0],u[1]


# Sparse bivariate rational polynomial operations for exact symbolic identities,
# no CAS dependency, coefficients indexed by (power of x, power of z).
def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items():out[k]=out.get(k,Q())+v
    return {k:v for k,v in out.items() if v}


def scale(p,c):return {k:v*c for k,v in p.items() if v*c}


def mul(p,q):
    out={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():
            ij=i+k,j+l;out[ij]=out.get(ij,Q())+a*b
    return {k:v for k,v in out.items() if v}


def dz(p):return {(i,j-1):j*v for (i,j),v in p.items() if j}


def dx(p):return {(i-1,j):i*v for (i,j),v in p.items() if i}


ONE={(0,0):Q(1)};X={(1,0):Q(1)};Z={(0,1):Q(1)}
D=add(ONE,scale(X,432));F=add(scale(mul(mul(Z,Z),Z),4),mul(Z,Z),scale(X,4))


def gm_polynomial_receipts():
    # Cleared denominators 2*x*D and D, respectively.
    P0=add(scale(X,-24),scale(mul(add(scale(X,288),ONE),Z),-1),scale(mul(Z,Z),-4))
    P1=add(scale(ONE,2),scale(Z,-12),scale(mul(Z,Z),-144))
    AB0=add(scale(X,-144),scale(Z,2))
    AB1=add(scale(ONE,12),scale(Z,72))
    R0=add(mul(AB0,F),mul(dz(P0),F),scale(mul(P0,dz(F)),Q(-1,2)),scale(mul(X,D),4))
    R1=add(mul(AB1,F),mul(dz(P1),F),scale(mul(P1,dz(F)),Q(-1,2)),scale(mul(Z,D),2))
    assert not R0 and not R1
    return [R0,R1]


def gm(x):
    x=Q(x);d=1+432*x
    if x==0 or d==0:raise ValueError('singular deformation')
    return ((-72/d,1/(x*d)),(12/d,72/d))


def pf_check(x):
    x=Q(x);d=1+432*x
    (a,b),(c,minus_a)=gm(x)
    ap=72*432/d**2
    log_b_derivative=-(1+864*x)/(x*d)
    coeff=ap+a*a+b*c-log_b_derivative*a
    assert a+minus_a==0
    assert coeff==-Q(60)/(x*d)
    return log_b_derivative,coeff


def period_recurrence(n):
    a=Q(1);out=[a]
    for k in range(n):
        a=-a*(432*k*(k+1)+60)/(k+1)**2
        out.append(a)
    return out


def binomial(q,k):
    a=Q(1)
    for j in range(k):a*=Q(q-j,j+1)
    return a


def residue_coeff(n):
    return binomial(Q(-1,2),n)*4**n*binomial(Q(-1,2)-n,2*n)*4**(2*n)


def period_controls(n):
    out=period_recurrence(n)
    assert out==[Q((-1)**k*factorial(6*k),factorial(3*k)*factorial(2*k)*factorial(k)) for k in range(n+1)]
    assert out==[residue_coeff(k) for k in range(n+1)]
    return out


def finite_period_clock(x,K):
    """x-adic regular solution: retain signed polynomial and Euclidean carry."""
    if type(x) is not int or x<2 or type(K) is not int or K<1:
        raise ValueError('integer composite aperture and positive cutoff required')
    c=period_controls(K-1)
    raw=[int(v)*x**n for n,v in enumerate(c)]
    total=sum(raw);mod=x**K;q,r=divmod(total,mod)
    assert q*mod+r==total
    return dict(x=x,K=K,coefficients=[int(v) for v in c],signed_terms=raw,
                total=total,modulus=mod,carry=q,residue=r)


def jsonify(v):
    if isinstance(v,Q):return str(v)
    if isinstance(v,dict):return {k:jsonify(w) for k,w in v.items()}
    if isinstance(v,(tuple,list)):return [jsonify(w) for w in v]
    return v


def source_receipt(x,indices,future_cut):
    # Parent source and shadow receipt remains intact; actual source tick
    # t=n is the genuine successor, 1+X_n an explicitly separate aperture.
    native=T.native_bbp(x,indices,future_cut)
    rows=[]
    for r in native['rows']:
        n=r['n'];Xn=Q(r['X'])
        tick=lift(x,n)
        alt=lift(x,1+Xn)
        info={'n':n,'X':str(Xn),'chronological':tick,'forward_readout':alt}
        if 'large' in tick['real']:
            info['successor_excess_interval']=edge(x,n)
        rows.append(info)
    return dict(native=native,branches=rows)


def run():
    # Generated rational points are controls, not actual BBP observations.
    jet_rows=[]
    for z,t in product([Q(1),Q(2),Q(3),Q(1,4),Q(-2)], [Q(2),Q(3),Q(5),Q(7),Q(-3),Q(1,2)]):
        x=z*z*(t*(t+1)-z);y=t*z
        if x in (0,Q(-1,432)) or z**3+x==0:continue
        j=jets(x,z,y);assert reconstruct(*j)==(x,z,y)
        inv=jets(x,z,-y-z);assert inv==(j[0],-j[1])
        primes=[]
        for p in (2,3,5,7,11):
            e=x/z**3
            if vp(e,p)>0:
                assert vp(1-j[0],p)==vp(e,p)+vp(Q(3),p)
                if j[1]!=0:
                    assert vp(j[1],p)==vp(e,p)+2*vp(Q(3),p)+vp(2*t+1,p)
                primes.append(p)
        jet_rows.append([x,z,y,*j,primes])
    # Exact fold versus unresolved projection; t=2,A=6,z=4,x=32.
    assert jets(32,4,8)==(0,10)
    assert reconstruct(0,10)==(32,4,8)
    assert lift(32,2)['multiplicity']=={'negative':1,'fold':2}
    assert lift(35,2)['nonreal_pair']
    assert lift(15,2)['discriminant']>0
    gm_polynomial_receipts()
    G=[[x,gm(x),pf_check(x)] for x in [Q(1,1000),Q(1,7),Q(-1,1000),Q(-1,400),Q(35),Q(77)]]
    periods=period_controls(18)
    windows=[[x,m,edge(x,m)] for x,m in [(15,3),(35,4),(77,7),(143,9),(35,20)]]
    clocks=[]
    for x in (6,35,45,77):
        low,high=finite_period_clock(x,6),finite_period_clock(x,10)
        assert high['residue']%low['modulus']==low['residue']
        for p in range(2,x+1):
            if T.prime(p) and x%p==0:
                assert (high['total']-low['total'])%p**(6*vp(x,p))==0
        clocks.append([low,high])
    return jsonify(dict(jets=jet_rows,gauss_manin=G,periods=periods,windows=windows,period_clocks=clocks,
        fold=lift(32,2),below=lift(35,2),above=lift(15,2),
        sources=[source_receipt(35,list(range(0,7)),10),
                 source_receipt(77,list(range(4,9)),12)],
        unknown='outside declared histories/contexts, not zero or a fitted phase'))

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':')))
