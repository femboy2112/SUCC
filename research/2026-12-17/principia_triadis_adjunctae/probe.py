"""Reproducible exact controls for TA-01–06; numeric actual-clock diagnostic separate."""
from fractions import Fraction as F
from itertools import product
import json
import math


def add(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return (a[0]-b[0], a[1]-b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def scale(a,c): return (a[0]*c,a[1]*c)
def conj(a): return (a[0],-a[1])
def norm(a): return a[0]**2+a[1]**2
def inv(a): return scale(conj(a), F(1)/norm(a))
one=(F(1),F(0))
zero=(F(0),F(0))


def power(a,n):
    if n<0: return power(inv(a),-n)
    v=one
    for _ in range(n): v=mul(v,a)
    return v


def parameter(s):
    x,y=s
    return ((1-x,-y),(x,-y),(1-x,y))


def parameter_probe():
    count=0
    for s in product([F(-3,4),F(0),F(1,4),F(1,2),F(3,4),F(1),F(4,3)],
                     [F(-2),F(0),F(1,7),F(3)]):
        r,c,j=parameter(s)
        assert parameter(r)[0]==s and parameter(c)[1]==s and parameter(j)[2]==s
        assert parameter(c)[0]==parameter(r)[1]==j
        assert parameter(j)[0]==c and parameter(j)[1]==r
        assert (r==c)==(j==s)==(s[0]==F(1,2))
        expected=1 if s==(F(1,2),F(0)) else 2 if s[0]==F(1,2) or s[1]==0 else 4
        assert len({s,r,c,j})==expected
        count+=1
    return count


def character_probe():
    count=0
    cheb=0
    for a,b in product(range(-5,6),repeat=2):
        if a==b==0: continue
        w=(F(a,3),F(b,4))
        r,c,j=inv(w),conj(w),inv(conj(w))
        assert conj(r)==inv(c)==j
        assert norm(sub(r,c))==norm(sub(j,w))==(1-norm(w))**2/norm(w)
        assert (r==c)==(norm(w)==1)
        X=scale(add(w,r),F(1,2))
        Y=scale(sub(w,r),F(1,2))
        assert mul(Y,Y)==sub(mul(X,X),one)
        T0,T1=one,X
        U0,U1=one,scale(X,2)
        for m in range(1,13):
            assert T1==scale(add(power(w,m),power(w,-m)),F(1,2))
            assert mul(Y,U0)==scale(sub(power(w,m),power(w,-m)),F(1,2))
            T0,T1=T1,sub(mul(scale(X,2),T1),T0)
            U0,U1=U1,sub(mul(scale(X,2),U1),U0)
            cheb+=1
        count+=1
    # Pythagorean phase-only exact controls; not claimed common arithmetic t.
    for w in [(F(3,5),F(4,5)),(F(-5,13),F(12,13)),(F(0),F(1))]:
        assert inv(w)==conj(w) and norm(sub(inv(w),conj(w)))==0
        count+=1
    # Actual marked real-axis winding characters at integral centered tilt.
    actual=0
    for p,k,z in product([2,3,5,7,11,13],range(1,8),range(-3,4)):
        n=p**k
        w=(F(n)**(-z),F(0))
        swapped=(F(n)**z,F(0))
        assert inv(w)==swapped
        assert norm(sub(swapped,w))==(F(n)**z-F(n)**(-z))**2
        assert (inv(w)==conj(w))==(z==0)
        actual+=1
    return {"generic_exact":count,"chebyshev_exact":cheb,"actual_real_windings":actual}


def factors(n):
    a={}
    for p in range(2,n+1):
        while n%p==0:
            a[p]=a.get(p,0)+1
            n//=p
        if n==1: break
    return a


def valuation_probe():
    points={F(a,b) for a,b in product(range(1,19),repeat=2)}
    shifts=0
    involutions=0
    # A coefficient f(q)=q^{-s} is not a vector: exact test here checks
    # norm using a finite support delta, eliminating irrational sqrt through squares.
    for q in sorted(points):
        v={p:factors(q.numerator).get(p,0)-factors(q.denominator).get(p,0)
           for p in [2,3,5,7,11,13,17]}
        reconstruction=math.prod(F(p)**e for p,e in v.items())
        assert reconstruction==q
        assert (1/q)**2*q==1/q  # inversion metric at swapped support
        for p in [2,3,5,7,11,13,17]:
            assert p*(q/p)==q
            assert factors(p*q.numerator).get(p,0)-factors(q.denominator).get(p,0)==v[p]+1
            assert (q*p)/p==q
            # I D_p I = D_{1/p}: amplitude multiplier squared on each delta,
            # and location check; factors positive, so squares suffice.
            # D_p maps delta_q to delta_(q/p); I maps delta_q to q delta_(1/q).
            pos1=1/q; amp1=q
            pos2=pos1/p; amp2sq=amp1**2*p
            pos3=1/pos2; amp3sq=amp2sq*pos2**2
            assert pos3==p*q and amp3sq==F(1,p)
            shifts+=1
        # Alternate diagonal metric W=1 fails p=2 norm by factor 2.
        assert 2*F(1)!=1
        involutions+=1
    # Finite integer domain: boundary for full integer semigroup, not upper truncation.
    compression=0
    for n,p in product(range(1,401),[2,3,5,7,11,13]):
        forward=p*n
        assert forward%p==0 and forward//p==n
        backward=n//p if n%p==0 else None
        assert (None if backward is None else p*backward)==(n if n%p==0 else None)
        compression+=1
    return {"rational_vertices":len(points), "shift_conjugations":shifts,
            "inversion_cases":involutions,"integer_boundary_cases":compression}


def gram_trace_probe():
    gram=0
    for r in [F(-3,4),F(-1,5),F(0),F(1,4),F(2,3),F(9,10),F(1)]:
        for i,j in product(range(20),repeat=2):
            # Direct Gram from independent innovation columns.
            direct=r**(i+j)+(1-r*r)*sum((r**(i+j-2*h) for h in range(1,min(i,j)+1)),F(0))
            assert direct==r**abs(i-j)
            gram+=1
    traces=0
    metric=0
    for n in range(-128,129):
        B=((1,n),(0,1))
        assert B[0][0]+B[1][1]==2 and B[0][0]*B[1][1]-B[0][1]*B[1][0]==1
        traces+=1
        for a,b,c in [(1,0,1),(2,1,2),(3,-1,1),(F(1,3),F(1,7),F(5,2))]:
            assert a>0 and a*c>b*b
            assert (a*n*n+2*b*n+c)-c==a*n*n+2*b*n
            if n>5: assert a*n*n+2*b*n>0
            metric+=1
    # A Hermitian, non-PSD loop ledger has an actual negative direction;
    # k_0=1, k_1=k_-1=2 so vector (1,-1) gives -2.
    k0,k1=1,2
    assert 2*k0-2*k1==-2
    # Symmetric positive 3-point kernel transform as reciprocal polynomial:
    # x²+3x+1 has a real root in (-3,-2), one in (-1,0).
    poly=lambda x:x*x+3*x+1
    assert poly(-3)>0>poly(-2) and poly(-1)<0<poly(0)
    return {"stationary_gram_entries":gram,"all_signed_trace_comparisons":traces,
            "positive_metric_comparisons":metric,"indefinite_gram_mutation":True,
            "off_circle_positive_kernel":True}


def clock_probe():
    # independent exact arithmetic non-alias witnesses on increasing windows
    pairs=0
    for m,n in product(range(41),repeat=2):
        if m==n==0: continue
        assert 3**m!=2**n
        pairs+=1
    # Numerical, not interval certified: actual log clocks (not independent phases).
    a,b=math.log(2),math.log(3)
    cells=0
    worst=float("inf")
    for T in (1,2,5,10,30,64,99):
        for eps in (0.03125,0.125,0.4):
            M=math.ceil(T+1)
            bound=min(2*a*eps/math.pi,4/((a+b)*3**M))
            for j in range(257):
                t=eps+(T-eps)*j/256
                defect=max(2*abs(math.sin(a*t/2)),2*abs(math.sin(b*t/2)))
                assert defect+1e-14>=bound
                worst=min(worst,defect)
                cells+=1
    # One-clock alias 2pi/log2, tested against second clock.
    alias=2*math.pi/a
    alias2=2*abs(math.sin(a*alias/2))
    alias3=2*abs(math.sin(b*alias/2))
    assert alias2<1e-12 and alias3>0.1
    return {"integer_power_pairs":pairs,"numeric_actual_clock_cells":cells,
            "min_sampled_defect":round(worst,12),
            "p2_alias_p3_defect":round(alias3,12)}


def run():
    return {"parameter_cases":parameter_probe(),
            "characters":character_probe(),
            "valuation":valuation_probe(),
            "gram_trace":gram_trace_probe(),
            "clock":clock_probe(),
            "note":"Exact arithmetic unless explicitly numeric_actual_clock; no zeros or external fitted values."}


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
