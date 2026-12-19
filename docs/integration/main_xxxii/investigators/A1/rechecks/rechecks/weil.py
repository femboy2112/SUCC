# generic high-precision (Decimal) evaluator of completed conductor-one Weil form Q on f_m,R=(1-x^2/R^2)^m, L2-normalized
import sys, math
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext
getcontext().prec=60
def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def shiftp(p,t):
    r=[Fr(0)]*len(p)
    for k,c in enumerate(p):
        for i in range(k+1): r[i]+=c*math.comb(k,i)*t**(k-i)
    return r
def integ(p,a,b): return sum(c*(b**(k+1)-a**(k+1))/(k+1) for k,c in enumerate(p))
def autocorr_poly(m):
    # A(t)=int_{-1}^{1-t} f(x)f(x+t)dx as polynomial in t via interpolation at 4m+2 points
    f=[Fr(0)]*(2*m+1)
    for k in range(m+1): f[2*k]=Fr(math.comb(m,k)*(-1)**k)
    deg=4*m+1; ts=[Fr(k,deg+3) for k in range(deg+1)]
    vals=[integ(pmul(f,shiftp(f,t)),Fr(-1),1-t) for t in ts]
    # Newton interpolation -> monomial coeffs
    n=len(ts); coef=list(vals)
    for j in range(1,n):
        for i in range(n-1,j-1,-1): coef[i]=(coef[i]-coef[i-1])/(ts[i]-ts[i-j])
    poly=[Fr(0)]
    for i in range(n-1,-1,-1):
        poly=pmul(poly,[-ts[i],Fr(1)]) if len(poly)>0 else poly
        poly[0]+=coef[i]
    poly=poly+[Fr(0)]*(deg+2-len(poly))
    assert integ(pmul(f,shiftp(f,Fr(1,2))),Fr(-1),Fr(1,2))==sum(c*Fr(1,2)**k for k,c in enumerate(poly))
    return poly
def dpi():
    def at(x):
        x=D(x); s=D(0); term=1/x; n=1; sg=1; x2=x*x
        while True:
            d=term/n
            if d<D(10)**(-70): break
            s+=sg*d; term/=x2; n+=2; sg=-sg
        return s
    return 4*(4*at(5)-at(239))
PI=dpi(); GAMMA=D('0.57721566490153286060651209008240243104215933593992359880576723')
c0=-GAMMA-PI/2-3*D(2).ln()-PI.ln()
def E(m,R,source=None,N=4000):
    A=autocorr_poly(m); A0=A[0]
    Ad=[D(c.numerator)/D(c.denominator)/ (D(A0.numerator)/D(A0.denominator)) for c in A]  # normalized c(t), t in [0,2]
    R=D(R)
    fact=[math.factorial(j) for j in range(len(Ad)+1)]
    def J(a):  # int_0^{2R} c(u/R) e^{-a u} du = R int_0^2 c(t) e^{-aR t} dt
        b=a*R; e=(-2*b).exp(); s=D(0)
        for j,c in enumerate(Ad):
            if c==0: continue
            acc=D(0); term=D(1)
            for k in range(j+1): acc+=term; term=term*2*b/(k+1)
            s+=c*fact[j]/b**(j+1)*(1-e*acc)
        return R*s
    cval=lambda u: sum(c*(D(u)/R)**k for k,c in enumerate(Ad)) if D(u)<2*R else D(0)
    pole=2*(J(D('0.5'))+J(D('-0.5')))
    if source is None:
        source=[]
        for n in range(2,int(math.exp(2*float(R)))+2):
            # von Mangoldt
            pp=[p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,int(p**.5)+1))]
            if len(pp)==1: source.append((n,D(pp[0]).ln()))
    prime=sum(2*lam/D(n).sqrt()*cval(D(n).ln()) for n,lam in source)
    lad=D(0)
    for n in range(N):
        a=2*D(n)+D('0.5'); lad+=2/a-2*J(a)
    # tail: term ~ -2 sum_{j even>=2} c_j j! R^{j+1}/R^? ... J(a)~ sum c_j j! R/(aR)^{j+1}
    tail=D(0)
    for n in range(N,N+200000):
        a=2*D(n)+D('0.5')
        tail+=-2*sum(Ad[j]*fact[j]*R/(a*R)**(j+1) for j in (2,4,6) if j<len(Ad))
    M=N+200000; tail+=-2*Ad[2]*2*R/R**3/(4*(2*D(M)-D('0.5'))**2)
    return pole+c0+lad+tail-prime, (pole,c0+lad+tail,prime), cval
if __name__=='__main__':
    for m,R in [(2,1),(3,1),(6,1),(3,D(39)/40),(6,(D(9)/5).sqrt())]:
        e,parts,cv=E(m,R)
        print('E',m,R,'%.12e'%e)
    e,parts,cv=E(3,1); print('fake6 m=3', -2*D(6).ln()/D(6).sqrt()*cv(D(6).ln()))
    e,parts,cv=E(6,1); print('fake6 m=6', -2*D(6).ln()/D(6).sqrt()*cv(D(6).ln()))
    import cmath
    eps=complex(2*math.sin(2*math.pi/5),2*math.sin(math.pi/5))/math.sqrt(5); k=(1-eps.real)/(1+eps.real); kap=D(k).sqrt()
    co={2:2*kap,3:-2*kap,4:-1-kap*kap,5:D(0),6:2*(1+kap*kap),7:2*kap}
    e,parts,cv=E(3,1)
    print('matched M-E cubic', sum(-2*D(n).ln()/D(n).sqrt()*co[n]*cv(D(n).ln()) for n in co))
    for m,R in [(3,1)]:
        h=D('1e-6'); ep=E(m,D(R)+h)[0]; em=E(m,D(R)-h)[0]; print('S_R(3,1)~',(ep-em)/(2*h))
