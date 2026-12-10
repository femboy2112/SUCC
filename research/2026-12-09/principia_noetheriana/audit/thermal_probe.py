from pathlib import Path
from fractions import Fraction
from math import comb, factorial
import mpmath as mp, json
mp.mp.dps=180

def e(x):
    if isinstance(x,Fraction):x=mp.mpf(x.numerator%x.denominator)/x.denominator
    return mp.exp(2j*mp.pi*x)

def pp(q,p):
    a=1
    while q%p==0:q//=p;a*=p
    return a
rows=[];checks=0
for B in [8,16,32]:
    R=[Fraction()]
    for n in range(1,2*B+3):
        R.append(16*R[-1]+sum((Fraction(c,8*n-j) for j,c in [(7,60),(4,-30),(3,-15),(2,-15)]),Fraction()))
    N=2*B+1;a,q=R[N].as_integer_ratio();Q=pp(q,3)*pp(q,5);E=q//Q
    c=a*pow(E,-1,Q)%Q;u=0 if E==1 else a*pow(Q,-1,E)%E;z=(a-c*E-u*Q)//q;w=(z+c*pow(Q,-1,16**B))%16**B
    T=mp.mpf(16)**N*15*mp.pi/16-mp.mpf(a)/q
    assert 0<T<=mp.mpf(15)/(8*N+1)**2;checks+=1
    for k in [1,2]:
        eps=mp.mpf(15)/8*factorial(k+1)/B**(k+2)
        C={d:sum(e(sum(((-1)**(k-j)*comb(k,j)*R[n+j] for j in range(k+1)),Fraction())*d) for n in range(B+1,2*B+1))/B for d in range(1,41)}
        approx_neg=sum(mp.mpf('0.5')**d*abs(C[d]) for d in C)
        for L in [4,8]:
            DD={};ratios=[]
            for d in range(1,6):
                h=15**k*d
                exact_W=sum(e(mp.mpf(16)**n*15*mp.pi/16*h) for n in range(B+1,2*B+1))/B
                DD[d]=sum(e(Fraction(h*(c*pow(16,-t,Q)%Q),Q)+sum((Fraction(h*((w//16**(t-r-1))%16),16**(r+1)) for r in range(min(t,L))),Fraction())) for t in range(1,B+1))/B
                nw=2*mp.pi*h*(mp.mpf(16)**-L+(1+T)/(15*B))
                assert abs(exact_W-DD[d])<=nw+mp.mpf('1e-140');checks+=1
                assert abs(C[d]-exact_W)<=2*mp.pi*d*eps+mp.mpf('1e-140');checks+=1
                ratios.append(float(abs(exact_W-DD[d])/nw))
            A=sum(mp.mpf('0.5')**d*abs(DD[d]) for d in DD)
            err=2*mp.pi*sum(d*mp.mpf('0.5')**d for d in DD)*(eps+15**k*(mp.mpf(16)**-L+(1+T)/(15*B)))
            tail=mp.mpf('0.5')**6/(1-mp.mpf('0.5'))
            assert max(0,A-err)<=approx_neg+mp.mpf('0.5')**41/(1-mp.mpf('0.5'));checks+=1
            assert approx_neg<=A+err+tail;checks+=1
            rows.append({'B':B,'k':k,'L':L,'maximum_NW_error_ratio':max(ratios),'Neg_partial_40':float(approx_neg),'certificate_lower':float(max(0,A-err)),'certificate_upper':float(A+err+tail)})
out={'checks':checks,'rows':rows,'scope':'Exact Fraction source and 180-decimal mpmath phase calculations; not rigorous intervals. Finite thermal certificate verifies index, sign and harmonic scaling. Conservative bounds can be vacuous.'}
print(json.dumps(out,indent=2))
(Path(__file__).parent/'thermal_receipt.json').open('w').write(json.dumps(out,indent=2)+'\n')
