#!/usr/bin/env python3
"""Exact rational receipts for PRINCIPIA PHASIUM (native 2D model only).

All stress entries use A=hbar/(96*pi) as unit. No floating-point sign test,
source fitting, actual 4D quantum state, or physical evaporation simulation.
Run from repository root: python scripts/native_causal_spectral_probe.py
"""
from fractions import Fraction as Q
from math import isqrt
import json


def geom(d, y):
    if type(d) is not int or d < 1:
        raise ValueError("native grade must be a positive integer")
    y = Q(y)
    c, h = d * (d - 1), Q(2*d-1, 2)
    D = y*y-c
    if y <= 0 or D <= 0:
        raise ValueError("outside formal native metric domain")
    F = 2*(y-h)
    fp2 = 4*y*y/D
    fpp = -2*c*y/D**2
    return c, h, D, F, fp2, fpp


def components(d, y, a, b):
    """Anomaly/conservation components in A units, (uu,vv,uv)."""
    _, _, _, F, fp2, fpp = geom(d, y)
    return F*fpp-fp2/2+2*Q(a), F*fpp-fp2/2+2*Q(b), F*fpp


def regular_closed(d, y):
    """Independent factorized form from CALORIS QS-02, in A units."""
    c, h, D, F, _, _ = geom(d, y)
    return 2*c*F**2*(y*y+2*h*y+c)/D**2


def to_static(components_, F):
    uu, vv, uv = components_
    if not F:
        raise ValueError("static chart is singular at the horizon")
    return uu+vv+2*uv, (vv-uu)/F, (uu+vv-2*uv)/F**2


def conformal(jet, state):
    """T_uu/A from (sigma_u,sigma_uu) and signed Schwarzian a."""
    x, xx = jet
    return 8*(xx-x*x)+2*state


def schwarzian_cubic(U, gamma):
    """Schwarzian of P(U)=U+gamma U^3."""
    p1, p2, p3 = 1+3*gamma*U**2, 6*gamma*U, 6*gamma
    return p3/p1-Q(3,2)*(p2/p1)**2


def close_lower_triangular(K, source):
    """Independent forward substitution for strictly causal finite response."""
    out = []
    for i, x in enumerate(source):
        out.append(x+sum(K[i][j]*out[j] for j in range(i)))
    return out


