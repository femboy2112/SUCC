from pathlib import Path
from fractions import Fraction
import numpy as np, math, cmath, json

def source(N):
    x=Fraction()
    for n in range(1,N+1):
        x=16*x+sum((Fraction(c,8*n-j) for j,c in [(7,60),(4,-30),(3,-15),(2,-15)]),Fraction())
    return x

def pp(q,p):
    a=1
    while q%p==0:q//=p;a*=p
    return a

count=0; errors=[]; controls=[]
for B in [64,128]:
    a,q=source(2*B+1).as_integer_ratio();Q=pp(q,3)*pp(q,5);E=q//Q
    c=a*pow(E,-1,Q)%Q;u=a*pow(Q,-1,E)%E;z=(a-c*E-u*Q)//q
    actual=(z+c*pow(Q,-1,16**B))%16**B;lock=c*pow(Q,-1,16**B)%16**B
    for label,w in [('actual',actual),('lock',lock)]:
        ds=[int(w//16**j%16) for j in range(B)]
        for h in [1,2,16]:
            A=np.array([cmath.exp(2j*math.pi*float(Fraction(h*c*pow(16,-t,Q)%Q,Q))) for t in range(1,B+1)])
            full=np.array([cmath.exp(2j*math.pi*float(Fraction(h*(w%16**t),16**t))) for t in range(1,B+1)])
            for L in [1,2,3]:
                mu=np.zeros((16,)*L,complex)
                trunc=[]
                for t in range(B):
                    word=tuple(ds[t-r] if t-r>=0 else 0 for r in range(L))
                    mu[word]+=A[t]/B
                    trunc.append(cmath.exp(2j*math.pi*sum(h*word[r]/16**(r+1) for r in range(L))))
                M=np.fft.ifftn(mu)*16**L
                C=np.ones((16,)*L,complex)
                for r in range(L):
                    cvec=np.fft.fft(np.exp(2j*math.pi*h*np.arange(16)/16**(r+1)))/16
                    C*=cvec.reshape((1,)*r+(16,)+(1,)*(L-r-1))
                direct=np.mean(A*np.array(trunc));diagram=np.sum(C*M)
                err=abs(direct-diagram)
                assert err<1e-11;count+=1
                assert abs(np.mean(A*full)-direct)<=2*math.pi*abs(h)*16**-L+1e-11;count+=1
                assert sum(abs(C.ravel()))<=math.exp(math.pi*abs(h))+1e-10;count+=1
                shifted=np.roll(mu,1,axis=0)
                Mshift=np.fft.ifftn(shifted)*16**L
                factor=np.exp(2j*math.pi*np.arange(16)/16).reshape((16,)+(1,)*(L-1))
                assert np.max(abs((mu.sum()*0+M)-Mshift-(1-factor)*M))<1e-11;count+=1
                neutral=np.mean(np.stack([np.roll(mu,a,axis=0) for a in range(16)]),axis=0)
                if h%16:
                    killed=np.sum(C*np.fft.ifftn(neutral)*16**L)
                    assert abs(killed)<1e-11;count+=1
                    if label=='lock' and L==3 and h==1:
                        controls.append({'B':B,'raw_locked_return':float(abs(np.mean(A*full))),'charged_truncated_return':float(abs(direct)),'gauge_averaged_return':float(abs(killed))})
                errors.append(float(err))
print(json.dumps({'checks':count,'max_diagram_identity_error':max(errors),'gauge_false_pass_controls':controls,'scope':'Source arithmetic exact Fractions; all complex Fourier/Ward diagnostics floating, not interval-certified.'},indent=2))
(Path(__file__).parent/'diagram_receipt.json').open('w').write(json.dumps({'checks':count,'max_diagram_identity_error':max(errors),'gauge_false_pass_controls':controls,'scope':'Source arithmetic exact Fractions; all complex Fourier/Ward diagnostics floating, not interval-certified.'},indent=2)+'\n')
