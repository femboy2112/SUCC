"""Exact source/CRT/carry controls; entropy and complex FFT displays are numerical."""
from fractions import Fraction as F
from math import comb, log, prod, isqrt, ceil
from collections import Counter
from itertools import product
import json
import numpy as np

W = (0,4,0,0,-2,-1,-1,0)
def f(n):
    return sum((F(W[r],8*n+r) for r in range(1,8)),F(0))
def mask(J):
    c=[-F(comb(J,j)*(-1)**(J-j),15**J) for j in range(J+1)]
    c[0]+=1
    return c
def ctl(n,J):
    return sum((c*f(n+j) for j,c in enumerate(mask(J))),F(0))
def ctl_value(J):
    # finite shift identity; independent check via polynomial integral below
    return -sum((c*sum((16**(j-i)*f(i) for i in range(j)),F(0))
                 for j,c in enumerate(mask(J))),F(0))
def ctl_integral(J):
    # C_J(z)/(1-z/16)=16/15 sum_{i=0}^{J-1} ((z-1)/15)^i
    return sum((F(16,15)*F(comb(i,j)*(-1)**(i-j),15**i)*f(j)
                for i in range(J) for j in range(i+1)),F(0))
def poly_mul(a,b):
    c=[0]*4
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j
            c[k%4]+=x*y*(-1 if k>=4 else 1)
    return tuple(c)
def zpow(k):
    k%=8
    return tuple(((-1 if k>=4 else 1) if i==k%4 else 0) for i in range(4))
def dft_exact(k):
    return tuple(sum(W[r]*zpow(-k*r)[j] for r in range(8)) for j in range(4))
