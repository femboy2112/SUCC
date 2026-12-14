"""Independent exact finite laws; high-precision quadrature is smoke only."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib
import json
import mpmath as mp


def min_tail(rho, L, T):
    m,u=divmod(T,L); t=rho**L
    return t**(2*m)*((1+t)*rho**u-t)


def raw_defect(rho,L,T):
    t=rho**L
    return 2*t/(1+t)*(1-min_tail(rho,L,T))


def polynomial(rho,L,T):
    m,u=divmod(T,L)
    return 2*(sum((rho**((2*i+1)*L)-rho**((2*i+2)*L) for i in range(m)), F(0))
              +rho**((2*m+1)*L)-rho**((2*m+1)*L+u))


def complex_add(z,w): return z[0]+w[0],z[1]+w[1]
def complex_mul(z,w): return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def adj(z): return z[0],-z[1]


def run():
    # General resolved-cycle action: polynomial coefficients independent of return formula.
    polys=0; shells=0
    for L in range(1,14):
        for T in range(0,36):
            for rho in (F(1,4),F(1,2),F(4,5),F(19,20)):
                assert polynomial(rho,L,T)==raw_defect(rho,L,T)
                polys+=1
            m,u=divmod(T,L)
            product=F(1)
            for i in range(m): product*=F(2*i+2,2*i+1)
            product*=F((2*m+1)*L+u,(2*m+1)*L)
            assert product==F(4**m,comb(2*m,m))*F((2*m+1)*L+u,(2*m+1)*L)
    for b in range(2,65):
        for a in range(1,b):
            t=F(a,b); shell=2*t/(1+t)-2*t*t/(1+t*t)
            assert shell==2*t*(1-t)/((1+t)*(1+t*t))>0
            if F(1,4)<=t<=F(1,2): assert shell>=F(1,5)
            shells+=1
    assert 2*F(1,3)/(1+F(1,3))-2*F(1,9)/(1+F(1,9))==F(3,10)
    # Exact complex-integer current identities (hbar=1). Norms need not be 1:
    # dividing by a fixed total norm produces normalized states.
    currents=0; partitions=0; phase_controls=0
    for d in range(2,9):
        for seed in range(1,25):
            psi=[((i+1)*seed%13-6,(i+3)*(seed+2)%11-5) for i in range(d)]
            H=[[(0,0) for _ in range(d)] for _ in range(d)]
            for i in range(d):
                H[i][i]=((i+seed)%7-3,0)
                for j in range(i+1,d):
                    H[i][j]=((i*j+seed+2)%9-4,(i+2*j+seed)%7-3)
                    H[j][i]=adj(H[i][j])
            J=[[2*complex_mul(complex_mul(adj(psi[i]),H[i][j]),psi[j])[1] for j in range(d)] for i in range(d)]
            for i in range(d):
                hz=(0,0)
                for j in range(d): hz=complex_add(hz,complex_mul(H[i][j],psi[j]))
                dot=(hz[1],-hz[0])
                assert 2*complex_mul(adj(psi[i]),dot)[0]==sum(J[i])
                assert J[i][i]==0
                for j in range(d): assert J[i][j]==-J[j][i]; currents+=1
            assert sum(map(sum,J))==0
            for split in range(1,d):
                assert sum(sum(row) for row in J[:split])==sum(J[i][j] for i in range(split) for j in range(split,d)); partitions+=1
            # Common diagonal phase-frame change preserves every current.
            phases=[(1,0),(0,1),(-1,0),(0,-1)]
            v=[phases[(i+seed)%4] for i in range(d)]
            pp=[complex_mul(v[i],psi[i]) for i in range(d)]
            for i in range(d):
                for j in range(d):
                    hh=complex_mul(complex_mul(v[i],H[i][j]),adj(v[j]))
                    assert J[i][j]==2*complex_mul(complex_mul(adj(pp[i]),hh),pp[j])[1]
                    phase_controls+=1
    # Numerical diagnostics, NOT interval certificates.
    mp.mp.dps=50
    density=lambda c: 2*mp.exp(-c)/(1+mp.exp(-c))**2
    eta=lambda z: mp.altzeta(z)
    errs=[]
    for z in [mp.mpf('-0.5'),mp.mpf('0'),mp.mpf('0.5'),mp.mpf(1),mp.mpf(2),mp.mpc(0,1),mp.mpc('0.5','2')]:
        observed=mp.quad(lambda c:c**z*density(c),[0,1,mp.inf])
        expected=2*mp.gamma(1+z)*eta(z)
        errs.append(abs(observed-expected))
    logmean=mp.quad(lambda c:mp.log(c)*density(c),[0,1,mp.inf])
    assert abs(logmean-(mp.log(mp.pi/2)-mp.euler))<mp.mpf('1e-40')
    area_errors=[]; centroid_errors=[]
    for L,T in [(1,1),(1,2),(1,17),(1,256),(2,1),(3,8),(5,17),(24,97),(24,0)]:
        m,u=divmod(T,L)
        A=lambda a:2/(1+mp.exp(L*a)) if L*a<1000 else mp.mpf(0)
        B=lambda a:mp.exp(-2*m*L*a)*((1+mp.exp(-L*a))*mp.exp(-u*a)-mp.exp(-L*a))
        area=mp.quad(lambda a:A(a)*(1-B(a))/a,[0,mp.mpf(1)/max(1,T,L),1,mp.inf])
        expect=2*mp.log(mp.mpf(4)**m/comb(2*m,m)*(1+mp.mpf(u)/((2*m+1)*L)))
        area_errors.append(abs(area-expect))
        if L==1 and T>0:
            cool=mp.quad(lambda a:-mp.log(a)*2*T*mp.exp(-2*T*a),[0,mp.mpf(1)/(2*T),1,mp.inf])
            centroid_errors.append(abs(cool-(mp.log(2*T)+mp.euler)))
            assert mp.log(mp.pi*T)<=area<=mp.log(mp.pi*T)+mp.mpf(1)/(4*T)
    assert max(errs)<mp.mpf('1e-23') and max(area_errors)<mp.mpf('1e-38') and max(centroid_errors)<mp.mpf('1e-38')
    out=dict(exact_resolved_polynomial_checks=polys,exact_shell_checks=shells,
             exact_current_antisymmetry_checks=currents,exact_cut_flux_checks=partitions,
             exact_phase_frame_checks=phase_controls,mellin_quadrature_smoke_cases=len(errs),
             mellin_max_smoke_error=mp.nstr(max(errs),8),log_scale_mean=mp.nstr(logmean,24),
             wallis_area_smoke_cases=len(area_errors),wallis_area_max_smoke_error=mp.nstr(max(area_errors),8),
             cooling_centroid_smoke_cases=len(centroid_errors),cooling_centroid_max_smoke_error=mp.nstr(max(centroid_errors),8),
             sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(out,indent=2))

if __name__=='__main__': run()
