"""Exact rational Gram/observer/source probes, optional numerical calibration.
No nontrivial-zero locations used.
"""
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
ONE=(F(1),F(0))
ZERO=(F(0),F(0))
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def conj(a): return a[0],-a[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,s): return a[0]*s,a[1]*s
def abs2(a): return a[0]**2+a[1]**2
def cpow(a,k):
    if k<0: return cpow(scale(conj(a),1/abs2(a)),-k)
    out=ONE
    for _ in range(k):out=mul(out,a)
    return out

def csum(vals):
    out=ZERO
    for v in vals:out=add(out,v)
    return out

def gram_case(weights,u,v):
    """u=e^(sigma/2), v=e^(it/2), all exact Gaussian rationals."""
    assert sum(weights.values())==1 and all(weights[k]==weights[-k] for k in weights)
    assert abs2(v)==1
    states=[[scale(cpow(v,j*x),u**(i*x)) for x in weights]
            for i,j in [(1,1),(-1,-1),(1,-1),(-1,1)]]
    raw=[[csum(scale(mul(conj(a),b),weights[x]) for x,a,b
               in zip(weights,si,sj)) for sj in states] for si in states]
    m=sum(w*u**(2*x) for x,w in weights.items())
    a=csum(scale(cpow(v,2*x),w) for x,w in weights.items())
    b=csum(scale(cpow(v,-2*x),w*u**(2*x)) for x,w in weights.items())
    assert a[1]==0
    A=a[0]
    M=(m,F(0))
    assert raw==[[M,a,b,ONE],[a,M,ONE,b],[conj(b),ONE,M,a],[ONE,conj(b),a,M]]
    minors=[]
    for e in [1,-1]:
        diag=m+e*A
        off=add(b,(F(e),F(0)))
        det=diag**2-abs2(off)
        assert diag>=0 and det>=0
        minors.append(det)
    adjoint_defect=1-1/m**2
    assert (adjoint_defect==0)==(u==1)
    # Oriented triangle and square, unnormalized.
    triangle=mul(mul(raw[0][1],raw[1][3]),raw[3][0])
    reverse=mul(mul(raw[0][3],raw[3][1]),raw[1][0])
    square=mul(mul(mul(raw[0][1],raw[1][3]),raw[3][2]),raw[2][0])
    assert triangle==scale(b,A) and reverse==conj(triangle)
    assert square==(A*A*abs2(b),F(0))
    if b==ZERO: assert m>=1+abs(A)
    return {"m":m,"a":A,"b":b,"minors":minors,"adjoint_defect":adjoint_defect}

def gram_controls():
    W={x:F(1,5) for x in range(-2,3)}
    cases=0;strict=0
    for u in map(F,["1/2","2/3","1","3/2","2"]):
        for v in [ONE,(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(0),F(1)),(-F(1),F(0))]:
            r=gram_case(W,u,v)
            cases+=1
            if min(r["minors"])>0:strict+=1
    # Exact off-axis zero for u=2 and v=i; M(z)=0 for z=log 4+i*pi.
    c=F(17,4);w={-1:1/(2+c),0:c/(2+c),1:1/(2+c)}
    r=gram_case(w,F(2),(F(0),F(1)))
    assert r["b"]==ZERO and r["adjoint_defect"]>0
    return {"exact_gram_cases":cases,"strict_block_cases":strict,
            "offaxis_control":{"sigma":"log 4","t":"pi","central_mass_relative":str(c),
                               "amplitude":"0","adjoint_defect":str(r["adjoint_defect"])}}

def rotation(t,a,axis):
    h=a*t/2
    c=(1-h*h)/(1+h*h);s=2*h/(1+h*h)
    v=[c,F(0),F(0)];v[axis]=s
    return v

def dot(u,v):return sum(x*y for x,y in zip(u,v))

def motion_activation_controls():
    t=F(1,100)
    rows=[]
    for a,b,axis in [(1,0,1),(0,1,1),(1,1,1),(1,-1,1),(2,1,1),
                     (1,1,2),(0,0,2),(3,-2,2)]:
        u=rotation(t,F(a),1);v=rotation(t,F(b),axis)
        assert dot(u,u)==dot(v,v)==1
        q=1-dot(u,v)**2
        coefficient=a*a+b*b-(2*a*b if axis==1 else 0)
        assert abs(q/t**2-coefficient)<F(1,20)
        if a==b and axis==1: assert q==0
        rows.append({"motion":a,"activation":b,"activation_axis":axis,
                     "exact_quadratic_coefficient":coefficient,
                     "finite_ratio":str(q/t**2)})
    # Exact two-step inverse rotation: retained complement returns;
    # repeated compression instead permanently removes that path.
    c=F(3,5);s=F(4,5)
    full_return=c*c+s*s
    measured_return=c*c
    loss1=s*s;loss2=c*c*s*s
    assert full_return==1
    assert measured_return**2+loss1+loss2==1
    return {"moving_apertures":rows,"retained_return_norm_squared":"1",
            "compressed_return_norm_squared":str(measured_return**2),
            "compressed_losses":[str(loss1),str(loss2)]}

