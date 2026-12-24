from fractions import Fraction as F
def r(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def v(p,x):
    if x==0: return 10**9
    x=F(x);a=0;n,d=x.numerator,x.denominator
    while n%p==0:n//=p;a+=1
    while d%p==0:d//=p;a-=1
    return a
for N in range(1,300):
    P=120*N*N-89*N+16; D=(2*N-1)*(4*N-1)*(8*N-7)*(8*N-3)
    assert r(N)==F(P,D)
    k=2*N-1; assert r(N)==F(60*k*k+31*k+3,2*k*(2*k+1)*(4*k-3)*(4*k+1))
# 2-adic isometry: v2(r(x)-r(y))=v2(x-y)
for x in range(1,120):
    for y in range(x+1,120): assert v(2,r(x)-r(y))==v(2,x-y)
# births
U=[F(0)]
for N in range(1,4000): U.append(16*U[-1]+r(N))
def Na(a): return (3**a+7)//8 if a%2==0 else (3**a+1)//4
for a in range(1,8):
    n=Na(a)
    if n>=len(U): break
    assert all(v(3,U[N])>-a for N in range(0,n)), a
    assert v(3,U[n])==-a
    x=3**a*U[n]; assert x.denominator%3!=0 and (x.numerator*pow(x.denominator,-1,3))%3==1
    print('birth a',a,'N',n,'ok')
# OC-04 gaps
for m in range(0,5):
    a=2*m+1;N=Na(a);k=2*N-1;g=v(2,3*k+1)
    assert k==(3**a-1)//2 and g==2+v(2,m+1) and (3*k+1)//2**g==(3**(2*m+2)-1)//2**(g+1)
for m in range(1,5):
    for j in range(1,m): assert v(2,Na(2*m)-Na(2*j))==v(2,m-j)
for N in range(1,300): assert (U[N].numerator*pow(U[N].denominator,-1,2))%2==N%2
print('all ok')
