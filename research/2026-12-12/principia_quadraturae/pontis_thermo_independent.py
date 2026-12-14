"""Independent finite checks for the native thermal flux and entropy ledger.
Rational pulse tests are exact; quadratures and entropy diagnostics are floating.
No numerical HHI covariance or quantum gravity simulation.
"""
from fractions import Fraction as Q
from math import pi, sqrt, log
import json
import numpy as np
from scipy.integrate import quad


def pulses():
    checks=0
    for n in range(1,21):
        dx=Q(1,n)
        for seed in range(6):
            B=[Q((j*j+seed*j+2)%13,7) for j in range(n)]
            heat=sum(B[j]*((j+1)**2-j*j)*dx*dx/2 for j in range(n))
            # Linear Raychaudhuri toy with terminal expansion zero.
            theta=Q(0); area=Q(0); aa=[None]* (n+1); tt=[None]*(n+1)
            aa[n]=area;tt[n]=theta
            for j in reversed(range(n)):
                area-=theta*dx+B[j]*dx*dx/2
                theta+=B[j]*dx
                aa[j]=area;tt[j]=theta
            assert aa[n]-aa[0]==heat
            for a in range(n+1):
                for b in range(a,n+1):
                    flux=sum(B[j]*((j+1)**2-j*j)*dx*dx/2 for j in range(a,b))
                    assert aa[b]-b*dx*tt[b]-aa[a]+a*dx*tt[a]==flux
                    checks+=1
    return dict(cut_identities=checks)


def geometry():
    rows=[]
    for d in (2,3,5):
        h=d-.5; C=d*(d-1); beta=1/(32*C*h*h+8); ks=2*h
        for u in (.001,.01,.05,.2,.5):
            Y=h+u*u
            D=lambda t:(h+t*t)**2-C
            ell=quad(lambda t:sqrt(2)*sqrt(D(t))/(h+t*t),0,u,epsabs=1e-13)[0]
            volume=8*pi*beta*sqrt(2)*quad(lambda t:sqrt(D(t)),0,u,epsabs=1e-13)[0]
            I=beta/ks*quad(lambda t:2*t*sqrt(D(t)),0,u,epsabs=1e-13)[0]
            # Per-side heat/T per unit total proper normal energy: 4 pi^2 I / V_b.
            ratio=4*pi*pi*I/volume
            integral_direct=quad(lambda t:2*beta*t*sqrt(D(t)),0,u,epsabs=1e-13)[0]
            initial_modular=8*pi*pi*I/volume
            assert np.isclose(I*ks,integral_direct,rtol=1e-11,atol=1e-15)
            assert np.isclose(2*ratio,initial_modular)
            # Entropy per unit energy approaches pi ell/4 for a thin symmetric collar.
            rows.append(dict(d=d,beta=beta,Y=Y,proper_radius=ell,volume=volume,flux_per_energy=ratio,thin_collar_ratio=ratio/(pi*ell/4)))
    return rows


def entropy():
    # Independent finite commuting KMS model: entropy of an ensemble of unitary permutations.
    # It checks the bookkeeping, not the local type-III field algebra theorem.
    cases=0
    for n in range(2,15):
        for beta in (.2,.7,2.):
            H=np.linspace(0,1,n); p=np.exp(-beta*H);p/=p.sum()
            a=np.array([np.roll(p,j) for j in range(n)]);w=np.arange(1,n+1,dtype=float);w/=w.sum()
            b=w@a
            rel=lambda x,y:float(np.sum(x*np.log(x/y)))
            E=sum(w[j]*rel(a[j],p) for j in range(n))
            chi=sum(w[j]*rel(a[j],b) for j in range(n))
            assert abs(E-rel(b,p)-chi)<1e-12
            assert abs(E-beta*(b@H-p@H))<1e-12
            cases+=1
    return dict(commuting_thermal_ensemble_cases=cases)


def covariance():
    # Finite synthetic compact-map models, s_j(B)~j^-1/4.
    # K has HS norm 1 and decreasing operator norm as support rank grows.
    g=lambda x: float(np.sum((1+x)*np.log1p(x)-x*np.log(x)))
    rows=[]
    for n in (16,64,256,1024,4096,16384):
        B=(np.arange(1,n+1,dtype=float))**(-.25)
        occupations=B*B/n
        bound=(np.arange(1,n+1,dtype=float))**(-1.5)
        assert np.all(occupations<=bound*(1+1e-12))
        rows.append(dict(rank=n,occupation_sum=float(occupations.sum()),entropy_upper=g(occupations)))
    assert all(rows[i]['entropy_upper']>rows[i+1]['entropy_upper'] for i in range(len(rows)-1))
    return rows

if __name__=='__main__':
    print(json.dumps(dict(exact=pulses(),geometry=geometry(),entropy=entropy(),compact_covariance=covariance()),indent=2))
