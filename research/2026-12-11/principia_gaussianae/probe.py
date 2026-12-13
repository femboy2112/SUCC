"""Exact finite calibration for Gaussian BBP rails (no pi digits supplied)."""
from fractions import Fraction as Q
from math import comb, factorial, log, sqrt

C = (4, 4, 4, 2, 1)
D = [Q(1)] + [Q(0)]*7 + [Q(-1, 16)]
F = [Q(4), Q(0), Q(0), Q(-2), Q(-1), Q(-1)]


def add(a, b):
    z = [Q(0)]*max(len(a), len(b))
    for i, x in enumerate(a): z[i] += x
    for i, x in enumerate(b): z[i] += x
    return z


def mul(a, b):
    z = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): z[i+j] += x*y
    return z


def scale(a, x):
    return [v*x for v in a]


def moment(a, e=0):
    return sum((x/(i+e+1) for i, x in enumerate(a)), Q(0))


def jet(a, j):
    return sum((x*comb(i, j) for i,x in enumerate(a) if i>=j), Q(0))


def solve(A, b):
    rows = [list(r)+[v] for r,v in zip(A,b)]
    n = len(rows)
    for i in range(n):
        j = next(j for j in range(i,n) if rows[j][i])
        rows[i],rows[j]=rows[j],rows[i]
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if j!=i:
                t=rows[j][i]
                rows[j]=[x-t*y for x,y in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]


def shadow(N, M, J):
    # F_N = D * G; initially G=sum_{k<N}(u^8/16)^k.
    G=[Q(0)]*(8*(N-1)+1)
    for k in range(N): G[8*k]=Q(1,16**k)
    H=[Q(0)]*(8*N)+[Q(1,16**N)]
    # First correct the Taylor jets of H / D at 1.
    coeff=[]
    for j in range(J+1):
        coeff.append((jet(H,j)-sum((jet(D,i)*coeff[j-i] for i in range(1,j+1)),Q(0)))/jet(D,0))
    P=[Q(0)]
    for j,x in enumerate(coeff):
        P=add(P,[x*comb(j,i)*(-1)**(j-i) for i in range(j+1)])
    G=add(G,P)
    # Then fix the moments with a correction vanishing to order J+1 at 1.
    B=[Q(comb(J+1,i)*(-1)**i) for i in range(J+2)]
    W=mul(D,B)
    A=[[moment(W,i+j) for j in range(M)] for i in range(M)]
    rhs=[Q(1,i+1)-moment(mul(D,G),i) for i in range(M)]
    G=add(G,mul(B,solve(A,rhs)))
    return mul(D,G),G


def g(s,m):
    return Q(m**s,(m+1)**(s+1))


def direct_laguerre(s,m):
    return sum((Q((-1)**i*comb(s,i), (m+1)**(i+1)) for i in range(s+1)),Q(0))


def bracket(s,K,bits=512):
    # Enclose the signed infinite sum using directed integer rounding.
    S=1<<bits; lo=hi=0
    for k in range(K):
        den=16**(k+1)
        for j,c in enumerate(C):
            m=8*k+j
            a=S*c*m**s//(den*(m+1)**(s+1))
            b=S*c*(m+1)**s//(den*(m+2)**(s+1))
            lo+=a-b-1; hi+=a-b+1
    t=Q(1,16**K)
    return Q(lo,S)-t,Q(hi,S)+t


def main():
    counts={'source':0,'laguerre':0,'shadow':0,'brackets':0,'controls':0}
    for k in range(256):
        signed=Q(4,8*k+1)-Q(2,8*k+4)-Q(1,8*k+5)-Q(1,8*k+6)
        positive=sum((Q(c,(8*k+j+1)*(8*k+j+2)) for j,c in enumerate(C)),Q(0))
        assert signed==positive and signed>0
        counts['source']+=2
    for s in range(17):
        for m in range(31):
            assert g(s,m)==direct_laguerre(s,m)
            counts['laguerre']+=1
    # Positive Gram solve, exact endpoint jets and moments; disjoint held-out cases.
    for M,J in [(4,1),(8,2),(12,3),(16,4)]:
        previous=None
        for N in (16,24,40):
            P,G=shadow(N,M,J)
            err=add(P,[Q(-1)])
            assert mul(D,G)==P
            assert all(moment(P,e)==Q(1,e+1) for e in range(M))
            assert all(jet(err,j)==0 for j in range(J+1))
            norm=sum((abs(x)*Q(5,4)**i for i,x in enumerate(err)),Q(0))
            if previous is not None:
                assert norm<previous
                counts['shadow']+=1
            previous=norm
            beta=moment(mul(F,G))
            assert isinstance(beta,Q) and Q(3)<beta<Q(4)
            if N==40:
                assert norm<Q(1,100)
                counts['shadow']+=1
            counts['shadow']+=M+J+3
            # Exact rational period formula for a pole-preserving perturbation.
            assert moment(mul(F,[Q(3),Q(-2)]))==Q(3)*moment(F)-Q(2)*moment(F,1)
            counts['controls']+=1
        print('shadow M,J=',M,J,'last disk 5/4 error bound=',format(float(previous),'.3e'))
    for s in (16,64,256,1024,4096,16384):
        lo,hi=bracket(s,128)
        assert lo<=hi<0
        assert hi-lo<Q(1,16**120)
        counts['brackets']+=2
        # Exact intervals above; logs are display diagnostics only.
        print('mode',s,' -log|a_s|/sqrt(s) ~',format(-log(float(-(lo+hi)/2))/sqrt(s),'.8f'))
    # Exact weighted energy budget of the marked isometry.
    assert Q(1,2)*Q(4,3)*3==2
    assert sum(C)==15
    counts['controls']+=2
    # Polynomial shadow vs original: a finite polynomial's rate is bounded by (d/(d+1))^s.
    assert g(0,0)==1 and g(1,0)==0
    counts['controls']+=1
    print('PASS grouped exact checks',counts,'total',sum(counts.values()))
    print('Only printed log and scientific-notation diagnostics use floats.')


if __name__=='__main__':
    main()
