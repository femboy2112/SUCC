#!/usr/bin/env python3
"""Numerical cross-check (not certified) of PHAS-09 characteristic equations.
Uses existing CALORIS V(Phi) by inversion of its native x(y), no fitted lapse.
Regular characteristic traces are declared model data; no global evaporation.
"""
import json
import math
import numpy as np
from scipy.optimize import brentq


def solve(d, n, incoming):
    c, h = d*(d-1), d-0.5
    k=2*h; a=k*k; G=.25; B=1/(12*math.pi); gamma=G*B
    q=math.sqrt(c)
    def primitive(y):
        s=math.sqrt(max(0.,y*y-c))
        return s-q*math.atan(s/q)
    base=primitive(h)
    L=base/2  # safe distance from the singular endpoint for chosen small rectangle
    step=L/n
    def rhs(Y):
        sigma,psi=Y
        phi=psi-gamma*sigma
        if phi<=-base:
            raise ValueError("left native potential domain")
        upper=h+1
        y=brentq(lambda y: primitive(y)-base-phi,q,upper,xtol=1e-14)
        D=y*y-c
        V=2*y/math.sqrt(D)
        Vp=-2*c*y/(D*D)
        return np.array([-math.exp(2*sigma)*Vp/8,-math.exp(2*sigma)*V/4])
    grid=np.zeros((n+1,n+1,2))
    uv=np.linspace(0,L,n+1)
    # sigma(u,0)=0, sigma(0,v)=k v/2, Phi_u=-1/2 at corner.
    # These declared smooth traces give the native near-horizon normalization;
    # not a claim of reproducing every native background trace on v=0.
    grid[:,0,1]=-uv/2
    grid[0,:,0]=k*uv/2
    J=B*(a-incoming)/4
    grid[0,:,1]=gamma*k*uv/2+(G*J/k**2)*(np.expm1(k*uv)-k*uv)
    for i in range(1,n+1):
        for j in range(1,n+1):
            left,down,diag=grid[i-1,j],grid[i,j-1],grid[i-1,j-1]
            grid[i,j]=left+down-diag+step**2*rhs((left+down)/2)
    # Independent central-difference constraints on interior, not imposed in marching.
    center=grid[1:-1,1:-1]
    du=(grid[2:,1:-1]-grid[:-2,1:-1])/(2*step)
    dv=(grid[1:-1,2:]-grid[1:-1,:-2])/(2*step)
    duu=(grid[2:,1:-1]-2*center+grid[:-2,1:-1])/step**2
    dvv=(grid[1:-1,2:]-2*center+grid[1:-1,:-2])/step**2
    Cu=duu[:,:,1]-2*du[:,:,0]*du[:,:,1]+gamma*du[:,:,0]**2
    Cv=dvv[:,:,1]-2*dv[:,:,0]*dv[:,:,1]+gamma*dv[:,:,0]**2+G*B*incoming/4
    return {"n":n,"L":L,"incoming_squared_rate":incoming,
            "max_constraint_u":float(np.max(np.abs(Cu))),
            "max_constraint_v":float(np.max(np.abs(Cv))),
            "corner_sigma":float(grid[-1,-1,0]),
            "corner_phi":float(grid[-1,-1,1]-gamma*grid[-1,-1,0]),
            "ray_phi_end":float(grid[0,-1,1]-gamma*grid[0,-1,0]),
            "min_phi":float(np.min(grid[:,:,1]-gamma*grid[:,:,0]))}


def run():
    report=[]
    for d in (2,3):
        k=2*(d-.5)
        for n in (16,32,64):
            unruh=solve(d,n,1.)
            equilibrium=solve(d,n,k*k)
            report.append({"grade":d,"unruh":unruh,"equilibrium":equilibrium,
                           "delta_corner_phi":unruh['corner_phi']-equilibrium['corner_phi'],
                           "delta_corner_sigma":unruh['corner_sigma']-equilibrium['corner_sigma']})
    # Retain the actual numeric residuals; these thresholds are a gross failure
    # test, not a rigorously estimated continuum error or a mathematical proof.
    for r in report:
        assert r['unruh']['ray_phi_end']>0
        assert abs(r['equilibrium']['ray_phi_end'])<1e-14
        assert r['delta_corner_phi']>0
        for state in ('unruh','equilibrium'):
            assert max(r[state]['max_constraint_u'],r[state]['max_constraint_v'])<1e-2
    return {"scope":"NUMERICAL finite characteristic grid, noncertified floating-point residuals; no physical 4D solution", "G2":.25,"hbar":1.,"rows":report}


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