def primes(n):
    b=bytearray(b'\1')*(n+1); b[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if b[p]:b[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(n+1) if b[p]]
def rail_primes(N):
    return [p for p in primes(6*N) if p>5*N and p%8 in (1,5)]
def order16(p):
    a=16%p;d=1
    while a!=1:a=a*16%p;d+=1
    assert (p-1)%d==0
    return d
def alpha_prefix(K):
    # floor(pi*16^K), certified by integer bracket, independent of decimal pi tables
    M=K+12; lo=0
    for n in range(M+1):
        t=f(n)
        assert 0<t<=F(15,(8*n+1)**2)
        lo+=(t*16**(M-n)).__floor__()
    hi=lo+M+2
    div=16**(M-K)
    assert lo//div==hi//div
    return lo//div,hi-lo
def entropy(c):
    t=sum(c.values())
    return -sum(v/t*log(v/t) for v in c.values())
def int_factor(c):
    return prod(v**v for v in c.values())
def counts(A,B,Z,q):
    ca,cb,cz,cab=map(Counter,(A,B,Z,zip(A,B)))
    C=[(z-a-b)%q for a,b,z in zip(A,B,Z)]
    assert set(C)<={0,1}
    cc=Counter(C);T=len(A)
    # exact entropy inequality H(Z)+H(B)+H(C)>=H(A,B)
    assert T**(2*T)*int_factor(cab)>=int_factor(cz)*int_factor(cb)*int_factor(cc)
    I=entropy(ca)+entropy(cb)-entropy(cab)
    return dict(Drail=log(q)-entropy(ca),Dsum=log(q)-entropy(cz),I=I,Hcarry=entropy(cc))
def main():
    c=Counter()
    fourier=[dft_exact(k) for k in range(8)]
    assert fourier[0]==(0,)*4 and all(any(a) for a in fourier[1:])
    norms=[poly_mul(a,dft_exact(-k)) for k,a in enumerate(fourier)]
    assert tuple(map(sum,zip(*norms)))==(176,0,0,0)
    c['additive_ports']+=9
    # Recover w with multiplicative eigenprojections; exact actions 3,5
    projections={}
    for a,b in product((1,-1),repeat=2):
        v=tuple(F(W[r]+a*W[(3*r)%8]+b*W[(5*r)%8]+a*b*W[(7*r)%8],4) for r in range(8))
        assert all(v[3*r%8]==a*v[r] and v[5*r%8]==b*v[r] for r in range(8))
        projections[(a,b)]=v;c['multiplicative_ports']+=16
    assert tuple(map(sum,zip(*projections.values())))==W
    # The weighted log bright amplitude is -16 (sqrt2 terms cancel).
    assert -2*4-1*8==-16 and 4-1*4==0
    for J in (1,2,3,4,8,12):
        a=mask(J)
        assert sum(a)==1 and sum(t*16**j for j,t in enumerate(a))==0
        assert all(sum(t*j**m for j,t in enumerate(a))==0 for m in range(1,J))
        assert ctl_value(J)==ctl_integral(J)
        for n in (0,1,3,12,48,123):
            diff=ctl(n,J)-f(n)
            bound=F(15**1*8**J*prod(range(1,J+2)),15**J*prod(8*n+j for j in range(1,J+3)))
            assert 0<ctl(n,J) and abs(diff)<=f(n)/15**J and abs(diff)<=bound
            assert (-1)**(J+1)*diff>0
            c['mask_bounds']+=4
        c['mask_exact']+=J+2
    # Exact arithmetic shadows and unique new prime support; inspect all eligible p,
    # all n in window, for three genuine rational controls.
    prime_rows=[]
    for N in (64,128,256):
        M=(3*N+3)//4
        P=rail_primes(N)
        orig=F(0); controls={J:F(0) for J in (1,3,8)}
        for n in range(N+1):
            orig=(16*orig+f(n))%1
            for J in controls:controls[J]=(16*controls[J]+ctl(n,J))%1
            if n<M:continue
            for p in P:
                r=p%8;k=(p-r)//8
                assert 0<=k<=M and p>4*(N+8)+3 and k>=8
                res=W[r]*pow(16,n-k,p)%p
                assert orig.denominator%p==0 and orig.denominator%(p*p)!=0
                assert (orig-F(res,p)).denominator%p!=0
                c['source_prime_isolation']+=3
                for v in controls.values():
                    assert v.denominator%p!=0
                    c['control_prime_cancellation']+=1
        prime_rows.append(dict(N=N,primes=len(P)))
    # Dyadic feedback retains ALL odd-primary components but steers the
    # observed phase to 0. It is not a fixed rational-function source.
    # q_n approximates 16^n*(pi-3) from below using only finite BBP sums.
    K=4; A=F(0); oldq=F(0); G=F(0)
    for n in range(81):
        A=16*A+f(n)
        L=n+K; scale=16**L
        trunc=A-3*16**n+sum((f(n+j)/16**j for j in range(1,L+1)),F(0))
        q=F((scale*trunc).__floor__(),scale)
        g=f(n)-q+16*oldq;G=16*G+g
        assert G==A-q and g>0
        assert (G-A).denominator & ((G-A).denominator-1)==0
        # True tail lies in [0, 1/(8n+9)^2]. q error < 2/scale.
        assert -F(1,(8*n+9)**2)<=G-3*16**n<F(2,scale)
        if n:assert abs(g-f(n))<=F(514,scale)
        oldq=q;c['dyadic_feedback']+=5 if n else 4
    # Hostile exact phase controls: each local marginal is uniform; sum can be
    # maximally concentrated (complement=-rail). Separate independent control.
    for q in (2,4,16,32):
        R=counts(list(range(q)),[(q-a-1)%q for a in range(q)],[0]*q,q)
        assert abs(R['I']-log(q))<1e-12 and abs(R['Dsum']-log(q))<1e-12
        A,B=map(list,zip(*product(range(q),repeat=2)))
        R=counts(A,B,[(a+b)%q for a,b in zip(A,B)],q)
        assert abs(R['I'])<1e-12 and abs(R['Dsum'])<1e-12
        c['carry_controls']+=2
    # Real source: certified pi phase intervals, exact histogram/carry tests.
    # Select up to 12 equally spaced eligible primes by index (not by outcome).
    diagnostics=[]
    hold=24; scale=16**hold
    for N in (512,2048,8192):
        M=(3*N+3)//4; T=N-M+1
        K=N+hold
        pref,width=alpha_prefix(K)
        assert f'{pref:x}'.startswith('3243f6a8885a308d313198a2e03707344')
        xs=[(pref>>(4*(K-n-hold)))&(scale-1) for n in range(M,N+1)]
        P=rail_primes(N)
        sample=[P[j*(len(P)-1)//(min(12,len(P))-1)] for j in range(min(12,len(P)))]
        rows=[]
        for p in sample:
            r=p%8;k=(p-r)//8;d=order16(p)
            residues=[W[r]*pow(16,n-k,p)%p for n in range(M,N+1)]
            hs=[]
            for q in (16,256):
                A=[q*a//p for a in residues]
                Z=[q*x//scale for x in xs]
                B=[]
                for a,x in zip(residues,xs):
                    v=q*(x*p-a*scale)
                    lo=v//(scale*p);hi=(v+q*p)//(scale*p)
                    assert lo==hi
                    B.append(lo%q)
                    c['certified_complement_bins']+=1
                hs.append(counts(A,B,Z,q));c['exact_carry_histograms']+=1
            # Fourier completion: independent numerical check of the identity.
            rail=np.exp(2j*np.pi*np.array(residues)/p)
            target=np.exp(2j*np.pi*np.array(xs,dtype=float)/scale)
            b=target*np.conj(rail)
            period=np.exp(2j*np.pi*np.array([W[r]*pow(16,j,p)%p for j in range(d)])/p)
            fold=np.zeros(d,complex)
            np.add.at(fold,(np.arange(M,N+1)-k)%d,(d/T)*b)
            Ahat=np.fft.fft(period)/d; Bhat=np.fft.fft(fold)/d
            cross=np.sum(Ahat*Bhat[(-np.arange(d))%d])
            assert abs(cross-np.mean(target))<1e-12
            c['floating_fft_identity']+=1
            rows.append(dict(p=p,order=d,rail_mean=abs(np.mean(rail)),
                             target_mean=abs(np.mean(target)),rail_max_Fourier=float(max(abs(Ahat))),
                             background_Wiener=float(sum(abs(Bhat))),
                             blocks=[{key:round(value,9) for key,value in v.items()} for v in hs]))
        diagnostics.append(dict(N=N,window_start=M,T=T,prefix_interval_width=width,
                                eligible=len(P),sample=rows))
    print(json.dumps(dict(checks=dict(c),prime_isolation=prime_rows,
        multiplicative_energy={str(k):str(sum(x*x for x in v)) for k,v in projections.items()},
        rational_controls={str(J):str(ctl_value(J)) for J in (1,2,3,4,8,12)},
        finite_diagnostics=diagnostics,
        scope='Integer/rational checks and certified phase bins exact; entropy and FFT displays floating; no asymptotic numerical proof'),indent=2))
if __name__=='__main__':main()
