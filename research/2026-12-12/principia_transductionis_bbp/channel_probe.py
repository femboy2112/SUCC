"""Source-authenticated BBP cells and numerical channel smoke tests.

Exact digit enclosures use the literal positive rewriting of the four poles.
Floating-point character values and eigensolves are not interval certificates.
"""
import json
import math
from fractions import Fraction as F
import numpy as np


def phase_cells(B, digits=10):
    P = 2*B+digits+12
    L = 0
    raw = []
    mask = 16**digits-1
    for n in range(1, P+1):
        a = 8*n-7
        r = F(6,a*(a+3))+F(4,a*(a+4))+F(5,a*(a+5))
        assert r == F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
        assert 0 < r < 4
        L += (r.numerator << (4*(P-n)))//r.denominator
        if B <= n < 2*B:
            shift=4*(P-n-digits)
            low,high=L>>shift,(L+n)>>shift
            assert low==high, ('raw cell', B,n)
            raw.append(low&mask)
    complete=[]
    for n in range(B,2*B):
        shift=4*(P-n-digits)
        low,high=L>>shift,(L+P+1)>>shift
        assert low==high, ('completed cell',B,n)
        complete.append(low&mask)
    assert len(raw)==len(complete)==B
    return np.asarray(raw,dtype=np.int64),np.asarray(complete,dtype=np.int64)


def moments(cells, digits, max_h):
    return np.array([np.mean(np.exp(2j*np.pi*h*cells.astype(float)/16**digits))
                     for h in range(max_h+1)])


def matrix(w, modes):
    diff=modes[:,None]-modes[None,:]
    A=w[abs(diff)].copy()
    A[diff<0]=np.conj(A[diff<0])
    A-=np.eye(len(modes))
    return (A+A.conj().T)/2


def distance(A, p):
    a=np.sqrt(p)
    return float(np.abs(np.linalg.eigvalsh(a[:,None]*A*a[None,:])).sum()/2)


def rank_controls():
    cases=0
    for B in (1,2,3,5,8,13):
        for d in range(1,37):
            # Uniform grid: the Choi witness attains the exact rank bound.
            modes=np.arange(d)-d//2
            diff=modes[:,None]-modes[None,:]
            A=(diff%B==0).astype(float)-np.eye(d)
            target=max(0,1-B/d)
            assert abs(distance(A,np.ones(d)/d)-target)<2e-12
            energy=np.mean(modes.astype(float)**2)
            assert abs(energy-(d*d-1+3*(d%2==0))/12)<1e-12
            cases+=1
    rng=np.random.default_rng(216)
    matrix_cases=0
    for B in (3,7,11,19):
        for d in (2,5,10,21,37):
            pts=rng.random(B)
            modes=np.arange(d)-d//2
            # Direct Gram matrix vs weighted Schur matrix.
            V=np.exp(2j*np.pi*modes[:,None]*pts[None,:])
            G=V@V.conj().T/B
            W=np.array([np.mean(np.exp(2j*np.pi*h*pts)) for h in range(d)])
            A=matrix(W,modes)
            assert np.max(np.abs(G-np.eye(d)-A))<1e-12
            p=rng.dirichlet(np.ones(d))
            # Independent direct input with a nontrivial reference; embed into
            # orthogonal |j>|a_j> using normalized, nonorthogonal reference kets.
            ref=rng.normal(size=(d,3))+1j*rng.normal(size=(d,3))
            ref/=np.linalg.norm(ref,axis=1)[:,None]
            psi=(np.sqrt(p)[:,None]*ref).reshape(-1)
            rho=np.outer(psi,psi.conj())
            D=np.repeat(np.repeat(A,3,axis=0),3,axis=1)*rho
            direct=np.abs(np.linalg.eigvalsh((D+D.conj().T)/2)).sum()/2
            assert abs(direct-distance(A,p))<2e-12
            assert distance(A,np.ones(d)/d)+1e-12>=max(0,1-B/d)
            matrix_cases+=1
    return {'grid_cases':cases,'independent_matrix_cases':matrix_cases}


