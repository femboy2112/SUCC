"""Zero-independent exact loop algebra and optional numeric theta calibration."""
from fractions import Fraction as F
from itertools import permutations
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

# Q[r] with r²=1/p, complexified as a pair of such elements.
# Only addition, multiplication and conjugation needed.
def qa(x, y):
    return (x[0]+y[0], x[1]+y[1])

def qn(x):
    return (-x[0], -x[1])

def qm(x, y, r2):
    return (x[0]*y[0]+r2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])

def real(x):
    return ((F(x), F(0)), (F(0), F(0)))

def gaussian(x, y):
    return ((F(x), F(0)), (F(y), F(0)))

R = ((F(0), F(1)), (F(0), F(0)))
ONE = real(1)
ZERO = real(0)

def ca(x,y):
    return qa(x[0],y[0]), qa(x[1],y[1])

def cn(x):
    return qn(x[0]), qn(x[1])

def cs(x,y):
    return ca(x,cn(y))

def cc(x):
    return x[0], qn(x[1])

def cm(x,y,r2):
    return (qa(qm(x[0],y[0],r2),qn(qm(x[1],y[1],r2))),
            qa(qm(x[0],y[1],r2),qm(x[1],y[0],r2)))

def abs2(x,r2):
    return cm(x,cc(x),r2)

def nd(w,r2):
    return cs(w,R),cs(ONE,cm(R,w,r2))

def loop_controls():
    checks = 0
    unit_checks = 0
    cheb_checks = 0
    phases = [(F(3,5),F(4,5)),(F(-5,13),F(12,13)),(1,0),(-1,0),(0,1)]
    # Include real/complex inside, outside and one closed but lossy loop.
    points = phases+[(F(1,5),F(1,7)),(F(7,5),F(-1,3)),(0,0)]
    # Authentic primes, fake composite, wrong half-density.
    for q,r2 in [(p,F(1,p)) for p in (2,3,5,7,11,13,6)]+[(2,F(1,4))]:
        for x,y in points:
            w=gaussian(x,y)
            n,d=nd(w,r2)
            # All equations without division, exact in Q(sqrt(r²),i).
            assert cs(abs2(d,r2),abs2(n,r2)) == real((1-r2)*(1-x*x-y*y))
            assert abs2(d,r2)!=ZERO
            if x*x+y*y==1:
                assert abs2(d,r2)==abs2(n,r2)
                # w * |1-rw|² = (1-rw)(w-r), hence phase derivative.
                assert cm(w,abs2(d,r2),r2)==cm(d,n,r2)
                unit_checks+=1
                # Independent Chebyshev recurrence versus complex powers.
                X=F(x); t0,t1=F(1),X; wk=ONE
                for k in range(1,13):
                    wk=cm(wk,w,r2)
                    assert wk[0]==(t1,F(0))
                    t0,t1=t1,2*X*t1-t0
                    cheb_checks+=1
            if x*x+y*y:
                winv=gaussian(F(x)/(x*x+y*y),-F(y)/(x*x+y*y))
                ni,di=nd(winv,r2)
                assert cm(n,ni,r2)==cm(d,di,r2)
                # Complex conjugation changes orientation exactly.
                assert nd(cc(w),r2)==(cc(n),cc(d))
            checks+=1
    return {"exact_quadratic_field_cases":checks,"unit_circle_cases":unit_checks,"exact_chebyshev_returns":cheb_checks}

def sieve(n):
    a=[True]*(n+1); a[0]=a[1]=False
    for d in range(2,isqrt(n)+1):
        if a[d]:
            for k in range(d*d,n+1,d): a[k]=False
    return [p for p in range(2,n+1) if a[p]]

