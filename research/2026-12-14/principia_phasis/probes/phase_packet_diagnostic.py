#!/usr/bin/env python3
"""Finite actual first-prime windows, Fourier phase transport and Haar packet readout.
Floating arithmetic / quadrature / finite transform cutoffs, not interval proof.
"""
import json,math
import numpy as np
import scipy
from scipy.special import roots_legendre
from scipy.fft import ifft
from scipy.signal import fftconvolve
P=8.;R=.125;L=512;layers=18

def sieve(n):
    a=np.ones(n+1,dtype=bool);a[:2]=False
    for p in range(2,math.isqrt(n)+1):
        if a[p]:a[p*p::p]=False
    return np.flatnonzero(a)

def smoothstep(z):
    ans=np.zeros_like(z);ans[z>=1]=1
    mask=(z>0)&(z<1);u=z[mask]
    ans[mask]=1/(1+np.exp(np.clip(1/u-1/(1-u),-700,700)))
    return ans

def kappa(y):return smoothstep(y+2*R+1)*smoothstep(2+2*R-y)

def transform(t):
    h=np.ones_like(t,dtype=np.complex128)
    for j in range(1,layers+1):
        r=R/(2**j*j*(j+1))
        h*=np.sinc(r*(t-1j)/np.pi)**(2**j)
    return np.abs(h)**2

def main():
    n=np.arange(-L,L+1);t=2*np.pi*n/P;filt=transform(t)
    u,w=roots_legendre(2048)
    lo=-2*R-1;hi=2+2*R
    y=(u+1)*(hi-lo)/2+lo;w=w*(hi-lo)/2
    base=w*kappa(y)*np.exp(y/2)
    cont=np.exp(-1j*t[:,None]*y)@base
    ps=sieve(int(math.exp(10+hi))+1);lp=np.log(ps)
    out=[]
    for m in (3,5,7,9,10):
        mask=(lp>=m+lo)&(lp<=m+hi)
        yy=lp[mask]-m;ww=kappa(yy)*lp[mask]/np.sqrt(ps[mask])
        F=np.exp(m/2)*cont.copy()
        for a in range(0,len(yy),256):
            F-=np.exp(-1j*t[:,None]*yy[a:a+256])@ww[a:a+256]
        phase_energy=float(np.sum(np.abs(filt*F)**2)/P)
        coef=filt*F/P
        N=2**math.ceil(math.log2(4*np.pi*L));h=P/N
        spec=np.zeros(N,np.complex128)
        spec[n%N]=coef*np.exp(1j*np.pi*n/N)*np.sinc(n/N)
        cells=ifft(spec)*N*math.sqrt(h)
        cell_energy=float(np.vdot(cells,cells).real)
        v=cells.copy();detail=[]
        while len(v)>1:
            s=(v[::2]+v[1::2])/math.sqrt(2)
            d=(v[::2]-v[1::2])/math.sqrt(2)
            detail.append(float(np.vdot(d,d).real));v=s
        packet=float(np.vdot(v,v).real)+sum(detail)
        assert abs(packet-cell_energy)<1e-8 and cell_energy<=phase_energy+1e-8
        assert cell_energy>=.75*phase_energy-1e-8
        diag=float(np.sum(ww**2)*np.sum(filt**2)/P)
        out.append(dict(m=m,prime_contacts=len(ww),source_absolute_budget=float(np.exp(m/2)*np.sum(base)+ww.sum()),
          low_band_phase_energy=phase_energy,finite_cell_energy=cell_energy,
          haar_packet_energy=packet,scaling_energy=float(np.vdot(v,v).real),
          diagonal_prime_energy=diag,detail_fine_to_coarse=detail))
    return dict(status="finite phase/packet diagnostics passed",scipy=scipy.__version__,
      cutoff=L,convolution_layers=layers,period=P,scope="Finite actual prime windows; float transform and quadrature; no zeta zero positions; not certified high-band tail or RH estimate.",
      cases=out)
if __name__=="__main__":print(json.dumps(main(),indent=2))
