"""Exact rational Haar clock/primitive and Einstein tensor checks, plus numerical Bessel diagnostics.
Finite truncations are labelled; synthetic escaping paths are not Collatz counterexamples.
"""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from math import prod
import json
import numpy as np
from scipy.special import jv, yv
import sympy as s


def clock_order(J, radices):
    L=prod(radices)
    assert L>=J
    def key(j):
        a=[]
        for b in radices:
            a.append(j%b);j//=b
        return tuple(a)
    return sorted(range(J),key=key)


def paths(n,J):
    y=n
    while y%2==0:y//=2
    out=[]
    for _ in range(J):
        out.append(y);y=3*y+1
        while y%2==0:y//=2
    return out


def purity(labels,weights):
    d=defaultdict(Q)
    for y,w in zip(labels,weights):d[y]+=w
    return sum(x*x for x in d.values())


def exact():
    rows=blocks=flux=intervals=0
    for J in [7,13,25,48]:
      rad=[2,3,2,2,2]
      order=clock_order(J,rad)
      for rho in [Q(1,2),Q(3,4),Q(9,10)]:
       w=[(1-rho)*rho**j/(1-rho**J) for j in range(J)]
       assert sum(w)==1
       # Finite actual source histories plus explicit distinct and periodic controls.
       for labels in [paths(n,J) for n in range(1,26)]+[list(range(J)),[j%3 for j in range(J)],[100+j if j<4 else j%5 for j in range(J)]]:
        old=purity(labels,w);base=old
        L=1
        for b in rad:
         L*=b
         c=Q(0)
         for r in range(min(L,J)):
          ids=[j for j in range(r,J,L)]; mass=sum(w[j] for j in ids)
          ii=[order.index(j) for j in ids]
          assert max(ii)-min(ii)+1==len(ii)
          c+=purity([labels[j] for j in ids],[w[j] for j in ids])/mass
          intervals+=1
         assert old<=c<=1
         # Haar orthogonal flux via child means and the parent mean.
         f=Q(0); prev=L//b
         for r in range(min(prev,J)):
          ids=list(range(r,J,prev)); p=sum(w[j] for j in ids)
          a=defaultdict(Q)
          for j in ids:a[labels[j]]+=w[j]/p
          for t in range(r,L,prev):
           kids=list(range(t,J,L))
           if not kids:continue
           q=sum(w[j] for j in kids);c0=defaultdict(Q)
           for j in kids:c0[labels[j]]+=w[j]/q
           f+=q*sum((c0[k]-a[k])**2 for k in a.keys()|c0.keys());blocks+=1
         assert f==c-old;flux+=1;old=c
        assert old==1
        assert 0<=1-base<=1;rows+=1
    return dict(profiles=rows,interval_cells=intervals,haar_child_blocks=blocks,orthogonal_fluxes=flux)


def ricci_check():
    t,x,y,z=s.symbols('t x y z',real=True);coords=[t,x,y,z]
    a=s.Function('a')(t,x);g=s.diag(-s.exp(2*a),s.exp(2*a),t,t);gi=g.inv()
    G=[[[s.simplify(sum(gi[i,k]*(s.diff(g[k,j],coords[l])+s.diff(g[k,l],coords[j])-s.diff(g[j,l],coords[k]))/2 for k in range(4))) for l in range(4)] for j in range(4)] for i in range(4)]
    R=s.Matrix(4,4,lambda i,j:s.simplify(sum(s.diff(G[k][i][j],coords[k])-s.diff(G[k][i][k],coords[j])+sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k] for l in range(4)) for k in range(4))))
    expected=s.zeros(4);expected[0,0]=-s.diff(a,t,2)+s.diff(a,x,2)+1/(2*t*t)+s.diff(a,t)/t
    expected[1,1]=s.diff(a,t,2)-s.diff(a,x,2)+s.diff(a,t)/t
    expected[0,1]=expected[1,0]=s.diff(a,x)/t
    assert all(s.simplify(v)==0 for v in R-expected)
    # Substitute the first-order constraints, with two independent scalar fields.
    k=s.symbols('k',positive=True);f=[s.Function('u')(t,x),s.Function('v')(t,x)]
    U=sum(s.diff(v,t)**2 for v in f);V=sum(s.diff(v,x)**2 for v in f);P=sum(s.diff(v,t)*s.diff(v,x) for v in f)
    at=-1/(4*t)+k*t*(U+V)/2;ax=k*t*P
    wave={s.diff(v,t,2):s.diff(v,x,2)-s.diff(v,t)/t for v in f}
    assert s.simplify((s.diff(at,x)-s.diff(ax,t)).subs(wave))==0
    a2=s.simplify((s.diff(at,t)-s.diff(ax,x)).subs(wave))
    assert s.simplify(a2+at/t-k*V)==0
    assert s.simplify(-a2+1/(2*t*t)+at/t-k*U)==0
    assert s.simplify(ax/t-k*P)==0
    return dict(ricci_components=16,constraint_checks=4)