def exact_green(cells, digits):
    # Bernoulli B2 kernel, summing all pairs without a quadratic loop.
    a=sorted(map(int,cells)); B=len(a); L=16**digits
    linear=sum((2*j-B+1)*x for j,x in enumerate(a))
    squares=B*sum(x*x for x in a)-sum(a)**2
    G=F(1,6)+F(2*(squares-L*linear),B*B*L*L)
    assert 0<=G<=F(1,6)
    return G


def sqrt_upper(x, scale=10**12):
    # A rational upper bound, computed without a floating square root.
    a=(x.numerator*scale*scale+x.denominator-1)//x.denominator
    k=math.isqrt(a)
    if k*k<a:
        k+=1
    y=F(k,scale)
    assert y*y>=x
    return y


def green_controls():
    cases=0
    rng=np.random.default_rng(2718)
    for L in (3,7,16,64,256):
        for B in (1,2,5,13,31):
            for _ in range(3):
                a=sorted(map(int,rng.integers(L,size=B)))
                linear=sum((2*j-B+1)*x for j,x in enumerate(a))
                sq=B*sum(x*x for x in a)-sum(a)**2
                fast=F(1,6)+F(2*(sq-L*linear),B*B*L*L)
                slow=sum((F((x-y)%L,L)**2-F((x-y)%L,L)+F(1,6)
                          for x in a for y in a),F(0))/B**2
                assert fast==slow and fast>=0
                cases+=1
    return cases


def bbp_controls():
    out=[]
    digits=10; Hmax=64
    for B in (512,2048,8192,16384):
        raw,complete=phase_cells(B,digits)
        wr=moments(raw,digits,Hmax); wz=moments(complete,digits,Hmax)
        # Includes the deterministic source tail plus two cell errors.
        for h in range(1,Hmax+1):
            assert abs(wr[h]-wz[h]) <= 2*math.pi*h*((8*B+1)**-2+2*16.**-digits)+1e-12
        # Truncated positive Green sum; analytic missing-tail <= 1/(pi² Hmax).
        G=sum(abs(wz[h])**2/(math.pi**2*h*h) for h in range(1,Hmax+1))
        # Exact phase-cell error transported in Green square-root norm:
        # per mode <=2*pi*h*16^-digits, summed over the Hmax terms.
        Gupper=(math.sqrt(G)+2*math.sqrt(Hmax)*16.**-digits)**2+1/(math.pi**2*Hmax)
        Jcell=exact_green(complete,digits)
        Jraw=exact_green(raw,digits)
        assert float(Jcell)+1e-12>=G
        info=[]
        for E in (1.,4.,16.):
            # These are witnesses and analytic-envelope evaluations, not
            # optimized numerical estimates of the true infinite norm.
            lower=0.
            for h in range(1,Hmax+1):
                p=min(.5,E/h**2)
                lower=max(lower,math.sqrt(p*(1-p))*max(0.,abs(wz[h])-2*math.pi*h*16.**-digits))
            # Actual certified upper bound, using exact Jcell, pi<22/7,
            # rational square-root rounding, and phase-cell coupling error.
            upper_q=min(F(1),F(22,7)*(sqrt_upper(2*F(E)*Jcell)+2*sqrt_upper(F(E))/16**digits))
            upper=float(upper_q)
            assert lower<=upper+1e-12
            finite=[]
            for H in (1,2,4,8,16,32):
                modes=np.arange(-H,H+1); p=np.ones(len(modes))/len(modes)
                if np.dot(p,modes*modes)<=E:
                    v=distance(matrix(wz,modes),p)
                    assert v<=upper+1e-10
                    finite.append({'H':H,'uniform_probe_distance':v})
            info.append({'E':E,'two_mode_lower':lower,'certified_channel_upper':str(upper_q),'channel_upper_decimal':upper,'uniform_probe_witnesses':finite})
        out.append({'B':B,'raw_cells':len(raw),'completed_cells':len(complete),'digits':digits,
                    'abs_W1':float(abs(wz[1])),'green_partial':float(G),'truncation_upper_smoke':Gupper,
                    'exact_cell_green':str(Jcell),'exact_raw_cell_green':str(Jraw),'cell_green_decimal':float(Jcell),'budgets':info})
    return out


if __name__=='__main__':
    print(json.dumps({'scope':'Exact source cells, floating channel smoke checks; no interval eigensolves.',
                      **rank_controls(),'exact_green_controls':green_controls(),'bbp':bbp_controls()},indent=2))
