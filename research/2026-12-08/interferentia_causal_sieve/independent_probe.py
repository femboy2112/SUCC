from fractions import Fraction as F
from math import comb, factorial, lcm, log, sqrt
from collections import Counter
from itertools import product

def r(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def q(n):
    return F(4,8*n-6)+F(2,8*n-5)+F(2,8*n-4)-F(1,2*(8*n-1))
def v2(a):
    assert a
    def v(n):
        n=abs(n); return (n&-n).bit_length()-1
    return v(a.numerator)-v(a.denominator)
def prime(p):
    return p>=2 and all(p%d for d in range(2,int(sqrt(p))+1))
def norm(x):
    x=x%1; return min(x,1-x)
def K(x):
    return 16*max(1-16*norm(x),0)-1
U=[F(0)]; V=[F(0)]
for n in range(1,135):
    U.append(16*U[-1]+r(n));V.append(16*V[-1]+q(n))
x0=U[134]/16**134;x1=x0+r(135)/(15*16**134)
checks=0
for n in (24,48,64):
    for s in (1,2,3):
        for k in range(1,7):
            for a in sorted({0,s*k//2,s*k}):
                C=16**a*sum((-1)**(k-i)*comb(k,i)*U[n-a+s*i] for i in range(k+1))/(16**s-1)**k
                assert v2(C)==4*a+k-1+v2(F(factorial(k)))+k*v2(F(s))
                lo=C-16**n*x1;hi=C-16**n*x0
                assert lo>0 if k%2 else hi<0
                bound=F(16**a*factorial(k+1)*(8*s)**k,(16**s-1)**k)
                for j in range(1,k+3):bound/=8*(n-a)+j
                assert max(abs(lo),abs(hi))<=bound
                checks+=3
print('independent causal comparisons',checks)
# True source projected kernel, independently reduced fractions.
B=31;ps=[p for p in range(8*B+1,8*(2*B-1)+1) if prime(p)]
D=lcm(*(U[n].denominator for n in range(B,2*B)),*(V[n].denominator for n in range(B,2*B)))
P=1
for p in ps:P*=p
assert D%P==0 and all(D//p%p for p in ps)
rows=[]
for n in range(B,2*B):
    H=lcm(3,*range(1,2*n,2));raw=U[n]%1;v=F(int(H*raw),H)
    # Need a common envelope for the cofactor only for integer sweep; modulation uses D.
    A=D*(U[n]+V[n]);assert A.denominator==1
    rows.append((v,int(A)%P,sum(p<=8*n for p in ps)))
full=avg=F(0);cnt=0
for i,(v,a,g) in enumerate(rows):
    for w,c,h in rows:
        z=K(v-w);full+=z
        if a==c:
            assert g==h;avg+=z;cnt+=1
assert avg>=0 and cnt<=B*max(Counter(g for _,_,g in rows).values())
assert int(full/B**2*10**9)==436693097 and int(avg/B**2*10**9)==483870967
print('independent actual CRT pairs',B*B,'projected survivors',cnt,'display totals',int(full/B**2*10**9),int(avg/B**2*10**9))
# Fixed finite grids; exact entropy chain/variance and conditional real-bin decoding.
for kind,D,nums in [('cluster',5*7*1009,(7,1)),('independent_complement',5*7*1009,(7*1009,5*1009))]:
    P=35;Q=D//P
    vals=[a*nums[0]+b*nums[1] for a,b in product(range(5),range(7))]
    assert len({v%P for v in vals})==P
    assert len({(v%Q,(v%D)*P//D) for v in vals})==P
    Z=Counter(v%Q for v in vals)
    MI=log(P)-sum(c*log(c) for c in Z.values())/P
    Y=[F(v,D) for v in vals];mean=sum(Y)/P;var=sum((v-mean)**2 for v in Y)/P
    assert var==F(5*5-1,12)*F(nums[0],D)**2+F(7*7-1,12)*F(nums[1],D)**2
    sigma=sqrt(float(var));lower=log(1/(sigma+1/P))-.5*log(2*3.141592653589793*2.718281828459045)
    assert MI+1e-12>=lower
    # exact TV(P_XZ, uniform_X x P_Z) for deterministic mapping X->Z
    tv=1-sum(F(c*c,P*P) for c in Z.values())
    if kind=='cluster':assert tv==F(34,35)
    else:assert tv==0
    print(kind,'joint records',P,'Q-support',len(Z),'TV',tv,'sigma',round(sigma,9),'MI_nats',round(MI,9))
