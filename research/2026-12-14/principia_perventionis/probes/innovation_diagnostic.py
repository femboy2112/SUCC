#!/usr/bin/env python3
"""Certified gains from distance intervals, numerical coefficient/Gram diagnostic."""
from decimal import Decimal as D
from pathlib import Path
import json, math, sys
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.integrate import quad
from scipy.special import polygamma, digamma
from certified_distances import gram, target, S, CS, dot_int, ceildiv, fstr
from circle_bank import mobius

def run(N=200):
    rows=json.loads(Path(__file__).with_name("certified_distances.json").read_text())["distances"][:N]
    prev_lo=prev_hi=D(1); gains=[]
    for row in rows:
        n=row["N"];lo=D(row["d_squared_lower"]);hi=D(row["d_squared_upper"])
        gains.append(dict(n=n,mu=mobius(n),lower=str(prev_lo-hi),upper=str(prev_hi-lo)))
        prev_lo,prev_hi=lo,hi
    G=np.zeros((N,N)); b=np.zeros(N)
    for n in range(1,N+1):
        b[n-1]=sum(target(n))/(2*S)
        for m in range(1,n+1):
            G[m-1,n-1]=G[n-1,m-1]=sum(gram(m,n))/(2*S)
    L=cholesky(G,lower=True);z=solve_triangular(L,b,lower=True)
    c=solve_triangular(L.T,z,lower=False)
    mu=np.array([mobius(n) for n in range(1,N+1)])
    # Certify coefficient error by exact interval residual and the proved coercivity.
    cc=[int(round(float(v)*CS)) for v in c]
    def certify_coefficients(indices,vec):
        raw=[int(round(float(v)*CS)) for v in vec]
        rmax=0
        for j in indices:
            a,h=zip(*(gram(j+1,k+1) for k in indices))
            lo,hi=dot_int(raw,a,h)
            b0,b1=target(j+1)
            rmax=max(rmax,abs(b0*CS-hi),abs(b1*CS-lo))
        # norm(r)<=ceil(sqrt(dim))*max|r|. lambda_min principal submatrix
        # bounded by the full N-dimensional coercivity.
        dimroot=math.isqrt(len(indices)-1)+1
        err_ticks=ceildiv(rmax*dimroot*16*N*N*(N+1)**2,S)
        return raw,err_ticks
    raw,err=certify_coefficients(list(range(N)),c)
    certified_signs=sum(int(a*int(m)<0 and abs(a)>err) for a,m in zip(raw,mu) if m)
    sqfree_indices=np.flatnonzero(mu).tolist()
    gs=G[np.ix_(sqfree_indices,sqfree_indices)]
    bs=b[sqfree_indices]
    cs=np.linalg.solve(gs,bs)
    sf_raw,sf_err=certify_coefficients(sqfree_indices,cs)
    # Exact rational trial distance and residual correction for restricted span.
    sf_q_lo=sf_q_hi=S*CS*CS
    sf_rmax=0
    for i,j in enumerate(sqfree_indices):
        a,h=zip(*(gram(j+1,k+1) for k in sqfree_indices))
        gl,gh=dot_int(sf_raw,a,h)
        bl,bh=target(j+1)
        rl,rh=bl*CS-gh,bh*CS-gl
        sf_rmax=max(sf_rmax,abs(rl),abs(rh))
        xl,xh=dot_int([sf_raw[i]],[bl*CS+rl],[bh*CS+rh])
        sf_q_lo-=xh;sf_q_hi-=xl
    sf_repair=len(sqfree_indices)*sf_rmax**2*16*N*N*(N+1)**2
    sf_den=S*CS*CS
    sf_out=10**17
    sf_low=(sf_q_lo*S-sf_repair)*sf_out//(sf_den*S)
    sf_high=ceildiv(sf_q_hi*sf_out,sf_den)
    assert sf_low>0 and sf_high-sf_low<=10000
    model=-mu*(1-np.log(np.arange(1,N+1))/math.log(N))
    coef=[dict(n=n,mu=int(mu[n-1]),candidate_integer=raw[n-1],c_chi=float(c[n-1]),c_minus_chi=float(-c[n-1]),mobius_taper_chi=float(model[n-1])) for n in range(1,N+1)]
    for n,g in enumerate(gains):
        assert abs(float((D(g["lower"])+D(g["upper"]))/2)-z[n]**2)<1e-12
    # independent quadrature of pair-period formula; no digamma expression in integrand
    checks=[]
    for m,n in [(1,1),(1,2),(2,3),(4,6),(7,11),(13,17),(17,17)]:
        if max(m,n)>N:continue
        P=math.lcm(m,n);h=P//m;k=P//n
        breaks=sorted(set([i/h for i in range(h+1)]+[j/k for j in range(k+1)]))
        q=sum(quad(lambda u:(h*u%1)*(k*u%1)*polygamma(1,u)/P,a,b,epsabs=1e-12)[0] for a,b in zip(breaks,breaks[1:]))
        qerr=abs(q-G[m-1,n-1]);assert qerr<1e-11
        checks.append(dict(m=m,n=n,quadrature=q,gram=G[m-1,n-1],absolute_difference=qerr))
    # Classical Vasyunin cotangent formula, alternate evaluation of digamma Gram.
    cot_max=0.0; cot_checks=0
    def V(h,k):
        return sum(((k*i)%h)/h/math.tan(math.pi*i/h) for i in range(1,h))
    gamma=-digamma(1)
    for m in range(1,min(N,25)+1):
        for n in range(1,min(N,25)+1):
            P=math.lcm(m,n);h=P//m;k=P//n
            v=((h+k)*(math.log(2*math.pi)-gamma)/2+(k-h)*math.log(h/k)/2-math.pi*(V(h,k)+V(k,h))/2)/P
            cot_max=max(cot_max,abs(v-G[m-1,n-1]));cot_checks+=1
    assert cot_max<1e-12
    gain_stats={}
    for key,select in [("squarefree",mu!=0),("squareful",mu==0)]:
        vals=[float(D(g["lower"])) for i,g in enumerate(gains) if select[i]]
        gain_stats[key]=dict(count=len(vals),certified_positive=sum(v>0 for v in vals),sum_lower=sum(vals),median_lower=float(np.median(vals)),max_lower=max(vals))
    return dict(status="certified gain intervals and floating coefficient diagnostic",N=N,
                convention="c_chi fits +indicator, c_minus_chi fits -indicator; latter compares with +mu taper",
                candidate_residual_max=float(np.max(np.abs(b-G@c))),
                coefficient_error_bound=fstr(err,CS),certified_squarefree_sign_matches=certified_signs,
                squarefree_only_squared_distance_lower=fstr(sf_low,sf_out),squarefree_only_squared_distance_upper=fstr(sf_high,sf_out),
                coefficient_correlation=float(np.corrcoef(c,model)[0,1]),
                coefficient_rmse=float(np.sqrt(np.mean((c-model)**2))),
                squareful_max_absolute_coefficient=float(max(abs(c[mu==0]))),
                squarefree_sign_matches=int(np.sum((np.sign(c)==-np.sign(mu))&(mu!=0))),
                gains=gains,gain_stats=gain_stats,coefficients=coef,quadrature_controls=checks,cotangent_controls=cot_checks,cotangent_max_abs_error=cot_max)
if __name__=="__main__":print(json.dumps(run(int(sys.argv[1]) if len(sys.argv)>1 else 200),indent=2))
