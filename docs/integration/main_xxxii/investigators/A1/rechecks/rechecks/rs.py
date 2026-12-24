from fractions import Fraction as F
exec(open('/home/claude/scratch/A1/rechecks/hnr.py').read().split("den=lambda")[0])
viol=[n for n in range(1,NMAX+1) if abs(D[n])>F(11,40*(n+1))]
print('RS-NULL |Delta_n|<=11/(40(n+1)) n<=%d violations:'%NMAX,viol, ' max ratio',max(float(abs(D[n])*40*(n+1)/11) for n in range(1,NMAX+1)))
def C(K): return F(1,6)*(1-F(1,K*K)) if K>1 else F(0)
def Gmat(K):
    g=lambda r:C(K)-F(r*(K-r),K*K)
    return [[g((k-l)%K)/K if K>1 else F(0) for l in range(K)] for k in range(K)]
ok=True
for K,d,c in [(9,3,5),(15,5,7),(21,3,2),(5,7,3)]:
    M=d*K; GM=Gmat(M); GK=Gmat(K)
    S=lambda k:(16*d*k+c)%M
    A=lambda k:(16*k)%K
    for k in range(K):
        for l in range(K):
            lhs=GM[S(k)][S(l)]
            rhs=GK[A(k)][A(l)]/d+(C(M)-C(K))/d*F(1,K)
            ok&= lhs==rhs
print('RS-COMP operator identity on 4 (K,d,c) cases:',ok)
print('RS-05 alias example 16*40822 mod 45045 =',16*40822%45045)