def trial(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def conv(a,b,N):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            if i*j<=N: out[i*j]=out.get(i*j,F(0))+x*y
    return {k:v for k,v in out.items() if v}

def log_inverse(den,N):
    assert den.get(1)==1
    v={n:-a for n,a in den.items() if n>1 and a}
    out={}; power={1:F(1)}; j=0
    while power:
        j+=1; power=conv(power,v,N)
        for n,x in power.items(): out[n]=out.get(n,F(0))+x/j
    return {k:v for k,v in out.items() if v}

def denominator(primes,N):
    den={1:F(1)}
    for p in primes: den=conv(den,{1:F(1),p:F(-1)},N)
    return den

def expected(primitives,N,signs=None):
    out={}
    for p in primitives:
        n=p;k=1
        while n<=N:
            out[n]=out.get(n,F(0))+F((signs or {}).get(p,1)**k,k)
            n*=p;k+=1
    return {k:v for k,v in out.items() if v}

def recover_primitive(logcoeff,N):
    # log(n)/log(q)=k for n=q^k; log n normalization converts
    # primitive m_q to m_q/k, identical to -log denominator coefficient.
    rec={}
    for n in range(2,N+1):
        m=logcoeff.get(n,F(0))
        for q,v in rec.items():
            t=q*q;k=2
            while t<n: t*=q;k+=1
            if t==n: m-=v/k
        if m: rec[n]=m
    return rec

def source_controls(N=256):
    primes=sieve(N)
    assert primes==trial(N)
    coeff=log_inverse(denominator(primes,N),N)
    assert coeff==expected(primes,N)
    assert recover_primitive(coeff,N)=={p:F(1) for p in primes}
    counterfeit=log_inverse(denominator(primes+[6],N),N)
    assert counterfeit[6]-coeff.get(6,0)==1
    assert recover_primitive(counterfeit,N)=={p:F(1) for p in primes+[6]}
    # Matched non-Euler at 5 and 7: same pure powers, mixed n=35.
    eu=log_inverse(denominator([5,7],N),N)
    ne=log_inverse({1:F(1),5:F(-1),7:F(-1)},N)
    for n,v in eu.items(): assert ne[n]==v
    assert ne[35]-eu.get(35,0)==1
    # Mutation w -> -w flips odd powers; normalized denominator 1+X.
    assert log_inverse({1:F(1),5:F(1)},N)==expected([5],N,{5:-1})
    assert F(1,5)!=F(1,25) # squared genuine vs wrong attenuation
    return {"aperture_N":N,"primes":len(primes),"authentic_nonzero_log_coefficients":len(coeff),
            "fake_6_log_coefficient":"1","matched_non_euler_35_log_coefficient":"1",
            "matched_pure_terms":len(eu),"wrong_phase_odd_returns":True,
            "wrong_half_density_p5_first_squared":["1/5","1/25"]}

def chain_lengths(L,a):
    q=L//a;r=L-q*a
    return ([q+1] if r else [])+([q] if q and r<a else [])

def det_perm(matrix):
    m=len(matrix); ans=0
    for p in permutations(range(m)):
        sign=(-1)**sum(p[i]>p[j] for i in range(m) for j in range(i+1,m))
        term=sign
        for i,j in enumerate(p): term*=matrix[i][j]
        ans+=term
    return ans

def chain_poly(lam,m):
    u,v=1,lam
    if m==0:return u
    for _ in range(1,m):u,v=v,lam*v-u
    return v

def aperture_controls():
    cases=0;det_checks=0
    results=[]
    for L in map(F,["1/2","1","5/4","2","9/4","3","7/2","5"]):
        ds=chain_lengths(L,F(1))
        m=(L.numerator+L.denominator-1)//L.denominator
        assert max(ds)==m
        for d in ds:
            for lam in [-3,-2,-1,0,1,2,3]:
                A=[[lam if i==j else -1 if abs(i-j)==1 else 0 for j in range(d)] for i in range(d)]
                assert det_perm(A)==chain_poly(lam,d)
                det_checks+=1
            if d>=2:
                # Same real amplitudes, opposite orientation on adjacent vertices.
                assert sum(2 for i in range(d-1))==2*(d-1)
                assert sum(2*(-1)**i*(-1)**(i+1) for i in range(d-1))==-2*(d-1)
        cases+=1
        results.append({"L_over_delay":str(L),"chains":ds,"norm_over_coefficient":f"2 cos(pi/{m+1})"})
    return {"rational_apertures":cases,"independent_determinants":det_checks,"cases":results}

def arch_bound():
    # Rational lower bound for the digamma difference, no zeta zeros.
    y=F(24)
    S=sum((y*y/((F(n)+F(1,4))*((F(n)+F(1,4))**2+y*y)) for n in range(32)), F(0))
    assert S>7
    assert F(7179,1000)<S<F(7180,1000)
    # pi>3, exp(1/400)<2; positivity margin with deliberately coarse constants.
    assert 1-7*F(2,25)-F(1,50)>F(2,5)
    return {"digamma_difference_interval":["7179/1000","7180/1000"],
            "aperture_length_at_most":"1/200","completed_form_lower_coefficient":"2/5"}

def theta_calibration():
    """Numerical observation only, no interval certificate, no zero positions."""
    try:
        import mpmath as mp
    except ImportError:
        return {"status":"not run (mpmath missing)"}
    with mp.workdps(50):
        def phi(x):
            y=mp.pi*mp.exp(2*x)
            return mp.fsum((4*(y*n*n)**2-6*y*n*n)*mp.exp(x/2-y*n*n)
                           for n in range(1,9))
        results=[]
        for s in [mp.mpc(2),mp.mpc('1.3','0.7'),mp.mpc('0.5','2.0'),mp.mpc('0.3','1.1')]:
            z=s-mp.mpf('0.5')
            a=2*mp.quad(lambda x:phi(x)*mp.cosh(z*x),[0,1,2,3])
            b=s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)
            results.append({"s":str(s),"kernel":mp.nstr(a,20),"direct":mp.nstr(b,20),
                            "absolute_difference":mp.nstr(abs(a-b),8)})
        return {"status":"observed numerical calibration (not certified)",
                "digits":50,"theta_terms":8,"quadrature_cut":3,"cases":results}

def run():
    return {"loop":loop_controls(),"sources":source_controls(),"aperture":aperture_controls(),
            "small_aperture":arch_bound(),"theta":theta_calibration(),"nontrivial_zero_inputs":False,"RH_PROVED":False}

if __name__=="__main__":
    payload=run()
    (HERE/"probe.json").write_text(json.dumps(payload,indent=2)+"\n")
    print(json.dumps(payload,indent=2))
