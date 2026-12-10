from pathlib import Path
from fractions import Fraction
import json, math, cmath
import numpy as np

def source(N):
    x=Fraction(0)
    for n in range(1,N+1):
        x=16*x+sum((Fraction(c,8*n-j) for j,c in ((7,60),(4,-30),(3,-15),(2,-15))),Fraction(0))
    return x

def ppart(x,p):
    q=1
    while x%p==0:x//=p;q*=p
    return q

def build(B):
    R=source(2*B+1);a,q=R.numerator,R.denominator
    Q=ppart(q,3)*ppart(q,5);E=q//Q;c=a*pow(E,-1,Q)%Q;u=0 if E==1 else a*pow(Q,-1,E)%E
    z=(a-c*E-u*Q)//q;S=16**B
    w=(z+c*pow(Q,-1,S))%S
    lock=(c*pow(Q,-1,S))%S
    A=np.array([cmath.exp(2j*math.pi*float(Fraction(c*pow(16,-t,Q)%Q,Q))) for t in range(1,B+1)])
    out={"B":B,"Q3":ppart(q,3),"Q5":ppart(q,5),"frames":[]}
    exact=0
    for name,W in (("actual",w),("lock",lock)):
        coords=[];theta=Fraction(0)
        for t in range(1,B+1):
            d=(W//16**(t-1))%16
            theta=(theta+d)/16
            ref=Fraction(W%16**t,16**t)
            assert theta==ref;exact+=1;coords.append(theta)
        F=np.array([cmath.exp(2j*math.pi*float(x)) for x in coords])
        assert abs(np.mean(A*F))<=1.0000000001
        for H in (int(math.sqrt(B)),min(B,int(B**(8/9)*math.log(2*B)**(2/9)))):
            m=B//H;aa=A[:m*H].reshape(m,H);ff=F[:m*H].reshape(m,H)
            s=np.linalg.svd(ff,compute_uv=False)/math.sqrt(m*H);lam=s*s;lam=lam[lam>1e-18]
            delta=float(np.linalg.svd(aa,compute_uv=False)[0]**2/(m*H))
            out['frames'].append({"word":name,"m":m,"H":H,"delta":delta,"pair":float(abs(np.mean(aa*ff))),"eff_rank_nuclear":float(sum(s)**2),"entropy_nats":float(-sum(lam*np.log(lam))),"log_m":math.log(m),"f_DFT_l1":float(sum(abs(np.fft.fft(F[:m*H])/(m*H))))})
    out['exact_reverse_recurrence_checks']=exact
    return out
rows=[build(B) for B in (64,128,256,512)]
print(json.dumps(rows,indent=2))
(Path(__file__).parent/'receipt.json').open('w').write(json.dumps(rows,indent=2)+'\n')
