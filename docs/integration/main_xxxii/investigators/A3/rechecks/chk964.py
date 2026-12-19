from fractions import Fraction as F
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def v3(x):
    a=0;n,d=x.numerator,x.denominator
    while n%3==0:n//=3;a+=1
    while d%3==0:d//=3;a-=1
    return a
def Na(a): return (3**a+7)//8 if a%2==0 else (3**a+1)//4
U=[F(0)]
for N in range(1,Na(8)+2): U.append(16*U[-1]+r(N))
bad=0
for a in range(1,8):
    q=3**a
    for N in range(Na(a),Na(a+1)):
        x=q*U[N]; B=(x.numerator*pow(x.denominator,-1,q))%q
        if a%2: ok=B%3==1
        else:
            M=(q+1)//2;R=(5*q+3)//8
            ok=(B%3==1) if N<M else (B%3==2 if N<R else B%9==6)
        if not ok: bad+=1
        d=-v3(U[N]); assert d==(a-1 if (a%2==0 and N>=(5*q+3)//8) else a)
print('AR-ACTIVE violations',bad,'checked N<',Na(8))
# AR-03 tuples N=58,59
def code(N):
    d=-v3(U[N]);q=3**d;x=q*U[N];beta=(x.numerator*pow(x.denominator,-1,q))%q
    k=2*N-1;h=0;t=3*k+1
    while t%2==0:t//=2;h+=1
    y=t%q
    for eps in (1,-1):
        for J in range(3**(d-1)):
            if (eps*beta*pow(16,J,q)-y)%q==0: return (d,beta,eps,J,h)
print('code58',code(58),'code59',code(59))
# AR-03 decode for all N<820
for N in range(1,Na(8)):
    d,beta,eps,J,h=code(N); q=3**d
    y0=(eps*beta*pow(16,J,q))%q
    if y0%2==0: y0+=q
    mod=2**h*3**(d-1); assert (1+2**(h-1)*y0)%3==0
    assert (N-(1+2**(h-1)*y0)//3)%mod==0
print('AR-DECODE congruence ok N<',Na(8))
# AR-FRAME
def dc(x): x=x%1; return min(x,1-x)
def nrm(z): return 4-2*sum(dc(j*z) for j in (1,2,3,4,6,7))
pts=sorted(set(F(n,2*j) for j in (1,2,3,4,6,7) for n in range(0,2*j+1)))
m=min(nrm(z) for z in pts); print('min norm^2',m,[z for z in pts if nrm(z)==m])
