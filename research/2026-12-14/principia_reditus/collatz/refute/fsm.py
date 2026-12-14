# max over units xi mod 3^n of |nuhat_n(xi)|, via FFT of float nu_n (independent recursion)
import sys, numpy as np
J=int(sys.argv[1]); B=40
p=np.array([3.0*4.0**(-b) for b in range(1,B+1)])
nu=np.array([1.0])
for j in range(1,J+1):
    m=3**j; mp=3**(j-1)
    base=(1+3*np.arange(mp,dtype=np.int64))%m
    new=np.zeros(m); inv2=pow(2,-1,m)
    for b in range(1,B+1):
        new[(base*pow(inv2,b,m))%m]+=p[b-1]*nu
    nu=new
    if j>=4:
        F=np.abs(np.fft.fft(nu))   # F[xi] = |sum nu(z) e(-xi z/m)| ; |.| symmetric
        units=np.arange(m)%3!=0
        Fu=F[units]; idx=np.arange(m)[units][np.argmax(Fu)]
        b2=pow(2,-1,m)
        print(f"n={j} max_unit|nuhat|={Fu.max():.4f} at xi={idx} (xi*2 mod 3^n={idx*2%m}) |nuhat(2^-1)|={F[b2]:.4f} |nuhat(2^-1 *2)|={F[(2*b2)%m]:.4f}",flush=True)
        del F
