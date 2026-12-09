"""Selected source versus same-forcing, denominator-envelope lock.
All source/CRT/seed assertions are exact. FFT and phase statistics are
floating diagnostics, not interval certificates or asymptotic evidence.
"""
from fractions import Fraction as F
from math import ceil, gcd, log, prod
import json
import numpy as np


def force(n):
    return 15*(F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))


def factor_ports(R, P):
    a,q=R.numerator,R.denominator
    assert q%2
    rem=q; out={}
    for p in P:
        if rem%p: continue
        d=1
        while rem%p==0: rem//=p; d*=p
        out[p]=(d,a*pow(q//d,-1,d)%d)
    assert rem==1
    return out


def primes(n):
    s=bytearray(b'\x01')*(n+1); s[:2]=b'\x00\x00'
    for p in range(2,int(n**.5)+1):
        if s[p]:s[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(3,n+1) if s[p]]


def word(R, ports, bank, S):
    a,q=R.numerator,R.denominator
    binary=a*pow(q,-1,S)%S
    return (binary-sum(c*pow(d,-1,S) for p,(d,c) in ports.items() if p not in bank))%S


def phases(B,R,ports,bank,w):
    q=R.denominator; a=R.numerator
    cut={p:ports[p] for p in bank if p in ports}
    remain=sum((q//d)*c for p,(d,c) in ports.items() if p not in bank)
    A=[]; Z=[]; W=[]
    charges={p:c for p,(d,c) in cut.items()}
    inv16={p:pow(16,-1,d) for p,(d,c) in cut.items()}
    D=1
    for t in range(1,B+1):
        D*=16
        num=q*w; theta=0.
        for p,(d,c) in cut.items():
            charges[p]=charges[p]*inv16[p]%d
            theta+=charges[p]/d
            num+=D*(q//d)*charges[p]
        assert (a-num-remain)%(q*D)==0
        A.append(np.exp(2j*np.pi*theta)); Z.append(np.exp(2j*np.pi*((w%D)/D)))
        W.append(np.exp(2j*np.pi*((a%(q*D))/(q*D))))
    return np.array(A),np.array(Z),np.array(W)


def spectral(A,F):
    B=len(A); a=np.fft.fft(A.conj())/B; f=np.fft.fft(F)/B
    terms=a.conj()*f; signed=terms.sum(); direct=np.mean(A*F)
    assert abs(signed-direct)<1e-11 and abs(np.sum(abs(a)**2)-1)<1e-11
    assert abs(np.sum(abs(f)**2)-1)<1e-11
    mass=float(np.sum(abs(terms)))
    rank=int(np.searchsorted(np.cumsum(np.sort(abs(terms))[::-1]),.9*mass)+1)
    S=np.argsort(abs(a))[-min(8,B):]
    paid=float(np.sqrt(np.sum(abs(a[S])**2)))
    top=float(abs(np.sum(terms[S])))
    assert top<=paid+1e-11
    return dict(mean=float(abs(direct)),absolute_mass=mass,
                coherence=float(abs(direct))/mass,rank90=rank,
                max_A_fourier_probability=float(np.max(abs(a)**2)),
                A_min_entropy=float(-log(np.max(abs(a)**2))),
                F_effective_support=float(np.sum(abs(f))**2),
                top8_signed=top,top8_paid=paid,
                after_top8=float(abs(signed-np.sum(terms[S]))))


def probe():
    rows=[]; certs=0; aliases=0
    for B in (32,64,127,256,511):
        N=2*B+1; S=16**B; R=F(0)
        for n in range(1,N+1):R=16*R+force(n)
        P=primes(8*N); ports=factor_ports(R,P); q=R.denominator
        for bank in ((3,5),(3,5,7),(3,5,7,11,13)):
            w=word(R,ports,bank,S)
            A,F0,Y=phases(B,R,ports,bank,w); certs+=B
            Ffree=prod(d for p,(d,c) in ports.items() if p not in bank)
            row=dict(B=B,bank=bank,selected=spectral(A,F0),terminal_mean=float(abs(Y.mean())),
                     free_log_height_ratio=log(Ffree)/(N*log(16)))
            if Ffree>16**N*B**2:
                seed=F(ceil(-R*Ffree/16**N),Ffree)
                Rlock=R+16**N*seed
                assert 0<=Rlock<F(1,B**2) and q%Rlock.denominator==0
                lp=factor_ports(Rlock,P)
                assert all(ports.get(p)==lp.get(p) for p in bank)
                assert (R.numerator*pow(R.denominator,-1,S)-Rlock.numerator*pow(Rlock.denominator,-1,S))%S==0
                wl=word(Rlock,lp,bank,S)
                Al,Fl,Yl=phases(B,Rlock,lp,bank,wl); certs+=B
                assert np.max(abs(Al-A))<1e-12
                row['alias']=spectral(Al,Fl)
                row['alias_terminal_mean']=float(abs(Yl.mean()))
                aliases+=1
            rows.append(row)
    return dict(schema=1,exact_transport_checks=certs,exact_aliases=aliases,rows=rows)


if __name__=='__main__':
    print(json.dumps(probe(),indent=2,sort_keys=True))
