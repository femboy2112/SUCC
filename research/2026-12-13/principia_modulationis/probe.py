"""MODULATIONIS: exact gates, finite inverse bank, numerical phase smoke only."""
import cmath
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path


def odd(x, a=3):
    z=a*x+1
    k=(abs(z)&-abs(z)).bit_length()-1
    return z//(1<<k), k


def phase(x,h=1):
    a=abs(x); q=a.bit_length()-1
    return cmath.exp(2j*math.pi*h*math.log2(float(Fraction(a,1<<q))))


def bank(H,J):
    # No selected trajectory computation in the compiler.
    out={}; words=[(1,0,0)]; examined=0
    for m in range(H.bit_length()-1+2*J+1):
        A=1<<m; L=2*A
        for B,C,j in words:
            examined+=1
            if j>J: continue
            r=((A-C)*pow(B,-1,L))%L or L
            for n in range(r,H+1,L):
                y=(B*n+C)//A
                assert y>0 and y%2 and (B*n+C)==A*y
                assert (n,j) not in out
                out[n,j]=y,m
        words=[v for B,C,j in words for v in ((B,C,j),(3*B,3*C+A,j+1)) if v[2]<=J]
    return out,examined


def ln_bounds(t):
    assert 0<t<=Fraction(1,3)
    u=sum(((-1)**(k+1))*t**k/k for k in range(1,12))
    return u-t**12/12,u


def current_interval(data,H,J,rho):
    Z=sum(Fraction(1,(2*n-1)**2) for n in range(1,H+1))
    Ztail=Fraction(1,2*(2*H-1))
    l1,u1=ln_bounds(Fraction(1,3)); lo=hi=Fraction(0)
    for (n,j),(y,m) in data.items():
        l,u=ln_bounds(Fraction(1,3*y))
        w=(1-rho)*rho**j/Fraction((2*n-1)**2)
        lo+=w*l; hi+=w*u
    return lo/((Z+Ztail)*u1),min(Fraction(1),hi/(Z*l1)+Ztail/Z+rho**(J+1))


def run():
    # Exact elementary constants used in proof: alpha in (3/2,7/4).
    assert 3**2>2**3 and 3**4<2**7
    assert Fraction(2,3)<Fraction(2,3)+Fraction(2,81) # ln2 atanh lower bound
    # Exact baseline: all odd positive x < M terminate, or fail closed.
    M=1025; checked=steps=max_steps=0
    for n in range(1,M,2):
        x=n; seen=set(); t=0
        while x!=1:
            assert x not in seen and t<10000
            seen.add(x); x,_=odd(x); t+=1
        checked+=1; steps+=t; max_steps=max(max_steps,t)
    # Independent direct oracle against affine word enumeration.
    H,J=63,5; decoded,words=bank(H,J); oracle={}
    for n in range(1,H+1):
        k=(n&-n).bit_length()-1; x=n>>k
        for j in range(J+1):
            oracle[n,j]=x,k
            assert k<=n.bit_length()-1+2*j
            x,d=odd(x); k+=d
    assert decoded==oracle
    # Exact current-winding receipts: rational products for signed/mutant cycles.
    cycles=[(3,[1]),(3,[-1]),(3,[-5,-7]),(5,[1,3]),(5,[13,33,83])]
    # -5 -> -7 -> -5 in accelerated odd clock; shortened period 3.
    cycle_checks=[]
    for a,xs in cycles:
        prod=Fraction(1); K=0
        for x,y in zip(xs,xs[1:]+xs[:1]):
            z,k=odd(x,a); assert z==y
            prod*=Fraction(a*x+1,x); K+=k
        assert prod==2**K
        assert (2**K>a**len(xs))==(xs[0]>0)
        cycle_checks.append({'a':a,'states':xs,'winding':K})
    # High finite all-odd-gap-1 control: not classified as an escape.
    # 2^L-1 realizes L-1 odd accelerated transitions with k=1.
    L=257; n=(1<<L)-1; x=n
    for j in range(L-1):
        assert x==3**j*2**(L-j)-1
        x,k=odd(x); assert k==1
    # Phase and oriented arc flux identities, numerical smoke only.
    max_local=max_flux=max_abel=0.; smoke=0
    for a in (3,5):
        for n in (1,3,13,27,63,255,511,1023,4095):
            xs=[n]; ks=[]
            for _ in range(32):
                y,k=odd(xs[-1],a); xs.append(y); ks.append(k)
            N=len(ks)
            for h in (1,2,4,8):
                us=[phase(x,h) for x in xs]
                lam=cmath.exp(2j*math.pi*h*math.log2(a))
                eps=[math.log1p(1/(a*x))/math.log(2) for x in xs[:-1]]
                du=[u1-lam*u for u,u1 in zip(us,us[1:])]
                max_local=max(max_local,max(abs(v-lam*u*(cmath.exp(2j*math.pi*h*e)-1)) for v,u,e in zip(du,us,eps)))
                mu=sum(us[:-1])/N
                flux=sum(du)/(2j*math.pi*h*N)
                max_flux=max(max_flux,abs((1-lam)*mu+(us[-1]-us[0])/N-2j*math.pi*h*flux))
                for rho in (.5,.8,.95):
                    mm=(1-rho)*sum(rho**j*u for j,u in enumerate(us[:-1]))
                    E=(1-rho)*sum(rho**j*d for j,d in enumerate(du))
                    max_abel=max(max_abel,abs((1-rho*lam)*mm-(1-rho)*(us[0]-rho**N*us[-1])-rho*E))
                smoke+=1
    assert max(max_local,max_flux,max_abel)<1e-10
    # finite source-weighted arithmetic readout; normalized half-cell prior
    # truncated tail bound from integral. Floating evaluations only smoke.
    rho=.5
    def mixture(data):
        return sum(8/(math.pi**2*(2*n-1)**2)*(1-rho)*sum(rho**j*phase(data[n,j][0]) for j in range(J+1)) for n in range(1,H+1))
    v=mixture(decoded); v2=mixture(oracle); assert abs(v-v2)<1e-14
    tail=4/(math.pi**2*(2*H-1))+rho**(J+1)
    gl,gu=current_interval(decoded,H,J,Fraction(1,2))
    assert (gl,gu)==current_interval(oracle,H,J,Fraction(1,2))
    assert 0<=gl<=gu<=1
    bad_hi=min(Fraction(1),(1-gl)/(1-Fraction(4,3*M)))
    scale=10**12
    out_lo=lambda z: (z*scale).__floor__()
    out_hi=lambda z: (z*scale).__ceil__()
    print(json.dumps({'cutoff':M,'exact_terminating_odd_seeds':checked,'exact_odd_steps':steps,'max_odd_steps':max_steps,'inverse_bank_words':words,'inverse_bank_labels':len(decoded),'cycle_checks':cycle_checks,'high_prefix_steps':L-1,'phase_smoke_cases':smoke,'max_local_error':max_local,'max_flux_error':max_flux,'max_abel_error':max_abel,'source_smoke_real':v.real,'source_smoke_imag':v.imag,'source_truncation_tail_bound':tail,'current_enclosure_scaled_1e12':[out_lo(gl),out_hi(gu)],'exception_mass_upper_scaled_1e12':out_hi(bad_hi),'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2))

if __name__=='__main__':run()