def numerical():
    # Finite normalized geometric clock, labels are all distinct, and bit-reversed interval order.
    # Fourier discretization and Bessel transfer are diagnostics, not exact PDE proof.
    rows=[]
    for rho in [.8,.9,.95,.975]:
      J=int(np.ceil(np.log(1e-7)/np.log(rho)))
      rad=[2]*int(np.ceil(np.log2(J)));order=np.array(clock_order(J,rad))
      w=(1-rho)*rho**np.arange(J);w/=w.sum();ends=np.cumsum(w[order]);ends[-1]=1
      N=8192;x=(np.arange(N)+.5)/N
      ids=order[np.searchsorted(ends,x)]
      F=np.zeros((N,J));F[np.arange(N),ids]=1
      p=F.mean(axis=0);F-=p
      fhat=np.fft.rfft(F,axis=0)/N
      freq=2*np.pi*np.arange(fhat.shape[0]);freq[0]=1
      ph=fhat/(1j*freq[:,None]);ph[0]=0
      # Omit the Nyquist real derivative coefficient: no odd real primitive at Nyquist.
      ph[-1]=0;fhat[-1]=0
      del F
      coeff=np.ones(fhat.shape[0])*2;coeff[[0,-1]]=1
      def norm(z):return float(np.sum(coeff[:,None]*np.abs(z)**2))
      init=norm(fhat)
      low=norm(fhat[:1]) if False else float(np.sum(coeff[:5,None]*np.abs(fhat[:5])**2))
      # Mode transfer solving u_tt+t^-1 u_t+omega^2 u=0, u(1)=1,u_t(1)=0.
      # J0(wt)Y1(w)-Y0(wt)J1(w), divided by its value at 1.
      w0=freq[1:];den=jv(0,w0)*yv(1,w0)-yv(0,w0)*jv(1,w0)
      def evolve(t):
        g=(jv(0,w0*t)*yv(1,w0)-yv(0,w0*t)*jv(1,w0))/den
        gt=w0*(-jv(1,w0*t)*yv(1,w0)+yv(1,w0*t)*jv(1,w0))/den
        e_x=norm(np.vstack([np.zeros_like(fhat[:1]),fhat[1:]*g[:,None]]))
        e_t=norm(np.vstack([np.zeros_like(ph[:1]),ph[1:]*gt[:,None]]))
        return dict(t=t,times_total=t*(e_x+e_t),times_derivative_difference=t*(e_x-e_t))
      rows.append(dict(rho=rho,J=J,grid=N,exact_truncation_tail=rho**J,primitive_L2_squared=norm(ph),initial_gradient_energy_twice=init,low_fourier_energy=low,expected_full_initial=1-float(np.sum(w*w)),evolution=[evolve(t) for t in [1.13,1.37,1.82]]))
    return rows


if __name__=='__main__':
    print(json.dumps(dict(exact=exact(),symbolic=ricci_check(),diagnostics=numerical()),indent=2))
