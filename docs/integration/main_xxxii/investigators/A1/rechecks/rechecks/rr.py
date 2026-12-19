from fractions import Fraction as Fr
import random, math
random.seed(3)
# RR-02 (2)
def check2(N):
    A=[[Fr(0)]*N for _ in range(N)]; B=[[Fr(0)]*N for _ in range(N)]
    for i in range(N):
        for j in range(i+1,N):
            a=Fr(random.randint(-5,5),3); b=Fr(random.randint(-5,5),4); A[i][j]=a;A[j][i]=-a;B[i][j]=b;B[j][i]=-b
    def proj(A):
        d=[sum(A[i][j] for i in range(N))/N for j in range(N)]
        return [[A[i][j]-(d[j]-d[i]) for j in range(N)] for i in range(N)]
    A0,B0=proj(A),proj(B)
    lhs=sum((A[i][j]+A[j][k]+A[k][i])*(B[i][j]+B[j][k]+B[k][i]) for i in range(N) for j in range(N) for k in range(N))/N**3
    rhs=3*sum(A0[i][j]*B0[i][j] for i in range(N) for j in range(N))/N**2
    return lhs==rhs
print('RR-02 (2) E C_A C_B = 3<A0,B0>:',all(check2(n) for n in (3,4,5,6)))
# RR-04 example 3-cycle grid
x=[Fr(1,45),Fr(16,45),Fr(31,45)]; print('RR-04 grid cycle', [ (16*t)%1 for t in x])
# RR-08 integral identity numeric
a=lambda u:(u-math.floor(u))-0.5 if (u-math.floor(u))!=0 else 0.0
K=lambda t:(t-math.floor(t))**2-(t-math.floor(t))+1/6
for A,B,al,be in [(16,256,0.3,0.71),(15,240,0.1,0.2),(16*15,4096-16,0.37,0.05),(6,10,0.2,0.9)]:
    M=400000; s=sum(a(A*(i+.5)/M+al)*a(B*(i+.5)/M+be) for i in range(M))/M
    g=math.gcd(A,B); print('RR-08',A,B,round(s,6), round(g*g/(2*A*B)*K((B*al-A*be)/g),6))