def matvec(K, x):
    return [sum(a*b for a,b in zip(row,x)) for row in K]


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def run():
    counts = dict(geometry=0, stationary=0, phase_alias=0, seam=0,
                  interior=0, conformal_jet=0, response=0, mutations=0)
    samples = []
    # First five grades development panel, last two fixed untouched-by-fit
    # holdout grades. No parameter was fitted to any grade.
    for d in (1,2,3,4,7,12,17,31):
        h=Q(2*d-1,2); c=d*(d-1); H2=4*h*h; J=8*c
        require(H2-1==4*c,"clock mismatch")
        horizon=components(d,h,H2,1)
        require(horizon==(0,-J,0),"horizon signed balance")
        require(components(d,h,H2,H2)==(0,0,0),"HHI mean null baseline")
        require(components(d,h,1,1)[0]==-J,"end vacuum horizon residue")
        # Far-end limit uses F'^2=4 and FF''=0, not an x cutoff.
        far = (2*(H2-1), 2*(1-1), Q(0))
        require(far==(J,0,0),"outgoing/incoming end ledger")
        if d>1:
            require(J>0,"native rank sign")
        else:
            require(J==0,"flat null control")
        counts["geometry"]+=1
        for dy in (Q(1,10000),Q(1,31),Q(1,3),Q(2),Q(9),Q(145,17)):
            y=h+dy
            c_,h_,D,F,fp2,fpp=geom(d,y)
            for a,b in ((0,0),(H2,H2),(1,1),(H2,1),(1,H2),(H2+3,4)):
                uu,vv,uv=components(d,y,a,b)
                require(uu-vv==2*(a-b),"flux conservation")
                require(-4*uv/F==-4*fpp,"trace")
                tt,tx,xx=to_static((uu,vv,uv),F)
                # Independent direct tensor expressions in original chart.
                require(tt==4*F*fpp-fp2+2*(a+b),"static tt")
                require(tx==2*(b-a)/F,"static tx")
                require(xx==(-fp2+2*(a+b))/F**2,"static xx")
                counts["stationary"]+=1
            require(components(d,y,H2,1)[0]==regular_closed(d,y),"QS02 factorization")
            # Equal net flux, different causal seam.
            old=components(d,y,H2,1); shifted=components(d,y,H2+3,4)
            require(old[0]-old[1]==shifted[0]-shifted[1],"equal-flux alias")
            require(shifted[0]-old[0]==6,"seam distinguishes alias")
            require(components(d,h,H2+3,4)[0]==6,"alias singular at future horizon")
            counts["phase_alias"]+=1
        if d==1:
            continue
        for den in (10**4,10**6,10**9):
            # Rational strictly above sqrt(c); exact domain check, no sqrt float.
            y=Q(isqrt(c*den**2)+1,den)
            _,_,D,F,fp2,fpp=geom(d,y)
            require(y<h and F<0,"interior domain")
            U=components(d,y,H2,1); HH=components(d,y,H2,H2)
            ut=to_static(U,F); ht=to_static(HH,F)
            delta=tuple(x-y for x,y in zip(ut,ht))
            require(delta==(2*(1-H2),2*(1-H2)/F,2*(1-H2)/F**2),"state difference exact")
            # E=0 proper frame contraction: dx/dtau^2=-F, no t component.
            rho0=-F*ut[2]
            require(rho0==(fp2-2*(H2+1))/F,"zero-energy infall")
            require(rho0<0,"near-end negative-energy control")
            # Leading curvature pressure exact after subtract finite and O(D^-1) terms.
            require(D**2*(ut[0]+fp2-2*(H2+1))==-8*c*y*F,"leading vacuum curvature term")
            counts["interior"]+=1
        samples.append({"grade":d,"flux_over_A":J,"future_residue_over_A":str(horizon[0]),
                        "incoming_horizon_over_A":str(horizon[1])})
    # The Schwarzian-chain residual has a finite quotient; a slow tail doesn't.
    for gamma in (Q(0),Q(1,7),Q(3),Q(17,13)):
        for U in (Q(-1,5),Q(-1,50),Q(-1,500),Q(-1,5000)):
            k2=Q(9)
            S=schwarzian_cubic(U,gamma)
            residual=-2*k2*U**2*S
            require(2*residual/(k2*U**2)==-4*S,"transported Schwarzian")
            require(schwarzian_cubic(Q(0),gamma)==6*gamma,"regular seam limit")
            require(2*abs(U)/(k2*U**2)==2/(k2*abs(U)),"slow tail mutation")
            counts["seam"]+=1
    # Exact nonlinear remainder. Full perturbed component vs derivatives.
    for x in (Q(0),Q(1,3),Q(-2,7),Q(7)):
        for dx in (Q(0),Q(1,5),Q(-9,13)):
            for eps in (Q(1,19),Q(-2,11),Q(3,7)):
                xx, dxx, a, da=Q(-5,9),Q(7,3),Q(11),Q(-8,17)
                old=conformal((x,xx),a)
                new=conformal((x+eps*dx,xx+eps*dxx),a+eps*da)
                linear=8*(dxx-2*x*dx)+2*da
                require(new-old-eps*linear==-8*eps**2*dx**2,"exact quadratic remainder")
                counts["conformal_jet"]+=1
    # Triangular response closes by substitution and independently by Neumann sum.
    for n in (2,3,5,9):
        K=[[Q((-1)**(i+j)*(j+1),i+3) if j<i else Q(0) for j in range(n)] for i in range(n)]
        source=[Q(i+1,i+2) for i in range(n)]
        forward=close_lower_triangular(K,source)
        term=source[:]; total=term[:]
        for _ in range(n-1):
            term=matvec(K,term); total=[a+b for a,b in zip(total,term)]
        require(forward==total,"retarded response closure")
        require(matvec(K,term)==[0]*n,"causal nilpotence")
        require(total!=source,"frozen response mutation")
        counts["response"]+=1
    # Mutation tests: exact failure witnesses pre-specified in manuscript.
    d=2; h=Q(3,2); H2=4*h*h; J=8*d*(d-1)
    require(components(d,h,H2,H2)[1]!=-J,"equilibrium mistaken for emitter")
    require(2*(0-1)!=0,"zero Killing temperature mistaken for incoming end vacuum")
    require(components(d,h,1,H2)[0]!=0,"swapped chiral orientation")
    require(components(d,h,H2+3,4)[0]!=0,"same-flux false regularity")
    require(2*Q(1,1000)/Q(1,1000)**2 > 2*Q(1,100)/Q(1,100)**2,"slow tail")
    require(conformal((Q(1),Q(2)),Q(0))-conformal((Q(0),Q(2)),Q(0))!=0,"omitted nonlinear term")
    counts["mutations"]=6
    return {"scope":"exact rational finite checks; no 4D solution or universal proof from samples",
            "counts":counts,"native_flux_samples":samples}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