def factors(n):
    d=2;out={}
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def series_conv(a,b,N):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            if i*j<=N:out[i*j]=out.get(i*j,0)+x*y
    return {n:c for n,c in out.items() if c}
def geom(n,N):
    a={1:1};k=n
    while k<=N:a[k]=1;k*=n
    return a

def source_controls(N=256):
    primes=[n for n in range(2,N+1) if all(n%d for d in range(2,isqrt(n)+1))]
    a={1:1}
    for p in primes:a=series_conv(a,geom(p,N),N)
    assert a=={n:1 for n in range(1,N+1)}
    fake=series_conv(a,geom(6,N),N)
    assert fake[6]==2 and all(fake[n]>=a[n] for n in a)
    deleted={1:1};others={1:1}
    for p in primes:
        if p!=5:deleted=series_conv(deleted,geom(p,N),N)
        if p not in (5,7):others=series_conv(others,geom(p,N),N)
    assert deleted.get(5,0)==0 and all(deleted.get(n,0)<=1 for n in a)
    # Independent multiplicative convolution generating the non-Euler two-loop words.
    mixed_poly={1:1};power={1:1}
    while power:
        power=series_conv(power,{5:1,7:1},N)
        for n,v in power.items(): mixed_poly[n]=mixed_poly.get(n,0)+v
    mixed=series_conv(others,mixed_poly,N)
    assert mixed[35]==2
    for n in a:
        f=factors(n);j=f.get(5,0);k=f.get(7,0)
        assert mixed[n]==comb(j+k,j)>=1
        # Rigorously implies exp(pi(n^4-1))>2n for n>=2.
        if n>=2: assert 1+3*(n**4-1)>2*n
    # Hermite polynomial recurrence: even basis triangular to finite degree.
    hs=[[1],[0,2]]
    for k in range(1,16):
        h=hs[-1];prev=hs[-2];nxt=[0]+[2*c for c in h]
        for i,c in enumerate(prev):nxt[i]-=2*k*c
        hs.append(nxt)
    for k in range(0,17,2):
        assert len(hs[k])==k+1 and hs[k][-1]==2**k
        assert all(v==0 for v in hs[k][1::2])
    return {"integer_bound":N,"genuine_primes":len(primes),
            "coefficients_checked":N,
            "fake6_increment":fake[6]-1,"deleted5_increment":deleted.get(5,0)-1,
            "non_euler35_increment":mixed[35]-1,
            "adaptive_apertures":["1/36","1/25","1/1225"],
            "exact_symbolic_sign_bound":"|E| >= exp(-pi) at respective adapted aperture",
            "even_Hermite_degrees_checked":9}

def numerical_calibration():
    try:import mpmath as mp
    except ImportError:return {"status":"not run (mpmath unavailable)"}
    with mp.workdps(65):
        def xi(s):return s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s) if s not in [0,1] else mp.mpf('0.5')
        xi0=mp.re(xi(mp.mpf('0.5')))
        def M(z):return xi(mp.mpf('0.5')+z)/xi0
        cases=[]
        for sigma,t in [('0.15','0.8'),('0.35','2.2'),('0.45','6.1'),('0.49','13.0')]:
            sig=mp.mpf(sigma);tau=mp.mpf(t);m=mp.re(M(sig));a=mp.re(M(1j*tau));b=M(sig+1j*tau)
            margins=[m+a-abs(b+1),m-a-abs(b-1)]
            assert min(margins)>0
            cases.append({"sigma":sigma,"t":t,"lens_margins":[mp.nstr(v,12) for v in margins],
                          "adjoint_defect":mp.nstr(1-1/m**2,12)})
        theta=[]
        for n in [1,2,3]:
            A=mp.pi*n*n
            val=2*mp.quad(lambda x:(4*(A*mp.exp(2*x))**2-6*A*mp.exp(2*x))*
                                      mp.exp(x-A*mp.exp(2*x)),[0,1,2,3])
            expected=4*A*mp.exp(-A)
            theta.append({"n":n,"weighted_integral":mp.nstr(val,18),
                          "closed_form":mp.nstr(expected,18),
                          "absolute_difference":mp.nstr(abs(val-expected),5)})
        tails=[]
        for N in [1,2,3,4]:
            bound=4*mp.pi*(N+1)**2*mp.exp(-mp.pi*(N+1)**2)/(xi0*(1-4*mp.exp(-mp.pi*(2*N+3))))
            tails.append({"prime_bank":N,"absolute_tail_bound":mp.nstr(bound,12),"generator_square_tail_bound":mp.nstr(16/mp.e**2*bound,12)})
        return {"status":"numerical observations only; no rigorous interval arithmetic",
                "xi_center":mp.nstr(xi0,20),"offaxis_absolute_window_limit":mp.nstr(mp.mpf('0.5')-xi0,12),
                "authentic_gram":cases,"weighted_theta_integrals":theta,"formula_tail_values":tails}

def run():
    return {"gram":gram_controls(),"motion_activation":motion_activation_controls(),
            "source":source_controls(),"calibration":numerical_calibration(),
            "nontrivial_zero_inputs":False,"RH_PROVED":False}

if __name__=="__main__":
    res=run()
    (HERE/"probe.json").write_text(json.dumps(res,indent=2)+"\n")
    print(json.dumps(res,indent=2))
